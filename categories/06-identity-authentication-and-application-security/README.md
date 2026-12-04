# Identity, Authentication & Application Security

Identity, credentials, authentication, authorization, sessions, federation, application trust, and related attacks.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Identity & Access-Control Models](./foundations/identity-and-access-control-models/README.md) - Subjects, objects, roles, attributes, policies, and trust relationships.
2. [Password Security](./foundations/password-security/README.md) - Password storage, hashing, salts, reset flows, and credential hygiene.
3. [Authentication Factors & MFA](./foundations/authentication-factors-and-mfa/README.md) - Factor types, phishing resistance, recovery, and assurance.
4. [Authorization Models](./foundations/authorization-models/README.md) - RBAC, ABAC, policy evaluation, and least privilege.
5. [Sessions & Token Lifecycle](./foundations/sessions-and-token-lifecycle/README.md) - Creation, rotation, expiry, revocation, and secure storage.
6. [OAuth, OpenID Connect & Federation](./foundations/oauth-oidc-and-federation/README.md) - Actors, flows, tokens, scopes, claims, and trust relationships.

### Attacks

1. [Credential Stuffing & Password Spraying](./attacks/credential-stuffing-and-password-spraying/README.md) - Reused credentials, rate controls, and detection signals.
2. [Brute Force & Account Enumeration](./attacks/brute-force-and-account-enumeration/README.md) - Authentication abuse and privacy-preserving responses.
3. [Session Fixation](./attacks/session-fixation/README.md) - Session identifier lifecycle flaws and rotation defenses.
4. [Session Token Theft & Replay](./attacks/session-token-theft-and-replay/README.md) - Token exposure, replay risk, and binding/rotation controls.
5. [Broken Access Control](./attacks/broken-access-control/README.md) - Missing or inconsistent authorization checks.
6. [OAuth/OIDC Misconfiguration](./attacks/oauth-oidc-misconfiguration/README.md) - Redirect, state, nonce, audience, and scope validation failures.

### Defense

1. [Phishing-Resistant Authentication](./defense/phishing-resistant-authentication/README.md) - Passkeys, FIDO2/WebAuthn concepts, and deployment considerations.

## Topic boundaries

এই category-র [Password Security](./foundations/password-security/README.md) chapter-এর scope হলো authentication credential lifecycle: password selection ও handling, secure password storage-এর requirements, salts-এর ভূমিকা, reset/recovery flow, credential stuffing resistance এবং operational credential hygiene। Password storage-এ ব্যবহৃত hash/KDF primitive কীভাবে কাজ করে, cryptographic properties, algorithm selection ও implementation pitfalls-এর canonical technical explanation থাকবে [Cryptography & Applied Cryptography](../07-cryptography-and-applied-cryptography/README.md) category-তে। Password Security chapter প্রয়োজনীয় primitive-এর contextual overview দেবে এবং বিস্তারিত ব্যাখ্যার জন্য canonical chapter-এ link করবে। Authentication-এর বাইরে general-purpose hashing এই category-র scope নয়।

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
