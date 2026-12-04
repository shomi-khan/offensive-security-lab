# Chapter Organization Guide

এই document-টি repository-র সব category, chapter ও learning unit-এর জন্য authoritative content organization standard। এটি Human contributor এবং AI Agent উভয়ের জন্য প্রযোজ্য।

এই guide একটি **content coverage standard**, fixed chapter template নয়। প্রতিটি chapter-এ একই section বা একই sequence বাধ্যতামূলক নয়। Topic-এর প্রকৃতি, learning goal এবং category taxonomy অনুযায়ী structure নির্ধারণ করতে হবে। কোনো বিষয় প্রাসঙ্গিক না হলে সেটি জোর করে যোগ করার দরকার নেই; তবে topic বোঝার জন্য অপরিহার্য ব্যাখ্যা বাদ দেওয়া যাবে না।

এই section-এর নিয়ম repository-র **সব category, chapter ও learning unit-এর জন্য প্রযোজ্য**। কোনো একটি category-এর নিজস্ব folder বা teaching sequence এই global standard-কে replace করবে না; বরং প্রয়োজন অনুযায়ী এর সঙ্গে মানিয়ে চলবে।

### 1. Repository → Category → Chapter → Lab

- **Repository:** Offensive Security Knowledge Hub-এর overall map, learning philosophy, safety policy এবং সব category-এর roadmap।
- **Category:** একটি নির্দিষ্ট security discipline-এর স্বয়ংসম্পূর্ণ learning space। প্রতিটি category-এর README হবে index/map, যেখানে scope, prerequisites, roadmap এবং chapter links থাকবে।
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
- Shared concepts-এর জন্য category-এর উপযুক্ত `foundations/` বা common learning section রাখা হবে; একই লেখা বারবার duplicate করা হবে না।

### 4. Chapter-level Prerequisites Folder ও Inline References

প্রতিটি chapter folder-এর ভেতরে একটি `prerequisites/` folder থাকতে হবে। Chapter শেখার আগে বা chapter-এর নির্দিষ্ট অংশ বোঝার জন্য প্রয়োজনীয় prerequisite-গুলো সেখানে **আলাদা আলাদা Markdown file**-এ রাখতে হবে। একাধিক prerequisite এক ফাইলে গুঁজে দেওয়া যাবে না।

প্রস্তাবিত structure:

```text
<category>/
└── <chapter-name>/
    ├── README.md
    ├── prerequisites/
    │   ├── <prerequisite-1>.md
    │   ├── <prerequisite-2>.md
    │   └── <prerequisite-3>.md
    └── labs/
        └── ...
```

নিয়ম:

- প্রতিটি prerequisite-এর জন্য তার বিষয় অনুযায়ী নামের একটি স্বতন্ত্র file তৈরি করতে হবে।
- Prerequisite file-এ ধারণাটি বোঝার জন্য প্রয়োজনীয় explanation, terminology, ছোট example বা diagram দিতে হবে। শুধু external link-এর তালিকা prerequisite file হিসেবে যথেষ্ট নয়।
- Chapter-এর শুরুতে prerequisite-গুলোর একটি সংক্ষিপ্ত তালিকা থাকবে। কোনটি **Must know before starting**, কোনটি **Needed for a specific section**, আর কোনটি **Optional background**, তা স্পষ্ট করতে হবে।
- Chapter-এর মূল content-এ যে জায়গায় prerequisite ধারণাটি প্রথম প্রয়োজন হবে, ঠিক সেখানেই সংশ্লিষ্ট file-এর relative link দিতে হবে। কেবল শুরুতে একবার link দিয়ে দায় শেষ করা যাবে না।
- একই prerequisite একাধিক section-এ প্রয়োজন হলে প্রথম প্রাসঙ্গিক স্থানে link দিতে হবে; পরের স্থানে প্রয়োজন অনুযায়ী আবার reference দেওয়া যায়।
- Prerequisite file-এ এমন তথ্য রাখা যাবে না যা chapter-এর মূল learning objective-এর অংশ। Chapter-এ শেখানোর বিষয়কে prerequisite বলে আগেই পুরোটা শিখিয়ে দেওয়া যাবে না।
- Prerequisite folder-এর file-গুলো chapter-এর জন্য প্রয়োজনীয় জ্ঞানকে ছোট, নির্দিষ্ট এবং সহজে খুঁজে পাওয়ার মতো unit-এ ভাগ করবে। অপ্রাসঙ্গিক বা অতিরিক্ত prerequisite যোগ করা যাবে না।
- কোনো prerequisite অন্য chapter বা shared foundation-এ বিস্তারিতভাবে শেখানো থাকলে সেই উৎসের link-ও দেওয়া যাবে। তবে এই chapter-এর `prerequisites/` folder-এ সংশ্লিষ্ট prerequisite file থাকতে হবে, যাতে learner এই chapter থেকে প্রয়োজনীয় ভিত্তি খুঁজে পায়। File-টি সংক্ষিপ্ত contextual explanation ও canonical learning resource-এর link দিতে পারে।
- Lab শুরু করার জন্য জরুরি prerequisite-গুলো lab-এর আগেই চিহ্নিত করতে হবে। কোনো prerequisite lab safety বা meaningful execution-এর জন্য অপরিহার্য হলে সেটি আগে পড়তে হবে।

**Inline reference-এর উদ্দেশ্য:** learner যখন Chapter-এর কোনো paragraph বা step-এ নতুন কোনো ধারণার মুখোমুখি হবে, তখন সেখান থেকেই prerequisite-এর ব্যাখ্যায় যেতে পারবে; আবার সহজে মূল জায়গায় ফিরে আসতে পারবে। তাই reference-গুলো context-sensitive হতে হবে, অকারণে প্রতিটি বাক্যে link দেওয়া নয়।

### 5. Attack-based Category ও Folder Organization

যে কোনো category-এ যদি একাধিক attack শেখানো হয়, সেখানে **প্রতিটি attack-এর জন্য আলাদা chapter folder** তৈরি করতে হবে। Folder-এর নাম হবে attack-এর পরিচিত নাম অনুযায়ী; এক folder-এ একাধিক আলাদা attack গুঁজে দেওয়া যাবে না।

উদাহরণ:

```text
<category>/
├── README.md
└── attacks/
    ├── <attack-name-1>/
    │   ├── README.md
    │   ├── prerequisites/
    │   │   ├── <prerequisite-1>.md
    │   │   └── <prerequisite-2>.md
    │   └── labs/
    ├── <attack-name-2>/
    │   ├── README.md
    │   ├── prerequisites/
    │   │   └── <prerequisite-1>.md
    │   └── labs/
    └── <attack-name-3>/
        ├── README.md
        ├── prerequisites/
        │   └── <prerequisite-1>.md
        └── labs/
```

এটি শুধু Low-Level Security-এর নিয়ম নয়। Web Security, Networking বা অন্য যে category-এ attack-ভিত্তিক learning content থাকবে, সেখানেও একই নিয়ম প্রযোজ্য। তবে যে category মূলত analysis workflow, defensive capability বা অন্য non-attack taxonomy দিয়ে organize হয়, সেখানে অপ্রাসঙ্গিকভাবে `attacks/` folder তৈরি করতে হবে না।

#### প্রতিটি Attack Folder-এর Learning Sequence

প্রতিটি attack folder-এ learner-কে প্রথমে নিরাপদ lab-এ attack-টি দেখাতে হবে। এরপর নিচের learning sequence অনুসরণ করতে হবে:

1. **Attack Demonstration:** isolated ও authorized lab-এ attack execute করে দেখানো। কী target, কী setup/tool লাগবে, কী steps অনুসরণ করতে হবে এবং expected result কী, তা দিতে হবে। শুরু করার জন্য একান্ত প্রয়োজনীয় minimum prerequisite এখানে সংক্ষেপে থাকবে।
2. **Use Cases & Real-World Context:** attack বা vulnerability কোন পরিস্থিতিতে দেখা দিতে পারে, বাস্তব system-এ কীভাবে প্রাসঙ্গিক হয় এবং legitimate testing/assessment-এ কেন এটি জানা দরকার, তা ব্যাখ্যা করা।
3. **Impact:** vulnerability exploit হলে confidentiality, integrity, availability, privacy, safety বা business operation-এর ওপর কী প্রভাব পড়তে পারে, তা threat context-সহ বোঝানো।
4. **Technical Explanation & Internals:** attack কেন এবং কীভাবে কাজ করে, কোন coding/design flaw বা system behavior এর সুযোগ তৈরি করে, execution flow কী এবং সংশ্লিষ্ট technical internals কী, তা গভীরভাবে ব্যাখ্যা করা। প্রয়োজনীয় technical background এই chapter-এ ব্যাখ্যা করতে হবে; shared foundation থাকলে cross-link করা যাবে।
5. **Protection, Detection & Fix Verification:** attack প্রতিরোধের design/implementation, detection strategy, mitigation/remediation এবং fix কার্যকর হয়েছে কীভাবে verify করতে হবে, তা শেখানো।
6. **Labs & Challenges:** guided practice, investigation এবং remediation challenge দিতে হবে। প্রতিটি lab-এ scope, setup, expected observation, cleanup ও safety boundary স্পষ্ট থাকতে হবে।

এই sequence-এ attack demonstration আগে থাকবে, যাতে learner প্রথমে ফলাফল দেখে পরের technical explanation-এর সঙ্গে সেটি মিলিয়ে বুঝতে পারে। তবে safe ও meaningful demonstration-এর জন্য অপরিহার্য prerequisite আগে শেখাতে হবে।

#### Attack Roadmap ও Prerequisite Management

- একটি category-এর attack-গুলো সম্ভব হলে **সহজ থেকে কঠিন** learning progression অনুযায়ী সাজাতে হবে।
- Difficulty নির্ধারণে প্রয়োজনীয় concept, technical dependency, lab complexity এবং exploitation context বিবেচনা করতে হবে।
- Roadmap-এর order হবে learning guidance; এটি কঠোর prerequisite chain নয়। আগের সব attack শেষ না করেও learner প্রকৃত prerequisite পূরণ করে পরের attack শিখতে পারবে।
- প্রতিটি attack chapter-এ স্পষ্টভাবে উল্লেখ করতে হবে:
  - **Must know before the lab:** attack demonstration শুরু করার জন্য অপরিহার্য minimum knowledge।
  - **Learn in this chapter:** attack observe করার পর যে technical concepts ও internals শেখানো হবে।
  - **Related foundations:** প্রয়োজনীয় shared foundation-এর link।
  - **Next-step connection:** এই attack-এর ধারণা পরবর্তী কোন attack বুঝতে সাহায্য করবে।
- Attack roadmap এমনভাবে সাজাতে হবে যেন prerequisite dependency দৃশ্যমান থাকে এবং learner বুঝতে পারে কোন জ্ঞান আগে দরকার, কোনটি chapter-এর মধ্যেই শেখানো হবে।
- একই foundation একাধিক attack-এ প্রয়োজন হলে shared foundation হিসেবে রাখা যাবে; তবে chapter-এর নিজস্ব context বোঝার জন্য অপরিহার্য ব্যাখ্যা শুধু বাইরের link-এ ছেড়ে দেওয়া যাবে।

যে category attack-based নয়, সেটি নিজের বিষয়বস্তুর স্বাভাবিক taxonomy অনুযায়ী organize হবে। একটি category-এর README হবে navigation map; chapter-এর README হবে chapter entry point; বিস্তারিত explanation থাকবে প্রয়োজন অনুযায়ী আলাদা document-এ। ছোট README-তে বড় topic গুঁজে দেওয়া যাবে না।

### 6. Safety & Reproducibility

সব offensive exercise কেবল নিজের system, purpose-built vulnerable target, isolated VM/container/network অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ চালানো হবে। প্রতিটি lab-এ scope, prerequisites, setup, expected observations, cleanup এবং defensive learning outcome থাকতে হবে।
