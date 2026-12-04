# Web & API Security

HTTP, browser security boundaries, web vulnerabilities, API authorization, secure implementation, and testing.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [HTTP & Web Architecture](./foundations/http-and-web-architecture/README.md) - Requests, responses, methods, headers, cookies, proxies, and application flow.
2. [Browser Security Model](./foundations/browser-security-model/README.md) - Origins, same-origin policy, CORS, sandboxing, and browser trust boundaries.
3. [Input Handling & Output Encoding](./foundations/input-handling-and-output-encoding/README.md) - Validation, canonicalization, encoding contexts, and safe rendering.
4. [Web Sessions & State](./foundations/web-sessions-and-state/README.md) - Cookies, session identifiers, lifecycle, and server-side state.
5. [API Design & Authentication](./foundations/api-design-and-authentication/README.md) - REST/GraphQL, tokens, authentication, and API trust boundaries.

### Attacks

1. [SQL Injection](./attacks/sql-injection/README.md) - Unsafe query construction, impact, parameterization, and verification.
2. [Cross-Site Scripting (XSS)](./attacks/cross-site-scripting/README.md) - Execution contexts, browser impact, output encoding, and CSP.
3. [Cross-Site Request Forgery (CSRF)](./attacks/cross-site-request-forgery/README.md) - Ambient credentials, request intent, and anti-CSRF controls.
4. [Server-Side Request Forgery (SSRF)](./attacks/server-side-request-forgery/README.md) - Server-side request trust boundaries and egress defenses.
5. [Broken Object Level Authorization (BOLA)](./attacks/broken-object-level-authorization/README.md) - Object ownership and authorization decisions in APIs.
6. [Path Traversal](./attacks/path-traversal/README.md) - Path resolution, canonicalization, and safe file access.
7. [File Upload Vulnerabilities](./attacks/file-upload-vulnerabilities/README.md) - Unsafe upload handling, storage, parsing, and validation.
8. [Command Injection](./attacks/command-injection/README.md) - Shell boundaries, unsafe process invocation, and safe APIs.
9. [Insecure Deserialization](./attacks/insecure-deserialization/README.md) - Untrusted object reconstruction and safer serialization.

### Defense And Testing

1. [API Security Testing](./defense-and-testing/api-security-testing/README.md) - Object/function authorization, input limits, and data exposure.
2. [Secure Web Implementation](./defense-and-testing/secure-web-implementation/README.md) - Secure defaults, headers, encoding, and defensive design.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
