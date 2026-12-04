# Mobile & IoT Security

Mobile platforms, embedded devices, firmware, device communication, and IoT defense.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Mobile Platform Architecture](./foundations/mobile-platform-architecture/README.md) - Android/iOS app models, sandboxing, permissions, and trust boundaries.
2. [Mobile App Storage & Privacy](./foundations/mobile-app-storage-and-privacy/README.md) - Local data, key stores, backups, and sensitive information handling.
3. [Mobile Network & API Communication](./foundations/mobile-network-and-api-communication/README.md) - TLS, certificate validation, API calls, and app traffic analysis.
4. [Android Application Internals](./foundations/android-application-internals/README.md) - APK structure, manifest, components, intents, and runtime.
5. [iOS Application Internals](./foundations/ios-application-internals/README.md) - App bundles, entitlements, signing, and platform security controls.
6. [IoT Architecture & Protocols](./foundations/iot-architecture-and-protocols/README.md) - Device lifecycle, MQTT, CoAP, gateways, and cloud integration.
7. [Firmware & Embedded Fundamentals](./foundations/firmware-and-embedded-fundamentals/README.md) - Boot process, firmware images, filesystems, and hardware interfaces.

### Attacks

1. [Mobile Insecure Data Storage](./attacks/mobile-insecure-data-storage/README.md) - Investigate exposed app data and secure storage alternatives.
2. [Mobile Insecure Communication](./attacks/mobile-insecure-communication/README.md) - Study transport and certificate-validation failures.
3. [IoT Default Credentials](./attacks/iot-default-credentials/README.md) - Understand default access risks and device onboarding defenses.
4. [IoT Firmware Exposure](./attacks/iot-firmware-exposure/README.md) - Analyze secrets, debug interfaces, and unsafe firmware distribution.

### Testing And Defense

1. [Mobile Application Security Testing](./testing-and-defense/mobile-application-security-testing/README.md) - Perform scoped static/dynamic testing and document findings.
2. [Mobile & IoT Hardening](./testing-and-defense/mobile-and-iot-hardening/README.md) - Apply secure updates, least privilege, key storage, and lifecycle controls.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
