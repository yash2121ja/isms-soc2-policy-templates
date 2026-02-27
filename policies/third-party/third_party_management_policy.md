# Third-Party Management Policy

## Document Control

| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | Procurement / CISO |
| **Approved By** | CISO |
| **Effective Date** | 2026-02-28 |
| **Review Date** | 2027-02-28 |
| **Classification** | Internal — Confidential |
| **Document ID** | POL-3P-14-v1.0 |

---

## 1. Purpose

This Third-Party Management Policy establishes the requirements for identifying, assessing, managing, and monitoring information security risks associated with third parties — including suppliers, vendors, contractors, outsourced service providers, and cloud service providers — who access, process, store, or transmit organizational information assets.

This policy ensures that third-party relationships do not create unacceptable security risks and that appropriate contractual, technical, and operational controls are in place throughout the supplier lifecycle.

This policy implements ISO 27001 Annex A.15 (Supplier Relationships) and supports SOC 2 Trust Services Criteria CC9.1–CC9.2 (Risk Mitigation).

---

## 2. Scope

This policy applies to:

- All third parties with access to organizational systems, data, or facilities
- All outsourced services involving processing of organizational or customer data
- Cloud service providers (IaaS, PaaS, SaaS)
- Contractors and temporary staff supplied by third-party agencies
- Development partners, managed service providers, and consultants
- Procurement, InfoSec, IT, Legal, and all business units engaging third parties

---

## 3. Definitions

| Term | Definition |
|------|-----------|
| Third Party | Any external organization, supplier, vendor, contractor, or individual not employed directly by the organization |
| Supplier | Third party providing goods, services, or outsourced functions |
| Critical Supplier | Supplier whose failure or security breach would materially impact the organization's operations, data, or compliance |
| Subprocessor | A third party engaged by a supplier to process data on behalf of the organization |
| Due Diligence | Pre-engagement security assessment of a third party |
| SLA | Service Level Agreement — contractual performance obligations |
| DPA | Data Processing Agreement — required under GDPR for data processors |
| Shared Responsibility Model | Division of security responsibilities between organization and cloud/service provider |
| Fourth Party | Subcontractors or vendors used by the organization's suppliers |
| Supplier Risk Rating | Classification of a supplier's risk level based on data access and criticality |

---

## 4. Supplier Risk Classification

| Risk Tier | Criteria | Required Assessment |
|-----------|---------|---------------------|
| **Tier 1 — Critical** | Access to sensitive/personal data; mission-critical operational dependency | Full security questionnaire, on-site/virtual audit, annual review |
| **Tier 2 — High** | Access to internal systems or confidential data; significant operational role | Security questionnaire, evidence review, annual review |
| **Tier 3 — Medium** | Limited data access; non-critical service | Abbreviated questionnaire, bi-annual review |
| **Tier 4 — Low** | No data access; commodity supply | Standard contract terms, annual review |

---

## 5. Policy Statements

1. No third party **SHALL** be granted access to organizational systems or data without a completed security assessment and signed security agreement.

2. Third-party relationships **SHALL** be classified into risk tiers based on the sensitivity of data accessed and criticality of services provided.

3. All contracts with third parties involving data processing **SHALL** include a Data Processing Agreement (DPA) and information security requirements.

4. Third parties processing personal data **SHALL** be assessed for GDPR compliance (or applicable data protection law) before engagement.

5. Third-party access to organizational systems **SHALL** be based on the principle of least privilege, limited to the minimum required, and regularly reviewed.

6. Third-party access **SHALL** be immediately revoked upon contract termination or when no longer required.

7. Critical and High-tier suppliers **SHALL** be subject to annual security reassessment; assessments **SHALL** review certifications (ISO 27001, SOC 2), security questionnaires, and incident history.

8. Third parties **SHALL** be contractually required to notify the organization of security incidents affecting organizational data within 24 hours.

9. Third parties **SHALL NOT** engage subprocessors with access to organizational data without prior written approval.

10. On-site or remote security audits of Tier 1 suppliers **SHALL** be conducted annually or upon significant security concern.

11. Third-party connections to internal networks **SHALL** be restricted to documented, approved pathways and monitored continuously.

12. The Supplier Register **SHALL** be maintained and reviewed quarterly; all changes require InfoSec sign-off.

---

## 6. Roles and Responsibilities

| Role | Responsibilities | Accountability |
|------|-----------------|----------------|
| CISO | Policy ownership, critical supplier approval, contractual security standards | Strategic third-party risk posture |
| Procurement | Supplier onboarding trigger, contract negotiation, DPA execution | Commercial engagement management |
| IT Manager | Technical access provisioning, third-party network controls | Systems and network access security |
| Business Unit Owners | Identifying third-party requirements, validating business need | Business-level third-party governance |
| Legal / DPO | DPA review, regulatory compliance, contract clauses | Legal risk and GDPR compliance |
| InfoSec Team | Security assessments, questionnaire review, supplier monitoring | Risk assessment and oversight |
| Operations | Third-party SLA monitoring, incident escalation | Operational continuity |

---

## 7. Procedures

### 7.1 Third-Party Onboarding

1. Business unit identifies need for a new third-party supplier and submits request to Procurement and InfoSec
2. InfoSec classifies supplier into risk tier based on data access and criticality
3. Security due diligence conducted based on risk tier:
   - Tier 1/2: Security questionnaire (ISO 27001 or CAIQ); evidence review (certifications, pen test reports, SOC 2 report)
   - Tier 3: Abbreviated questionnaire
   - Tier 4: Standard commercial terms only
4. Legal reviews and approves contract terms including: security obligations, breach notification, audit rights, DPA (if applicable), data deletion on termination
5. If security gaps identified in due diligence: remediation plan required before engagement, or risk documented and approved by CISO
6. Access provisioned only after contract signed and security assessment passed
7. Supplier added to Supplier Register with risk tier, contact details, and review dates

### 7.2 Third-Party Access Management

1. Access request submitted via ITSM, specifying: systems required, purpose, duration, and named contacts
2. IT Security reviews and approves based on least privilege principle
3. Unique credentials issued — sharing of organizational employee credentials prohibited
4. MFA required for all third-party remote access
5. Access limited to specific systems and time windows where possible
6. Third-party access sessions monitored and logged

### 7.3 Ongoing Monitoring and Review

1. Supplier Register reviewed quarterly by InfoSec
2. Annual security reassessment for Tier 1 and Tier 2 suppliers:
   - Request updated certifications, SOC 2 reports, or security questionnaire
   - Review incident history and security improvements
   - Validate contractual compliance
3. Continuous monitoring for Tier 1 suppliers:
   - Review security alerts and threat intelligence
   - Monitor SLA compliance
   - Track subprocessor changes
4. Any supplier failing reassessment: remediation plan issued with 30-day resolution window; persistent failure triggers contract review

### 7.4 Third-Party Offboarding

1. Business unit notifies Procurement and IT of contract termination minimum 10 business days before end date
2. IT immediately revokes all third-party access on contract end date (or earlier if directed)
3. Third party required to confirm deletion of all organizational data per contract terms (within 30 days of termination)
4. Supplier removed from active Supplier Register; record retained for 7 years
5. Any outstanding security incidents or open items resolved before closure

---

## 8. Contractual Requirements

All supplier agreements involving data access or processing **SHALL** include:

- [ ] Information security requirements and obligations
- [ ] Data Processing Agreement (if processing personal data)
- [ ] Incident notification obligation (within 24 hours)
- [ ] Right to audit (annual, with reasonable notice)
- [ ] Subprocessor approval requirement
- [ ] Data deletion/return on termination
- [ ] Business continuity and disaster recovery obligations (Tier 1/2)
- [ ] Compliance with applicable laws and regulations
- [ ] Liability and indemnity provisions for security breaches

---

## 9. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | A.15.1 Information security in supplier relationships; A.15.2 Supplier service delivery management |
| **ISO 27001:2022** | A.5.19 Information security in supplier relationships; A.5.20 Addressing information security within supplier agreements; A.5.21 Managing information security in the ICT supply chain |
| **SOC 2 TSC** | CC9.1 Risk mitigation activities; CC9.2 Assess and monitor third-party risks |

---

## 10. Related Documents

- Risk Management Policy
- Access Control Policy
- Data Management Policy
- Incident Response Plan
- ISMS Legal Regulatory Requirements

---

## 11. References

- ISO/IEC 27001:2013, Annex A.15
- ISO/IEC 27001:2022, A.5.19–A.5.21
- ISO/IEC 27036:2013 — Information security for supplier relationships
- GDPR Article 28 — Processor obligations
- AICPA SOC 2 CC9
- NIST SP 800-161 — Supply Chain Risk Management

---

## 12. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | Procurement / CISO | Initial third-party management policy |
