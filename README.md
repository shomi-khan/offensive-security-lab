# Offensive Security Knowledge Hub

**বাংলা Offensive Security Knowledge ও Hands-on Learning Repository**

এই repository-র লক্ষ্য Offensive Security-কে শুধু attack command বা tool ব্যবহারের মধ্যে সীমাবদ্ধ না রেখে computer systems, software, networks এবং security failure-এর ভেতরের mechanics শেখানো। প্রতিটি category-তে foundation, technical explanation, practical work, investigation, detection এবং defense বিষয় অনুযায়ী সাজানো হবে।

## Learning Philosophy

> **Attack First, Understand Deeply, Defend Effectively.**

Attack-based topic-এর ক্ষেত্রে safe lab-এ demonstration দিয়ে শুরু করে observation, technical understanding, defense এবং practice-এ এগোনো হবে। তবে নিরাপদ ও অর্থপূর্ণভাবে শুরু করতে প্রয়োজনীয় prerequisite আগে শেখাতে হবে। Non-attack topic-এ category-র স্বাভাবিক learning sequence অনুসরণ করা হবে।

## Knowledge Hub Structure

```text
Knowledge Hub
└── Category
    ├── README.md                 # Category scope and roadmap
    ├── foundations/              # When relevant to the category
    ├── attacks/                  # One folder per attack, only where relevant
    ├── analysis-and-defense/     # Category-specific groups when useful
    └── <chapter>/
        ├── README.md
        └── prerequisites/        # One Markdown file per actual prerequisite
```

Group folders are illustrative, not mandatory. Each category uses a taxonomy that fits its subject. The hierarchy remains **Knowledge Hub → Category → Chapter → Lab/Challenge**.

## Categories & Roadmaps

All 15 category roadmaps are represented below. Each category README is its index and links to planned chapter folders. Chapter files currently define scope and learning goals; full tutorials, prerequisite explanations, and labs will be authored and reviewed incrementally.

| # | Category | Scope | Roadmap |
|---|---|---|---|
| 1 | **Foundations of Computer & Security** | Computing, programming, operating-system, networking, and security fundamentals. | [Open roadmap](./categories/01-foundations-of-computer-and-security/README.md) |
| 2 | **Low-Level Security & Exploitation** | Memory corruption, binary execution, exploitation mechanics, debugging, mitigations, and secure native code. | [Open roadmap](./categories/02-low-level-security-and-exploitation/README.md) |
| 3 | **Operating System Security** | Linux and Windows security architecture, privilege boundaries, isolation, local attack paths, auditing, and hardening. | [Open roadmap](./categories/03-operating-system-security/README.md) |
| 4 | **Networking** | Network fundamentals, protocol behavior, packet analysis, network attacks, monitoring, and defense. | [Open roadmap](./categories/04-networking/README.md) |
| 5 | **Web & API Security** | HTTP, browser security boundaries, web vulnerabilities, API authorization, secure implementation, and testing. | [Open roadmap](./categories/05-web-and-api-security/README.md) |
| 6 | **Identity, Authentication & Application Security** | Identity, credentials, authentication, authorization, sessions, federation, application trust, and related attacks. | [Open roadmap](./categories/06-identity-authentication-and-application-security/README.md) |
| 7 | **Cryptography & Applied Cryptography** | Cryptographic building blocks, protocols, key management, implementation pitfalls, and verification. | [Open roadmap](./categories/07-cryptography-and-applied-cryptography/README.md) |
| 8 | **Reverse Engineering** | Executable formats, static/dynamic analysis, disassembly, debugging, software behavior, and binary inspection. | [Open roadmap](./categories/08-reverse-engineering/README.md) |
| 9 | **Malware Analysis** | Safe malware triage, static/dynamic behavior analysis, indicators, detection, and defensive reporting. | [Open roadmap](./categories/09-malware-analysis/README.md) |
| 10 | **Cloud Security** | Cloud identity, infrastructure, workload, storage, network, control-plane security, monitoring, and misconfiguration analysis. | [Open roadmap](./categories/10-cloud-security/README.md) |
| 11 | **Container & Kubernetes Security** | Container isolation, image/build security, Kubernetes architecture, workload controls, runtime threats, and defense. | [Open roadmap](./categories/11-container-and-kubernetes-security/README.md) |
| 12 | **Wireless & Radio Network Security** | RF fundamentals, Wi-Fi/Bluetooth protocols, wireless assessment, traffic analysis, and defensive monitoring. | [Open roadmap](./categories/12-wireless-and-radio-network-security/README.md) |
| 13 | **Mobile & IoT Security** | Mobile platforms, embedded devices, firmware, device communication, and IoT defense. | [Open roadmap](./categories/13-mobile-and-iot-security/README.md) |
| 14 | **Detection, Incident Response & Digital Forensics** | Security telemetry, detection engineering, alert triage, incident handling, evidence preservation, and forensic analysis. | [Open roadmap](./categories/14-detection-incident-response-and-digital-forensics/README.md) |
| 15 | **Security Engineering & Secure Design** | Threat modeling, secure architecture/coding, software supply chain, security testing, and continuous verification. | [Open roadmap](./categories/15-security-engineering-and-secure-design/README.md) |

## Chapter & Content Standards

- [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md) defines repository-wide chapter structure, per-chapter prerequisite files, attack-folder organization, and lab expectations.
- [Agent Content Review Guide](AGENT_CONTENT_REVIEW.md) defines the mandatory chapter-by-chapter review process, including writing quality, terminology, Mermaid correctness, and beginner comprehension.

## Learning Order

Category roadmaps are learning guides, not rigid prerequisite chains. Every chapter must distinguish **Must know before starting**, **Needed for a specific section**, and **Optional background**. A learner may enter a later chapter once its actual prerequisites are met.

## Safety & Responsible Learning

- Practice only on systems you own, purpose-built isolated labs, or systems for which you have explicit authorization.
- Keep malware and exploit demonstrations inside controlled, disposable environments.
- Every lab must state scope, prerequisites, setup, expected observations, cleanup, and defensive learning outcome.
- Do not use this repository to access, disrupt, or collect data from third-party systems without authorization.

## Development Roadmap

1. Establish and validate the category and chapter map.
2. Develop **Low-Level Security & Exploitation** first, including its shared foundations and separate attack chapters.
3. Complete one chapter at a time: prerequisites, explanation, diagrams, hands-on work, defense, and review.
4. Validate learning flow and cross-category dependencies before expanding to the next category.

This repository currently contains the learning architecture and chapter plans, not completed content for all categories.
