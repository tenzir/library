"""Exercise the package's lookup keys without a deployed OSINT context."""

import json
import os
import re
from pathlib import Path

package = Path(os.environ["TENZIR_PACKAGE_ROOT"])
operator = (package / "operators/osint/enrich.tql").read_text().split("---", 2)[2]
# Substitute only the remote lookup. Echo every requested key as a hit so
# the test observes missing, extra and incorrect lookups.
operator = re.sub(
    r'context_enrich \$context_name,\s*key=([^,]+),\s*into=osint,\s*mode="append"',
    r'osint = [...osint?, {value: \1}]',
    operator,
)
assert "context_enrich" not in operator
source = """
from {class_uid: 4015, dns_zone: "zone.example", query: {hostname: "ignore.example"}},
     {class_uid: 4003, dns_zone: "ignore.example", query: {hostname: "host.example"}},
     {class_uid: 4015, query: {hostname: "ignore.example"}}
category_uid = 4
metadata = {profiles: ["network_proxy"]}
"""
result = Executor.from_env(os.environ).run(source + operator + "\nwrite_ndjson")
assert result.returncode == 0 and not result.stderr, result.stderr.decode()
rows = [json.loads(line) for line in result.stdout.splitlines()]
assert len(rows) == 3
for row in rows:
    expected = row.get("dns_zone") if row["class_uid"] == 4015 else "host.example"
    assert row.get("osint") == ([{"value": expected}] if expected else None), row
    assert ("osint" in row["metadata"]["profiles"]) == bool(expected), row
print("DNS lookups use the query hostname for 4003 and the zone for 4015.")
