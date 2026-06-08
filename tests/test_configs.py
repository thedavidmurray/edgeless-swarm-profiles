"""Config validation tests: verify YAML syntax and required fields."""
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
PROFILES = ["hive", "kilo", "beau", "scribe", "edgeless-cc"]

REQUIRED_TOP_LEVEL_KEYS = {
    "model",
    "agent",
    "memory",
    "toolsets",
    "terminal",
    "web",
    "browser",
    "checkpoints",
    "tool_loop_guardrails",
    "compression",
    "context",
    "skills",
    "discord",
    "cron",
    "approvals",
}

REQUIRED_MODEL_KEYS = {"default", "provider", "base_url", "api_mode"}
REQUIRED_AGENT_KEYS = {"max_turns", "gateway_timeout", "default_personality"}
REQUIRED_MEMORY_KEYS = {"memory_enabled", "user_profile_enabled", "memory_char_limit"}
REQUIRED_TERMINAL_KEYS = {"backend", "timeout", "cwd"}
REQUIRED_DISCORD_KEYS = {"enabled"}


@pytest.mark.parametrize("profile", PROFILES)
def test_config_yaml_is_valid(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    text = path.read_text()
    data = yaml.safe_load(text)
    assert isinstance(data, dict), f"{profile}/config.yaml must be a YAML mapping"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_has_required_top_level_keys(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    missing = REQUIRED_TOP_LEVEL_KEYS - set(data.keys())
    assert not missing, f"{profile}/config.yaml missing keys: {missing}"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_model_section(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    model = data.get("model", {})
    missing = REQUIRED_MODEL_KEYS - set(model.keys())
    assert not missing, f"{profile}/config.yaml model section missing: {missing}"
    assert model["default"], f"{profile}/config.yaml model.default must be non-empty"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_agent_section(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    agent = data.get("agent", {})
    missing = REQUIRED_AGENT_KEYS - set(agent.keys())
    assert not missing, f"{profile}/config.yaml agent section missing: {missing}"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_memory_section(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    memory = data.get("memory", {})
    missing = REQUIRED_MEMORY_KEYS - set(memory.keys())
    assert not missing, f"{profile}/config.yaml memory section missing: {missing}"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_toolsets_is_list(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    toolsets = data.get("toolsets", [])
    assert isinstance(toolsets, list), f"{profile}/config.yaml toolsets must be a list"
    assert len(toolsets) > 0, f"{profile}/config.yaml toolsets must not be empty"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_terminal_section(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    terminal = data.get("terminal", {})
    missing = REQUIRED_TERMINAL_KEYS - set(terminal.keys())
    assert not missing, f"{profile}/config.yaml terminal section missing: {missing}"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_discord_section(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    discord = data.get("discord", {})
    assert "enabled" in discord, f"{profile}/config.yaml discord.enabled must be present"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_cron_section(profile):
    path = REPO_ROOT / "profiles" / profile / "config.yaml"
    data = yaml.safe_load(path.read_text())
    cron = data.get("cron", {})
    assert isinstance(cron, dict), f"{profile}/config.yaml cron must be a dict"


@pytest.mark.parametrize("profile", PROFILES)
def test_config_has_cron_examples(profile):
    path = REPO_ROOT / "profiles" / profile / "cron" / "jobs.json"
    assert path.is_file(), f"{profile}/cron/jobs.json must exist"
    jobs = yaml.safe_load(path.read_text())
    assert isinstance(jobs, dict), f"{profile}/cron/jobs.json must be a JSON/YAML dict"
    assert "jobs" in jobs, f"{profile}/cron/jobs.json must have a 'jobs' key"
    assert isinstance(jobs["jobs"], list), f"{profile}/cron/jobs.json jobs must be a list"
    assert len(jobs["jobs"]) > 0, f"{profile}/cron/jobs.json must contain at least one example job"


@pytest.mark.parametrize("profile", PROFILES)
def test_distribution_yaml_is_valid(profile):
    path = REPO_ROOT / "profiles" / profile / "distribution.yaml"
    data = yaml.safe_load(path.read_text())
    assert isinstance(data, dict), f"{profile}/distribution.yaml must be a mapping"
    assert "name" in data, f"{profile}/distribution.yaml missing 'name'"
    assert "version" in data, f"{profile}/distribution.yaml missing 'version'"
    assert "description" in data, f"{profile}/distribution.yaml missing 'description'"
    assert "hermes_requires" in data, f"{profile}/distribution.yaml missing 'hermes_requires'"


@pytest.mark.parametrize("profile", PROFILES)
def test_distribution_yaml_name_matches(profile):
    path = REPO_ROOT / "profiles" / profile / "distribution.yaml"
    data = yaml.safe_load(path.read_text())
    assert data["name"] == profile, f"{profile}/distribution.yaml name must match profile directory"
