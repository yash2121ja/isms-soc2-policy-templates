#!/usr/bin/env python3
"""
AI Policy Editor — Add, Remove, or Modify content in existing policies using GROQ.

Usage:
    python edit_policy.py --policy "access_control_policy" --instruction "add a section about Zero Trust architecture"
    python edit_policy.py --policy "incident_response_plan" --instruction "remove the CIRT contact directory section"
    python edit_policy.py --policy "risk_management_policy" --instruction "update the risk scoring table to include a cyber risk score column"
    python edit_policy.py  # interactive mode

Environment Variables:
    GROQ_API_KEY: Your GROQ API key (required)
"""

import os
import sys
import argparse
import csv
import glob
import re
from datetime import date
from pathlib import Path

try:
    from groq import Groq
except ImportError:
    print("[ERROR] 'groq' package not found. Run: pip install groq")
    sys.exit(1)

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# ─────────────────────────────────────────────────────────────────────────────
ROOT_DIR    = os.path.dirname(os.path.abspath(__file__))
STATUS_CSV  = os.path.join(ROOT_DIR, "status", "policy_status.csv")
POLICY_DIRS = [
    os.path.join(ROOT_DIR, "policies", "isms"),
    os.path.join(ROOT_DIR, "policies", "security"),
    os.path.join(ROOT_DIR, "policies", "hr"),
    os.path.join(ROOT_DIR, "policies", "technical"),
    os.path.join(ROOT_DIR, "policies", "third-party"),
]

SYSTEM_PROMPT = (
    "You are a senior ISO 27001 Lead Auditor and SOC 2 policy expert. "
    "You edit and improve existing information security policies while preserving "
    "their professional tone, Markdown structure, compliance mappings, and document control metadata. "
    "You follow instructions precisely — adding, removing, or updating only what is asked."
)

# ─────────────────────────────────────────────────────────────────────────────
# File discovery
# ─────────────────────────────────────────────────────────────────────────────

def find_policy_file(keyword: str) -> str | None:
    """Find a policy file by keyword match against filename or path."""
    keyword_lower = keyword.lower().replace("-", "_").replace(" ", "_")
    matches = []
    for policy_dir in POLICY_DIRS:
        for filepath in glob.glob(os.path.join(policy_dir, "*.md")):
            fname = Path(filepath).stem.lower()
            if keyword_lower in fname or fname in keyword_lower:
                matches.append(filepath)

    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        print(f"\n[INFO] Multiple matches found for '{keyword}':")
        for i, m in enumerate(matches, 1):
            print(f"  {i}. {os.path.relpath(m, ROOT_DIR)}")
        choice = input("Select number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(matches):
            return matches[int(choice) - 1]
    return None


def list_all_policies() -> list[dict]:
    """Return all policy files with their relative path and display name."""
    policies = []
    for policy_dir in POLICY_DIRS:
        for filepath in sorted(glob.glob(os.path.join(policy_dir, "*.md"))):
            rel = os.path.relpath(filepath, ROOT_DIR).replace("\\", "/")
            name = Path(filepath).stem.replace("_", " ").title()
            policies.append({"name": name, "path": filepath, "rel": rel})
    return policies


# ─────────────────────────────────────────────────────────────────────────────
# Version management
# ─────────────────────────────────────────────────────────────────────────────

def bump_version(content: str) -> tuple[str, str]:
    """
    Extract current version from Document Control and increment minor version.
    Returns (new_version_str, updated_content).
    """
    # Match patterns like:  | **Version** | 1.0 |  or  Version: 1.0
    pattern = r'(\|\s*\*\*Version\*\*\s*\|\s*)(\d+)\.(\d+)(\s*\|)'
    match = re.search(pattern, content)
    if match:
        major = int(match.group(2))
        minor = int(match.group(3)) + 1
        new_ver = f"{major}.{minor}"
        new_content = re.sub(
            pattern,
            lambda m: f"{m.group(1)}{new_ver}{m.group(4)}",
            content,
            count=1
        )
        return new_ver, new_content

    # Fallback: plain "Version: 1.0" style
    pattern2 = r'(Version:\s*)(\d+)\.(\d+)'
    match2 = re.search(pattern2, content)
    if match2:
        major = int(match2.group(2))
        minor = int(match2.group(3)) + 1
        new_ver = f"{major}.{minor}"
        new_content = re.sub(
            pattern2,
            lambda m: f"{m.group(1)}{new_ver}",
            content,
            count=1
        )
        return new_ver, new_content

    return "1.1", content  # fallback


def update_revision_history(content: str, new_ver: str, instruction: str) -> str:
    """Append a new row to the Revision History table in the policy."""
    today = date.today().isoformat()
    short_instruction = instruction[:60] + "..." if len(instruction) > 60 else instruction
    new_row = f"| {new_ver} | {today} | AI Edit | {short_instruction} |"

    # Find the last row in the revision history table and append after it
    lines = content.split("\n")
    last_table_row = -1
    in_revision = False
    for i, line in enumerate(lines):
        if "revision history" in line.lower():
            in_revision = True
        if in_revision and line.strip().startswith("|") and "---" not in line:
            if any(c.isdigit() for c in line):  # has a version number row
                last_table_row = i

    if last_table_row >= 0:
        lines.insert(last_table_row + 1, new_row)
        return "\n".join(lines)

    # Fallback: append to end
    return content + f"\n{new_row}\n"


def save_version_copy(content: str, policy_path: str, version: str):
    """Save a versioned snapshot to versions/v{major}/ directory."""
    major = version.split(".")[0]
    version_dir = os.path.join(ROOT_DIR, "versions", f"v{major}")
    os.makedirs(version_dir, exist_ok=True)
    stem = Path(policy_path).stem
    version_file = os.path.join(version_dir, f"{stem}-v{version}.md")
    with open(version_file, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[VERSION] Snapshot saved: {os.path.relpath(version_file, ROOT_DIR)}")


# ─────────────────────────────────────────────────────────────────────────────
# Status CSV update
# ─────────────────────────────────────────────────────────────────────────────

def update_status_csv(policy_path: str, new_ver: str):
    """Update version and last review date in policy_status.csv."""
    if not os.path.exists(STATUS_CSV):
        return

    today = date.today().isoformat()
    rel_path = os.path.relpath(policy_path, ROOT_DIR).replace("\\", "/")
    stem = Path(policy_path).stem.lower()

    rows = []
    updated = False

    with open(STATUS_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        for row in reader:
            row_path = row.get("File Path", "").replace("\\", "/")
            row_name = row.get("Policy Name", "").lower().replace(" ", "_")
            if row_path == rel_path or stem in row_name:
                row["Version"] = new_ver
                row["Last Review"] = today
                row["Status"] = row.get("Status", "Draft")  # keep existing status
                updated = True
            rows.append(row)

    with open(STATUS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    if updated:
        print(f"[STATUS] policy_status.csv updated — version {new_ver}")


# ─────────────────────────────────────────────────────────────────────────────
# GROQ API call
# ─────────────────────────────────────────────────────────────────────────────

def edit_policy_with_groq(client: Groq, original_content: str, instruction: str) -> str:
    """Call GROQ API to apply the instruction to the existing policy content."""
    prompt = f"""You are editing an existing information security policy.

INSTRUCTION:
{instruction}

EXISTING POLICY (full Markdown content):
---
{original_content}
---

RULES:
1. Apply the instruction precisely — add, remove, or modify only what is asked.
2. Preserve ALL existing sections, headings, tables, and Markdown formatting not affected by the instruction.
3. Preserve the Document Control block exactly (version/date update is handled separately).
4. Do NOT change compliance mappings, owners, or document IDs unless the instruction specifically asks.
5. If ADDING content: insert it in the most logical section (e.g., new procedures go in Procedures, new policy statements go in Policy Statements).
6. If REMOVING content: cleanly remove the specified section/text and renumber if needed.
7. Return ONLY the complete updated policy in Markdown — no explanations, no commentary, no code fences.
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": prompt},
        ],
        temperature=0.2,
        max_tokens=4096,
    )
    return completion.choices[0].message.content.strip()


# ─────────────────────────────────────────────────────────────────────────────
# Interactive policy picker
# ─────────────────────────────────────────────────────────────────────────────

def interactive_select_policy() -> str | None:
    """Show numbered list of all policies and let user select."""
    policies = list_all_policies()
    if not policies:
        print("[ERROR] No policy files found in policies/")
        return None

    print("\n╔══════════════════════════════════════════════════════════╗")
    print("║         AI Policy Editor — Select a Policy              ║")
    print("╚══════════════════════════════════════════════════════════╝\n")
    for i, p in enumerate(policies, 1):
        print(f"  {i:2}. {p['name']}")
        print(f"       {p['rel']}")

    print()
    choice = input("Enter number or keyword to search: ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(policies):
        return policies[int(choice) - 1]["path"]

    # keyword search
    matches = [p for p in policies if choice.lower() in p["name"].lower() or choice.lower() in p["rel"].lower()]
    if len(matches) == 1:
        return matches[0]["path"]
    if len(matches) > 1:
        print(f"\n[INFO] Multiple matches:")
        for i, m in enumerate(matches, 1):
            print(f"  {i}. {m['rel']}")
        sub = input("Select number: ").strip()
        if sub.isdigit() and 1 <= int(sub) <= len(matches):
            return matches[int(sub) - 1]["path"]

    print(f"[ERROR] No policy found matching '{choice}'")
    return None


# ─────────────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────────────

def parse_args():
    parser = argparse.ArgumentParser(
        description="AI Policy Editor — add, remove, or modify content in existing policies"
    )
    parser.add_argument("--policy",      "-p", type=str, help="Policy name or keyword (e.g. 'access_control')")
    parser.add_argument("--instruction", "-i", type=str, help="Edit instruction (e.g. 'add a Zero Trust section')")
    parser.add_argument("--no-version",  action="store_true", help="Skip version bump and snapshot")
    parser.add_argument("--dry-run",     action="store_true", help="Print result to console without saving")
    return parser.parse_args()


def main():
    args = parse_args()

    # ── API Key ──────────────────────────────────────────────────────────────
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("[ERROR] GROQ_API_KEY not set.")
        print("        set GROQ_API_KEY=your_key  (Windows)")
        sys.exit(1)

    client = Groq(api_key=api_key)

    # ── Resolve policy file ───────────────────────────────────────────────────
    policy_path = None
    if args.policy:
        policy_path = find_policy_file(args.policy)
        if not policy_path:
            print(f"[ERROR] No policy file found matching: '{args.policy}'")
            print("        Available policies:")
            for p in list_all_policies():
                print(f"          {p['rel']}")
            sys.exit(1)
    else:
        policy_path = interactive_select_policy()
        if not policy_path:
            sys.exit(1)

    # ── Get instruction ───────────────────────────────────────────────────────
    instruction = args.instruction
    if not instruction:
        print(f"\n[POLICY] {os.path.relpath(policy_path, ROOT_DIR)}")
        print("\nExamples:")
        print("  add a Zero Trust Network Access section under Procedures")
        print("  remove the CIRT contact directory section")
        print("  add MFA requirements to policy statement 3")
        print("  add a new row for cloud storage in the Data Retention table")
        print("  update the password policy to require 16+ characters")
        print()
        instruction = input("Enter your edit instruction: ").strip()
        if not instruction:
            print("[ERROR] Instruction cannot be empty.")
            sys.exit(1)

    # ── Read existing policy ──────────────────────────────────────────────────
    with open(policy_path, "r", encoding="utf-8") as f:
        original_content = f.read()

    print(f"\n[AI] Applying edit to: {os.path.relpath(policy_path, ROOT_DIR)}")
    print(f"[AI] Instruction: {instruction}")
    print("[AI] Calling GROQ API... please wait.\n")

    # ── Call AI ───────────────────────────────────────────────────────────────
    try:
        updated_content = edit_policy_with_groq(client, original_content, instruction)
    except Exception as e:
        print(f"[ERROR] GROQ API call failed: {e}")
        sys.exit(1)

    # ── Version bump ──────────────────────────────────────────────────────────
    if not args.no_version:
        new_ver, updated_content = bump_version(updated_content)
        updated_content = update_revision_history(updated_content, new_ver, instruction)
    else:
        new_ver = None

    # ── Dry run ───────────────────────────────────────────────────────────────
    if args.dry_run:
        print("─" * 70)
        print(updated_content)
        print("─" * 70)
        print("[DRY RUN] No files saved.")
        return

    # ── Save updated policy ───────────────────────────────────────────────────
    with open(policy_path, "w", encoding="utf-8") as f:
        f.write(updated_content)
    print(f"[SAVED] {os.path.relpath(policy_path, ROOT_DIR)}")

    # ── Save version snapshot ─────────────────────────────────────────────────
    if not args.no_version and new_ver:
        save_version_copy(updated_content, policy_path, new_ver)
        update_status_csv(policy_path, new_ver)

    print(f"\n✅ Policy updated successfully.")
    print(f"   Instruction : {instruction}")
    print(f"   Policy file : {os.path.relpath(policy_path, ROOT_DIR)}")
    if new_ver:
        print(f"   New version : {new_ver}")
    print()


if __name__ == "__main__":
    main()
