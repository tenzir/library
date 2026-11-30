# fixtures: [sekoia_api]
# timeout: 30

# Verifies HTTP 400 echoing the incoming Authorization header never leaks the
# credential sentinel into stdout, stderr, or result events.
import json
import os
import urllib.request

executor = Executor.from_env(os.environ)
base_url = os.environ["SEKOIA_URL"]
sentinel = os.environ["SEKOIA_SENTINEL_API_KEY"]

req = urllib.request.Request(
    f"{base_url}/_test/seed",
    data=json.dumps({
        "name": "tenzir-fault-echo-400",
        "community_uuid": "00000000-0000-0000-0000-000000000001",
        "indicators": [{"value": "existing.example.com", "description": "old"}],
    }).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req) as resp:
    assert resp.status == 200

res = executor.run(
    '''
from {domain: "existing.example.com", info: "new"},
  {domain: "brand-new.example.com", info: "fresh"}
sekoia::ioc::sync api_key=env("SEKOIA_SENTINEL_API_KEY"),
  url=env("SEKOIA_URL"),
  collection="tenzir-fault-echo-400",
  community_uuid="00000000-0000-0000-0000-000000000001",
  type="domain",
  value=domain,
  description=info,
  parallel=1
sort value
'''
)
assert res.returncode == 0, res.stderr.decode(errors="replace")
combined = res.stdout + res.stderr
assert sentinel.encode() not in combined, combined.decode(errors="replace")
assert b"Sekoia API rejected the create request" in res.stdout, res.stdout.decode()
assert b"Sekoia API rejected the update request" in res.stdout, res.stdout.decode()
print("ioc::sync 400 error body redaction: sentinel absent from stdout, stderr, and result events")
