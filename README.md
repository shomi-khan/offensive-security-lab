# Offensive Security Knowledge Hub

**বাংলা Offensive Security Knowledge ও Hands-on Learning Repository**

এই repository-র লক্ষ্য offensive security-কে বিচ্ছিন্ন attack command বা tool-এর তালিকা হিসেবে নয়, বরং একটি পূর্ণাঙ্গ knowledge discipline হিসেবে শেখানো। এখানে computer ও system foundations, vulnerability mechanics, attack techniques, hands-on exploitation, investigation, detection এবং defense একসঙ্গে শেখানো হবে, সবসময় নিরাপদ ও অনুমোদিত lab-এর মধ্যে।

এখানে প্রতিটি domain হবে একটি স্বয়ংসম্পূর্ণ learning space। প্রতিটি domain-এর chapter-গুলো repository-wide content standard অনুসরণ করবে, তবে domain-এর নিজস্ব বিষয় ও taxonomy অনুযায়ী organize হবে। প্রয়োজনীয় prerequisite, theory, code, visualization এবং lab সংশ্লিষ্ট learning space-এই পাওয়া যাবে।

> **শেখার নীতি: Attack First, Understand Deeply, Defend Effectively.** প্রথমে একটি বাস্তবসম্মত attack scenario নিরাপদ lab-এ execute করে ফলাফল দেখা হবে। তারপর কৌতূহল থেকে attack-এর mechanics, প্রয়োজনীয় technical background ও internals শেখা হবে। সবশেষে detection, mitigation এবং defense অনুশীলন করা হবে।

---


## Learning Philosophy: Attack First, Understand Deeply, Defend Effectively

এই repository-তে শেখার default order হবে **Attack → Observation → Understanding → Defense**। শুরুতেই দীর্ঘ theoretical chapter পড়তে হবে না। প্রথমে ছোট একটি বাস্তবসম্মত scenario-তে attack execute করে ফলাফল দেখা হবে; এরপর সেই ফলাফলের পেছনের mechanism ও theory গভীরভাবে শেখা হবে।

প্রতিটি topic বা learning unit-এ যথাসম্ভব এই flow অনুসরণ করা হবে:

1. **Attack Scenario:** কী পরীক্ষা করা হবে, target কী এবং lab-এর scope কী, তা বোঝানো।
2. **Minimum Prerequisites:** attack শুরু করতে একান্ত প্রয়োজনীয় command, setup বা ধারণা সংক্ষেপে দেওয়া। প্রয়োজনীয় background-এর অভাবে যেন learner শুরুতেই আটকে না যায়।
3. **Hands-on Attack:** intentionally vulnerable program, benign sample বা isolated lab target-এ attack execute করা।
4. **Observe & Investigate:** output, crash, state change, logs, packets বা debugger-এর observation নথিবদ্ধ করা।
5. **Understand the Internals:** attack কেন এবং কীভাবে কাজ করেছে, তার পেছনের programming, OS, memory, CPU, protocol বা application mechanics শেখা।
6. **Explore the Technique:** attack-এর সীমা, variant, prerequisites এবং exploitability বোঝা; প্রয়োজন অনুযায়ী controlled lab-এ আরও পরীক্ষা করা।
7. **Detection & Defense:** attack শনাক্ত করা, root cause ঠিক করা, mitigation প্রয়োগ এবং fix verify করা।
8. **Challenge:** সামান্য পরিবর্তিত scenario-তে স্বাধীনভাবে analysis ও defense প্রয়োগ করা।

**গুরুত্বপূর্ণ:** Attack-first মানে background বাদ দেওয়া নয়। Attack শুরু করার জন্য যতটুকু prerequisite অপরিহার্য, সেটুকু আগে দেওয়া হবে; গভীর background attack-এর ফলাফল দেখার পর শেখানো হবে। কোনো topic-এর dependency যদি attack execute করতে বাধা দেয়, প্রয়োজনীয় foundation আগে শেখানো হবে।

সব lab কেবল নিজের system, purpose-built vulnerable target, isolated VM/container/network অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ চালানো হবে। বাস্তব third-party target-এ অননুমোদিত পরীক্ষা এই learning path-এর অংশ নয়।

## Repository-wide Content Organization

এই section-এর নিয়ম repository-র **সব domain, chapter ও learning unit-এর জন্য প্রযোজ্য**। কোনো একটি domain-এর নিজস্ব folder বা teaching sequence এই global standard-কে replace করবে না; বরং প্রয়োজন অনুযায়ী এর সঙ্গে মানিয়ে চলবে।

### 1. Repository → Domain → Chapter → Lab

- **Repository:** Offensive Security Knowledge Hub-এর overall map, learning philosophy, safety policy এবং সব domain-এর roadmap।
- **Domain:** একটি নির্দিষ্ট security discipline-এর স্বয়ংসম্পূর্ণ learning space। প্রতিটি domain-এর README হবে index/map, যেখানে scope, prerequisites, roadmap এবং chapter links থাকবে।
- **Chapter:** একটি নির্দিষ্ট concept, vulnerability, attack technique, analysis method বা defensive capability শেখানোর পূর্ণাঙ্গ learning unit। Chapter folder/file-এর নাম হবে topic-এর পরিচিত নাম অনুযায়ী।
- **Lab / Challenge:** chapter-এর শেখা বিষয় নিরাপদ ও অনুমোদিত environment-এ প্রয়োগ, observe, investigate এবং validate করার অনুশীলন।

### 2. প্রত্যেক Chapter-এর Content Standard

সব chapter-এ একই section-এর নাম বা একই ক্রম জোর করে ব্যবহার করা হবে না। Topic-এর ধরন অনুযায়ী sequence বদলাতে পারে, তবে প্রয়োজনীয় বিষয়গুলো যেন বাদ না পড়ে:

1. **Overview & Learning Goals:** বিষয়টি কী, কেন গুরুত্বপূর্ণ এবং chapter শেষে learner কী বুঝতে বা করতে পারবে।
2. **Prerequisites:** কোন জ্ঞান আগে জানা জরুরি, কোনটি chapter-এর মধ্যেই শেখানো হবে, এবং কোন shared foundation কাজে লাগবে।
3. **Context & Motivation:** বাস্তব system-এ বিষয়টি কোথায় দেখা যায়, কেন security concern তৈরি করে এবং সম্ভাব্য impact কী।
4. **Core Explanation & Internals:** concept, execution flow, underlying mechanism, relevant code/protocol/system behavior এবং প্রয়োজনীয় technical background।
5. **Hands-on Practice:** attack, analysis, debugging বা defensive exercise। Topic অনুযায়ী প্রথমেই safe hands-on scenario দেওয়া যেতে পারে, যাতে learner ফলাফল observe করে পরের explanation-এর সঙ্গে মিলিয়ে বুঝতে পারে।
6. **Observation & Investigation:** expected output, logs, traces, debugger/packet observations এবং ফলাফল কীভাবে interpret করতে হবে।
7. **Detection & Defense:** weakness বা malicious behavior শনাক্ত করা, mitigation/remediation, secure implementation এবং fix verify করার পদ্ধতি।
8. **Labs & Challenges:** guided exercise থেকে independent challenge; প্রতিটি lab-এ scope, setup, expected result, cleanup এবং safety boundary স্পষ্ট থাকবে।
9. **References & Further Learning:** গুরুত্বপূর্ণ claim, specification, documentation এবং নির্ভরযোগ্য external references।

যে section কোনো chapter-এর জন্য প্রাসঙ্গিক নয়, সেটি অকারণে যোগ করার দরকার নেই। আবার কোনো topic বুঝতে প্রয়োজনীয় ব্যাখ্যা শুধু link দিয়ে এড়িয়ে যাওয়া যাবে না। Shared foundation link করা যাবে, তবে chapter-এর নিজস্ব context ও প্রয়োজনীয় explanation chapter-এর মধ্যেই থাকতে হবে।

### 3. Learning Order ও Prerequisite Management

- Roadmap সহজ থেকে কঠিন এবং concept dependency অনুযায়ী সাজাতে হবে, যেখানে তা অর্থবহ।
- Difficulty level হবে learning guidance, absolute ranking নয়।
- প্রতিটি chapter-এ **Must know first**, **Learn here**, এবং **Related foundations / next steps** আলাদা করে চিহ্নিত করতে হবে।
- Roadmap-এর আগের সব chapter শেষ করাই পরের chapter-এর prerequisite, এমন rigid chain তৈরি করা যাবে না।
- কোনো learner নির্দিষ্ট chapter শিখতে চাইলে তার প্রকৃত prerequisite পূরণ করেই সেখানে যেতে পারবে।
- Shared concepts-এর জন্য domain-এর উপযুক্ত `foundations/` বা common learning section রাখা হবে; একই লেখা বারবার duplicate করা হবে না।

### 4. Folder & Document Organization

প্রতিটি domain তার বিষয়বস্তুর স্বাভাবিক taxonomy অনুযায়ী chapter organize করবে। যেমন attack-centric domain-এ attack name অনুযায়ী folder, protocol-centric domain-এ protocol/topic অনুযায়ী folder, আর analysis-centric domain-এ analysis technique বা workflow অনুযায়ী folder হতে পারে।

একটি domain-এর README হবে navigation map; chapter-এর README হবে chapter entry point; বিস্তারিত explanation থাকবে প্রয়োজন অনুযায়ী আলাদা document-এ। ছোট README-তে বড় topic গুঁজে দেওয়া যাবে না।

### 5. Safety & Reproducibility

সব offensive exercise কেবল নিজের system, purpose-built vulnerable target, isolated VM/container/network অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ চালানো হবে। প্রতিটি lab-এ scope, prerequisites, setup, expected observations, cleanup এবং defensive learning outcome থাকতে হবে।

---

## Security Domains

নিচে repository-তে অন্তর্ভুক্ত করার জন্য নির্ধারিত domain-গুলো এবং প্রতিটির প্রস্তাবিত learning roadmap দেওয়া হলো। Roadmap-গুলো বিষয়গুলোর dependency মাথায় রেখে সাজানো; এগুলো কোনো নির্দিষ্ট সময়সীমা বা completion claim নয়।

### 1. Foundations of Computer & Security

Security-র অন্যান্য domain বুঝতে যে shared foundation দরকার।

**Roadmap**

1. Number systems, binary, hexadecimal এবং data representation
2. Programming fundamentals: C, memory, pointers, compilation
3. Computer organization: CPU, registers, instructions, memory hierarchy
4. Operating system fundamentals: process, thread, system call, virtual memory
5. Linux command line, filesystem, permissions এবং process tools
6. Networking fundamentals: IP, TCP, UDP, DNS, HTTP, sockets
7. Scripting ও automation: Python, Bash এবং প্রয়োজনমতো Go
8. Debugging, tracing, logging এবং command-line tooling
9. Security principles: trust boundary, attack surface, threat modeling, least privilege

### 2. Low-Level Security & Exploitation

এই domain-এর মূল content organize হবে **Attack অনুযায়ী**। প্রতিটি attack-এর জন্য আলাদা folder থাকবে, folder-এর নাম হবে attack-এর পরিচিত নাম দিয়ে। Learner একটি attack folder খুলে প্রথমেই attack execute করার hands-on guide পাবে; এরপর real-world context ও impact, attack-এর internals, এবং defense শিখবে।

Attack folder-এর ভেতরের standard learning sequence:

1. **Attack Guide:** কীভাবে attack execute করতে হয়, কী tools/setup লাগে, step-by-step lab এবং expected result। শুরুতে কেবল attack শুরু করার জন্য প্রয়োজনীয় minimum prerequisite দেওয়া হবে।
2. **Real-World Context & Impact:** বাস্তব software/system-এ এই attack কোথায় দেখা যায়, কী ধরনের পরিস্থিতিতে exploit হতে পারে এবং confidentiality, integrity, availability বা safety-র ওপর কী প্রভাব ফেলতে পারে। বাস্তব ঘটনার দাবি করলে নির্ভরযোগ্য source দিতে হবে।
3. **How It Works:** attack কেন সফল হলো, কোন programming mistake বা design flaw কাজে লাগল, এবং memory/CPU/OS/compiler/runtime-এর কোন mechanism জড়িত।
4. **Technical Background:** attack বোঝার জন্য প্রয়োজনীয় internals। প্রয়োজন হলে সংশ্লিষ্ট foundation topic-এর সঙ্গে cross-link থাকবে; attack folder-এর মধ্যেই attack-specific background-এর ব্যাখ্যা থাকবে।
5. **Detection & Defense:** কীভাবে weakness শনাক্ত করতে হয়, কীভাবে fix/mitigate করতে হয় এবং fix কার্যকর হয়েছে কীভাবে verify করতে হয়।
6. **Labs & Challenges:** guided lab থেকে শুরু করে independent challenge, debugging evidence এবং remediation exercise।

**Roadmap**

**A. Attack Roadmap (সহজ থেকে কঠিন)**

Attack-গুলো এমনভাবে সাজানো হবে, যেন learner ধাপে ধাপে আগের topic-এর ধারণা কাজে লাগিয়ে পরের topic-এ যেতে পারে। এই order একটি **learning progression**, সব পরিস্থিতিতে প্রযোজ্য absolute difficulty ranking নয়। কোনো attack-এর variant, exploitation goal এবং mitigation অনুযায়ী কঠিনতা বদলাতে পারে।

**Level 1: Beginner**

1. **Stack Buffer Overflow** — Stack-এ buffer boundary অতিক্রম করলে কী ঘটে, তা দিয়ে memory corruption-এর প্রাথমিক ধারণা তৈরি।
2. **Out-of-Bounds Read/Write** — নির্ধারিত array বা buffer boundary-এর বাইরে read/write-এর ফলাফল বোঝা।
3. **Integer Overflow/Underflow** — integer arithmetic wraparound কীভাবে size calculation, allocation বা bounds-checking-এ vulnerability তৈরি করতে পারে।

**Level 2: Intermediate**

4. **Format-String Vulnerability** — C-এর formatted I/O ও variadic function ব্যবহারের ভুল থেকে কীভাবে unintended memory access ঘটতে পারে।
5. **Heap Buffer Overflow** — Heap allocation, adjacent memory এবং allocator behavior-এর সঙ্গে memory corruption বোঝা।

**Level 3: Advanced**

6. **Double-Free** — Heap memory lifecycle ও allocator state-এর ভুল ব্যবস্থাপনার প্রভাব বোঝা।
7. **Use-After-Free** — Object lifetime, dangling pointer এবং freed memory পুনর্ব্যবহারের জটিলতা বিশ্লেষণ।

**Prerequisite management:** এই sequence-কে কঠোর prerequisite chain হিসেবে ধরা হবে না। প্রতিটি attack folder-এ আলাদা করে থাকবে:
- **Must know before the lab:** attack শুরু ও safely execute করার জন্য অপরিহার্য minimum prerequisite।
- **Learn in this chapter:** attack observe করার পর যে নতুন ধারণা ও internals শেখানো হবে।
- **Shared foundation links:** একাধিক attack-এ কাজে লাগে এমন foundation-এর link।
- **Next-step connection:** এই attack-এর কোন ধারণা পরের attack বুঝতে সাহায্য করবে।

কোনো পরের attack-এর জন্য আগের সব attack শেষ করা বাধ্যতামূলক হবে না। বরং prerequisite dependency স্পষ্টভাবে দেখানো হবে, যাতে learner প্রয়োজন অনুযায়ী নির্দিষ্ট attack chapter-এ যেতে পারে।

প্রতিটি attack folder-এ attack guide ও lab থাকবে। Lab হবে purpose-built vulnerable program বা isolated environment-এ; বাস্তব third-party target-এ নয়।

**B. Shared Foundations (প্রয়োজন অনুযায়ী গভীরে শেখা)**

1. C programming for systems: pointers, arrays, structs, strings, function calls
2. Data representation, endianness, alignment এবং integer behavior
3. Process memory layout: text, data, BSS, heap ও stack
4. Stack frame, calling conventions, CPU registers এবং assembly fundamentals
5. Linux process internals, system calls এবং executable formats
6. GDB, disassembly, core dump ও debugging workflow
7. Memory allocator ও heap behavior
8. Compiler behavior এবং memory-safety protections

**C. Exploitation Mechanics & Mitigations**

1. Crash analysis, root-cause analysis এবং exploitability assessment
2. Attack primitive, constraints ও impact বোঝা
3. ASLR, NX/DEP, stack canaries, PIE, RELRO ও control-flow protections
4. Secure C coding, bounds checking, safer APIs ও compiler hardening
5. Vulnerability remediation, regression testing এবং mitigation verification

Foundations-এর বিষয়গুলো attack-এর আগে পুরোপুরি শেষ করতে হবে না। কোনো attack শুরু করার জন্য যেটুকু prerequisite অপরিহার্য, সেটুকু আগে শেখানো হবে; attack execute ও observe করার পর প্রয়োজনীয় internals গভীরভাবে ব্যাখ্যা করা হবে। একই foundation একাধিক attack-এ লাগলে সেটি shared foundation হিসেবে রাখা হবে, যাতে অকারণে একই বিষয় বারবার লেখা না হয়।

### 3. Operating System Security

Operating system-এর security boundary, privilege model এবং isolation বোঝা।

**Roadmap**

1. Users, groups, permissions ও access-control model
2. Processes, threads, signals এবং inter-process communication
3. Linux capabilities, namespaces ও privilege boundaries
4. Filesystem security, mount options এবং special permissions
5. System calls, kernel-user boundary ও kernel attack surface
6. Service hardening, sandboxing ও resource isolation
7. Windows security architecture ও access tokens
8. OS misconfiguration ও local security assessment
9. Hardening, auditing এবং verification labs

### 4. Network Security

Network traffic কীভাবে তৈরি, route, filter ও inspect হয় এবং network protocol-এ কী ধরনের security weakness দেখা যায়।

**Roadmap**

1. Ethernet, ARP, switching এবং network segmentation
2. IPv4/IPv6, subnetting, routing ও ICMP
3. TCP/UDP internals, connection lifecycle ও common failure modes
4. DNS, DHCP এবং core network services
5. HTTP/TLS-এর network-level behavior
6. Packet capture ও analysis with Wireshark/tcpdump
7. Port/service discovery ও network mapping in authorized labs
8. Firewall, ACL, NAT, VPN ও network access control
9. Network attacks-এর mechanics ও safe lab demonstrations
10. Network monitoring, detection এবং segmentation defense

### 5. Web & API Security

Browser, server, application এবং API-র trust boundary ও security failure বোঝা।

**Roadmap**

1. Browser-server model, HTTP request/response ও headers
2. Cookies, sessions, authentication এবং authorization
3. Same-origin policy, CORS এবং browser security model
4. Input handling, output encoding ও injection fundamentals
5. SQL/NoSQL injection এবং query construction
6. XSS, CSRF, SSRF ও request smuggling-এর mechanics
7. Access-control flaws, IDOR/BOLA এবং privilege escalation
8. File upload, path traversal ও deserialization risks
9. API authentication, rate limiting এবং business-logic flaws
10. Secure coding, testing ও remediation labs

### 6. Identity, Authentication & Application Security

User identity, credential lifecycle, authorization model এবং application-level trust decisions।

**Roadmap**

1. Authentication বনাম authorization
2. Password storage, hashing, salting ও password policy
3. MFA, passkeys এবং account recovery
4. Session lifecycle, token design ও revocation
5. OAuth 2.0, OpenID Connect এবং JWT-এর সঠিক ব্যবহার
6. Role-based ও attribute-based access control
7. Secrets management এবং service identity
8. Common identity implementation failures
9. Secure design ও verification labs

### 7. Cryptography & Applied Cryptography

Cryptographic primitive-এর mathematical intuition থেকে শুরু করে বাস্তব software-এ সেগুলোর সঠিক প্রয়োগ।

**Roadmap**

1. Cryptography-র লক্ষ্য: confidentiality, integrity, authenticity
2. Entropy, randomness এবং threat model
3. Hash functions, MAC ও password hashing
4. Symmetric encryption এবং authenticated encryption
5. Public-key cryptography ও key exchange
6. Digital signatures ও certificate chain
7. TLS-এর cryptographic building blocks
8. Key management, rotation ও storage
9. Common cryptographic misuse এবং secure implementation labs

### 8. Reverse Engineering

কোনো executable বা software-এর source code ছাড়াই তার structure ও behavior বোঝা।

**Roadmap**

1. Compilation, linking এবং executable formats
2. ELF/PE structure ও loader behavior
3. Static analysis: strings, symbols, sections ও disassembly
4. Dynamic analysis: debugger, tracing ও runtime observation
5. Assembly reading এবং control-flow reconstruction
6. Function identification ও data-flow analysis
7. Basic binary patching in controlled samples
8. Reverse-engineering workflow ও case studies

### 9. Malware Analysis

ক্ষতিকর software কীভাবে কাজ করে তা নিরাপদে পর্যবেক্ষণ, শ্রেণিবদ্ধ ও বিশ্লেষণ করা। এখানে focus থাকবে analysis, detection এবং containment-এ।

**Roadmap**

1. Malware analysis lab isolation ও safety model
2. Static triage: hashes, metadata, strings ও file type
3. Dynamic analysis: process, filesystem, registry ও network behavior
4. System-call tracing এবং behavioral observation
5. Persistence ও execution techniques-এর defensive analysis
6. Malware configuration ও indicators extraction
7. YARA rules এবং behavioral detection
8. Incident analysis, containment ও reporting
9. Benign samples ও purpose-built simulations দিয়ে practice

### 10. Cloud Security

Cloud infrastructure-এর identity, network, storage, compute এবং control-plane security।

**Roadmap**

1. Cloud shared-responsibility model
2. IAM, roles, policies ও service identities
3. Virtual networks, routing, firewall ও private connectivity
4. Object storage ও data exposure risks
5. Compute instances, metadata services ও workload identity
6. Secrets, key management ও encryption
7. Logging, audit trails ও cloud detection
8. Misconfiguration assessment in sandbox accounts
9. Secure architecture ও remediation projects

### 11. Container & Kubernetes Security

Container isolation থেকে শুরু করে Kubernetes control plane, workload ও supply-chain security।

**Roadmap**

1. Container image, runtime এবং Linux isolation primitives
2. Namespaces, cgroups ও capabilities
3. Image layers, registries ও image provenance
4. Dockerfile ও runtime hardening
5. Kubernetes architecture: API server, etcd, scheduler, kubelet
6. Authentication, authorization ও RBAC
7. Pods, networking, secrets ও service accounts
8. Security contexts, admission controls ও network policies
9. Runtime detection, audit এবং cluster hardening
10. Isolated Kubernetes security labs

### 12. Wireless & Radio Network Security

Wireless communication-এর basic mechanics এবং সংশ্লিষ্ট security model।

**Roadmap**

1. Radio, frequency, channels ও wireless terminology
2. Wi-Fi architecture এবং 802.11 basics
3. WPA2/WPA3 authentication ও encryption model
4. Wireless discovery ও packet analysis
5. Rogue access point ও evil-twin risks-এর defensive understanding
6. Bluetooth/BLE security fundamentals
7. Wireless monitoring, hardening ও authorized lab exercises

### 13. Mobile & IoT Security

Mobile application, device এবং embedded environment-এর attack surface ও defensive controls।

**Roadmap**

1. Android/iOS security architecture overview
2. Mobile application package ও application components
3. Local storage, permissions এবং inter-process communication
4. Mobile network traffic ও certificate validation
5. Mobile authentication ও API integration risks
6. Firmware, boot process এবং embedded Linux basics
7. IoT protocols ও device identity
8. Firmware analysis এবং safe device labs
9. Secure configuration, update ও lifecycle practices

### 14. Detection, Incident Response & Digital Forensics

Attack-এর evidence সংগ্রহ, behavior শনাক্ত, incident investigate এবং recovery করা।

**Roadmap**

1. Security telemetry: logs, events, metrics ও traces
2. Endpoint ও network indicators
3. Detection engineering fundamentals
4. SIEM concepts, queries ও alert lifecycle
5. Sigma/YARA rules এবং detection validation
6. Incident triage, scoping ও containment
7. Disk, memory ও network forensics fundamentals
8. Evidence handling এবং chain of custody
9. Incident response lifecycle ও post-incident learning
10. Purple-team exercises ও detection improvement

### 15. Security Engineering & Secure Design

Security-কে development lifecycle ও system architecture-এর অংশ হিসেবে গড়ে তোলা।

**Roadmap**

1. Threat modeling ও trust-boundary mapping
2. Secure architecture principles
3. Secure coding ও code review
4. Dependency ও software supply-chain security
5. CI/CD pipeline security
6. Secrets এবং configuration management
7. Security testing strategy
8. Vulnerability management ও patch lifecycle
9. Security controls-এর effectiveness যাচাই

---

## Cross-domain Learning Path

সব domain-এর জন্য একটিমাত্র বাধ্যতামূলক linear sequence নেই। তবে নতুন শিক্ষার্থীর জন্য নিচের order একটি কার্যকর starting point:

```mermaid
flowchart TD
    A["Foundations"] --> B["Operating System Fundamentals"]
    A --> C["Networking Fundamentals"]
    B --> D["Low-Level Security"]
    B --> E["Operating System Security"]
    C --> F["Network Security"]
    C --> G["Web & API Security"]
    G --> H["Identity & Application Security"]
    D --> I["Reverse Engineering"]
    I --> J["Malware Analysis"]
    A --> K["Cryptography"]
    B --> L["Cloud Security"]
    L --> M["Container & Kubernetes Security"]
    C --> N["Wireless Security"]
    B --> O["Mobile & IoT Security"]
    D --> P["Detection & Forensics"]
    F --> P
    G --> P
    J --> P
    A --> Q["Security Engineering"]
    Q --> R["Secure Design & Projects"]
```

### কোন পথে এগোবে?

- **Low-level ও exploit internals:** Foundations → Low-Level Security → OS Security → Reverse Engineering
- **Network ও infrastructure:** Foundations → Network Security → Cloud Security → Container/Kubernetes Security
- **Application security:** Foundations → Web & API Security → Identity & Application Security → Security Engineering
- **Malware ও binary analysis:** Foundations → OS Fundamentals → Reverse Engineering → Malware Analysis → Detection & Forensics
- **Blue-team ও investigation:** Foundations → Network/OS Fundamentals → Detection & Forensics → Incident Response

---

## Hands-on Lab-এর নিরাপত্তা নীতি

এই repository-র lab-গুলো কেবল নিজের system, intentionally vulnerable environment, isolated virtual machine, বা স্পষ্ট অনুমতিপ্রাপ্ত target-এ চালানোর জন্য।

- কোনো public বা third-party system-এ অনুমতি ছাড়া পরীক্ষা করা যাবে না।
- Risky experiment isolated VM/container/network-এ চালাতে হবে।
- Lab-এর আগে prerequisites, scope, expected behavior এবং cleanup steps উল্লেখ করতে হবে।
- Malware-related exercise হবে controlled sample, benign simulation অথবা defensive analysis-কেন্দ্রিক।
- কোনো lab যেন বাস্তব system বা অন্যের data ক্ষতিগ্রস্ত করার নির্দেশনা না দেয়।

---

## Content & Review Standards

এই repository-র content বাংলায় লেখা হবে; প্রয়োজনীয় technical terms English-এ রাখা হবে। প্রতিটি topic এমনভাবে ব্যাখ্যা করতে হবে যেন পাঠক prerequisite থেকে শুরু করে নিজে বুঝতে, পরীক্ষা করতে এবং ফলাফল যাচাই করতে পারে।

Content authoring ও review-এর জন্য agent-দের নির্দেশনা রাখা হবে:

- [Agent Content Review Guide](AGENT_CONTENT_REVIEW.md)

এই guide-এ আপাতত repository-র উদ্দেশ্য, নিশ্চিত content expectations এবং review workflow রাখা হয়েছে। বিস্তারিত review checklist, issue taxonomy ও fix policy পরবর্তী সময়ে repository owner-এর নির্দেশনা অনুযায়ী যুক্ত হবে।

---

## Repository Structure (Target)

প্রতিটি domain-এ একাধিক বিস্তারিত topic document থাকবে। নিচেরটি target structure; সব folder ও document একসঙ্গে তৈরি করা হচ্ছে না।

```text
.
├── README.md
├── AGENT_CONTENT_REVIEW.md
├── foundations/
│   ├── README.md
│   ├── programming/
│   ├── computer-architecture/
│   ├── operating-systems/
│   └── networking/
├── low-level-security/
│   ├── README.md
│   ├── attacks/
│   │   ├── stack-buffer-overflow/
│   │   ├── heap-buffer-overflow/
│   │   ├── out-of-bounds-read-write/
│   │   ├── integer-overflow/
│   │   ├── use-after-free/
│   │   ├── double-free/
│   │   └── format-string/
│   └── foundations/
│       ├── c-programming/
│       ├── memory-internals/
│       ├── cpu-and-assembly/
│       ├── linux-process-internals/
│       ├── debugging/
│       └── memory-allocator/
├── operating-system-security/
├── network-security/
├── web-api-security/
├── identity-application-security/
├── cryptography/
├── reverse-engineering/
├── malware-analysis/
├── cloud-security/
├── container-kubernetes-security/
├── wireless-security/
├── mobile-iot-security/
├── detection-incident-response-forensics/
└── security-engineering/
```

প্রতিটি domain-এর নিজস্ব README থাকবে navigation ও roadmap-এর জন্য। বিস্তারিত শেখার উপকরণ থাকবে topic অনুযায়ী আলাদা document-এ; hands-on exercise থাকবে সংশ্লিষ্ট lab folder-এ।

---

## কীভাবে এই Hub তৈরি হবে

1. সব domain ও cross-domain roadmap-এর কাঠামো স্থির রাখা।
2. একটি domain বেছে নিয়ে তার prerequisite map ও detailed content plan তৈরি করা।
3. Topic ধরে ধরে পূর্ণাঙ্গ content, visualization, code এবং lab যোগ করা।
4. Beginner perspective থেকে content review করা।
5. Review-এ পাওয়া issue ঠিক করে domain সম্পূর্ণ করা।
6. পরবর্তী domain-এ যাওয়া এবং প্রয়োজন হলে আগের domain-এর cross-reference উন্নত করা।

**প্রথম গভীরভাবে তৈরি করার domain: Low-Level Security & Exploitation.**

কারণ এই domain-এ C, memory, CPU, assembly, operating system এবং debugging-এর মতো foundational বিষয় একসঙ্গে শেখা যায়। এগুলোর জ্ঞান পরবর্তী সময়ে reverse engineering, malware analysis এবং operating-system security শেখার ক্ষেত্রেও কাজে লাগবে।
