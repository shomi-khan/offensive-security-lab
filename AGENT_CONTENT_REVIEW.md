# Agent Content Review Guide

এই ফাইলটি repository-র content review ও সংশোধনের কাজে ভবিষ্যৎ AI agent বা human reviewer-দের জন্য entry point।

এটি একটি living document। Repository owner ধাপে ধাপে review criteria, issue taxonomy, severity, validation method এবং fix policy নির্ধারণ করবেন। owner-এর নির্দেশনা ছাড়া agent নিজের মতো করে নতুন বাধ্যতামূলক review standard তৈরি করবে না।

## 1. Repository Context

এই repository একটি বাংলা Security Knowledge ও Hands-on Lab Hub। এখানে একাধিক security domain থাকবে। প্রতিটি domain-এর ভেতরে prerequisite, foundational knowledge, internals, techniques, detailed explanations, visualization, code, hands-on labs, debugging, detection এবং defense-সংক্রান্ত content রাখা হবে। Repository-র default learning philosophy হলো **Attack First, Understand Deeply, Defend Effectively**: প্রথমে নিরাপদ lab-এ attack scenario execute ও observe করা, তারপর তার পেছনের technical background/internals শেখা, সবশেষে detection ও defense অনুশীলন করা।

এটি ছোট ছোট disconnected README-এর সংগ্রহ নয়। প্রতিটি domain হবে একটি coherent learning space, যেখানে প্রয়োজনীয় prerequisite ও lab সংশ্লিষ্ট domain-এর মধ্যেই পাওয়া যাবে।

Repository-র পূর্ণ উদ্দেশ্য, domain list এবং roadmap-এর জন্য [মূল README](README.md) পড়তে হবে।

## 2. Confirmed Content Expectations

এ পর্যন্ত repository owner যে প্রত্যাশাগুলো স্পষ্টভাবে জানিয়েছেন, review করার সময় শুধু সেগুলোকে নিশ্চিত baseline হিসেবে ধরতে হবে:

- Content বাংলায় হবে; প্রয়োজনীয় technical terms English-এ রাখা যাবে।
- Repository-টি একটি **Offensive Security Knowledge Hub**। সব domain, chapter ও learning unit-এর content organization-এর জন্য [Chapter Organization Guide](docs/CHAPTER_ORGANIZATION.md) authoritative standard। Guide-এ থাকা global expectations অনুসরণ করতে হবে; তবে domain-এর নিজস্ব taxonomy ও topic অনুযায়ী chapter structure এবং learning sequence বদলাতে পারবে। Guide-এর নিয়ম এখানে duplicate বা আলাদা করে redefine করা যাবে না।
- লেখা হবে সহজ, সাবলীল ও beginner-friendly।
- Sentence structure ও word choice যত্নসহকারে তৈরি করতে হবে।
- কোনো topic superficial বা শুধু নামমাত্র ব্যাখ্যা করে শেষ করা যাবে না।
- প্রয়োজনীয় prerequisite এবং supporting knowledge content-এর মধ্যে থাকতে হবে।
- পাঠক যেন ব্যাখ্যা বুঝতে প্রয়োজনীয় গুরুত্বপূর্ণ তথ্যের জন্য আলাদা করে Google করতে বাধ্য না হন।
- যেখানে visualization বোঝাপড়া বাড়ায়, সেখানে Mermaid diagram ব্যবহার করতে হবে।
- Hands-on lab সংশ্লিষ্ট concept বোঝাতে বাস্তব practice-এর সুযোগ দেবে।
- Learning flow হবে Attack → Observation → Understanding → Defense। Attack করার জন্য একান্ত প্রয়োজনীয় minimum prerequisite আগে দেওয়া যাবে; কিন্তু অপ্রয়োজনীয় দীর্ঘ theory দিয়ে hands-on অংশ পিছিয়ে দেওয়া যাবে না।
- যে কোনো attack-based category/domain-এ প্রতিটি attack-এর জন্য attack-এর নাম অনুযায়ী আলাদা folder রাখতে হবে। প্রতিটি attack folder-এ Chapter Organization Guide-এ নির্ধারিত Attack Demonstration → Use Cases & Real-World Context → Impact → Technical Explanation & Internals → Protection/Detection/Fix Verification → Labs & Challenges sequence অনুসরণ করতে হবে। Attack roadmap সহজ থেকে কঠিন learning progression হবে, তবে rigid prerequisite chain নয়।
- Low-Level Security-এর attack roadmap সহজ থেকে কঠিন learning progression অনুযায়ী সাজাতে হবে (Beginner → Intermediate → Advanced)। এটিকে absolute difficulty ranking বা কঠোর prerequisite chain হিসেবে ধরা যাবে না; প্রতিটি attack-এর `Must know before the lab`, `Learn in this chapter`, shared foundation links এবং পরবর্তী attack-এর সঙ্গে dependency স্পষ্ট করতে হবে। আগের সব attack শেষ না করেও learner যেন প্রয়োজনীয় prerequisite পূরণ করে নির্দিষ্ট attack chapter শুরু করতে পারে।
- একই technical foundation একাধিক attack-এ প্রয়োজন হলে shared `foundations/` content হিসেবে রাখা যাবে এবং attack folder থেকে cross-link করতে হবে; তবে attack বোঝার জন্য প্রয়োজনীয় ব্যাখ্যা খুঁজতে learner-কে domain-এর বাইরে পাঠানো যাবে না।
- Attack-এর ফলাফল observe করার পর কেন/কীভাবে কাজ করেছে তা বোঝাতে প্রয়োজনীয় programming, OS, memory, CPU, network, protocol বা application background গভীরভাবে ব্যাখ্যা করতে হবে।
- Attack technique কেবল নিজের system, purpose-built vulnerable target, isolated VM/container/network অথবা স্পষ্ট অনুমতিপ্রাপ্ত environment-এ practice করানো যাবে।
- প্রতিটি lab-এ scope, prerequisites, setup, expected observations, cleanup এবং detection/defense-এর পথ স্পষ্ট থাকতে হবে।
- প্রতিটি chapter/topic শেষ হলে beginner-এর দৃষ্টিকোণ থেকে পুরো content আবার পড়ে clarity ও completeness যাচাই করতে হবে।

এগুলো এখন পর্যন্ত নিশ্চিত baseline। এগুলোকে owner-এর পরবর্তী নির্দেশনা দিয়ে আরও নির্দিষ্ট করা হবে।

## 3. Review Instructions for an Agent

কোনো review task পেলে:

1. প্রথমে এই guide এবং root README পড়ুন।
2. যে domain/topic review করতে বলা হয়েছে, তার সংশ্লিষ্ট সব document পড়ুন। শুধু একটি ছোট excerpt দেখে পুরো topic সম্পর্কে সিদ্ধান্ত দেবেন না।
3. Topic-এর prerequisite ও learning sequence বুঝুন।
4. Owner-এর নিশ্চিত baseline এবং পরে যোগ করা review criteria অনুসারে issue খুঁজুন।
5. প্রতিটি issue-র জন্য নির্দিষ্ট file/section, সমস্যার বর্ণনা, কেন এটি সমস্যা এবং প্রস্তাবিত fix লিখুন।
6. অনুমোদিত scope-এর মধ্যে issue fix করুন।
7. পরিবর্তনের পর সংশ্লিষ্ট document শুরু থেকে শেষ পর্যন্ত আবার পড়ুন। Diagram, code, command এবং lab instruction থাকলে সেগুলোও যাচাই করুন।
8. Attack-first flow আছে কি না দেখুন: learner কি minimum prerequisite-এর পর দ্রুত একটি safe hands-on scenario execute করতে পারে? ফলাফল observe করার সুযোগ আছে? এরপর সংশ্লিষ্ট internals যথেষ্ট গভীরভাবে ব্যাখ্যা করা হয়েছে? শেষে detection, defense ও challenge আছে?
9. Lab নিরাপদ ও reproducible কি না যাচাই করুন: target isolated/authorized কি না, scope ও cleanup দেওয়া আছে কি না, এবং destructive বা third-party impact-এর ঝুঁকি তৈরি হচ্ছে কি না।
10. কী কী review করেছেন, কী issue পেয়েছেন, কী fix করেছেন এবং কী বাকি আছে তা সংক্ষেপে report করুন।

## 4. Review Criteria: Pending Owner Input

এই অংশটি ইচ্ছাকৃতভাবে এখনো বিস্তারিত করা হয়নি।

Repository owner পরবর্তীতে জানাবেন:
- Content review কীভাবে করতে হবে।
- কোন কোন ধরনের issue খুঁজতে হবে।
- Issue কীভাবে classify বা prioritize করতে হবে।
- কোন issue agent নিজে fix করতে পারবে।
- কোন ক্ষেত্রে আগে owner-এর clarification বা approval নিতে হবে।
- Technical accuracy, references, diagrams, code এবং lab validation-এর জন্য নির্দিষ্ট acceptance criteria কী হবে।

Owner-এর নির্দেশনা পাওয়ার পর এই section-এ criteria যোগ করতে হবে। তার আগে agent-কে নিজের অনুমানকে owner-defined policy হিসেবে উপস্থাপন করা যাবে না।

## 5. Scope & Change Discipline

- Review task-এ যে domain বা file scope দেওয়া হয়েছে, সেটির বাইরে অপ্রয়োজনীয় পরিবর্তন করবেন না।
- Content-এর meaning বা technical claim বদলে যায় এমন অস্পষ্ট ক্ষেত্রে অনুমান না করে clarification চাইবেন।
- নতুন attack technique বা lab যোগ করার আগে repository-র authorized, isolated এবং defensive learning context বজায় রাখুন।
- কোনো command বা lab destructive হতে পারে কি না, তা যাচাই না করে নিরাপদ বলে দাবি করবেন না।
- কেবল formatting বদলে substantive issue ঠিক হয়েছে বলে report করবেন না।
- Source/reference না দেখে technical claim-কে verified বলে ঘোষণা করবেন না।
- Review-এর ফলাফল ও unresolved concern স্পষ্টভাবে উল্লেখ করুন।

## 6. Review Report Template

প্রতিটি review শেষে report-এ অন্তত এই তথ্যগুলো দিন:

- **Scope reviewed:** কোন domain/topic/file review হয়েছে।
- **Issues found:** issue-গুলোর সংক্ষিপ্ত তালিকা এবং location।
- **Fixes applied:** কোন issue কীভাবে ঠিক করা হয়েছে।
- **Not fixed:** কী বাকি আছে এবং কেন।
- **Validation performed:** কী কী পুনরায় পড়ে/পরীক্ষা করে দেখা হয়েছে।
- **Questions for owner:** কোন সিদ্ধান্ত বা clarification প্রয়োজন।

---

**Important:** এই guide ভবিষ্যৎ agent-দের review-এর starting point। Repository owner-এর পরবর্তী নির্দেশনাই বিস্তারিত review policy নির্ধারণ করবে।
