# fixtures: [sekoia_api]
# timeout: 30

# Verifies HTTP 401 fails cleanly and an echoed Bearer sentinel in the remote
# error body never leaks into stdout or stderr.
import os

executor = Executor.from_env(os.environ)
sentinel = os.environ["SEKOIA_SENTINEL_API_KEY"]

res = executor.run(
    '''
sekoia::alerts::fetch api_key=env("SEKOIA_SENTINEL_API_KEY"),
  url=env("SEKOIA_URL")
'''
)
assert res.returncode != 0, "expected 401 failure"
combined = res.stdout + res.stderr
assert sentinel.encode() not in combined, combined.decode(errors="replace")
assert b"401" in res.stderr, res.stderr.decode(errors="replace")
print("alerts 401 redaction: sentinel absent from stdout and stderr")
