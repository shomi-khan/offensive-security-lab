# Cloud Security

Cloud identity, infrastructure, workload, storage, network, control-plane security, monitoring, and misconfiguration analysis.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Cloud Shared Responsibility](./foundations/cloud-shared-responsibility/README.md) - Provider/customer boundaries, service models, and security ownership.
2. [Cloud IAM & Federation](./foundations/cloud-iam-and-federation/README.md) - Principals, roles, policies, trust relationships, and least privilege.
3. [Cloud Networking](./foundations/cloud-networking/README.md) - Virtual networks, routing, security groups, private endpoints, and exposure.
4. [Cloud Storage Security](./foundations/cloud-storage-security/README.md) - Object storage, encryption, access policies, and data exposure.
5. [Cloud Compute & Metadata Services](./foundations/cloud-compute-and-metadata/README.md) - VM identity, metadata services, workload identity, and instance boundaries.
6. [Cloud Logging & Audit](./foundations/cloud-logging-and-audit/README.md) - Control-plane events, audit trails, and monitoring foundations.

### Attacks

1. [Public Cloud Storage Exposure](./attacks/public-cloud-storage-exposure/README.md) - Investigate unintended public access and validate access boundaries.
2. [Cloud IAM Privilege Escalation](./attacks/cloud-iam-privilege-escalation/README.md) - Understand risky permissions, role chaining, and policy analysis.
3. [Cloud Metadata Credential Exposure](./attacks/cloud-metadata-credential-exposure/README.md) - Study workload metadata trust boundaries and mitigations.

### Defense

1. [Cloud Security Posture Management](./defense/cloud-security-posture-management/README.md) - Inventory, baselines, drift, and remediation priorities.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
