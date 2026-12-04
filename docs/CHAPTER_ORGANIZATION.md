# Chapter Organization Guide

এই নির্দেশিকায় সাধারণ ব্যাখ্যা, heading, নির্দেশনা, উদাহরণ এবং diagram-এর label বাংলায় লিখতে হবে। প্রয়োজনীয় technical term ইংরেজিতে রাখা যাবে। Code, command, API, protocol name, configuration key, identifier, file path এবং tool-এর নিজস্ব syntax অপরিবর্তিত রাখতে হবে। কোনো technical term প্রথমবার এলে প্রয়োজনে সহজ বাংলায় তার অর্থ বুঝিয়ে দিতে হবে।

এই document-টি repository-র সব category, chapter ও learning unit-এর authoritative content organization standard। এটি Human contributor এবং AI Agent উভয়ের জন্য প্রযোজ্য। এটি content coverage standard, fixed chapter template নয়। Topic, learning goal এবং category taxonomy অনুযায়ী structure নির্ধারণ করতে হবে। কোনো বিষয় প্রাসঙ্গিক না হলে জোর করে যোগ করার দরকার নেই; তবে অপরিহার্য ব্যাখ্যা বাদ দেওয়া যাবে না।

## ১. Repository → Category → Chapter → Lab

- **Repository:** Knowledge Hub-এর purpose, learning philosophy, safety policy এবং category index।
- **Category:** একটি security discipline-এর learning space। প্রতিটি category README হবে index/map, যেখানে scope, roadmap এবং chapter links থাকবে।
- **Chapter:** একটি নির্দিষ্ট concept, vulnerability, attack technique, analysis method বা defensive capability শেখানোর পূর্ণাঙ্গ learning unit। Chapter একটি directory; entry point হবে README.md।
- **Lab / Challenge:** chapter-এর শেখা বিষয় নিরাপদ ও অনুমোদিত environment-এ প্রয়োগ, observe, investigate এবং validate করার অনুশীলন।

প্রতিটি chapter directory-তে README.md এবং prerequisites/ folder থাকবে। Category-র বিষয় অনুযায়ী foundations/, attacks/, analysis/, defense/ বা অন্য group folder ব্যবহার করা যাবে; এগুলো global বাধ্যতামূলক taxonomy নয়।

## ২. প্রতিটি Chapter-এর Content Standard

সব chapter-এ একই section বা sequence বাধ্যতামূলক নয়। Topic অনুযায়ী প্রয়োজনীয় বিষয়গুলো অন্তর্ভুক্ত করতে হবে: সংক্ষিপ্ত পরিচিতি ও শেখার লক্ষ্য, পূর্বজ্ঞান (Prerequisites), প্রেক্ষাপট ও প্রয়োজনীয়তা, মূল ব্যাখ্যা ও ভেতরের কার্যপ্রণালি, হাতে-কলমে অনুশীলন, পর্যবেক্ষণ ও অনুসন্ধান, শনাক্তকরণ ও প্রতিরক্ষা, Lab ও Challenge, এবং তথ্যসূত্র ও পরবর্তী পাঠ। Essential explanation শুধু external link দিয়ে এড়িয়ে যাওয়া যাবে না।

## ৩. শেখার ক্রম ও Prerequisite ব্যবস্থাপনা

- Roadmap সহজ থেকে কঠিন এবং conceptual dependency অনুযায়ী সাজাতে হবে, যেখানে তা অর্থবহ।
- Difficulty level learning guidance, absolute ranking নয়।
- প্রতিটি chapter-এ **শুরু করার আগে যা জানা জরুরি**, **নির্দিষ্ট অংশের জন্য প্রয়োজনীয় জ্ঞান**, এবং **ঐচ্ছিক পটভূমি** আলাদা করতে হবে।
- আগের সব chapter শেষ করাই পরের chapter-এর prerequisite নয়। Learner প্রকৃত prerequisite পূরণ করেই নির্দিষ্ট chapter শুরু করতে পারবে।
- Shared foundations link করা যাবে; একই explanation অকারণে duplicate করা যাবে না।

## ৪. Chapter-ভিত্তিক Prerequisites Folder

প্রতিটি chapter directory-তে prerequisites/ folder থাকতে হবে। প্রতিটি actual prerequisite-এর জন্য আলাদা Markdown file তৈরি করতে হবে; একাধিক prerequisite এক ফাইলে bundle করা যাবে না।

- Chapter-এর শুরুতে prerequisite-গুলোকে Must know before starting, Needed for a specific section, এবং Optional background হিসেবে শ্রেণিবদ্ধ করতে হবে।
- প্রতিটি prerequisite file-এ প্রয়োজনীয় explanation, terminology, example বা diagram থাকতে হবে। শুধু external link যথেষ্ট নয়।
- Main content-এ prerequisite ধারণাটি প্রথম যে জায়গায় প্রয়োজন হবে, সেখানেই সংশ্লিষ্ট file-এর relative link দিতে হবে।
- Chapter-এর মূল learning objective-কে prerequisite হিসেবে আগেভাগে শেখানো যাবে না।
- Prerequisite ছোট, নির্দিষ্ট এবং chapter-এর জন্য প্রয়োজনীয় হতে হবে।
- অন্য chapter-এ canonical explanation থাকলে prerequisite file-এ সংক্ষিপ্ত contextual explanation দিয়ে canonical source link করা যাবে।
- Lab safety বা meaningful execution-এর জন্য অপরিহার্য prerequisite lab-এর আগে চিহ্নিত করতে হবে।
- Roadmap/scaffold পর্যায়ে prerequisite নির্ধারিত না হলে folder placeholder থাকতে পারে; content authoring-এর সময় প্রকৃত prerequisite files যোগ করতে হবে।

## ৫. Attack-ভিত্তিক Category ও Folder Organization

যে category-তে attack শেখানো হবে, প্রতিটি attack-এর জন্য পরিচিত নাম অনুযায়ী আলাদা chapter directory তৈরি করতে হবে। এক folder-এ একাধিক স্বতন্ত্র attack গুঁজে দেওয়া যাবে না। Non-attack category-তে অপ্রাসঙ্গিক attacks/ folder তৈরি করা যাবে না।

প্রতিটি attack chapter-এর sequence:

1. **Attack Demonstration:** isolated, authorized lab-এ safe demonstration; minimum prerequisites, setup, steps এবং expected result-সহ।
2. **Use Cases & Real-World Context:** attack কোথায় দেখা যায় এবং কেন প্রাসঙ্গিক।
3. **Impact:** confidentiality, integrity, availability, privacy বা operations-এর ওপর বাস্তবসম্মত প্রভাব।
4. **Technical Explanation & Internals:** attack কেন/কীভাবে কাজ করে এবং কোন flaw বা system behavior সুযোগ তৈরি করে।
5. **Protection, Detection & Fix Verification:** prevention, detection, remediation এবং fix verify করা।
6. **Labs & Challenges:** guided practice, investigation এবং defensive challenge।

Attack-first মানে prerequisite বাদ দেওয়া নয়। প্রতিটি attack chapter-এ **Lab শুরুর আগে যা জানা জরুরি**, **এই chapter-এ যা শিখবেন**, **সংশ্লিষ্ট ভিত্তিমূলক বিষয়**, এবং **পরবর্তী ধাপের সংযোগ** উল্লেখ করতে হবে। Attack roadmap সহজ থেকে কঠিন হতে পারে, কিন্তু rigid prerequisite chain নয়।

## ৬. Lab ও Challenge-এর নিয়ম

প্রতিটি lab-এ objective, learning outcome, authorized scope, safety boundary, prerequisites, environment/setup, steps, expected observations, troubleshooting, cleanup/reset এবং defensive lesson উল্লেখ করতে হবে। কোনো command বা exercise destructive হতে পারে কি না যাচাই না করে safe বলা যাবে না।

## ৭. তথ্যসূত্র ও Technical Accuracy

- গুরুত্বপূর্ণ technical claim-এর জন্য authoritative source, specification বা official documentation অগ্রাধিকার পাবে।
- Version-sensitive command, tool behavior এবং protocol claim-এর version/context উল্লেখ করতে হবে।
- Diagram, code, command ও expected output consistent হতে হবে।
- External link essential explanation-এর বিকল্প নয়।

---

Category README-তে roadmap থাকবে; chapter README হবে সেই learning unit-এর মূল entry point।