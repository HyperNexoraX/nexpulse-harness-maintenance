"""Measure where user-visible assistant text drifts out of Chinese in Claude Code transcripts.

Data shape, one record per user-visible text:
  session, line, ts, source, lang, ctx_tokens, compacts, since_compact,
  trigger, trigger_lang, human_lang, snippet, mention

Also measures two side effects of the PostToolBatch language reminder
(personal-rules/claude/lang_reminder.py): visible texts that mention the reminder, and
visible interim texts per tool batch. Mentions are pattern matches; read the printed
samples before counting them, since a session that works on the hook matches too.

Usage: python -I lang_drift.py <project transcript dir> [--exclude <session-id>]...
       [--since YYYY-MM-DD] [--until YYYY-MM-DD] [--samples N]
--since is inclusive, --until exclusive; both compare UTC transcript dates.
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

HAN = re.compile(r"[㐀-䶿一-鿿]")
WORD = re.compile(r"[A-Za-z]{2,}")
STRIP = [
    re.compile(r"```.*?```", re.S),
    re.compile(r"`[^`]*`"),
    re.compile(r"<[^>]{1,200}>"),
    re.compile(r"\]\([^)]*\)"),
    re.compile(r"https?://\S+"),
    re.compile(r"[A-Za-z]:[\\/]\S+|(?:\.{0,2}/)?[\w.-]+/[\w./-]+"),
]
MENTION = re.compile(
    r"每一句都用繁體中文|identifiers 保留原文|PostToolBatch"
    r"|繁體中文[^。\n]{0,12}提醒|提醒[^。\n]{0,12}繁體中文"
    r"|reminder[^.\n]{0,40}(?:Chinese|繁體)",
    re.I,
)
VISIBLE_TOOL_FIELDS = {
    "mcp__ccd_turn__wrap_up": ("recap", "ask"),
    "mcp__ccd_turn__update_plan": ("intro",),
    "AskUserQuestion": (),
}


def lang_of(text: str) -> str:
    for pattern in STRIP:
        text = pattern.sub(" ", text)
    han = len(HAN.findall(text))
    words = len(WORD.findall(text))
    if han + words < 4:
        return "short"
    ratio = han / (han + words)
    if ratio < 0.1:
        return "en"
    if ratio >= 0.3:
        return "zh"
    return "mixed"


def excerpt(match) -> str:
    """The matched mention with a little surrounding text, or an empty string."""
    if not match:
        return ""
    return " ".join(match.string[max(match.start() - 40, 0):match.end() + 40].split())


def text_of(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict):
                if block.get("type") == "text":
                    parts.append(block.get("text", ""))
                elif block.get("type") == "tool_result":
                    parts.append(text_of(block.get("content")))
        return "\n".join(parts)
    return ""


def classify_user(entry: dict, tool_names: dict) -> tuple[str, str]:
    """Return (trigger kind, text) for a user entry that enters the model context."""
    message = entry.get("message") or {}
    content = message.get("content")
    if entry.get("isCompactSummary"):
        return "compact_summary", text_of(content)
    if isinstance(content, list) and any(
        isinstance(b, dict) and b.get("type") == "tool_result" for b in content
    ):
        ids = [b.get("tool_use_id") for b in content if isinstance(b, dict) and b.get("type") == "tool_result"]
        name = tool_names.get(ids[0], "?") if ids else "?"
        if name.startswith("mcp__"):
            name = "mcp:" + name.split("__")[1]
        return f"tool_result:{name}", text_of(content)
    text = text_of(content)
    head = text.lstrip()[:200]
    if entry.get("isMeta"):
        if "Base directory for this skill" in text:
            return "skill_body", text
        return "meta", text
    for marker, kind in (
        ("<task-notification", "task_notification"),
        ("<side-sessions-event", "side_sessions_event"),
        ("<ci-monitor-event", "ci_monitor_event"),
        ("<command-name>", "slash_command"),
        ("<local-command", "local_command"),
    ):
        if head.startswith(marker) or marker in head:
            return kind, text
    return "human", text


SEEN: set = set()
# API message id -> date, for every assistant message that called a tool: one tool batch each.
BATCHES: dict = {}


def scan(path: Path):
    tool_names: dict[str, str] = {}
    steps_since_human = 0
    prev_out = "none"
    pending: list = []
    compacts = 0
    since_compact = 0
    trigger, trigger_lang = "start", "none"
    human_lang = "none"
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle):
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entry.get("isSidechain"):
                continue
            uid = entry.get("uuid")
            if uid and entry.get("type") == "assistant":
                if uid in SEEN:
                    continue
                SEEN.add(uid)
            kind = entry.get("type")
            if kind == "system" and entry.get("subtype") == "compact_boundary":
                compacts += 1
                since_compact = 0
                trigger, trigger_lang = "compact", "none"
                continue
            if kind == "attachment":
                attachment = entry.get("attachment") or {}
                atype = attachment.get("type")
                if atype in ("silent_turn_reminder", "hook_additional_context", "queued_command"):
                    body = attachment.get("text") or attachment.get("prompt") or attachment.get("content") or ""
                    if isinstance(body, list):
                        body = "\n".join(str(x) for x in body)
                    trigger, trigger_lang = f"att:{atype}", lang_of(str(body))
                continue
            if kind == "user":
                trig, text = classify_user(entry, tool_names)
                trigger, trigger_lang = trig, lang_of(text)
                if trig.startswith("tool_result"):
                    steps_since_human += 1
                if trig in ("human", "compact_summary", "task_notification", "side_sessions_event"):
                    for row in pending:
                        row["interim"] = False
                    pending = []
                if trig == "human":
                    human_lang = trigger_lang
                    steps_since_human = 0
                continue
            if kind != "assistant":
                continue
            message = entry.get("message") or {}
            usage = message.get("usage") or {}
            ctx = sum(int(usage.get(k) or 0) for k in (
                "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
            for block in message.get("content") or []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    tool_names[block.get("id")] = block.get("name", "?")
                    BATCHES[message.get("id")] = entry.get("timestamp", "")[:10]
                    if block.get("name") not in ("mcp__ccd_turn__wrap_up",):
                        for row in pending:
                            row["interim"] = True
                        pending = []
                    fields = VISIBLE_TOOL_FIELDS.get(block.get("name"))
                    if fields is None:
                        continue
                    data = block.get("input") or {}
                    texts = [str(data.get(f, "")) for f in fields]
                    if block.get("name") == "AskUserQuestion":
                        texts = [q.get("question", "") for q in data.get("questions", []) if isinstance(q, dict)]
                    text = " ".join(t for t in texts if t)
                    source = "tool:" + block.get("name").split("__")[-1]
                elif block.get("type") == "text":
                    text = block.get("text", "")
                    source = "text"
                else:
                    continue
                lang = lang_of(text)
                if lang == "short":
                    continue
                row = {
                    "session": path.stem[:8], "line": line_no, "ts": entry.get("timestamp", "")[:16],
                    "source": source, "lang": lang, "ctx": ctx, "compacts": compacts,
                    "since_compact": since_compact, "trigger": trigger, "trigger_lang": trigger_lang,
                    "human_lang": human_lang, "snippet": " ".join(text.split())[:140],
                    "steps": steps_since_human, "model": message.get("model", "?"), "prev_out": prev_out, "interim": False,
                    "mention": excerpt(MENTION.search(text)),
                }
                if source == "text":
                    pending.append(row)
                prev_out = lang
                since_compact += 1
                yield row


def rate(rows):
    n = len(rows)
    en = sum(1 for r in rows if r["lang"] == "en")
    return f"{en:4d}/{n:5d} = {100 * en / n:5.1f}%" if n else "   -/    0"


def table(title, rows, key, order=None):
    groups = collections.defaultdict(list)
    for r in rows:
        groups[key(r)].append(r)
    print(f"\n## {title}  (en / all)")
    for k in order or sorted(groups, key=lambda g: -len(groups[g])):
        if k in groups:
            print(f"  {str(k):38s} {rate(groups[k])}")


def main(argv):
    directory = Path(argv[1])
    exclude = tuple(argv[i + 1] for i, arg in enumerate(argv) if arg == "--exclude")
    since = argv[argv.index("--since") + 1] if "--since" in argv else ""
    until = argv[argv.index("--until") + 1] if "--until" in argv else "9999"
    samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 0
    rows = []
    for path in sorted(directory.glob("*.jsonl")):
        if exclude and path.stem.startswith(exclude):
            continue
        rows.extend(scan(path))
    rows = [r for r in rows if since <= r["ts"][:10] < until]
    batches = sum(1 for date in BATCHES.values() if since <= date < until)
    print(f"sessions={len({r['session'] for r in rows})} visible_texts={len(rows)} "
          f"lang={dict(collections.Counter(r['lang'] for r in rows))}")
    interim = sum(1 for r in rows if r["source"] == "text" and r["interim"])
    print("\n## side effects of the reminder")
    print(f"  interim texts per tool batch           {interim}/{batches} = {interim / batches if batches else 0:.3f}")
    mentions = [r for r in rows if r["mention"]]
    print(f"  visible texts mentioning the reminder  {len(mentions)}/{len(rows)}")
    for r in mentions:
        print(f"    {r['session']} L{r['line']} {r['ts']} {r['source']}: {r['mention']}")
    table("by source", rows, lambda r: r["source"])
    table("by human prompt language (last human message)", rows, lambda r: r["human_lang"])
    zh_human = [r for r in rows if r["human_lang"] in ("zh", "mixed")]
    print(f"\n-- below: only rows whose last human prompt was zh/mixed (n={len(zh_human)}) --")
    table("by output position since last compact", zh_human,
          lambda r: "after compact" if r["compacts"] and r["since_compact"] < 3 else
          ("no compact yet" if not r["compacts"] else "later"),
          ["no compact yet", "after compact", "later"])
    table("by output index after compact (compacted sessions)", [r for r in zh_human if r["compacts"]],
          lambda r: min(r["since_compact"], 10), list(range(11)))
    table("by context size", zh_human, lambda r: f"{min(r['ctx'] // 50000, 4) * 50}k+",
          ["0k+", "50k+", "100k+", "150k+", "200k+"])
    table("by context size (fine)", zh_human, lambda r: f"{min(r['ctx'] // 100000, 6) * 100}k+",
          [f"{i*100}k+" for i in range(7)])
    table("by tool steps since last human message", zh_human,
          lambda r: "0" if r["steps"] == 0 else "1-5" if r["steps"] <= 5 else "6-20" if r["steps"] <= 20
          else "21-60" if r["steps"] <= 60 else "61+", ["0", "1-5", "6-20", "21-60", "61+"])
    table("by previous visible output language", zh_human, lambda r: r["prev_out"])
    table("text only: interim (tool call follows) vs final", [r for r in zh_human if r["source"] == "text"],
          lambda r: "interim" if r["interim"] else "final")
    table("by model", zh_human, lambda r: r["model"])
    onset_pool = [r for r in zh_human if r["prev_out"] == "zh"]
    table("ONSET: P(en | previous output zh) by trigger kind", onset_pool, lambda r: r["trigger"])
    table("ONSET: by tool steps since human", onset_pool,
          lambda r: "0" if r["steps"] == 0 else "1-5" if r["steps"] <= 5 else "6-20" if r["steps"] <= 20
          else "21-60" if r["steps"] <= 60 else "61+", ["0", "1-5", "6-20", "21-60", "61+"])
    table("ONSET: interim vs final (text only)", [r for r in onset_pool if r["source"] == "text"],
          lambda r: "interim" if r["interim"] else "final")
    sessions_61 = collections.Counter(r["session"] for r in zh_human if r["steps"] > 60 and r["lang"] == "en")
    print("\n61+ step en rows by session:", dict(sessions_61.most_common(8)))
    table("by trigger language", zh_human, lambda r: r["trigger_lang"])
    table("by trigger kind", zh_human, lambda r: r["trigger"])
    table("by session", zh_human, lambda r: r["session"])
    if samples:
        en_rows = [r for r in zh_human if r["lang"] == "en"]
        print(f"\n## en samples (first {samples} of {len(en_rows)})")
        for r in en_rows[:samples]:
            print(f"  {r['session']} L{r['line']} {r['ts']} ctx={r['ctx']//1000}k c={r['compacts']}/"
                  f"{r['since_compact']} {r['source']} <- {r['trigger']}({r['trigger_lang']}): {r['snippet']}")


if __name__ == "__main__":
    main(sys.argv)
