#!/usr/bin/env python3
"""
ISMS & SOC 2 AI Policy Generator
Uses GROQ API to generate comprehensive compliance policies.

Usage:
    python generate_policy.py                          # interactive
    python generate_policy.py --setup                  # (re)configure company profile
    python generate_policy.py --all                    # generate ALL 27 policies
    python generate_policy.py --all --framework soc2   # generate all as SOC 2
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
import time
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
ROOT_DIR        = os.path.dirname(os.path.abspath(__file__))
STATUS_CSV      = os.path.join(ROOT_DIR, "status", "policy_status.csv")
MASTER_LIST     = os.path.join(ROOT_DIR, "MASTER_POLICY_LIST.md")
COMPANY_PROFILE = os.path.join(ROOT_DIR, "company_profile.json")

# All 27 policies with their recommended framework and category
ALL_POLICIES = [
    # ── ISMS Core ────────────────────────────────────────────────────────────
    {"name": "ISMS Scope",                              "framework": "iso27001"},
    {"name": "ISMS Policy",                             "framework": "iso27001"},
    {"name": "ISMS Roles and Responsibilities",         "framework": "iso27001"},
    {"name": "ISMS Objectives",                        "framework": "iso27001"},
    {"name": "ISMS Communication Plan",                "framework": "iso27001"},
    {"name": "ISMS Training and Awareness",            "framework": "iso27001"},
    {"name": "ISMS Internal Audit Procedure",          "framework": "iso27001"},
    {"name": "ISMS Management Review Procedure",       "framework": "iso27001"},
    {"name": "ISMS Corrective Action Procedure",       "framework": "iso27001"},
    {"name": "ISMS Document Control Procedure",        "framework": "iso27001"},
    {"name": "ISMS Performance Evaluation",            "framework": "iso27001"},
    {"name": "ISMS Statement of Applicability",        "framework": "iso27001"},
    {"name": "ISMS Legal Requirements Register",       "framework": "iso27001"},
    # ── Security Policies ────────────────────────────────────────────────────
    {"name": "Risk Management Policy",                 "framework": "iso27001"},
    {"name": "Access Control Policy",                  "framework": "iso27001"},
    {"name": "Incident Response Plan",                 "framework": "iso27001"},
    {"name": "Data Management Policy",                 "framework": "iso27001"},
    {"name": "Asset Management Policy",               "framework": "iso27001"},
    {"name": "Business Continuity and DR Plan",        "framework": "iso27001"},
    {"name": "Acceptable Use Policy",                  "framework": "iso27001"},
    {"name": "Operations Security Policy",             "framework": "iso27001"},
    {"name": "Physical Security Policy",               "framework": "iso27001"},
    # ── HR ───────────────────────────────────────────────────────────────────
    {"name": "Code of Conduct",                        "framework": "hr"},
    {"name": "Human Resource Security Policy",         "framework": "hr"},
    # ── Technical ────────────────────────────────────────────────────────────
    {"name": "Secure Development Policy",              "framework": "technical"},
    {"name": "Cryptography Policy",                    "framework": "technical"},
    # ── Third-Party ──────────────────────────────────────────────────────────
    {"name": "Third-Party Management Policy",          "framework": "third-party"},
]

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
# Company Profile
# ---------------------------------------------------------------------------

DEFAULT_PROFILE = {
    "company_name":     "[Your Company Name]",
    "company_industry": "Technology / SaaS",
    "company_hq":       "[City, Country]",
    "ciso_name":        "Chief Information Security Officer",
    "approved_by":      "CISO / Board of Directors",
    "policy_owner":     "Information Security Team",
    "contact_email":    "security@company.com",
}


def load_company_profile() -> dict:
    """Load company profile from company_profile.json or return defaults."""
    if os.path.exists(COMPANY_PROFILE):
        with open(COMPANY_PROFILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT_PROFILE.copy()


def save_company_profile(profile: dict):
    """Persist company profile to company_profile.json."""
    with open(COMPANY_PROFILE, "w", encoding="utf-8") as f:
        json.dump(profile, f, indent=2)
    print(f"[PROFILE] Company profile saved to company_profile.json")


def collect_company_details(existing: dict = None) -> dict:
    """Interactive wizard to collect company details."""
    profile = existing.copy() if existing else DEFAULT_PROFILE.copy()

    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║            Company Profile Setup                            ║")
    print("║  These details will appear in every generated policy.       ║")
    print("║  Press Enter to keep the current/default value.             ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    fields = [
        ("company_name",     "Company / Organisation Name"),
        ("company_industry", "Industry (e.g. FinTech, Healthcare, SaaS)"),
        ("company_hq",       "Headquarters (City, Country)"),
        ("ciso_name",        "CISO / Head of Security name or role"),
        ("approved_by",      "Approved By (name or role shown on documents)"),
        ("policy_owner",     "Default Policy Owner (team or role)"),
        ("contact_email",    "Security contact email"),
    ]

    for key, label in fields:
        current = profile.get(key, "")
        val = input(f"  {label} [{current}]: ").strip()
        if val:
            profile[key] = val

    print()
    return profile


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


def generate_policy_with_groq(client: Groq, policy_name: str, framework: str, company: dict = None) -> str:
    """Call GROQ API to generate a full policy document."""
    if company is None:
        company = load_company_profile()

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
        company_name=company.get("company_name", "[Organisation]"),
        company_industry=company.get("company_industry", "Technology"),
        company_hq=company.get("company_hq", "[HQ Location]"),
        ciso_name=company.get("ciso_name", "CISO"),
        approved_by=company.get("approved_by", "CISO / Board of Directors"),
        policy_owner=company.get("policy_owner", "Information Security Team"),
        contact_email=company.get("contact_email", "security@company.com"),
    )

    print(f"\n[AI] Generating: {policy_name} ({framework.upper()}) for {company.get('company_name','[Org]')}...")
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
# Bulk generation
# ---------------------------------------------------------------------------

def generate_all_policies(client: Groq, company: dict, framework_override: str = None,
                          version: str = "v1", no_version_copy: bool = False):
    """Generate all 27 policies in ALL_POLICIES sequentially."""
    total   = len(ALL_POLICIES)
    success = []
    failed  = []

    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print(f"║  Bulk Policy Generation — {total} policies                       ║")
    print(f"║  Company : {company.get('company_name', '[Org]'):<48} ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()

    for i, pol in enumerate(ALL_POLICIES, 1):
        name      = pol["name"]
        framework = framework_override or pol["framework"]
        print(f"[{i:02d}/{total}] {name} ({framework.upper()})")

        try:
            content = generate_policy_with_groq(client, name, framework, company)
            folder  = determine_output_folder(name, framework)
            fpath   = save_policy(content, name, folder)

            if not no_version_copy:
                save_version_copy(content, name, version)

            update_policy_status_csv(name, framework, fpath)
            update_master_list(name, fpath, framework)
            success.append(name)

        except Exception as e:
            print(f"  [ERROR] Failed: {e}")
            failed.append((name, str(e)))

        # Brief pause between API calls to avoid rate limiting
        if i < total:
            time.sleep(2)

    # Summary
    print()
    print("═" * 60)
    print(f"✅ Generated : {len(success)}/{total} policies")
    if failed:
        print(f"❌ Failed    : {len(failed)}")
        for name, err in failed:
            print(f"   • {name}: {err}")
    print("═" * 60)
    print()


# ---------------------------------------------------------------------------
# Main CLI
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        description="AI-powered ISMS & SOC 2 policy generator using GROQ API"
    )
    parser.add_argument("--policy",          "-p", type=str,  help="Policy name to generate")
    parser.add_argument(
        "--framework", "-f", type=str,
        choices=["iso27001", "soc2", "security", "hr", "technical", "third-party"],
        default="iso27001",
        help="Target compliance framework (default: iso27001)",
    )
    parser.add_argument("--all",             "-a", action="store_true",
                        help="Generate ALL 27 policies at once")
    parser.add_argument("--setup",                action="store_true",
                        help="(Re)configure company profile before generating")
    parser.add_argument("--version",         "-v", type=str, default="v1",
                        help="Version tag for versioned copies (default: v1)")
    parser.add_argument("--no-version-copy",       action="store_true",
                        help="Skip saving versioned copy")
    return parser.parse_args()


def show_banner(company: dict):
    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║        ISMS & SOC 2 AI Policy Generator (GROQ)              ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print(f"  Company  : {company.get('company_name', 'Not configured')}")
    print(f"  Industry : {company.get('company_industry', '-')}")
    print(f"  CISO     : {company.get('ciso_name', '-')}")
    print(f"  Approved : {company.get('approved_by', '-')}")
    print()


def main():
    args = parse_args()

    # ── API Key ──────────────────────────────────────────────────────────────
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("[ERROR] GROQ_API_KEY environment variable is not set.")
        print("        Windows : set GROQ_API_KEY=your_key_here")
        print("        Linux   : export GROQ_API_KEY=your_key_here")
        sys.exit(1)

    # ── Company Profile ──────────────────────────────────────────────────────
    company = load_company_profile()

    # First-time setup: profile not yet saved OR --setup flag used
    if args.setup or not os.path.exists(COMPANY_PROFILE):
        if not os.path.exists(COMPANY_PROFILE):
            print()
            print("👋 Welcome! Let's set up your company profile first.")
            print("   This information will appear in every policy you generate.")
        company = collect_company_details(company)
        save_company_profile(company)

    show_banner(company)

    # ── Bulk mode ─────────────────────────────────────────────────────────────
    if args.all:
        fw_override = args.framework if args.framework != "iso27001" else None
        client = Groq(api_key=api_key)
        generate_all_policies(client, company, fw_override, args.version, args.no_version_copy)
        return

    # ── Single / Interactive mode ─────────────────────────────────────────────
    policy_name = args.policy
    framework   = args.framework

    if not policy_name:
        # Show list of all policies
        print("Available policies (or enter a custom name):")
        print()
        for i, pol in enumerate(ALL_POLICIES, 1):
            print(f"  {i:2}. {pol['name']:<45} [{pol['framework']}]")
        print()

        choice = input("Enter number or policy name: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(ALL_POLICIES):
            selected = ALL_POLICIES[int(choice) - 1]
            policy_name = selected["name"]
            framework   = selected["framework"]
        else:
            policy_name = choice

        if not policy_name:
            print("[ERROR] Policy name cannot be empty.")
            sys.exit(1)

        if not choice.isdigit():
            print("\nFramework options:")
            print("  1. iso27001    — ISO 27001:2013 / 2022")
            print("  2. soc2        — SOC 2 Trust Services Criteria")
            print("  3. hr          — HR Security")
            print("  4. technical   — Technical Controls")
            print("  5. third-party — Third-Party / Vendor")
            fw_in = input("\nFramework [iso27001]: ").strip().lower() or "iso27001"
            framework = {"1": "iso27001", "2": "soc2", "3": "hr",
                         "4": "technical", "5": "third-party"}.get(fw_in, fw_in)

    # ── Generate ──────────────────────────────────────────────────────────────
    client = Groq(api_key=api_key)

    try:
        content = generate_policy_with_groq(client, policy_name, framework, company)
    except Exception as e:
        print(f"[ERROR] GROQ API call failed: {e}")
        sys.exit(1)

    output_folder = determine_output_folder(policy_name, framework)
    filepath      = save_policy(content, policy_name, output_folder)

    if not args.no_version_copy:
        save_version_copy(content, policy_name, args.version)

    update_policy_status_csv(policy_name, framework, filepath)
    update_master_list(policy_name, filepath, framework)

    print(f"\n✅ Policy generation complete: {policy_name}")
    print(f"   Company  : {company.get('company_name')}")
    print(f"   Saved to : {filepath}")
    print(f"   Framework: {framework.upper()}")
    print(f"   Status CSV updated. Master list updated.\n")


if __name__ == "__main__":
    main()
