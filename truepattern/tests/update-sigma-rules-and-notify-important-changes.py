# Exercise the example against a local webhook. Replace the scheduled TAXII
# source with a deterministic local export, the webhook secret with a local
# listener, the rule file paths with temporary ones, and the catalog update,
# which needs the contexts of a deployment, with `discard`. Leave the other
# transformations and the sinks unchanged.
import json
import os
import threading
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

package = Path(os.environ["TENZIR_PACKAGE_ROOT"])
name = "update-sigma-rules-and-notify-important-changes.tql"
example = (package / "examples" / name).read_text()
pipeline = example[example.index('cron "'):].strip()
assert pipeline in (package / "README.md").read_text(), "README example drifted"
# The walk ends with the closing brace of `cron`; the notification follows.
walk, notification = pipeline.split("\n}\n", 1)
feed, *steps = walk.splitlines()[1:]
assert feed.strip() == 'truepattern::feed credential=secret("TRUEPATTERN_CREDENTIAL")', feed
# The notification is the rule update of `update-sigma-rules.tql` plus a tail.
update = (package / "examples" / "update-sigma-rules.tql").read_text()
update = update[update.index('cron "'):].strip().splitlines()[2:-1]


def operators(lines):
    lines = [line.strip() for line in lines]
    skipped = ["", "fork {", "}", "truepattern::latest"]
    return [line for line in lines if line not in skipped and not line.startswith("//")]


assert operators(update) == operators(steps), "rule update drifted from update-sigma-rules.tql"
body = "\n".join(steps) + "\n" + notification
assert body.count("truepattern::update_context") == 1
body = body.replace("truepattern::update_context", "discard")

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
notified_scopes = {"logic-fix", "coverage-extension", "fp-tuning"}
now = datetime.now(timezone.utc)


def days_ago(days):
    return (now - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


SIGMA = """title: Synthetic Sigma rule
id: 0d1b0a9e-6a55-4f6e-9a57-3a1c8f2b7d10
logsource:
    product: synthetic
detection:
    selection:
        field: value
    condition: selection
"""

records = []
expected = {}


def add(name, notify, format="splunk", **properties):
    record = {
        "type": "indicator",
        "id": f"indicator--{name}",
        "name": f"Synthetic {name}",
        "created": days_ago(60),
        "modified": days_ago(2),
        "pattern_type": format,
        "pattern": SIGMA if format == "sigma" else "Synthetic rule text",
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


# Every combination of scope and impact: both decide.
for scope in scopes:
    for impact in impacts:
        add(
            f"{scope}-{impact}", impact in notified_impacts and scope in notified_scopes,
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
# Only the latest version of a rule decides, and only when it is recent.
add("superseded", True, modified=days_ago(3), **extension("logic-fix", "critical"))
add("superseded", False, **extension("logic-fix", "low"))
add("old", False, modified=days_ago(45), **extension("logic-fix", "critical"))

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
    assert 'secret("WEBHOOK_URL")' in body
    body = body.replace('secret("WEBHOOK_URL")', f'"{url}"')
    body = body.replace("/var/lib/tenzir/truepattern/", f"{root}/")
    result = Executor.from_env(os.environ).run(f'from_file "{source}" {{ read_ndjson }}\n' + body)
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
    # The walk still writes the rule files.
    rules = (root / "sigma.yaml").read_text()
    assert "id: 0d1b0a9e-6a55-4f6e-9a57-3a1c8f2b7d10" in rules, rules
    assert (root / "sigma-windows-security.yaml").read_text().strip() == ""
server.shutdown()

for impact in impacts:
    if impact in notified_impacts:
        print(f"{impact}: notified for {', '.join(sorted(notified_scopes))}, silent for other scopes")
    else:
        print(f"{impact}: silent, in every scope")
print("sigma and other formats: notified")
print("top-level properties: notified")
print("description prefix alone: silent")
print("new rules, scope without impact, values under the wrong tag: silent")
print("superseded versions and changes older than 30 days: silent")
print("one request per update with name, change, and source")
print("sigma rule files: written")
