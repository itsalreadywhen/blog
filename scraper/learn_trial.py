"""Real mistakes from a replay, handed to the people who made them, pass by pass."""
import json
from datetime import datetime
from pathlib import Path
import wire
from claude_client import make_client
state, client = {"spend": {}, "pending": []}, make_client()
for at, events in sorted(json.loads((Path(__file__).parent / "learn_events.json").read_text(encoding="utf-8")).items()):
    team = wire.Team(client, state, datetime.fromisoformat(at))
    team.events = events
    print(f"[learn] == {at[:16]}")
    wire.learn_all(team)
for role, own in state["playbook"].items():
    for x in own:
        print(f"[learn] {role} (came back {x['repeats']}x): {x['rule']}")
print(f"[learn] cost ${sum(state['spend'].values()):.2f}, {state['scores']}")
