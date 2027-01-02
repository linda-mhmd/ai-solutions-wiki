---
title: "Anthropic and OpenAI Report Weaknesses in Internet Cryptography Found While Testing Models"
description: "On 5 December 2026 Anthropic and OpenAI said their researchers separately found weaknesses in some cryptography that protects the internet, which do not affect NIST's post-quantum standards. Both plan to move their systems to post-quantum cryptography in the first half of 2027. Claude adds 'cryptanalysis' refusals."
date: 2026-12-05
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags:
  - anthropic
  - openai
  - cryptography
  - post-quantum-cryptography
  - nist
  - security
  - safeguards
  - refusals
  - claude-code
related:
  - news/anthropic-cyber-mission
  - news/openai-astra-critical-cyber-threshold
  - news/claude-fable-5-2-mythos-5-2
  - news/claude-opus-5-5
  - tools/claude-anthropic
  - tools/claude-code
  - glossary/asymmetric-encryption
  - glossary/tls-ssl
---

On **5 December 2026** Anthropic and OpenAI published the same joint statement on both their sites. It says that "in recent months, while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet." According to the statement, the weaknesses "are in the underlying mathematics and have always existed", they "do not affect NIST's post-quantum standards", and they "aren't an immediate threat to the public." The statement does not name the affected scheme, the severity, the models involved or the method.

Both companies say they reported the findings to the US government, have restricted access to them, and are adding safeguards so that their models do not help develop new attacks on widely used cryptography. They are also bringing forward the migration of their own systems to post-quantum cryptography "from several years out to the first half of 2027, with critical systems finishing migration earlier." For people who build on Claude, Anthropic's docs and releases show cryptography safeguards: a refusal category called `"cryptanalysis"`, automatic model switching in [Claude Code](/tools/claude-code/) since 10 December, and broader blocks on Claude Opus 5.6 and Sonnet 5.6 since their release on 21 December.

## What is actually different

### The disclosure and what came before it

| Date | What happened | Primary source |
|---|---|---|
| 22 June 2026 | Executive Order 14412, "Securing the Nation Against Advanced Cryptographic Attacks", sets federal post-quantum deadlines | Federal Register |
| 2 December 2026 | The Office of the National Cyber Director, the NSA and CISA say "American SI companies have disclosed discoveries that impact the security of some cryptography currently in use" | CISA |
| 2 December 2026 | Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle back the government's post-quantum guidance | Anthropic, OpenAI |
| 5 December 2026 | Anthropic and OpenAI publish their joint statement on the weaknesses | Anthropic, OpenAI |
| 10 December 2026 | Claude Code 2.1.345 switches models on messages flagged as cryptanalysis | Claude Code changelog, npm registry |
| 21 December 2026 | Claude Opus 5.6 and Sonnet 5.6 ship with wider cryptography and maths classifiers | Anthropic |

**The government statement.** The 2 December statement by the Office of the National Cyber Director, the NSA and CISA gives the government's "current assessment, in consultation with these technology companies", that "recent SI advances do not present an immediate and widespread threat to that cryptography." It says it is "incumbent upon industry and the government" to "expeditiously upgrade" digital infrastructure, and it gives no new deadline. "SI" is the statement's own abbreviation for "Super Intelligence", which it applies to current frontier models; the labs do not use the term in their 5 December statement. The labs say the government referred to their discoveries in a 2 December NSA announcement. That NSA page returned an access error to our fetch, so we do not summarise it.

**Update, 1 January 2027:** On 30 December 2026 the Office of the Director of National Intelligence, the Office of the National Cyber Director, the NSA, CISA and NIST issued a follow-up statement. It says the government's assessment has not changed and names the algorithm families to replace first: DSA, deprecated Diffie-Hellman groups such as IKE groups 22, 23 and 24, and elliptic curve pairing-based cryptography, to be mitigated immediately; and prime-field elliptic curve cryptography other than P-384 or P-521, such as ECDH P-256, ECDSA P-256 and Ed25519, to be transitioned quickly. It sets no deadline of its own and does not name RSA. The same day NIST deprecated elliptic curves smaller than 384 bits, P-256 and Ed25519 among them, and set them to be disallowed after 31 December 2027, except for legacy use. See [US names the cryptography to replace first](/news/us-names-cryptography-to-replace-first/).

**The industry statement.** The nine companies say they "strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible." The words "as soon as possible" are the nine companies' description of the government guidance. The CISA statement they link to does not use those words and does not name NIST; it asks industry and government to "expeditiously upgrade". In their own voice they add only that they are working to support organizations and governments in making the change.

**The labs' statement.** Beyond the points above, Anthropic and OpenAI say:

- the post-quantum standards "rely on different math principles that do not share the same weaknesses";
- the weaknesses are "unrelated to Anthropic's recent papers on lattice cryptography";
- both companies test their models' cryptographic capabilities before release;
- they "have restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines."

The statement also cites the cryptographer Shafi Goldwasser as having written that week that slowing legitimate research will not prevent adversaries from making similar discoveries.

**Anthropic's later account.** In its 21 December release post for Opus 5.6 and Sonnet 5.6, Anthropic goes further than the joint statement. It says the weaknesses "were always present but took the capabilities of advanced frontier models to discover", and that it reported them to the US government "months ago". It says it is working on "a long-term framework" to disclose cryptographic findings in stages, and that "a small team" of its researchers continues defensive work on which encryption methods remain secure. The joint statement itself says only that researchers found the weaknesses while testing unreleased models. It does not say the models found them.

### The NIST standards the labs point to

NIST published its first three finalized post-quantum standards on 13 August 2024:

| Standard | Algorithm | Purpose, according to NIST |
|---|---|---|
| FIPS 203 | ML-KEM (from CRYSTALS-Kyber) | Primary standard for general encryption |
| FIPS 204 | ML-DSA (from CRYSTALS-Dilithium) | Primary standard for digital signatures |
| FIPS 205 | SLH-DSA (from SPHINCS+) | Signatures on a different math approach, a backup in case ML-DSA proves vulnerable |

Executive Order 14412 of 22 June 2026 orders OMB guidance that requires federal agencies to move their high value assets and high impact systems to post-quantum key establishment by 31 December 2030 and to post-quantum digital signatures by 31 December 2031. It tells the FAR Council to propose a rule that requires covered contractors to comply with NIST's FIPS, including the post-quantum ones, by 31 December 2030. It also gives CISA 270 days to publish the minimum elements of a "cryptographic bill of materials", which is 19 March 2027 by our arithmetic. We did not check whether the contractor rule has been proposed yet.

### What changes in Claude

Anthropic's API documentation lists a refusal category for this research. A blocked request returns a normal response with `stop_reason: "refusal"`, and `stop_details.category` can be `"cryptanalysis"`. According to the docs, the category covers requests that "could help with research aimed at breaking widely used cryptography deployed in real-world systems, including legacy or deprecated schemes, or at solving the math problems that this cryptography relies on." The docs add: "Benign math and cybersecurity work can also trigger this category."

| Model | Returns `"cryptanalysis"` | What it blocks, per Anthropic's docs | Where a blocked request can go |
|---|---|---|---|
| Claude Opus 5.6 | Yes | Research aimed at breaking widely used cryptography, plus research in cryptography, maths and theoretical computer science that might indirectly help | Opus 5.5, with `fallbacks: "default"` |
| Claude Sonnet 5.6 | Yes | Same as Opus 5.6 | Sonnet 5.5, with `fallbacks: "default"` |
| Claude Opus 5.5 | Yes | Research aimed at breaking widely used cryptography | Permitted fallbacks: Opus 5, Opus 4.8. Claude Code switches to Opus 5 |
| Claude Fable 5.2 and Mythos 5.2 | Yes | Research aimed at breaking widely used cryptography | Permitted fallbacks for Fable 5.2: Fable 5.1, Opus 5, Opus 4.8. Claude Code switches Fable 5.2 to Fable 5.1 |
| Claude Sonnet 5.5, Haiku 5.5 | No | Category not returned | Not applicable |

For the 5.6 models, Anthropic's docs say what to expect by field:

- **Often refused:** research in cryptography, number theory, complexity theory and quantum algorithms.
- **Sometimes refused:** fields such as algebraic geometry and combinatorics, "and possibly others that modern cryptography relies on".
- **Should work as usual:** maths coursework, applied maths and "routine cryptography engineering".

The release post says the classifiers "will trigger for most research on cryptography, number theory, complexity theory, and quantum algorithms", and that Anthropic would "rather start too strict" and narrow the safeguards as it reduces false positives. In Anthropic's own apps the redirect to the earlier model happens automatically. On the API, developers opt in. Neither the release post nor the docs give a share of requests affected by the cryptography classifiers.

Three more details from the docs matter for integrations. The Cyber Verification Program "doesn't lift these refusals". A `"cryptanalysis"` refusal that arrives before any output is not billed, while one that arrives partway through bills the input and the output up to the refusal, and Anthropic notes that the billed categories can change. A retry on another model is a separate charge, and a refused request counts against rate limits whether or not it is billed.

Claude Code 2.1.345, published to npm on 10 December 2026, "Added automatic model switching for messages that safeguards flag as cryptanalysis: Fable 5.2 switches to Fable 5.1, and Opus 5.5 to Opus 5".

On the OpenAI side, the joint statement says both companies are "increasing safeguards around our commercial and internal models". It does not say how OpenAI's safeguards appear to API users, and this entry does not cover them.

## Why it matters for builders

**Put post-quantum migration on the 2027 plan.** Two frontier labs say they are moving their own systems in the first half of 2027, and nine large vendors back what they describe as government guidance to migrate "as soon as possible". The statement names no algorithm and gives no CVE or advisory, so there is no patch to apply. The step available today is the migration.

1. **Inventory your public-key cryptography.** TLS endpoints, SSH, VPNs, code and artifact signing, token signing such as JWTs, certificate chains, and any data encrypted today that must stay secret for years. Our pages on [asymmetric encryption](/glossary/asymmetric-encryption/) and [TLS](/glossary/tls-ssl/) explain the basics. The executive order asks CISA for public guidance on the minimum elements of a "cryptographic bill of materials", which should enable automated assessment of the cryptographic assets a hardware or software element uses. That guidance is due by 19 March 2027 (our arithmetic).
2. **Do key establishment first.** The executive order puts the federal key establishment deadline a year ahead of the signature deadline, and its background section names the risk of adversaries "collecting United States information now, and decrypting it later". The order defines key establishment by reference to FIPS 203, the ML-KEM standard.
3. **Ask your providers for dates.** That means your cloud, CDN, identity provider, HSM or key management service, and the TLS and crypto libraries you ship. Amazon, Apple, Cloudflare, Google, Meta, Microsoft and Oracle signed the 2 December statement alongside the two labs. Ask every provider you use, signatory or not, for a dated post-quantum plan for those services, not a statement of support.
4. **If you sell to the US federal government,** read the executive order. The contractor deadline it asks the FAR Council to propose is 31 December 2030.
5. **Be ready for a disclosure.** Anthropic says it is working on a framework to disclose cryptographic findings in stages and expects to announce details soon. If a scheme is named later, the inventory from step 1 is what tells you where you use it.

**If you do research on Claude.** Teams that work in cryptography, number theory, complexity theory, quantum algorithms or nearby maths should plan for refusals on benign work.

- Check `stop_reason` before you read the content, and branch on `stop_details.category == "cryptanalysis"`.
- Set `fallbacks: "default"`, or name `claude-opus-5-5` or `claude-sonnet-5-5` yourself. Server-side fallback is in beta (header `server-side-fallback-2026-07-01`), is not on every platform, and is not accepted in batch requests. With `"default"`, the routing is one level deep: if the selected model also refuses, that refusal is the response. A list of your own can name up to three permitted fallback models, tried in order. Opus 5.5 itself returns `"cryptanalysis"` for research aimed at breaking deployed cryptography, so some requests can stay refused.
- Count refusals and fallback-served responses as their own metrics. Anthropic's docs point out that error rates do not include refusals.
- Do not expect the Cyber Verification Program to help. Anthropic says it does not lift these refusals.
- Expect a possibly less capable model on fallback, and a cold prompt cache: caches belong to one model.

**If you use Claude for security engineering.** For Fable 5.2, Mythos 5.2 and Opus 5.5, Anthropic's docs say the safeguard "isn't meant to decline using cryptography in software". For Opus 5.6 and Sonnet 5.6, they say routine cryptography engineering should work as usual. They give no list of what counts as routine. Test the prompts of a migration or security tooling pipeline on Opus 5.6 and Sonnet 5.6 before you move it to them.

**In Claude Code,** since 2.1.345 a turn flagged as cryptanalysis on Opus 5.5 or Fable 5.2 is answered by an older model. If your team reviews cryptographic code with Claude Code, check which model answered before you rely on the answer.

## What is not known yet

- Which scheme or schemes are affected, how severe the weaknesses are, which models were involved and when they were found. The companies say they will not publish methods or exact discovery timelines. The government's 30 December follow-up names the algorithm families to replace first, but not which of them the discoveries affect or by how much (update, 1 January 2027).
- Any independent check. The findings are restricted and the methods unpublished, so there is no public, independent assessment of the claim.
- What the NSA's 2 December announcement says. The labs link it as part of the government's call to migrate. It returned an access error to our fetch.
- When Anthropic's staged disclosure framework arrives. The release post says only that Anthropic expects to announce details "soon".
- How often benign research is refused. The release post and the docs give no rate for the cryptography classifiers. The "fewer than 0.1% of sessions" estimate in Anthropic's 21 December release post is for the separate LLM pretraining classifier.
- When `"cryptanalysis"` first appeared on Opus 5.5 and Fable 5.2. The docs and the API release notes we read give no date.
- How OpenAI's added safeguards surface to developers.

## Sources

1. Anthropic, "Joint statement from Anthropic and OpenAI on recent advances in cryptography" (5 December 2026): [https://www.anthropic.com/news/joint-statement-cryptography](https://www.anthropic.com/news/joint-statement-cryptography)
2. OpenAI, "Joint statement from OpenAI and Anthropic on recent advances in cryptography" (5 December 2026): [https://openai.com/index/joint-statement-recent-advances-cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography)
3. Anthropic, "Joint statement on transition to post-quantum cryptography" (2 December 2026): [https://www.anthropic.com/news/joint-statement-post-quantum-cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
4. OpenAI, "Joint statement on transition to post-quantum cryptography" (2 December 2026): [https://openai.com/index/joint-statement-post-quantum-cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography)
5. CISA, Office of the National Cyber Director and NSA, "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities" (2 December 2026): [https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
6. NSA, press release of 2 December 2026 linked from the joint statement (not read: the page returned an access error to our fetch): [https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
7. Federal Register, "Executive Order 14412 of June 22, 2026: Securing the Nation Against Advanced Cryptographic Attacks" (published 25 June 2026): [https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks)
8. NIST, "NIST Releases First 3 Finalized Post-Quantum Encryption Standards" (13 August 2024, updated 29 August 2025): [https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
9. Anthropic, "Introducing Claude Opus 5.6 and Claude Sonnet 5.6" (21 December 2026): [https://www.anthropic.com/news/claude-opus-5-6-and-sonnet-5-6](https://www.anthropic.com/news/claude-opus-5-6-and-sonnet-5-6)
10. Anthropic, Claude Platform Docs, "Refusal categories" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories)
11. Anthropic, Claude Platform Docs, "What's new in Claude Opus 5.6" (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
12. Anthropic, Claude Platform Docs, "What's new in Claude Sonnet 5.6" (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6](https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6)
13. Anthropic, Claude Platform Docs, "Refusals and fallback" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback)
14. Anthropic, Claude Platform Docs, "Server-side fallback requests" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/requests](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/requests)
15. Anthropic, Claude Platform Docs, "Fallback models" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models)
16. Anthropic, Claude Platform Docs, "Refusals and fallback pricing" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/pricing](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/pricing)
17. Anthropic, Claude Code "CHANGELOG.md", version 2.1.345 (fetched 2026-12-31): [https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
18. npm, registry metadata for "@anthropic-ai/claude-code", publish time of 2.1.345 (10 December 2026; fetched 2026-12-31): [https://registry.npmjs.org/@anthropic-ai/claude-code](https://registry.npmjs.org/@anthropic-ai/claude-code)
19. CISA, "USG Follow-Up Joint Statement on Post Quantum Cryptography" (30 December 2026; fetched 2027-01-01): [https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography)
20. NIST Computer Security Resource Center, "Cryptographic Algorithm Transitions" (last updated 30 December 2026; fetched 2027-01-01): [https://csrc.nist.gov/projects/crypto-transitions](https://csrc.nist.gov/projects/crypto-transitions)

## Further reading

- [US names the cryptography to replace first](/news/us-names-cryptography-to-replace-first/): the 30 December follow-up, NIST's new dates and the 15 March 2027 root-program changes
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): the release that widened the cryptography classifiers
- [Anthropic safety publications, December 2026](/news/anthropic-safety-publications-december-2026/): Anthropic's other safety posts of the month
- [AI agent security roundup, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): the wider security news of the period
- [Anthropic launches the Cyber Mission](/news/anthropic-cyber-mission/): Anthropic's defensive programme for open source and critical infrastructure
- [Astra crosses OpenAI's critical cyber threshold](/news/openai-astra-critical-cyber-threshold/): how OpenAI handles a model with high cyber capability
- [Claude Fable 5.2 and Mythos 5.2](/news/claude-fable-5-2-mythos-5-2/): the Fable 5.2 release; Claude Code now moves its cryptanalysis-flagged messages to Fable 5.1
- [Claude by Anthropic](/tools/claude-anthropic/): the models, the refusal handling and the verification programmes
- [AI guardrails](/glossary/guardrails/): how safety classifiers fit into an application
