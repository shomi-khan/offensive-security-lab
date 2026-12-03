# অধ্যায় ৫: Web & Application Security

Web Application হলো Browser, Server, API, Database এবং Identity System-এর সমন্বয়। Security সমস্যা প্রায়ই কোনো একটি Component-এ নয়, বরং এদের মধ্যকার Trust Boundary-তে তৈরি হয়। এই অধ্যায়ে HTTP-এর ভিত বুঝে OWASP-এ বর্ণিত সাধারণ Vulnerability নিজের Local Lab-এ অনুশীলন করব।

## শেখার লক্ষ্য
- HTTP Request/Response ও Cookie বুঝতে পারবে।
- Authentication ও Authorization-এর পার্থক্য ব্যাখ্যা করতে পারবে।
- Input Handling, Access Control ও Session Security-এর ঝুঁকি চিনতে পারবে।
- নিরাপদ Test Environment-এ Web Vulnerability যাচাই করতে পারবে।
- Vulnerability Report-এ Impact ও Remediation লিখতে পারবে।

## ৫.১ HTTP-এর জীবনচক্র

Browser একটি Request পাঠায়; Server সেটি Process করে Response দেয়। Request-এ Method, Path, Headers এবং Body থাকতে পারে। Response-এ Status Code, Headers ও Body থাকে। HTTP নিজে Stateless; Cookie বা Token-এর মতো Mechanism দিয়ে Application Session বজায় রাখে।

## ৫.২ Authentication বনাম Authorization

- **Authentication:** তুমি কে, তা যাচাই করা।
- **Authorization:** তুমি কোন কাজ বা Resource Access করতে পারবে, তা নির্ধারণ করা।

Login সফল হলেই সব Resource-এ Access পাওয়া উচিত নয়। প্রতিটি Sensitive Action-এ Server-side Authorization Check দরকার।

## ৫.৩ গুরুত্বপূর্ণ Security ধারণা

### Access Control
একজন User যেন অন্য User-এর Data দেখতে বা পরিবর্তন করতে না পারে। Object ID অনুমান করা গেলেও Server-কে Ownership ও Permission যাচাই করতে হবে।

### Injection
Untrusted Input যদি Query বা Command-এর Structure বদলে দিতে পারে, Injection তৈরি হতে পারে। Parameterized Query এবং Safe API ব্যবহার গুরুত্বপূর্ণ।

### Cross-Site Scripting (XSS)
Untrusted Content Browser-এ Executable Script হিসেবে Interpret হলে XSS হতে পারে। Context-aware Output Encoding এবং নিরাপদ Template ব্যবহার জরুরি।

### Cross-Site Request Forgery (CSRF)
Browser-এর স্বয়ংক্রিয়ভাবে পাঠানো Credential ব্যবহার করে User-এর অজান্তে State-changing Request করানো হতে পারে। SameSite Cookie, CSRF Token এবং Origin যাচাই প্রাসঙ্গিক প্রতিরোধ।

### Session Security
Session ID বা Token গোপন রাখতে হবে। Secure, HttpOnly ও SameSite Cookie Flag, TLS, Session Rotation এবং Logout-এর সময় Session Invalidation বিবেচনা করো।

## Hands-on Lab

1. Local Demo Application চালাও।
2. Browser Developer Tools দিয়ে Request ও Response পড়ো।
3. Cookie-র Flag পরীক্ষা করো।
4. দুইটি Test User তৈরি করে এক User অন্য User-এর Resource Access করতে পারে কি না যাচাই করো।
5. Input Validation ও Output Encoding-এর পার্থক্য দেখো।
6. PortSwigger Academy-এর Beginner Lab-গুলো নির্ধারিত Training Environment-এ করো।

## Mini Project: Secure Notes API

একটি ছোট Notes API তৈরি করো:
- User Registration/Login
- Password Hashing-এর জন্য স্বীকৃত Password Hashing Library
- Session বা Token-based Authentication
- প্রতিটি Note-এর Owner ID
- Server-side Authorization
- Input Validation
- Rate Limit ও নিরাপদ Error Response
- Security-focused Unit/Integration Test

Test লিখবে: User A যেন User B-এর Note Read, Update বা Delete করতে না পারে। শুধু Frontend-এ Button লুকিয়ে রাখা Authorization নয়।

## Vulnerability Report Format

প্রতিটি Lab Finding-এর জন্য লিখবে:
1. Summary
2. Affected Component
3. Preconditions
4. Reproduction Steps (শুধু Lab)
5. Impact
6. Evidence
7. Remediation
8. Retest Result

## নিজেকে যাচাই করো
1. Authentication সফল হলেও Authorization কেন ব্যর্থ হতে পারে?
2. Client-side Validation যথেষ্ট নয় কেন?
3. Parameterized Query কীভাবে Injection ঝুঁকি কমায়?
4. HttpOnly Cookie কোন ঝুঁকি কমায়, আর কোনটি সমাধান করে না?
5. ID পরিবর্তন করে অন্যের Data দেখা গেলে কোন Trust Boundary ভাঙে?

## References
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
