"""Run real backend tests/build at the checked-out code and record evidence outside Git.
Only run with the project's isolated synthetic test fixtures. Never include real .env/db.
Optional public /health latency measurement sends only GET, no token or personal data.
"""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import os
import platform
import shutil
import statistics
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from run_local import GROUP, BACKEND, FRONTEND, backend_python

def git(*args):
    return subprocess.check_output(["git", "-C", str(GROUP), *args], text=True, encoding="utf-8").strip()

def run_logged(cmd, cwd, path):
    with path.open("w", encoding="utf-8") as fh:
        p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, encoding="utf-8", errors="replace")
        for line in p.stdout:
            fh.write(line)
            print(line, end="", flush=True)
        return p.wait()

def health_measure(url, n, out):
    rows = []
    for i in range(n):
        start = time.perf_counter()
        status = "error"
        ready = False
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as response:
                status = str(response.status)
                ready = json.loads(response.read(131072)).get("ready") is True
        except Exception:
            pass
        rows.append((i+1, datetime.now(timezone.utc).isoformat(), round((time.perf_counter()-start)*1000, 2), status, ready))
        if i+1 < n:
            time.sleep(.5)
    with (out / "health_samples.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["sample","utc","latency_ms","http_status","ready"]); w.writerows(rows)
    good = [r[2] for r in rows if r[3] == "200" and r[4]]
    return {"url":url, "N":n, "successful_ready":len(good), "failed_or_not_ready":n-len(good),
            "mean_ms_success":round(statistics.mean(good),2) if good else None,
            "median_ms_success":round(statistics.median(good),2) if good else None,
            "method":"Sequential GET /health, client wall clock, 0.5 s interval, includes network; no warmup excluded. Not OCR latency or production load test."}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True, type=Path, help="New directory OUTSIDE repository for logs")
    p.add_argument("--build", action="store_true")
    p.add_argument("--health", choices=["local","online"], help="Optional 10 health requests, no secrets")
    args = p.parse_args()
    out = args.output.expanduser().resolve()
    root = Path(git("rev-parse", "--show-toplevel")).resolve()
    if out.is_relative_to(root):
        raise SystemExit("Choose an output directory outside the repository, to avoid dirtying the audited commit.")
    if git("status", "--porcelain", "--", "."):
        raise SystemExit("Group has uncommitted changes. Commit intended code/docs, then run on a clean group directory.")
    fixture = BACKEND / "tests/conftest.py"
    if not fixture.is_file() or "example.invalid" not in fixture.read_text(encoding="utf-8", errors="replace") or "tmp_path_factory" not in fixture.read_text(encoding="utf-8", errors="replace"):
        raise SystemExit("Synthetic isolated fixture not identified; inspect test setup before running.")
    out.mkdir(parents=True, exist_ok=False)
    sha = git("rev-parse", "HEAD")
    summary = {"commit":sha, "started_utc":datetime.now(timezone.utc).isoformat(),
               "platform":platform.platform(), "python":subprocess.check_output([backend_python(),"-V"], text=True).strip(),
               "fixture_sha256":hashlib.sha256(fixture.read_bytes()).hexdigest(),
               "scope":"Synthetic SQLite/mock network; live OCR accuracy not measured. Review logs before sharing."}
    args_py = [backend_python(), "-m", "pytest", "tests", "-v", "--tb=short", "--cov=.", "--cov-config=.coveragerc",
               "--cov-report=term-missing", f"--cov-report=xml:{out / 'coverage.xml'}", f"--junitxml={out / 'pytest_junit.xml'}"]
    start = time.perf_counter()
    summary["pytest_exit"] = run_logged(args_py, BACKEND, out/"pytest_result.txt")
    summary["pytest_wall_seconds"] = round(time.perf_counter()-start, 3)
    if (out/"pytest_junit.xml").exists():
        tree = ET.parse(out/"pytest_junit.xml").getroot()
        suites = [tree] if tree.tag == "testsuite" else tree.findall("testsuite")
        summary["junit_counts"] = {k:sum(int(s.attrib.get(k,0)) for s in suites) for k in ("tests","failures","errors","skipped")}
    if (out/"coverage.xml").exists():
        summary["line_coverage_percent"] = round(float(ET.parse(out/"coverage.xml").getroot().attrib["line-rate"])*100,2)
    if args.build:
        if not (FRONTEND/"node_modules").is_dir():
            summary["build"] = "not run; npm ci required"
        else:
            npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
            cmd = ["cmd.exe","/d","/c","npm","run","build"] if os.name=="nt" else [npm,"run","build"]
            summary["build_exit"] = run_logged(cmd, FRONTEND, out/"frontend_build.txt")
    if args.health:
        summary["health"] = health_measure("https://thamthuoc-deploy.onrender.com/health" if args.health=="online" else "http://127.0.0.1:8000/health",10,out)
    summary["ended_utc"] = datetime.now(timezone.utc).isoformat()
    (out/"verification_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    print("Check output for local paths/sensitive data before sharing. Do not claim deploy SHA from /health.")
    return 0 if summary["pytest_exit"]==0 and (not args.build or summary.get("build_exit")==0) else 1

if __name__ == "__main__":
    raise SystemExit(main())
