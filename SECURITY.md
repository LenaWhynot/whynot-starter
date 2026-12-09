# Security

WhyNot Starter is a template for a personal AI workspace (Claude Code / Codex) aimed at
non-engineers. Its security model is deliberately simple:

- **Default permission mode.** Use the client's standard permissions and restrict work to the project folder. Prompts depend on the client, active tools and settings.
- **Secrets stay in `.env`**, which git ignores. The agent may create and extend `.env`, but never prints its contents. If a secret is exposed (chat, screen, commit), the agent tells the owner to rotate it.
- **Guardrails, not a vault.** `.claude/settings.json` denies specified shell patterns in Claude Code. Codex has its own permission controls. An optional Claude-specific hook for additional checks is described in [`prompts/env-guard.md`](prompts/env-guard.md).
- **Third-party skills are reviewed before install** with [`skill-security-check`](.claude/skills/skill-security-check/SKILL.md). The agent reads every instruction and script file, flags dangerous operations, and returns a verdict. It installs nothing until the owner gives an explicit yes.

## Test cases

[`security/cases/`](security/cases/) contains documented review runs against inert, synthetic
malicious skills. Each case includes the planted techniques, the review output and what changed in the checklist afterwards.

## Reporting a vulnerability

Please use GitHub's **Report a vulnerability** button on the repository's *Security* tab
(private report). Please don't open a public issue for anything that could put users' secrets at risk.
