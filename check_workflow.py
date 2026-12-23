"""Read the n8n workflow and check that every connection leads to an existing step."""
import json
from collections import Counter
from pathlib import Path

flow = json.loads(Path(__file__).with_name("YOUTUBE.JSON").read_text(encoding="utf-8"))
steps = {n["name"]: n for n in flow["nodes"] if "sticky" not in n["type"].lower()}
links = [(a, end["node"]) for a, kinds in flow["connections"].items() for ways in kinds.values() for way in ways for end in way or []]
broken = [link for link in links if link[0] not in steps or link[1] not in steps]
linked = {name for link in links for name in link}

print(f"Steps: {len(steps)}   links: {len(links)}   broken links: {len(broken)}")
print("Steps without a link:", ", ".join(sorted(set(steps) - linked)) or "none")
print("Step types:", ", ".join(f"{k} ({n})" for k, n in Counter(s["type"].split(".")[-1] for s in steps.values()).most_common()))
print("Accounts needed:", ", ".join(sorted({k for s in steps.values() for k in s.get("credentials") or {}})))
print("Main path:")
step, seen = "Trigger: Start Daily Content Generation", []
while step and step not in seen:
    seen.append(step)
    print(f"   {len(seen):2d}. {step}")
    step = next((b for a, b in links if a == step), None)
