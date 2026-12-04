# Agent Content Review Guide

এই ফাইলটি repository-র content review ও সংশোধনের কাজে ভবিষ্যৎ AI agent বা human reviewer-দের জন্য entry point।

এটি একটি living document। Repository owner-এর নির্দেশনা অনুযায়ী review criteria ও workflow এখানে update হবে। Review-এর সময় এই guide এবং [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md) একসঙ্গে অনুসরণ করতে হবে।

## 1. Repository Context

এই repository একটি বাংলা **Offensive Security Knowledge Hub**। এখানে একাধিক security category থাকবে, এবং প্রতিটি category তার subject ও learning goal অনুযায়ী নিজস্ব taxonomy ও learning sequence ব্যবহার করবে। Prerequisite, foundation, internals, technique, visualization, code, hands-on lab, debugging, detection এবং defense-এর মধ্যে যে বিষয়গুলো কোনো chapter-এর জন্য প্রাসঙ্গিক ও প্রয়োজনীয়, সেগুলোই অন্তর্ভুক্ত করতে হবে। কোনো category বা chapter-এ অপ্রাসঙ্গিক section জোর করে যোগ করা যাবে না।

Attack-based topic-এর learning philosophy হলো **Attack First, Understand Deeply, Defend Effectively**: নিরাপদ ও অনুমোদিত lab-এ attack scenario execute ও observe করা, তারপর তার পেছনের technical background/internals বোঝা, সবশেষে detection ও defense অনুশীলন করা। তবে meaningful ও safe execution-এর জন্য প্রয়োজনীয় prerequisite আগে শেখাতে হবে। Non-attack topic-এ সেই topic-এর জন্য স্বাভাবিক ও কার্যকর learning sequence অনুসরণ করতে হবে।

এটি ছোট ছোট disconnected README-এর সংগ্রহ নয়। প্রতিটি category হবে একটি coherent learning space, যেখানে প্রয়োজনীয় prerequisite ও lab সংশ্লিষ্ট category-এর মধ্যেই পাওয়া যাবে।

Repository-র পূর্ণ উদ্দেশ্য, category list এবং roadmap-এর জন্য [মূল README](README.md) পড়তে হবে।

## 2. Confirmed Content Expectations

Review করার সময় নিচের বিষয়গুলোকে repository owner's confirmed baseline হিসেবে ধরতে হবে:

- Content বাংলায় হবে; প্রয়োজনীয় technical terms English-এ রাখা যাবে।
- Repository-টি একটি **Offensive Security Knowledge Hub**। সব category, chapter ও learning unit-এর content organization-এর জন্য [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md) authoritative standard। Guide-এর global rules অনুসরণ করতে হবে, কিন্তু content coverage, chapter structure এবং learning sequence topic ও category অনুযায়ী নির্ধারণ করতে হবে। কোনো checklist-কে সব category-র জন্য বাধ্যতামূলক section list হিসেবে ব্যবহার করা যাবে না।
- লেখা হবে সহজ, সাবলীল ও beginner-friendly।
- Sentence structure ও word choice যত্নসহকারে তৈরি করতে হবে। অস্পষ্ট, অস্বাভাবিক, দ্ব্যর্থক, অপ্রয়োজনীয় জটিল বা context ছাড়া technical শব্দ ব্যবহার করা যাবে না।
- কোনো topic superficial বা শুধু নামমাত্র ব্যাখ্যা করে শেষ করা যাবে না।
- Chapter-এর learning goal, safe practice এবং explanation বোঝার জন্য প্রয়োজনীয় prerequisite ও supporting knowledge content-এর মধ্যে থাকতে হবে। কোন prerequisite কখন প্রয়োজন তা chapter-এ স্পষ্ট করতে হবে।
- পাঠক যেন ব্যাখ্যা বুঝতে প্রয়োজনীয় গুরুত্বপূর্ণ তথ্যের জন্য আলাদা করে Google করতে বাধ্য না হন।
- যেখানে visualization বোঝাপড়া বাড়ায়, সেখানে সঠিক ও প্রাসঙ্গিক Mermaid diagram ব্যবহার করতে হবে। Diagram শুধু সংখ্যা বাড়ানোর জন্য যোগ করা যাবে না।
- Hands-on lab সংশ্লিষ্ট concept বোঝাতে বাস্তব practice-এর সুযোগ দেবে।
- **Attack-based topic-এর** learning flow হবে Attack Demonstration → Observation → Technical Understanding → Protection/Detection → Practice। Safe ও meaningful execution-এর জন্য প্রয়োজনীয় minimum prerequisite আগে শেখাতে হবে; তবে অপ্রয়োজনীয় দীর্ঘ theory দিয়ে demonstration পিছিয়ে দেওয়া যাবে না। **Non-attack topic-এ এই sequence চাপিয়ে দেওয়া যাবে না**; সেখানে topic-এর প্রকৃতি অনুযায়ী স্বাভাবিক learning flow অনুসরণ করতে হবে।
- যে কোনো attack-based category-এ প্রতিটি attack-এর জন্য attack-এর নাম অনুযায়ী আলাদা folder রাখতে হবে। প্রতিটি attack folder-এ Chapter Organization Guide-এ নির্ধারিত Attack Demonstration → Use Cases & Real-World Context → Impact → Technical Explanation & Internals → Protection/Detection/Fix Verification → Labs & Challenges sequence অনুসরণ করতে হবে। Attack roadmap সহজ থেকে কঠিন learning progression হবে, তবে rigid prerequisite chain নয়।
- Low-Level Security-এর attack roadmap সহজ থেকে কঠিন learning progression অনুযায়ী সাজাতে হবে (Beginner → Intermediate → Advanced)। এটিকে absolute difficulty ranking বা কঠোর prerequisite chain হিসেবে ধরা যাবে না; প্রতিটি attack-এর `Must know before the lab`, `Learn in this chapter`, shared foundation links এবং পরবর্তী attack-এর সঙ্গে dependency স্পষ্ট করতে হবে।
- একই technical foundation একাধিক attack-এ প্রয়োজন হলে shared `foundations/` content হিসেবে রাখা যাবে এবং attack folder থেকে cross-link করতে হবে; তবে attack বোঝার জন্য প্রয়োজনীয় ব্যাখ্যা খুঁজতে learner-কে category-এর বাইরে পাঠানো যাবে না।
- Attack-based chapter-এ ফলাফল observe করার পর কেন/কীভাবে কাজ করেছে তা বোঝাতে প্রয়োজনীয় programming, OS, memory, CPU, network, protocol বা application background গভীরভাবে ব্যাখ্যা করতে হবে। অন্য chapter-এ কেবল সংশ্লিষ্ট topic বোঝার জন্য প্রয়োজনীয় technical background অন্তর্ভুক্ত করতে হবে।
- Attack technique কেবল নিজের system, purpose-built vulnerable target, isolated VM/container/network অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ practice করানো যাবে।
- প্রতিটি lab-এ scope, prerequisites, setup, expected observations, cleanup এবং detection/defense-এর পথ স্পষ্ট থাকতে হবে।

## 3. Mandatory Content Review Criteria

User যখন **content review** করতে বলবেন, তখন প্রতিটি chapter আলাদাভাবে এবং সম্পূর্ণ পড়ে নিচের চারটি dimension-এ review করতে হবে। কোনো chapter-এর কয়েকটি paragraph বা search result দেখে review সম্পন্ন হয়েছে বলা যাবে না।

### 3.1 Writing Quality

- পুরো chapter-এর writing পরিষ্কার, সাবলীল, স্বাভাবিক ও পাঠযোগ্য কি না।
- Paragraph-গুলোর মধ্যে logical flow এবং section-গুলোর মধ্যে transition ঠিক আছে কি না।
- একই কথা অপ্রয়োজনে বারবার বলা হয়েছে কি না, অথবা গুরুত্বপূর্ণ ব্যাখ্যা বাদ পড়েছে কি না।
- Tone ও explanation-এর depth chapter জুড়ে consistent কি না।
- Heading, bullet, example ও formatting পাঠকের বোঝাপড়ায় সাহায্য করছে কি না।

### 3.2 Word Choice & Sentence Construction

- ব্যবহৃত শব্দ topic-এর জন্য সঠিক ও যথাযথ কি না।
- বাংলা বাক্যের গঠন স্বাভাবিক, ব্যাকরণসম্মত ও সহজবোধ্য কি না।
- English technical terms প্রয়োজনমতো ব্যবহার করা হয়েছে কি না এবং প্রথম ব্যবহারে প্রয়োজনীয় ব্যাখ্যা দেওয়া হয়েছে কি না।
- Sentence অকারণে দীর্ঘ, জটিল, অস্পষ্ট, দ্ব্যর্থক বা awkward হয়েছে কি না।
- Pronoun/reference, tense, terminology এবং একই concept-এর naming পুরো chapter-এ consistent কি না।
- কোনো শব্দ বা বাক্য beginner ভুলভাবে interpret করতে পারে কি না।

### 3.3 Visualization & Mermaid Diagrams

- Chapter-এর concept, process, architecture, execution flow, relationship বা comparison বোঝাতে visualization দরকার এমন জায়গাগুলো চিহ্নিত করতে হবে।
- সেখানে Mermaid diagram যথাযথভাবে ব্যবহার করা হয়েছে কি না যাচাই করতে হবে।
- Diagram থাকলে তার node, edge, direction, label এবং sequence ব্যাখ্যার সঙ্গে technically ও logically consistent কি না পরীক্ষা করতে হবে।
- Diagram যেন অতিরিক্ত জটিল না হয় এবং তার আগে/পরে text-এ কীভাবে পড়তে হবে তা বোঝানো থাকে।
- প্রয়োজনীয় visualization অনুপস্থিত থাকলে বা ভুল/বিভ্রান্তিকর হলে সংশোধন করতে হবে।
- সব paragraph-এর জন্য diagram বানানোর দরকার নেই। Diagram তখনই যোগ করতে হবে যখন তা বোঝাপড়া বাড়ায়।

### 3.4 Beginner / Noob Reader Comprehension

Chapter-টি এমন একজন পাঠকের দৃষ্টিকোণ থেকে পড়তে হবে, যিনি বিষয়টি আগে জানেন না। প্রতিটি section-এ থেমে ভাবতে হবে: “এখানে প্রথমবার পড়া একজনের মনে কী প্রশ্ন আসতে পারে?”

- নতুন term, concept, component বা process পরিচয় করানোর সময় প্রয়োজনীয় explanation দেওয়া হয়েছে কি না।
- কোনো step বা conclusion-এর পেছনের “কেন” এবং “কীভাবে” ব্যাখ্যা করা হয়েছে কি না।
- Explanation বুঝতে যে prerequisite দরকার, তা আগে দেওয়া হয়েছে বা সঠিক জায়গায় শেখানো হয়েছে কি না।
- Example, analogy, expected output, code walkthrough বা observation দিয়ে abstract concept-কে concrete করা হয়েছে কি না।
- Attack/lab-এর ক্ষেত্রে target, setup, action, expected result এবং result-এর meaning beginner বুঝতে পারবে কি না।
- সম্ভাব্য beginner questions-এর উত্তর chapter-এর ভেতরে আছে কি না। যেমন: “এটা কী?”, “এটা কেন দরকার?”, “এটা কীভাবে কাজ করে?”, “এই step কেন করছি?”, “এখানে কী ঘটল?”, “এমন result কেন পেলাম?”, “ভুল হলে কীভাবে বুঝব?”, “কীভাবে prevent বা verify করব?”
- গুরুত্বপূর্ণ প্রশ্নের উত্তর অনুপস্থিত থাকলে প্রয়োজনীয় explanation যোগ করতে হবে। কেবল external link দিয়ে chapter-এর essential explanation এড়িয়ে যাওয়া যাবে না।

## 4. Chapter-by-Chapter Review Workflow

যখন কোনো category বা একাধিক chapter-এর content review করতে বলা হবে:

1. প্রথমে এই guide, root README এবং Chapter Organization Guide পড়ুন।
2. Review scope-এর মধ্যে থাকা chapter-গুলোর তালিকা তৈরি করুন এবং category-এর learning sequence ও prerequisite বুঝুন।
3. **একবারে একটি chapter review করুন।** Chapter-এর README এবং তার সঙ্গে সম্পর্কিত সব content file শুরু থেকে শেষ পর্যন্ত পড়ুন। Diagram, code, command, lab instruction, expected output ও reference-ও review-এর অংশ।
4. ওই chapter-কে Section 3-এর চারটি criteria-তে আলাদাভাবে evaluate করুন: Writing Quality, Word Choice & Sentence Construction, Visualization & Mermaid Diagrams, Beginner Comprehension।
5. প্রতিটি issue-এর জন্য file/section location, কী সমস্যা, কেন সমস্যা এবং কী পরিবর্তন দরকার তা নির্দিষ্ট করুন।
6. অনুমোদিত scope-এর মধ্যে issue fix করুন। Technical meaning বা security claim বদলে যাওয়ার আশঙ্কা থাকলে অনুমান না করে clarification চাইুন।
7. Fix করার পর chapter-এর সংশ্লিষ্ট অংশ নয়, **পুরো chapter আবার শুরু থেকে শেষ পর্যন্ত পড়ুন**। পরিবর্তনের ফলে অন্য section, diagram বা learning flow-তে inconsistency তৈরি হয়েছে কি না যাচাই করুন।
8. Chapter-এর Mermaid diagram syntax ও logic, code/command-এর consistency, lab-এর reproducibility এবং safety boundary যাচাই করুন।
9. একটি chapter review ও re-read শেষ হলে তবেই পরের chapter-এ যান। সব chapter শেষ হলে category-level learning flow, terminology consistency, cross-links এবং prerequisite connections একবার সামগ্রিকভাবে যাচাই করুন।
10. কী কী chapter review হয়েছে, চারটি criteria-তে কী issue পাওয়া গেছে, কী fix হয়েছে এবং কী বাকি আছে তা report করুন। কোনো chapter বাদ গেলে সেটি স্পষ্টভাবে উল্লেখ করুন।

Review-এ শুধু typo বা formatting ঠিক করাই যথেষ্ট নয়। লক্ষ্য হলো content-কে technically reliable, ভাষাগতভাবে পরিষ্কার, visually understandable এবং একজন beginner-এর জন্য self-contained learning experience-এ পরিণত করা।

## 5. Scope & Change Discipline

- Review task-এ যে category বা file scope দেওয়া হয়েছে, সেটির বাইরে অপ্রয়োজনীয় পরিবর্তন করবেন না।
- Content-এর meaning বা technical claim বদলে যায় এমন অস্পষ্ট ক্ষেত্রে অনুমান না করে clarification চাইবেন।
- নতুন attack technique বা lab যোগ করার আগে repository-র authorized, isolated এবং defensive learning context বজায় রাখুন।
- কোনো command বা lab destructive হতে পারে কি না, তা যাচাই না করে নিরাপদ বলে দাবি করবেন না।
- কেবল formatting বদলে substantive issue ঠিক হয়েছে বলে report করবেন না।
- Source/reference না দেখে technical claim-কে verified বলে ঘোষণা করবেন না।
- Review-এর ফলাফল ও unresolved concern স্পষ্টভাবে উল্লেখ করুন।

## 6. Review Report Template

প্রতিটি review শেষে report-এ অন্তত এই তথ্যগুলো দিন:

- **Scope reviewed:** কোন category/topic/file review হয়েছে।
- **Chapter-by-chapter status:** কোন chapter সম্পূর্ণ review ও re-read হয়েছে, কোনটি হয়নি।
- **Writing quality:** পাওয়া issue ও applied fixes।
- **Word choice & sentence construction:** পাওয়া issue ও applied fixes।
- **Visualization & Mermaid:** missing/incorrect diagram এবং applied fixes।
- **Beginner comprehension:** unanswered questions, missing explanations এবং applied fixes।
- **Not fixed:** কী বাকি আছে এবং কেন।
- **Validation performed:** কী কী পুনরায় পড়ে/পরীক্ষা করে দেখা হয়েছে।
- **Questions for owner:** কোন সিদ্ধান্ত বা clarification প্রয়োজন।

---

**Important:** Content review মানে chapter-by-chapter সম্পূর্ণ পাঠ, চারটি নির্দিষ্ট dimension-এ মূল্যায়ন, প্রয়োজনীয় fix এবং fix-এর পর পুরো chapter পুনরায় পড়া।

## ৭. বাংলা ভাষা ও Technical Term ব্যবহারের বাধ্যতামূলক নিয়ম

এই repository-র পাঠক যেন ইংরেজি বাক্য বুঝতে গিয়ে মূল security concept থেকে মনোযোগ হারিয়ে না ফেলেন, তাই content হবে বাংলা-প্রধান। নিচের নিয়ম সব category, chapter, prerequisite, lab এবং documentation-এ প্রযোজ্য।

### ৭.১ কোন অংশ বাংলায় লিখতে হবে

- ব্যাখ্যা, সাধারণ heading, paragraph, instruction, bullet, table-এর বর্ণনা, example-এর narrative এবং diagram-এর label বাংলায় লিখুন।
- কোনো বাক্য শুধু technical term-এর কারণে ইংরেজিতে লিখবেন না। Technical term ইংরেজিতে রেখেই বাক্যের বাকি অংশ স্বাভাবিক বাংলায় লিখুন।
- Category বা chapter-এর নাম পরিচিত technical term হলে English নাম রাখা যায়; তবে তার আশপাশের ব্যাখ্যা বাংলায় হতে হবে।
- বাংলা বাক্য হবে সহজ, স্বাভাবিক এবং কথ্য-ঘেঁষা প্রমিত বাংলা। অপ্রয়োজনীয় আক্ষরিক অনুবাদ বা দুর্বোধ্য সাধুভাষা ব্যবহার করবেন না।

### ৭.২ কোন জিনিস অনুবাদ করা যাবে না

নিচের বিষয়গুলো তাদের প্রচলিত English রূপেই রাখতে হবে:

- Programming language, framework, library, tool এবং product-এর নাম।
- Protocol, standard, vulnerability class, attack technique এবং security control-এর স্বীকৃত নাম।
- Code, command, terminal output, API endpoint, HTTP method/header, configuration key/value, environment variable এবং identifier।
- File path, directory name, filename, package name, flag, option এবং command-line argument।
- Mermaid syntax, diagram node identifier এবং code fence-এর language identifier।

কোনো technical term-এর বাংলা প্রতিশব্দ প্রচলিত বা পরিষ্কার না হলে জোর করে অনুবাদ করবেন না। English term রাখুন এবং প্রথমবার সংক্ষেপে বাংলায় বুঝিয়ে দিন।

### ৭.৩ প্রথমবার Technical Term পরিচয় করানো

- প্রথম ব্যবহারে term-টির অর্থ ও এই chapter-এ তার ভূমিকা সহজ বাংলায় ব্যাখ্যা করুন।
- পরের অংশে একই term-এর spelling ও naming consistent রাখুন।
- এক concept-এর জন্য একাধিক English/বাংলা নাম অকারণে পাল্টে ব্যবহার করবেন না।
- Term-এর অর্থ প্রসঙ্গভেদে বদলালে সেই পার্থক্য স্পষ্ট করুন।

### ৭.৪ উদাহরণ

**এভাবে লিখুন:**

`Buffer Overflow` ঘটে যখন কোনো program নির্ধারিত memory boundary-এর বাইরে data লেখে। এতে পাশের memory-র data নষ্ট হতে পারে, program crash করতে পারে, এমনকি কিছু পরিস্থিতিতে security vulnerability তৈরি হতে পারে।

**এভাবে লিখবেন না:**

A Buffer Overflow occurs when a program writes more data than a buffer can hold. This may corrupt adjacent memory and can lead to a crash or security vulnerability.

### ৭.৫ Diagram ও Table

- Diagram-এর ব্যাখ্যা, node label, edge label এবং table-এর সাধারণ বর্ণনা বাংলায় লিখুন।
- Protocol field, API name, code identifier বা system component-এর official নাম প্রয়োজন হলে English-এ রাখুন।
- Diagram-এর label বাংলায় লেখার কারণে যেন technical relationship বা execution sequence অস্পষ্ট না হয়।

### ৭.৬ পরিবর্তনের সীমা

ভাষা বাংলায় রূপান্তর করার সময় technical meaning, security claim, command, expected output, code বা configuration behavior পরিবর্তন করা যাবে না। অনুবাদে ambiguity তৈরি হলে English term রেখে বাংলায় ব্যাখ্যা দিন। কোনো বাক্যের technical intent নিশ্চিত না হলে অনুমান করে rewrite না করে owner-এর clarification চাইুন।

**চূড়ান্ত নিয়ম:** Technical term ইংরেজিতে থাকতে পারে; কিন্তু সেই term-কে ঘিরে থাকা শেখানোর ভাষা বাংলায় হবে।
