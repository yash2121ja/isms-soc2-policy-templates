#!/usr/bin/env python3
"""
ISMS & SOC 2 AI Policy Generator
Uses GROQ API to generate comprehensive compliance policies.

Usage:
    python generate_policy.py
    python generate_policy.py --policy "Access Control Policy" --framework iso27001
    python generate_policy.py --policy "Availability Policy" --framework soc2

Environment Variables:
    GROQ_API_KEY: Your GROQ API key (required)
"""

import os
import sys
import argparse
import csv
import json
from datetime import date, datetime

# ---------------------------------------------------------------------------
# Dependency check
# ---------------------------------------------------------------------------
try:
    from groq import Groq
except ImportError:
    print("[ERROR] 'groq' package not found. Run: pip install groq")
    sys.exit(1)

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv optional — env var can be set directly


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
STATUS_CSV = os.path.join(ROOT_DIR, "status", "policy_status.csv")
MASTER_LIST = os.path.join(ROOT_DIR, "MASTER_POLICY_LIST.md")

FRAMEWORK_DESTINATIONS = {
    "iso27001": "policies/isms",
    "soc2": "policies/security",
    "security": "policies/security",
    "hr": "policies/hr",
    "technical": "policies/technical",
    "third-party": "policies/third-party",
}

PROMPT_FILES = {
    "iso27001": os.path.join(ROOT_DIR, "ai", "prompts", "iso_policy_prompt.txt"),
    "soc2": os.path.join(ROOT_DIR, "ai", "prompts", "soc2_policy_prompt.txt"),
}

ISO_CONTROL_HINTS = {
    "access control": ("A.9.1, A.9.2, A.9.4", "A.5.15, A.5.16, A.5.18", "CC6.1, CC6.2, CC6.3"),
    "asset management": ("A.8.1, A.8.2, A.8.3", "A.5.9, A.5.10, A.5.11", "CC6.1, CC9.1"),
    "cryptography": ("A.10.1", "A.8.24", "CC6.1, CC6.7"),
    "incident response": ("A.16.1", "A.5.24, A.5.25, A.5.26", "CC7.3, CC7.4, CC7.5"),
    "risk management": ("Clause 6.1, A.6.1", "Clause 6.1, A.5.2", "CC3.1, CC3.2, CC3.3, CC3.4"),
    "secure development": ("A.14.1, A.14.2, A.14.3", "A.8.25, A.8.27, A.8.28", "CC8.1"),
    "third-party": ("A.15.1, A.15.2", "A.5.19, A.5.20, A.5.21", "CC9.1, CC9.2"),
    "data management": ("A.8.2, A.8.3, A.18.1", "A.5.9, A.5.10, A.5.33", "C1.1, C1.2, P1.1"),
    "business continuity": ("A.17.1, A.17.2", "A.5.29, A.5.30", "A1.1, A1.2, A1.3, CC9.1"),
    "physical security": ("A.11.1, A.11.2", "A.7.1, A.7.2, A.7.4", "CC6.4, CC6.5"),
    "human resource": ("A.7.1, A.7.2, A.7.3", "A.6.1, A.6.2, A.6.5", "CC1.3, CC1.4"),
    "operations security": ("A.12.1, A.12.4, A.12.5", "A.8.8, A.8.9, A.8.15", "CC7.1, CC7.2, CC8.1"),
    "acceptable use": ("A.8.1.3", "A.5.10", "CC6.1, CC6.6"),
    "availability": ("A.17.1, A.17.2", "A.5.29, A.5.30", "A1.1, A1.2, A1.3"),
}


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def slugify(name: str) -> str:
    """Convert policy name to a safe filename."""
    return name.lower().replace(" ", "_").replace("&", "and").replace("/", "_").replace("-", "_")


def load_prompt_template(framework: str) -> str:
    """Load the appropriate prompt template from file."""
    prompt_path = PROMPT_FILES.get(framework.lower(), PROMPT_FILES.get("iso27001"))
    if os.path.exists(prompt_path):
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    # Fallback inline template
    return """You are an expert information security policy writer.
Generate a comprehensive {framework} policy for: {policy_name}

The policy MUST follow this exact structure:
# {policy_name}

## Document Control
Version: 1.0
Owner: [Owner Role]
Approved By: [Approver]
Effective Date: {today}
Review Date: {review_date}
Status: Draft

## Purpose
## Scope
## Definitions
## Policy Statements
## Roles and Responsibilities
## Procedures
## Compliance Mapping
ISO 27001:2013: {iso_2013}
ISO 27001:2022: {iso_2022}
SOC 2: {soc2}
## References
## Revision History
| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | {today} | AI Generated | Initial draft |

Write detailed, professional content for each section. Be specific and actionable.
"""


def get_control_hints(policy_name: str):
    """Return control hints based on the policy name."""
    lower = policy_name.lower()
    for key, hints in ISO_CONTROL_HINTS.items():
        if key in lower:
            return hints
    return ("[ISO 27001:2013 Controls]", "[ISO 27001:2022 Controls]", "[SOC 2 Controls]")


def determine_output_folder(policy_name: str, framework: str) -> str:
    """Determine the output subfolder based on policy name and framework."""
    lower = policy_name.lower()
    if any(k in lower for k in ["hr", "human resource", "code of conduct", "employee"]):
        return os.path.join(ROOT_DIR, "policies", "hr")
    if any(k in lower for k in ["crypto", "secure development", "vulnerability"]):
        return os.path.join(ROOT_DIR, "policies", "technical")
    if any(k in lower for k in ["third-party", "vendor", "supplier"]):
        return os.path.join(ROOT_DIR, "policies", "third-party")
    if any(k in lower for k in ["isms", "scope", "management review", "audit", "corrective", "soa", "statement of"]):
        return os.path.join(ROOT_DIR, "policies", "isms")
    return os.path.join(ROOT_DIR, "policies", "security")


def generate_policy_with_groq(client: Groq, policy_name: str, framework: str) -> str:
    """Call GROQ API to generate a full policy document."""
    today = date.today().isoformat()
    review = date(date.today().year + 1, date.today().month, date.today().day).isoformat()
    iso_2013, iso_2022, soc2 = get_control_hints(policy_name)

    prompt_template = load_prompt_template(framework)
    prompt = prompt_template.format(
        policy_name=policy_name,
        framework=framework.upper(),
        today=today,
        review_date=review,
        iso_2013=iso_2013,
        iso_2022=iso_2022,
        soc2=soc2,
    )

    print(f"\n[AI] Calling GROQ API to generate: {policy_name} ({framework.upper()})...")
    print("[AI] Model: llama-3.3-70b-versatile | Please wait...\n")

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a senior information security policy expert and ISO 27001 lead auditor. "
                    "You write comprehensive, professional, and actionable security policies. "
                    "Always use proper Markdown formatting with clear headings and structured content."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
        max_tokens=4096,
    )

    return completion.choices[0].message.content


def save_policy(content: str, policy_name: str, output_folder: str) -> str:
    """Save generated policy content to Markdown file."""
    os.makedirs(output_folder, exist_ok=True)
    filename = slugify(policy_name) + ".md"
    filepath = os.path.join(output_folder, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[SAVED] Policy written to: {filepath}")
    return filepath


def save_version_copy(content: str, policy_name: str, version: str = "v1") -> str:
    """Save a versioned copy to versions/ directory."""
    version_dir = os.path.join(ROOT_DIR, "versions", version)
    os.makedirs(version_dir, exist_ok=True)
    filename = slugify(policy_name) + f"-{version}.md"
    filepath = os.path.join(version_dir, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[VERSION] Versioned copy saved: {filepath}")
    return filepath


def update_policy_status_csv(policy_name: str, framework: str, filepath: str):
    """Append or update policy status in policy_status.csv."""
    os.makedirs(os.path.dirname(STATUS_CSV), exist_ok=True)
    today = date.today().isoformat()
    review = date(date.today().year + 1, date.today().month, date.today().day).isoformat()

    fieldnames = ["Policy Name", "Status", "Version", "Owner", "Framework", "Last Review", "Next Review", "File Path"]

    rows = []
    exists = False

    if os.path.exists(STATUS_CSV):
        with open(STATUS_CSV, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["Policy Name"] == policy_name:
                    row["Status"] = "Draft"
                    row["Last Review"] = today
                    row["File Path"] = filepath
                    exists = True
                rows.append(row)

    if not exists:
        rows.append({
            "Policy Name": policy_name,
            "Status": "Draft",
            "Version": "1.0",
            "Owner": "CISO",
            "Framework": framework.upper(),
            "Last Review": today,
            "Next Review": review,
            "File Path": filepath,
        })

    with open(STATUS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"[STATUS] policy_status.csv updated for: {policy_name}")


def update_master_list(policy_name: str, filepath: str, framework: str):
    """Append new policy entry to MASTER_POLICY_LIST.md if not already present."""
    if not os.path.exists(MASTER_LIST):
        return

    with open(MASTER_LIST, "r", encoding="utf-8") as f:
        content = f.read()

    if policy_name in content:
        print(f"[MASTER LIST] Entry already exists for: {policy_name}")
        return

    today = date.today().isoformat()
    review = date(date.today().year + 1, date.today().month, date.today().day).isoformat()
    iso_2013, iso_2022, soc2 = get_control_hints(policy_name)
    rel_path = os.path.relpath(filepath, ROOT_DIR).replace("\\", "/")

    new_row = (
        f"| NEW | {policy_name} | 📝 Draft | 1.0 | CISO | {today} | {review} "
        f"| {iso_2013} | {iso_2022} | {soc2} | `{rel_path}` |\n"
    )

    marker = "*This document is auto-updated"
    content = content.replace(marker, new_row + "\n" + marker)

    with open(MASTER_LIST, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[MASTER LIST] Added entry for: {policy_name}")


# ---------------------------------------------------------------------------
# Main CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        description="AI-powered ISMS & SOC 2 policy generator using GROQ API"
    )
    parser.add_argument("--policy", "-p", type=str, help="Policy name to generate")
    parser.add_argument(
        "--framework", "-f", type=str,
        choices=["iso27001", "soc2", "security", "hr", "technical", "third-party"],
        default="iso27001",
        help="Target compliance framework (default: iso27001)",
    )
    parser.add_argument("--version", "-v", type=str, default="v1", help="Version tag (default: v1)")
    parser.add_argument("--no-version-copy", action="store_true", help="Skip saving versioned copy")
    return parser.parse_args()


def main():
    args = parse_args()

    # Fetch API key
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("[ERROR] GROQ_API_KEY environment variable is not set.")
        print("        Set it with: set GROQ_API_KEY=your_key_here  (Windows)")
        print("                     export GROQ_API_KEY=your_key_here  (Linux/macOS)")
        sys.exit(1)

    # Interactive mode if no --policy flag
    policy_name = args.policy
    framework = args.framework

    if not policy_name:
        print("\n╔══════════════════════════════════════════════════╗")
        print("║   ISMS & SOC 2 AI Policy Generator (GROQ)        ║")
        print("╚══════════════════════════════════════════════════╝\n")
        policy_name = input("Enter policy name (e.g., 'Access Control Policy'): ").strip()
        if not policy_name:
            print("[ERROR] Policy name cannot be empty.")
            sys.exit(1)

        print("\nFramework options:")
        print("  1. iso27001  — ISO 27001:2013 / 2022")
        print("  2. soc2      — SOC 2 Trust Services Criteria")
        print("  3. security  — General Security Policy")
        print("  4. hr        — HR Security")
        print("  5. technical — Technical Controls")
        print("  6. third-party — Third-Party / Vendor")
        framework_input = input("\nFramework [iso27001]: ").strip().lower() or "iso27001"
        if framework_input in ("1", "iso27001"):
            framework = "iso27001"
        elif framework_input in ("2", "soc2"):
            framework = "soc2"
        else:
            framework = framework_input

    # Initialize GROQ client
    client = Groq(api_key=api_key)

    # Generate policy
    try:
        content = generate_policy_with_groq(client, policy_name, framework)
    except Exception as e:
        print(f"[ERROR] GROQ API call failed: {e}")
        sys.exit(1)

    # Determine output path
    output_folder = determine_output_folder(policy_name, framework)
    filepath = save_policy(content, policy_name, output_folder)

    # Save versioned copy
    if not args.no_version_copy:
        save_version_copy(content, policy_name, args.version)

    # Update tracking files
    update_policy_status_csv(policy_name, framework, filepath)
    update_master_list(policy_name, filepath, framework)

    print(f"\n✅ Policy generation complete: {policy_name}")
    print(f"   Saved to : {filepath}")
    print(f"   Framework: {framework.upper()}")
    print(f"   Status CSV updated. Master list updated.\n")


if __name__ == "__main__":
    main()
