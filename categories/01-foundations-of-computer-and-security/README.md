# Foundations of Computer & Security

Computing, programming, operating-system, networking, and security fundamentals.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Computing Model & Binary Data](./foundations/computing-and-binary-data/README.md) - Bits, bytes, number systems, and data representation.
2. [Programming for Security](./foundations/programming-for-security/README.md) - Programming basics, scripting, code reading, and memory-safe habits.
3. [Computer Architecture](./foundations/computer-architecture/README.md) - CPU, registers, memory hierarchy, instructions, and privilege levels.
4. [Operating System Fundamentals](./foundations/operating-system-fundamentals/README.md) - Kernel, user space, processes, system calls, and resource management.
5. [Processes, Threads & Concurrency](./foundations/processes-threads-and-concurrency/README.md) - Execution contexts, scheduling, synchronization, and race conditions.
6. [Filesystems & Permissions](./foundations/filesystems-and-permissions/README.md) - Files, directories, ownership, permissions, and access control.
7. [Networking Fundamentals](./foundations/networking-fundamentals/README.md) - Addressing, routing, ports, sockets, and core protocols.
8. [Security Fundamentals](./foundations/security-fundamentals/README.md) - CIA triad, threats, vulnerabilities, risk, trust boundaries, and defense in depth.
9. [Linux Command Line & Tooling](./foundations/linux-command-line/README.md) - Shell, core utilities, processes, and permissions.
10. [Virtualization & Lab Safety](./foundations/virtualization-and-lab-safety/README.md) - VMs, containers, snapshots, isolation, and responsible experimentation.

## Topic boundaries

এই category-র [Networking Fundamentals](./foundations/networking-fundamentals/README.md) chapter-টি computer ও security শেখার জন্য প্রয়োজনীয় introductory overview: addressing, routing, ports, sockets এবং core protocol ধারণার প্রাথমিক পরিচয়। এটি পূর্ণাঙ্গ networking course নয়। Protocol mechanics, packet structure, switching, subnetting, routing behavior, traffic analysis, network attacks এবং network defense-এর বিস্তারিত learning path [Networking category](../04-networking/README.md)-তে থাকবে। দুই category-তে একই বিষয় অকারণে পুনরায় শেখানো হবে না; Foundations থেকে Networking-এর relevant chapter-এ cross-link করা হবে।

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
