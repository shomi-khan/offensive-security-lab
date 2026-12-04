# Chapter Organization Guide

এই document-টি repository-র সব domain, chapter ও learning unit-এর জন্য authoritative content organization standard। এটি Human contributor এবং AI Agent উভয়ের জন্য প্রযোজ্য।

এই guide একটি **content coverage standard**, fixed chapter template নয়। প্রতিটি chapter-এ একই section বা একই sequence বাধ্যতামূলক নয়। Topic-এর প্রকৃতি, learning goal এবং domain taxonomy অনুযায়ী structure নির্ধারণ করতে হবে। কোনো বিষয় প্রাসঙ্গিক না হলে সেটি জোর করে যোগ করার দরকার নেই; তবে topic বোঝার জন্য অপরিহার্য ব্যাখ্যা বাদ দেওয়া যাবে না।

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
