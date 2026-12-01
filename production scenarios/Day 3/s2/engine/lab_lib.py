"""Shared helpers for the Working-with-AI production-scenario harness.
No network access, no AI call, no execution of learner files - only reads files and compares with planted truth."""
import json, os, re, shutil, sys
from pathlib import Path

PLACEHOLDER = re.compile(r"<<\s*(FILL|YOUR_NAME)", re.I)


class Ctx:
    def __init__(self, root, scen_dir, meta):
        self.root, self.dir, self.meta = Path(root), Path(scen_dir), meta
        self.evidence_path = self.dir / "evidence" / meta["evidence"]
        self.work = self.dir / "work"

    def read(self, rel, default=None):
        p = self.dir / rel
        if not p.exists():
            return default
        return p.read_text(encoding="utf-8", errors="replace")

    def exists(self, rel):
        return (self.dir / rel).exists()

    def write(self, rel, text):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")

    def copy(self, src_rel, dst_rel):
        s, d = self.dir / src_rel, self.dir / dst_rel
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(s, d)

    def load_evidence(self):
        try:
            return json.loads(self.evidence_path.read_text(encoding="utf-8")), None
        except FileNotFoundError:
            return None, "evidence file not found: %s (run start first)" % self.evidence_path.name
        except json.JSONDecodeError as e:
            return None, "evidence file is not valid JSON: %s" % e


def has_placeholder(obj):
    if isinstance(obj, str):
        return bool(PLACEHOLDER.search(obj))
    if isinstance(obj, dict):
        return any(has_placeholder(v) for v in obj.values())
    if isinstance(obj, list):
        return any(has_placeholder(v) for v in obj)
    return False


def get(obj, path, default=None):
    """get(ev, 'a.b.0.c')"""
    cur = obj
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
            cur = cur[int(part)]
        else:
            return default
    return cur


def words(s):
    return len(re.findall(r"\w+", s)) if isinstance(s, str) else 0


def norm(s):
    return re.sub(r"\s+", " ", str(s)).strip().lower()


def any_kw(s, kws):
    t = norm(s)
    return any(k.lower() in t for k in kws)


def count_kw(s, kws):
    t = norm(s)
    return sum(1 for k in kws if k.lower() in t)


def real(s, minw=1):
    """a real answer: a string, not a placeholder, at least minw words"""
    return isinstance(s, str) and not PLACEHOLDER.search(s) and words(s) >= minw


def line_set(text):
    return [l for l in text.splitlines()]


# ---------------------------------------------------------------- chat log (Copilot chat / Foundry playground)
LABELS = ["SYSTEM", "SETTINGS", "PROMPT", "RESPONSE", "TOKENS", "REVIEW", "FOLLOW-UP-OF"]
CHAT_DESCS = {
    "copilot": ["Chat log complete: every exchange has a prompt, a response and your review",
                "Prompts are the lab prompts (required elements and the lab data are present)",
                "Responses are real answers to the lab data (they refer to the lab's own facts)",
                "Human review recorded for every exchange (accept / edit / reject + reason)",
                "Follow-up turn in the same chat: you challenged or refined an earlier answer"],
    "foundry": ["Chat log complete: every exchange has a prompt, a response and your review",
                "Prompts are the lab prompts (required elements and the lab data are present)",
                "Responses are real answers to the lab data (they refer to the lab's own facts)",
                "Human review recorded for every exchange (accept / edit / reject + reason)",
                "Foundry basics: system message, safe settings, a high-temperature comparison and token usage recorded"]}


def parse_chat(text):
    out = {}
    for m in re.finditer(r"(?m)^##\s*(E\d+)\s*\|\s*([A-Za-z]+)\s*\|(.*)$", text):
        out[m.group(1)] = {"tool": m.group(2).strip().lower(), "title": m.group(3).strip(), "start": m.end()}
    ids = list(out)
    heads = [(m.start(), m.group(1)) for m in re.finditer(r"(?m)^##\s*(E\d+)\s*\|", text)]
    for i, (pos, eid) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(text)
        body = text[out[eid]["start"]:end]
        parts = re.split(r"(?m)^(%s):" % "|".join(LABELS), body)
        d = {}
        for j in range(1, len(parts) - 1, 2):
            d[parts[j]] = parts[j + 1].strip()
        out[eid]["f"] = d
    return out


def chat_skeleton(chat):
    if not chat:
        return ""
    lines = ["# Chat log - paste every exchange EXACTLY as it happened. Keep the labels (PROMPT:, RESPONSE:, REVIEW: ...) at the start of a line.", ""]
    for e in chat:
        lines.append("## %s | %s | %s" % (e["id"], e["tool"], e["title"]))
        lines.append("TO DO: " + e["todo"]) if False else None
        if e["tool"] == "Foundry":
            lines += ["SYSTEM:", "<<FILL: the system message you used (paste it)>>", "SETTINGS:", "<<FILL: deployment=<name>, temperature=<number>, max_tokens=<number>>>"]
        lines += ["PROMPT:", "<<FILL: what you sent - %s>>" % e["todo"], "RESPONSE:", "<<FILL: the full reply you received>>"]
        if e["tool"] == "Foundry":
            lines += ["TOKENS:", "<<FILL: prompt=<number>, completion=<number> (shown under the reply in the playground)>>"]
        if e.get("followup"):
            lines += ["FOLLOW-UP-OF:", "<<FILL: id of the earlier exchange you are following up on, e.g. E3>>"]
        lines += ["REVIEW:", "<<FILL: accept | edit | reject - then one reason of 5+ words>>", ""]
    return "\n".join(lines)


def _kw_ok(text, groups):
    return all(any_kw(text, g) for g in groups)


def chat_checks(c, chat, mode):
    if not chat:
        return []
    descs = CHAT_DESCS["foundry" if mode in ("foundry", "mixed") else "copilot"]
    raw = c.read("work/chat_log.md", "")
    log = parse_chat(raw) if raw else {}
    ids = [e["id"] for e in chat]
    out = []
    # 11 complete
    bad = []
    for e in chat:
        r = log.get(e["id"])
        if not r or r["tool"] != e["tool"].lower():
            bad.append(e["id"]); continue
        f = r["f"]
        if any(PLACEHOLDER.search(v) for v in f.values()) or words(f.get("PROMPT", "")) < 8 or words(f.get("RESPONSE", "")) < e.get("minw", 8) or not f.get("REVIEW", "").strip():
            bad.append(e["id"])
    out.append((descs[0], not bad and bool(raw), "Exchanges incomplete or missing: %s. Keep the header lines '## E1 | Copilot | ...' and fill every part." % (bad or "work/chat_log.md not found - run start")))
    # 12 prompts
    bad = []
    for e in chat:
        f = (log.get(e["id"]) or {}).get("f", {})
        p = f.get("PROMPT", "")
        ok = _kw_ok(p, e.get("pkw", [])) and (e.get("pfn") is None or e["pfn"](p))
        if not ok:
            bad.append(e["id"])
    out.append((descs[1], not bad and bool(raw), "These prompts do not match the lab prompt (see prompt_pack.txt and the exchange table in the guide): %s" % (bad or "chat log missing")))
    # 13 responses
    bad = []
    seen = {}
    for e in chat:
        f = (log.get(e["id"]) or {}).get("f", {})
        r = f.get("RESPONSE", "")
        ok = _kw_ok(r, e.get("rkw", [])) and (e.get("rfn") is None or e["rfn"](r)) and words(r) >= e.get("minw", 8)
        if norm(r) == norm(f.get("PROMPT", "")) and r:
            ok = False
        k = norm(r)[:200]
        if k in seen and not e.get("dup") and r:
            ok = False
        seen[k] = e["id"]
        if not ok:
            bad.append(e["id"])
    out.append((descs[2], not bad and bool(raw), "These responses do not refer to the lab data (you may have pasted the wrong reply or run the wrong prompt): %s" % (bad or "chat log missing")))
    # 14 review
    bad = []
    for e in chat:
        rv = (log.get(e["id"]) or {}).get("f", {}).get("REVIEW", "")
        if not re.match(r"(?is)\s*(accept|edit|reject)\b", rv) or words(rv) < 6:
            bad.append(e["id"])
    out.append((descs[3], not bad and bool(raw), "Start REVIEW with accept, edit or reject and add a reason of 5+ words. Problems: %s" % (bad or "chat log missing")))
    # 15 follow-up or foundry basics
    if mode == "copilot":
        fu = [e for e in chat if e.get("followup")]
        bad = []
        for e in fu:
            f = (log.get(e["id"]) or {}).get("f", {})
            par = norm(f.get("FOLLOW-UP-OF", "")).upper().replace(" ", "")
            pid = re.match(r"E\d+", par)
            ok = bool(pid) and pid.group(0) in ids and ids.index(pid.group(0)) < ids.index(e["id"]) and words(f.get("PROMPT", "")) >= 8 and words(f.get("RESPONSE", "")) >= 10 and norm(f.get("PROMPT", "")) != norm((log.get(pid.group(0)) or {}).get("f", {}).get("PROMPT", "")) if pid else False
            if not ok:
                bad.append(e["id"])
        out.append((descs[4], bool(fu) and not bad and bool(raw), "Follow-up exchange(s) not valid: %s. Write FOLLOW-UP-OF: E<number> of the earlier exchange and a new prompt of 8+ words." % (bad or "chat log missing")))
    else:
        bad = []
        high = 0
        for e in chat:
            if e["tool"] != "Foundry":
                continue
            f = (log.get(e["id"]) or {}).get("f", {})
            st = f.get("SETTINGS", ""); tk = f.get("TOKENS", "")
            mt = re.search(r"temperature\s*=\s*([0-9.]+)", st); mx = re.search(r"max_tokens\s*=\s*(\d+)", st); dep = re.search(r"deployment\s*=\s*([^\s,]+)", st)
            pt = re.search(r"prompt\s*=\s*(\d+)", tk); ct = re.search(r"completion\s*=\s*(\d+)", tk)
            ok = words(f.get("SYSTEM", "")) >= 10 and bool(mt and mx and dep and pt and ct) and int(pt.group(1) if pt else 0) > 0 and int(ct.group(1) if ct else 0) > 0
            if ok:
                t, m_ = float(mt.group(1)), int(mx.group(1))
                if e.get("temp") == "high":
                    ok = t >= 0.8 and m_ <= 800; high += 1 if ok else 0
                else:
                    ok = t <= 0.3 and m_ <= 800
            if not ok:
                bad.append(e["id"])
        has_high = any(e.get("temp") == "high" for e in chat)
        out.append((descs[4], not bad and bool(raw) and (high >= 1 if has_high else True), "Foundry exchanges need SYSTEM (10+ words), SETTINGS (deployment, temperature, max_tokens), TOKENS (prompt and completion) - temperature <= 0.3 normally, >= 0.8 for the comparison run, max_tokens <= 800. Problems: %s" % (bad or "none")))
    return out


def chat_solution(chat):
    lines = ["# Chat log - model solution", ""]
    for e in chat:
        s = e["s"]
        lines.append("## %s | %s | %s" % (e["id"], e["tool"], e["title"]))
        if e["tool"] == "Foundry":
            lines += ["SYSTEM:", e["system"], "SETTINGS:", e["settings"]]
        lines += ["PROMPT:", s["prompt"], "RESPONSE:", s["response"]]
        if e["tool"] == "Foundry":
            lines += ["TOKENS:", e["tokens"]]
        if e.get("followup"):
            lines += ["FOLLOW-UP-OF:", e["followup"]]
        lines += ["REVIEW:", s["review"], ""]
    return "\n".join(lines)
