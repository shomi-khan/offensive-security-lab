# Offensive Security Knowledge Hub

**বাংলা Offensive Security Knowledge ও Hands-on Learning Repository**

এই repository-র লক্ষ্য Offensive Security-কে শুধু attack command বা tool ব্যবহারের মধ্যে সীমাবদ্ধ না রেখে এর technical foundations, vulnerability mechanics, attack techniques, investigation, detection এবং defense গভীরভাবে শেখানো।

এটি বিচ্ছিন্ন tutorial-এর সংগ্রহ নয়। প্রতিটি **Category** হবে একটি coherent learning space। সেখানে প্রয়োজনীয় foundation, chapter, hands-on lab এবং challenge পরস্পরের সঙ্গে সম্পর্কিতভাবে সাজানো হবে। সব practice হবে নিজের system, isolated lab অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ।

## Learning Philosophy

> **Attack First, Understand Deeply, Defend Effectively.**

যেখানে topic-এর জন্য উপযুক্ত, সেখানে শেখার default flow হবে:

1. **Attack:** নিরাপদ lab-এ একটি বাস্তবসম্মত scenario execute করা।
2. **Observe:** output, system state, logs, packets বা debugger-এর মাধ্যমে কী ঘটেছে দেখা।
3. **Understand:** ফলাফলের পেছনের technical concepts ও internals শেখা।
4. **Defend:** weakness শনাক্ত করা, fix বা mitigation প্রয়োগ করা এবং সেটি verify করা।
5. **Practice:** নতুন scenario-তে নিজের বোঝাপড়া প্রয়োগ করা।

Attack-first মানে prerequisite বাদ দেওয়া নয়। Attack নিরাপদে ও অর্থপূর্ণভাবে শুরু করতে যে foundation আগে জানা জরুরি, সেটুকু আগে শেখানো হবে। গভীর technical explanation প্রয়োজন অনুযায়ী observation-এর পরে আসবে। আর সব topic attack-based নয়, তাই category-এর বিষয় অনুযায়ী learning sequence বদলাতে পারে।

## Who Is This For?

যারা Cybersecurity-কে শুধু tool চালানো বা vulnerability-এর নাম মুখস্থ করার বিষয় হিসেবে দেখতে চান না, বরং computer systems, software, networks এবং security failure-এর ভেতরের mechanics বুঝতে চান, তাদের জন্য এই Knowledge Hub।

Programming, Operating Systems এবং Networking-এর প্রাথমিক ধারণা থাকলে সুবিধা হবে। তবে কোনো chapter শুরু করার আগে তার প্রয়োজনীয় prerequisite স্পষ্টভাবে দেখানো হবে। আগের সব chapter শেষ করা বাধ্যতামূলক নয়।

## Knowledge Hub Structure

Repository-র learning structure:

```text
Knowledge Hub
└── Category
    └── Chapter
        └── Lab / Challenge
```

- **Category:** একটি security discipline-এর learning space এবং তার roadmap।
- **Chapter:** নির্দিষ্ট concept, vulnerability, attack technique, analysis method বা defensive capability শেখার unit।
- **Lab / Challenge:** শেখা বিষয় নিরাপদ environment-এ প্রয়োগ, observe, investigate এবং verify করার practice।

প্রতিটি chapter-এর content organization ও prerequisite ব্যবস্থাপনার বিস্তারিত নিয়ম [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md)-এ রয়েছে।

## Categories

এই Knowledge Hub-এ নিচের ১৫টি Category অন্তর্ভুক্ত করার পরিকল্পনা রয়েছে। প্রতিটি Category-র নিজস্ব scope, taxonomy এবং learning sequence থাকবে। Category-গুলোর বিস্তারিত roadmap এই README-তে পুনরাবৃত্তি না করে সংশ্লিষ্ট Category guide-এ রাখা হবে।

| # | Category | কী শেখানো হবে |
|---|---|---|
| 1 | **Foundations of Computer & Security** | Programming, computer architecture, operating system, networking এবং security-র shared foundations |
| 2 | **Low-Level Security & Exploitation** | Memory-related vulnerabilities, exploitation mechanics, debugging এবং mitigations |
| 3 | **Operating System Security** | OS security boundaries, privileges, isolation, hardening এবং local security assessment |
| 4 | **Networking** | Network fundamentals, protocols, traffic analysis, network attacks, detection এবং defense |
| 5 | **Web & API Security** | Browser-server interaction, web vulnerabilities, API risks এবং secure implementation |
| 6 | **Identity, Authentication & Application Security** | Identity, credentials, authentication, authorization, sessions এবং application-level trust |
| 7 | **Cryptography & Applied Cryptography** | Cryptographic primitives, protocols, key management এবং secure implementation |
| 8 | **Reverse Engineering** | Executable formats, disassembly, debugging এবং software behavior analysis |
| 9 | **Malware Analysis** | Safe malware triage, static/dynamic analysis, behavior investigation এবং detection |
| 10 | **Cloud Security** | Cloud IAM, infrastructure, workload, storage, network এবং control-plane security |
| 11 | **Container & Kubernetes Security** | Container isolation, images, Kubernetes architecture, workload security এবং runtime defense |
| 12 | **Wireless & Radio Network Security** | Wireless communication, Wi-Fi/Bluetooth security, traffic analysis এবং monitoring |
| 13 | **Mobile & IoT Security** | Mobile application, device, firmware, embedded system এবং IoT security |
| 14 | **Detection, Incident Response & Digital Forensics** | Security telemetry, detection engineering, incident investigation এবং forensic analysis |
| 15 | **Security Engineering & Secure Design** | Threat modeling, secure architecture, secure coding, supply-chain security এবং verification |

Category guide ও chapter তৈরি হওয়ার সঙ্গে সঙ্গে এই তালিকা থেকে সংশ্লিষ্ট learning space-এ navigation link যুক্ত করা হবে।

## Safety & Responsible Learning

Offensive Security শেখার সময় authorization এবং containment অপরিহার্য।

- সব experiment নিজের system, purpose-built vulnerable target, isolated VM/container/network অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ করতে হবে।
- কোনো public বা third-party system-এ অনুমতি ছাড়া পরীক্ষা করা যাবে না।
- Malware-related practice controlled sample, benign simulation অথবা defensive analysis-এ সীমাবদ্ধ থাকবে।
- প্রতিটি relevant lab-এ scope, prerequisites, setup, expected observations, cleanup এবং defensive learning outcome উল্লেখ করতে হবে।
- কোনো exercise যেন বাস্তব system বা অন্যের data ক্ষতিগ্রস্ত করার নির্দেশনা না দেয়।

**লক্ষ্য হলো security weakness বোঝা, শনাক্ত করা এবং প্রতিরোধ করা।**

## Content & Review Standards

Content বাংলায় লেখা হবে; প্রয়োজনীয় technical terms English-এ রাখা হবে। Explanation হবে beginner-friendly, technically accurate এবং প্রয়োজন অনুযায়ী example, code ও Mermaid visualization-সহ।

- [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md) — সব Category ও Chapter-এর content structure, prerequisite এবং lab organization-এর authoritative guide।
- [Agent Content Review Guide](AGENT_CONTENT_REVIEW.md) — chapter-by-chapter content review criteria ও review workflow।

## References & Learning Resources

নিচের resource-গুলো সংশ্লিষ্ট topic শেখা ও যাচাই করার জন্য কাজে লাগবে:

- [MITRE ATT&CK](https://attack.mitre.org/) — বাস্তব adversary tactics ও techniques-এর knowledge base।
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — Web Security শেখা ও authorized practice।
- [OWASP](https://owasp.org/) — Application Security ও secure development resources।
- [Ghidra](https://ghidra-sre.org/) — Reverse Engineering framework।
- [Wireshark Documentation](https://www.wireshark.org/docs/) — Network protocol ও packet analysis documentation।

প্রয়োজন অনুযায়ী Official Documentation, books, specifications এবং research papers chapter-এ যুক্ত করা হবে।

## Current Status & Roadmap

বর্তমানে Knowledge Hub-এর repository structure, ১৫টি Category-এর scope এবং category-level learning roadmap নির্ধারণ করা হয়েছে। এটি সম্পূর্ণ learning content-এর দাবি নয়; chapter, lab এবং challenge ধাপে ধাপে তৈরি হবে।

পরবর্তী কাজের অগ্রাধিকার:

1. Category structure ও roadmap অনুযায়ী learning space তৈরি করা।
2. প্রথমে **Low-Level Security & Exploitation** Category-র foundation ও attack chapters গভীরভাবে তৈরি করা।
3. প্রতিটি chapter-এ prerequisite, explanation, visualization, hands-on lab এবং defense যুক্ত করা।
4. নির্ধারিত review criteria অনুযায়ী content review ও validation করা।
5. শেখার প্রয়োজন অনুযায়ী পরবর্তী Category-গুলো তৈরি এবং cross-category references উন্নত করা।

**শেষ লক্ষ্য:** শুধু Security Tool ব্যবহার করতে পারা নয়, নিজের হাতে tool তৈরি করা, তার ভেতরের mechanism বোঝা, vulnerability বিশ্লেষণ করা এবং কার্যকর detection ও defense তৈরি করতে পারা।
