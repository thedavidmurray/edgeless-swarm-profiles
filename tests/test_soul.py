"""Soul.md validation tests."""
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
PROFILES = ["hive", "kilo", "beau", "scribe", "edgeless-cc"]


@pytest.mark.parametrize("profile", PROFILES)
def test_soul_md_exists_and_is_nonempty(profile):
    path = REPO_ROOT / "profiles" / profile / "soul.md"
    text = path.read_text()
    assert len(text) > 100, f"{profile}/soul.md must be >100 chars"
    assert "Edgeless" in text or "swarm" in text.lower() or profile in text.lower(), \
        f"{profile}/soul.md must reference Edgeless, swarm, or the agent name"


@pytest.mark.parametrize("profile", PROFILES)
def test_soul_md_has_protocol_section(profile):
    path = REPO_ROOT / "profiles" / profile / "soul.md"
    text = path.read_text()
    assert "##" in text, f"{profile}/soul.md should have markdown headers"
