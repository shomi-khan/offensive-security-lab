# Detection, Incident Response & Digital Forensics

Security telemetry, detection engineering, alert triage, incident handling, evidence preservation, and forensic analysis.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Security Logging & Telemetry](./foundations/security-logging-and-telemetry/README.md) - Event sources, schemas, time, context, and collection quality.
2. [Endpoint & Network Telemetry](./foundations/endpoint-and-network-telemetry/README.md) - Process, authentication, DNS, flow, and packet evidence.
3. [Incident Response Lifecycle](./foundations/incident-response-lifecycle/README.md) - Preparation, identification, containment, eradication, recovery, and lessons learned.
4. [Digital Evidence & Chain of Custody](./foundations/digital-evidence-and-chain-of-custody/README.md) - Integrity, acquisition, documentation, and evidence handling.
5. [Forensic Timelines](./foundations/forensic-timelines/README.md) - Normalize timestamps, correlate events, and reconstruct activity.

### Detection Engineering

1. [Detection Logic & Hypothesis](./detection-engineering/detection-logic-and-hypothesis/README.md) - Translate threat behavior into testable detection hypotheses.
2. [Sigma & Rule Authoring](./detection-engineering/sigma-and-rule-authoring/README.md) - Write portable rules, tune logic, and validate data requirements.
3. [Alert Triage & Investigation](./detection-engineering/alert-triage-and-investigation/README.md) - Assess fidelity, gather context, and scope potential incidents.
4. [Threat Hunting](./detection-engineering/threat-hunting/README.md) - Develop hypotheses and search telemetry for unknown activity.

### Forensics And Response

1. [Disk Forensics](./forensics-and-response/disk-forensics/README.md) - Acquire and examine filesystem artifacts and deleted-data context.
2. [Memory Forensics](./forensics-and-response/memory-forensics/README.md) - Analyze volatile state, processes, modules, and memory artifacts.
3. [Network Forensics](./forensics-and-response/network-forensics/README.md) - Reconstruct sessions and suspicious communication from captures.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
