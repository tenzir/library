"""Exercise the Okta example's quality checks without contacting its source or sinks."""

import json
import os
from pathlib import Path

example = Path(os.environ["TENZIR_PACKAGE_ROOT"]) / "examples/quarantine-ocsf-quality.tql"
checks = example.read_text().split("okta::ocsf::normalize\n", 1)[1].split("if metadata?", 1)[0]
source = """
from {class_uid: 3006, activity_id: 3, group: {name: "ops"}, users: [{name: "Alice"}]},
     {class_uid: 3006, activity_id: 5, group: {name: "ops"}, users: []},
     {class_uid: 3006, activity_id: 4, users: [{name: "Bob"}]},
     {class_uid: 3007, activity_id: 8}
src_endpoint.ip = 192.0.2.1
"""
result = Executor.from_env(os.environ).run(source + checks + "\nwrite_ndjson")
assert result.returncode == 0 and not result.stderr, result.stderr.decode()
rows = [json.loads(line) for line in result.stdout.splitlines()]
assert len(rows) == 4
assert {
    row["activity_id"]: [tag["value"] for tag in (row.get("metadata") or {}).get("tags") or []]
    for row in rows
} == {3: [], 5: [], 4: ["group.name"], 8: ["user.name"]}, rows
print("The Okta example checks group and user identities on their respective classes.")
