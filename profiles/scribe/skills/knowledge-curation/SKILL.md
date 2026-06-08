# Skill: Knowledge Curation

## Description
Curate, organize, and enrich the swarm's knowledge base. Maintain documentation quality, index research findings, and produce structured summaries.

## Usage
- Trigger: `[TYPE:ENRICH]` from any swarm agent
- Input: Raw research, code docs, or unstructured notes
- Output: Structured markdown, indexed entries, or summary digests

## Capabilities
- Convert unstructured notes into structured markdown
- Maintain cross-referenced indices (AGENTS.md, runbooks, architecture decisions)
- Generate TL;DR summaries for long documents
- Validate documentation freshness and flag stale pages

## Examples
```
[FROM:Kilo][TO:Scribe][TYPE:ENRICH][REF:EDGA-042]
Please document the new auth flow in AGENTS.md and index it under Security.
```
