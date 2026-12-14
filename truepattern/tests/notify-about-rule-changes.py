# Exercise the example's notification branch against a local webhook. Replace
# the scheduled TAXII source with a deterministic local export, the webhook
# secret with a local listener, and the archive path with a temporary one;
# leave the transformations and the sinks unchanged.
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

package = Path(os.environ["TENZIR_PACKAGE_ROOT"])
example = (package / "examples" / "notify-about-rule-changes.tql").read_text()
pipeline = example[example.index("every 1h {"):].strip()
assert pipeline in (package / "README.md").read_text(), "README example drifted"
assert 'credential=secret("TRUEPATTERN_CREDENTIAL"),' in pipeline
assert "added_after=now() - 2h" in pipeline
# The poll ends with the closing brace of `every`; everything after it routes.
poll, routing = pipeline.split("\n}\n", 1)
steps = [line.strip() for line in poll.splitlines()[2:]]
assert steps == ["truepattern::latest"], steps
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
notified_impacts = {"high", "critical"}

records = []
expected = {}


def add(name, notify, format="splunk", **properties):
    record = {
        "type": "indicator",
        "id": f"indicator--{name}",
        "name": f"Synthetic {name}",
        "created": "2026-12-01T00:00:00Z",
        "modified": "2026-12-08T00:00:00Z",
        "pattern_type": format,
        "pattern": "Synthetic rule text",
        "description": "Detects synthetic activity.",
        "external_references": [
            {"source_name": "rule-source", "url": f"https://example.com/rules/{name}.yml"},
        ],
    } | properties
    records.append(record)
    if notify:
        expected[record["name"]] = record
    else:
        expected.pop(record["name"], None)
    return record


def extension(scope, impact):
    change = {"extension_type": "property-extension", "summary": "Synthetic change."}
    if scope:
        change["scope"] = scope
    if impact:
        change["impact"] = impact
    return {"extensions": {CHANGE: change}}


def prefix(scope, impact):
    return f"Scope: {scope} | Impact: {impact}\nChange: Synthetic change.\n\nDetects synthetic activity."


# Every combination of scope and impact: only the impact decides.
for scope in scopes:
    for impact in impacts:
        add(
            f"{scope}-{impact}", impact in notified_impacts,
            description=prefix(scope, impact), **extension(scope, impact),
        )
# The notification covers every rule format, Sigma included.
for format in ["sigma", "kql", "yara", "future-format"]:
    add(f"format-{format}", True, format=format, **extension("logic-fix", "high"))
# The top-level properties count; the description prefix alone does not.
add(
    "toplevel", True,
    x_truepattern_change_scope="fp-tuning",
    x_truepattern_change_impact="critical",
    extensions={TOPLEVEL: {"extension_type": "toplevel-property-extension"}},
)
add("prefix", False, description=prefix("coverage-extension", "high"))
# Events without the impact tag never notify, and a value only counts under
# its tag.
add("new-rule", False)
add("scope-only", False, **extension("logic-fix", None))
add("swapped", False, **extension("high", "logic-fix"))
# Only the latest version of a rule decides.
add("superseded", True, modified="2026-12-07T00:00:00Z", **extension("logic-fix", "critical"))
add("superseded", False, **extension("logic-fix", "low"))

received = []


class Webhook(BaseHTTPRequestHandler):
    def do_POST(self):
        received.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), Webhook)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/hook"

with TemporaryDirectory() as directory:
    root = Path(directory)
    source = root / "rules.ndjson"
    source.write_text("".join(json.dumps(record) + "\n" for record in records))
    assert 'secret("TRUEPATTERN_WEBHOOK_URL")' in routing
    routing = routing.replace('secret("TRUEPATTERN_WEBHOOK_URL")', f'"{url}"')
    routing = routing.replace("/var/lib/tenzir/truepattern/rules/", f"{root}/rules/")
    body = f'from_file "{source}" {{ read_ndjson }}\n' + routing
    result = Executor.from_env(os.environ).run(body)
    assert result.returncode == 0, result.stderr.decode()
    assert not result.stderr, result.stderr.decode()
    assert not result.stdout, result.stdout.decode()
    # Every message is one request with the rule name, the first paragraph of
    # the description, and the upstream rule.
    texts = sorted(message["text"] for message in received)
    assert all(list(message) == ["text"] for message in received), received
    wanted = sorted(
        "\n".join([
            record["name"],
            record["description"].split("\n\n")[0],
            record["external_references"][0]["url"],
        ])
        for record in expected.values()
    )
    assert texts == wanted, (texts, wanted)
    # All rule versions continue past the notification branch.
    archived = [
        json.loads(line)["osint"][0]["external_uid"]
        for path in (root / "rules").glob("*.ndjson")
        for line in path.read_text().splitlines()
    ]
    assert sorted(archived) == sorted({record["id"] for record in records}), archived
server.shutdown()

for impact in impacts:
    print(f"{impact}: {'notified' if impact in notified_impacts else 'silent'}, in every scope")
print("sigma and other formats: notified")
print("top-level properties: notified")
print("description prefix alone: silent")
print("new rules, scope without impact, values under the wrong tag: silent")
print("superseded versions: silent")
print("one request per update with name, change, and source")
print("all rule versions: archived")
