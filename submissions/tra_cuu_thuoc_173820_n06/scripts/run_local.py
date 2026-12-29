"""Launch backend + frontend after README setup (Windows/Linux/macOS).
No secret is read or printed here; backend loads its existing local .env.
"""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import time

GROUP = Path(__file__).resolve().parents[1]
BACKEND = GROUP / "src/backend"
FRONTEND = GROUP / "src/frontend"

def backend_python():
    for folder in (".venv", ".venv-deploy", ".venv312", "venv"):
        for suffix in ("Scripts/python.exe", "bin/python"):
            p = BACKEND / folder / suffix
            if p.is_file():
                return str(p)
    return sys.executable

def main():
    for path in (BACKEND / "main.py", FRONTEND / "package.json"):
        if not path.is_file():
            raise SystemExit(f"Missing: {path.name}. Extract into the group root.")
    if not (FRONTEND / "node_modules").is_dir():
        raise SystemExit("Run npm ci in src/frontend first.")
    npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
    if not npm:
        raise SystemExit("Install Node.js and npm first.")
    if not (BACKEND / "sql_app.db").is_file() and not os.getenv("SQLITE_DB_PATH") and not os.getenv("DATABASE_URL"):
        print("Check catalog DB and local .env per README. This script does not create/overwrite catalog data.")
    children = []
    try:
        children.append(subprocess.Popen([backend_python(), "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"], cwd=BACKEND))
        env = os.environ.copy()
        env["VITE_API_BASE_URL"] = "http://127.0.0.1:8000"
        cmd = [npm, "run", "dev", "--", "--host", "127.0.0.1", "--port", "5173", "--strictPort"]
        # Node's Windows npm.cmd must run through cmd.exe.
        if os.name == "nt":
            cmd = ["cmd.exe", "/d", "/c", "npm", "run", "dev", "--", "--host", "127.0.0.1", "--port", "5173", "--strictPort"]
        children.append(subprocess.Popen(cmd, cwd=FRONTEND, env=env))
        print("Frontend: http://127.0.0.1:5173 | Backend: http://127.0.0.1:8000/health", flush=True)
        print("Wait until both servers are ready. Ctrl+C stops the launcher.", flush=True)
        while all(p.poll() is None for p in children):
            time.sleep(0.4)
        return 1
    except KeyboardInterrupt:
        return 0
    finally:
        for p in children[::-1]:
            if p.poll() is None:
                if os.name == "nt":
                    subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
                else:
                    p.terminate()
        for p in children:
            try:
                p.wait(timeout=5)
            except subprocess.TimeoutExpired:
                p.kill()

if __name__ == "__main__":
    raise SystemExit(main())
