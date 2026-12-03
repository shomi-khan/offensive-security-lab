# অধ্যায় ২: Networking Fundamentals
## একটি Request কীভাবে নিজের Computer থেকে দূরের Server-এ পৌঁছায়?

Browser-এ একটি Website-এর Address লিখে Enter চাপলে কয়েক মুহূর্তের মধ্যে Page খুলে যায়। এই ছোট্ট ঘটনার আড়ালে থাকে অনেকগুলো ধাপ: নাম থেকে IP Address খোঁজা, Network Route নির্বাচন, Connection তৈরি, Data-কে Packet-এ ভাগ করা, Server-এ পৌঁছানো এবং Response ফিরিয়ে আনা।

Security শেখার জন্য এই পথটি জানা জরুরি। কারণ Port Scanner, Packet Analyzer, Network Monitor কিংবা Malware-এর Network Behavior বিশ্লেষণ, সব ক্ষেত্রেই Network-এর মৌলিক নিয়ম কাজে লাগে।

## শেখার লক্ষ্য

এই অধ্যায় শেষে তুমি:

- Network Layering কেন প্রয়োজন ব্যাখ্যা করতে পারবে।
- MAC Address, IP Address, Port ও Socket-এর পার্থক্য বুঝবে।
- TCP ও UDP-এর কাজ এবং সীমাবদ্ধতা ব্যাখ্যা করতে পারবে।
- DNS Resolution-এর সাধারণ Flow বুঝবে।
- HTTP Request/Response ও HTTPS-এর ভূমিকা বুঝবে।
- Wireshark দিয়ে নিজের Lab Traffic বিশ্লেষণ করতে পারবে।
- Localhost-এ একটি ছোট Client-Server Program তৈরি করতে পারবে।

## ১. Network কেন Layer-এ ভাগ করা হয়?

ধরা যাক, তুমি একটি Application তৈরি করছ, যেটি অন্য Computer-এ Data পাঠাবে। তোমার Application-এর কাজ হওয়া উচিত Data-র অর্থ নিয়ে; Ethernet Cable কীভাবে Signal পাঠায়, সেটি নিয়ে নয়। আবার Network Hardware-এর কাজ হওয়া উচিত Frame পাঠানো, Application-এর Login Logic বোঝা নয়।

এই দায়িত্ব ভাগ করতেই Layered Architecture ব্যবহৃত হয়। প্রতিটি Layer নিচের Layer-এর Service ব্যবহার করে এবং উপরের Layer-কে একটি নির্দিষ্ট Interface দেয়।

### TCP/IP Model

```mermaid
flowchart TB
    A["Application Layer<br/>HTTP, DNS, SSH"]
    T["Transport Layer<br/>TCP, UDP"]
    I["Internet Layer<br/>IP, ICMP"]
    L["Link Layer<br/>Ethernet, Wi-Fi"]
    P["Physical Medium<br/>Cable, Radio"]
    A --> T --> I --> L --> P
```

| Layer | প্রধান দায়িত্ব | উদাহরণ |
|---|---|---|
| Application | Application-এর ভাষায় যোগাযোগ | HTTP, DNS, SSH |
| Transport | Process-to-process Data Delivery | TCP, UDP |
| Internet | Network-এর মধ্যে Packet পৌঁছানো | IPv4, IPv6 |
| Link | একই Link-এ Frame আদান-প্রদান | Ethernet, Wi-Fi |

OSI Model-এ সাতটি Layer আছে। TCP/IP Model Internet Protocol Suite-কে তুলনামূলকভাবে কম Layer-এ ব্যাখ্যা করে। দুই Model-ই শেখার Map; বাস্তব Implementation সবসময় বইয়ের Box-এর সঙ্গে হুবহু মেলে না।

## ২. Encapsulation: Data কীভাবে Packet হয়?

Application একটি Message তৈরি করল। Transport Layer সেটির সঙ্গে TCP বা UDP Header যুক্ত করল। Internet Layer IP Header যোগ করল। Link Layer নিজের Header ও প্রয়োজনে Trailer যুক্ত করে Frame তৈরি করল।

এই ধাপে ধাপে Header যোগ করার প্রক্রিয়াকে Encapsulation বলে। Receiver-এর দিকে বিপরীত প্রক্রিয়া, Decapsulation, ঘটে।

```mermaid
flowchart TD
    A["Application Data"]
    B["TCP/UDP Header + Data<br/>Segment / Datagram"]
    C["IP Header + Payload<br/>Packet"]
    D["Link Header + Payload + Trailer<br/>Frame"]
    E["Physical Signals"]
    A --> B --> C --> D --> E
```

একটি Layer-এর Header সাধারণত তার নিজের Layer-এর কাজের জন্য প্রয়োজনীয় তথ্য বহন করে। যেমন IP Header-এ Source ও Destination IP Address থাকে; TCP Header-এ Port ও Sequence-সংক্রান্ত তথ্য থাকে।

## ৩. MAC Address, IP Address ও Port

এগুলো তিনটি আলাদা প্রশ্নের উত্তর দেয়।

- **MAC Address:** Local Link-এ কোন Network Interface-এর সঙ্গে Frame আদান-প্রদান হচ্ছে?
- **IP Address:** কোন Network Interface বা Host-এ Packet পাঠাতে হবে?
- **Port:** সেই Host-এর কোন Application Endpoint Data পাবে?

একটি উদাহরণ:

```text
Destination IP:   203.0.113.20
Destination Port: 443
Transport:        TCP
```

এখানে IP Address Host/Interface-কে চিহ্নিত করছে, আর Port সেই Host-এ TCP-এর 443 নম্বর Endpoint নির্দেশ করছে। Port Number নিজে Service-এর পরিচয়ের নিশ্চয়তা নয়। 443-এ HTTPS চলা প্রচলিত, কিন্তু অন্য Protocol বা Service-ও সেখানে থাকতে পারে।

### Local Network-এ MAC-এর ভূমিকা

একটি Host যখন নিজের Local Network-এর বাইরে থাকা IP-তে Packet পাঠায়, তখন সাধারণত Ethernet Frame-এর Destination MAC Address হয় Default Gateway-এর Interface-এর MAC Address। Router পরের Network-এ পাঠানোর জন্য নতুন Link-Layer Frame তৈরি করে।

```mermaid
flowchart LR
    A["তোমার Laptop"]
    R["Default Gateway / Router"]
    S["Remote Server"]
    A -->|"Local Frame<br/>Gateway MAC"| R
    R -->|"Next Link Frame"| S
```

অর্থাৎ Remote Server-এর IP জানা থাকলেই Laptop সরাসরি Remote Server-এর MAC Address ব্যবহার করে না। MAC Address-এর ব্যবহার Link-এর সীমানায়।

## ৪. IP Address ও Routing

IP Address Network Layer-এ Addressing-এর ব্যবস্থা দেয়। IPv4 Address 32-bit; IPv6 Address 128-bit। Subnet Mask বা Prefix দিয়ে বোঝা যায় কোন অংশ Network Prefix এবং কোন অংশ Host Address-এর জন্য ব্যবহৃত হচ্ছে।

উদাহরণ: `192.168.10.25/24`

এখানে `/24` মানে প্রথম 24 Bit Network Prefix। একই `/24` Network-এর একটি সাধারণ Host Address Range হলো `192.168.10.1` থেকে `192.168.10.254`; তবে Network ও Broadcast Address-সহ ব্যবহারযোগ্যতা IPv4 Subnet-এর নিয়মের ওপর নির্ভর করে।

**Default Gateway** হলো এমন Router, যার কাছে Host নিজের Subnet-এর বাইরের Destination-এর Packet পাঠায়।

Linux-এ দেখো:

```bash
ip addr
ip route
ip neigh
```

- `ip addr` Interface ও Address দেখায়।
- `ip route` Routing Table দেখায়।
- `ip neigh` Neighbor Cache দেখায়, যেখানে IPv4-এ ARP এবং IPv6-এ NDP-সংক্রান্ত তথ্য থাকতে পারে।

## ৫. TCP: নির্ভরযোগ্য Byte Stream

TCP Connection-oriented Transport Protocol। এটি Application-কে Ordered Byte Stream দেয়। অর্থাৎ Application Data-কে Message Boundary ধরে পাঠানো হয় না; Receiver-কে নিজের Protocol অনুযায়ী Message-এর সীমানা নির্ধারণ করতে হয়।

TCP সাধারণত Reliability-এর জন্য Sequence Number, Acknowledgment, Retransmission এবং Flow/Congestion Control ব্যবহার করে।

### Three-way Handshake

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN
    S-->>C: SYN + ACK
    C->>S: ACK
    Note over C,S: TCP connection established
```

- **SYN:** Client Connection শুরু করতে চায়।
- **SYN-ACK:** Server অনুরোধ গ্রহণ করে এবং নিজের Sequence Number জানায়।
- **ACK:** Client Server-এর উত্তর স্বীকার করে।

এটি TCP Connection Establishment-এর সাধারণ চিত্র। বাস্তব TCP-তে Options, State এবং বিভিন্ন Edge Case রয়েছে।

### TCP Reliable মানে কী?

Reliable মানে TCP Application-কে Ordered Byte Stream দেওয়ার জন্য প্রয়োজনীয় ব্যবস্থা নেয়। Packet হারালে Retransmission হতে পারে; Packet ভিন্ন ক্রমে পৌঁছালে TCP সঠিক ক্রমে Data উপস্থাপন করে।

তবে TCP নিজে Application-এর Business Operation একবারই ঘটবে, এমন নিশ্চয়তা দেয় না। Connection ভেঙে গেলে Client বুঝতে নাও পারে Server Request Process করেছে কি না। তাই Payment API-র মতো ক্ষেত্রে Idempotency Key-এর মতো Application-level Design দরকার হতে পারে।

## ৬. UDP: Datagram ভিত্তিক যোগাযোগ

UDP Connection Establishment ছাড়াই Datagram পাঠাতে দেয়। এটি TCP-এর মতো Delivery, Ordering বা Duplicate Protection Guarantee দেয় না। কম Overhead ও Message Boundary ধরে রাখার প্রয়োজন থাকলে UDP উপযোগী হতে পারে।

DNS-এর প্রচলিত Query-তে UDP ব্যবহৃত হয়, যদিও প্রয়োজন অনুযায়ী TCP-ও ব্যবহৃত হয়। Real-time Media এবং কিছু আধুনিক Transport Protocol-ও UDP ব্যবহার করে।

| বৈশিষ্ট্য | TCP | UDP |
|---|---|---|
| যোগাযোগের ধরন | Connection-oriented | Datagram |
| Ordering | TCP Stream-এ বজায় রাখে | নিজে Guarantee দেয় না |
| Retransmission | Protocol-এ আছে | নিজে নেই |
| Message Boundary | Byte Stream | Datagram Boundary |
| ব্যবহার | Web, SSH, Database Connection | DNS, Media, Real-time Traffic |

UDP মানেই দ্রুত বা অনিরাপদ, এমন নয়। কোন Protocol উপযোগী হবে তা Application-এর Requirement-এর ওপর নির্ভর করে।

## ৭. DNS: নাম থেকে Address

মানুষ `example.com` মনে রাখতে পারে; Network Communication-এর জন্য IP Address প্রয়োজন হয়। DNS একটি Distributed Naming System, যা Domain Name-এর সঙ্গে বিভিন্ন ধরনের Record যুক্ত করে।

সাধারণ Browser Visit-এ একটি সরল Flow:

```mermaid
sequenceDiagram
    participant B as Browser / OS
    participant R as Recursive Resolver
    participant A as Authoritative DNS
    B->>R: example.com-এর Address চাই
    Note over R: Cache পরীক্ষা
    R->>A: প্রয়োজন হলে DNS Query
    A-->>R: DNS Record
    R-->>B: DNS Response
    B->>B: Address ব্যবহার করে Connection শুরু
```

গুরুত্বপূর্ণ Record:

- **A:** IPv4 Address
- **AAAA:** IPv6 Address
- **CNAME:** অন্য Name-এর Alias
- **MX:** Mail Server
- **NS:** Name Server
- **TXT:** Text-based Record; বিভিন্ন Verification ও Policy-তে ব্যবহৃত হয়

DNS সবসময় এক ধাপে হয় না। Cache, Recursive Resolver, Root Server, TLD Server এবং Authoritative Server-এর ভূমিকা রয়েছে।

নিজে পরীক্ষা করো:

```bash
dig example.com
dig example.com A
dig example.com AAAA
dig example.com MX
```

## ৮. HTTP ও HTTPS

HTTP হলো Application Layer Protocol। Client Request পাঠায়, Server Response দেয়। HTTP-এর Message-এ Start Line, Header এবং প্রয়োজনে Body থাকে।

একটি ধারণাগত Request:

```http
GET /docs HTTP/1.1
Host: example.com
Accept: text/html
User-Agent: ExampleBrowser
```

একটি ধারণাগত Response:

```http
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 120

<html>...</html>
```

**Method:** Client কী ধরনের Operation চাইছে, যেমন GET বা POST।

**Status Code:** Server Request-এর ফল কী, যেমন 200, 404 বা 500।

**Header:** Message সম্পর্কে Metadata বহন করে।

**Body:** মূল Content বহন করতে পারে।

HTTP Stateless: Protocol নিজে আগের Request-এর User State ধরে রাখে না। Application Cookie, Session বা Token ব্যবহার করে State পরিচালনা করতে পারে।

### HTTPS কী যোগ করে?

HTTPS হলো TLS-এর মাধ্যমে সুরক্ষিত HTTP Communication। TLS-এর লক্ষ্য:

- **Confidentiality:** মাঝপথের পর্যবেক্ষক যেন সাধারণভাবে Content পড়তে না পারে।
- **Integrity:** পথে Data পরিবর্তন হয়েছে কি না শনাক্ত করা।
- **Authentication:** Certificate যাচাইয়ের মাধ্যমে Client যেন সঠিক Server-এর সঙ্গে কথা বলছে তা যাচাই করতে পারে।

HTTPS থাকলেও সবকিছু গোপন হয় না। Network Observer সাধারণত IP Address, Connection Timing, Traffic Size এবং কিছু Metadata দেখতে পারে। DNS ও TLS-এর নির্দিষ্ট Configuration অনুযায়ী আরও কিছু তথ্য দৃশ্যমান হতে পারে। HTTPS Application Content-কে সুরক্ষা দেয়, কিন্তু Application-এর Authorization Bug ঠিক করে না।

## ৯. Socket: Application ও Network Stack-এর সংযোগ

Socket হলো Network Communication-এর জন্য Operating System প্রদত্ত Programming Interface। TCP Server সাধারণত Socket তৈরি করে, Address-এ Bind করে, Listen করে এবং Client Connection Accept করে।

```mermaid
flowchart TD
    A["socket()"] --> B["bind()"]
    B --> C["listen()"]
    C --> D["accept()"]
    D --> E["recv() / read()"]
    E --> F["send() / write()"]
    F --> G["close()"]
```

Client-এর Flow সাধারণত `socket()` → `connect()` → `send()/recv()` → `close()`।

এই Function-গুলোর Error Handle করা জরুরি। `recv()` সবসময় তোমার প্রত্যাশিত সম্পূর্ণ Message ফেরত দেবে না। TCP Byte Stream হওয়ায় একবারে যত Byte পাওয়া যায়, সেটি পরীক্ষা করে Protocol অনুযায়ী বাকি Data পড়তে হয়।

## Hands-on Lab

### Lab A: নিজের Network Interface দেখো

```bash
ip addr
ip route
ip neigh
ss -tuln
```

নিজের Interface, IP, Default Route এবং Listening Socket নোট করো।

### Lab B: DNS পরীক্ষা

```bash
dig example.com
dig example.com A
```

Query, Answer, TTL এবং Resolver-এর তথ্য দেখো। TTL কেন Cache-এর জন্য গুরুত্বপূর্ণ, নিজের ভাষায় লেখো।

### Lab C: HTTP Request পরীক্ষা

```bash
curl -v https://example.com/
```

Request Header, TLS Connection এবং Response Status পর্যবেক্ষণ করো। Output-এর কোন অংশ HTTP, কোন অংশ TLS/Connection-সংক্রান্ত তা আলাদা করার চেষ্টা করো।

### Lab D: Wireshark

নিজের Computer-এর Network Interface-এ Capture শুরু করো। নিজের Browser দিয়ে একটি সাধারণ Website খোলো। DNS Query ও TCP Handshake খুঁজে বের করো। Filter হিসেবে `dns`, `tcp` এবং `tls` ব্যবহার করতে পারো। অন্যের Traffic Capture করবে না।

## Mini Project: Local Echo Client/Server

একটি Server তৈরি করো, যা শুধু `127.0.0.1`-এ Bind করবে। Client Text পাঠাবে, Server সেই Text ফিরিয়ে দেবে।

প্রয়োজনীয় আচরণ:

1. Server Port Bind করবে এবং Connection Accept করবে।
2. Client Connect করে একটি ছোট Message পাঠাবে।
3. Server যত Byte পেয়েছে তা যাচাই করে Reply পাঠাবে।
4. Client Connection বন্ধ করবে।
5. Invalid Input, Timeout ও Connection Error Handle করবে।

TCP Stream-এর কারণে একবারে সম্পূর্ণ Message আসবেই, এমন ধরে নিও না। সহজ Lab-এ Newline Delimiter ব্যবহার করে Message Boundary নির্ধারণ করতে পারো।

## Troubleshooting: সাধারণ সমস্যা

- **Connection refused:** Host পৌঁছানো গেলেও Port-এ Listener না থাকা বা Reject হওয়ার সম্ভাবনা।
- **Timeout:** Packet Drop, Firewall, Routing বা Server Response না পাওয়ার কারণে হতে পারে।
- **Name resolution failure:** DNS Resolver বা Domain Configuration পরীক্ষা করো।
- **Port open কিন্তু Service অচেনা:** Port Number নয়, Protocol Response ও Service Configuration যাচাই করো।
- **Wireshark-এ Traffic নেই:** ভুল Interface নির্বাচন, Permission বা Capture Filter পরীক্ষা করো।

## নিজেকে যাচাই করো

1. MAC Address ও IP Address কেন আলাদা Layer-এ ব্যবহৃত হয়?
2. Local Network-এর বাইরে Packet পাঠাতে Default Gateway কেন প্রয়োজন?
3. TCP Reliable হলেও Application-level Duplicate Operation কেন ঘটতে পারে?
4. UDP Datagram Boundary ধরে রাখে, TCP কেন Byte Stream?
5. DNS Cache থাকলে প্রতিবার Authoritative Server-এ Query যায় না কেন?
6. HTTPS Network Observer-এর কাছ থেকে কোন তথ্য আড়াল করে, আর কোন তথ্য আড়াল করে না?
7. TCP Server-এ `recv()` একবার কল করলেই সম্পূর্ণ Message পাওয়া যাবে, এমন ধরে নেওয়া ভুল কেন?

## পরবর্তী অধ্যায়ের প্রস্তুতি

পরের অধ্যায়ে Reconnaissance ও Network Discovery শিখব। সেখানে Port, Socket, TCP Handshake, Timeout এবং Firewall-এর ধারণাগুলো সরাসরি কাজে লাগবে।

## References

- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/)
- [Linux socket(7) Manual](https://man7.org/linux/man-pages/man7/socket.7.html)
- [Wireshark Documentation](https://www.wireshark.org/docs/)
- [RFC Editor](https://www.rfc-editor.org/)
- [Cloudflare Learning Center: What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/)
- [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
