# Container & Kubernetes Security

Container isolation, image/build security, Kubernetes architecture, workload controls, runtime threats, and defense.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Container Runtime Fundamentals](./foundations/container-runtime-fundamentals/README.md) - Images, layers, namespaces, cgroups, and container lifecycle.
2. [Container Image & Build Security](./foundations/container-image-and-build-security/README.md) - Dockerfiles, base images, provenance, scanning, and reproducible builds.
3. [Kubernetes Architecture](./foundations/kubernetes-architecture/README.md) - API server, etcd, scheduler, controllers, nodes, and control-plane trust.
4. [Kubernetes Identity & RBAC](./foundations/kubernetes-identity-and-rbac/README.md) - Service accounts, roles, bindings, and least-privilege access.
5. [Pod Security & Workload Isolation](./foundations/pod-security-and-workload-isolation/README.md) - Security contexts, capabilities, admission, and workload boundaries.
6. [Kubernetes Networking](./foundations/kubernetes-networking/README.md) - Services, ingress, CNI, network policies, and traffic paths.

### Attacks

1. [Container Breakout](./attacks/container-breakout/README.md) - Understand isolation failures in a disposable local lab.
2. [Kubernetes RBAC Abuse](./attacks/kubernetes-rbac-abuse/README.md) - Investigate excessive permissions and privilege paths.
3. [Exposed Kubernetes API](./attacks/exposed-kubernetes-api/README.md) - Study control-plane exposure and authentication/authorization defenses.

### Defense

1. [Kubernetes Hardening](./defense/kubernetes-hardening/README.md) - Apply secure baselines, admission controls, and network segmentation.
2. [Cluster Audit & Incident Response](./defense/cluster-audit-and-incident-response/README.md) - Use audit events and runtime telemetry to investigate incidents.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
