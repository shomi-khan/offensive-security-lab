# Offensive Security Knowledge Hub

**বাংলাভিত্তিক Offensive Security জ্ঞানভান্ডার ও হাতে-কলমে শেখার সংগ্রহশালা**

এই repository-র লক্ষ্য হলো Offensive Security-কে শুধু attack command বা tool ব্যবহারের মধ্যে সীমাবদ্ধ না রেখে computer systems, software, networks এবং security failure-এর ভেতরের কার্যপ্রণালি শেখানো। প্রতিটি category-তে প্রয়োজন অনুযায়ী ভিত্তিমূলক ধারণা, technical explanation, practical exercise, investigation, detection এবং defense সাজানো হবে।

## শেখার দর্শন

> **Attack First, Understand Deeply, Defend Effectively.**

Attack-ভিত্তিক বিষয় শেখার ক্ষেত্রে নিরাপদ ও অনুমোদিত lab-এ demonstration দিয়ে শুরু করা হবে। এরপর কী ঘটেছে তা পর্যবেক্ষণ, attack-এর পেছনের technical কারণ বোঝা, defense শেখা এবং practice করা হবে। তবে নিরাপদ ও অর্থপূর্ণভাবে lab চালানোর জন্য যে prerequisite আগে জানা জরুরি, তা শুরুতেই শেখানো হবে। Attack-সংশ্লিষ্ট নয় এমন বিষয়ে সেই topic-এর জন্য স্বাভাবিক learning sequence অনুসরণ করা হবে।

## জ্ঞানভান্ডারের কাঠামো

```text
Knowledge Hub
└── Category
    ├── README.md                 # Category-র পরিধি ও শেখার পথ
    ├── foundations/              # প্রাসঙ্গিক হলে ভিত্তিমূলক বিষয়
    ├── attacks/                  # প্রতিটি attack-এর জন্য আলাদা folder
    ├── analysis-and-defense/     # প্রয়োজন অনুযায়ী বিশ্লেষণ ও প্রতিরক্ষা
    └── <chapter>/
        ├── README.md
        └── prerequisites/        # প্রতিটি প্রকৃত prerequisite-এর আলাদা Markdown file
```

এখানে দেখানো group folder-গুলো উদাহরণ, বাধ্যতামূলক কাঠামো নয়। প্রতিটি category তার বিষয় অনুযায়ী উপযুক্ত taxonomy ব্যবহার করবে। মূল স্তরবিন্যাস হবে **Knowledge Hub → Category → Chapter → Lab/Challenge**।

## Category ও শেখার পথ

নিচে ১৫টি category-র শেখার পথ দেওয়া হয়েছে। প্রতিটি category-র README সংশ্লিষ্ট বিষয়গুলোর সূচি এবং roadmap হিসেবে কাজ করবে। Chapter file-গুলোতে আপাতত বিষয়বস্তু ও learning goal নির্ধারণ করা হয়েছে; পূর্ণাঙ্গ tutorial, prerequisite ব্যাখ্যা এবং lab ধাপে ধাপে তৈরি ও review করা হবে।

| # | Category | কী শেখানো হবে | শেখার পথ |
|---|---|---|---|
| 1 | **কম্পিউটার ও নিরাপত্তার ভিত্তি (Computer & Security Fundamentals)** | Computing, programming, operating system, networking এবং security-র মৌলিক ধারণা। | [শেখার পথ দেখুন](./categories/01-foundations-of-computer-and-security/README.md) |
| 2 | **Low-Level Security ও Exploitation** | Memory corruption, binary execution, exploitation mechanics, debugging, mitigation এবং নিরাপদ native code। | [শেখার পথ দেখুন](./categories/02-low-level-security-and-exploitation/README.md) |
| 3 | **Operating System Security** | Linux ও Windows security architecture, privilege boundary, isolation, local attack path, auditing এবং hardening। | [শেখার পথ দেখুন](./categories/03-operating-system-security/README.md) |
| 4 | **Networking ও Network Security** | Network fundamentals, protocol behavior, packet analysis, network attack, monitoring এবং defense। | [শেখার পথ দেখুন](./categories/04-networking/README.md) |
| 5 | **Web ও API Security** | HTTP, browser security boundary, web vulnerability, API authorization, secure implementation এবং testing। | [শেখার পথ দেখুন](./categories/05-web-and-api-security/README.md) |
| 6 | **পরিচয়, Authentication ও Application Security** | Identity, credential, authentication, authorization, session, federation, application trust এবং সংশ্লিষ্ট attack। | [শেখার পথ দেখুন](./categories/06-identity-authentication-and-application-security/README.md) |
| 7 | **Cryptography ও Applied Cryptography** | Cryptographic building block, protocol, key management, implementation pitfall এবং verification। | [শেখার পথ দেখুন](./categories/07-cryptography-and-applied-cryptography/README.md) |
| 8 | **Reverse Engineering** | Executable format, static/dynamic analysis, disassembly, debugging, software behavior এবং binary inspection। | [শেখার পথ দেখুন](./categories/08-reverse-engineering/README.md) |
| 9 | **Malware Analysis** | নিরাপদ malware triage, static/dynamic behavior analysis, indicator, detection এবং defensive reporting। | [শেখার পথ দেখুন](./categories/09-malware-analysis/README.md) |
| 10 | **Cloud Security** | Cloud identity, infrastructure, workload, storage, network, control-plane security, monitoring এবং misconfiguration analysis। | [শেখার পথ দেখুন](./categories/10-cloud-security/README.md) |
| 11 | **Container ও Kubernetes Security** | Container isolation, image/build security, Kubernetes architecture, workload control, runtime threat এবং defense। | [শেখার পথ দেখুন](./categories/11-container-and-kubernetes-security/README.md) |
| 12 | **Wireless ও Radio Network Security** | RF fundamentals, Wi-Fi/Bluetooth protocol, wireless assessment, traffic analysis এবং defensive monitoring। | [শেখার পথ দেখুন](./categories/12-wireless-and-radio-network-security/README.md) |
| 13 | **Mobile ও IoT Security** | Mobile platform, embedded device, firmware, device communication এবং IoT defense। | [শেখার পথ দেখুন](./categories/13-mobile-and-iot-security/README.md) |
| 14 | **Detection, Incident Response ও Digital Forensics** | Security telemetry, detection engineering, alert triage, incident handling, evidence preservation এবং forensic analysis। | [শেখার পথ দেখুন](./categories/14-detection-incident-response-and-digital-forensics/README.md) |
| 15 | **Security Engineering ও Secure Design** | Threat modeling, secure architecture/coding, software supply chain, security testing এবং continuous verification। | [শেখার পথ দেখুন](./categories/15-security-engineering-and-secure-design/README.md) |

## Chapter ও Content-এর নিয়ম

- [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md)-এ repository-র chapter structure, prerequisite file, attack folder এবং lab-এর নিয়ম নির্ধারণ করা হয়েছে।
- [Agent Content Review Guide](AGENT_CONTENT_REVIEW.md)-এ chapter ধরে content review করার পদ্ধতি, লেখার মান, terminology, Mermaid diagram-এর শুদ্ধতা এবং beginner-দের বোঝার সুবিধা যাচাইয়ের নিয়ম দেওয়া হয়েছে।
- ব্যাখ্যা, সাধারণ heading, নির্দেশনা, উদাহরণ এবং diagram-এর label বাংলায় লিখতে হবে। প্রয়োজনীয় technical term ইংরেজিতে রাখা যাবে।
- Code, command, API, protocol name, configuration key, identifier, file path এবং tool-এর নিজস্ব syntax অনুবাদ করা যাবে না।

## শেখার ক্রম

Category roadmap শেখার দিকনির্দেশনা, কঠোর prerequisite chain নয়। প্রতিটি chapter-এ **শুরু করার আগে যা জানা জরুরি**, **নির্দিষ্ট অংশ বুঝতে যা লাগবে**, এবং **ঐচ্ছিক পটভূমি** আলাদা করে দেখাতে হবে। আগের সব chapter শেষ না করেও প্রকৃত prerequisite জানা থাকলে পরের chapter শুরু করা যাবে।

## নিরাপত্তা ও দায়িত্বশীল শেখা

- শুধু নিজের system, উদ্দেশ্যপ্রণোদিত isolated lab, অথবা স্পষ্ট অনুমতি পাওয়া system-এ practice করুন।
- Malware ও exploit demonstration নিয়ন্ত্রিত এবং প্রয়োজনে disposable environment-এর মধ্যে রাখুন।
- প্রতিটি lab-এ scope, prerequisite, setup, প্রত্যাশিত observation, cleanup এবং defensive learning outcome উল্লেখ করতে হবে।
- অনুমতি ছাড়া তৃতীয় পক্ষের system-এ প্রবেশ, বিঘ্ন সৃষ্টি বা তথ্য সংগ্রহের কাজে এই repository ব্যবহার করা যাবে না।

## উন্নয়ন পরিকল্পনা

1. Category ও chapter-এর মানচিত্র তৈরি এবং যাচাই করা।
2. প্রথমে **Low-Level Security & Exploitation** category তৈরি করা, এর shared foundations এবং আলাদা attack chapter-সহ।
3. একবারে একটি chapter সম্পন্ন করা: prerequisite, ব্যাখ্যা, diagram, hands-on practice, defense এবং review।
4. পরবর্তী category-তে যাওয়ার আগে learning flow ও category-গুলোর পারস্পরিক dependency যাচাই করা।

বর্তমানে repository-তে মূলত learning architecture ও chapter plan রয়েছে; সব category-র পূর্ণাঙ্গ content এখনো তৈরি হয়নি।
