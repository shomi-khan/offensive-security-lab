# Offensive Security Lab

**নিজের হাতে Security Tool তৈরি করে, ভেঙে দেখে এবং প্রতিরোধের কৌশল শিখে Offensive Security বোঝার একটি hands-on learning repository।**

এই Repository-র উদ্দেশ্য শুধু পরিচিত Hacking Tools চালানো শেখা নয়। বরং একটি Tool বা Attack Technique কম্পিউটারের ভেতরে কীভাবে কাজ করে, কোন দুর্বলতার সুযোগ নেয়, কীভাবে সেটি শনাক্ত করা যায় এবং কীভাবে প্রতিরোধ করা যায়, তা ধাপে ধাপে বোঝা।

এখানে শেখার মূল পদ্ধতি:

> **পড়ো → বোঝো → তৈরি করো → পরীক্ষা করো → বিশ্লেষণ করো → প্রতিরোধ শেখো**

সবকিছু সহজ, সাবলীল বাংলায় লেখা হবে। প্রয়োজনীয় Technical Terms, API, command এবং code-এর নাম ইংরেজিতেই থাকবে, যাতে বাস্তব Documentation ও Research Paper পড়তেও সুবিধা হয়।

---

## শেখার পথ

শেখার বিষয়গুলো এমনভাবে সাজানো হয়েছে, যাতে এক অধ্যায়ের ধারণা পরের অধ্যায়ের জন্য ভিত্তি তৈরি করে। একেবারে শুরু থেকে পড়তে চাইলে নিচের ক্রম অনুসরণ করো।

| অধ্যায় | বিষয় | কী শিখবে |
|---|---|---|
| ১ | [Foundations](chapters/01-foundations/README.md) | C, Memory, Process, Linux ও CPU-এর ভিত্তি |
| ২ | [Networking Fundamentals](chapters/02-networking/README.md) | TCP/IP, DNS, HTTP, Socket ও Packet |
| ৩ | [Reconnaissance & Network Discovery](chapters/03-reconnaissance/README.md) | Scope, Host/Port Discovery ও Service Identification |
| ৪ | [Low-level Security & Exploitation Concepts](chapters/04-low-level-exploitation/README.md) | Memory Safety, Buffer Bug, Debugging ও Mitigation |
| ৫ | [Web & Application Security](chapters/05-web-security/README.md) | HTTP, Session, Access Control ও Common Web Vulnerability |
| ৬ | [Malware Fundamentals & Analysis](chapters/06-malware-analysis/README.md) | Safe Lab, Static/Dynamic Analysis ও Malware Behavior |
| ৭ | [Reverse Engineering Fundamentals](chapters/07-reverse-engineering/README.md) | ELF, Disassembly, GDB ও Ghidra |
| ৮ | [Defense, Detection & Incident Response](chapters/08-defense-detection/README.md) | Logging, IoC, Detection Rule ও Incident Response |

প্রতিটি অধ্যায় আলাদা করে পড়া যায়, তবে Foundations এবং Networking-এর ধারণা পরবর্তী অধ্যায়গুলো বুঝতে বিশেষভাবে সাহায্য করবে।

## এই Repository কাদের জন্য?

যারা Cybersecurity-কে শুধু Tool ব্যবহারের মধ্যে সীমাবদ্ধ রাখতে চান না, বরং এর প্রযুক্তিগত ভিত্তি বুঝতে চান, তাদের জন্য এই Repository।

শুরুতে Programming, Networking বা Operating Systems সম্পর্কে কিছুটা ধারণা থাকলে সুবিধা হবে। তবে শেখার পথটি এমনভাবে সাজানো হয়েছে, যাতে প্রয়োজনীয় ভিত্তি ধীরে ধীরে তৈরি করা যায়। কোনো গুরুত্বপূর্ণ ধারণা আগে ব্যাখ্যা না করে ধরে নেওয়া হবে না।

## কী শিখব?

### 1. Foundations
- C Programming এবং Memory Management
- Linux ও Operating System Internals
- Process, Thread এবং System Calls
- Computer Architecture ও Assembly-এর ভিত্তি

### 2. Networking & Reconnaissance
- TCP/IP, DNS, HTTP এবং Socket
- Host, Port ও Service Discovery
- Passive ও Active Reconnaissance
- Packet Analysis এবং Network Security

### 3. Low-level Security
- Memory Layout, Stack ও Heap
- Buffer Overflow ও Integer-related Bugs
- Assembly এবং Binary Fundamentals
- Debugging ও Compiler/OS Mitigations

### 4. Web & Application Security
- HTTP ও Browser Fundamentals
- Authentication ও Session Security
- Access Control, Injection, XSS ও CSRF
- Secure Coding এবং Testing

### 5. Malware Analysis
- Malware Fundamentals ও Common Behaviors
- File ও Process Behavior Analysis
- Static ও Dynamic Analysis
- Malware Indicators এবং Safe Lab Practice

### 6. Reverse Engineering
- Executable ও Binary Fundamentals
- ELF Structure
- Disassembly ও Decompilation
- Debugging এবং Program Behavior Analysis

### 7. Defense & Detection
- Logging ও Monitoring
- Indicators of Compromise (IoC)
- Detection Rules ও Alert Triage
- Hardening এবং Incident Response

---

## প্রতিটি Chapter যেভাবে সাজানো

প্রতিটি Chapter-এ বিষয় অনুযায়ী থাকবে:

1. **শেখার লক্ষ্য:** অধ্যায় শেষে কী বুঝতে বা করতে পারবে।
2. **মূল ধারণা:** বিষয়টি কী, কেন প্রয়োজন এবং কোথায় ব্যবহৃত হয়।
3. **ভেতরের কাজ:** Operating System, Network বা Hardware-এর কোন অংশ কীভাবে কাজ করছে।
4. **Visualization:** Mermaid Flowchart, Sequence Diagram বা Architecture Diagram।
5. **Hands-on Exercise:** ছোট পরীক্ষা ও Code Example।
6. **Build a Tool:** শেখা ধারণা দিয়ে ছোট Tool তৈরি।
7. **Analysis:** Tool বা Technique-এর আচরণ পর্যবেক্ষণ ও ব্যাখ্যা।
8. **Detection & Defense:** সংশ্লিষ্ট ঝুঁকি শনাক্ত ও প্রতিরোধ।
9. **Self-assessment:** নিজের বোঝাপড়া যাচাই করার প্রশ্ন।
10. **References:** নির্ভরযোগ্য Documentation, Book, Research Paper ও অন্যান্য Resource।

শুধু Topic-এর নাম বলে এগিয়ে যাওয়া এই Repository-র উদ্দেশ্য নয়। প্রতিটি নতুন Technical Term-এর অর্থ, প্রয়োজনীয় Background এবং বাস্তব উদাহরণ ব্যাখ্যা করার চেষ্টা করা হবে।

## Hands-on Projects

ধাপে ধাপে যেসব Project তৈরি করা হবে, তার মধ্যে রয়েছে:

| পর্যায় | Project-এর উদাহরণ | কী শিখবে |
|---|---|---|
| Beginner | TCP Port Checker | Socket ও TCP Connection |
| Beginner | Local Echo Client/Server | Client-Server Communication |
| Beginner | File Integrity Monitor | Hash ও File Monitoring |
| Intermediate | ELF Inspector | Executable File Structure |
| Intermediate | Memory Bug Demonstrator | Memory Safety ও Sanitizer |
| Intermediate | Secure Notes API | Authentication ও Authorization |
| Intermediate | Benign Behavior Simulator | File ও Process Event |
| Advanced | Lab Event Detector | Behavior-based Detection |

Project-এর জটিলতা ধাপে ধাপে বাড়বে। কোনো Project-এর নাম Advanced হলেই সেটি আগে থেকে ধরে নেওয়া হবে না; প্রয়োজনীয় ধারণা শেখার পর সেটিতে যাওয়া হবে।

## নিরাপদে শেখার নীতি

Offensive Security শেখার সময় নিরাপত্তা ও দায়িত্বশীলতার বিষয়টি শুরু থেকেই গুরুত্বপূর্ণ।

- সব Experiment নিজের Lab, Local Machine বা অনুমোদিত Training Environment-এ করা হবে।
- Malware-সংক্রান্ত কাজ Isolated Virtual Machine বা উপযুক্ত Sandbox-এ সীমাবদ্ধ থাকবে।
- বাস্তব ব্যক্তি, প্রতিষ্ঠান বা অনুমতি ছাড়া কোনো System-এ পরীক্ষা করা হবে না।
- ক্ষতিকর কার্যক্রম চালানোর উপযোগী Code-এর বদলে নিরাপদ Simulation, Controlled Demonstration এবং Analysis ব্যবহার করা হবে।
- প্রতিটি প্রাসঙ্গিক Attack Technique-এর সঙ্গে Detection ও Defense শেখা হবে।

**লক্ষ্য হলো দুর্বলতা বোঝা এবং নিরাপত্তা উন্নত করা, অন্যের System বা Data ক্ষতিগ্রস্ত করা নয়।**

## শেখার জন্য প্রয়োজনীয় Tools

শেখার বিষয় অনুযায়ী প্রয়োজনীয় Tools পরিচয় করিয়ে দেওয়া হবে:

- Linux Virtual Machine
- C Compiler ও Go Toolchain
- GDB
- Wireshark
- Ghidra
- Docker
- Git

সব Tool একসঙ্গে ইনস্টল করার প্রয়োজন নেই। কোনো Chapter-এ যে Tool দরকার, সেই Chapter-এই তার ব্যবহার ও প্রয়োজনীয় Setup ব্যাখ্যা করা হবে।

## References & Learning Resources

- [MITRE ATT&CK](https://attack.mitre.org/) — বাস্তব জগতের Adversary Tactics ও Techniques বোঝার জন্য।
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — Web Security শেখা ও অনুশীলনের জন্য।
- [OWASP](https://owasp.org/) — Application Security ও Secure Development-এর জন্য।
- [Ghidra](https://ghidra-sre.org/) — Reverse Engineering-এর জন্য।
- [Wireshark Documentation](https://www.wireshark.org/docs/) — Network Protocol ও Packet Analysis-এর জন্য।

বই, Official Documentation, Research Paper এবং Security Researcher-দের প্রকাশিত বিশ্লেষণও প্রয়োজন অনুযায়ী যুক্ত করা হবে।

## কীভাবে পড়বে?

1. Chapter-এর Concept ও Diagram ভালোভাবে বোঝো।
2. Command ও Code নিজে চালিয়ে দেখো।
3. Exercise-এর Output কেন এমন হলো, তা ব্যাখ্যা করার চেষ্টা করো।
4. Mini Project নিজে Implement করো।
5. নিজের ভাষায় Findings লিখে রাখো।
6. Self-assessment-এর প্রশ্নগুলোর উত্তর দিতে পারলে পরের অধ্যায়ে যাও।

কোনো Code শুধু Copy-Paste করে চালিয়ে দেওয়া এই Repository-র উদ্দেশ্য নয়। প্রতিটি গুরুত্বপূর্ণ অংশ কেন লেখা হয়েছে এবং কীভাবে কাজ করে, সেটি বোঝার চেষ্টা করো।

## Repository-এর বর্তমান অবস্থা

প্রাথমিক Learning Path-এর আটটি Chapter তৈরি করা হয়েছে। এগুলো একটি ভিত্তি তৈরি করে; Security-র প্রতিটি বিষয় সম্পূর্ণভাবে শেষ করে না। পরবর্তী ধাপে প্রতিটি Chapter-এর Practice, Code Exercise, Challenge এবং Project আরও সমৃদ্ধ করা হবে।

**শেষ লক্ষ্য:** Security Tool শুধু ব্যবহার করতে পারা নয়, নিজের হাতে তৈরি করতে পারা; তার ভেতরের Mechanism বুঝতে পারা; এবং সেই Technique শনাক্ত ও প্রতিরোধ করতে পারা।
