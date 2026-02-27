# ISMS & SOC 2 Policy Templates

A structured, version-controlled policy framework for ISO 27001:2013, ISO 27001:2022, and SOC 2 Trust Services Criteria compliance. Supports AI-assisted policy generation, Markdown source policies, and export to Word (.docx) and PDF.

---

## 📋 Purpose

This repository enables organizations to:

- Build and maintain ISO 27001 ISMS documentation
- Develop SOC 2 Trust Services Criteria policies
- Track policy lifecycle (Draft → Review → Approved)
- Generate policies using AI (GROQ API)
- Export compliance-ready documents to Word and PDF
- Map controls across ISO 27001:2013, ISO 27001:2022, and SOC 2

---

## 🏗️ Supported Frameworks

| Framework | Version | Coverage |
|-----------|---------|----------|
| ISO 27001 | 2013 | Annexes A.5–A.18 |
| ISO 27001 | 2022 | Controls 5.1–8.34 |
| SOC 2 | TSC 2017 | CC1–CC9, A1, C1, PI1, P1–P8 |

---

## 📁 Repository Structure

```
isms-soc2-policy-templates/
│
├── README.md                        # This file
├── MASTER_POLICY_LIST.md            # Complete list of all policies with status
├── policy-metadata.yaml             # Structured metadata for all policies
├── generate_policy.py               # CLI tool to generate/update policies
│
├── export/
│   ├── export_to_docx.py            # Convert Markdown → Word (.docx)
│   ├── export_to_pdf.py             # Convert Markdown → PDF
│   └── output/                      # Generated export files
│
├── templates/
│   ├── iso27001/                    # ISO 27001-specific templates
│   ├── soc2/                        # SOC 2-specific templates
│   └── shared/                      # Shared policy template
│
├── policies/
│   ├── isms/                        # ISMS core documents (00–12)
│   ├── security/                    # Security policies
│   ├── hr/                          # HR security policies
│   ├── technical/                   # Technical control policies
│   └── third-party/                 # Third-party management policies
│
├── ai/
│   ├── policy_generator.py          # AI-powered policy generation
│   └── prompts/
│       ├── iso_policy_prompt.txt    # Prompt template for ISO policies
│       └── soc2_policy_prompt.txt   # Prompt template for SOC 2 policies
│
├── versions/
│   └── v1/                          # Version 1 policy snapshots
│
└── status/
    └── policy_status.csv            # Policy lifecycle tracking
```

---

## 🤖 Generating Policies Using AI

### Prerequisites

```bash
pip install groq python-dotenv
```

Set your environment variable:

```bash
# Windows
set GROQ_API_KEY=your_groq_api_key_here

# Linux/macOS
export GROQ_API_KEY=your_groq_api_key_here
```

### Generate a Policy

```bash
# Interactive mode
python generate_policy.py

# Command-line mode
python generate_policy.py --policy "Access Control Policy" --framework iso27001

# SOC 2 policy
python generate_policy.py --policy "Availability Policy" --framework soc2
```

The script will:
1. Call GROQ API with the appropriate prompt template
2. Generate a full Markdown policy document
3. Save it to the correct `policies/` subfolder
4. Update `MASTER_POLICY_LIST.md`
5. Update `status/policy_status.csv`

---

## 📤 Exporting to Word & PDF

### Export a Single Policy

```bash
# Export to Word (.docx)
python export/export_to_docx.py --input policies/security/access_control_policy.md

# Export to PDF
python export/export_to_pdf.py --input policies/security/access_control_policy.md
```

### Export All Policies

```bash
# Export all to Word
python export/export_to_docx.py --all

# Export all to PDF
python export/export_to_pdf.py --all
```

Output files are saved to `export/output/`.

### Dependencies

```bash
pip install python-docx markdown weasyprint
```

---

## 📊 Updating Policy Status

Edit `status/policy_status.csv` directly, or use the generate script which auto-updates on creation.

**Valid Status Values:**
- `Draft` — Initial creation
- `In Review` — Under stakeholder review
- `Approved` — Formally approved
- `Needs Remediation` — Requires update after audit finding
- `Deprecated` — No longer active

---

## 🧩 Control Mapping Reference

Each policy file contains a **Compliance Mapping** section:

```markdown
## Compliance Mapping
ISO 27001:2013: A.9.1, A.9.2, A.9.4
ISO 27001:2022: A.5.15, A.5.16, A.5.18
SOC 2: CC6.1, CC6.2, CC6.3
```

---

## 🔖 Version Control

Policy versions are stored in `versions/v{n}/`:

```
versions/
├── v1/
│   ├── access-control-policy-v1.md
│   └── incident-response-plan-v1.md
└── v2/
    └── access-control-policy-v2.md
```

Tag releases with semantic versioning: `git tag v1.0.0`

---

## 📝 Policy Template Format

All policies follow a standardized structure:

```markdown
# Policy Title

## Document Control
Version: 1.0
Owner: CISO
Approved By: Board / Management
Effective Date: YYYY-MM-DD
Review Date: YYYY-MM-DD
Status: Draft

## Purpose
## Scope
## Definitions
## Policy Statements
## Roles and Responsibilities
## Procedures
## Compliance Mapping
## References
## Revision History
```

---

## 👥 Roles & Owners

| Role | Responsibility |
|------|---------------|
| CISO | Policy owner, final approval |
| IT Security | Technical policy maintenance |
| HR | HR & people security policies |
| Legal/Compliance | Regulatory mapping |
| Audit Committee | Internal audit & review |

---

## 📅 Review Cycle

All policies must be reviewed at minimum **annually** or upon:
- Significant organizational change
- New regulatory requirement
- Major security incident
- Technology infrastructure change

---

## 📜 License

This repository is for internal organizational use. All policy content should be reviewed by qualified legal and compliance professionals before implementation.
