"""One weekly review on the real numbers. Reads the channels; corrects and posts nothing."""
import json
from datetime import datetime, timezone
from pathlib import Path
import platform_team as P
now, client, data = datetime.now(timezone.utc), P.make_client(), P.load()
site, channels, problems = P.collect(14)
print(f"[growth] channels read: {sorted(channels)}; {len(problems)} problems")
P.weekly(client, data, site, channels, problems, data["findings"], now)
(Path(__file__).parent / "wire_team.json").write_text(json.dumps(data, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(Path(__file__).parent / "tests"))
import onboarding as O
with ThreadPoolExecutor(3) as ex:
    for role, right, of, wrong, cost in ex.map(lambda a: O.test(client, *a), [("growth director", 1), ("growth director", 2), ("art director", 1), ("boss", 1)]):
        print(f"[growth] onboarding {role}: {right}/{of}, ${cost:.2f}", *[f"\n[growth]   {w['case']} chose: {w['chose']} ({w['why']})" for w in wrong])
