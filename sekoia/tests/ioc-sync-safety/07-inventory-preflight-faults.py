# timeout: 30

# Runs all inventory-preflight fault collections (truncated, missing total,
# contradictory has_more, null indicator ID, null collection ID, overlapping
# pages, non-boolean revoked, duplicate active) and asserts EVERY one fails
# before issuing any write.
import os

executor = Executor.from_env(os.environ)

cases = [
    ("tenzir-fault-truncated", "returned 0 items at offset 1, expected 1"),
    ("tenzir-fault-missing-total", "missing a non-negative integer `total`"),
    ("tenzir-fault-contradictory-has-more", "has_more=true with 1 of 1"),
    ("tenzir-fault-null-ind-id", "missing or malformed UUIDs"),
    ("tenzir-fault-null-col-id", "missing or malformed UUIDs"),
    ("tenzir-fault-overlapping", "distinct IDs across 2 items"),
    ("tenzir-fault-string-revoked-list", "non-boolean `revoked`"),
    ("tenzir-duplicate-active", "contains 2 active indicators"),
]

for col, expected_msg in cases:
    res = executor.run(
        f'''
from {{domain: "dup.example.com"}}
sekoia::ioc::sync api_key=env("SEKOIA_API_KEY"),
  url=env("SEKOIA_URL"),
  collection="{col}",
  community_uuid="00000000-0000-0000-0000-000000000001",
  type="domain",
  value=domain
'''
    )
    assert res.returncode != 0, f"{col} unexpectedly succeeded"
    err = res.stderr.decode(errors="replace")
    assert expected_msg in err, f"{col}: expected {expected_msg!r} in {err!r}"
    print(f"{col}: rejected before writes")
