# অধ্যায় ৮: Defense, Detection & Incident Response
## আক্রমণের চিহ্ন খুঁজে পাওয়া, প্রমাণ যাচাই করা এবং System নিরাপদ করা

Security Engineering-এর কাজ কোনো Attack Technique চিনে ফেলাতেই শেষ হয় না। একটি System-এ অস্বাভাবিক কিছু ঘটলে সেটি কী, কোথা থেকে শুরু হয়েছে, কতদূর ছড়িয়েছে এবং কীভাবে নিরাপদে ফিরতে হবে, তা বুঝতে হয়।

Detection হলো অস্বাভাবিক বা ক্ষতিকর আচরণের Evidence খুঁজে বের করা। Incident Response হলো সেই Evidence-এর ভিত্তিতে ঘটনা নিয়ন্ত্রণ, তদন্ত, নির্মূল এবং Recovery-এর প্রক্রিয়া।

এই অধ্যায়ে আমরা Logging, Monitoring, Indicators of Compromise, Detection Logic, Alert Triage এবং Incident Response-এর ভিত্তি শিখব। উদাহরণগুলো নিজের Lab ও Benign Event-এর ওপর নির্ভর করবে।

## শেখার লক্ষ্য

- Logging, Monitoring ও Detection-এর পার্থক্য বুঝবে।
- Event, Alert, Indicator ও Incident আলাদা করতে পারবে।
- Process, File ও Network Event থেকে Context তৈরি করতে পারবে।
- False Positive ও False Negative-এর প্রভাব বুঝবে।
- একটি সহজ Rule-based Detector তৈরি করতে পারবে।
- Incident Response-এর ধাপ ব্যাখ্যা করতে পারবে।
- Finding-এর Evidence ও Limitations নথিবদ্ধ করতে পারবে।

## ১. Logging, Monitoring ও Detection

এগুলো সম্পর্কিত হলেও এক নয়।

**Logging:** System-এ কী ঘটেছে তার Record তৈরি করা।

**Monitoring:** নির্দিষ্ট সময় ধরে System ও Event পর্যবেক্ষণ করা।

**Detection:** Event বা Event-এর Pattern থেকে Suspicious Activity শনাক্ত করার চেষ্টা।

**Alert:** Detection Logic কোনো শর্ত পূরণ হয়েছে বলে জানালে তৈরি হওয়া Notification।

**Incident:** যাচাইয়ের পর Security-সংক্রান্ত বাস্তব ঘটনা হিসেবে বিবেচিত পরিস্থিতি।

```mermaid
flowchart LR
    A["System Events"] --> B["Logs"]
    B --> C["Monitoring / Collection"]
    C --> D["Detection Logic"]
    D --> E["Alert"]
    E --> F["Triage"]
    F --> G["Confirmed Incident?"]
    G -->|"Yes"| H["Incident Response"]
    G -->|"No / Unclear"| I["Close or Investigate Further"]
```

প্রতিটি Alert Incident নয়। Monitoring System ভুলেও Alert তৈরি করতে পারে; আবার Detection Rule না থাকলে বাস্তব Incident অদেখা থেকে যেতে পারে।

## ২. কোন Event গুরুত্বপূর্ণ?

System-এর আচরণ বোঝার জন্য একাধিক ধরনের Event প্রয়োজন হতে পারে।

| Event Type | উদাহরণ | কেন কাজে লাগে |
|---|---|---|
| Authentication | Login Success/Failure | Account Misuse বোঝা |
| Process | Process Start/Exit | অস্বাভাবিক Execution বোঝা |
| File | Create/Modify/Delete | File Change বোঝা |
| Network | Connection/DNS Query | অস্বাভাবিক যোগাযোগ বোঝা |
| Privilege | Permission/Role Change | Privilege Escalation শনাক্তে সহায়ক |
| Configuration | Security Setting Change | Policy Change বোঝা |

একটি Event একা অনেক সময় অর্থপূর্ণ নয়। উদাহরণস্বরূপ, একটি Process File তৈরি করেছে। সেটি স্বাভাবিক Update হতে পারে, আবার সন্দেহজনক আচরণের অংশও হতে পারে। কোন User, কোন Process, কোন Path, কখন এবং কোন Context-এ ঘটেছে, সেগুলো দরকার।

## ৩. ভালো Log-এর বৈশিষ্ট্য

একটি Log Event-এ যতটা সম্ভব Structured Field থাকা উচিত:

- Timestamp এবং Time Zone
- Host বা Service Identifier
- Event Type
- Actor / User
- Process বা Component
- Target Resource
- Result
- Correlation ID
- Source ও Context

Log-এ Password, Session Token, API Key বা ব্যক্তিগত Sensitive Data রাখা যাবে না। Log নিজেও সুরক্ষিত রাখতে হবে, কারণ Attacker Log পরিবর্তন বা মুছে ফেলতে চাইতে পারে।

### Structured Event-এর উদাহরণ

```json
{
  "timestamp": "2026-12-03T10:15:30Z",
  "host": "lab-vm-01",
  "event_type": "file_created",
  "process": "benign-simulator",
  "path": "/tmp/security-lab/report.txt",
  "result": "success"
}
```

এটি একটি Benign Lab Event-এর উদাহরণ। বাস্তব Log Design-এ Schema Version, User Context এবং Event Source-ও প্রয়োজন হতে পারে।

## ৪. Indicator of Compromise (IoC)

IoC হলো এমন Artifact বা Signal, যা কোনো Compromise-এর সঙ্গে সম্পর্কিত হতে পারে।

উদাহরণ:

- পরিচিত Malicious File Hash
- সন্দেহজনক Domain
- অস্বাভাবিক Process Path
- Unexpected Persistence Artifact
- Unusual Outbound Connection
- Unauthorized Account বা Privilege Change

IoC-কে Context ছাড়া ব্যবহার করলে ভুল সিদ্ধান্ত হতে পারে। একটি IP Address বহু বৈধ Service ব্যবহার করতে পারে। একটি File Name সহজেই পরিবর্তন করা যায়। তাই একাধিক Evidence Correlate করা দরকার।

### IoC বনাম Behavior

**IoC:** “এই Hash আগে একটি Malicious Sample-এর সঙ্গে যুক্ত ছিল।”

**Behavior:** “এই Process অস্বাভাবিকভাবে বহু File পরিবর্তন করেছে।”

Hash বদলালে IoC দুর্বল হতে পারে; কিন্তু Behavior-based Detection একই ধরনের আচরণ নতুন Sample-এও ধরতে পারে। বাস্তবে দুই ধরনের Detection একসঙ্গে দরকার।

## ৫. Detection Rule কীভাবে ভাববে?

Detection Rule তৈরি করার আগে একটি পরিষ্কার Hypothesis লিখো।

উদাহরণ: “একটি Process খুব অল্প সময়ে Lab Directory-তে অস্বাভাবিক সংখ্যক File পরিবর্তন করলে Alert তৈরি হবে।”

এখানে প্রয়োজন:

1. কোন Event সংগ্রহ হবে?
2. কোন Directory Scope-এ পরীক্ষা হবে?
3. কত সময়ের Window?
4. কত Event হলে Alert?
5. কোন Benign Program এমন আচরণ করতে পারে?
6. Alert-এর Evidence কীভাবে দেখানো হবে?

```mermaid
flowchart TD
    A["Detection Hypothesis"] --> B["Define Event Schema"]
    B --> C["Collect Events"]
    C --> D["Apply Rule / Threshold"]
    D --> E{"Condition Met?"}
    E -->|"No"| F["Continue Monitoring"]
    E -->|"Yes"| G["Create Alert with Evidence"]
    G --> H["Analyst Triage"]
    H --> I["Tune Rule"]
```

Threshold খুব কম হলে False Positive বাড়ে। খুব বেশি হলে গুরুত্বপূর্ণ ঘটনা Miss হতে পারে। Rule-কে বাস্তব Benign Workload দিয়ে Test ও Tune করতে হবে।

## ৬. False Positive ও False Negative

**False Positive:** Detection Rule Alert দিয়েছে, কিন্তু বাস্তবে Malicious Activity ছিল না।

**False Negative:** বাস্তবে Malicious Activity হয়েছে, কিন্তু Detection সেটি ধরতে পারেনি।

| বাস্তব অবস্থা | Alert | ফল |
|---|---|---|
| Benign | Alert | False Positive |
| Malicious | Alert | True Positive |
| Benign | No Alert | True Negative |
| Malicious | No Alert | False Negative |

Detection-এর লক্ষ্য শুধু বেশি Alert তৈরি করা নয়। Useful Signal তৈরি করা, যাতে Analyst অপ্রয়োজনীয় Alert-এ ডুবে না যায় এবং গুরুত্বপূর্ণ ঘটনা মিস না করে।

## ৭. Alert Triage: প্রথমে কী যাচাই করবে?

একটি Alert এলে তাড়াহুড়ো করে System বন্ধ করা বা File Delete করা ঠিক নয়। প্রথমে Evidence ও Context সংগ্রহ করো।

প্রাথমিক প্রশ্ন:

- Alert কখন তৈরি হয়েছে?
- কোন Host ও User জড়িত?
- কোন Process Event তৈরি করেছে?
- Process-এর Parent কী?
- File Path ও Hash কী?
- Network Connection হয়েছিল কি?
- একই সময়ে অন্য Host-এ একই আচরণ দেখা গেছে?
- এটি অনুমোদিত Change বা Scheduled Job হতে পারে কি?

```mermaid
flowchart TD
    A["Alert Received"] --> B["Validate Alert Data"]
    B --> C["Collect Host / User / Process Context"]
    C --> D["Correlate Related Events"]
    D --> E{"Evidence supports incident?"}
    E -->|"No"| F["Document & Close / Tune"]
    E -->|"Unclear"| G["Continue Investigation"]
    E -->|"Yes"| H["Escalate & Contain"]
```

## ৮. Incident Response: প্রস্তুতি থেকে Recovery

Incident Response শুধু Attack হওয়ার পর শুরু হয় না। একটি Organization আগে থেকেই দায়িত্ব, যোগাযোগ, Backup, Logging, Access Control এবং Response Procedure প্রস্তুত রাখে। ঘটনা ঘটলে সেই প্রস্তুতির ভিত্তিতে Detection, Response ও Recovery পরিচালিত হয়।

NIST-এর বর্তমান SP 800-61 Revision 3, Cybersecurity Framework 2.0-এর ছয়টি Function-এর সঙ্গে Incident Response-কে যুক্ত করে। এখানে তিনটি Function প্রস্তুতি ও ঝুঁকি ব্যবস্থাপনায় সহায়তা করে, আর তিনটি Function Incident সামলানোর কাজকে কেন্দ্র করে।

| Function | সহজ অর্থ |
|---|---|
| Govern | নীতি, দায়িত্ব ও Risk Management-এর দিকনির্দেশনা |
| Identify | Asset ও Cybersecurity Risk বোঝা |
| Protect | ঝুঁকি কমানোর Safeguard প্রয়োগ |
| Detect | সম্ভাব্য Attack বা Compromise খুঁজে বের করা |
| Respond | শনাক্ত ঘটনার বিষয়ে পদক্ষেপ নেওয়া |
| Recover | ক্ষতিগ্রস্ত Asset ও Operation পুনরুদ্ধার |

```mermaid
flowchart TB
    subgraph PREP["প্রস্তুতি ও Risk Management"]
      G["Govern"] --- I["Identify"] --- P["Protect"]
    end
    subgraph IR["Incident Response"]
      D["Detect"] --> R["Respond"] --> RC["Recover"]
    end
    L["Continuous Improvement"] -. "Lessons learned" .-> PREP
    L -. "Lessons learned" .-> IR
    PREP --> IR
```

Incident-এর সময় **Containment**, **Eradication** এবং **Recovery**-এর মতো Operational Action প্রয়োজন হতে পারে। এগুলোকে সবসময় একটির পর একটি আলাদা, কঠোর Phase হিসেবে ভাববে না। বাস্তব পরিস্থিতিতে Investigation, Evidence Preservation এবং Containment পাশাপাশি চলতে পারে। Organization-এর Playbook ও অনুমোদিত দায়িত্ব অনুযায়ী কাজ করতে হবে।

### Evidence Preservation

Investigation-এর সময় Evidence নষ্ট না করা গুরুত্বপূর্ণ। প্রয়োজন অনুযায়ী:

- Original Log অপরিবর্তিতভাবে সংরক্ষণ
- File Hash নেওয়া
- Timestamp ও Time Zone নথিবদ্ধ
- কে কখন Evidence সংগ্রহ করেছে তা লেখা
- Evidence-এর Access সীমিত রাখা
- অনুমোদিত Process অনুসরণ করা

কোনো Incident-এ Evidence সংগ্রহের নিয়ম Organization-এর Policy ও আইনগত প্রয়োজন অনুযায়ী হতে পারে।

## ৯. Defense in Depth

একটি Security Control ব্যর্থ হলে যেন পুরো System ভেঙে না পড়ে, সে জন্য একাধিক স্তরে প্রতিরক্ষা তৈরি করা হয়।

উদাহরণ:

- Identity ও Access Control
- Least Privilege
- Patch Management
- Network Segmentation
- Endpoint Protection
- Centralized Logging
- Backup ও Recovery
- Incident Response Practice

```mermaid
flowchart TB
    A["Users & Identity Controls"]
    B["Application Security"]
    C["Host Hardening"]
    D["Network Segmentation"]
    E["Monitoring & Detection"]
    F["Backup & Recovery"]
    A --> B --> C --> D --> E --> F
```

চিত্রটি Layered Defense বোঝানোর জন্য। বাস্তবে এগুলো ধারাবাহিক Pipeline নয়; একাধিক স্তর একসঙ্গে কাজ করে।

## Hands-on Lab

### Lab A: Log পড়া

Linux Machine-এ নিজের User-এর Process ও Authentication-সংক্রান্ত উপলভ্য Log দেখো। Distribution অনুযায়ী Log Location ও Permission আলাদা হতে পারে। Sensitive Log প্রকাশ্যে Share করবে না।

### Lab B: Structured Event তৈরি

নিজের Benign Simulator থেকে JSON Event তৈরি করো। প্রতিটি Event-এ Timestamp, Event Type, Process ও Target Path রাখো।

### Lab C: Simple Threshold Detection

একটি Script লিখো, যা একটি নির্দিষ্ট Lab Log File পড়ে 60 সেকেন্ডের মধ্যে একই Simulator-এর File Event নির্দিষ্ট সংখ্যার বেশি হলে Alert তৈরি করবে। Threshold Configurable রাখো।

### Lab D: False Positive Test

- স্বাভাবিকভাবে 1-2টি File তৈরি করো।
- তারপর Test-এর জন্য অনেকগুলো File তৈরি করো।
- Threshold বদলে Alert-এর আচরণ দেখো।
- কোন Configuration-এ False Positive বাড়ছে, নোট করো।

## Mini Project: Lab Event Detector

একটি ছোট Detector তৈরি করো, যা শুধু নিজের Lab Simulator-এর Event Log বিশ্লেষণ করবে।

### Input

প্রতি Line-এ একটি JSON Event।

### Detection Rule

- নির্দিষ্ট Lab Directory-র Event বিবেচনা করবে।
- একটি Time Window-এর মধ্যে File Create/Modify Event Count করবে।
- Configurable Threshold অতিক্রম করলে Alert দেবে।
- Alert-এর সঙ্গে সংশ্লিষ্ট Event List দেখাবে।

### Output

- Alert ID
- Time Window
- Process Name
- Event Count
- Affected Path
- Supporting Event
- Rule Version

Detector যেন নিজে কোনো File Delete, Process Kill বা System Change না করে। এটি Read-only Analysis Tool হবে।

## সাধারণ ভুল ধারণা

1. **Alert মানেই Incident।** Alert হলো Investigation-এর সূত্র; যাচাই প্রয়োজন।
2. **একটি IoC-ই যথেষ্ট।** Context ও Correlation ছাড়া ভুল সিদ্ধান্ত হতে পারে।
3. **বেশি Alert মানেই ভালো Detection।** Noise বেড়ে গেলে গুরুত্বপূর্ণ Signal হারিয়ে যায়।
4. **Log থাকলেই Investigation সম্ভব।** Log অসম্পূর্ণ, পরিবর্তিত বা Context-বিহীন হতে পারে।
5. **Containment মানেই সব Evidence মুছে ফেলা।** আগে Evidence Preservation ও অনুমোদিত Response Plan বিবেচনা করতে হয়।

## নিজেকে যাচাই করো

1. Logging, Monitoring ও Detection-এর পার্থক্য কী?
2. Alert এবং Confirmed Incident এক নয় কেন?
3. IoC ও Behavior-based Detection-এর সুবিধা-সীমাবদ্ধতা কী?
4. False Positive ও False Negative-এর প্রভাব কী?
5. Detection Rule-এ Time Window ও Threshold কেন দরকার?
6. Incident Response-এ Evidence Preservation গুরুত্বপূর্ণ কেন?
7. Defense in Depth একক Security Control-এর চেয়ে কার্যকর কেন?

## শেখার পথের সমাপ্তি: এখন কীভাবে এগোবে?

এই Repository-র প্রাথমিক Learning Path-এর আটটি অধ্যায় শেষ করলে তোমার হাতে থাকবে:

- C, Memory, Process ও Linux-এর ভিত্তি
- Network ও Socket-এর ধারণা
- অনুমোদিত Reconnaissance ও Discovery
- Memory Safety ও Low-level Bug বোঝার ভিত্তি
- Web Application Security-এর মৌলিক ধারণা
- Malware Analysis-এর নিরাপদ Workflow
- Binary ও Reverse Engineering-এর প্রাথমিক দক্ষতা
- Logging, Detection ও Incident Response-এর ভিত্তি

এটি Security Expert হয়ে যাওয়ার নিশ্চয়তা নয়; বরং পরবর্তী গভীর অধ্যয়নের জন্য একটি ভিত্তি। এখন প্রতিটি Track-এ ছোট Project, CTF, Research Paper এবং বাস্তব Defensive Engineering Practice দিয়ে দক্ষতা বাড়াও।

## References

- [NIST Computer Security Incident Handling Guide (SP 800-61)](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [CISA](https://www.cisa.gov/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
