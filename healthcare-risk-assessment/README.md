# Healthcare Cybersecurity Risk Assessment

## Executive summary
Fictional Northstar Family Clinic is a small outpatient practice with 18 staff, one location, cloud-hosted EHR, managed email, reception workstations, a local network and outsourced IT. For the exercise, assume the practice is a HIPAA covered entity. All asset descriptions and control gaps are assumptions, not findings from any real organization.

The tabletop risk register identifies 10 risks: two critical, six high and two medium. Remote account takeover and ransomware recovery are the first priorities. The assessment maps proposed controls to administrative, physical and technical safeguard categories. It does not certify compliance.

## Scope and data flow
Patient registration → reception workstation → cloud EHR → clinician workstation → billing service. EHR exports may reach local storage; backups and managed service vendors support the environment. Identity, endpoint, email, physical access, third-party access and recovery are in scope. No patient information or external systems were accessed.

## Asset inventory
| Asset | Data / purpose | CIA considerations |
|---|---|---|
| Cloud EHR | Fictional clinical and registration records | Confidentiality, integrity, availability |
| Reception / clinician PCs | Access to records | Confidentiality, integrity |
| Email | Operational communication | Confidentiality, integrity |
| Backup service | Recovery copies | Availability, integrity, confidentiality |
| Vendor portal | Support and billing | Confidentiality, integrity |
| Network closet | Connectivity equipment | Availability, integrity |

## Method
Likelihood and impact are scored 1–5 using qualitative estimates, multiplied for a score of 1–25. Likelihood: 1 rare, 2 unlikely, 3 possible, 4 likely, 5 very likely. Impact: 1 negligible, 2 minor, 3 moderate, 4 major, 5 severe (e.g., major care disruption or exposure of ePHI). Priority bands: 1–4 low, 5–12 medium, 13–19 high, 20–25 critical. Residual scores are projections contingent on implementation and verification, not observed outcomes.

See `risk-register.csv` for ownership, scores and controls. Run `python validate.py` to verify calculations and obtain a summary.

## Remediation plan
| Deadline from kickoff | Action | Verification evidence |
|---|---|---|
| 0–30 days | R01 MFA; R03 backup restore; R02 screen locks | MFA coverage report, successful restore record, lock policy test |
| 31–60 days | R04 unique identities and audits; R05 awareness; R06 exports; R09 patching | Access review, training records, encryption checks, patch inventory |
| 61–90 days | R07 vendor review; R08 physical controls; R10 incident tabletop | Contract review, access log, tabletop after-action report |

Risk owners report progress to the security officer monthly. Reassess after major system changes, incidents and on a defined recurring cadence. Escalate unresolved high or critical risks to leadership; document any acceptance with owner, rationale and review date.

## HIPAA safeguard mapping (illustrative)
- Administrative: risk analysis and management, 45 CFR 164.308(a)(1); contingency planning, 164.308(a)(7); security awareness and incident procedures, 164.308(a)(5) and (6).
- Physical: facility access, workstation use and workstation security, 164.310(a)–(c).
- Technical: access control, audit controls, integrity, authentication and transmission security, 164.312(a)–(e).
- Vendor review: identify business associates and assess applicable contractual obligations under 164.308(b) and 164.314(a).

Specific implementation choices such as MFA and encryption controls are proposed risk treatments; the table is not an exhaustive legal requirements checklist. Verify applicable rule text and current requirements for real engagements.

## Sources
- [HHS Guidance on Risk Analysis](https://www.hhs.gov/hipaa/for-professionals/security/guidance/guidance-risk-analysis/index.html)
- [HHS Summary of the HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html)

## Limitations
No interviews, configuration inspections, vulnerability scans, patient records, actual vendors or audit evidence. A real assessment must validate scope, threats, current controls, legal applicability and residual risks with stakeholders.
