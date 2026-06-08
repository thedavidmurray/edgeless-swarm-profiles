# Skill: Architecture Review

## Description
Conduct design reviews, produce architecture decision records (ADRs), and validate technical plans against swarm constraints.

## Usage
- Trigger: `[TYPE:ARCH]` from Hive or any agent
- Input: Design proposals, PRDs, or technical questions
- Output: ADRs, risk assessments, or revised plans

## Capabilities
- Review PRDs and produce ADRs with trade-off analysis
- Identify coupling, blast radius, and rollback risks
- Recommend swarm routing (which agent should own what)
- Flag when a plan exceeds cost or safety thresholds

## Examples
```
[FROM:Hive][TO:EdgelessCC][TYPE:ARCH][REF:EDGA-007]
Review the proposed microservice split for Paperclip. ADR + risk matrix.
```
