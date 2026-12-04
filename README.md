# Offensive Security Lab

**একটি বাংলা Security Knowledge ও Hands-on Lab Hub**

এই repository-র লক্ষ্য শুধু কিছু attack-এর command বা tool শেখানো নয়। লক্ষ্য হলো security-র বিভিন্ন domain-এ প্রয়োজনীয় foundation থেকে শুরু করে system কীভাবে কাজ করে, কোথায় দুর্বলতা তৈরি হয়, সেই দুর্বলতা কীভাবে নিরাপদ lab-এ পরীক্ষা করা যায় এবং কীভাবে সেগুলো শনাক্ত ও প্রতিরোধ করা যায়, তা গভীরভাবে শেখা।

এখানে প্রতিটি domain হবে একটি স্বয়ংসম্পূর্ণ learning space। একটি low-level attack বুঝতে গিয়ে যেন আলাদা করে C, memory layout, CPU, assembly, Linux process বা debugging-এর প্রয়োজনীয় ব্যাখ্যা খুঁজতে না হয়, সেইভাবে সংশ্লিষ্ট domain-এর ভেতরেই prerequisite, theory, code, visualization এবং lab সাজানো হবে।

> **শেখার নীতি:** আগে ভিতরের mechanics বোঝা, তারপর technique বোঝা, এরপর isolated ও authorized lab-এ পরীক্ষা করা, সবশেষে detection এবং defense শেখা।

---

## Repository কীভাবে সাজানো হবে

Repository-তে সব গুরুত্বপূর্ণ security domain-এর জায়গা ও roadmap শুরু থেকেই থাকবে। তবে সব domain-এর বিস্তারিত content একসঙ্গে তৈরি করা হবে না। একবারে একটি domain গভীরভাবে তৈরি, review এবং উন্নত করা হবে।

প্রতিটি domain-এর জন্য থাকবে:

- **Domain overview:** এই ক্ষেত্রটি কী, কেন গুরুত্বপূর্ণ, এবং এর সীমানা কোথায়।
- **Prerequisites:** প্রয়োজনীয় programming, operating system, networking, architecture বা protocol knowledge। Domain-এর ভেতরেই প্রয়োজনীয় prerequisite শেখানো হবে; অন্য domain-এর ওপর নির্ভরতা থাকলে তা স্পষ্টভাবে দেখানো হবে।
- **Core knowledge:** ধারণা, internals, execution flow, data structures, protocols এবং implementation details।
- **Techniques:** সংশ্লিষ্ট security testing, attack ও analysis techniques-এর ব্যাখ্যা।
- **Hands-on labs:** ধাপে ধাপে lab, প্রয়োজনীয় source code/configuration, expected observation এবং cleanup নির্দেশনা।
- **Debugging & investigation:** debugger, tracing, packet capture, logs বা উপযুক্ত tooling দিয়ে ভিতরের ঘটনা দেখা।
- **Detection & defense:** weakness শনাক্ত করা, mitigation, secure implementation এবং verification।
- **Projects & challenges:** একাধিক ধারণা একসঙ্গে প্রয়োগ করার অনুশীলন।

একটি domain-এর README হবে তার map বা index। মূল শেখার content থাকবে বিষয়ভিত্তিক বিস্তারিত document-এ। অল্প কয়েক লাইনের README-তে বড় topic শেষ করে ফেলার চেষ্টা করা হবে না।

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

Program কীভাবে memory ব্যবহার করে এবং implementation-level weakness কীভাবে তৈরি হয়, তা বোঝার domain। এই domain-এ low-level attack-এর প্রয়োজনীয় prerequisite ও lab একই জায়গায় থাকবে।

**Roadmap**

1. C programming for systems: pointers, arrays, structs, strings, function calls
2. Data representation, endianness, alignment এবং integer behavior
3. Process memory layout: text, data, BSS, heap, stack
4. CPU registers, calling conventions এবং assembly fundamentals
5. Linux process internals, system calls এবং executable formats
6. GDB, disassembly, core dump এবং debugging workflow
7. Memory safety ও memory corruption-এর শ্রেণিবিভাগ
8. Stack/heap buffer overflow এবং controlled local demonstrations
9. Integer overflow, use-after-free, double-free ও out-of-bounds access
10. Exploitability analysis এবং mitigation concepts
11. ASLR, NX/DEP, stack canaries, PIE, RELRO ও control-flow protections
12. Safe exploit-development labs এবং vulnerability remediation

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
│   ├── memory-internals/
│   ├── assembly/
│   ├── debugging/
│   ├── memory-corruption/
│   └── labs/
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
