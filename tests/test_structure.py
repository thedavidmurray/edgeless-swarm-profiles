"""Structure tests: verify the repo layout matches spec."""
import os
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
PROFILES = ["hive", "kilo", "beau", "scribe", "edgeless-cc"]


def test_repo_root_exists():
    assert REPO_ROOT.is_dir()


def test_profiles_directory_exists():
    assert (REPO_ROOT / "profiles").is_dir()


@pytest.mark.parametrize("profile", PROFILES)
def test_profile_directory_exists(profile):
    assert (REPO_ROOT / "profiles" / profile).is_dir()


@pytest.mark.parametrize("profile", PROFILES)
def test_profile_config_yaml_exists(profile):
    assert (REPO_ROOT / "profiles" / profile / "config.yaml").is_file()


@pytest.mark.parametrize("profile", PROFILES)
def test_profile_soul_md_exists(profile):
    assert (REPO_ROOT / "profiles" / profile / "soul.md").is_file()


@pytest.mark.parametrize("profile", PROFILES)
def test_profile_skills_directory_exists(profile):
    assert (REPO_ROOT / "profiles" / profile / "skills").is_dir()


@pytest.mark.parametrize("profile", PROFILES)
def test_profile_distribution_yaml_exists(profile):
    assert (REPO_ROOT / "profiles" / profile / "distribution.yaml").is_file()


def test_install_sh_exists():
    assert (REPO_ROOT / "install.sh").is_file()


def test_readme_exists():
    assert (REPO_ROOT / "README.md").is_file()


def test_root_distribution_yaml_exists():
    assert (REPO_ROOT / "distribution.yaml").is_file()


def test_install_sh_is_executable():
    assert os.access(REPO_ROOT / "install.sh", os.X_OK)


@pytest.mark.parametrize("profile", PROFILES)
def test_profile_skills_have_skill_md(profile):
    skills_dir = REPO_ROOT / "profiles" / profile / "skills"
    skill_files = list(skills_dir.rglob("SKILL.md"))
    assert len(skill_files) >= 1, f"Profile {profile} has no SKILL.md files"
