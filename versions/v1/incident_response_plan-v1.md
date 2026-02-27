# Incident Response Plan

## Document Control

| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | IT Security Manager |
| **Approved By** | CISO |
| **Effective Date** | 2026-02-28 |
| **Review Date** | 2027-02-28 |
| **Classification** | Internal — Confidential |
| **Document ID** | POL-SEC-08-v1.0 |

---

## 1. Purpose

This Incident Response Plan (IRP) establishes the procedures for detecting, assessing, containing, eradicating, recovering from, and learning from information security incidents. It ensures a coordinated and effective response that minimizes impact on business operations, protects information assets, and meets legal and regulatory notification obligations.

This plan implements ISO 27001 Annex A.16 (Information Security Incident Management) and supports SOC 2 Trust Services Criteria CC7.3–CC7.5.

---

## 2. Scope

This plan applies to:

- All security incidents affecting information systems, data, or operations within the ISMS scope
- All personnel responsible for detecting, reporting, or responding to incidents
- Security events including: data breaches, malware, unauthorized access, denial of service, insider threats, physical security breaches, and third-party security incidents

---

## 3. Definitions

| Term | Definition |
|------|-----------|
| Security Event | Any observable occurrence in a system or network |
| Security Incident | An event that compromises or threatens the confidentiality, integrity, or availability of information assets |
| Data Breach | Unauthorized access, disclosure, or loss of personal or sensitive data |
| Incident Severity | Classification of an incident based on impact and urgency |
| Containment | Actions to limit the spread or impact of an incident |
| Eradication | Removal of the root cause of an incident |
| Recovery | Restoration of affected systems to normal operation |
| Lessons Learned | Post-incident review to improve future response |
| CIRT | Computer Incident Response Team |
| IoC | Indicator of Compromise — evidence of a security incident |

---

## 4. Incident Severity Classification

| Severity | Criteria | Response Time | Escalation |
|----------|---------|---------------|------------|
| **P1 — Critical** | Data breach with personal data; ransomware; complete system outage; regulatory breach | Immediate — 15 min | CISO, CEO, Legal, PR |
| **P2 — High** | Suspected unauthorized access; significant malware; partial service disruption | 1 hour | CISO, IT Manager |
| **P3 — Medium** | Isolated malware; failed intrusion attempt; policy violation | 4 hours | IT Security Manager |
| **P4 — Low** | Minor policy violation; phishing email reported; isolated user issue | 24 hours | IT Support |

---

## 5. Policy Statements

1. All personnel **SHALL** report suspected security incidents immediately via the designated incident reporting channel.

2. Security incidents **SHALL** be classified by severity and responded to within defined timeframes.

3. A Computer Incident Response Team (CIRT) **SHALL** be maintained with defined roles and 24/7 on-call contact details.

4. Incident evidence **SHALL** be preserved and chain of custody maintained for all incidents that may result in legal action or regulatory notification.

5. Personal data breaches **SHALL** be reported to the relevant Data Protection Authority within 72 hours of awareness (per GDPR Article 33).

6. Affected individuals **SHALL** be notified of personal data breaches without undue delay where required by law.

7. Post-incident reviews **SHALL** be conducted for all P1 and P2 incidents within 5 business days.

8. Lessons learned from incidents **SHALL** be incorporated into security controls, training, and policy updates.

9. Incident response procedures **SHALL** be tested annually through tabletop exercises or simulations.

10. Third-party incidents affecting organizational data **SHALL** be managed per the Third-Party Management Policy and contractual obligations.

---

## 6. Roles and Responsibilities

| Role | Responsibilities |
|------|-----------------|
| **All Personnel** | Report incidents immediately; preserve evidence; do not attempt unauthorized recovery |
| **IT Help Desk** | First-line incident intake, initial triage, escalation |
| **CIRT Lead (IT Security Manager)** | Incident coordination, severity assessment, response oversight |
| **CISO** | P1/P2 escalation, regulatory notification decisions, business communication |
| **IT Operations** | Technical containment, eradication, and recovery |
| **Legal / DPO** | Regulatory compliance, breach notification, external counsel coordination |
| **Communications / PR** | External communications, press statements (P1 only) |
| **HR** | Insider threat incidents, disciplinary actions |
| **Management** | Business continuity decisions, executive communication |

---

## 7. Incident Response Procedures

### 7.1 Phase 1 — Detection and Reporting

1. Anyone detecting a security incident or suspicious activity reports via:
   - **Email:** security-incidents@[organization].com
   - **Phone/SMS:** [CIRT Hotline Number]
   - **ITSM Portal:** Security Incident category
2. Help Desk acknowledges report within 15 minutes (P1/P2) or 2 hours (P3/P4)
3. Initial information gathered: what happened, when, affected systems, who reported
4. Incident logged in ITSM with timestamp, reporter, and initial description

### 7.2 Phase 2 — Triage and Classification

1. CIRT Lead reviews reported event and classifies severity (P1–P4)
2. CIRT assembled based on severity:
   - P1: Full CIRT + CISO + Legal within 30 minutes
   - P2: CIRT Lead + IT Operations within 1 hour
   - P3/P4: IT Security on-call
3. Preliminary scope determination: affected systems, data, and users
4. Decision: is this a data breach? Does regulatory clock start?
5. Incident record updated with classification and team

### 7.3 Phase 3 — Containment

**Short-Term Containment (immediate threat reduction):**
1. Isolate affected systems from the network where appropriate
2. Block malicious IP addresses, domains, or user accounts
3. Preserve logs and forensic evidence BEFORE making system changes
4. Create forensic images of affected systems if required
5. Disable compromised credentials

**Long-Term Containment (stable, controlled state):**
1. Apply emergency patches or configuration changes
2. Increase monitoring on affected systems
3. Implement additional access controls
4. Deploy alternative systems/processes if primary systems remain offline

### 7.4 Phase 4 — Eradication

1. Identify and remove root cause (malware, backdoors, compromised accounts)
2. Remove attacker persistence mechanisms (scheduled tasks, startup items, registry keys)
3. Rebuild compromised systems from known-good images if integrity cannot be assured
4. Rotate all credentials that may have been compromised
5. Validate that all IoCs have been eliminated
6. Apply all outstanding patches before reconnecting to network

### 7.5 Phase 5 — Recovery

1. Restore systems from clean backups verified against known-good state
2. Reconnect systems to network with enhanced monitoring
3. Conduct validation testing before returning to production
4. Monitor for 72 hours post-recovery for signs of re-infection
5. Normal operations resume upon CIRT Lead sign-off

### 7.6 Phase 6 — Regulatory Notification (if data breach)

1. DPO/Legal assesses notification obligations within first hour of confirmed breach
2. For GDPR personal data breaches:
   - Notify supervisory authority within **72 hours** of awareness
   - Notify affected individuals if high risk to their rights and freedoms
3. Document all notification decisions and evidence in incident record
4. Coordinate with PR for customer or public communications if required

### 7.7 Phase 7 — Post-Incident Review

1. CIRT Lead schedules post-incident review within 5 business days (P1/P2)
2. Review covers: timeline, effectiveness, gaps, impact assessment
3. Root cause analysis documented (5 Whys or similar methodology)
4. Corrective actions identified, assigned, and tracked to closure
5. Post-Incident Report distributed to CISO and relevant management
6. Lessons learned incorporated into: incident response procedures, security controls, awareness training, risk register
7. For P1 incidents: presentation to Board/Executive within 10 business days

---

## 8. Communication Plan

| Audience | P1 — Critical | P2 — High | P3 — Medium | P4 — Low |
|---------|--------------|-----------|-------------|----------|
| CISO | Immediate | Within 1 hr | Within 4 hrs | Daily report |
| CEO / Board | Within 2 hrs | If business impact | No | No |
| Regulators (DPA) | Within 72 hrs if breach | If required | No | No |
| Customers | If their data affected | If their data affected | No | No |
| All Staff | If action required | If action required | No | No |

---

## 9. Evidence Preservation

- Logs **SHALL** be collected and preserved immediately upon incident declaration
- Systems involved in P1/P2 incidents **SHALL NOT** be shut down before forensic imaging
- Chain of custody documentation **SHALL** be maintained for all evidence
- Evidence retained for minimum 7 years (or as required by legal/regulatory obligations)

---

## 10. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | A.16.1 — Management of information security incidents and improvements |
| **ISO 27001:2022** | A.5.24 — Information security incident management planning; A.5.25 — Assessment and decision on information security events; A.5.26 — Response to information security incidents |
| **SOC 2 TSC** | CC7.3 — Evaluate security events; CC7.4 — Respond to identified security incidents; CC7.5 — Identify and mitigate vulnerabilities |

---

## 11. CIRT Contact Directory

| Role | Name | Primary Contact | Secondary Contact |
|------|------|-----------------|-------------------|
| CIRT Lead | [Name] | [Phone] | [Email] |
| CISO | [Name] | [Phone] | [Email] |
| IT Operations Lead | [Name] | [Phone] | [Email] |
| DPO / Legal | [Name] | [Phone] | [Email] |
| PR / Communications | [Name] | [Phone] | [Email] |
| External DFIR Firm | [Vendor] | [Phone] | [Email] |

---

## 12. Related Documents

- Risk Management Policy
- Business Continuity & DR Plan
- Data Management Policy
- Third-Party Management Policy
- Access Control Policy

---

## 13. References

- ISO/IEC 27001:2013, Annex A.16
- ISO/IEC 27001:2022, A.5.24–A.5.26
- ISO/IEC 27035:2016 — Information Security Incident Management
- NIST SP 800-61 Rev 2 — Computer Security Incident Handling Guide
- GDPR Article 33/34 — Personal Data Breach Notification
- AICPA SOC 2 CC7

---

## 14. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | IT Security Manager | Initial incident response plan |
