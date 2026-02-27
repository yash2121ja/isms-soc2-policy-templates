#!/usr/bin/env python3
"""
AI Policy Generator — GROQ API Module
Generates full information security policies using LLaMA via GROQ.

This module is called by the root-level generate_policy.py.
It can also be imported and used programmatically.

Usage:
    from ai.policy_generator import PolicyGenerator

    gen = PolicyGenerator(api_key="your_groq_key")
    content = gen.generate("Access Control Policy", framework="iso27001")
    gen.save(content, "policies/security/access_control_policy.md")
"""

import os
import sys
from datetime import date
from pathlib import Path

try:
    from groq import Groq
except ImportError:
    print("[ERROR] groq package not found. Run: pip install groq")
    sys.exit(1)


class PolicyGenerator:
    """AI-powered policy generator using GROQ + LLaMA."""

    MODEL = "llama-3.3-70b-versatile"
    TEMPERATURE = 0.3
    MAX_TOKENS = 4096

    CONTROL_MAPPINGS = {
        "access control":       ("A.9.1, A.9.2, A.9.4",          "A.5.15, A.5.16, A.5.18",       "CC6.1, CC6.2, CC6.3"),
        "asset management":     ("A.8.1, A.8.2, A.8.3",           "A.5.9, A.5.10, A.5.11",        "CC6.1, CC9.1"),
        "cryptography":         ("A.10.1",                         "A.8.24",                        "CC6.1, CC6.7"),
        "incident response":    ("A.16.1",                         "A.5.24, A.5.25, A.5.26",       "CC7.3, CC7.4, CC7.5"),
        "risk management":      ("Clause 6.1, A.6.1",              "Clause 6.1, A.5.2",             "CC3.1, CC3.2, CC3.3, CC3.4"),
        "secure development":   ("A.14.1, A.14.2, A.14.3",         "A.8.25, A.8.27, A.8.28",       "CC8.1"),
        "third-party":          ("A.15.1, A.15.2",                 "A.5.19, A.5.20, A.5.21",       "CC9.1, CC9.2"),
        "data management":      ("A.8.2, A.8.3, A.18.1",           "A.5.9, A.5.10, A.5.33",        "C1.1, C1.2, P1.1"),
        "business continuity":  ("A.17.1, A.17.2",                 "A.5.29, A.5.30",                "A1.1, A1.2, A1.3, CC9.1"),
        "physical security":    ("A.11.1, A.11.2",                 "A.7.1, A.7.2, A.7.4",          "CC6.4, CC6.5"),
        "human resource":       ("A.7.1, A.7.2, A.7.3",            "A.6.1, A.6.2, A.6.5",          "CC1.3, CC1.4"),
        "operations security":  ("A.12.1, A.12.4, A.12.5",         "A.8.8, A.8.9, A.8.15",         "CC7.1, CC7.2, CC8.1"),
        "acceptable use":       ("A.8.1.3",                        "A.5.10",                        "CC6.1, CC6.6"),
        "availability":         ("A.17.1, A.17.2",                 "A.5.29, A.5.30",                "A1.1, A1.2, A1.3"),
        "change management":    ("A.12.1.2",                       "A.8.32",                        "CC8.1"),
        "vulnerability":        ("A.12.6.1",                       "A.8.8",                         "CC7.1"),
        "logging":              ("A.12.4",                         "A.8.15, A.8.17",                "CC7.2"),
        "password":             ("A.9.4",                          "A.5.17",                        "CC6.1"),
        "mobile":               ("A.6.2",                          "A.6.7",                         "CC6.6"),
        "network":              ("A.13.1, A.13.2",                 "A.8.20, A.8.21, A.8.22",        "CC6.6, CC6.7"),
        "cloud":                ("A.15.1",                         "A.5.23",                        "CC6.1, CC9.1"),
    }

    SYSTEM_PROMPT = (
        "You are a senior information security policy expert, ISO 27001 Lead Auditor "
        "and SOC 2 practitioner. You write comprehensive, professional, and actionable "
        "security policies for enterprise organizations. Always produce complete, "
        "detailed policies in proper Markdown format. Include specific procedural steps, "
        "concrete examples, and measurable compliance requirements. Never truncate content."
    )

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.environ.get("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not provided and not set in environment.")
        self.client = Groq(api_key=self.api_key)

    def get_control_mapping(self, policy_name: str) -> tuple:
        """Retrieve control mapping hints for a given policy name."""
        lower = policy_name.lower()
        for key, mapping in self.CONTROL_MAPPINGS.items():
            if key in lower:
                return mapping
        return ("[ISO 27001:2013 Controls]", "[ISO 27001:2022 Controls]", "[SOC 2 Controls]")

    def build_prompt(self, policy_name: str, framework: str) -> str:
        """Build the generation prompt."""
        today = date.today().isoformat()
        review = date(date.today().year + 1, date.today().month, date.today().day).isoformat()
        iso_2013, iso_2022, soc2_ctrl = self.get_control_mapping(policy_name)

        framework_context = {
            "iso27001": (
                "ISO 27001:2013 and ISO 27001:2022 Annex A controls. "
                "Align to the PDCA cycle (Plan-Do-Check-Act) and address both 2013 and 2022 control sets."
            ),
            "soc2": (
                "SOC 2 Trust Services Criteria (2017) covering applicable criteria from "
                "CC1-CC9, A1, C1, PI1, and P1-P8. Ensure each control activity maps to a TSC."
            ),
        }.get(framework.lower(), "ISO 27001 and SOC 2 frameworks")

        return f"""Generate a complete, professional information security policy for: **{policy_name}**

Framework: {framework_context}

The policy MUST use the following exact Markdown structure with fully populated content:

---

# {policy_name}

## Document Control
| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | [Appropriate Role] |
| **Approved By** | [CISO / Board] |
| **Effective Date** | {today} |
| **Review Date** | {review} |
| **Classification** | Internal — Confidential |

## 1. Purpose
[Write 2-3 paragraphs explaining WHY this policy exists, its objectives, and the security outcomes it achieves.]

## 2. Scope
[Define exactly WHAT systems, people, processes, and data this policy covers. State any explicit exclusions.]

## 3. Definitions
[List 6-10 key terms with clear definitions relevant to this policy.]

## 4. Policy Statements
[Write 8-15 numbered, specific, and enforceable policy statements covering all aspects of {policy_name}.]

## 5. Roles and Responsibilities
[Create a table with Role, Responsibilities, and Accountability columns. Include at least 5 roles.]

## 6. Procedures
[Write detailed step-by-step procedures. Use numbered steps organized by sub-process. Include at least 3 sub-sections.]

## 7. Exceptions
[Define the process for requesting exceptions, who approves them, and maximum exception duration.]

## 8. Violations and Enforcement
[Describe consequences for non-compliance and the enforcement process.]

## 9. Compliance Mapping
| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | {iso_2013} |
| **ISO 27001:2022** | {iso_2022} |
| **SOC 2 TSC** | {soc2_ctrl} |

## 10. Related Documents
[List 4-6 related policies, procedures, or standards.]

## 11. References
[List relevant standards, regulations, and guidelines.]

## 12. Revision History
| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | {today} | AI-Generated | Initial policy draft |

---

Write complete, detailed, enterprise-grade content for every section. Be specific, actionable, and comprehensive. Do NOT use placeholder text like "[content here]" — write the actual policy content.
"""

    def generate(self, policy_name: str, framework: str = "iso27001") -> str:
        """Generate a complete policy document using GROQ API."""
        prompt = self.build_prompt(policy_name, framework)

        completion = self.client.chat.completions.create(
            model=self.MODEL,
            messages=[
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            temperature=self.TEMPERATURE,
            max_tokens=self.MAX_TOKENS,
        )

        return completion.choices[0].message.content

    def save(self, content: str, filepath: str) -> str:
        """Save generated policy content to a file."""
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return filepath

    def generate_and_save(self, policy_name: str, output_path: str, framework: str = "iso27001") -> str:
        """Generate a policy and save it in one call."""
        content = self.generate(policy_name, framework)
        return self.save(content, output_path)


# ---------------------------------------------------------------------------
# CLI entry point (if run directly)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="AI Policy Generator — GROQ Module")
    parser.add_argument("--policy", "-p", required=True, help="Policy name")
    parser.add_argument("--output", "-o", required=True, help="Output file path")
    parser.add_argument("--framework", "-f", default="iso27001",
                        choices=["iso27001", "soc2"], help="Compliance framework")
    args = parser.parse_args()

    gen = PolicyGenerator()
    print(f"[AI] Generating: {args.policy} ({args.framework.upper()})...")
    result_path = gen.generate_and_save(args.policy, args.output, args.framework)
    print(f"[SAVED] {result_path}")
