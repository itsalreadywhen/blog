"""Two jobs pushing at once, in throwaway repositories. Nothing leaves this computer."""
import os, subprocess, sys, tempfile
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import push_main as P
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    tmp = Path(tmp); os.chdir(tmp)
    run = lambda *a, cwd: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True)
    run("init", "-q", "--bare", "-b", "main", "hub", cwd=tmp)
    row = lambda n: {"date": "December 19", "kind": "correction", "title": n, "url": f"/{n}/", "text": f"{n} was wrong: it's fixed."}
    dump = lambda rows: yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=1000)
    def clone(name):
        run("clone", "-q", f"file://{(tmp / 'hub').as_posix()}", "--depth", "1", name, cwd=tmp)
        for k, v in (("user.name", "t"), ("user.email", "t@t.test"), ("core.autocrlf", "false")): run("config", k, v, cwd=tmp / name)
        return tmp / name
    def write(d, files):
        for f, text in files.items():
            (d / f).parent.mkdir(parents=True, exist_ok=True); (d / f).write_text(text, encoding="utf-8", newline="\n")
        run("add", "-A", cwd=d); run("commit", "-q", "-m", "x", cwd=d)
    def push(d): os.chdir(d); r = P.main(2, 0); os.chdir(tmp); return r
    L, N = P.LEDGER, "scraper/wire_notes.json"
    run("init", "-q", "-b", "main", "seed", cwd=tmp); s = tmp / "seed"
    for k, v in (("user.name", "t"), ("user.email", "t@t.test"), ("core.autocrlf", "false")): run("config", k, v, cwd=s)
    write(s, {L: dump([row("old")]), N: "{}\n", "page.md": "a\n"}); run("push", "-q", (tmp / "hub").as_posix(), "main", cwd=s)
    a, b, c = clone("a"), clone("b"), clone("c")
    write(a, {L: dump([row("from-desk"), row("old")]), "note.md": "1\n"}); assert push(a) == 0
    write(b, {L: dump([row("from-wire"), row("old")]), N: '{"b": 1}\n', "_wire/x.md": "2\n"}); (b / "loose.txt").write_text("not committed"); assert push(b) == 0
    z = clone("z"); got = yaml.safe_load((z / L).read_text(encoding="utf-8"))
    assert got == [row("from-wire"), row("from-desk"), row("old")], got
    assert (z / "note.md").exists() and (z / "_wire/x.md").exists() and (b / "loose.txt").exists()
    # its own notes: the job's version stands. Anything else that clashes is left alone, with nothing half done
    write(c, {N: '{"c": 1}\n'}); assert push(c) == 0 and '"c"' in (clone("y") / N).read_text()
    d, e = clone("d"), clone("e"); write(d, {"page.md": "d\n"}); assert push(d) == 0
    write(e, {"page.md": "e\n"}); assert push(e) == 1 and not (e / ".git/rebase-merge").exists() and (clone("w") / "page.md").read_text() == "d\n"
    assert run("log", "-1", "--format=%s", cwd=e).stdout.strip() == "x"
print("PUSH OK")
