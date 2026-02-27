# Data Management Policy

## Document Control

| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | Data Protection Officer |
| **Approved By** | CISO |
| **Effective Date** | 2026-02-28 |
| **Review Date** | 2027-02-28 |
| **Classification** | Internal — Confidential |
| **Document ID** | POL-SEC-06-v1.0 |

---

## 1. Purpose

This Data Management Policy establishes the requirements for the classification, handling, storage, transmission, retention, and disposal of organizational information and data assets. It ensures that data is managed in a manner that protects its confidentiality, integrity, and availability throughout its lifecycle, meets legal and regulatory requirements, and fulfills obligations to customers and stakeholders.

This policy implements ISO 27001 Annex A.8 (Asset Management) and supports SOC 2 Confidentiality (C1) and Privacy (P1–P8) Trust Services Criteria.

---

## 2. Scope

This policy applies to:

- All data and information created, collected, received, processed, stored, or transmitted by the organization
- All data formats: electronic (databases, files, emails, cloud storage) and physical (paper, removable media)
- All personnel with access to organizational data
- All systems, applications, and platforms that process organizational data
- Third parties processing data on behalf of the organization

---

## 3. Definitions

| Term | Definition |
|------|-----------|
| Data Classification | The process of categorizing data based on its sensitivity and the impact of unauthorized disclosure |
| Data Owner | Individual responsible for a specific dataset, including access authorization and classification |
| Data Custodian | Individual or team responsible for technically managing and protecting data (typically IT) |
| Personal Data | Any information relating to an identified or identifiable natural person (as defined under applicable data protection law) |
| Sensitive Data | Data that could cause harm if improperly disclosed (personal data, financial data, health data, intellectual property) |
| Data Retention | The length of time data is stored before deletion or archival |
| Data Disposal | The secure and permanent elimination of data from all storage media |
| DLP | Data Loss Prevention — tools and processes to detect and prevent unauthorized data exfiltration |
| Encryption at Rest | Encryption of data stored on physical or cloud storage |
| Encryption in Transit | Encryption of data as it traverses networks (TLS/SSL) |

---

## 4. Data Classification Framework

All organizational data **SHALL** be classified into one of the following categories:

| Classification | Description | Examples | Controls Required |
|---------------|-------------|---------|-------------------|
| **Public** | Approved for public release | Marketing materials, press releases | Standard integrity controls |
| **Internal** | For internal use only; not for public disclosure | Policies, procedures, internal memos | Access control, no external sharing without approval |
| **Confidential** | Sensitive business or personal data requiring protection | Customer data, contracts, financial reports, employee data | Encryption, access control, DLP, MFA |
| **Restricted** | Highest sensitivity; unauthorized disclosure causes severe harm | Payment card data, health records, cryptographic keys, credentials | Encryption, strict least privilege, audit logging, DLP |

---

## 5. Policy Statements

1. All information assets **SHALL** be identified, classified, and recorded in the Asset Register per the classification framework above.

2. Data owners **SHALL** be assigned to all significant data assets and be responsible for classification, access authorization, and retention decisions.

3. Data **SHALL** be handled, stored, and transmitted in accordance with its classification level; higher classifications require stronger controls.

4. All Confidential and Restricted data at rest **SHALL** be encrypted using approved encryption standards (see Cryptography Policy).

5. All Confidential and Restricted data in transit **SHALL** be encrypted using TLS 1.2 or higher; unencrypted transmission of sensitive data is **PROHIBITED**.

6. Removable storage media (USB drives, external hard drives) containing Confidential or Restricted data **SHALL** be encrypted and require authorization.

7. Data **SHALL** be retained only for the period necessary to fulfill its business or legal purpose as defined in the Data Retention Schedule.

8. Personal data **SHALL** be processed in accordance with applicable data protection legislation (GDPR or equivalent) and the organization's Privacy Policy.

9. Data **SHALL** be securely disposed of when no longer required using approved methods appropriate to the storage medium.

10. Data Loss Prevention (DLP) controls **SHALL** be deployed to detect and prevent unauthorized exfiltration of Confidential and Restricted data.

11. Data backups **SHALL** be performed regularly, tested for restoration annually, and stored in a separate geographic location.

12. Access to Confidential and Restricted data **SHALL** be granted on the principle of least privilege and reviewed at minimum every 6 months.

13. Sharing of Confidential or Restricted data with third parties **SHALL** require a signed NDA or Data Processing Agreement and CISO approval.

---

## 6. Roles and Responsibilities

| Role | Responsibilities | Accountability |
|------|-----------------|----------------|
| CISO | Policy ownership, oversight of data security controls | Organizational data security posture |
| Data Protection Officer (DPO) | GDPR compliance, privacy impact assessments, regulator liaison | Personal data compliance |
| Data Owners | Classification decisions, access authorization, retention periods | Asset-level data governance |
| Data Custodians (IT) | Technical storage, backup, encryption implementation | Technical data protection |
| All Personnel | Correct classification and handling, reporting data incidents | Individual data responsibility |
| Legal | Retention requirements, DPA review, regulatory compliance | Legal risk management |
| Procurement | DPA execution with suppliers, data sharing agreements | Third-party data governance |

---

## 7. Procedures

### 7.1 Data Classification and Labeling

1. Data owner classifies data at creation or acquisition using the 4-tier classification framework
2. Electronic documents marked with classification label in header/footer or file metadata
3. Emails containing Confidential or Restricted data include classification in subject line: **[CONFIDENTIAL]** or **[RESTRICTED]**
4. Physical documents containing Confidential or Restricted data marked clearly on each page
5. Classification reviewed upon significant content changes or annually as part of asset review

### 7.2 Data Handling Controls by Classification

**Public:**
- Standard access controls apply
- May be shared externally without restriction

**Internal:**
- Do not share externally without manager approval
- Transmitted via corporate email or approved collaboration tools only

**Confidential:**
- Encrypted at rest and in transit (mandatory)
- Access restricted to those with business need
- No sharing on personal devices or unauthorized cloud services
- External sharing requires CISO or data owner approval + NDA

**Restricted:**
- Encrypted using AES-256 or equivalent (mandatory)
- Access strictly limited to named individuals
- Audit log required for all access
- No transmission via email — use secure file transfer systems
- Physical access to storage in locked, secured locations only

### 7.3 Data Retention and Archival

1. Data Retention Schedule maintained by Legal and DPO (reviewed annually)
2. Retention periods determined by: business need, legal obligation, and data type
3. Data approaching end of retention period flagged automatically (where tooling available) or via annual review
4. Data owner reviews and authorizes retention extension or disposal
5. Archived data stored with same classification controls as active data

**Default Retention Examples:**

| Data Type | Retention Period | Authority |
|-----------|-----------------|-----------|
| Customer contracts | 7 years after expiry | Legal |
| Employee records | Duration of employment + 7 years | HR / Legal |
| Financial records | 7 years | Finance / Legal |
| Security logs | 12 months minimum | IT Security |
| Incident records | 7 years | InfoSec |
| Personal data (GDPR) | Per purpose; no longer than necessary | DPO |
| Backup data | 30 days (daily), 12 months (monthly) | IT Operations |

### 7.4 Data Disposal

1. Electronic data disposal:
   - Standard deletion for Public/Internal data
   - Secure overwrite (DoD 5220.22-M standard or NIST 800-88) for Confidential data
   - Cryptographic erasure or physical destruction for Restricted data
   - Certified data erasure tools used; certificates retained
2. Physical media disposal:
   - Paper: Cross-cut shredding (minimum DIN 66399 Level P-4)
   - Hard drives, USB media, tapes: Physical destruction or certified media sanitation
   - Third-party disposal: Certified destruction vendor with certificate of destruction retained
3. All disposal actions documented in the Asset Disposal Register with date, method, and approver

### 7.5 Data Breach Response

If a data breach involving personal data or Restricted data is identified:
1. Report immediately to CISO and DPO via Incident Response process
2. DPO assesses GDPR notification obligations (72-hour window)
3. Data owner notified
4. Incident response procedures activated (see Incident Response Plan)

---

## 8. Data Backup and Recovery

- Daily incremental backups and weekly full backups for all production data
- Off-site or geographically separated backup storage (physical or cloud)
- Backups encrypted using Restricted data controls
- Annual restoration test with documented success/failure results
- RPO (Recovery Point Objective): Maximum 24 hours data loss
- RTO (Recovery Time Objective): Maximum 8 hours for critical systems

---

## 9. Privacy Principles (GDPR Alignment)

| Principle | Requirement |
|-----------|------------|
| Lawfulness, fairness, transparency | Data processed with valid legal basis |
| Purpose limitation | Data used only for specified, explicit purposes |
| Data minimisation | Only data necessary for purpose collected |
| Accuracy | Data kept accurate and up to date |
| Storage limitation | Personal data not retained longer than necessary |
| Integrity and confidentiality | Protected by appropriate security measures |
| Accountability | DPO and CISO responsible for demonstrating compliance |

---

## 10. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | A.8.2 Information classification; A.8.3 Media handling; A.18.1 Compliance with legal and contractual requirements |
| **ISO 27001:2022** | A.5.9 Inventory of information and other associated assets; A.5.10 Acceptable use of information and other associated assets; A.5.33 Protection of records |
| **SOC 2 TSC** | C1.1 Identify and maintain confidential information; C1.2 Dispose of confidential information; P1.1 Notice and privacy commitments |

---

## 11. Related Documents

- Access Control Policy
- Cryptography Policy
- Incident Response Plan
- Third-Party Management Policy
- ISMS Risk Assessment & Treatment

---

## 12. References

- ISO/IEC 27001:2013, Annex A.8
- ISO/IEC 27001:2022, A.5.9–A.5.12, A.5.33–A.5.34
- ISO/IEC 27002:2022
- GDPR (EU) 2016/679
- NIST SP 800-88 — Guidelines for Media Sanitization
- AICPA SOC 2 C1, P1–P8

---

## 13. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | Data Protection Officer | Initial data management policy |
