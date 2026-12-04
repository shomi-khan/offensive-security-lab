# Wireless & Radio Network Security

RF fundamentals, Wi-Fi/Bluetooth protocols, wireless assessment, traffic analysis, and defensive monitoring.

> **Status:** Roadmap and chapter structure established. Full learning content will be developed chapter by chapter.

## How to use this category

- Follow the suggested order when learning from the beginning.
- Each chapter will identify its actual prerequisites. Completing every earlier chapter is not mandatory when you already know the required foundations.
- Attack chapters use isolated, authorized labs and the repository's attack-first learning sequence.
- See the [Chapter Organization Guide](../../docs/CHAPTER_ORGANIZATION.md) for chapter and prerequisite rules.

## Roadmap

### Foundations

1. [Radio Frequency Fundamentals](./foundations/radio-frequency-fundamentals/README.md) - Frequency, channels, modulation, signal strength, and interference.
2. [IEEE 802.11 Fundamentals](./foundations/ieee-802-11-fundamentals/README.md) - Wi-Fi frames, association, roaming, and network operation.
3. [Wi-Fi Authentication & Encryption](./foundations/wifi-authentication-and-encryption/README.md) - WPA2/WPA3 concepts, key establishment, and protected management frames.
4. [Wireless Adapters & Capture](./foundations/wireless-adapters-and-capture/README.md) - Monitor mode concepts, capture setup, and lab limitations.
5. [Bluetooth & BLE Fundamentals](./foundations/bluetooth-and-ble-fundamentals/README.md) - Pairing, GATT, services, characteristics, and device trust.

### Attacks

1. [Rogue Access Points](./attacks/rogue-access-points/README.md) - Understand unauthorized AP risks and detection in a controlled lab.
2. [Evil Twin Attacks](./attacks/evil-twin-attacks/README.md) - Study deceptive access points, client trust, and prevention.
3. [Wireless Deauthentication](./attacks/wireless-deauthentication/README.md) - Understand management-frame abuse and modern mitigations.

### Analysis And Defense

1. [Wireless Traffic Analysis](./analysis-and-defense/wireless-traffic-analysis/README.md) - Inspect management/control/data frames and identify anomalies.
2. [Wireless Network Hardening](./analysis-and-defense/wireless-network-hardening/README.md) - Secure authentication, segmentation, device onboarding, and monitoring.

## Learning dependencies

The order is guidance, not a strict prerequisite chain. Each chapter will state must-know prerequisites, concepts taught there, related foundations, and useful next steps.

## Safety

All offensive exercises must stay within owned systems, purpose-built vulnerable environments, or explicitly authorized scopes. Every lab must define boundaries, setup, expected observations, cleanup, and defensive outcomes.
