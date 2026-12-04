# Cryptography & Applied Cryptography

Cryptographic building blocks, protocols, key management, implementation pitfalls, and verification.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Cryptography Goals & Threat Models](./foundations/cryptography-goals-and-threat-models/README.md) - Confidentiality, integrity, authenticity, adversaries, and assumptions.
2. [Number Theory & Finite Fields](./foundations/number-theory-and-finite-fields/README.md) - Modular arithmetic and mathematics behind common primitives.
3. [Encoding vs Encryption vs Hashing](./foundations/encoding-vs-encryption/README.md) - Representation, reversible secrecy, and one-way digests.
4. [Cryptographic Randomness](./foundations/cryptographic-randomness/README.md) - Entropy, CSPRNGs, nonces, salts, and unpredictability.
5. [Hash Functions & Password Hashing](./foundations/hash-functions-and-password-hashing/README.md) - Digest properties, collision resistance, KDFs, and password storage.
6. [Message Authentication Codes](./foundations/message-authentication-codes/README.md) - HMAC, integrity, authenticity, and key handling.
7. [Symmetric Encryption](./foundations/symmetric-encryption/README.md) - Block/stream ciphers, modes, AEAD, and nonce requirements.
8. [Public-Key Cryptography](./foundations/public-key-cryptography/README.md) - Key pairs, signatures, encryption, and trust assumptions.

### Protocols And Failures

1. [TLS Cryptographic Handshake](./protocols-and-failures/tls-cryptographic-handshake/README.md) - Negotiation, certificate validation, key establishment, and record protection.
2. [Cryptographic Implementation Failures](./protocols-and-failures/cryptographic-implementation-failures/README.md) - Nonce reuse, weak randomness, padding mistakes, and side-channel concepts.
3. [Key Management & Rotation](./protocols-and-failures/key-management-and-rotation/README.md) - Generation, storage, access, rotation, backup, and revocation.

## Topic boundaries

এই category-র [Hash Functions & Password Hashing](./foundations/hash-functions-and-password-hashing/README.md) chapter general-purpose cryptographic hash functions, digest properties, collision resistance, message integrity-এর প্রেক্ষাপট এবং password-storage-এর জন্য উপযুক্ত KDF-এর technical behavior ও implementation considerations শেখাবে। [Identity, Authentication & Application Security](../06-identity-authentication-and-application-security/README.md)-এর Password Security chapter password credential lifecycle, reset/recovery, operational controls এবং authentication-specific defenses-এর ওপর focused থাকবে। Identity chapter hash/KDF-এর প্রয়োজনীয় ধারণা সংক্ষেপে ব্যাখ্যা করে এখানে link করবে; cryptographic primitive-এর পূর্ণ আলোচনা এই category-তেই থাকবে।

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
