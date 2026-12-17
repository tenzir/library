"""Mock Sekoia HTTP intake and REST API server for deterministic tests."""

from __future__ import annotations

import gzip
import json
import threading
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from tenzir_test import fixture

API_KEY = "test-sekoia-api-key"
INTAKE_KEY = "test-sekoia-intake-key"
SENTINEL_API_KEY = "sekoia-sentinel-api-secret-do-not-leak-9f3a"
SENTINEL_INTAKE_KEY = "sekoia-sentinel-intake-secret-do-not-leak-7c2b"
INPUTS = Path(__file__).parents[1] / "tests" / "inputs"


def _load_json(name: str, default):
    path = INPUTS / name
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def _parse_iso(ts: str) -> datetime:
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    dt = datetime.fromisoformat(ts)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


class Store:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.intake_batches: list[dict] = []
        self.intake_429_remaining: int = 0
        self.intake_413_limit: int | None = None
        self.requests: dict[str, int] = {}
        self.cti_repeated_cursor_hits: int = 0


def _handler(store: Store):
    alerts_data = _load_json("alerts.json", [])
    cases_data = _load_json("cases.json", [])
    cti_objects = _load_json("cti-objects.json", [])
    cti_context = _load_json("cti-context.json", {})

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            parsed = urlsplit(self.path)
            path = parsed.path.rstrip("/") or "/"
            query = parse_qs(parsed.query)

            if path == "/_test/intake":
                with store.lock:
                    self._json(200, {"batches": list(store.intake_batches)})
                return
            if path == "/_test/stats":
                with store.lock:
                    self._json(
                        200,
                        {
                            "requests": dict(store.requests),
                            "cti_repeated_cursor_hits": store.cti_repeated_cursor_hits,
                        },
                    )
                return

            if not self._bearer_ok():
                return

            if path == "/v1/sic/alerts":
                self._list_alerts(query)
            elif path == "/v1/sic/cases":
                self._list_cases(query)
            elif path.startswith("/v2/inthreat/collections/") and path.endswith("/objects"):
                feed_id = path[len("/v2/inthreat/collections/") : -len("/objects")]
                self._list_cti_objects(feed_id, query)
            elif path == "/v2/inthreat/indicators/context":
                self._lookup_cti_context(query)
            else:
                self._json(404, {"message": f"Not found: {path}"})

        def do_POST(self) -> None:
            parsed = urlsplit(self.path)
            path = parsed.path.rstrip("/") or "/"

            if path == "/_test/intake/config":
                data = self._json_body()
                with store.lock:
                    if "retry_429" in data:
                        store.intake_429_remaining = int(data["retry_429"])
                    if "reject_413_over_bytes" in data:
                        val = data["reject_413_over_bytes"]
                        store.intake_413_limit = int(val) if val is not None else None
                    if data.get("reset_batches"):
                        store.intake_batches.clear()
                self._json(200, {"ok": True})
                return

            if path in ("/jsons", "/api/v1/intake-http/jsons"):
                self._handle_intake_jsons(path)
                return

            self._json(404, {"message": f"Not found: {path}"})

        # --- HTTP Intake ---
        def _handle_intake_jsons(self, path: str) -> None:
            incoming_key = self.headers.get("X-SEKOIAIO-INTAKE-KEY")
            if incoming_key != INTAKE_KEY:
                # Deliberately echo the received key in the 401 body to verify
                # Tenzir never discloses echoed secret headers.
                self._json(
                    401,
                    {"message": f"Invalid intake key: {incoming_key}"},
                )
                return
            content_type = self.headers.get("Content-Type", "")
            if not content_type.startswith("application/json"):
                self._json(400, {"message": "Content-Type must be application/json"})
                return
            raw = self._read_raw_body()
            with store.lock:
                if store.intake_429_remaining > 0:
                    store.intake_429_remaining -= 1
                    self._json(
                        429,
                        {"message": "Rate limited"},
                        extra_headers={"Retry-After": "0"},
                    )
                    return
                limit_413 = store.intake_413_limit
            compressed = self.headers.get("Content-Encoding", "").lower() == "gzip"
            if compressed:
                try:
                    raw = gzip.decompress(raw)
                except OSError as exc:
                    self._json(400, {"message": f"Invalid gzip payload: {exc}"})
                    return
            if limit_413 is not None and len(raw) > limit_413:
                self._json(413, {"message": "Payload too large"})
                return
            try:
                payload = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                self._json(400, {"message": f"Invalid JSON payload: {exc}"})
                return
            if not isinstance(payload, list) or not all(isinstance(x, str) for x in payload):
                self._json(400, {"message": "Body must be a JSON array of strings"})
                return
            event_ids = [
                str(uuid.uuid5(uuid.NAMESPACE_URL, f"sekoia/event/{i}/{item}"))
                for i, item in enumerate(payload)
            ]
            with store.lock:
                store.intake_batches.append(
                    {
                        "path": path,
                        "compressed": compressed,
                        "content_type": content_type,
                        "encoded_bytes": len(raw),
                        "count": len(payload),
                        "events": payload,
                    }
                )
            self._json(200, {"event_ids": event_ids})

        # --- Alerts ---
        def _list_alerts(self, query: dict[str, list[str]]) -> None:
            fault = query.get("match[fault]", [None])[0]
            offset_q = int(query.get("offset", ["0"])[0])
            if fault == "malformed":
                self._json(200, {"unexpected": True})
                return
            if fault == "missing_total":
                self._json(200, {"items": [alerts_data[0]], "has_more": True})
                return
            if fault == "contradictory_has_more":
                self._json(200, {"items": [alerts_data[0]], "total": 1, "has_more": True})
                return
            if fault == "short_middle_page":
                # 6-record dataset: offset 0 -> 2 items, offset 2 -> 1 item (short!), offset 4 -> 2 items.
                six = [
                    {**alerts_data[i % len(alerts_data)], "short_id": f"AL900{i + 1}"}
                    for i in range(6)
                ]
                if offset_q == 0:
                    self._json(200, {"items": six[0:2], "total": 6, "has_more": True})
                elif offset_q == 2:
                    self._json(200, {"items": six[2:3], "total": 6, "has_more": True})
                else:
                    self._json(200, {"items": six[offset_q : offset_q + 2], "total": 6, "has_more": False})
                return
            if fault == "changed_total":
                if offset_q == 0:
                    self._json(200, {"items": alerts_data[0:1], "total": 3, "has_more": True})
                else:
                    self._json(200, {"items": alerts_data[1:2], "total": 4, "has_more": True})
                return
            if fault == "bodyless_204":
                self._empty_204()
                return
            if fault == "page2_204":
                if offset_q == 0:
                    four = [
                        {**alerts_data[i % len(alerts_data)], "uuid": f"11111111-1111-4111-8111-11111111900{i + 1}", "short_id": f"AL800{i + 1}"}
                        for i in range(4)
                    ]
                    self._json(200, {"items": four[0:2], "total": 4, "has_more": True})
                else:
                    self._empty_204()
                return
            if fault == "multi_envelope":
                self._raw_json(200, b'{"items":[],"total":0,"has_more":false}\n{"items":[],"total":0,"has_more":false}\n')
                return
            if fault == "overlapping_uuids":
                # Four alerts tied on created_at; page 0 returns [1,2], page 1 returns [2,4] (UUID 3 dropped!).
                four = [
                    {**alerts_data[0], "uuid": f"11111111-1111-4111-8111-11111111800{i + 1}", "short_id": f"AL700{i + 1}"}
                    for i in range(4)
                ]
                if offset_q == 0:
                    self._json(200, {"items": [four[0], four[1]], "total": 4, "has_more": True})
                else:
                    self._json(200, {"items": [four[1], four[3]], "total": 4, "has_more": False})
                return

            items = [json.loads(json.dumps(a)) for a in alerts_data]
            if "date[created_at]" in query:
                start_s, end_s = query["date[created_at]"][0].split(",", 1)
                start_ts = _parse_iso(start_s).timestamp()
                end_ts = _parse_iso(end_s).timestamp()
                items = [a for a in items if start_ts <= a["created_at"] <= end_ts]
            if "date[updated_at]" in query:
                start_s, end_s = query["date[updated_at]"][0].split(",", 1)
                start_ts = _parse_iso(start_s).timestamp()
                end_ts = _parse_iso(end_s).timestamp()
                items = [a for a in items if start_ts <= a["updated_at"] <= end_ts]
            if "match[status_name]" in query:
                allowed = set(query["match[status_name]"][0].split(","))
                items = [a for a in items if a.get("status", {}).get("name") in allowed]
            if "match[entity_uuid]" in query:
                allowed = set(query["match[entity_uuid]"][0].split(","))
                items = [a for a in items if a.get("entity", {}).get("uuid") in allowed]
            if "range[urgency]" in query:
                lo_s, hi_s = query["range[urgency]"][0].split(",", 1)
                lo, hi = int(lo_s), int(hi_s)
                items = [
                    a
                    for a in items
                    if lo <= a.get("urgency", {}).get("current_value", 0) <= hi
                ]

            sort_key = query.get("sort", ["created_at"])[0]
            reverse = query.get("direction", ["desc"])[0].lower() == "desc"
            if sort_key in ("created_at", "updated_at"):
                items.sort(key=lambda a: a.get(sort_key, 0), reverse=reverse)

            include_stix = query.get("stix", ["false"])[0].lower() == "true"
            include_cases = query.get("cases", ["false"])[0].lower() == "true"
            for a in items:
                if not include_stix:
                    a.pop("stix", None)
                if not include_cases:
                    a.pop("cases", None)

            limit = int(query.get("limit", ["100"])[0])
            if fault == "cap_page_1":
                limit = min(limit, 1)
            offset = int(query.get("offset", ["0"])[0])
            total = len(items)
            page = items[offset : offset + limit]
            body = {"items": page, "has_more": offset + len(page) < total}
            if query.get("with_count", ["true"])[0].lower() != "false":
                body["total"] = total
            self._json(200, body)

        # --- Cases ---
        def _list_cases(self, query: dict[str, list[str]]) -> None:
            fault = query.get("match[fault]", [None])[0]
            offset_q = int(query.get("offset", ["0"])[0])
            if fault == "malformed":
                self._json(200, {"unexpected": True})
                return
            if fault == "missing_total":
                self._json(200, {"items": [cases_data[0]]})
                return
            if fault == "later_missing_total":
                if offset_q == 0:
                    self._json(200, {"items": cases_data[0:1], "total": 3})
                else:
                    self._json(200, {"items": cases_data[1:2]})
                return
            if fault == "page2_204":
                if offset_q == 0:
                    four = [
                        {**cases_data[i % len(cases_data)], "uuid": f"aaaa1111-1111-4111-8111-11111111900{i + 1}", "short_id": f"CA800{i + 1}"}
                        for i in range(4)
                    ]
                    self._json(200, {"items": four[0:2], "total": 4})
                else:
                    self._empty_204()
                return
            if fault == "overlapping_uuids":
                four = [
                    {**cases_data[0], "uuid": f"aaaa1111-1111-4111-8111-11111111800{i + 1}", "short_id": f"CA700{i + 1}"}
                    for i in range(4)
                ]
                if offset_q == 0:
                    self._json(200, {"items": [four[0], four[1]], "total": 4})
                else:
                    self._json(200, {"items": [four[1], four[3]], "total": 4})
                return
            if fault == "short_middle_page":
                six = [
                    {**cases_data[i % len(cases_data)], "short_id": f"CA900{i + 1}"}
                    for i in range(6)
                ]
                if offset_q == 0:
                    self._json(200, {"items": six[0:2], "total": 6})
                elif offset_q == 2:
                    self._json(200, {"items": six[2:3], "total": 6})
                else:
                    self._json(200, {"items": six[offset_q : offset_q + 2], "total": 6})
                return

            items = [json.loads(json.dumps(c)) for c in cases_data]
            for field in ("created_at", "updated_at", "last_seen_at"):
                key = f"date[{field}]"
                if key in query:
                    start_s, end_s = query[key][0].split(",", 1)
                    start_dt = _parse_iso(start_s)
                    end_dt = _parse_iso(end_s)
                    items = [
                        c
                        for c in items
                        if c.get(field) and start_dt <= _parse_iso(c[field]) <= end_dt
                    ]
            if "match[priority]" in query:
                allowed = set(query["match[priority]"][0].split(","))
                items = [c for c in items if c.get("priority") in allowed]
            if "match[status_name]" in query:
                allowed = set(query["match[status_name]"][0].split(","))
                items = [c for c in items if c.get("status") in allowed]

            sort_key = query.get("sort", ["created_at"])[0]
            reverse = query.get("direction", ["desc"])[0].lower() == "desc"
            if sort_key in ("created_at", "updated_at", "last_seen_at"):
                items.sort(key=lambda c: c.get(sort_key, ""), reverse=reverse)

            with_assets = query.get("with_assets", ["false"])[0].lower() == "true"
            for c in items:
                if not with_assets:
                    c.pop("assets_uuid", None)
                elif isinstance(c.get("assets_uuid"), list):
                    # Sekoia's list-cases API returns at most the first 50 assets.
                    c["assets_uuid"] = c["assets_uuid"][:50]

            limit = int(query.get("limit", ["100"])[0])
            if fault == "cap_page_1":
                limit = min(limit, 1)
            offset = int(query.get("offset", ["0"])[0])
            total = len(items)
            page = items[offset : offset + limit]
            self._json(200, {"items": page, "total": total})

        # --- CTI Feed ---
        def _list_cti_objects(self, feed_id: str, query: dict[str, list[str]]) -> None:
            if feed_id == "unknown-feed":
                self._json(404, {"message": "Unknown feed"})
                return
            if feed_id == "fault-malformed":
                self._json(200, {"unexpected": "no-items-key"})
                return
            if feed_id == "fault-missing-cursor-key":
                self._json(200, {"items": [cti_objects[0]]})
                return
            if feed_id == "fault-null-cursor":
                self._json(200, {"items": [cti_objects[0]], "next_cursor": None})
                return
            if feed_id == "fault-nonstring-cursor":
                self._json(200, {"items": [cti_objects[0]], "next_cursor": 12345})
                return
            if feed_id == "fault-204":
                self._empty_204()
                return
            if feed_id == "fault-page2-204":
                if query.get("cursor", [None])[0] is None:
                    self._json(200, {"items": [cti_objects[0]], "next_cursor": "c2"})
                else:
                    self._empty_204()
                return
            if feed_id == "fault-multi-envelope":
                self._raw_json(200, b'{"items":[],"next_cursor":null}\n{"items":[],"next_cursor":null}\n')
                return
            if feed_id == "fault-repeated-cursor":
                with store.lock:
                    store.cti_repeated_cursor_hits += 1
                self._json(
                    200,
                    {"items": [cti_objects[0]], "next_cursor": "stuck-cursor"},
                )
                return

            items = [json.loads(json.dumps(o)) for o in cti_objects]
            if "match[type]" in query:
                allowed = set(query["match[type]"][0].split(","))
                items = [o for o in items if o.get("type") in allowed]
            if "match[observable_type]" in query:
                allowed = set(query["match[observable_type]"][0].split(","))
                items = [
                    o
                    for o in items
                    if any(t in allowed for t in o.get("x_ic_observable_types", []))
                ]
            if "modified_after" in query:
                cutoff = _parse_iso(query["modified_after"][0])
                items = [o for o in items if _parse_iso(o["modified"]) > cutoff]
            skip_expired = query.get("skip_expired", ["false"])[0].lower() == "true"
            if skip_expired:
                now = datetime(2026, 1, 15, 12, 0, 0, tzinfo=timezone.utc)
                items = [
                    o
                    for o in items
                    if not o.get("valid_until") or _parse_iso(o["valid_until"]) > now
                ]
            include_revoked = query.get("include_revoked", ["false"])[0].lower() == "true"
            if not include_revoked:
                items = [o for o in items if not o.get("revoked", False)]

            limit = int(query.get("limit", ["100"])[0])
            latest = query.get("latest", ["false"])[0].lower() == "true"
            if latest:
                page = list(reversed(items))[:limit]
                self._json(200, {"items": page, "next_cursor": None})
                return

            cursor = query.get("cursor", [None])[0]
            offset = 0
            if cursor and cursor.startswith("cursor-"):
                offset = int(cursor[len("cursor-") :])
            page = items[offset : offset + limit]
            next_offset = offset + len(page)
            self._json(
                200,
                {"items": page, "next_cursor": f"cursor-{next_offset}"},
            )

        # --- CTI Context Lookup ---
        def _lookup_cti_context(self, query: dict[str, list[str]]) -> None:
            obs_type = query.get("type", [None])[0]
            value = query.get("value", [None])[0]
            if value == "fault-malformed":
                self._json(200, {"unexpected": True})
                return
            if value == "fault-204":
                self._empty_204()
                return
            if value == "fault-multi-envelope":
                self._raw_json(200, b'{"items":[],"has_more":false}\n{"items":[],"has_more":false}\n')
                return
            if not obs_type or not value:
                self._json(400, {"message": "type and value are required"})
                return
            key = f"{obs_type}:{value}"
            matched = cti_context.get(key, [])
            self._json(200, {"items": matched, "has_more": False})

        # --- Helpers ---
        def _bearer_ok(self) -> bool:
            with store.lock:
                store.requests[self.command] = store.requests.get(self.command, 0) + 1
            auth = self.headers.get("Authorization")
            if auth == f"Bearer {API_KEY}":
                return True
            # Deliberately echo the received Authorization header in 401 body
            # to verify secret redaction in tests.
            self._json(401, {"message": f"Invalid API key: {auth}"})
            return False

        def _read_raw_body(self) -> bytes:
            length = int(self.headers.get("Content-Length") or 0)
            return self.rfile.read(length) if length > 0 else b""

        def _json_body(self) -> dict:
            raw = self._read_raw_body()
            if not raw:
                return {}
            try:
                return json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return {}

        def _json(
            self,
            status: int,
            value: dict,
            extra_headers: dict[str, str] | None = None,
        ) -> None:
            body = json.dumps(value).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            if extra_headers:
                for k, v in extra_headers.items():
                    self.send_header(k, v)
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def _empty_204(self) -> None:
            self.send_response(204)
            self.send_header("Content-Length", "0")
            self.end_headers()

        def _raw_json(self, status: int, body: bytes) -> None:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self, *args) -> None:
            pass

    return Handler


def serve() -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", 0), _handler(Store()))


@fixture()
def sekoia_api():
    server = serve()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        host, port = server.server_address
        yield {
            "SEKOIA_URL": f"http://{host}:{port}",
            "SEKOIA_API_KEY": API_KEY,
            "SEKOIA_INTAKE_KEY": INTAKE_KEY,
            "SEKOIA_SENTINEL_API_KEY": SENTINEL_API_KEY,
            "SEKOIA_SENTINEL_INTAKE_KEY": SENTINEL_INTAKE_KEY,
        }
    finally:
        server.shutdown()
        server.server_close()
