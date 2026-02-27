# Secure Development Policy

## Document Control

| Field | Details |
|-------|---------|
| **Version** | 1.0 |
| **Status** | Draft |
| **Owner** | Development Lead |
| **Approved By** | CISO |
| **Effective Date** | 2026-02-28 |
| **Review Date** | 2027-02-28 |
| **Classification** | Internal — Confidential |
| **Document ID** | POL-TECH-13-v1.0 |

---

## 1. Purpose

This Secure Development Policy establishes the security requirements and standards for the design, development, testing, deployment, and maintenance of software, applications, and systems. It ensures that security is embedded throughout the Software Development Lifecycle (SDLC) — the principle of "Security by Design" — reducing vulnerabilities, preventing breaches, and protecting organizational and customer data.

This policy implements ISO 27001 Annex A.14 (System Acquisition, Development and Maintenance) and ISO 27001:2022 A.8.25–A.8.28, and supports SOC 2 Trust Services Criteria CC8.1 (Change Management).

---

## 2. Scope

This policy applies to:

- All software development activities (in-house, outsourced, or contracted)
- All application types: web applications, mobile apps, APIs, microservices, scripts, and automation
- All development environments: on-premises, cloud, and hybrid
- All developers, DevOps engineers, architects, QA engineers, and third-party vendors undertaking development for the organization
- Custom modifications to third-party or open-source software

---

## 3. Definitions

| Term | Definition |
|------|-----------|
| SDLC | Software Development Lifecycle — the process of planning, creating, testing, and deploying software |
| Secure SDLC (SSDLC) | SDLC with security integrated at every phase |
| SAST | Static Application Security Testing — analysis of source code for vulnerabilities |
| DAST | Dynamic Application Security Testing — testing a running application for vulnerabilities |
| SCA | Software Composition Analysis — scanning third-party and open-source components |
| OWASP Top 10 | OWASP's list of the most critical web application security risks |
| Code Review | Manual or automated review of source code for security flaws |
| Penetration Testing | Authorized simulated attack to identify vulnerabilities |
| Security by Design | Integrating security requirements from the start of development |
| Threat Modeling | Structured approach to identifying and mitigating application threats |
| CI/CD Pipeline | Continuous Integration/Continuous Deployment automated pipeline |

---

## 4. Policy Statements

1. Security requirements **SHALL** be defined and documented at the beginning of every development project, based on data classification and risk assessment.

2. Threat modeling **SHALL** be conducted for all new applications or significant changes to existing applications before development begins.

3. All developers **SHALL** complete secure coding training aligned to OWASP Top 10 annually.

4. Source code **SHALL** undergo peer code review (with security focus) before merging to main/production branches.

5. Automated SAST scanning **SHALL** be integrated into the CI/CD pipeline; builds with critical or high vulnerabilities **SHALL NOT** be deployed to production.

6. DAST scanning **SHALL** be conducted on all externally accessible applications before production release and quarterly thereafter.

7. Software Composition Analysis (SCA) **SHALL** be performed to detect vulnerable or license-non-compliant third-party components; known critical CVEs **SHALL** be remediated before deployment.

8. All secrets (API keys, credentials, cryptographic keys) **SHALL NOT** be stored in source code, configuration files, or repositories; secrets management solutions **SHALL** be used.

9. Penetration testing **SHALL** be conducted for all customer-facing applications before major release and at minimum annually.

10. Separate development, testing/staging, and production environments **SHALL** be maintained; production data **SHALL NOT** be used in development or test environments.

11. All code repositories **SHALL** enforce branch protection, require signed commits, and restrict direct pushes to production/main branches.

12. Third-party and open-source libraries **SHALL** be evaluated for security and license compliance before use; an approved dependency list shall be maintained.

13. Security defects **SHALL** be tracked in the issue tracker with severity ratings; critical vulnerabilities **SHALL** be remediated within 7 days, high within 30 days.

14. Application security testing results **SHALL** be reviewed and remediation tracked before production deployment sign-off.

---

## 5. Roles and Responsibilities

| Role | Responsibilities | Accountability |
|------|-----------------|----------------|
| CISO | Policy ownership, security gate approval for major releases | Security architecture standards |
| Development Lead | Secure SDLC integration, developer training oversight | Development team compliance |
| Developers | Secure coding practices, threat modeling participation, code review | Individual code quality |
| DevSecOps / Security Engineers | Security tooling in CI/CD, SAST/DAST/SCA configuration, vulnerability triage | Automated security scanning |
| QA Engineers | Security test case development, DAST coordination | Test coverage |
| Architects | Security architecture design, threat modeling facilitation | System-level security design |
| IT Operations | Production environment hardening, secrets management | Deployment security |
| Third-Party Developers | Compliance with this policy per contractual obligations | Contracted deliverable quality |

---

## 6. Procedures

### 6.1 Security Requirements Phase

1. Business analyst or product owner documents functional requirements
2. Security engineer reviews requirements and adds security requirements:
   - Authentication and authorization model
   - Data classification and encryption requirements
   - Input validation and output encoding requirements
   - Audit logging requirements
   - Session management requirements
3. Threat model created using STRIDE methodology
4. Security acceptance criteria defined and agreed before sprint/development begins

### 6.2 Secure Coding Standards

1. All code **SHALL** follow the organization's Secure Coding Guidelines, aligned to:
   - OWASP Top 10 (Web Applications)
   - OWASP Mobile Top 10 (Mobile Applications)
   - OWASP API Security Top 10 (APIs)
   - SANS Top 25 Most Dangerous Software Errors
2. Input validation applied to all untrusted data
3. Output encoding applied to prevent XSS in all output contexts
4. Parameterized queries/prepared statements used for all database queries (no SQL injection risk)
5. Authentication uses industry-standard protocols (OAuth 2.0, OpenID Connect, SAML)
6. Cryptography uses approved algorithms only (see Cryptography Policy)
7. Error handling does not expose stack traces or sensitive information to end users

### 6.3 CI/CD Security Pipeline

1. All commits to shared repositories trigger automated SAST scan
2. Pull/merge requests require minimum 2 reviewer approvals (one security-focused for sensitive changes)
3. SCA checks for known CVEs and license issues on each build
4. Critical/High SAST findings create blocking build failures
5. Container images scanned for vulnerabilities before push to registry
6. Infrastructure-as-Code (IaC) scanned using IaC security linter
7. Secrets scanning performed on all commits; detected secrets trigger immediate alert and rotation

### 6.4 Pre-Production Security Testing

1. DAST scan executed against staging environment before every major release
2. Results reviewed by Security Engineer; critical/high must be remediated
3. Manual penetration testing for:
   - All new customer-facing applications (before initial production launch)
   - Major releases adding significant new functionality
   - Minimum annually for all active production applications
4. Pen test scope, rules of engagement, and remediation sign-off documented

### 6.5 Production Deployment

1. Security sign-off required from CISO or delegated Security Engineer before production
2. All changes deployed via approved CI/CD pipeline — manual production deployments prohibited
3. Rollback plan documented and tested before deployment
4. Post-deployment smoke testing includes security validation
5. Production deployment logged with change record in ITSM

---

## 7. Vulnerability Management

| Severity (CVSS) | Remediation SLA |
|----------------|-----------------|
| Critical (9.0–10.0) | 7 days |
| High (7.0–8.9) | 30 days |
| Medium (4.0–6.9) | 90 days |
| Low (0.1–3.9) | Next release cycle |

---

## 8. Compliance Mapping

| Framework | Control References |
|-----------|-------------------|
| **ISO 27001:2013** | A.14.1 Security requirements of information systems; A.14.2 Security in development and support processes; A.14.3 Test data |
| **ISO 27001:2022** | A.8.25 Secure development life cycle; A.8.27 Secure system architecture; A.8.28 Secure coding; A.8.29 Security testing |
| **SOC 2 TSC** | CC8.1 Authorize, design, develop, implement, and test changes to infrastructure, data, software, and procedures |

---

## 9. Related Documents

- Cryptography Policy
- Access Control Policy
- Operations Security Policy
- Risk Management Policy
- Third-Party Management Policy

---

## 10. References

- ISO/IEC 27001:2013, Annex A.14
- ISO/IEC 27001:2022, A.8.25–A.8.29
- ISO/IEC 27002:2022
- OWASP Top 10 (latest version)
- OWASP SAMM (Software Assurance Maturity Model)
- NIST SP 800-218 (Secure Software Development Framework)
- AICPA SOC 2 CC8

---

## 11. Revision History

| Version | Date | Author | Change Description |
|---------|------|--------|--------------------|
| 1.0 | 2026-02-28 | Development Lead | Initial secure development policy |
