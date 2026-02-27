# ISMS Scope of the Information Security Management System

## Document Control

| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | CISO |
| **Approved By** | Top Management / Board |
| **Effective Date** | 2026-02-28 |
| **Review Date** | 2027-02-28 |
| **Classification** | Internal — Confidential |
| **Document ID** | POL-ISMS-01-v1.0 |

---

## 1. Purpose

This document defines the scope of the Information Security Management System (ISMS) in accordance with ISO/IEC 27001:2013 Clause 4.3 and ISO/IEC 27001:2022 Clause 4.3. Defining the scope is a fundamental requirement for establishing, implementing, maintaining, and continually improving the ISMS, and for ensuring that all relevant information security risks are appropriately identified and managed.

The scope statement provides a clear boundary within which the ISMS operates and is a key input to risk assessments, the Statement of Applicability (SoA), and internal and external audits.

---

## 2. Organizational Context

### 2.1 External and Internal Issues (ISO 27001 Clause 4.1)

The following external and internal issues are relevant to the organization's purpose and affect the ISMS:

**External Issues:**
- Regulatory and legal requirements (GDPR, industry-specific regulations)
- Competitive landscape and threat intelligence
- Contractual obligations with customers and partners
- Technology changes and emerging cyber threats
- Supply chain and third-party risks

**Internal Issues:**
- Organizational structure and governance model
- Roles, responsibilities, and competency levels
- IT architecture and information asset inventory
- Business objectives and risk appetite
- Existing security controls and maturity

### 2.2 Interested Parties (ISO 27001 Clause 4.2)

| Interested Party | Relevant Requirements |
|-----------------|----------------------|
| Customers | Data protection, availability SLAs, confidentiality |
| Regulators | Compliance with applicable laws and standards |
| Board of Directors | Governance, risk reporting, strategic alignment |
| Employees | Clear security responsibilities, awareness training |
| Third Parties / Suppliers | Contractual security requirements, access controls |
| Shareholders | Reputation protection, financial risk management |
| Certification Body | ISO 27001 conformance |

---

## 3. ISMS Scope Statement

The ISMS covers the information security management processes, controls, and systems for:

**[ORGANIZATION NAME]**

### 3.1 In-Scope Activities and Services

- Design, development, and delivery of [describe key services/products]
- Management and operation of information systems supporting [business functions]
- Processing, storage, and transmission of [data types] on behalf of customers
- Supporting corporate functions including [HR, Finance, IT, Operations]

### 3.2 In-Scope Locations

| Location | Type | Description |
|----------|------|-------------|
| [Head Office Address] | Primary | Main corporate office |
| [Data Centre / Cloud] | Infrastructure | Primary IT infrastructure |
| [Regional Office] | Office | [Description] |
| Remote Workers | Virtual | Staff working from home/remote sites |

### 3.3 In-Scope Technologies and Systems

| System / Platform | Purpose | Classification |
|-------------------|---------|----------------|
| Core Business Applications | Business operations | High |
| Customer Data Platform | Customer data processing | High |
| Corporate IT Infrastructure | Internal operations | Medium |
| Cloud Infrastructure (IaaS/PaaS/SaaS) | Hosted services | High |
| Network Infrastructure | Connectivity | High |
| Development Environment | Software development | Medium |

### 3.4 In-Scope Personnel

- All permanent employees
- Contractors and temporary staff with access to organizational information assets
- Senior management and board members
- Privileged users and system administrators

---

## 4. Scope Exclusions

The following are explicitly excluded from the ISMS scope:

| Exclusion | Justification |
|-----------|--------------|
| [Subsidiary or Division Name] | Operates under separate ISMS / not yet integrated |
| [Non-production environments not handling real data] | No live data processed |
| Personal devices not enrolled in MDM | Not managed by organization |

**Note:** Exclusions must not affect the organization's ability to achieve the intended outcomes of the ISMS, nor affect the fulfillment of legal, regulatory, or contractual requirements.

---

## 5. Interfaces and Dependencies

The ISMS interfaces with the following:

| Interface | Type | Description |
|-----------|------|-------------|
| Customers | External | SLAs, DPAs, security requirements |
| Cloud Service Providers | External | Shared responsibility model |
| Third-Party Suppliers | External | Supplier security assessments |
| Regulatory Bodies | External | Compliance reporting |
| IT Operations | Internal | Control implementation |

---

## 6. ISMS Boundaries Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                      ISMS SCOPE BOUNDARY                    │
│                                                             │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   │
│  │  Head Office │   │  Data Centre │   │  Cloud Infra │   │
│  │  Operations  │   │  Servers     │   │  AWS/Azure   │   │
│  └──────────────┘   └──────────────┘   └──────────────┘   │
│                                                             │
│  ┌──────────────┐   ┌──────────────┐                       │
│  │  Development │   │  Remote      │                       │
│  │  Environment │   │  Workers     │                       │
│  └──────────────┘   └──────────────┘                       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
         │                               │
    ┌────▼────┐                    ┌─────▼─────┐
    │Customer │                    │Regulators │
    │Interface│                    │& Auditors │
    └─────────┘                    └───────────┘
```

---

## 7. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | Clause 4.3 — Determining the scope of the ISMS |
| **ISO 27001:2022** | Clause 4.3 — Determining the scope of the ISMS |
| **SOC 2 TSC** | CC1.1, CC1.2 — Control Environment |

---

## 8. Related Documents

- ISMS Information Security Policy (02_isms_policy.md)
- ISMS Risk Assessment & Treatment (04_isms_risk_assessment.md)
- ISMS Statement of Applicability (11_isms_statement_of_applicability.md)
- Asset Management Policy

---

## 9. References

- ISO/IEC 27001:2013, Clause 4.3
- ISO/IEC 27001:2022, Clause 4.3
- ISO/IEC 27002:2022
- ISO/IEC 27005:2022

---

## 10. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | CISO / Policy Team | Initial ISMS scope document |
