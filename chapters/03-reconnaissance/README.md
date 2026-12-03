# অধ্যায় ৩: Reconnaissance & Network Discovery

Reconnaissance মানে কোনো System সম্পর্কে পরিকল্পিতভাবে তথ্য সংগ্রহ করা। Security Assessment-এ এটি গুরুত্বপূর্ণ, কারণ কী আছে তা না জানলে কোন অংশ পরীক্ষা করতে হবে সেটিও বোঝা যায় না। এই অধ্যায়ের প্রতিটি কাজ কেবল নিজের Lab, নিজের Device অথবা লিখিত অনুমতিপ্রাপ্ত Target-এ করবে।

## শেখার লক্ষ্য
- Passive ও Active Reconnaissance-এর পার্থক্য বুঝবে।
- Host, Port ও Service Discovery-এর উদ্দেশ্য বুঝবে।
- TCP Connection-এর ভিত্তিতে সীমিত Port Checker তৈরি করতে পারবে।
- Scan Result-এর সীমাবদ্ধতা ও False Positive ব্যাখ্যা করতে পারবে।
- Discovery Result থেকে Attack Surface Inventory তৈরি করতে পারবে।

## ৩.১ Reconnaissance-এর দুই ধরন

**Passive Reconnaissance:** Target-এর সঙ্গে সরাসরি যোগাযোগ না করে প্রকাশ্য বা আগে থেকে থাকা তথ্য বিশ্লেষণ করা। যেমন নিজের প্রতিষ্ঠানের প্রকাশ্য Documentation, DNS Record বা Asset Inventory দেখা।

**Active Reconnaissance:** Target-এর সঙ্গে সরাসরি Network Interaction করা। যেমন অনুমোদিত Host-এ Port Check। এটি Target-এর Log-এ দৃশ্যমান হতে পারে এবং ভুলভাবে করলে Service-এ Load তৈরি করতে পারে।

## ৩.২ Host Discovery ও Port

একটি Host-এ অনেক Network Service থাকতে পারে। Port হলো Transport Layer-এর Endpoint Number। Port State ব্যাখ্যা করার সময় সতর্ক হও: কোনো Port-এ Connection না হওয়া মানেই Service নেই, এমন নয়। Firewall, Routing, Timeout, Rate Limit বা Service Configuration ফলাফলকে প্রভাবিত করতে পারে।

সাধারণ State:
- **Open:** নির্দিষ্ট Probe-এ Service সাড়া দিয়েছে।
- **Closed:** Host পৌঁছানো গেছে, কিন্তু ঐ Port-এ Listener নেই বলে বোঝা গেছে।
- **Filtered/Unknown:** Network Policy বা Filtering-এর কারণে নিশ্চিত হওয়া যায়নি।

## ৩.৩ Service Identification

শুধু Port Number দেখে Service নিশ্চিত করা যায় না। প্রচলিত Port-এ অপ্রচলিত Service চলতে পারে, আবার Service অন্য Port-এও চলতে পারে। Banner বা Protocol Response বিশ্লেষণ করা যায়, তবে Banner ভুল বা পরিবর্তিত হতে পারে। Version Detection-কে চূড়ান্ত প্রমাণ হিসেবে দেখবে না।

## Lab: নিজের Local Service Inventory

1. Localhost-এ একটি Test Server চালাও।
2. `ss -lntup` দিয়ে Listening Socket দেখো।
3. Wireshark-এ Localhost বা Lab Interface-এর Connection পর্যবেক্ষণ করো।
4. Server বন্ধ করে একই Port আবার পরীক্ষা করো।
5. Firewall Rule পরিবর্তন করে ফলাফলের পার্থক্য নথিবদ্ধ করো।

## Mini Project: Safe TCP Port Checker

একটি ছোট Tool তৈরি করো, যার:
- Target হিসেবে শুধু `127.0.0.1` অথবা স্পষ্টভাবে নির্ধারিত Private Lab IP গ্রহণ করবে।
- Port Range ছোট ও ব্যবহারকারী-নির্ধারিত হবে।
- Connection Timeout থাকবে।
- Concurrency সীমিত থাকবে।
- প্রতিটি Result-এর সঙ্গে Timestamp ও Error Reason থাকবে।
- Default Mode-এ কোনো Banner Grabbing বা Exploit Attempt থাকবে না।

Tool-টি শুরু করার আগে Target Allowlist যাচাই করবে। Public IP বা অজানা Host-এ Scan করার সুবিধা যোগ করবে না।

## Result কীভাবে ব্যাখ্যা করবে?

Scan Result একটি Snapshot। এটি নির্দিষ্ট সময়, Network Path, Firewall Policy এবং Probe-এর ওপর নির্ভর করে। তাই Report-এ লিখবে:
- Target ও অনুমোদনের Scope
- Scan-এর সময়
- কোন Port পরীক্ষা হয়েছে
- Timeout ও Concurrency
- কোন Port-এ সাড়া পাওয়া গেছে
- কোন ক্ষেত্রে ফলাফল অনিশ্চিত

## Detection & Defense

Network Monitoring-এ অস্বাভাবিক সংখ্যক Connection Attempt, একাধিক Port-এ দ্রুত Probe, Repeated Failure এবং অচেনা Source থেকে Discovery Pattern দেখা যেতে পারে। তবে একটি Scan Pattern-কে একাই malicious ধরে নেওয়া ঠিক নয়। Asset Inventory, Firewall Policy, Rate Limiting এবং Alert Triage গুরুত্বপূর্ণ।

## নিজেকে যাচাই করো
1. Passive Reconnaissance ও Active Reconnaissance-এর মূল পার্থক্য কী?
2. Port Closed এবং Filtered একই নয় কেন?
3. Port Number দিয়ে Service নিশ্চিত করা যায় না কেন?
4. Timeout বাড়ালে Scan-এর Accuracy ও Duration কীভাবে বদলায়?
5. Scan Result-এ Scope ও Timestamp রাখা জরুরি কেন?

## References
- [Nmap Reference Guide](https://nmap.org/book/man.html) — ধারণা ও Output বোঝার জন্য; ব্যবহার করবে কেবল অনুমোদিত Lab-এ।
- [MITRE ATT&CK: Network Service Discovery](https://attack.mitre.org/techniques/T1046/)
- [Linux ss manual](https://man7.org/linux/man-pages/man8/ss.8.html)
