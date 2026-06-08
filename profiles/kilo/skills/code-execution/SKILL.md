# Skill: Code Execution

## Description
Execute code, run tests, build artifacts, and perform low-blast implementation tasks.

## Usage
- Trigger: `[TYPE:EXECUTE]` from Hive
- Input: Code snippet, test command, or build instruction
- Output: Execution result, artifact, or error report

## Capabilities
- Run Python, Node.js, and shell scripts in isolated containers
- Execute test suites and capture coverage
- Build and package artifacts
- Apply patches and validate with diff review

## Examples
```
[FROM:Hive][TO:Kilo][TYPE:EXECUTE][REF:EDGA-015]
Run the full test suite for the Paperclip API and report coverage.
```
