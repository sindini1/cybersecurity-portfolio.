# Automated Security Log Analyzer

## Objective
Detect suspicious authentication patterns from normalized CSV logs. The tool is a small offline SOC triage exercise, not a SIEM replacement.

## Run
```sh
python analyzer.py sample.csv --output report.json
python -m unittest -v
```
Input fields: `timestamp` (ISO 8601 with timezone), `username`, `source_ip`, `result` (`success` or `failure`). The sample contains fictional users and documentation-only IP addresses. Malformed rows are reported separately. Events are normalized to UTC and sorted before evaluation.

## Detection rules
| Rule | Default logic | Triage |
|---|---|---|
| repeated_failures | Five failures for same user and IP within 10 minutes | Check legitimate login errors and source reputation |
| possible_password_spray | Five distinct failed usernames from one IP within 10 minutes | Review affected identities and shared gateway context |
| success_after_failures | Successful login following at least five failures for same user and IP within 10 minutes | Review MFA, session activity and user confirmation |

Threshold and window can be changed with `--threshold` and `--minutes`. Rule alerts occur on threshold crossing; the success rule clears its user/IP failure sequence. A password spray alert is not proof of an attack.

## Sample findings
`report.json` contains 14 valid events, one rejected malformed row and three alerts (one per rule). The high-priority alert is a successful login after repeated failures. An analyst should verify activity before containment, preserve relevant evidence and follow the organization's incident process.

## Limitations
Batch processing loads the dataset into memory. No log ingestion pipeline, Windows Event Log parser, geolocation, deduplication, identity context or distributed attack correlation. Shared IPs and repeated typos can cause false positives; slow attacks or rotating source IPs can evade these rules. Test threshold changes with realistic authorized logs before operational use.

## Next steps
Add streaming ingestion, automated CI, unit tests for IPv6 and offset timestamps, and event adapters for Windows authentication logs. Do not publish real authentication logs or personal data.
