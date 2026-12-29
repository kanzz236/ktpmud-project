"""Set instructor-issued member codes without changing other metadata.
Dry-run by default; apply only after checking the course validator supports tv*.
No member IDs/values from the old file are printed.
"""
from pathlib import Path
import argparse
import json

p = argparse.ArgumentParser()
p.add_argument("--apply", action="store_true")
args = p.parse_args()
path = Path(__file__).resolve().parents[1]/"submission.json"
data = json.loads(path.read_text(encoding="utf-8-sig"))
if data.get("group_code") != "173820_n06" or data.get("case_study_slug") != "tra_cuu_thuoc":
    raise SystemExit("Unexpected group/slug: stop; inspect metadata manually.")
if not isinstance(data.get("members"), list) or len(data["members"]) != 2 or not all(isinstance(x,str) for x in data["members"]):
    raise SystemExit("Unexpected members schema: stop; inspect validator and metadata manually.")
expected = ["173820_n06_tv01", "173820_n06_tv02"]
if data["members"] == expected:
    print("Member codes already use tv01/tv02.")
elif args.apply:
    data["members"] = expected
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Updated members only. Run the course validator before committing.")
else:
    print("Two member strings found. Use --apply to replace with tv01/tv02, then validate.")
