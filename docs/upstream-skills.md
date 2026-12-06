# Upstream Third-Party Skills & References Index

To keep `agent-research-harness` lightweight, self-contained, and license-clean, **third-party skills and reference libraries are never bundled or redistributed inside this repository**.

Below is a curated index of external upstream projects referenced during our local evaluations. Inspect each upstream repository's current `LICENSE` and terms directly before installing.

| Project / Skill | Upstream Source | Noted License / Redistribution Caveat | Typical Use |
| :--- | :--- | :--- | :--- |
| **Agent Skills Specification** | https://agentskills.io/specification | Open specification | Portable `SKILL.md` format & progressive disclosure standard |
| **Vercel `skills` CLI** | https://github.com/vercel-labs/skills | Open source (`npx skills add`) | Cross-host skill installation & lockfile management |
| **Anthropic Skills** | https://github.com/anthropics/skills | See upstream `LICENSE` | Official Claude skill patterns & marketplace reference |
| **Superpowers** (`systematic-debugging`, `verification-before-completion`) | https://github.com/obra/superpowers | MIT (verify upstream) | Structured debugging & completion verification workflows |
| **Source-Driven Development** | https://github.com/addyosmani/agent-skills | MIT (verify upstream) | Version-matched official docs & compatibility verification |
| **Evaluate Existing Solutions** | Paul Hammond `dotfiles` | MIT (note: upstream license cites CC BY-SA 4.0 for `cli-design/` derivatives; verify upstream) | Structured build-vs-buy & candidate evaluation |
| **Diagnosing Bugs** | https://github.com/mattpocock/skills | MIT (verify upstream) | Multi-phase hard bug & performance regression diagnosis |
| **UI / Interface / Design Skills** (`better-*`, `hallmark`, `diagram-design`, `ui-ux-pro-max`) | `jakubkrehel/skills`, `Nutlope/hallmark`, `cathrynlavery/diagram-design`, `nextlevelbuilder/ui-ux-pro-max-skill` | Mixed upstream licenses / third-party media credits — **verify each upstream `LICENSE` before use** | Specialized frontend, visual review, and diagramming workflows |
| **Gitleaks** | https://github.com/gitleaks/gitleaks | MIT (CLI binary) | Offline zero-daemon Git staged secret scanning (`gitleaks git --staged --redact`) |
