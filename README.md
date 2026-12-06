# radiolog

RADIOLOG keeps a personal record of MeshCore channel traffic, heard through a USB-serial companion
radio. It is growing into an analytics database, a store of questions asked on air (a source for the
Offband docs), and **Offband-Muninn**, a helper bot that answers Offband questions on `#offband` from a
curated FAQ, using a local LLM.

Plan and progress: [Feature #1](https://github.com/OffbandMesh/radiolog/issues/1).

## Status

Bootstrap only. There is no capture code yet; slice 1 (capture) is next.

## Setup

Requires Python 3.11 or newer.

```
python -m pip install -e ".[dev]"
ruff check .
pytest
```

## Configuration

Everything host-specific comes from the environment, so the same code runs on a Windows PC or a Pi.

| Variable | Required | Default | Meaning |
|---|---|---|---|
| `RADIOLOG_SERIAL_PORT` | yes | none | The companion radio's serial port, e.g. `COM13` or `/dev/ttyACM0` |
| `RADIOLOG_STATE_DIR` | no | `~/.radiolog` | Where the database, captures and local lists live |
| `RADIOLOG_LLM_URL` | no | `http://localhost:1234/v1` | An OpenAI-compatible local server, such as LM Studio |

A missing required setting stops startup with a clear error.

## What never goes in this repo

Captured traffic, the database, logs, local config and the bot's moderation lists stay in
`RADIOLOG_STATE_DIR` on the host. The repo holds code and `*.example` templates only.

## License

MIT
