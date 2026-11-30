"""Mock Sekoia HTTP intake and REST API server for deterministic tests."""

from __future__ import annotations

import gzip
import ipaddress
import json
import re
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
DEFAULT_COMMUNITY = "00000000-0000-0000-0000-000000000001"
TIMESTAMP = "2026-01-15T12:00:00Z"
INPUTS = Path(__file__).parents[1] / "tests" / "inputs"

MAC_RE = re.compile(r"^([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}$")
HEX_RE = re.compile(r"^[0-9a-fA-F]+$")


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


def _classify_ioc(value: str) -> tuple[str, str]:
    v = value.strip()
    try:
        addr = ipaddress.ip_address(v)
        if isinstance(addr, ipaddress.IPv4Address):
            return "ipv4-addr", f"[ipv4-addr:value = '{addr}']"
        return "ipv6-addr", f"[ipv6-addr:value = '{addr}']"
    except ValueError:
        pass
    if v.startswith(("http://", "https://", "ftp://")):
        return "url", f"[url:value = '{v}']"
    if MAC_RE.fullmatch(v):
        low = v.lower()
        return "mac-addr", f"[mac-addr:value = '{low}']"
    if "@" in v and "/" not in v:
        low = v.lower()
        return "email-addr", f"[email-addr:value = '{low}']"
    if HEX_RE.fullmatch(v):
        low = v.lower()
        hash_map = {32: "MD5", 40: "SHA-1", 64: "SHA-256", 128: "SHA-512"}
        if len(low) in hash_map:
            algo = hash_map[len(low)]
            prop = f"file:hashes.{algo}" if algo == "MD5" else f"file:hashes.'{algo}'"
            return "file", f"[{prop} = '{low}']"
    low = v.lower()
    return "domain-name", f"[domain-name:value = '{low}']"


class Store:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.intake_batches: list[dict] = []
        self.intake_429_remaining: int = 0
        self.intake_413_limit: int | None = None
        self.collections: dict[str, dict] = {}
        self.indicators: dict[str, dict[str, dict]] = {}
        self.writes: list[str] = []
        self.requests: dict[str, int] = {}
        self.cti_repeated_cursor_hits: int = 0
        self.commit_503_done: bool = False

    def collection_by_name(
        self, name: str, community_uuid: str | None = None
    ) -> dict | None:
        for col in self.collections.values():
            if col["name"] == name and (
                community_uuid is None or col["community_uuid"] == community_uuid
            ):
                return col
        return None

    def create_collection(
        self,
        name: str,
        description: str = "",
        community_uuid: str | None = None,
    ) -> dict:
        comm = community_uuid or DEFAULT_COMMUNITY
        col_id = f"ioc-collection--{uuid.uuid5(uuid.NAMESPACE_URL, f'sekoia/collection/{comm}/{name}')}"
        col = {
            "id": col_id,
            "name": name,
            "description": description,
            "created": TIMESTAMP,
            "modified": TIMESTAMP,
            "created_by": "identity--tenzir-test",
            "modified_by": "identity--tenzir-test",
            "community_uuid": comm,
            "available_for_sub_communities": False,
        }
        self.collections[col_id] = col
        self.indicators.setdefault(col_id, {})
        return col

    def add_indicator(self, col_id: str, entry: dict, defaults: dict) -> dict:
        value = entry["value"]
        if "pattern" in entry:
            pattern = entry["pattern"]
            obs_type = entry.get("observable_type", "file")
        else:
            obs_type, pattern = _classify_ioc(value)
        salt = entry.get("id_salt", "")
        ind_id = entry.get("id") or (
            f"indicator--{uuid.uuid5(uuid.NAMESPACE_URL, f'sekoia/{col_id}/{pattern}{salt}')}"
        )
        desc = entry.get("description", defaults.get("description"))
        valid_from = entry.get("valid_from", defaults.get("valid_from", TIMESTAMP))
        valid_until = entry.get("valid_until", defaults.get("valid_until"))
        ind = {
            "id": ind_id,
            "type": "indicator",
            "spec_version": "2.1",
            "created": TIMESTAMP,
            "modified": TIMESTAMP,
            "revoked": entry.get("revoked", False),
            "lang": "en",
            "name": value,
            "description": desc,
            "pattern": pattern,
            "pattern_type": "stix",
            "valid_from": valid_from,
            "valid_until": valid_until,
            "x_ic_observable_types": [obs_type],
            "x_ic_collection_ref": entry.get("x_ic_collection_ref", col_id),
            "x_ic_deprecated": False,
        }
        self.indicators.setdefault(col_id, {})[ind_id] = ind
        return ind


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
            if path == "/_test/writes":
                with store.lock:
                    self._json(
                        200,
                        {"writes": list(store.writes), "requests": dict(store.requests)},
                    )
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
            elif path == "/v2/inthreat/ioc-collections":
                self._list_ioc_collections(query)
            elif path.startswith("/v2/inthreat/ioc-collections/") and path.endswith("/indicators"):
                col_id = path[len("/v2/inthreat/ioc-collections/") : -len("/indicators")]
                self._list_collection_indicators(col_id, query)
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

            if path == "/_test/seed":
                data = self._json_body()
                comm = data.get("community_uuid", DEFAULT_COMMUNITY)
                with store.lock:
                    col = store.collection_by_name(data["name"], comm) or store.create_collection(
                        data["name"], data.get("description", ""), comm
                    )
                    for entry in data.get("indicators", []):
                        store.add_indicator(col["id"], entry, {})
                    for idx in range(data.get("bulk_domains", 0)):
                        store.add_indicator(col["id"], {"value": f"d{idx:04d}.bulk.example"}, {})
                self._json(200, {"collection_id": col["id"], "community_uuid": comm})
                return

            if path in ("/jsons", "/api/v1/intake-http/jsons"):
                self._handle_intake_jsons(path)
                return

            if not self._bearer_ok():
                return

            if path == "/v2/inthreat/ioc-collections":
                self._create_ioc_collection()
            elif path.startswith("/v2/inthreat/ioc-collections/") and path.endswith("/indicators"):
                col_id = path[len("/v2/inthreat/ioc-collections/") : -len("/indicators")]
                self._create_collection_indicators(col_id)
            else:
                self._json(404, {"message": f"Not found: {path}"})

        def do_PUT(self) -> None:
            parsed = urlsplit(self.path)
            path = parsed.path.rstrip("/") or "/"
            if not self._bearer_ok():
                return
            m = re.fullmatch(
                r"/v2/inthreat/ioc-collections/([^/]+)/indicators/([^/]+)", path
            )
            if m:
                self._update_collection_indicator(m.group(1), m.group(2))
                return
            self._json(404, {"message": f"Not found: {path}"})

        def do_DELETE(self) -> None:
            with store.lock:
                store.writes.append(f"DELETE {self.path}")
            self._json(405, {"message": "DELETE is not expected in additive-only v0.3.0"})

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

        # --- IOC Collections (additive-only) ---
        def _list_ioc_collections(self, query: dict[str, list[str]]) -> None:
            term = query.get("term", [None])[0]
            if term == "tenzir-fault-col-204":
                self._empty_204()
                return
            if term == "tenzir-fault-null-col-id":
                self._json(200, {"items": [{"id": None, "name": "tenzir-fault-null-col-id"}], "total": 1})
                return
            comm_filter = query.get("match[community_uuid]", [None])[0]
            limit = int(query.get("limit", ["20"])[0])
            offset = int(query.get("offset", ["0"])[0])
            with store.lock:
                cols = sorted(
                    store.collections.values(),
                    key=lambda c: (c["name"], c["community_uuid"]),
                )
                if term:
                    cols = [c for c in cols if term.lower() in c["name"].lower()]
                if comm_filter:
                    allowed = set(comm_filter.split(","))
                    cols = [c for c in cols if c["community_uuid"] in allowed]
                total = len(cols)
                page = cols[offset : offset + limit]
            self._json(200, {"items": page, "total": total})

        def _create_ioc_collection(self) -> None:
            data = self._json_body()
            name = data.get("name")
            if not name:
                self._json(400, {"message": "name is required"})
                return
            with store.lock:
                store.writes.append(f"POST /ioc-collections ({name})")
                if name == "tenzir-fault-wrong-target-create":
                    wrong = store.create_collection(
                        "wrong-customer-collection", "", "00000000-0000-0000-0000-000000009999"
                    )
                    self._json(201, wrong)
                    return
                if name == "tenzir-fault-nonempty-created":
                    col = store.create_collection(name, data.get("description", ""), data.get("community_uuid"))
                    store.add_indicator(col["id"], {"value": "preexisting.example.com"}, {})
                    self._json(201, col)
                    return
                col = store.create_collection(name, data.get("description", ""), data.get("community_uuid"))
            self._json(201, col)

        def _list_collection_indicators(
            self, col_id: str, query: dict[str, list[str]]
        ) -> None:
            limit = int(query.get("limit", ["20"])[0])
            offset = int(query.get("offset", ["0"])[0])
            with store.lock:
                col = store.collections.get(col_id)
                if col is None:
                    self._json(404, {"message": f"Unknown IOC collection: {col_id}"})
                    return
                inds = sorted(store.indicators.get(col_id, {}).values(), key=lambda i: i["id"])
                name = col["name"]
                if name == "tenzir-fault-ind-204":
                    self._empty_204()
                    return
                if name == "tenzir-fault-missing-total":
                    self._json(200, {"items": inds[:1], "has_more": True})
                    return
                if name == "tenzir-fault-contradictory-has-more":
                    self._json(200, {"items": inds[:1], "total": 1, "has_more": True})
                    return
                if name == "tenzir-fault-null-ind-id":
                    bad = [dict(inds[0]), {**inds[1], "id": None}]
                    self._json(200, {"items": bad, "total": 2, "has_more": False})
                    return
                if name == "tenzir-fault-overlapping":
                    self._json(200, {"items": inds[:1], "total": 2, "has_more": offset + 1 < 2})
                    return
                total = len(inds)
                page = inds[offset : offset + limit]
                if name == "tenzir-fault-truncated":
                    total = total + 5
            self._json(
                200,
                {"items": page, "total": total, "has_more": offset + len(page) < total},
            )

        def _create_collection_indicators(self, col_id: str) -> None:
            data = self._json_body()
            indicators = data.get("indicators")
            defaults = data.get("default_fields")
            if not isinstance(indicators, list) or not isinstance(defaults, dict):
                self._json(400, {"message": "indicators (list) and default_fields (object) are required"})
                return
            if len(indicators) == 0 or len(indicators) > 100:
                self._json(400, {"message": "indicators must contain between 1 and 100 items"})
                return
            with store.lock:
                col = store.collections.get(col_id)
                if col is None:
                    self._json(404, {"message": "Unknown IOC collection"})
                    return
                cname = col["name"]
                if cname == "tenzir-fault-echo-400":
                    auth = self.headers.get("Authorization", "")
                    self._json(400, {"message": f"Rejected request with auth={auth}"})
                    return
                if cname == "tenzir-fault-empty-create":
                    store.writes.append("POST /ioc-collections/<id>/indicators [empty]")
                    self._json(200, {"items": [], "total": 0})
                    return
                if cname == "tenzir-fault-post-204":
                    store.writes.append("POST /ioc-collections/<id>/indicators [204]")
                    self._empty_204()
                    return
                if cname == "tenzir-fault-wrong-type-create":
                    store.writes.append("POST /ioc-collections/<id>/indicators [wrong-type]")
                    v = indicators[0]["value"]
                    wrong = store.add_indicator(
                        col_id,
                        {"value": v, "pattern": f"[file:name = '{v}']", "observable_type": "file"},
                        defaults,
                    )
                    self._json(200, {"items": [wrong], "total": 1})
                    return
                if cname == "tenzir-fault-revoked-create":
                    store.writes.append("POST /ioc-collections/<id>/indicators [revoked]")
                    rev = store.add_indicator(col_id, {**indicators[0], "revoked": True}, defaults)
                    self._json(200, {"items": [rev], "total": 1})
                    return
                if cname == "tenzir-fault-string-revoked":
                    store.writes.append("POST /ioc-collections/<id>/indicators [string-revoked]")
                    bad = store.add_indicator(col_id, {**indicators[0], "revoked": "true"}, defaults)
                    self._json(200, {"items": [bad], "total": 1})
                    return
                if cname == "tenzir-fault-bare-id":
                    store.writes.append("POST /ioc-collections/<id>/indicators [bare-id]")
                    bad = store.add_indicator(col_id, {**indicators[0], "id": "indicator--"}, defaults)
                    self._json(200, {"items": [bad], "total": 1})
                    return
                if cname == "tenzir-fault-expired-create":
                    store.writes.append("POST /ioc-collections/<id>/indicators [expired]")
                    bad = store.add_indicator(
                        col_id, {**indicators[0], "valid_until": "2020-01-01T00:00:00Z"}, defaults
                    )
                    self._json(200, {"items": [bad], "total": 1})
                    return
                if cname == "tenzir-fault-wrong-col-ref":
                    store.writes.append("POST /ioc-collections/<id>/indicators [wrong-col-ref]")
                    bad = store.add_indicator(
                        col_id,
                        {**indicators[0], "x_ic_collection_ref": "ioc-collection--00000000-0000-4000-8000-999999999999"},
                        defaults,
                    )
                    self._json(200, {"items": [bad], "total": 1})
                    return
                if cname == "tenzir-fault-dup-match-create":
                    store.writes.append("POST /ioc-collections/<id>/indicators [dup]")
                    d1 = store.add_indicator(col_id, {**indicators[0], "id_salt": "-a"}, defaults)
                    d2 = store.add_indicator(col_id, {**indicators[0], "id_salt": "-b"}, defaults)
                    self._json(200, {"items": [d1, d2], "total": 2})
                    return
                if cname == "tenzir-fault-stale-meta-create":
                    store.writes.append("POST /ioc-collections/<id>/indicators [stale-meta]")
                    stale = store.add_indicator(col_id, {**indicators[0], "description": "wrong-desc"}, defaults)
                    self._json(200, {"items": [stale], "total": 1})
                    return
                if cname in ("tenzir-fault-id-collision-existing", "tenzir-fault-email-id-collision"):
                    store.writes.append("POST /ioc-collections/<id>/indicators [id-collision-existing]")
                    existing_id = next(iter(store.indicators[col_id]))
                    obs_type, pattern = _classify_ioc(indicators[0]["value"])
                    colliding = {
                        "id": existing_id,
                        "type": "indicator",
                        "spec_version": "2.1",
                        "created": TIMESTAMP,
                        "modified": TIMESTAMP,
                        "revoked": False,
                        "name": indicators[0]["value"],
                        "pattern": pattern,
                        "pattern_type": "stix",
                        "valid_from": TIMESTAMP,
                        "x_ic_observable_types": [obs_type],
                        "x_ic_collection_ref": col_id,
                    }
                    self._json(200, {"items": [colliding], "total": 1})
                    return
                if cname == "tenzir-fault-id-collision-batch":
                    store.writes.append("POST /ioc-collections/<id>/indicators [id-collision-batch]")
                    shared_id = "indicator--12345678-1234-4234-8234-123456789abc"
                    items_out = []
                    for entry in indicators:
                        obs_type, pattern = _classify_ioc(entry["value"])
                        items_out.append({
                            "id": shared_id,
                            "type": "indicator",
                            "spec_version": "2.1",
                            "created": TIMESTAMP,
                            "modified": TIMESTAMP,
                            "revoked": False,
                            "name": entry["value"],
                            "pattern": pattern,
                            "pattern_type": "stix",
                            "valid_from": TIMESTAMP,
                            "x_ic_observable_types": [obs_type],
                            "x_ic_collection_ref": col_id,
                        })
                    self._json(200, {"items": items_out, "total": len(items_out)})
                    return
                if cname == "tenzir-fault-commit-then-503":
                    store.writes.append("POST /ioc-collections/<id>/indicators [commit-503]")
                    salt = "-first" if not store.commit_503_done else "-replay"
                    ind = store.add_indicator(col_id, {**indicators[0], "id_salt": salt}, defaults)
                    if not store.commit_503_done:
                        store.commit_503_done = True
                        self._json(503, {"message": "Temporary error after commit"})
                    else:
                        self._json(200, {"items": [ind], "total": 1})
                    return
                store.writes.append(f"POST /ioc-collections/<id>/indicators ({len(indicators)})")
                created = []
                for entry in indicators:
                    if not entry.get("value"):
                        self._json(400, {"message": "indicator value is required"})
                        return
                    desc = entry.get("description")
                    if desc is not None and len(desc) > 500:
                        self._json(400, {"message": "description exceeds 500 characters"})
                        return
                    created.append(store.add_indicator(col_id, entry, defaults))
            self._json(200, {"items": created, "total": len(created)})

        def _update_collection_indicator(self, col_id: str, ind_id: str) -> None:
            data = self._json_body()
            with store.lock:
                col = store.collections.get(col_id)
                ind = store.indicators.get(col_id, {}).get(ind_id)
                if col is None or ind is None:
                    self._json(404, {"message": "Unknown collection or indicator"})
                    return
                if col["name"] == "tenzir-fault-echo-400":
                    auth = self.headers.get("Authorization", "")
                    self._json(400, {"message": f"Rejected update with auth={auth}"})
                    return
                if col["name"] == "tenzir-fault-put-204":
                    store.writes.append("PUT /ioc-collections/<id>/indicators/<id> [204]")
                    self._empty_204()
                    return
                if col["name"] == "tenzir-fault-revoked-put":
                    store.writes.append("PUT /ioc-collections/<id>/indicators/<id> [revoked]")
                    bad = {**ind, "description": data.get("description", ind["description"]), "revoked": True}
                    self._json(200, bad)
                    return
                store.writes.append("PUT /ioc-collections/<id>/indicators/<id>")
                for field in ("description", "valid_from", "valid_until"):
                    if field in data:
                        ind[field] = data[field]
                ind["modified"] = TIMESTAMP
                updated = dict(ind)
            self._json(200, updated)

        # --- Helpers ---
        def _bearer_ok(self) -> bool:
            with store.lock:
                store.requests[self.command] = store.requests.get(self.command, 0) + 1
            auth = self.headers.get("Authorization")
            if auth in (f"Bearer {API_KEY}", f"Bearer {SENTINEL_API_KEY}"):
                if auth == f"Bearer {SENTINEL_API_KEY}" and not self._is_echo_400_request():
                    self._json(401, {"message": f"Invalid API key: {auth}"})
                    return False
                return True
            self._json(401, {"message": f"Invalid API key: {auth}"})
            return False

        def _is_echo_400_request(self) -> bool:
            parsed = urlsplit(self.path)
            if "tenzir-fault-echo-400" in parsed.query:
                return True
            with store.lock:
                for col in store.collections.values():
                    if col["name"] == "tenzir-fault-echo-400" and col["id"] in parsed.path:
                        return True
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
