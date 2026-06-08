# Edgeless Swarm Profiles

Meta-package of 5 Hermes agent profiles for the Edgeless swarm.

## Install

```bash
./install.sh
```

Dry-run first:
```bash
./install.sh --dry-run
```

Force overwrite existing profiles:
```bash
./install.sh --force
```

## Profiles

| Profile | Role | Model | Route Tag |
|---------|------|-------|-----------|
| **hive** | Swarm coordinator + human interface | Kimi K2p6 Turbo | — |
| **kilo** | Code execution specialist | Claude Sonnet | `[TYPE:EXECUTE]` |
| **beau** | VPS / infrastructure researcher | Kimi K2p6 Turbo | `[TYPE:VPS]` |
| **scribe** | Knowledge curation + docs | Kimi K2p6 Turbo | `[TYPE:ENRICH]` |
| **edgeless-cc** | Architecture + design reviews | Claude Sonnet | `[TYPE:ARCH]` |

## Compact Protocol

Bot-to-bot messages use a compact envelope:

```
[FROM:Sender][TO:Target][TYPE:OP][REF:EDGA-XXX]
<body>
```

Common abbreviations:
- `H>B` = Hive to Beau
- `H>K` = Hive to Kilo
- `H>S` = Hive to Scribe
- `H>CC` = Hive to Edgeless CC

## Swarm Topology

```
Human
  |
  v
Hive (coordinator)
  |---> Kilo       [code, tests, builds]
  |---> Beau       [infrastructure, VPS]
  |---> Scribe     [docs, knowledge]
  |---> EdgelessCC [architecture, ADRs]
```

## Autonomy Levels

- **Low blast**: ACT → Report after
- **Medium blast**: ACT → Post for visibility
- **High blast**: ASK once (2h deadline) → Auto-act on default
- **Destructive**: ALWAYS ASK → Wait for explicit approval

## Requirements

- Hermes >= 0.15.0
- `FIREWORKS_API_KEY` in environment (for most profiles)
- Per-profile Discord tokens if enabling bots

## License

MIT
