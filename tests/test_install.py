"""Installation tests: validate install.sh and hermes profile install compatibility."""
import os
import subprocess
import tempfile
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
PROFILES = ["hive", "kilo", "beau", "scribe", "edgeless-cc"]


class TestInstallScript:
    """Tests for install.sh behavior."""

    def test_install_sh_exists_and_is_executable(self):
        install_sh = REPO_ROOT / "install.sh"
        assert install_sh.is_file()
        assert os.access(install_sh, os.X_OK)

    def test_install_sh_hermes_check(self):
        install_sh = REPO_ROOT / "install.sh"
        text = install_sh.read_text()
        assert "hermes" in text.lower(), "install.sh should check for hermes CLI"

    def test_install_sh_copy_logic(self):
        install_sh = REPO_ROOT / "install.sh"
        text = install_sh.read_text()
        assert "~/.hermes/profiles" in text or "$HOME/.hermes/profiles" in text, \
            "install.sh should copy to ~/.hermes/profiles/"

    def test_install_sh_validation_logic(self):
        install_sh = REPO_ROOT / "install.sh"
        text = install_sh.read_text()
        assert "validate" in text.lower() or "hermes profile" in text.lower(), \
            "install.sh should validate installed configs"

    def test_install_sh_dry_run(self):
        """Run install.sh in a temp home and verify profiles land correctly."""
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["HOME"] = tmp
            env["HERMES_HOME"] = tmp + "/.hermes"
            result = subprocess.run(
                ["bash", str(REPO_ROOT / "install.sh"), "--dry-run"],
                capture_output=True,
                text=True,
                env=env,
                cwd=str(REPO_ROOT),
            )
            # Dry-run should exit 0 and print what it would do
            assert result.returncode == 0, f"install.sh --dry-run failed: {result.stderr}"
            assert "hive" in result.stdout.lower()
            assert "kilo" in result.stdout.lower()

    def test_install_sh_live_install(self):
        """Run install.sh in a temp home and verify profiles land correctly."""
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["HOME"] = tmp
            env["HERMES_HOME"] = tmp + "/.hermes"
            result = subprocess.run(
                ["bash", str(REPO_ROOT / "install.sh")],
                capture_output=True,
                text=True,
                env=env,
                cwd=str(REPO_ROOT),
            )
            assert result.returncode == 0, f"install.sh failed: {result.stderr}"
            for profile in PROFILES:
                profile_dir = Path(tmp) / ".hermes" / "profiles" / profile
                assert profile_dir.is_dir(), f"Profile {profile} not installed"
                assert (profile_dir / "config.yaml").is_file()
                assert (profile_dir / "soul.md").is_file()
                assert (profile_dir / "skills").is_dir()

    def test_install_sh_does_not_overwrite_without_force(self):
        """install.sh should skip existing profiles unless --force is passed."""
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["HOME"] = tmp
            env["HERMES_HOME"] = tmp + "/.hermes"
            profiles_dir = Path(tmp) / ".hermes" / "profiles" / "hive"
            profiles_dir.mkdir(parents=True)
            (profiles_dir / "config.yaml").write_text("existing: true\n")

            result = subprocess.run(
                ["bash", str(REPO_ROOT / "install.sh")],
                capture_output=True,
                text=True,
                env=env,
                cwd=str(REPO_ROOT),
            )
            assert result.returncode == 0
            # Should not overwrite without --force
            text = (profiles_dir / "config.yaml").read_text()
            assert "existing: true" in text, "install.sh overwrote existing profile without --force"


class TestHermesProfileInstall:
    """Tests for hermes profile install compatibility."""

    @pytest.mark.parametrize("profile", PROFILES)
    def test_profile_distribution_valid(self, profile):
        """Each profile directory should be a valid hermes profile install target."""
        profile_dir = REPO_ROOT / "profiles" / profile
        dist_yaml = profile_dir / "distribution.yaml"
        assert dist_yaml.is_file()
        data = yaml.safe_load(dist_yaml.read_text())
        assert "name" in data
        assert data["name"] == profile

    def test_root_distribution_valid(self):
        """The root distribution.yaml should be a valid manifest."""
        dist_yaml = REPO_ROOT / "distribution.yaml"
        assert dist_yaml.is_file()
        data = yaml.safe_load(dist_yaml.read_text())
        assert "name" in data
        assert "version" in data
        assert "description" in data
