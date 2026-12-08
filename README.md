# Cybersecurity Portfolio Labs

Three independent, educational projects covering AI application security, healthcare governance and risk, and security operations. All data are fictional. No employer systems or patient records were accessed.

| Project | Skills | Reproduce |
|---|---|---|
| [AI security lab](ai-security-lab/) | Trust boundaries, prompt injection, regression testing | `cd ai-security-lab && python lab.py && python -m unittest -v` |
| [Healthcare risk assessment](healthcare-risk-assessment/) | Asset inventory, risk scoring, HIPAA safeguard mapping | `cd healthcare-risk-assessment && python validate.py` |
| [Security log analyzer](security-log-analyzer/) | Python, authentication telemetry, detection logic | `cd security-log-analyzer && python analyzer.py sample.csv --output report.json && python -m unittest -v` |

Python 3.10+; standard library only for the default runs. The AI lab uses a deterministic chatbot simulator by default; optional live local model testing requires Ollama and an installed model. Simulated results must not be represented as live model measurements. The healthcare assessment is a tabletop exercise, not a compliance audit.

Review each project's code and reproduce its results before discussing it in an interview. These are starter implementations intended for hands-on extension.
