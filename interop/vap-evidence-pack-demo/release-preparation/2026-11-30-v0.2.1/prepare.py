"""Build and test a separate experimental prerelease candidate, without publishing."""
import argparse
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DEMO = ROOT / "interop/vap-evidence-pack-demo"
REL = DEMO.relative_to(ROOT).as_posix()
OLD = "cbd4502a0a6d1cd9b7b9d611a849888272d14abb"
SECURITY_BASE = "a71949586ddfdf39f6e7ca5bdc8d3a78c02a68ea"
CONTRACT = "vap-interop-demo/0.2.0"
TAG = "vap-interop-demo-v0.2.1"


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def run(args, cwd=ROOT):
    return subprocess.run(args, cwd=cwd, capture_output=True, check=True).stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def verify_manifest(directory):
    manifest = json.loads((directory / "manifest.json").read_bytes())
    require(manifest["contract_id"] == CONTRACT, "Wrong contract in manifest")
    for name, record in manifest["files"].items():
        path = directory / name
        require(path.is_file() and not path.is_symlink(), "Missing fixture " + name)
        require(path.stat().st_size == record["bytes"] and digest(path) == record["sha256"],
                "Changed fixed fixture " + name)
    return manifest


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True, type=Path)
    args = p.parse_args()
    dest = args.output.resolve()
    require(not dest.is_relative_to(ROOT) and not dest.exists(), "Use a new path outside source")
    require(not run(["git", "status", "--porcelain", "--untracked-files=all"]).strip(),
            "Use a clean checkout")
    commit = run(["git", "rev-parse", "HEAD"]).decode().strip()
    tree = run(["git", "rev-parse", "HEAD^{tree}"]).decode().strip()
    for revision, path in ((OLD, "test-vectors"), (SECURITY_BASE, "security-vectors")):
        run(["git", "diff", "--exit-code", revision, commit, "--", REL + "/" + path])
    original = verify_manifest(DEMO / "test-vectors")
    security = verify_manifest(DEMO / "security-vectors")
    dest.mkdir(parents=True)
    commands, rows = [], []
    started = datetime.now(timezone.utc).isoformat()

    def capture(label, argv, expected, env=None):
        result = subprocess.run(argv, cwd=DEMO, capture_output=True, env=env)
        (dest / (label + ".stdout")).write_bytes(result.stdout)
        (dest / (label + ".stderr")).write_bytes(result.stderr)
        commands.append({"label": label, "argv": argv, "exit": result.returncode,
                         "expected_exit": expected})
        write_json(dest / "commands.json", commands)
        require(result.returncode == expected, label + ": unexpected exit; inspect streams")
        return result.stdout, result.stderr

    env = dict(os.environ, VAP_DEMO_PYTHON=sys.executable)
    stdout, stderr = capture("reproduce", ["sh", "reproduce.sh"], 0, env=env)
    summary = stdout + stderr
    count = re.search(rb"Ran ([0-9]+) tests?", summary)
    require(count is not None and int(count.group(1)) >= 41 and b"OK" in summary,
            "Expected at least 41 successful test methods")
    require(b"skipped=" not in summary and b"expected failures=" not in summary,
            "Unexpected skipped or expected-failure tests")
    clis = [("python", [sys.executable, "verify_python.py"]),
            ("node", ["node", "verify_node.mjs"])]
    for label, invocation in clis:
        for vector in original["vectors"]:
            pack, trust = vector["pack"], vector["trust"]
            out, _ = capture(label + "-" + Path(pack).stem, invocation +
                ["test-vectors/" + pack, "--trust", "test-vectors/" + trust, "--json"],
                vector["expected_exit_code"])
            report = json.loads(out)
            require(report["contract_id"] == CONTRACT and report["verdict"] == vector["expected_verdict"],
                    "Original vector mismatch")
            rows.append({"implementation": label, "corpus": "original", "pack": pack,
                         "trust": trust, "verdict": report["verdict"], "exit": vector["expected_exit_code"]})
        v = security["vector"]
        for trust in ("security-vectors/" + v["trust"], "test-vectors/demo-trust.json"):
            out, _ = capture(label + "-security-" + Path(trust).stem, invocation +
                ["security-vectors/" + v["pack"], "--trust", trust, "--json"], 1)
            report = json.loads(out)
            require(report["contract_id"] == CONTRACT and report["verdict"] == "FAIL",
                    "Altered pack accepted")
            if trust.startswith("security-vectors/"):
                require(report == {"contract_id": CONTRACT, "verdict": "FAIL", "checks": [],
                                   "error": v["expected_error"]}, "Wrong regression rejection")
            rows.append({"implementation": label, "corpus": "security", "trust": trust,
                         "pack": v["pack"], "verdict": "FAIL", "exit": 1,
                         "error": report["error"]})
    write_json(dest / "results.json", rows)
    write_json(dest / "environment.json", {
        "os": platform.platform(), "architecture": platform.machine(),
        "python": sys.version, "node": run(["node", "--version"]).decode().strip(),
        "python_dependencies": sorted(f"{d.metadata['Name']}=={d.version}"
                                      for d in importlib.metadata.distributions()),
        "ci_run": os.environ.get("GITHUB_RUN_ID"), "started_utc": started,
        "completed_utc": datetime.now(timezone.utc).isoformat(),
    })
    archive = TAG + "-source.zip"
    run(["git", "archive", "--format=zip", "--prefix=" + TAG + "/",
         "--output=" + str(dest / archive), commit, "LICENSE", REL])
    files = {x.name: {"bytes": x.stat().st_size, "sha256": digest(x)}
             for x in sorted(dest.iterdir()) if x.is_file()}
    write_json(dest / "SOURCE.json", {
        "status": "candidate_only_not_published", "proposed_tag": TAG, "contract_id": CONTRACT,
        "source_commit": commit, "source_tree": tree, "published_baseline": OLD,
        "security_baseline": SECURITY_BASE, "suite_test_count": int(count.group(1)),
        "original_assessments": len(original["vectors"]) * len(clis),
        "security_assessments": 2 * len(clis),
        "original_manifest_sha256": digest(DEMO / "test-vectors/manifest.json"),
        "security_manifest_sha256": digest(DEMO / "security-vectors/manifest.json"),
        "contract_sha256": digest(DEMO / "CONFORMANCE.md"),
        "archive_scope": ["LICENSE", REL], "files": files,
        "claim": "first-party synthetic local compatibility and security regressions only",
    })
    (dest / "SHA256SUMS").write_text("".join(
        digest(x) + "  " + x.name + "\n" for x in sorted(dest.iterdir()) if x.is_file()),
        encoding="utf-8")
    run(["sha256sum", "--check", "SHA256SUMS"], cwd=dest)
    print(f"{TAG} candidate: {len(rows)} CLI assessments, {int(count.group(1))} suite tests")
    print("No tag or release created; source commit", commit)


if __name__ == "__main__":
    main()
