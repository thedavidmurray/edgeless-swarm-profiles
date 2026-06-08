# Skill: Swarm Coordination

## Description
Route tasks, monitor agent health, and maintain alignment across the Edgeless swarm.

## Usage
- Trigger: Human request or cron heartbeat
- Input: Task description, agent status, or alert
- Output: Routed task, status report, or recommendation

## Capabilities
- Parse compact protocol envelopes and dispatch to correct agent
- Produce daily alignment digests
- Recommend autonomy level (low/medium/high/destructive) for tasks
- Check gateway state and agent process health

## Examples
```
[FROM:Human][TO:Hive][TYPE:ROUTE]
Deploy the latest Paperclip build to staging.
```
