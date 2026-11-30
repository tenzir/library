# fixtures: []
# timeout: 30

# Install smoke test: extracts the released `stix/v0.0.1` tag from Git into an
# isolated package directory alongside `sekoia` (never using the sibling `stix`
# working tree) and verifies `sekoia::ocsf::normalize` + `ocsf_cast` succeed.
import os
import subprocess
import tarfile
import tempfile
from pathlib import Path

package_root = Path(os.environ["TENZIR_PACKAGE_ROOT"])
repo_root = package_root.parent

with tempfile.TemporaryDirectory() as tmp:
    tmp_path = Path(tmp)
    archive = tmp_path / "stix-v0.0.1.tar"
    subprocess.run(
        [
            "git",
            "-C",
            str(repo_root),
            "archive",
            "--format=tar",
            "-o",
            str(archive),
            "stix/v0.0.1",
            "stix",
        ],
        check=True,
    )
    pkgs_dir = tmp_path / "pkgs"
    pkgs_dir.mkdir()
    with tarfile.open(archive) as tf:
        tf.extractall(pkgs_dir, filter="data")
    assert (pkgs_dir / "stix" / "package.yaml").is_file()
    (pkgs_dir / "sekoia").symlink_to(package_root)

    env = dict(os.environ)
    env["TENZIR_PACKAGE_DIRS"] = str(pkgs_dir)
    env.pop("TENZIR_PACKAGE_ROOT", None)
    # Invoke the configured Tenzir binary directly with ONLY the isolated
    # package directory containing `sekoia` and released `stix/v0.0.1`.
    binary = os.environ.get("TENZIR_BINARY", "tenzir").split()
    pipeline = '''
from {
  type: "indicator",
  spec_version: "2.1",
  id: "indicator--00000000-0000-4000-8000-000000000555",
  created: "2026-01-15T10:00:00Z",
  modified: "2026-01-15T10:00:00Z",
  pattern: "[ipv4-addr:value = '198.51.100.77']",
  pattern_type: "stix",
  valid_from: "2026-01-15T10:00:00Z",
  revoked: false,
}
sekoia::ocsf::normalize
strict {
  this = ocsf_cast(this)
}
select schema=@name, class_uid, product=metadata.product.name, value=osint[0].value
'''
    # Support both Tenzir 6 (`tenzir <pipeline>`) and Tenzir 7 (`tenzir run <pipeline>`).
    probe = subprocess.run([*binary, "run", "--help"], capture_output=True, text=True)
    cmd = [*binary, "run", pipeline] if probe.returncode == 0 else [*binary, pipeline]
    result = subprocess.run(cmd, env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert result.stderr == "", result.stderr
    print(result.stdout.strip())
