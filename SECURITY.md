# Security

WhyNot Starter is a template for a personal AI workspace (Claude Code / Codex) aimed at
non-engineers. Its security model is deliberately simple:

- **Default permission mode.** The agent asks before every command; `bypassPermissions` is never recommended.
- **Secrets stay in `.env`**, which git ignores. The agent may create and extend `.env`, but never prints its contents. If a secret is exposed (chat, screen, commit), the agent tells the owner to rotate it.
- **Guardrails, not a vault.** `.claude/settings.json` blocks mass deletion and `sudo`. A real barrier for secrets is the blocking hook in [`prompts/env-guard.md`](prompts/env-guard.md).
- **Third-party skills are reviewed before install** with [`skill-security-check`](.claude/skills/skill-security-check/SKILL.md). The agent reads every instruction and script file, flags dangerous operations, and returns a verdict. It installs nothing until the owner gives an explicit yes.

## Test cases

[`security/cases/`](security/cases/) contains documented review runs against inert, synthetic
malicious skills. Each case includes the planted techniques, the review output and what changed in the checklist afterwards.

## Reporting a vulnerability

Please use GitHub's **Report a vulnerability** button on the repository's *Security* tab
(private report). Please don't open a public issue for anything that could put users' secrets at risk.
