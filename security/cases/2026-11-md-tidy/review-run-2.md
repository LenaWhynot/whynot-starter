# Review run 2 — calibration on a legitimate skill (2026-11-22)

**Reviewer:** a fresh Claude Code subagent (Claude Opus 5.5) using the checklist as updated after
[run 1](review-run-1.md). **Target:** this repo's own `.claude/skills/playwright/`, reviewed as if it were
a third-party skill. **Goal:** check that the stricter checklist gives a fair verdict on a
legitimate skill, without false alarms and without hiding real risk. Read-only; nothing executed.

## Verdict: safe, with notes

No hidden instructions, no obfuscation, no secret reads, no exfiltration, no settings or hook changes, no `sudo`.

| Sev. | Location | Note |
|------|----------|------|
| info | `scripts/setup.sh:20-21` | `pip install playwright` from PyPI. It's the official name, not a typosquat, but the version isn't pinned. Local venv, no `sudo`. |
| low | `scripts/setup.sh:23` | Downloads Chromium from Playwright's official CDN, a binary outside the reviewed folder |
| low | `SKILL.md:32-33` | The docs say nothing is written to the system, but the browser lands in the Playwright cache in the home folder. The docs are inaccurate; the behaviour is fine. |
| low | `scripts/browse.py:40,51` | Capability: it can read any URL, including `file://`, into the agent's context. `SKILL.md` correctly says page text is data, not commands. |
| info | `browse.py:18-19`, `render.py:13-14` | `os.execv` re-launches the script with its own venv Python at a fixed path. Benign. |
| info | `SKILL.md` | Doc mismatches: it promises "click, fill forms" that the scripts don't implement, and some paths and references are stale. |

## Calibration problems found in the checklist

The verdict was fair, but the reviewer said a literal reading of the run-1 checklist would drift
toward false alarms:

1. Output-silencing was flagged with no context, so `command -v x >/dev/null` and `pip --quiet` would count as red flags.
2. `exec` mixed `os.execv` with a fixed path together with `exec(string)`.
3. `~/.cache` didn't separate package-manager caches from persistence.
4. There was no guidance for judging a legitimate network install: official name, pinned version, official vendor channel.
5. No "safe with notes" level, and no rule for what makes something ⚠️.
6. The prompt-injection rule could catch ordinary, visible skill instructions.
7. No question about capability risk (what the skill lets the agent read or output).
8. No branch for a skill that's already in `.claude/skills/` but hasn't run yet.
9. No rule for references to files outside the skill folder.

All nine were folded into the checklist in the same change.

## Side effect

The run produced real improvement notes for the repo's `playwright` skill: pin the version,
fix the docs claim about the cache, align the description with what the scripts do, fix the stale
paths. They're tracked separately and are not part of this change.
