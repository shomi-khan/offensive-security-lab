# Offensive Security Lab

**নিজের হাতে Security Tool তৈরি করে, ভেঙে দেখে এবং প্রতিরোধের কৌশল শিখে Offensive Security বোঝার একটি hands-on learning repository।**

এই Repository-র উদ্দেশ্য শুধু পরিচিত Hacking Tools চালানো শেখা নয়। বরং একটি Tool বা Attack Technique কম্পিউটারের ভেতরে কীভাবে কাজ করে, কোন দুর্বলতার সুযোগ নেয়, কীভাবে সেটি শনাক্ত করা যায় এবং কীভাবে প্রতিরোধ করা যায়, তা ধাপে ধাপে বোঝা।

এখানে শেখার মূল পদ্ধতি:

> **পড়ো → বোঝো → তৈরি করো → পরীক্ষা করো → বিশ্লেষণ করো → প্রতিরোধ শেখো**

সবকিছু সহজ, সাবলীল বাংলায় লেখা হবে। প্রয়োজনীয় Technical Terms, API, command এবং code-এর নাম ইংরেজিতেই থাকবে, যাতে বাস্তব Documentation ও Research Paper পড়তেও সুবিধা হয়।

---

## এই Repository কাদের জন্য?

যারা Cybersecurity-কে শুধু Tool ব্যবহারের মধ্যে সীমাবদ্ধ রাখতে চান না, বরং এর প্রযুক্তিগত ভিত্তি বুঝতে চান, তাদের জন্য এই Repository।

শুরুতে Programming, Networking বা Operating Systems সম্পর্কে কিছুটা ধারণা থাকলে সুবিধা হবে। তবে শেখার পথটি এমনভাবে সাজানো হবে, যাতে প্রয়োজনীয় ভিত্তি ধীরে ধীরে তৈরি করা যায়। কোনো গুরুত্বপূর্ণ ধারণা আগে ব্যাখ্যা না করে ধরে নেওয়া হবে না।

## কী শিখব?

শেখার বিষয়গুলো কয়েকটি পরস্পর-সম্পর্কিত Track-এ সাজানো হবে।

### 1. Foundations

Security শেখার আগে কম্পিউটার ও Operating System কীভাবে কাজ করে, সেটি বোঝা জরুরি।

- C Programming এবং Memory Management
- Linux ও Operating System Internals
- Process, Thread এবং System Calls
- Computer Architecture ও Assembly-এর ভিত্তি
- Networking: TCP/IP, DNS, HTTP, Socket

### 2. Reconnaissance & Network Security

কোনো System সম্পর্কে তথ্য সংগ্রহ এবং Network-এর আচরণ বোঝা।

- Network Discovery
- TCP/UDP এবং Port Scanning
- Service Identification
- Packet Analysis
- Network Security Fundamentals

### 3. Exploitation & Low-level Security

কোনো Software-এর দুর্বলতা কেন তৈরি হয় এবং সেগুলো কীভাবে কাজ করে, তা বোঝা।

- Memory Layout
- Stack ও Heap
- Buffer Overflow
- Integer ও Memory-related Bugs
- Assembly এবং Binary Fundamentals
- Exploitation Concepts

### 4. Malware Engineering & Analysis

Malware-এর গঠন, আচরণ এবং শনাক্তকরণ বোঝা। এখানে নিরাপদ Simulation ও Analysis-কে অগ্রাধিকার দেওয়া হবে।

- Malware Fundamentals
- Common Malware Behaviors
- File ও Process Behavior Analysis
- Static ও Dynamic Analysis
- Persistence-এর ধারণা ও Detection
- Malware Indicators এবং Detection Engineering

### 5. Web & Application Security

Web Application কীভাবে কাজ করে এবং কোথায় নিরাপত্তাজনিত ভুল হতে পারে, তা হাতে-কলমে শেখা।

- HTTP ও Browser Fundamentals
- Authentication ও Session Security
- Common Web Vulnerabilities
- Input Validation ও Access Control
- Secure Coding এবং Testing

### 6. Reverse Engineering

কোনো Binary বা Program-এর Source Code না থাকলেও সেটি কী করে, তা বিশ্লেষণ করার ভিত্তি তৈরি করা।

- Executable ও Binary Fundamentals
- ELF Structure
- Disassembly-এর পরিচিতি
- Debugging
- Program Behavior Analysis

### 7. Defense & Detection

আক্রমণ বোঝার পাশাপাশি সেগুলো শনাক্ত ও প্রতিরোধ করতে শেখা।

- Logging ও Monitoring
- Indicators of Compromise (IoC)
- Detection Rules-এর ভিত্তি
- Process ও Network Behavior Monitoring
- Hardening এবং Incident Investigation

> এই Track-গুলো একটি প্রাথমিক পরিকল্পনা। শেখার অগ্রগতি ও প্রয়োজন অনুযায়ী Chapter-এর ক্রম এবং বিষয়বস্তু পরিমার্জন করা হবে।

---

## প্রতিটি Chapter যেভাবে সাজানো হবে

প্রতিটি Chapter হবে একটি স্বতন্ত্র Learning Module। সাধারণত এতে থাকবে:

1. **শেখার লক্ষ্য:** এই Chapter শেষে কী বুঝতে বা করতে পারবে।
2. **মূল ধারণা:** বিষয়টি কী, কেন প্রয়োজন এবং কোথায় ব্যবহৃত হয়।
3. **ভেতরের কাজ:** Operating System, Network বা Hardware-এর কোন অংশ কীভাবে কাজ করছে।
4. **Diagram:** জটিল Flow সহজে বোঝার জন্য Flowchart, Sequence Diagram বা Architecture Diagram।
5. **Hands-on Exercise:** ছোট ছোট পরীক্ষা ও Code Example।
6. **Build a Tool:** শেখা ধারণা ব্যবহার করে নিজে একটি ছোট Security Tool তৈরি করা।
7. **Analysis:** Tool বা Technique-এর আচরণ পর্যবেক্ষণ এবং ফলাফল ব্যাখ্যা।
8. **Detection & Defense:** সংশ্লিষ্ট ঝুঁকি কীভাবে শনাক্ত ও প্রতিরোধ করা যায়।
9. **Challenge:** Chapter-এর ধারণা নিজের মতো প্রয়োগ করে দেখা।
10. **References:** নির্ভরযোগ্য Documentation, Book, Research Paper ও অন্যান্য Resource।

প্রয়োজন অনুযায়ী সব Chapter-এ প্রতিটি অংশ থাকবে না। বিষয়টির সঙ্গে যেগুলো প্রাসঙ্গিক, সেগুলোই রাখা হবে।

## Hands-on Projects

শুধু তত্ত্ব পড়লে অনেক বিষয় অস্পষ্ট থেকে যায়। তাই ধাপে ধাপে ছোট Project তৈরি করা হবে। যেমন:

| পর্যায় | Project-এর উদাহরণ | কী শিখবে |
|---|---|---|
| Beginner | TCP Port Scanner | Socket ও TCP Connection |
| Beginner | Packet Analyzer | Network Packet ও Protocol |
| Beginner | File Integrity Monitor | Hash ও File Monitoring |
| Intermediate | ELF Analyzer | Executable File Structure |
| Intermediate | Buffer Overflow Lab | Memory Layout ও Memory Corruption |
| Intermediate | Malware Behavior Simulator | Process ও File Behavior |
| Advanced | Malware Analysis Toolkit | Static ও Dynamic Analysis |
| Advanced | Detection Tool | Suspicious Behavior শনাক্তকরণ |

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

শেখার বিষয় অনুযায়ী প্রয়োজনীয় Tools পরিচয় করিয়ে দেওয়া হবে। সম্ভাব্য Environment:

- Linux Virtual Machine
- C Compiler ও Go Toolchain
- GDB
- Wireshark
- Ghidra
- Docker
- Git

সব Tool একসঙ্গে ইনস্টল করার প্রয়োজন নেই। কোনো Chapter-এ যে Tool দরকার, সেই Chapter-এই তার ব্যবহার ও প্রয়োজনীয় Setup ব্যাখ্যা করা হবে।

## References & Learning Resources

কোনো একটি বই বা Tutorial-এর ওপর পুরোপুরি নির্ভর না করে বিভিন্ন নির্ভরযোগ্য Resource থেকে বিষয়বস্তু যাচাই ও সমন্বয় করা হবে।

কিছু গুরুত্বপূর্ণ Resource:

- [MITRE ATT&CK](https://attack.mitre.org/) — বাস্তব জগতের Adversary Tactics ও Techniques বোঝার জন্য।
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — Web Security শেখা ও অনুশীলনের জন্য।
- [OWASP](https://owasp.org/) — Application Security ও Secure Development-এর জন্য।
- [Ghidra](https://ghidra-sre.org/) — Reverse Engineering-এর জন্য।
- [Wireshark Documentation](https://www.wireshark.org/docs/) — Network Protocol ও Packet Analysis-এর জন্য।

বই, Official Documentation, Research Paper এবং Security Researcher-দের প্রকাশিত বিশ্লেষণও প্রয়োজন অনুযায়ী যুক্ত করা হবে।

---

## কীভাবে শুরু করবে?

শেখার প্রস্তাবিত ক্রম:

1. Foundations দিয়ে শুরু করো।
2. প্রতিটি Chapter-এর Concept ও Diagram ভালোভাবে বোঝো।
3. Exercise নিজে চেষ্টা করো।
4. Project নিজের হাতে Implement করো।
5. ফলাফল বিশ্লেষণ করো এবং Detection ও Defense-এর অংশটি শিখো।
6. Challenge সমাধান করে পরের Chapter-এ যাও।

কোনো Code শুধু Copy-Paste করে চালিয়ে দেওয়া এই Repository-র উদ্দেশ্য নয়। প্রতিটি গুরুত্বপূর্ণ অংশ কেন লেখা হয়েছে এবং কীভাবে কাজ করে, সেটি বোঝার চেষ্টা করো।

## Repository-এর বর্তমান অবস্থা

এটি একটি চলমান Learning Project। Chapter-গুলো পর্যায়ক্রমে তৈরি ও পরিমার্জন করা হবে। প্রতিটি নতুন Chapter-এ নির্ভরযোগ্য Resource যাচাই, সহজ ভাষায় ব্যাখ্যা এবং Hands-on Practice-এর ওপর গুরুত্ব দেওয়া হবে।

**শেষ লক্ষ্য:** Security Tool শুধু ব্যবহার করতে পারা নয়, নিজের হাতে তৈরি করতে পারা; তার ভেতরের Mechanism বুঝতে পারা; এবং সেই Technique শনাক্ত ও প্রতিরোধ করতে পারা।
