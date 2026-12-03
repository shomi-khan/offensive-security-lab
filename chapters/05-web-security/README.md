# অধ্যায় ৫: Web & Application Security
## Browser-এর একটি Request থেকে Security Boundary বোঝা

একটি Web Application বাইরে থেকে খুব সাধারণ মনে হয়: Browser-এ Page খোলে, Form পূরণ করা হয়, Button চাপলে Server উত্তর দেয়। কিন্তু ভেতরে থাকে Browser, Web Server, API, Database, Authentication System, Session এবং কখনো একাধিক Third-party Service।

এই Component-গুলোর মধ্যে Data আদান-প্রদান হয়, আর প্রতিটি আদান-প্রদানের জায়গায় Trust Boundary থাকে। Security Problem অনেক সময় সেখানেই তৈরি হয়, যেখানে একটি Component অন্য Component-এর পাঠানো Data যাচাই না করেই বিশ্বাস করে ফেলে।

এই অধ্যায়ে আমরা HTTP-এর ভিত বুঝব, Authentication ও Authorization আলাদা করব, এবং সাধারণ Web Vulnerability নিজের Local Lab-এ বিশ্লেষণ করব।

## শেখার লক্ষ্য

- HTTP Request ও Response-এর গঠন বুঝবে।
- Cookie, Session ও Token-এর ভূমিকা ব্যাখ্যা করতে পারবে।
- Authentication ও Authorization-এর পার্থক্য বুঝবে।
- Access Control, Injection, XSS ও CSRF-এর কারণ বুঝবে।
- Server-side Validation ও Output Encoding-এর প্রয়োজন ব্যাখ্যা করতে পারবে।
- নিজের Secure Notes API তৈরি করে Security Test লিখতে পারবে।

## ১. Web Application-এর গঠন

একটি সাধারণ Web Application-এ Browser User Interface দেখায়, Backend Business Logic চালায় এবং Database Data সংরক্ষণ করে।

```mermaid
flowchart LR
    U["User"]
    B["Browser"]
    A["Backend API"]
    D[("Database")]
    I["Identity / Session"]
    U --> B
    B -->|"HTTPS Request"| A
    A <--> D
    A <--> I
    A -->|"HTTP Response"| B
```

এখানে Browser-কে বিশ্বাসযোগ্য Security Authority হিসেবে ধরা যাবে না। User নিজের Browser, Request, Header, Cookie এবং JavaScript পরিবর্তন করতে পারে। তাই Sensitive Rule অবশ্যই Server-side enforce করতে হবে।

## ২. HTTP Request ও Response

HTTP হলো Application Layer Protocol। Client Request পাঠায়, Server Response দেয়। HTTP/1.1-এর একটি সরল Request:

```http
GET /profile HTTP/1.1
Host: example.test
Accept: application/json
Cookie: session=example-session-value
```

এখানে:

- `GET` হলো Method।
- `/profile` হলো Request Target।
- `Host` Header Destination Host নির্দেশ করে।
- `Accept` Client কোন ধরনের Response গ্রহণ করতে পারে তা জানায়।
- `Cookie` Browser-এর সংরক্ষিত Cookie Server-এ পাঠায়।

একটি Response:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{"name":"Amina"}
```

Response-এর Status Code, Header এবং Body থাকে। Status Code-এর কয়েকটি Category:

| Range | অর্থ | উদাহরণ |
|---|---|---|
| 1xx | Informational | 100 |
| 2xx | Success | 200, 201, 204 |
| 3xx | Redirection | 301, 302, 304 |
| 4xx | Client-side Request Problem | 400, 401, 403, 404 |
| 5xx | Server-side Error | 500, 502, 503 |

HTTP Stateless: Protocol নিজে আগের Request-এর User State মনে রাখে না। Application Session বা Token দিয়ে এই State পরিচালনা করে।

## ৩. Cookie ও Session

Login করার পর Browser-কে প্রতিটি Request-এ আবার Password পাঠাতে হয় না। সাধারণত Server একটি Session তৈরি করে এবং Browser-এ Session Identifier সংরক্ষণের ব্যবস্থা করে।

একটি প্রচলিত Flow:

```mermaid
sequenceDiagram
    participant U as User
    participant B as Browser
    participant S as Server
    participant D as Session Store
    U->>B: Login Form Submit
    B->>S: Credentials over HTTPS
    S->>S: Verify Password
    S->>D: Create Session
    D-->>S: Session Identifier
    S-->>B: Set-Cookie
    B->>S: Next Request + Cookie
    S->>D: Validate Session
    D-->>S: Session belongs to User
    S-->>B: Authorized Response
```

Cookie-এর গুরুত্বপূর্ণ Attribute:

- **Secure:** HTTPS Connection-এ Cookie পাঠানোর জন্য।
- **HttpOnly:** Browser JavaScript থেকে Cookie পড়া সীমিত করে।
- **SameSite:** Cross-site Request-এ Cookie পাঠানোর আচরণ নিয়ন্ত্রণে সাহায্য করে।
- **Path/Domain:** Cookie কোন Request-এ প্রযোজ্য তা সীমিত করে।
- **Expires/Max-Age:** Cookie কতদিন থাকবে তা নির্ধারণ করে।

HttpOnly XSS-এর সব প্রভাব বন্ধ করে না। Script Cookie পড়তে না পারলেও User-এর Browser থেকে কিছু Action ঘটাতে পারে। তাই XSS Prevention আলাদাভাবে জরুরি।

## ৪. Authentication বনাম Authorization

এই দুই শব্দ প্রায়ই একসঙ্গে ব্যবহৃত হয়, কিন্তু কাজ আলাদা।

**Authentication:** User কে, তা যাচাই করা। যেমন Password, Passkey বা Multi-factor Authentication।

**Authorization:** ঐ User কোন Resource দেখতে বা কোন Action করতে পারবে, তা নির্ধারণ করা।

একটি উদাহরণ: User A এবং User B দুজনেই বৈধভাবে Login করেছে। User A নিজের Note দেখতে পারবে, কিন্তু User B-এর Note দেখতে পারবে না। Login সফল হওয়া মানে Database-এর সব Note-এ Access পাওয়া নয়।

```mermaid
flowchart TD
    A["Request"] --> B["Authentication"]
    B --> C{"User পরিচয় যাচাই হয়েছে?"}
    C -->|"না"| D["401 Unauthorized"]
    C -->|"হ্যাঁ"| E["Authorization"]
    E --> F{"এই Action অনুমোদিত?"}
    F -->|"না"| G["403 Forbidden / Policy Response"]
    F -->|"হ্যাঁ"| H["Perform Action"]
```

বাস্তবে Response Code ও Error Policy Application অনুযায়ী ভিন্ন হতে পারে। গুরুত্বপূর্ণ বিষয় হলো Server-side Permission Check বাদ দেওয়া যাবে না।

## ৫. Access Control ও IDOR

ধরা যাক, একটি API-তে Request:

```http
GET /api/notes/1042
```

Backend যদি শুধু Note ID দেখে Data ফেরত দেয়, কিন্তু Note-টি Request করা User-এর কি না যাচাই না করে, তাহলে অন্য User-এর Data প্রকাশ পেতে পারে।

এই ধরনের Access Control Failure-কে অনেক সময় Insecure Direct Object Reference (IDOR) বলা হয়। আধুনিক OWASP আলোচনায় এটি Broken Access Control-এর অংশ হিসেবে বিবেচিত।

**মূল শিক্ষা:** Object ID Secret নয়। ID কঠিন বা Random করলেও Authorization Check-এর বিকল্প হয় না।

সঠিক Logic-এর ধারণা:

```sql
SELECT id, title, body
FROM notes
WHERE id = ?
  AND owner_id = ?;
```

এখানে Note ID-এর পাশাপাশি Authenticated User-এর ID-ও যাচাই হচ্ছে। বাস্তব Implementation-এ Query Parameterize করতে হবে এবং Update/Delete-এর ক্ষেত্রেও একই Ownership Rule প্রয়োগ করতে হবে।

## ৬. Input Validation ও Injection

Server-এ আসা Input কখনোই স্বয়ংক্রিয়ভাবে বিশ্বাসযোগ্য নয়। Client-side Validation User Experience উন্নত করে, কিন্তু Security Boundary নয়; Request সরাসরি পাঠানো বা পরিবর্তন করা সম্ভব।

### Injection কী?

Application যখন Untrusted Input-কে Data হিসেবে না রেখে Query বা Command-এর Structure-এর অংশ বানিয়ে ফেলে, তখন Injection-এর ঝুঁকি তৈরি হয়।

উদাহরণস্বরূপ, SQL Query String Concatenation করে তৈরি করলে Input Query-এর অর্থ বদলে দিতে পারে। Parameterized Query Input-কে Data হিসেবে পাঠায়, Query Structure থেকে আলাদা রাখে।

```mermaid
flowchart TD
    A["Untrusted Input"] --> B["Server Validation"]
    B --> C["Parameterized Query"]
    C --> D[("Database")]
    E["String Concatenation"] --> F["Query Structure বদলের ঝুঁকি"]
```

**Validation:** Input গ্রহণযোগ্য কি না যাচাই করা।

**Parameterization:** Query Structure ও Data আলাদা রাখা।

দুটো একে অন্যের বিকল্প নয়। Validation-এর পাশাপাশি Parameterized Query ব্যবহার করো।

## ৭. Cross-Site Scripting (XSS)

XSS ঘটে যখন Application-এর Untrusted Content Browser এমনভাবে Interpret করে যে তা Script হিসেবে Execute হতে পারে।

ধরা যাক, User একটি Profile Name লিখল। Application যদি সেই Value-কে নিরাপদে Text হিসেবে Render না করে HTML-এর অংশ হিসেবে Interpret করায়, ঝুঁকি তৈরি হতে পারে।

XSS-এর প্রচলিত Category:

- **Stored XSS:** ক্ষতিকর Content Server-এ সংরক্ষিত থাকে এবং পরে অন্য User-এর Browser-এ Render হয়।
- **Reflected XSS:** Request-এর Content Response-এ ফিরে আসে এবং নিরাপদে Encode না হলে ঝুঁকি তৈরি হয়।
- **DOM-based XSS:** Client-side JavaScript DOM-এ Untrusted Data ব্যবহার করার সময় সমস্যা তৈরি হয়।

প্রতিরোধ:

- Context-aware Output Encoding
- নিরাপদ Template Engine
- Untrusted HTML প্রয়োজন হলে উপযুক্ত Sanitization
- DOM API ব্যবহারে সতর্কতা
- Content Security Policy (CSP) অতিরিক্ত প্রতিরক্ষা হিসেবে

শুধু Input থেকে কিছু Character মুছে ফেললেই XSS বন্ধ হয় না। Data HTML Text, Attribute, URL বা JavaScript Context-এ ব্যবহৃত হচ্ছে কি না, সেটি গুরুত্বপূর্ণ।

## ৮. Cross-Site Request Forgery (CSRF)

Browser কোনো Website-এর জন্য Cookie সংরক্ষণ করে থাকলে, কিছু পরিস্থিতিতে অন্য Website থেকে Trigger হওয়া Request-এও সেই Cookie পাঠাতে পারে। Attacker তখন User-এর Browser-কে ব্যবহার করে অনুমোদিত Session-এর অধীনে অনিচ্ছাকৃত State-changing Request ঘটানোর চেষ্টা করতে পারে।

```mermaid
sequenceDiagram
    participant U as User Browser
    participant T as Trusted Site
    participant M as Malicious Site
    U->>T: Login; session cookie stored
    U->>M: Visit unrelated site
    M->>U: Attempts cross-site request
    U->>T: Request may include eligible cookie
    T->>T: CSRF defenses and request validation
    T-->>U: Reject or accept according to policy
```

প্রতিরোধের পদ্ধতি:

- CSRF Token
- SameSite Cookie Policy
- Sensitive Request-এ Origin/Referer যাচাই
- State-changing Operation-এ GET ব্যবহার না করা
- Re-authentication বা Step-up Verification, যেখানে প্রয়োজন

SameSite Cookie গুরুত্বপূর্ণ, কিন্তু Application-এর সব ধরনের CSRF Risk দূর করে না। Cookie Policy, Browser Behavior এবং Application Design একসঙ্গে বিবেচনা করতে হয়।

## ৯. Password ও Session Security

Password সরাসরি Database-এ Plaintext হিসেবে রাখা যাবে না। Password Store করতে সাধারণ Fast Hash নয়, Password Hashing-এর জন্য তৈরি Algorithm ব্যবহার করতে হয়, যেমন Argon2id, bcrypt বা scrypt। প্রতিটি Password-এর জন্য Unique Salt থাকতে হবে। Parameter এমনভাবে নির্বাচন করতে হবে যাতে বর্তমান Infrastructure-এ নিরাপত্তা ও Performance-এর ভারসাম্য থাকে।

Session-এর জন্য:

- HTTPS বাধ্যতামূলক করো।
- Login-এর পর Session ID Rotate করো।
- Logout-এ Server-side Session Invalidate করো।
- Session Expiration নির্ধারণ করো।
- Session Identifier Log-এ প্রকাশ করো না।
- Cookie Attribute সঠিকভাবে সেট করো।
- Password Reset ও Account Recovery Flow-ও নিরাপদ করো।

## ১০. Hands-on Lab

সব Lab Local Application বা অনুমোদিত Training Environment-এ করবে।

### Lab A: HTTP Request পড়া

```bash
curl -i http://127.0.0.1:8000/
curl -v http://127.0.0.1:8000/
```

নিজের Local Server-এর Request ও Response Header দেখো। Status Code, Content-Type এবং Cookie Header থাকলে তার ভূমিকা ব্যাখ্যা করো।

### Lab B: Browser Developer Tools

1. Local Demo Application খোলো।
2. Developer Tools-এর Network Tab চালু করো।
3. Login বা Form Submit করো।
4. Request Method, URL, Header ও Response দেখো।
5. Cookie-এর Attribute পর্যবেক্ষণ করো।
6. কোন Data Client-এ আছে এবং কোন Data Server-এ থাকা উচিত, লিখে রাখো।

### Lab C: Access Control Test

দুটি Test User তৈরি করো। User A একটি Note তৈরি করবে, User B আরেকটি Note তৈরি করবে। User A যেন User B-এর Note Read, Update বা Delete করতে না পারে, তা API Test দিয়ে যাচাই করো।

### Lab D: PortSwigger Academy

PortSwigger Web Security Academy-এর Beginner Learning Path থেকে HTTP, Access Control, Authentication ও XSS-এর Lab করো। প্রতিটি Lab শেষে Vulnerability-এর Root Cause এবং Fix নিজের ভাষায় লিখবে।

## Mini Project: Secure Notes API

একটি ছোট Notes API তৈরি করো। API-তে থাকবে:

- User Registration ও Login
- স্বীকৃত Password Hashing Library
- Session বা Token-based Authentication
- Note Create, Read, Update ও Delete
- প্রতিটি Note-এর Owner
- Server-side Authorization
- Input Validation
- Rate Limiting
- নিরাপদ Error Response
- Unit ও Integration Test

### Data Model-এর ধারণা

```mermaid
erDiagram
    USERS ||--o{ NOTES : owns
    USERS {
        int id PK
        string email
        string password_hash
    }
    NOTES {
        int id PK
        int owner_id FK
        string title
        text body
        datetime created_at
    }
```

### Security Test Matrix

| Test | প্রত্যাশিত ফল |
|---|---|
| Anonymous User Note পড়তে চায় | Authentication ছাড়া Reject |
| User A নিজের Note পড়ে | Allow |
| User A, User B-এর Note পড়ে | Reject |
| User A, User B-এর Note Update করে | Reject |
| User A, User B-এর Note Delete করে | Reject |
| Invalid Input পাঠানো হয় | Validation Error |
| ভুল Password দিয়ে Login | Generic Authentication Failure |

শুধু Frontend-এ Button লুকিয়ে রাখলে Authorization হয় না। প্রতিটি API Request-এ Server-কে Permission যাচাই করতে হবে।

## Vulnerability Report কীভাবে লিখবে?

একটি ভালো Finding-এ থাকবে:

1. **Title:** সমস্যার সংক্ষিপ্ত নাম।
2. **Summary:** কী ঘটছে।
3. **Affected Component:** কোন Endpoint বা Feature।
4. **Preconditions:** কোন শর্তে সমস্যা হয়।
5. **Reproduction:** কেবল Lab-এর ধাপ।
6. **Impact:** বাস্তবে কী ক্ষতি হতে পারে।
7. **Evidence:** Request/Response বা Test Result।
8. **Remediation:** কীভাবে ঠিক করতে হবে।
9. **Retest:** Fix-এর পর কীভাবে যাচাই করেছ।

প্রমাণ ছাড়া Severity বাড়িয়ে লিখবে না। একটি Vulnerability-এর Impact Application-এর Data, Permission এবং Deployment Context অনুযায়ী বদলায়।

## সাধারণ ভুল ধারণা

1. **Login হলেই User Authorized।** না; Authentication ও Authorization আলাদা।
2. **Random ID থাকলে IDOR হয় না।** Random ID অনুমান কঠিন করতে পারে, Permission Check-এর বিকল্প নয়।
3. **Frontend Validation যথেষ্ট।** Request সরাসরি পরিবর্তন করা যায়; Server-side Validation দরকার।
4. **HttpOnly XSS বন্ধ করে।** এটি JavaScript থেকে Cookie পড়া সীমিত করে; XSS-এর সব প্রভাব বন্ধ করে না।
5. **HTTPS থাকলে Application Secure।** HTTPS Transport সুরক্ষা দেয়; Broken Access Control ঠিক করে না।
6. **Input Sanitization সব Injection আটকায়।** Query Parameterization ও Context-aware Encoding-এর মতো উপযুক্ত প্রতিরক্ষা দরকার।

## নিজেকে যাচাই করো

1. HTTP Stateless বলার অর্থ কী?
2. Cookie ও Server-side Session-এর ভূমিকা আলাদা কীভাবে?
3. Authentication সফল হলেও Authorization কেন ব্যর্থ হতে পারে?
4. Object ID পরিবর্তন করে অন্যের Data পাওয়া গেলে কোন Security Boundary ভাঙে?
5. Parameterized Query Injection ঝুঁকি কীভাবে কমায়?
6. XSS ও CSRF-এর মূল পার্থক্য কী?
7. HttpOnly Cookie কী সুরক্ষা দেয় এবং কী দেয় না?
8. Logout-এর সময় শুধু Browser Cookie মুছে ফেলা যথেষ্ট নাও হতে পারে কেন?
9. Password Store করতে সাধারণ Hash Function-এর বদলে Password Hashing Algorithm কেন দরকার?

## পরবর্তী অধ্যায়ের প্রস্তুতি

এখানে আমরা Application Layer-এর Trust Boundary ও Security Control শিখেছি। পরবর্তী ধাপে Malware Analysis, Reverse Engineering এবং Detection Engineering-এর মতো বিষয় শিখতে গেলে একই অভ্যাস কাজে লাগবে: Input কোথা থেকে এসেছে, কোন Component সেটি বিশ্বাস করছে, কী Evidence আছে এবং কীভাবে নিরাপদে যাচাই করা যায়।

## References

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)
- [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
