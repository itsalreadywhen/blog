"""The backup timer starts what is late, once, and leaves the rest alone. No network."""
import os, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
import yaml
sys.path.insert(0, 'scraper')
import clock
D = lambda d, h, m=0: datetime(2027, 1, d, h, m, tzinfo=timezone.utc)
R = lambda at, end='success', event='schedule': dict(created_at=at.strftime('%Y-%m-%dT%H:%M:%SZ'), status='completed' if end else 'waiting', conclusion=end, event=event)
N = 'daily-field-note.yml'
# January 2, 2027, as it happened: nothing since the day before
old = [R(D(1, 15, 36)), R(D(1, 14, 37))]
assert not clock.overdue(N, old, D(2, 14, 20)) and clock.overdue(N, old, D(2, 14, 30)) and clock.overdue(N, old, D(2, 16, 28))
assert clock.overdue('daily-scrape.yml', [R(D(1, 11, 40))], D(2, 16, 28))
assert not clock.overdue(N, [R(D(2, 14, 38)), *old], D(2, 15)) and not clock.overdue(N, [R(D(2, 14, 38), None), *old], D(2, 15))
assert clock.overdue(N, [R(D(2, 14, 38), 'failure'), *old], D(2, 15))  # a failure gets one more try, and no more
assert not clock.overdue(N, [R(D(2, 15, 1), 'failure'), R(D(2, 14, 38), 'failure'), *old], D(2, 16))
assert not clock.overdue(N, old, D(3, 4, 30))  # too late: it is nearly the next day in Denver
# weekly jobs: Issue on Sunday the 3rd, RTFM on Wednesday the 6th
W = 'weekly-digest.yml'; assert D(3, 0).weekday() == 6
assert not clock.overdue(W, [R(datetime(2026, 12, 28, 14, 49, tzinfo=timezone.utc))], D(2, 16)) and clock.overdue(W, [], D(3, 14, 31)) and clock.overdue(W, [], D(4, 9))
assert clock.slot('weekly-rtfm.yml', D(7, 9)) == D(6, 14) and clock.overdue('weekly-rtfm.yml', [], D(7, 9)) and not clock.overdue('weekly-rtfm.yml', [], D(5, 15))
# the Wire
assert clock.wire_due([R(D(2, 8))], D(2, 9)) and not clock.wire_due([R(D(2, 8, 30))], D(2, 9)) and not clock.wire_due([R(D(2, 7), None)], D(2, 9))
# the platform check: once a day however late, with the review on Monday the 4th
assert clock.platform_plan({}, D(2, 18)) == 'check' and clock.platform_plan({'checked': D(1, 22, 50).isoformat()}, D(2, 18)) == 'check'
assert clock.platform_plan({'checked': D(2, 18, 20).isoformat()}, D(3, 0, 30)) == 'skip' and clock.platform_plan({'checked': D(3, 19).isoformat()}, D(5, 0, 30)) == 'review'
# a tick carries on past one job's trouble, lines up the next one, and never spins
started = []; began = [None]
def api(path, body=None):
    if body is not None:
        if 'scrape' in path: raise OSError('down')
        started.append((path.split('/')[1], body['inputs'])); return {}
    return R(began[0]) if path == 'runs/7' else {'workflow_runs': live.get(path.split('/')[1], [])}
clock.api = api; os.environ.update(GITHUB_RUN_ID='7', WIRE_ENABLED='true'); real = datetime.now(timezone.utc); live = {}
def go(what):
    started.clear(); sys.argv = ['clock.py', what]
    try: clock.main(); return 0
    except SystemExit as e: return str(e)
began[0] = real - timedelta(minutes=31); assert not go('tick') and [s[0] for s in started][-2:] == ['wire.yml', 'clock.yml'], started
began[0] = real - timedelta(minutes=1); assert 'never waited' in go('tick') and 'clock.yml' not in [s[0] for s in started]
live = {'clock.yml': [R(real, None, 'workflow_dispatch')]}; go('revive'); assert not started
live = {'clock.yml': [R(real, None, 'schedule'), R(real, 'success', 'workflow_dispatch')]}; go('revive'); assert ('clock.yml', {}) in started
os.environ['WIRE_ENABLED'] = 'false'; go('revive'); assert 'wire.yml' not in [s[0] for s in started]
# the times here match each workflow's own schedule, and whatever can be started late takes its turn and reads main as it is now
for job, (day, hour, minute, *_, inputs) in clock.JOBS.items():
    y = yaml.safe_load(Path('.github/workflows', job).read_text(encoding='utf-8-sig')); on = y[True]
    assert f"{minute} {hour} * * {'*' if day is None else (day + 1) % 7}" in [c['cron'] for c in on['schedule']], job
    assert set(inputs) <= set((on['workflow_dispatch'] or {}).get('inputs', {})), job
    if job in (N, W, 'weekly-rtfm.yml'):
        assert y['concurrency']['group'] and all(s['with']['ref'] == 'main' for j in y['jobs'].values() for s in j['steps'] if 'checkout' in s.get('uses', '')), job
print('ok')
