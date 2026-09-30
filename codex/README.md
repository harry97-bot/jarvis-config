# Codex ZETVIS Configuration

This directory is a Codex-oriented backup of the local ZETVIS/JARVIS agent configuration.

## Contents

- `AGENTS.md` - global Codex agent routing and persona instructions.
- `ZETVIS_INSTALL_MANIFEST.json` - local install manifest snapshot.
- `skills/` - local Codex skill folders from `~/.codex/skills`.
- `skills/swag/` - SWAG full-stack development, security, automation, and Git delivery agent.
- `memory/` - Markdown memory files from `~/.codex/memory`.

Secrets, local databases, runtime logs, and credential files are intentionally excluded by the repository `.gitignore`.

## Completed specialist agents

`skills/money/` and its ten financial specialists are included in this Codex bundle.
MONEY provides request-specific routing, a shared data contract, and an offline
single-currency cash/net-worth calculator. It does not connect to accounts or
execute financial transactions. The matching `agents/skills/` copies are kept in sync.
`AGENTS.md` also connects HARRISON to the existing SWAG development skill.

Install the individual non-system skill folders into `~/.codex/skills/`, preserving
existing customizations with a backup. The repository's `.system` folder is a
historical backup; use the system skills supplied by the current Codex runtime.
Merge the additional specialist routing section of `AGENTS.md` into your global
instructions if those instructions already contain customizations.

Validate the calculator with `python -m unittest discover -s tests -v` from the
repository root. Run `skills/money/scripts/snapshot.py --help` for its CLI; its
input contract is in `skills/money/references/data-contract.md`.
