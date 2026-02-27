# Risk Management Policy

## Document Control

| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | CISO |
| **Approved By** | Board of Directors / CEO |
| **Effective Date** | 2026-02-28 |
| **Review Date** | 2027-02-28 |
| **Classification** | Internal — Confidential |
| **Document ID** | POL-SEC-12-v1.0 |

---

## 1. Purpose

This Risk Management Policy establishes the organization's approach to identifying, assessing, treating, monitoring, and communicating information security risks. It ensures that risk management is systematic, consistent, and aligned with the organization's risk appetite and strategic objectives.

Effective risk management protects the confidentiality, integrity, and availability of information assets, supports ISO 27001 certification and SOC 2 compliance, and enables informed business decisions about information security investments.

This policy implements the requirements of ISO 27001:2013 Clause 6.1 and ISO 27001:2022 Clause 6.1, and supports the SOC 2 Risk Assessment criteria (CC3).

---

## 2. Scope

This policy applies to:

- All information assets, systems, and processes within the ISMS scope
- All personnel responsible for owning, managing, or operating information systems
- All risk assessment and treatment activities within the organization
- Third-party risk assessments for suppliers and service providers

---

## 3. Definitions

| Term | Definition |
|------|-----------|
| Risk | The effect of uncertainty on information security objectives, expressed as the combination of the likelihood of a threat exploiting a vulnerability and the resulting impact |
| Threat | A potential cause of an unwanted incident that may harm systems or the organization |
| Vulnerability | A weakness in an asset or control that could be exploited by a threat |
| Risk Appetite | The level and type of risk the organization is willing to accept in pursuit of its objectives |
| Risk Tolerance | The acceptable variation in outcomes related to specific objectives |
| Risk Treatment | Process to modify risk (accept, avoid, transfer, or mitigate) |
| Residual Risk | Risk remaining after risk treatment has been applied |
| Risk Owner | Individual accountable for managing a specific risk |
| Control | Measure that modifies risk; includes policies, procedures, and technical measures |
| Risk Register | Documented record of identified risks and their treatment status |

---

## 4. Risk Management Framework

### 4.1 Risk Appetite Statement

The organization has a **low to medium** appetite for information security risks. Risks that could result in:
- Unauthorized disclosure of customer or personal data → **Not tolerated (Avoid/Treat)**
- Disruption to critical business systems > 4 hours → **Not tolerated (Treat)**
- Reputational damage from security incidents → **Not tolerated**
- Minor operational inefficiencies → **Acceptable (Accept with monitoring)**

### 4.2 Risk Criteria

**Likelihood Scale:**

| Level | Score | Description |
|-------|-------|-------------|
| Very Low | 1 | Occurs less than once in 5 years |
| Low | 2 | Occurs approximately once in 3 years |
| Medium | 3 | Occurs approximately once per year |
| High | 4 | Occurs multiple times per year |
| Very High | 5 | Occurs monthly or more frequently |

**Impact Scale:**

| Level | Score | Description |
|-------|-------|-------------|
| Negligible | 1 | Minimal operational impact, no regulatory consequence |
| Minor | 2 | Limited impact, minor regulatory notice possible |
| Moderate | 3 | Significant disruption, regulatory notification possible |
| Major | 4 | Serious damage, regulatory fine likely |
| Critical | 5 | Catastrophic — existential threat, severe legal consequences |

**Risk Score = Likelihood × Impact**

| Risk Score | Risk Level | Treatment Required |
|------------|------------|-------------------|
| 1–4 | Low | Accept with monitoring |
| 5–9 | Medium | Treat — implement controls within 90 days |
| 10–19 | High | Treat — implement controls within 30 days |
| 20–25 | Critical | Immediate treatment — escalate to board |

---

## 5. Policy Statements

1. The organization **SHALL** conduct formal information security risk assessments at least annually and upon significant changes.

2. Risk assessments **SHALL** identify threats, vulnerabilities, and potential impacts to information assets within the ISMS scope.

3. All identified risks **SHALL** be recorded in the Risk Register with owner, score, treatment option, and status.

4. Risk treatment options (avoid, transfer, mitigate, accept) **SHALL** be selected based on the risk appetite and cost-benefit analysis.

5. Residual risks above the risk acceptance threshold **SHALL NOT** be accepted without CISO and management approval.

6. Risk owners **SHALL** be assigned for each identified risk and be held accountable for treatment.

7. The Risk Register **SHALL** be reviewed quarterly by the CISO and annually during Management Review.

8. Risk treatment plans **SHALL** include specific controls, owners, timelines, and success criteria.

9. Third-party risks **SHALL** be assessed before engagement and re-assessed annually or upon contract renewal.

10. Information security risks **SHALL** be integrated into the organization's enterprise risk management framework.

11. The Risk Assessment methodology **SHALL** be documented and consistently applied across all assessments.

12. All personnel with risk ownership responsibilities **SHALL** receive risk management training.

---

## 6. Roles and Responsibilities

| Role | Responsibilities | Accountability |
|------|-----------------|----------------|
| Board / Executive | Risk appetite setting, residual risk acceptance for critical risks | Ultimate risk governance |
| CISO | Risk management framework ownership, Risk Register oversight | Policy compliance |
| Risk Manager | Risk assessment facilitation, register maintenance | Risk process integrity |
| Risk Owners | Day-to-day risk management, treatment plan execution | Individual risk accountability |
| IT Manager | Technical vulnerability identification, control implementation | Technical risk reduction |
| Internal Auditor | Risk process effectiveness review | Independent assurance |
| Department Heads | Departmental risk identification and escalation | Local risk management |

---

## 7. Risk Management Procedures

### 7.1 Risk Identification

1. Identify all information assets within ISMS scope using the Asset Register
2. Identify threats relevant to each asset (using threat catalogs, threat intelligence, incident history)
3. Identify existing vulnerabilities for each asset (technical scans, assessments, audit findings)
4. Document each risk scenario in the Risk Register with: Asset, Threat, Vulnerability, Risk Owner

### 7.2 Risk Assessment

1. Assign Likelihood and Impact scores using the defined scales
2. Calculate Risk Score (Likelihood × Impact)
3. Determine Risk Level (Low/Medium/High/Critical)
4. Document current controls and their effectiveness
5. Calculate Residual Risk after applying existing controls
6. Record all assessments with dates, assessors, and methodology

### 7.3 Risk Treatment

1. For each risk, select treatment option:
   - **Mitigate:** Implement additional controls to reduce likelihood or impact
   - **Avoid:** Eliminate the activity causing the risk
   - **Transfer:** Use insurance or contract to shift risk (e.g., to cloud provider)
   - **Accept:** Document acceptance with rationale (only within risk tolerance)
2. Develop Risk Treatment Plan for all Mitigate decisions
3. Assign control owner, target date, and success metric
4. Obtain CISO approval for accepted risks above threshold

### 7.4 Risk Monitoring and Review

1. Review Risk Register quarterly — update treatment status
2. Conduct full re-assessment annually
3. Trigger ad-hoc re-assessment upon:
   - Major security incident
   - Significant organizational or technology change
   - New regulatory requirement
   - Audit finding
4. Report risk status to Management Review (POL-ISMS-08)

---

## 8. Risk Register Structure

The Risk Register shall capture:

| Field | Description |
|-------|-------------|
| Risk ID | Unique identifier |
| Risk Description | Clear description of risk scenario |
| Asset | Affected information asset |
| Threat | Threat source/actor |
| Vulnerability | Exploitable weakness |
| Likelihood | Score (1-5) |
| Impact | Score (1-5) |
| Inherent Risk Score | L × I before controls |
| Existing Controls | Current mitigating controls |
| Control Effectiveness | High / Medium / Low |
| Residual Risk Score | Score after existing controls |
| Risk Level | Low / Medium / High / Critical |
| Treatment Option | Mitigate / Avoid / Transfer / Accept |
| Treatment Actions | Specific control measures |
| Risk Owner | Named individual |
| Target Date | Completion date for treatment |
| Status | Open / In Progress / Closed |
| Last Reviewed | Review date |

---

## 9. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | Clause 6.1 — Actions to address risks and opportunities; A.6.1 Organization of information security |
| **ISO 27001:2022** | Clause 6.1 — Actions to address risks and opportunities; A.5.2 Information security roles and responsibilities |
| **SOC 2 TSC** | CC3.1 — Risk Assessment; CC3.2 — Risk Identification; CC3.3 — Risk Analysis; CC3.4 — Risk Response |

---

## 10. Related Documents

- ISMS Scope (01_isms_scope.md)
- ISMS Risk Assessment & Treatment Procedure (04_isms_risk_assessment.md)
- ISMS Statement of Applicability (11_isms_statement_of_applicability.md)
- Incident Response Plan
- Business Continuity & DR Plan

---

## 11. References

- ISO/IEC 27001:2013, Clause 6.1
- ISO/IEC 27001:2022, Clause 6.1
- ISO/IEC 27005:2022 — Information Security Risk Management
- NIST SP 800-30 Rev 1 — Guide for Conducting Risk Assessments
- AICPA SOC 2 CC3 Trust Services Criteria

---

## 12. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | CISO | Initial risk management policy |
