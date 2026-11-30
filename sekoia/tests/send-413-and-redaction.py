# fixtures: [sekoia_api]
# timeout: 30

# Verifies HTTP 413 fails cleanly and that an echoed intake-key sentinel in a
# 401 response body never appears in stdout or stderr.
import json
import os
import urllib.request

executor = Executor.from_env(os.environ)
base_url = os.environ["SEKOIA_URL"]
sentinel = os.environ["SEKOIA_SENTINEL_INTAKE_KEY"]

# 1. Invalid intake key supplied indirectly via env(): sentinel must not leak.
res_401 = executor.run(
    '''
from {seq: 1}
sekoia::send intake_key=env("SEKOIA_SENTINEL_INTAKE_KEY"),
  url=env("SEKOIA_URL"),
  parallel=1
'''
)
assert res_401.returncode != 0, "expected 401 failure"
combined = res_401.stdout + res_401.stderr
assert sentinel.encode() not in combined, combined.decode(errors="replace")
assert b"401" in res_401.stderr, res_401.stderr.decode(errors="replace")

# 2. HTTP 413 Payload Too Large fails the pipeline without retrying indefinitely.
req = urllib.request.Request(
    f"{base_url}/_test/intake/config",
    data=json.dumps({"reject_413_over_bytes": 10}).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req) as resp:
    assert resp.status == 200

res_413 = executor.run(
    '''
from {seq: 1, payload: "more-than-ten-bytes"}
sekoia::send intake_key=env("SEKOIA_INTAKE_KEY"),
  url=env("SEKOIA_URL"),
  parallel=1
'''
)
assert res_413.returncode != 0, "expected 413 failure"
assert b"413" in res_413.stderr, res_413.stderr.decode(errors="replace")
print("401 redaction: sentinel absent from stdout and stderr")
print("413 payload too large: pipeline failed cleanly")
