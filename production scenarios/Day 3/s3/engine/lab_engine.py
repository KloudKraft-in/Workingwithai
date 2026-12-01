#!/usr/bin/env python3
"""Working with AI in Operations - production scenario harness.
Usage:  python lab_engine.py <ID> start|check|reset|solve   (e.g. D1-1)
        python lab_engine.py --list | --selftest | --generate
ID format Dn-m: day n, scenario m.  `solve` and --selftest are instructor tools."""
import importlib, json, sys, os, shutil, traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import lab_lib as L

IDS = ["D1-1", "D1-2", "D1-3", "D2-1", "D2-2", "D2-3", "D3-1", "D3-2", "D3-3"]


def load(sid):
    import chats
    m = importlib.import_module("scenarios." + sid.lower().replace("-", "_"))
    m.CHAT_MODE, m.CHAT = chats.get(sid)
    return m


def ctx_for(sid):
    m = load(sid)
    d = ROOT / ("Day %s" % sid[1]) / ("s%s" % sid[3])
    if not d.exists():          # self-contained layout: engine/ sits inside the scenario folder
        d = ROOT
    return m, L.Ctx(ROOT, d, m.META)


def cmd_start(sid):
    m, c = ctx_for(sid)
    c.work.mkdir(exist_ok=True)
    m.start(c)
    if not c.evidence_path.exists():
        c.write("evidence/" + m.META["evidence"], json.dumps(m.template(), indent=2) + "\n")
    if m.CHAT and not (c.work / "chat_log.md").exists():
        c.write("work/chat_log.md", L.chat_skeleton(m.CHAT))
    print("== %s  %s  (%s)" % (m.META["ticket"], m.META["title"], sid))
    print("Scenario folder : %s" % c.dir)
    print("Work folder     : %s" % c.work)
    print("Evidence file   : %s" % c.evidence_path)
    print("Tool            : %s" % m.META["tool"])
    print("Next            : open the Participant Guide, follow the ticket, then run 'check'.")
    return 0


def cmd_reset(sid):
    m, c = ctx_for(sid)
    if c.work.exists():
        shutil.rmtree(c.work)
    c.write("evidence/" + m.META["evidence"], json.dumps(m.template(), indent=2) + "\n")
    print("Reset done: work/ removed, evidence template restored for %s." % sid)
    return 0


def run_checks(sid):
    m, c = ctx_for(sid)
    ev, err = c.load_evidence()
    res = []
    if err:
        return m, [("Evidence file readable", False, err)] + [(d, False, "") for d in m.DESCS + (L.CHAT_DESCS["foundry" if m.CHAT_MODE != "copilot" else "copilot"] if m.CHAT else [])], 0
    name = ev.get("participant", "")
    res.append(("Participant identity provided", isinstance(name, str) and len(name.strip()) >= 3 and "<<" not in name, "Set \"participant\" to your name."))
    ph = L.has_placeholder(ev)
    res.append(("No <<FILL placeholder remaining in evidence", not ph, "Replace every <<FILL ...>> value with your own answer."))
    try:
        rest = m.checks(ev, c)
    except Exception as e:  # malformed evidence structure -> fail the remaining checks, never crash
        rest = [(d, False, "Evidence structure problem: %s" % e) for d in m.DESCS]
    res.extend(rest)
    res.extend(L.chat_checks(c, m.CHAT, m.CHAT_MODE))
    score = sum(1 for r in res if r[1])
    return m, res, score


def cmd_check(sid, quiet=False):
    m, res, score = run_checks(sid)
    lines = ["Production Scenario %s - %s  (%s)" % (sid, m.META["title"], m.META["ticket"]), ""]
    for i, (d, ok, hint) in enumerate(res, 1):
        lines.append("[%s] %2d. %s" % ("PASS" if ok else "FAIL", i, d))
        if not ok and hint:
            pub, _, priv = hint.partition("||")
            full = os.environ.get("LAB_HINTS", "") == "full"
            lines.append("         hint: %s" % (pub.strip() + ((" " + priv.strip()) if full and priv.strip() else "")))
    lines.append("")
    lines.append("SCORE: %d/%d   RESULT: %s" % (score, len(res), "PASS" if score == len(res) else ("PARTIAL" if score >= int(0.7 * len(res)) else "NOT YET")))
    out = "\n".join(lines)
    if not quiet:
        print(out)
        try:
            _, c = ctx_for(sid)
            (c.dir / "evidence" / "check_report.txt").write_text(out + "\n", encoding="utf-8")
        except Exception:
            pass
    return 0 if score == len(res) else 1


def cmd_solve(sid):
    sol = importlib.import_module("_instructor.solutions." + sid.lower().replace("-", "_"))
    m, c = ctx_for(sid)
    c.work.mkdir(exist_ok=True)
    m.start(c)
    if m.CHAT:
        c.write("work/chat_log.md", L.chat_skeleton(m.CHAT))
    sol.apply(c)
    if m.CHAT:
        c.write("work/chat_log.md", L.chat_solution(m.CHAT))
    print("Model solution written for %s (instructor use)." % sid)
    return 0


def selftest():
    if not (HERE / "_instructor").exists():
        print("--selftest is an instructor tool (needs the instructor kit).")
        return 1
    bad = 0
    for sid in IDS:
        cmd_reset(sid) if False else None
        m, c = ctx_for(sid)
        if c.work.exists():
            shutil.rmtree(c.work)
        c.write("evidence/" + m.META["evidence"], json.dumps(m.template(), indent=2) + "\n")
        cmd_start_quiet(sid)
        _, _, s0 = run_checks(sid)
        cmd_solve_quiet(sid)
        _, res, s1 = run_checks(sid)
        tot = len(res)
        ok = (s1 == tot) and (s0 < tot)
        fails = [d for d, o, h in res if not o]
        print("%-5s %-9s template=%2d/%d  solution=%2d/%d  %s %s" % (sid, m.META["ticket"], s0, tot, s1, tot, "OK" if ok else "PROBLEM", fails if fails else ""))
        bad += 0 if ok else 1
        mut = getattr(m, "mutations", None)
        if mut:
            for name, fn in mut(c):
                fn()
                _, r2, s2 = run_checks(sid)
                good = s2 < tot
                print("      negative test '%s' -> %d/%d %s" % (name, s2, tot, "OK (detected)" if good else "NOT DETECTED"))
                bad += 0 if good else 1
                cmd_solve_quiet(sid)
        if m.CHAT:
            cmd_solve_quiet(sid)
            t = (c.work / "chat_log.md").read_text(encoding="utf-8")
            r0 = m.CHAT[0]["s"]["review"]
            (c.work / "chat_log.md").write_text(t.replace(r0, "ok", 1), encoding="utf-8")
            _, r2, s2 = run_checks(sid)
            print("      negative test 'chat review missing' -> %d/%d %s" % (s2, tot, "OK (detected)" if s2 < tot else "NOT DETECTED"))
            bad += 0 if s2 < tot else 1
        if c.work.exists():
            shutil.rmtree(c.work)
        c.write("evidence/" + m.META["evidence"], json.dumps(m.template(), indent=2) + "\n")
    print("SELFTEST", "FAILED" if bad else "PASSED")
    return 1 if bad else 0


def cmd_start_quiet(sid):
    m, c = ctx_for(sid)
    c.work.mkdir(exist_ok=True)
    m.start(c)
    if m.CHAT:
        c.write("work/chat_log.md", L.chat_skeleton(m.CHAT))


def cmd_solve_quiet(sid):
    sol = importlib.import_module("_instructor.solutions." + sid.lower().replace("-", "_"))
    m, c = ctx_for(sid)
    c.work.mkdir(exist_ok=True)
    m.start(c)
    sol.apply(c)
    if m.CHAT:
        c.write("work/chat_log.md", L.chat_solution(m.CHAT))


def main(argv):
    if len(argv) >= 2 and argv[1] == "--list":
        for s in IDS:
            m = load(s); print(s, m.META["ticket"], m.META["tool"], "-", m.META["title"])
        return 0
    if len(argv) >= 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) < 3 or argv[1].upper() not in IDS:
        print(__doc__); return 2
    sid, cmd = argv[1].upper(), argv[2].lower()
    fn = {"start": cmd_start, "check": cmd_check, "reset": cmd_reset, "solve": cmd_solve}.get(cmd)
    if not fn:
        print(__doc__); return 2
    return fn(sid)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
