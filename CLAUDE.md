# radiolog -- Project CLAUDE.md

> Read and follow the development standards in `STANDARDS.local.md` (gitignored, per-host), which point at
> `C:\Dev\DifferentWire\standards\CLAUDE-BASE.md` and `SAFELANE.md`. Those are canon. This file only
> extends them; if there is a conflict, the standards win. Repo-local working notes that must not be
> published live in `CLAUDE.local.md` (also gitignored).

## What radiolog is

RADIOLOG is a host-side service that talks to a MeshCore **USB-serial companion radio** and keeps what it
hears. It grows in slices, each benched before the next (Feature #1):

1. **Capture**: the raw RX feed and channel messages, stored in SQLite with the raw bytes kept.
2. **Record and browse**: a durable traffic history with retention.
3. **Analytics**: queries over that history.
4. **Question store**: questions asked on `#offband`, curated by a person into FAQ entries.
5. **Bot**: the `Offband-Muninn` helper, answering on `#offband` from the curated FAQ through a
   **local** LLM (LM Studio's OpenAI-compatible server). No metered API tokens.

It is a separate body of work from the HEIMDALL and Observer efforts and shares no code with them.

## Project identity

| Channel | Value |
|---|---|
| Repo | `OffbandMesh/radiolog` (public). Default branch `main`. |
| Working dir | `C:\Dev\radiolog` (primary clone, never edited directly). Worktrees live in `C:\Dev\radiolog-worktrees\`. |
| Citadel | project **`radiolog`** (matches the repo basename, so no `dw-project` marker is needed). |
| Agent Mail | project key **`/c/Dev/radiolog`** (slug `c-dev-radiolog`). Never `app-c-dev-crosswire`. |
| Issues | **this repo's own issues.** Firmware-side work still goes to `OffbandMesh/meshcore-firmware`. |

## What is never committed

The repo holds **code and `*.example` templates only**. All of these are gitignored and live in the
per-host state directory (`RADIOLOG_STATE_DIR`, default `~/.radiolog`), never in a checkout:

- the SQLite database, capture logs and any exported traffic
- local config (`radiolog.toml`, `.env`), serial port names, radio identities
- the bot's **denylist** and any moderation lists: their contents must never appear in git, an issue,
  a PR, a commit message or a log line
- model files and LM Studio state

Channel traffic is other people's speech. It stays on the host. Never paste captured messages, sender
names or node keys into issues, PRs or chat beyond the minimum a diagnosis needs.

## Gates specific to this repo

- **The radio:** opening its serial port, sending on air, renaming the node and changing its channels
  are the owner's call. Ask before the first time in a session. Never flash or wipe it; that is
  firmware territory and its own gate.
- **The LLM:** starting or stopping LM Studio's server, or loading a model, needs the owner's OK.
  The bot never calls a metered API.
- **On-air output:** the bot is silent unless it has a curated answer, it is rate-limited and
  airtime-budgeted, and every reply fits the 160-byte channel limit (which includes the sender
  name and `": "`).

## Build and test

```
python -m pip install -e ".[dev]"
ruff check .
pytest
```

CI (`.github/workflows/ci.yml`) runs the same steps. The `ci-green` job is the required check on `main`.
Branch protection: PR required, `ci-green` required and up to date, rules apply to admins, linear
history, no force push, no deletion. Rebase is the only merge method.

## Git network calls

Git here signs in through `!gh auth git-credential` (set in this clone's config). Never let a git call
reach Git Credential Manager: it pops a sign-in window on the owner's desktop. For git network commands
outside this clone, run with `GCM_INTERACTIVE=never GIT_TERMINAL_PROMPT=0`.
