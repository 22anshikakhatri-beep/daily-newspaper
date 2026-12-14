"""Rebuild editions/index.json from the edition files. Run after adding a new edition."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "editions"
items = []
for p in sorted(root.glob("????-??-??.json")):
    e = json.loads(p.read_text())
    lead = (e.get("stories") or [{}])[0].get("headline", "")
    items.append({"date": e["date"], "issue": e.get("issue"), "headline": lead})
items.sort(key=lambda i: i["date"], reverse=True)
(root / "index.json").write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n")
print(f"{len(items)} issues indexed")
