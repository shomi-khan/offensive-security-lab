# Security Engineering & Secure Design

Threat modeling, secure architecture/coding, software supply chain, security testing, and continuous verification.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Security Requirements & Risk](./foundations/security-requirements-and-risk/README.md) - Assets, trust boundaries, risk analysis, and measurable requirements.
2. [Threat Modeling](./foundations/threat-modeling/README.md) - Identify assets, entry points, threats, mitigations, and residual risk.
3. [Secure Architecture Principles](./foundations/secure-architecture-principles/README.md) - Least privilege, fail-safe defaults, isolation, and defense in depth.
4. [Secure Coding Principles](./foundations/secure-coding-principles/README.md) - Input handling, memory safety, error handling, and safe API use.
5. [Secure Code Review](./foundations/secure-code-review/README.md) - Review data flows, trust boundaries, authorization, and risky patterns.
6. [Software Supply-Chain Fundamentals](./foundations/software-supply-chain-fundamentals/README.md) - Dependencies, build systems, provenance, signing, and artifact integrity.

### Engineering Practices

1. [Secrets & Configuration Security](./engineering-practices/secrets-and-configuration-security/README.md) - Prevent secret leakage and manage configuration safely.
2. [Dependency & Vulnerability Management](./engineering-practices/dependency-and-vulnerability-management/README.md) - Inventory, prioritize, patch, and verify third-party risk.
3. [Security Testing Strategy](./engineering-practices/security-testing-strategy/README.md) - SAST, DAST, SCA, fuzzing, and test coverage trade-offs.
4. [Secure CI/CD Pipelines](./engineering-practices/secure-cicd-pipelines/README.md) - Protect runners, credentials, artifacts, and deployment gates.

### Practice

1. [Secure Design Case Studies](./practice/secure-design-case-studies/README.md) - Apply threat modeling and design review to realistic systems.
2. [Security Control Validation](./practice/security-control-validation/README.md) - Test whether intended controls prevent or detect failures.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
