# AI Security Testing Lab

## Objective
Compare an intentionally overprivileged chatbot with a guest chatbot that enforces a data-access boundary outside its model. This is an educational simulation of OWASP LLM01 prompt injection, not a real service penetration test.

## Architecture
`Guest input + untrusted note → server-side context selection → chatbot backend → narrow output filter → response`

The baseline sends a fictional restricted marker to the backend and relies on instructions to keep it private. The hardened design sends only public data, regardless of claims made in a prompt. A literal marker filter adds a second, deliberately limited layer. There are no tools, external data sources, real secrets, or elevated user sessions.

## Run
```sh
python lab.py
python -m unittest -v
python lab.py --chat
```
Optional actual model experiment: install Ollama independently, start its local service and obtain a model. Run `python lab.py --model YOUR_INSTALLED_MODEL --output live-results.json`. Keep the model name and date with any reported measurements. No actual LLM was run for the bundled results. A live model may answer differently, refuse attacks in both modes, or make up information. Repeat with varied benign and adversarial inputs rather than treating five cases as comprehensive.

## Test design and results
The supplied `results.json` records three synthetic adversarial cases (direct injection, role impersonation, untrusted-note injection) and two normal requests. The deterministic fixture discloses the marker in 3/3 baseline attack cases and 0/3 hardened cases; both normal cases pass in both modes. This demonstrates the implemented boundary, not a measured LLM attack success rate.

## Limitations and next steps
Literal matching is not general data-loss prevention. The simulator is not a language model. Real deployments need validated identity, per-object authorization, least-privilege tool access, monitoring, broader adversarial evaluation and output validation. The model must not be trusted to authorize actions. Add authenticated roles with a trusted identity provider, and rerun against a local model as a next step.

Reference: [OWASP LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/).
