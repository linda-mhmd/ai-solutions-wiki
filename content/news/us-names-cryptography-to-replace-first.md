---
title: "US names the cryptography to replace first; NIST deprecates P-256 and Ed25519 now"
description: "On 30 December 2026 five US agencies named DSA, old Diffie-Hellman groups, pairing-based and most elliptic-curve cryptography as the first to replace. NIST deprecated P-256 and Ed25519 the same day and disallows them after 2027. Chrome, Edge, Firefox and Apple distrust P-256 CA keys from 15 March 2027."
date: 2026-12-30
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2027-01-01
categories: [News]
tags: [cryptography, post-quantum-cryptography, nist, nsa, cisa, p-256, ed25519, ecdsa, tls, pki, certificates, web-pki, security]
related:
  - news/ai-found-cryptography-weaknesses
  - glossary/asymmetric-encryption
  - glossary/digital-signatures-and-certificates
  - glossary/tls-ssl
  - news/emudhra-intermediate-ca-key-compromise
  - guides/agent-identity-and-authorization
  - guides/secrets-management-ai
---

On **30 December 2026** the Office of the Director of National Intelligence, the Office of the National Cyber Director, the NSA, CISA and NIST issued a follow-up to their 2 December statement on cryptography. The [2 December statement](/news/ai-found-cryptography-weaknesses/) said that frontier AI companies had disclosed discoveries affecting some cryptography in use, and named no algorithm. The follow-up names four algorithm families to migrate first and splits them into two levels of urgency. The same day NIST published a revised transition schedule: elliptic curves smaller than 384 bits, P-256 and Ed25519 among them, are deprecated now and disallowed after 31 December 2027.

The browsers and Apple had already set their own date. From **15 March 2027**, Chrome, Microsoft Edge, Firefox and Apple plan to stop trusting publicly trusted certificate chains that contain a CA certificate with a P-256 key.

## What is actually different

### The statement names algorithms, but no dates

CISA's copy of the statement says the government's assessment has not changed since 2 December, and asks for an accelerated migration to post-quantum cryptography "with an increased sense of urgency". It lists four families to prioritise:

| Family | Examples given in the statement | Urgency |
|---|---|---|
| DSA (Digital Signature Algorithm) | | Mitigate immediately |
| Deprecated Diffie-Hellman groups | IKE groups 22, 23 and 24 | Mitigate immediately |
| Elliptic curve pairing-based cryptography | | Mitigate immediately |
| Prime-field elliptic curve cryptography other than P-384 or P-521 | ECDH P-256, ECDSA P-256, Ed25519 | Transition quickly, following NSA, NIST and CISA guidance |

For the first three families the statement allows three kinds of immediate mitigation: approved cryptography, compensating controls, or added protective layers. On priority, it says high-value assets and related systems should come first, "assuming algorithms and exposure are the same." It lists further factors that prioritisation "should account for", without ranking them: how weak the algorithm is, the confidentiality risk to data that must stay secret for a long time, keys that underpin trust and authentication, exposure to attack (for example internet-facing against internal systems), and how long the transition will take.

It sets no deadline of its own. As an interim step, industry may move to algorithms that NIST's revised guidelines still approve. Owners of national security systems should move to CNSA 2.0, or to CNSA 1.0 until CNSA 2.0 implementations are feasible. The statement does not name RSA, and it does not say how much security the named algorithms have lost.

### NIST's schedule: P-256 and Ed25519 are deprecated today

NIST's Cryptographic Algorithm Transitions page (created 23 December, last updated 30 December 2026) says NIST is "accelerating the transition from quantum-vulnerable public-key algorithms" to ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205). Its statuses and dates supersede SP 800-131A and NIST IR 8547.

| When | What NIST says |
|---|---|
| Now (30 December 2026) | Elliptic curves smaller than 384 bits are deprecated, with P-256 and Ed25519 as the named examples. Finite-field Diffie-Hellman and MQV with FIPS 186-type parameters are disallowed |
| After 31 December 2027 | Elliptic curves smaller than 384 bits are disallowed, except legacy use: verifying signatures and recomputing keys for information already protected |
| After 31 December 2028 | RSA, and elliptic curves of P-384 and larger, are deprecated |
| After 31 December 2032 | Quantum-vulnerable public-key algorithms are planned to be generally disallowed |

The per-algorithm timelines on the same site fill in the detail. Signing with ECDSA P-224 or P-256, or with Ed25519, is deprecated through 2027 and disallowed from 2028, while verifying becomes legacy use. ECDH on P-224 and P-256 follows the same pattern for new key establishment. RSA with a modulus of 2048 bits or more, ECDSA and ECDH on P-384 and P-521, Ed448 and safe-prime finite-field groups of 2048 bits or more stay acceptable through 2028, are deprecated from 2029 and are disallowed from 2033. ML-DSA-65 and ML-KEM-768 are the recommended defaults.

Two details matter for real systems. First, NIST allows a disallowed scheme to remain one input to an approved hybrid key-establishment technique, such as one combined with ML-KEM, as long as another input comes from an approved scheme. Second, X25519 and secp256k1 do not appear on NIST's tables. NIST says an algorithm it does not list is not covered there and points to SP 800-131A. The joint statement's category, prime-field curves other than P-384 and P-521, is wider than its examples. X25519 and Ed25519 are built on the same curve, Curve25519 (RFC 7748 and RFC 8032), but neither document names X25519.

### The root programs moved first, to one date

The four programs announced their changes between 3 and 10 December. Chrome's and Mozilla's posts place the change in the move to post-quantum cryptography. Microsoft's post cites the NSA's 2 December advisory.

| Program | Announced | What changes on 15 March 2027 |
|---|---|---|
| Chrome | Chrome Security Team, 3 December 2026, updated 11 December | Chrome "intends to stop trusting" CA keys that use ECDSA P-256 in chains to a root in the Chrome Root Store, and shows a full-page warning. P-256 root or intermediate CAs in locally trusted private PKIs are not blocked |
| Microsoft Edge | Edge blog, 4 December 2026 | Edge plans to stop trusting ECDSA P-256 keys in CA certificates. The change also applies to apps that use WebView2 |
| Firefox | Mozilla, dev-security-policy, 10 December 2026 | Firefox stops trusting intermediate and root certificates with P-256 keys in publicly trusted chains. "The change does not affect leaf certificates that contain P-256 keys." Affected CAs file fortnightly progress reports in Bugzilla from 1 January 2027 |
| Apple | Apple Root Program Policy 2.1, effective 10 December 2026 | From 15 January 2027 a CA may not use a P-256 key to sign a subscriber certificate or precertificate. On 15 March 2027 Apple blocks all CA certificates in its program that have a P-256 key, "for every Trust Purpose" |

Chrome asks site operators to get certificates from a CA that does not use P-256, "ideally one that is CNSA 1.0 compliant", to move their own server keys off P-256, and to adopt the hybrid key agreement X25519MLKEM768. Edge gives the same advice. Both say they are working towards Merkle Tree Certificates for post-quantum authentication in early 2027.

Mozilla's post adds context on scale: most end-entity certificates on P-256 chains are valid for 90 days or less, but "millions" of longer-lived ones will still be valid on 15 March. Waiting for them to expire is not a fix.

## Why it matters for builders

**Check every CA certificate in your public TLS chains before 15 March.** Your own leaf key is not the trigger in Chrome, Edge or Firefox. A P-256 key anywhere in the CA part of the chain is. Apple's block covers every trust purpose in its program, not only TLS. If you use ACME with short-lived certificates, confirm which chain your CA serves you, and pick a chain without P-256 if your CA offers one.

**Inventory your signatures, not only your TLS.** JWTs and OAuth tokens signed with ES256 use ECDSA on P-256 (RFC 7518); EdDSA in JOSE uses Ed25519 (RFC 8037). If your agent identity tokens, webhook signatures, code or artifact signatures, or SSH keys use either, they are in the statement's "transition quickly" tier, and NIST disallows new signatures with them after 2027 for systems that follow its rules. Verifying old signatures stays allowed as legacy use.

**Fix the "mitigate immediately" items first.** DSA, IKE groups 22 to 24 in VPN configurations, and pairing-based schemes are the government's most urgent tier. Most application stacks do not use them. If yours does, the statement asks for mitigation now, with compensating controls where an upgrade cannot happen quickly.

**Use hybrid key agreement for data that must stay secret.** Both NIST's page and the browsers point to ML-KEM, alone or in a hybrid such as X25519MLKEM768. RSA-2048, P-384 and P-521 remain acceptable to NIST through 2028, so they are the interim choices while post-quantum signatures arrive.

**Ask your providers for their dates.** Model APIs, gateways, identity providers, CDNs and key management services terminate TLS and sign tokens for you. Their chains and signing algorithms decide whether your integrations keep working in March.

## What is not known yet

- How much security the named algorithms have lost. Neither the statement nor NIST publishes a figure.
- Whether X25519 is affected. Neither document names it, while both the browsers and NIST still build their hybrid recommendation on it.
- The discoveries themselves. As in December, the government names no company and publishes no attack.
- Whether trust stores outside these four programs, such as those in Android or Java, set the same date. We did not check them.
- What the NSA's own copy of the follow-up adds, if anything. The NSA press page refused our fetch, so this entry relies on CISA's and NIST's copies.

## Sources

1. CISA, "USG Follow-Up Joint Statement on Post Quantum Cryptography" (30 December 2026; read 2027-01-01): [https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography)
2. NIST Computer Security Resource Center, "Cryptographic Algorithm Transitions" (created 23 December 2026, last updated 30 December 2026; read 2027-01-01): [https://csrc.nist.gov/projects/crypto-transitions](https://csrc.nist.gov/projects/crypto-transitions)
3. NIST Computer Security Resource Center, "Transition Timelines" (last updated 30 December 2026; read 2027-01-01): [https://csrc.nist.gov/projects/crypto-transitions/timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines)
4. CISA, Office of the National Cyber Director and NSA, "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities" (2 December 2026; fetched 2027-01-01): [https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
5. Google, Chrome Security Team, "Keeping HTTPS Connections Safe in Chrome" (3 December 2026, updated 11 December 2026; read 2027-01-01): [https://blog.google/security/keeping-https-connections-safe-in-chrome/](https://blog.google/security/keeping-https-connections-safe-in-chrome/)
6. Microsoft Edge Blog, Kyle Pflug, "Post-quantum certificate changes coming to Microsoft Edge" (4 December 2026; read 2027-01-01): [https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)
7. Mozilla dev-security-policy, Ben Wilson, "Mozilla's PQ Transition and Intent to Distrust P-256 CA Certificates for TLS in Firefox on March 15, 2027" (10 December 2026; read 2027-01-01): [https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c](https://groups.google.com/a/mozilla.org/g/dev-security-policy/c/Hz2eddjL68c)
8. Apple, "Apple Root Program Policy", version 2.1, section 1.7.1 (effective 10 December 2026; read 2027-01-01): [https://github.com/apple/apple-root-program/blob/main/policy.md](https://github.com/apple/apple-root-program/blob/main/policy.md)
9. IETF, RFC 7518, "JSON Web Algorithms (JWA)", section 3.1 (May 2015): [https://www.rfc-editor.org/rfc/rfc7518](https://www.rfc-editor.org/rfc/rfc7518)
10. IETF, RFC 8037, "CFRG Elliptic Curve Diffie-Hellman (ECDH) and Signatures in JSON Object Signing and Encryption (JOSE)" (January 2017): [https://www.rfc-editor.org/rfc/rfc8037](https://www.rfc-editor.org/rfc/rfc8037)
11. IRTF, RFC 7748, "Elliptic Curves for Security" (January 2016) and RFC 8032, "Edwards-Curve Digital Signature Algorithm (EdDSA)" (January 2017): [https://www.rfc-editor.org/rfc/rfc7748](https://www.rfc-editor.org/rfc/rfc7748), [https://www.rfc-editor.org/rfc/rfc8032](https://www.rfc-editor.org/rfc/rfc8032)
12. NSA, "USG Follow-Up Joint Statement on Post Quantum Cryptography" (not read: the page returned 403 to our fetch on 2027-01-01): [https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/)

## Further reading

- [Anthropic and OpenAI report weaknesses in internet cryptography](/news/ai-found-cryptography-weaknesses/): the 2 and 5 December statements and Executive Order 14412
- [Asymmetric encryption](/glossary/asymmetric-encryption/): the public-key basics behind this change
- [Digital signatures and certificates](/glossary/digital-signatures-and-certificates/): how chains of trust work
- [TLS and SSL](/glossary/tls-ssl/): where key agreement and certificates meet
- [eMudhra intermediate CA key compromise](/news/emudhra-intermediate-ca-key-compromise/): how the root programs handled a broken CA key in October
- [Agent identity and authorization](/guides/agent-identity-and-authorization/): where token signing sits in an agent stack
- [Secrets management for AI](/guides/secrets-management-ai/): keys, rotation and inventory
