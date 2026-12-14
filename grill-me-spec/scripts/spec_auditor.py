#!/usr/bin/env python3
import sys
import re
from pathlib import Path

REQUIRED_SECTIONS = [
    "## 1. Objective & Scope",
    "## 2. Architecture & Data Contracts",
    "## 3. Edge Cases & Failure Modes",
    "## 4. Decision Log",
    "## 5. Verification Plan",
]

PLACEHOLDER_PATTERNS = [
    r"\[TBD\]",
    r"\[TODO\]",
    r"\bTBD\b",
    r"\bTODO\b",
    r"\?\?\?",
]

def audit_spec(filepath: Path) -> list[str]:
    issues = []
    if not filepath.exists():
        return [f"Spec file '{filepath}' does not exist. Complete the interview and write SPEC.md first."]

    content = filepath.read_text(encoding="utf-8")
    lines = content.splitlines()

    if not re.search(r"^STATUS:\s*LOCKED\s*$", content, re.MULTILINE):
        issues.append("Spec is not locked. Header must contain 'STATUS: LOCKED' after explicit user approval.")

    for section in REQUIRED_SECTIONS:
        if section not in content:
            issues.append(f"Missing required section: '{section}'")

    for idx, line in enumerate(lines, start=1):
        for pattern in PLACEHOLDER_PATTERNS:
            if re.search(pattern, line):
                issues.append(f"Line {idx}: Unresolved placeholder detected ('{line.strip()}'). Resolve before coding.")

    if len(lines) < 20:
        issues.append("SPEC.md is too brief (< 20 lines). Ensure all design branches and edge cases are documented.")

    return issues

def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("SPEC.md")
    issues = audit_spec(target)

    if issues:
        print(f"\n❌ Spec Audit Failed ({target}):")
        for issue in issues:
            print(f"   - {issue}")
        print("\nDo NOT write implementation code until SPEC.md passes all checks.")
        sys.exit(1)

    print(f"✅ Spec Audit Passed: '{target}' is locked and complete. You may begin implementation.")
    sys.exit(0)

if __name__ == "__main__":
    main()
