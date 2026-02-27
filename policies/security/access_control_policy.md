# Access Control Policy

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
| **Document ID** | POL-SEC-01-v1.0 |

---

## 1. Purpose

This Access Control Policy establishes the requirements for controlling access to organizational information assets, systems, applications, and data. It ensures that access is granted on the basis of business need, the principle of least privilege, and role-based authorization, thereby protecting against unauthorized access, data breaches, and insider threats.

This policy supports ISO 27001 Annex A.9 (Access Control) and SOC 2 Trust Services Criteria CC6.1–CC6.3 (Logical and Physical Access Controls).

---

## 2. Scope

This policy applies to:

- All information systems, applications, databases, networks, and cloud environments
- All users: employees, contractors, temporary staff, third-party vendors, and system accounts
- All access types: logical (user accounts, API keys, service accounts) and physical access to data processing facilities
- All authentication methods: passwords, MFA, certificates, SSO, biometrics

---

## 3. Definitions

| Term | Definition |
|------|-----------|
| Access Control | Mechanisms that restrict access to resources based on identity and authorization |
| Least Privilege | Principle that users are granted only the minimum access rights necessary to perform their job functions |
| Need-to-Know | Access is granted only when there is a legitimate business requirement |
| Privileged Access | Access rights beyond those of standard users (admin, root, superuser) |
| Multi-Factor Authentication (MFA) | Authentication using two or more verification factors |
| Segregation of Duties (SoD) | Dividing critical functions among multiple individuals to prevent fraud |
| Identity and Access Management (IAM) | Processes for managing user identities and access rights |
| Access Review | Periodic validation that access rights remain appropriate |
| Service Account | A non-human account used by applications or automation |
| Provisioning | The process of creating and granting user accounts and access rights |

---

## 4. Policy Statements

1. Access to information systems **SHALL** be granted based on formal authorization from the system or data owner, following the principle of least privilege.

2. All user identities **SHALL** be uniquely identified; shared accounts are **PROHIBITED** except for specifically approved system service accounts.

3. Multi-factor authentication (MFA) **SHALL** be enforced for all remote access, privileged accounts, cloud administration, and access to sensitive data systems.

4. Privileged access rights (administrative, root, superuser) **SHALL** be limited to specifically authorized personnel and reviewed quarterly.

5. User access rights **SHALL** be reviewed at minimum every 6 months (quarterly for privileged access) and revoked when no longer required.

6. Access rights **SHALL** be immediately revoked upon employee termination, role change, or contractor engagement end.

7. Default and shared credentials on all systems **SHALL** be changed before deployment; vendor default passwords are **PROHIBITED**.

8. Segregation of duties **SHALL** be implemented for critical financial, security, and operational functions where technically feasible.

9. Remote access to internal networks **SHALL** be conducted exclusively through approved VPN or Zero Trust Network Access (ZTNA) solutions with MFA.

10. All access provisioning, modification, and deprovisioning requests **SHALL** be tracked through the IT Service Management (ITSM) system.

11. System and service accounts **SHALL** use dedicated credentials, follow least privilege, and be inventoried and reviewed quarterly.

12. Failed login attempts **SHALL** trigger account lockout after 5 consecutive failures; lockout duration: minimum 15 minutes or administrator unlock required.

13. Inactive user accounts (no login for 90 days) **SHALL** be automatically disabled and reviewed for deactivation.

14. Password requirements **SHALL** meet: 14+ characters, complexity, no reuse of last 12 passwords, maximum 90-day expiry for standard accounts, 30-day for privileged accounts.

---

## 5. Roles and Responsibilities

| Role | Responsibilities | Accountability |
|------|-----------------|----------------|
| CISO | Policy ownership, risk acceptance for access exceptions | Policy compliance oversight |
| IT Security Manager | Access control standards, PAM administration, access review coordination | Security posture |
| System / Data Owners | Authorizing access to their systems and data, participating in access reviews | Asset-level access governance |
| IT Operations | User provisioning/deprovisioning, ITSM ticket processing | Access lifecycle management |
| HR | Triggering onboarding/offboarding notifications within 24 hours | Personnel change notification |
| Managers | Approving access requests for direct reports, validating access review results | Team access accountability |
| All Users | Using only authorized accounts and access rights, reporting suspect access | Personal compliance |

---

## 6. Procedures

### 6.1 Access Provisioning (Joiner)

1. HR submits onboarding request to IT via ITSM system minimum 2 business days before start date
2. Manager completes Access Request Form specifying required systems and access levels
3. IT Security reviews request against role-based access matrix and least privilege principle
4. System/data owner approves access for sensitive or privileged systems
5. IT Operations creates user account and provisions access per approved request
6. New user receives credentials via secure channel (not email)
7. User completes mandatory security awareness training before access is activated
8. Access provisioning is documented in ITSM and user directory

### 6.2 Access Modification (Mover)

1. Manager submits access modification request via ITSM within 1 business day of role change
2. IT Security reviews new and existing access rights — removes access no longer required
3. System/data owners approve any elevated access for new role
4. IT Operations implements changes within 2 business days
5. Access modification documented in ITSM

### 6.3 Access Deprovisioning (Leaver)

1. HR notifies IT of termination minimum same day via ITSM urgent ticket
2. IT Operations disables all user accounts within 1 hour (0 hours for involuntary termination)
3. All active sessions are terminated immediately
4. Physical access (building, data centre) revoked same day
5. Privileged access accounts suspended within 30 minutes of termination notification
6. User account retained (disabled) for 90 days before deletion
7. Deprovisioning is documented and confirmed in ITSM

### 6.4 Privileged Access Management

1. Privileged Access Management (PAM) solution used for all admin accounts
2. Privileged credentials stored in PAM vault — no local storage of credentials
3. All privileged sessions recorded and logged
4. Break-Glass accounts documented, sealed, and audited quarterly
5. Privileged accounts reviewed monthly — unused accounts disabled

### 6.5 Periodic Access Review

1. IT Security initiates access review every 6 months (quarterly for privileged)
2. System/data owners and managers receive access report via ITSM
3. Reviewers confirm, modify, or revoke access within 10 business days
4. IT Operations implements all review actions within 5 business days
5. Non-responsive reviewers escalated to CISO; access revoked by default if no response after 15 days
6. Access review results documented and retained for 3 years

---

## 7. Exceptions

Access control exceptions (e.g., temporary elevated access, shared accounts for operational continuity) must be:

1. Requested in writing with business justification
2. Approved by the system/data owner and CISO
3. Time-limited (maximum 30 days, renewable)
4. Documented in the Exception Register with compensating controls
5. Reviewed monthly

---

## 8. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | A.9.1 Business requirements of access control; A.9.2 User access management; A.9.4 System and application access control |
| **ISO 27001:2022** | A.5.15 Access control; A.5.16 Identity management; A.5.17 Authentication information; A.5.18 Access rights |
| **SOC 2 TSC** | CC6.1 Logical access controls; CC6.2 Authentication; CC6.3 Access provisioning and removal |

---

## 9. Related Documents

- ISMS Risk Assessment & Treatment (04_isms_risk_assessment.md)
- Cryptography Policy
- Incident Response Plan
- Human Resource Security Policy
- Operations Security Policy

---

## 10. References

- ISO/IEC 27001:2013, Annex A.9
- ISO/IEC 27001:2022, A.5.15–A.5.18
- ISO/IEC 27002:2022, Controls 5.15–5.18
- NIST SP 800-53 Rev 5, AC family
- AICPA SOC 2 CC6

---

## 11. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | IT Security Manager | Initial policy |
