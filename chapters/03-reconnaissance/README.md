# অধ্যায় ৩: Reconnaissance & Network Discovery
## অজানা System সম্পর্কে অনুমান নয়, প্রমাণভিত্তিক ধারণা তৈরি

কোনো বাড়িতে ঢোকার আগে তার ঠিকানা, প্রবেশপথ এবং আশপাশের পরিবেশ সম্পর্কে ধারণা নেওয়া স্বাভাবিক। Cybersecurity-তেও একই যুক্তি কাজ করে। কোনো System পরীক্ষা করতে গেলে প্রথমে জানতে হয়, সেখানে কী কী Asset আছে, কোন Service চালু, কোন Network Path দিয়ে যোগাযোগ হচ্ছে এবং কোন জায়গাগুলো পরীক্ষা করার অনুমতি রয়েছে।

এই তথ্য সংগ্রহের পর্যায়কে Reconnaissance বলা হয়। এটি শুধু আক্রমণকারীর কাজ নয়; Penetration Tester, Security Engineer এবং System Administrator-ও নিজেদের Infrastructure বোঝার জন্য Reconnaissance করেন।

এই অধ্যায়ের প্রতিটি পরীক্ষা নিজের Lab, নিজের Device অথবা স্পষ্ট অনুমতিপ্রাপ্ত Target-এ সীমাবদ্ধ রাখবে। অনুমতি ছাড়া Public Host Scan করবে না।

## শেখার লক্ষ্য

- Reconnaissance, Enumeration ও Discovery-এর পার্থক্য বুঝবে।
- Passive ও Active Reconnaissance আলাদা করতে পারবে।
- Host, Port ও Service সম্পর্কে তথ্য সংগ্রহ করতে পারবে।
- Open, Closed ও Filtered Result-এর সীমাবদ্ধতা বুঝবে।
- TCP Connection-এর ভিত্তিতে একটি সীমিত Local Port Checker তৈরি করতে পারবে।
- Scan Result থেকে Asset Inventory ও সংক্ষিপ্ত Report তৈরি করতে পারবে।

## ১. Reconnaissance-এর জায়গা কোথায়?

একটি Security Assessment সাধারণত Scope নির্ধারণ দিয়ে শুরু হয়। Scope না জানলে কোন Host পরীক্ষা করা বৈধ, কোন সময় পরীক্ষা করা যাবে, কতটা Traffic গ্রহণযোগ্য, এসব অনিশ্চিত থাকে।

```mermaid
flowchart TD
    A["Assessment অনুমোদন ও Scope"] --> B["Reconnaissance"]
    B --> C["Discovery"]
    C --> D["Enumeration"]
    D --> E["Validation"]
    E --> F["Findings ও Risk Analysis"]
    F --> G["Report ও Remediation"]
```

- **Reconnaissance:** Target সম্পর্কে প্রাথমিক তথ্য সংগ্রহ।
- **Discovery:** কোন Host, Service বা Resource উপস্থিত তা খুঁজে বের করা।
- **Enumeration:** পাওয়া Service থেকে আরও নির্দিষ্ট তথ্য বোঝা।
- **Validation:** তথ্য সত্য কি না এবং Security Impact আছে কি না যাচাই।
- **Reporting:** প্রমাণ, সীমাবদ্ধতা ও সুপারিশ নথিবদ্ধ করা।

বাস্তবে এই ধাপগুলো সবসময় সরল রেখায় চলে না। নতুন তথ্য পেলে আগের ধাপে ফিরে যেতে হতে পারে।

## ২. Passive ও Active Reconnaissance

### Passive Reconnaissance

এখানে Target-এর সঙ্গে সরাসরি নতুন Network Interaction না করেই তথ্য সংগ্রহ করা হয়। উদাহরণ:

- নিজের প্রতিষ্ঠানের Asset Inventory পড়া
- Public Documentation দেখা
- আগে থেকে সংগৃহীত DNS Record বিশ্লেষণ
- প্রকাশ্য Certificate বা Configuration তথ্য পর্যালোচনা

Passive মানেই কোনো Log-এ চিহ্ন থাকবে না, এমন নিশ্চয়তা নেই। তুমি যে Website বা Data Source ব্যবহার করছ, সেখানে তোমার Access Log হতে পারে।

### Active Reconnaissance

এখানে Target-এর সঙ্গে সরাসরি যোগাযোগ করা হয়। যেমন:

- নির্দিষ্ট Host-এ TCP Connection Attempt
- অনুমোদিত Service-এর Response পরীক্ষা
- Lab Host-এ HTTP Request পাঠানো

Active পরীক্ষা Target-এর Log-এ দেখা যেতে পারে, Network Alert তৈরি করতে পারে এবং ভুলভাবে করলে Service-এর ওপর Load ফেলতে পারে।

```mermaid
flowchart LR
    A["তথ্য সংগ্রহ"]
    A --> B["Passive"]
    A --> C["Active"]
    B --> D["Existing / Public Information"]
    C --> E["Direct Probe to Authorized Target"]
    D --> F["Hypothesis"]
    E --> F
    F --> G["Evidence দিয়ে যাচাই"]
```

## ৩. Scope: কোথায় থামতে হবে?

Scope হলো Assessment-এর অনুমোদিত সীমানা। এতে থাকতে পারে:

- অনুমোদিত IP Address বা Domain
- অনুমোদিত Application ও Environment
- পরীক্ষার সময়
- নিষিদ্ধ Technique
- Traffic বা Rate-এর সীমা
- জরুরি অবস্থায় যোগাযোগের পদ্ধতি

একটি IP Address জানা মানেই সেটি Scan করার অনুমতি পাওয়া নয়। Cloud Provider, Shared Hosting বা Third-party Infrastructure-এর ক্ষেত্রে একটি IP-তে একাধিক প্রতিষ্ঠানের Service থাকতে পারে।

**নিয়ম:** Target-এর মালিকানা বা লিখিত অনুমতি নিশ্চিত না হলে Active Scan করবে না। শেখার জন্য Localhost ও নিজের Virtual Lab যথেষ্ট।

## ৪. Host Discovery

Host Discovery-এর উদ্দেশ্য হলো নির্দিষ্ট Network Scope-এ কোন Host সাড়া দিচ্ছে তা বোঝা। Ping বা ICMP Echo একটি পরিচিত পদ্ধতি, কিন্তু সব Host Ping-এর উত্তর দেয় না। Firewall ICMP Block করতে পারে, Host ঘুমিয়ে থাকতে পারে অথবা Network Policy Response বন্ধ রাখতে পারে।

তাই:

- Ping-এর উত্তর পাওয়া মানেই Host-এর সব Service Available নয়।
- Ping-এর উত্তর না পাওয়া মানেই Host বন্ধ নয়।
- একাধিক Discovery Method-এর Result একসঙ্গে বিবেচনা করতে হয়।

নিজের Machine-এ দেখো:

```bash
ip addr
ip route
ip neigh
ping -c 3 127.0.0.1
```

`127.0.0.1` হলো IPv4 Loopback Address। এটি নিজের Machine-এর Network Stack-এর দিকে নির্দেশ করে।

## ৫. Port ও Service Discovery

একটি Host-এ একাধিক Application Network Connection গ্রহণ করতে পারে। Transport Layer-এর Port Number দিয়ে নির্দিষ্ট Endpoint চিহ্নিত করা হয়।

Port-এর পরিচিত State:

| State | সাধারণ অর্থ | সতর্কতা |
|---|---|---|
| Open | Probe-এ Listener বা Service সাড়া দিয়েছে | Service নিরাপদ এমন প্রমাণ নয় |
| Closed | Host সাড়া দিয়েছে, কিন্তু ঐ Port-এ Listener নেই | Firewall/Network আচরণ ফল বদলাতে পারে |
| Filtered | Filtering-এর কারণে নিশ্চিত সিদ্ধান্ত সম্ভব হয়নি | Timeout-কে Closed বলা যাবে না |
| Unknown | পর্যাপ্ত প্রমাণ নেই | আরও বৈধ পর্যবেক্ষণ প্রয়োজন |

Port Checker সাধারণত Connection Attempt করে। Connection সফল হলে Open-এর প্রমাণ মেলে। Connection Refused হলে Closed হওয়ার ইঙ্গিত পাওয়া যায়। Timeout হলে কারণ নিশ্চিত নয়: Firewall, Packet Loss, Routing, Rate Limit বা Host Unavailable হতে পারে।

```mermaid
flowchart TD
    A["অনুমোদিত Host-এ TCP Connect Attempt"] --> B{"ফলাফল"}
    B -->|"Connection সফল"| C["Open-এর প্রমাণ"]
    B -->|"Connection Refused"| D["Closed হওয়ার ইঙ্গিত"]
    B -->|"Timeout"| E["Filtered / Unreachable / Unknown"]
    C --> F["Result ও Timestamp সংরক্ষণ"]
    D --> F
    E --> F
```

## ৬. Service Identification: Port Number কেন যথেষ্ট নয়?

ধরা যাক, Port 443 Open। প্রচলিতভাবে HTTPS এই Port ব্যবহার করে, কিন্তু শুধু Port Number দেখে নিশ্চিত হওয়া যায় না যে সেখানে HTTPS-ই চলছে।

Service Identification-এর জন্য বিভিন্ন Evidence থাকতে পারে:

- Protocol Handshake
- Service Banner
- Application Response
- TLS Certificate
- Configuration ও Asset Inventory

Banner সবসময় নির্ভরযোগ্য নয়। কোনো Service ভুল বা ইচ্ছাকৃতভাবে অন্য Version দেখাতে পারে। তাই Report-এ Observation এবং Verified Fact আলাদা করে লিখবে।

## ৭. Scan-এর সীমাবদ্ধতা

Scan Result কোনো Host-এর চিরস্থায়ী সত্য নয়। এটি নির্দিষ্ট সময়ের একটি Snapshot।

Result প্রভাবিত করতে পারে:

- Firewall ও Network ACL
- Routing ও NAT
- Packet Loss
- Service Start/Stop
- Timeout
- Rate Limiting
- Scanner-এর Permission
- ভুল Interface বা ভুল Target

একই Port একবার Open এবং পরে Closed দেখা গেলে সেটি সবসময় Scanner-এর Bug নয়। Service-এর অবস্থা বদলে থাকতে পারে।

## Hands-on Lab

### Lab A: নিজের Listening Service Inventory

```bash
ss -lnt
ss -lun
```

- TCP Listening Port দেখো।
- UDP Socket দেখো।
- কোন Process কোন Port ব্যবহার করছে, তা দেখতে প্রয়োজনীয় Permission সহ `ss -lntup` ব্যবহার করো।
- অচেনা Service দেখলে আগে Process ও Configuration যাচাই করো; অকারণে বন্ধ করবে না।

### Lab B: Local Test Server

একটি Terminal-এ Python-এর Built-in HTTP Server চালাও:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

অন্য Terminal-এ:

```bash
curl -v http://127.0.0.1:8000/
ss -lnt
```

এখন Server বন্ধ করে আবার Request করো। Connection সফল ও ব্যর্থ হওয়ার পার্থক্য পর্যবেক্ষণ করো।

### Lab C: Wireshark-এ Connection পর্যবেক্ষণ

নিজের Localhost বা Lab Interface-এর Traffic Capture করো। TCP Handshake এবং Connection Close-এর Packet খুঁজে বের করো। Capture Filter ও Display Filter-এর পার্থক্যও শিখে নাও।

## Mini Project: Safe TCP Port Checker

একটি ছোট Port Checker তৈরি করো, যা কেবল Localhost বা স্পষ্টভাবে Allowlist-এ থাকা Private Lab Address পরীক্ষা করবে।

### Requirements

1. Target ও ছোট Port List Input হিসেবে নেবে।
2. Default Target হবে `127.0.0.1`।
3. Allowlist-এর বাইরে Target হলে পরীক্ষা বন্ধ করবে।
4. প্রতিটি Connection-এর Timeout থাকবে।
5. Concurrency সীমিত থাকবে।
6. প্রতিটি Result-এ Port, State, Duration ও Timestamp থাকবে।
7. Error হলে Error Reason সংরক্ষণ করবে।
8. কোনো Banner Grabbing, Exploit Attempt বা Public Network Scanning থাকবে না।

### Architecture

```mermaid
flowchart TD
    A["User Input"] --> B["Target Allowlist Validation"]
    B --> C{"Allowed?"}
    C -->|"No"| D["Reject Request"]
    C -->|"Yes"| E["Validate Port List"]
    E --> F["Bounded Worker Pool"]
    F --> G["Local TCP Connect Check"]
    G --> H["Classify Result"]
    H --> I["Timestamped Report"]
```

### Test Cases

- Localhost-এর একটি Open Port পরীক্ষা।
- Localhost-এর একটি Closed Port পরীক্ষা।
- ভুল Port Input।
- Allowlist-এর বাইরের Target।
- Timeout-এর ঘটনা।
- একই Port একাধিকবার দিলে কী হবে।

## Detection & Defense

Reconnaissance Pattern শনাক্ত করতে Network Monitoring-এ দেখা যেতে পারে:

- অল্প সময়ে অনেক Port-এ Connection Attempt
- একাধিক Host-এ একই ধরনের Probe
- Repeated Connection Failure
- অস্বাভাবিক Source থেকে Service Discovery
- Firewall Log-এ Repeated Deny Event

তবে একটি Scan Pattern দেখেই কাউকে Malicious বলা ঠিক নয়। Vulnerability Scanner, Monitoring System এবং Administrator-এর কাজেও এমন Traffic হতে পারে। Context, অনুমোদিত Change Window এবং Asset Inventory মিলিয়ে Alert Triage করতে হয়।

প্রতিরোধের দিক থেকে:

- অপ্রয়োজনীয় Service বন্ধ রাখা
- Firewall-এ Least Privilege Rule
- Service-কে প্রয়োজনীয় Interface-এ Bind করা
- Asset Inventory আপডেট রাখা
- Network Log ও Alert সংরক্ষণ
- Rate Limit এবং Monitoring প্রয়োগ

## Report লেখার নমুনা

একটি Discovery Report-এ অন্তত থাকবে:

| Field | উদাহরণ |
|---|---|
| Assessment Scope | 127.0.0.1 |
| Authorization | Local Lab |
| Timestamp | পরীক্ষার সময় |
| Method | TCP Connect |
| Ports | 8000, 8080 |
| Result | Open / Closed / Unknown |
| Limitations | Timeout ও Firewall-এর প্রভাব |
| Evidence | Command Output / Capture |

Observation-কে Finding হিসেবে বাড়িয়ে লিখবে না। “Port 8000 Open ছিল” একটি Observation; “এটি Vulnerable” বলার জন্য আলাদা Evidence দরকার।

## সাধারণ ভুল ধারণা

1. **Ping না করলে Host নেই।** ভুল; ICMP Block হতে পারে।
2. **Port Open মানেই Vulnerability।** ভুল; এটি শুধু Listening Service-এর Evidence।
3. **Port Number Service নিশ্চিত করে।** ভুল; Protocol Response যাচাই দরকার।
4. **Timeout মানেই Port Closed।** ভুল; Timeout-এর একাধিক কারণ আছে।
5. **একবার Scan করলেই পূর্ণ Asset Inventory পাওয়া যায়।** ভুল; Scope, Timing ও Visibility সীমিত।

## নিজেকে যাচাই করো

1. Passive ও Active Reconnaissance-এর পার্থক্য কী?
2. Scope নির্ধারণ ছাড়া Scan শুরু করা বিপজ্জনক কেন?
3. Open, Closed ও Filtered State-এর পার্থক্য কী?
4. Port Number দিয়ে Service নিশ্চিত করা যায় না কেন?
5. Timeout Result-কে Unknown হিসেবে রাখা কখন যুক্তিযুক্ত?
6. Scan Report-এ Timestamp ও Method কেন থাকা দরকার?
7. একটি Open Port থেকে Vulnerability প্রমাণ হয় না কেন?

## পরবর্তী অধ্যায়ের প্রস্তুতি

পরবর্তী অধ্যায়ে Low-level Security ও Exploitation Concepts শিখব। সেখানে C, Pointer, Process Memory, Stack এবং Debugger-এর ধারণা কাজে লাগবে। এই অধ্যায়ে তৈরি করা Evidence-based Thinking-ও কাজে লাগবে: কোনো আচরণ দেখলেই অনুমান নয়, পর্যবেক্ষণ ও যাচাই।

## References

- [Nmap Reference Guide](https://nmap.org/book/man.html) — Port State ও Discovery ধারণা বোঝার জন্য; কেবল অনুমোদিত Lab-এ ব্যবহার করবে।
- [MITRE ATT&CK: Network Service Discovery](https://attack.mitre.org/techniques/T1046/)
- [Linux ss Manual](https://man7.org/linux/man-pages/man8/ss.8.html)
- [Wireshark Documentation](https://www.wireshark.org/docs/)
