# Operating System Security

Linux and Windows security architecture, privilege boundaries, isolation, local attack paths, auditing, and hardening.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [OS Security Architecture](./foundations/os-security-architecture/README.md) - Kernel boundaries, object models, and trust boundaries.
2. [Users, Groups & Privileges](./foundations/users-groups-and-privileges/README.md) - Identity contexts, privilege models, elevation, and least privilege.
3. [Process & Service Security](./foundations/process-and-service-security/README.md) - Process tokens, services, daemons, permissions, and execution context.
4. [Filesystem & Registry Security](./foundations/filesystem-and-registry-security/README.md) - Sensitive paths, ACLs, registry permissions, and persistence-relevant locations.
5. [Linux Security Mechanisms](./foundations/linux-security-mechanisms/README.md) - Capabilities, namespaces, seccomp, LSM, and Linux access controls.
6. [Windows Security Mechanisms](./foundations/windows-security-mechanisms/README.md) - Access tokens, ACLs, integrity levels, UAC, and security descriptors.

### Attacks

1. [Linux Local Privilege Escalation](./attacks/linux-local-privilege-escalation/README.md) - Investigate local privilege-boundary failures in a controlled lab.
2. [Windows Local Privilege Escalation](./attacks/windows-local-privilege-escalation/README.md) - Understand misconfigurations and vulnerable components that enable elevation.
3. [Service Permission Abuse](./attacks/service-permission-abuse/README.md) - Study insecure service configuration and excessive permissions.

### Defense

1. [OS Hardening](./defense/os-hardening/README.md) - Baselines, patching, attack-surface reduction, and secure defaults.
2. [Host Auditing & Logging](./defense/host-auditing-and-logging/README.md) - Audit policies, system logs, process events, and integrity monitoring.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
