"""Synthetic Okta System Log API that pages through events with Link headers.

Like Okta, the server answers a polling request (no `until`) with an endless
chain of `next` links, including on empty pages, and a bounded request (with
`until`) with a last page that has no `next` link. The first request for the
last page of a bounded request exceeds the rate limit, like Okta's HTTP 429
without a `Retry-After` header.
"""

import json
import threading
import time
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlencode, urlsplit

from tenzir_test import FixtureHandle, fixture

PATH = "/api/v1/logs"
TOKEN = "synthetic-api-token"


def event(n: int) -> dict:
    return {
        "uuid": f"00000000-0000-4000-8000-00000000000{n}",
        "published": f"2026-11-01T00:00:0{n}.000Z",
        "eventType": "user.session.start",
        "displayMessage": "User login to Okta",
        "severity": "INFO",
        "actor": {"id": f"00u00000000000000{n}", "type": "User"},
        "outcome": {"result": "SUCCESS", "reason": None},
    }


# Polling pages by cursor. Okta answers with empty pages and a `next` link once
# a poller caught up. New events can arrive on any later page.
POLLING = {None: [event(1), event(2)], "4": [event(3)]}
# Bounded pages by cursor. The last page has no `next` link.
BOUNDED = {None: [event(1), event(2)], "1": [event(3)]}


@dataclass(frozen=True)
class RequestAssertions:
    authorization: str = f"SSWS {TOKEN}"
    since: str | None = None
    until: str | None = None
    # Minimum number of requests, to prove that empty pages don't end polling.
    min_requests: int = 1
    # Exact number of requests for bounded requests.
    requests: int | None = None
    # Minimum seconds between consecutive requests.
    min_gap: float = 0.0


@fixture(name="okta_api", assertions=RequestAssertions)
def okta_api() -> FixtureHandle:
    requests = []
    limited = set()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlsplit(self.path)
            params = parse_qs(url.query)
            requests.append((time.monotonic(), url.path, params, dict(self.headers)))
            cursor = params.get("after", [None])[0]
            bounded = "until" in params
            if url.path != PATH:
                self.reply(404, {"errorCode": "E0000022", "errorSummary": "Not found"})
                return
            if self.headers.get("Authorization") not in (f"SSWS {TOKEN}", f"Bearer {TOKEN}"):
                self.reply(401, {"errorCode": "E0000011", "errorSummary": "Invalid token provided"})
                return
            if bounded and cursor == "1" and params["until"][0] not in limited:
                limited.add(params["until"][0])
                self.reply(
                    429,
                    {"errorCode": "E0000047", "errorSummary": "API call exceeded rate limit due to too many requests."},
                    headers={"X-Rate-Limit-Remaining": "0", "X-Rate-Limit-Reset": str(int(time.time()) + 1)},
                )
                return
            base = f"http://{self.headers['Host']}{PATH}"
            links = [f'<{base}?{url.query}>; rel="self"']
            if bounded:
                events = BOUNDED.get(cursor, [])
                following = "1" if cursor is None else None
            else:
                events = POLLING.get(cursor, [])
                following = str(int(cursor or 0) + 1)
            if following is not None:
                query = {k: v[0] for k, v in params.items() if k not in ("since", "after")}
                if bounded:
                    query["since"] = params["since"][0]
                query["after"] = following
                links.append(f'<{base}?{urlencode(query)}>; rel="next"')
            self.reply(200, events, headers={"Link": links})

        def reply(self, status, body, headers=None):
            data = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            for name, value in (headers or {}).items():
                for item in value if isinstance(value, list) else [value]:
                    self.send_header(name, item)
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    def assert_test(*, assertions: RequestAssertions, **kwargs):
        assert requests, "expected at least one request"
        if assertions.requests is not None:
            assert len(requests) == assertions.requests, [r[2] for r in requests]
        assert len(requests) >= assertions.min_requests, [r[2] for r in requests]
        for _, path, params, headers in requests:
            assert path == PATH, path
            assert headers["Authorization"] == assertions.authorization, headers
            assert params["limit"] == ["1000"], params
            assert params.get("until") == ([assertions.until] if assertions.until else None), params
        first = requests[0][2]
        assert first.get("since") == ([assertions.since] if assertions.since else None), first
        assert "after" not in first, first
        gaps = [b[0] - a[0] for a, b in zip(requests, requests[1:])]
        assert all(gap >= assertions.min_gap for gap in gaps), gaps

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()

    def teardown():
        server.shutdown()
        server.server_close()
        worker.join()

    return FixtureHandle(
        env={
            "OKTA_URL": f"http://127.0.0.1:{server.server_port}",
            "OKTA_API_TOKEN": TOKEN,
        },
        teardown=teardown,
        hooks={"assert_test": assert_test},
    )
