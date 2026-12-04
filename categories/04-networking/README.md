# Networking

Network fundamentals, protocol behavior, packet analysis, network attacks, monitoring, and defense.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Network Models & Encapsulation](./foundations/network-models-and-encapsulation/README.md) - OSI/TCP-IP models, encapsulation, frames, packets, and segments.
2. [Ethernet & Switching](./foundations/ethernet-and-switching/README.md) - MAC addressing, switching, VLANs, and Layer 2 behavior.
3. [IP Addressing & Routing](./foundations/ip-addressing-and-routing/README.md) - IPv4/IPv6, subnetting, routing tables, and packet forwarding.
4. [ARP, ICMP & Neighbor Discovery](./foundations/arp-icmp-and-neighbor-discovery/README.md) - Local discovery, diagnostics, and address-resolution behavior.
5. [TCP, UDP & Sockets](./foundations/tcp-udp-and-sockets/README.md) - Transport semantics, handshakes, ports, sockets, and connection states.
6. [DNS & DHCP](./foundations/dns-and-dhcp/README.md) - Name resolution, leases, records, and failure modes.
7. [TLS & Network Encryption](./foundations/tls-and-network-encryption/README.md) - Certificates, handshakes, trust validation, and encrypted traffic.
8. [Packet Capture Fundamentals](./foundations/packet-capture-fundamentals/README.md) - Capture/display filters, protocol dissection, and traffic baselining.

### Attacks

1. [ARP Spoofing](./attacks/arp-spoofing/README.md) - Understand local network impersonation and observable indicators.
2. [DNS Spoofing & Cache Poisoning](./attacks/dns-spoofing-and-cache-poisoning/README.md) - Study name-resolution manipulation, trust assumptions, and defenses.
3. [TCP Session Hijacking](./attacks/tcp-session-hijacking/README.md) - Understand session trust weaknesses and protocol mitigations.
4. [Network Denial of Service](./attacks/network-denial-of-service/README.md) - Classify resource exhaustion and defensive traffic controls.

### Analysis And Defense

1. [Network Reconnaissance & Enumeration](./analysis-and-defense/network-reconnaissance-and-enumeration/README.md) - Map authorized lab assets and interpret exposed services.
2. [Network Traffic Analysis](./analysis-and-defense/network-traffic-analysis/README.md) - Use packet evidence to reconstruct communication and anomalies.
3. [Network Segmentation & Firewalls](./analysis-and-defense/network-segmentation-and-firewalls/README.md) - Design and validate filtering, segmentation, and least exposure.

## Topic boundaries

[Foundations of Computer & Security](../01-foundations-of-computer-and-security/README.md)-এর Networking Fundamentals chapter-এ কেবল introductory networking overview থাকবে, যাতে learner এই category শুরু করার মতো vocabulary ও basic mental model পায়। এই category সেই ধারণাগুলোকে বিস্তারিতভাবে শেখাবে: network models, Ethernet, IP addressing, routing, transport, DNS/DHCP, TLS, packet capture, traffic analysis, network attacks এবং defense। Introductory ধারণা প্রয়োজনমতো সংক্ষেপে recap করে foundational chapter-এ cross-link করা হবে; একই beginner overview অকারণে duplicate করা হবে না।

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
