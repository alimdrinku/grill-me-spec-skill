# Grill Me Spec Architect (Claude Code Skill)

An upgraded, spec-locked planning skill created by [@alimdrinku](https://github.com/alimdrinku) for Claude Code.

Instead of letting Claude jump straight into writing code with hidden assumptions, **Grill Me Spec Architect** relentlessly interviews you one question at a time, checks existing files in your repo first, and compiles your answers into a locked `SPEC.md` file verified by a Python gatekeeper script before a single line of implementation code is written.

## What Makes It Different
- **One Question at a Time:** Never overwhelms you with a wall of 15 bulleted questions.
- **Codebase-First Discovery:** Inspects your existing files before asking questions it can already answer itself.
- **Deterministic Spec Lockfile (`spec_auditor.py`):** Blocks coding until `SPEC.md` exists, contains all required sections, has zero unresolved `[TBD]` placeholders, and carries explicit `STATUS: LOCKED` approval.

## Installation

### Project-Level Install (Recommended)
Run this from the root of your project:

```bash
mkdir -p .claude/skills
git clone https://github.com/alimdrinku/grill-me-spec-skill.git /tmp/grill-skill
cp -r /tmp/grill-skill/grill-me-spec .claude/skills/
rm -rf /tmp/grill-skill
```

### Global Install (All Projects)
```bash
mkdir -p ~/.claude/skills
git clone https://github.com/alimdrinku/grill-me-spec-skill.git /tmp/grill-skill
cp -r /tmp/grill-skill/grill-me-spec ~/.claude/skills/
rm -rf /tmp/grill-skill
```

## Usage
Invoke it before building any new feature, refactor, or architecture change:

```text
/grill-me-spec Add role-based authentication and team invites
```

## More Repositories
- [Next.js Anti-Slop Skill](https://github.com/alimdrinku/nextjs-anti-slop-skill)
- [50 Days of Python for Beginners](https://github.com/alimdrinku/50_Day_Python_for_Beginner)
