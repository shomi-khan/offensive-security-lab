# অধ্যায় ২: Networking Fundamentals

Network হলো আলাদা আলাদা Computer-এর মধ্যে যোগাযোগের ব্যবস্থা। Security-র অনেক ঘটনা আসলে Network-এর ওপর দিয়ে যাওয়া Data, Connection এবং Protocol বোঝার বিষয়। Packet capture বা Port Scanner তৈরি করার আগে এই অধ্যায়ের ভিত্তি পরিষ্কার করা দরকার।

## শেখার লক্ষ্য
- IP, MAC, Port এবং Socket-এর পার্থক্য বুঝতে পারবে।
- TCP ও UDP কীভাবে আলাদা, ব্যাখ্যা করতে পারবে।
- DNS ও HTTP Request-এর জীবনচক্র বুঝবে।
- Wireshark দিয়ে নিজের Lab-এর Traffic পর্যবেক্ষণ করতে পারবে।
- C বা Go দিয়ে Localhost-এ Client-Server Program লিখতে পারবে।

## ২.১ Network-এর স্তর

Network Communication-কে বোঝার জন্য Layered Model ব্যবহার করা হয়। OSI Model সাতটি স্তর দেখায়; TCP/IP Model বাস্তব Internet Protocol Suite-কে তুলনামূলকভাবে কম স্তরে ব্যাখ্যা করে। এগুলো শেখার মানচিত্র, প্রতিটি বাস্তব Implementation হুবহু textbook-এর বাক্স মেনে চলে না।

| ধারণা | কাজ | উদাহরণ |
|---|---|---|
| Link | একই Local Network-এ Frame আদান-প্রদান | Ethernet, Wi-Fi |
| Internet | Network-এর মধ্যে Packet পাঠানো | IP |
| Transport | Process-to-process যোগাযোগ | TCP, UDP |
| Application | Application-এর Protocol | HTTP, DNS |

একটি Browser যখন Website খোলে, Application Data Transport Layer-এ যায়, তারপর IP Packet এবং Link Frame-এর মধ্যে encapsulate হয়। Receiving side-এ উল্টোভাবে decapsulation ঘটে।

## ২.২ Address ও Port

- **MAC Address:** Local Link-এ Network Interface চেনাতে ব্যবহৃত হয়।
- **IP Address:** Network-এ Host বা Interface-কে address করতে ব্যবহৃত হয়।
- **Port:** একটি Host-এর মধ্যে কোন Application Endpoint-এ Data যাবে তা চিহ্নিত করে।
- **Socket:** Application ও Network Stack-এর মধ্যে যোগাযোগের Programming Interface/Endpoint।

একটি IP Address একা কোন Application-কে বোঝায় না। একই Host-এ একাধিক Service আলাদা Port-এ Listen করতে পারে।

## ২.৩ TCP বনাম UDP

TCP একটি Connection-oriented, reliable byte stream দেয়। Connection স্থাপনে Handshake হয়; Data Delivery, Ordering ও Retransmission TCP পরিচালনা করে। UDP Datagram ভিত্তিক; এটি নিজে TCP-এর মতো Delivery বা Ordering Guarantee দেয় না। Application প্রয়োজনমতো অতিরিক্ত Reliability যোগ করতে পারে।

TCP-এর ধারণাগত Handshake:

```text
Client                         Server
  | -------- SYN -------------> |
  | <----- SYN + ACK ---------- |
  | -------- ACK -------------> |
  |       Connection ready      |
```

এই Diagram TCP-এর সাধারণ Three-way Handshake বোঝায়; বাস্তবে TCP-তে আরও Option ও State আছে।

## ২.৪ DNS ও HTTP

DNS নামকে IP Address-এ resolve করতে সাহায্য করে। Browser সাধারণত DNS Resolution, Connection Setup, TLS Handshake (HTTPS হলে), HTTP Request এবং Response-এর ধাপ পেরোয়।

HTTP Request-এ Method, Path, Header এবং প্রয়োজনে Body থাকে। Response-এ Status Code, Header ও Body থাকে। HTTPS হলো HTTP-কে TLS দিয়ে সুরক্ষিতভাবে বহন করার প্রচলিত পদ্ধতি।

## Hands-on Lab

1. `ip addr`, `ip route`, `ss -tulpen` দিয়ে নিজের Machine-এর Network State দেখো।
2. `dig example.com` দিয়ে DNS Query পর্যবেক্ষণ করো।
3. Browser Developer Tools-এর Network Tab-এ নিজের Request ও Response দেখো।
4. Wireshark-এ নিজের Machine-এর DNS Query এবং TCP Handshake capture করো।
5. Localhost-এ একটি ছোট Echo Server ও Client তৈরি করো।

## Mini Project: Local Echo Client/Server

একটি Server শুধু `127.0.0.1`-এ Bind করবে। Client একটি Text পাঠাবে, Server একই Text ফিরিয়ে দেবে। Timeout, Invalid Input, Connection Close এবং Error Handling যোগ করো। Internet-facing Server বানানোর প্রয়োজন নেই।

## Packet Analysis Exercise

একটি নিজের তৈরি বা অনুমোদিত Capture File খুলে:
- Source/Destination IP চিহ্নিত করো।
- TCP Source ও Destination Port বের করো।
- DNS Query Name ও Response খুঁজে বের করো।
- HTTP হলে Method এবং Status Code শনাক্ত করো।
- কোন তথ্য Plaintext-এ দৃশ্যমান, আর TLS থাকলে কী আড়াল থাকে তা লিখে রাখো।

## নিজেকে যাচাই করো
1. IP Address ও Port-এর কাজ আলাদা কেন?
2. TCP Reliable বলার অর্থ কী?
3. UDP ব্যবহার করলেই Application অনিরাপদ হয়ে যায় কি?
4. DNS কেন প্রয়োজন?
5. HTTPS থাকলে Network Observer কী দেখতে পারে, আর কী দেখতে পারে না?

## References
- [Linux socket(7) manual](https://man7.org/linux/man-pages/man7/socket.7.html)
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/)
- [Wireshark Documentation](https://www.wireshark.org/docs/)
- [RFC Editor](https://www.rfc-editor.org/)
