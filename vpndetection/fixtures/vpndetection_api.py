"""Synthetic VPNDetection API that records requests for assertions."""

import threading
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from tenzir_test import FixtureHandle, fixture

INPUTS = Path(__file__).parents[1] / "tests" / "inputs"
ANSWERS = {
    "/192.0.2.1": (200, "vpn.json"),
    "/2001:db8::1": (200, "tor.json"),
    "/192.0.2.3": (200, "no-vpn-flag.json"),
    "/192.0.2.4": (401, "invalid-key.json"),
}


@dataclass(frozen=True)
class RequestAssertions:
    paths: tuple[str, ...] = ()
    api_key: str | None = "synthetic-test-key"


@fixture(name="vpndetection_api", assertions=RequestAssertions)
def vpndetection_api() -> FixtureHandle:
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            requests.append((self.path, self.headers.get("X-Api-Key")))
            status, name = ANSWERS[self.path]
            body = (INPUTS / name).read_bytes()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    def assert_test(*, assertions: RequestAssertions, **kwargs):
        assert sorted(path for path, _ in requests) == sorted(assertions.paths), (
            requests
        )
        assert {key for _, key in requests} == {assertions.api_key}, requests

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()

    def teardown():
        server.shutdown()
        server.server_close()
        worker.join()

    return FixtureHandle(
        env={"VPNDETECTION_TEST_URL": f"http://127.0.0.1:{server.server_port}"},
        teardown=teardown,
        hooks={"assert_test": assert_test},
    )
