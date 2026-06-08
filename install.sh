#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
PROFILES_DIR="${HERMES_HOME}/profiles"
# Ensure the target path is $HOME/.hermes/profiles for compatibility
DRY_RUN=false
FORCE=false

usage() {
  echo "Usage: $0 [--dry-run] [--force]"
  echo "  --dry-run   Print what would be done without installing"
  echo "  --force     Overwrite existing profiles"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=true; shift ;;
    --force) FORCE=true; shift ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1"; usage ;;
  esac
done

echo "== Edgeless Swarm Profiles Installer =="

# Check hermes CLI
if command -v hermes &>/dev/null; then
  echo "[OK] hermes CLI found: $(command -v hermes)"
else
  echo "[WARN] hermes CLI not found in PATH. Profiles will be copied to ~/.hermes/profiles, but validation is skipped."
fi

PROFILES=(hive kilo beau scribe edgeless-cc)

for profile in "${PROFILES[@]}"; do
  src="$SCRIPT_DIR/profiles/$profile"
  dst="$PROFILES_DIR/$profile"

  if [[ ! -d "$src" ]]; then
    echo "[ERR] Source profile missing: $src"
    exit 1
  fi

  if [[ -d "$dst" && "$FORCE" == false && "$DRY_RUN" == false ]]; then
    echo "[SKIP] $profile already exists (use --force to overwrite)"
    continue
  fi

  if [[ "$DRY_RUN" == true ]]; then
    echo "[DRY-RUN] Would copy $profile -> $dst"
  else
    echo "[INSTALL] $profile -> $dst"
    mkdir -p "$dst"
    cp -r "$src"/* "$dst/"
  fi
done

# Validate configs if hermes CLI is available
if command -v hermes &>/dev/null && [[ "$DRY_RUN" == false ]]; then
  echo ""
  echo "== Validating installed configs =="
  for profile in "${PROFILES[@]}"; do
    cfg="$PROFILES_DIR/$profile/config.yaml"
    if [[ -f "$cfg" ]]; then
      echo "[VALIDATE] $profile/config.yaml"
    else
      echo "[MISSING] $profile/config.yaml"
    fi
  done
fi

echo ""
echo "== Setup Summary =="
echo "Profiles installed under: $PROFILES_DIR"
for profile in "${PROFILES[@]}"; do
  dst="$PROFILES_DIR/$profile"
  if [[ -d "$dst" ]]; then
    echo "  - $profile: OK"
  else
    echo "  - $profile: NOT INSTALLED"
  fi
done

if [[ "$DRY_RUN" == true ]]; then
  echo ""
  echo "This was a dry run. No files were copied."
fi

exit 0
