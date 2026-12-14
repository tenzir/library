# Exercise the rule-change branch of the routing example with real file input
# and output. Replace the scheduled TAXII source with a deterministic local
# export and redirect the output paths; leave the transformations and the
# sinks unchanged.
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

package = Path(os.environ["TENZIR_PACKAGE_ROOT"])
example = (package / "examples" / "route-new-rules.tql").read_text()
pipeline = example[example.index("every 1h {"):].strip()
assert pipeline in (package / "README.md").read_text(), "README example drifted"
assert 'credential=secret("TRUEPATTERN_CREDENTIAL"),' in pipeline
assert "added_after=now() - 2h" in pipeline
# The poll ends with the closing brace of `every`; everything after it routes.
poll, routing = pipeline.split("\n}\n", 1)
assert poll.endswith("  truepattern::latest"), poll
routing = "truepattern::latest\n" + routing

CHANGE = "extension-definition--422c6358-6f21-47af-b18a-0eaf14d7f839"
TOPLEVEL = "extension-definition--7befab2b-2eb1-48d2-ae7c-bd77457ee4e5"
# The published value sets, plus a scope outside them.
scopes = [
    "lifecycle", "logic-fix", "coverage-extension", "fp-tuning",
    "indicator-refresh", "data-source-change", "alert-output", "performance",
    "classification", "documentation", "housekeeping", "unclear", "precision",
]
impacts = ["negligible", "low", "medium", "high", "critical"]
kept_scopes = {"logic-fix", "coverage-extension", "fp-tuning"}
kept_impacts = {"high", "critical"}

records = []
expected = set()


def add(name, keep, format="splunk", **properties):
    record = {
        "type": "indicator",
        "id": f"indicator--{name}",
        "name": f"Synthetic {name}",
        "created": "2026-12-01T00:00:00Z",
        "modified": "2026-12-08T00:00:00Z",
        "pattern_type": format,
        "pattern": "Synthetic rule text",
        "description": "Detects synthetic activity.",
    } | properties
    records.append(record)
    if keep:
        expected.add(record["id"])
    return record


def extension(scope, impact):
    change = {"extension_type": "property-extension", "summary": "Synthetic change."}
    if scope:
        change["scope"] = scope
    if impact:
        change["impact"] = impact
    return {"extensions": {CHANGE: change}}


# Every combination of scope and impact, stated in the property extension.
for scope in scopes:
    for impact in impacts:
        keep = scope in kept_scopes and impact in kept_impacts
        add(f"{scope}-{impact}", keep, **extension(scope, impact))
# The filter applies to every rule format, Sigma included.
for format in ["sigma", "kql", "yara", "future-format"]:
    add(f"format-{format}", True, format=format, **extension("logic-fix", "high"))
# The top-level properties count; the description prefix alone does not.
add(
    "toplevel", True,
    x_truepattern_change_scope="fp-tuning",
    x_truepattern_change_impact="critical",
    extensions={TOPLEVEL: {"extension_type": "toplevel-property-extension"}},
)
add(
    "prefix", False,
    description="Scope: coverage-extension | Impact: high\nChange: Synthetic change.\n\nDetects synthetic activity.",
)
# Events without both tags never pass, and a value only counts under its tag.
add("new-rule", False)
add("scope-only", False, **extension("logic-fix", None))
add("impact-only", False, **extension(None, "critical"))
add("swapped", False, **extension("high", "logic-fix"))
# Only the latest version of a rule decides.
add("superseded", False, modified="2026-12-07T00:00:00Z", **extension("logic-fix", "critical"))
add("superseded", False, **extension("logic-fix", "low"))

with TemporaryDirectory() as directory:
    root = Path(directory)
    source = root / "rules.ndjson"
    source.write_text("".join(json.dumps(record) + "\n" for record in records))
    routing = routing.replace("/var/lib/tenzir/truepattern/rule-changes/", f"{root}/output/")
    routing = routing.replace("/var/lib/tenzir/truepattern/rules/", f"{root}/rules/")
    body = f'from_file "{source}" {{ read_ndjson }}\n' + routing
    executor = Executor.from_env(os.environ)
    # A second poll must create new files rather than overwrite the first poll.
    for run in range(1, 3):
        result = executor.run(body)
        assert result.returncode == 0, result.stderr.decode()
        assert not result.stderr, result.stderr.decode()
        assert not result.stdout, result.stdout.decode()
        routed = []
        for path in (root / "output").glob("*.ndjson"):
            for line in path.read_text().splitlines():
                event = json.loads(line)
                tags = {tag["name"]: tag["value"] for tag in event["metadata"]["tags"]}
                assert tags["rule_change_scope"] in kept_scopes, tags
                assert tags["rule_change_impact"] in kept_impacts, tags
                assert event["osint"][0]["detection_pattern"] == "Synthetic rule text", event
                routed.append(event["osint"][0]["external_uid"])
        assert sorted(routed) == sorted(list(expected) * run), routed

for scope in scopes:
    kept = [impact for impact in impacts if f"indicator--{scope}-{impact}" in expected]
    print(f"{scope}: {', '.join(kept) if kept else 'dropped'}")
print("sigma and other formats: kept")
print("top-level properties: kept")
print("description prefix alone: dropped")
print("new rules, single tags, values under the wrong tag: dropped")
print("superseded versions: dropped")
print("repeated polls: separate files")
