from pathlib import Path

import pytest

import radiolog
from radiolog import config


def test_package_imports():
    assert radiolog.__version__


def test_load_reads_environment(tmp_path):
    cfg = config.load(
        {
            "RADIOLOG_SERIAL_PORT": "COM99",
            "RADIOLOG_STATE_DIR": str(tmp_path),
            "RADIOLOG_LLM_URL": "http://127.0.0.1:9/v1",
        }
    )
    assert cfg.serial_port == "COM99"
    assert cfg.state_dir == tmp_path
    assert cfg.db_path == tmp_path / "radiolog.db"
    assert cfg.llm_url == "http://127.0.0.1:9/v1"


def test_defaults_keep_state_outside_the_checkout():
    cfg = config.load({"RADIOLOG_SERIAL_PORT": "COM99"})
    assert cfg.state_dir == Path.home() / ".radiolog"
    assert cfg.llm_url == config.DEFAULT_LLM_URL


def test_load_defaults_to_process_environment(monkeypatch, tmp_path):
    monkeypatch.setenv("RADIOLOG_SERIAL_PORT", "/dev/ttyACM0")
    monkeypatch.setenv("RADIOLOG_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("RADIOLOG_LLM_URL", raising=False)
    cfg = config.load()
    assert cfg.serial_port == "/dev/ttyACM0"
    assert cfg.state_dir == tmp_path


@pytest.mark.parametrize("value", [None, "", "   "])
def test_missing_serial_port_fails_loudly(value):
    env = {} if value is None else {"RADIOLOG_SERIAL_PORT": value}
    with pytest.raises(config.ConfigError, match="RADIOLOG_SERIAL_PORT"):
        config.load(env)
