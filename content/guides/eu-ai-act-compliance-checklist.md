---
title: "EU AI Act Compliance Checklist for Enterprises"
description: "A practical EU AI Act compliance checklist: classify your AI systems, identify obligations, and implement the required documentation and controls. Covers the risk tiers, key deadlines, and what high-risk AI systems must do to comply."
date: 2026-06-22
categories: [Guides]
tags: ["eu-ai-act", "compliance", "ai-governance", "regulation", "risk-classification", "enterprise-ai", "gdpr", "austria", "europe"]
related:
  - frameworks/eu-ai-act-risk-framework
  - frameworks/iso-42001
  - glossary/ai-safety
  - glossary/responsible-ai
  - guides/ai-data-strategy
  - comparisons/eu-vs-us-ai-regulation
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-09-26
---

<figure class="bz-figure">
  <img src="/img/enterprise-dark/executives-city-view-notext.png" alt="Three executives silhouetted against a night city skyline through floor-to-ceiling windows: the governance conversation happening at the top before the regulation deadline arrives." loading="lazy">
  <figcaption>The EU AI Act does not regulate technology. It regulates the decisions companies make when deploying AI in contexts that affect people.</figcaption>
</figure>

The EU AI Act (Regulation 2024/1689) became law on 1 August 2024. It is the world's first comprehensive legal framework for artificial intelligence. If your company operates in the EU, sells products or services to EU users, or processes data about EU residents using AI, the Act applies to you.

This guide covers the practical steps to reach compliance: inventorying your AI systems, classifying them by risk tier, identifying the specific obligations each tier triggers, and building the documentation and controls the Act requires. It is not legal advice. Engage qualified legal counsel for your specific situation.

## The compliance process

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Inventory</span>
    <span class="bz-flow-step-desc">List every AI system in use or development, including third-party APIs and low-code integrations.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Classify</span>
    <span class="bz-flow-step-desc">Assign a risk tier to each system: unacceptable, high, limited, or minimal.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Identify obligations</span>
    <span class="bz-flow-step-desc">Determine what documentation, controls, and assessments each risk tier legally requires.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Gap analysis</span>
    <span class="bz-flow-step-desc">Compare current documentation and controls against the obligations. Identify what is missing.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 5</span>
    <span class="bz-flow-step-name">Remediate</span>
    <span class="bz-flow-step-desc">Implement the required controls, write the missing documentation, test for bias and robustness.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 6</span>
    <span class="bz-flow-step-name">Document and audit</span>
    <span class="bz-flow-step-desc">Maintain records, register high-risk systems, and prepare for conformity assessment.</span>
  </div>
</div>

## The four risk tiers

The Act classifies AI systems into four tiers. Your obligations depend entirely on which tier your system falls into.

### Unacceptable risk: prohibited systems

These practices are prohibited in the EU. The only exceptions are the narrow ones written into Article 5 itself, the main ones noted in the list below, and no compliance programme makes a prohibited practice lawful. Deploying them after the February 2025 prohibition date (2 December 2026 for the two bans the Digital Omnibus added) exposes you to the Act's highest fine tier (up to €35 million or 7% of global annual turnover), not a routine compliance gap.

Prohibited systems include:
- Social scoring: evaluating or classifying people over time on the basis of their social behaviour or personal characteristics, where the score leads to detrimental treatment in unrelated contexts or treatment that is unjustified or disproportionate (Article 5(1)(c)). The ban is not limited to public authorities; it applies to any provider or deployer
- Real-time remote biometric identification in publicly accessible spaces, used by law enforcement, except where strictly necessary for one of three objectives in Article 5(1)(h): the targeted search for specific victims of abduction, trafficking or sexual exploitation and for missing persons; preventing a specific, substantial and imminent threat to the life or physical safety of people, or a genuine and present or foreseeable threat of a terrorist attack; or locating or identifying a person suspected of a criminal offence listed in Annex II that carries a maximum custodial sentence of at least four years
- AI that manipulates behaviour through subliminal techniques that bypass conscious awareness
- AI that exploits vulnerabilities of specific groups (children, people with disabilities) to distort behaviour
- Emotion recognition systems in workplace and educational settings, except where the system is intended for medical or safety reasons (Article 5(1)(f))
- Biometric categorisation systems that infer sensitive characteristics such as race, political opinion, or sexual orientation
- AI systems that generate non-consensual sexually explicit or intimate content of identifiable people, including nudification apps, or child sexual abuse material (Article 5(1)(ba) and (bb), added by the Digital Omnibus, Regulation (EU) 2026/1744). These bans have applied since **2 December 2026**. A provider whose system is not built for this purpose is caught where such output is a "reasonably foreseeable and reproducible outcome" and the system does not have "reasonable and adequate technical safety measures and other safeguards to reliably prevent" it (new Article 5(1a)). The Commission's draft guidelines on the two bans are open for feedback until 8 January 2027.

**Correction, 1 January 2027:** This section said these systems were "banned in the EU with no exceptions", described the social scoring ban as covering only "governments or public authorities", and gave the biometric identification exceptions as "missing children and imminent terrorist threats". Article 5 of Regulation (EU) 2024/1689 contains the narrow exceptions listed above, and its social scoring ban is not limited to public bodies.

If any system in your inventory matches these categories, the only compliant action is to decommission it.

### High risk: regulated systems

High-risk systems remain legal but face substantial obligations. This tier covers AI systems that affect people's safety, rights, or access to essential services. Most enterprise AI compliance work sits in this tier.

The Act defines high-risk systems across eight domains:

| Domain | Examples |
|---|---|
| **HR and employment** | CV screening, performance ranking, promotion or dismissal decisions |
| **Credit and financial services** | Credit scoring, insurance risk assessment, loan eligibility |
| **Healthcare** | Medical diagnosis, treatment recommendation, surgical robotics |
| **Education** | Exam scoring, student assessment, access to educational institutions |
| **Critical infrastructure** | AI managing electricity grids, water systems, transport networks |
| **Law enforcement** | Predictive policing, evidence analysis, criminal risk assessment |
| **Border control and migration** | Document verification, asylum assessment, border crossing AI |
| **Justice and democracy** | AI assisting courts, AI influencing elections |

If your AI system makes or materially influences decisions in any of these domains, treat it as high-risk until a qualified assessment concludes otherwise.

### Limited risk: transparency obligations

Limited-risk systems face transparency obligations under Article 50: tell users they are interacting with AI, and label AI-generated content. These duties have been enforceable since **2 August 2026**. Providers of generative systems placed on the market before that date had until 2 December 2026 to comply with the Article 50(2) marking duty (new Article 111(4)); that period has ended. Examples:

- Chatbots and virtual assistants: users must know they are not talking to a human
- AI-generated content presented as real: deepfakes and synthetic media must be labelled, with machine-readable marking as well as a visible label
- Emotion recognition systems used outside prohibited contexts: users must be informed

The required disclosure is explicit. A small footer note or buried terms-of-service reference does not satisfy the obligation.

### Minimal risk: no specific obligations

Most consumer AI falls into this tier. Spam filters, AI in video games, recommendation engines for playlists, and similar systems face no EU AI Act obligations. You can still apply voluntary codes of conduct, and the Act encourages this.

## High-risk system obligations

The following obligations apply to every AI system classified as high-risk. Each maps to a specific article in the regulation.

### Technical documentation (Article 11)

Before deployment, you must create and maintain documentation that covers:

- The system's purpose and intended use context
- The design and architecture of the model
- Training, validation, and testing data sources and processes
- Performance metrics on the relevant benchmarks
- Known limitations and foreseeable misuse scenarios
- Post-market monitoring plan

Documentation must be updated whenever the system is materially modified. A one-time document written at launch and never updated does not satisfy this requirement.

### Data governance (Article 10)

Training, validation, and testing data must meet specific quality requirements:

- Data must be relevant, representative, and free from errors to the extent possible
- Bias testing against protected characteristics is mandatory, not optional
- Data lineage must be documented: where the data came from, how it was processed, what transformations were applied
- Sensitive data may only be used for bias detection under strict conditions

This requirement has direct overlap with GDPR obligations. Run data protection impact assessments (DPIAs) for AI systems that process personal data.

### Transparency and instructions for use (Article 13)

High-risk systems must be deployed with instructions that tell operators and users:

- What the system does and what decisions it influences
- The level of accuracy and any known performance gaps across demographic groups
- What human oversight the system requires
- How to interpret outputs correctly
- What the system cannot do

Instructions must be in language that the intended operator or user can understand. Technical documentation written for data scientists does not satisfy the obligation for a system operated by HR managers.

### Human oversight (Article 14)

Every high-risk system must be designed so that humans can:

- Monitor the system's operation in real time
- Understand the system's outputs well enough to detect anomalies
- Override, interrupt, or shut down the system
- Refuse to act on the system's output when it appears incorrect

The override mechanism must be implemented in the system design, not just described in a policy document. An HR manager who cannot actually reject a CV-screening system's output does not constitute meaningful human oversight.

### Accuracy, robustness, and cybersecurity (Article 15)

High-risk systems must achieve and maintain an appropriate level of:

- **Accuracy**: defined performance targets, benchmarked and documented before deployment
- **Robustness**: stable performance under variation in inputs, including edge cases and adversarial conditions
- **Cybersecurity**: resistance to attempts to manipulate the system's outputs through poisoned inputs or model extraction attacks

Testing must be ongoing. Initial deployment tests do not satisfy the requirement for systems that continue learning or that face evolving input distributions in production.

### Conformity assessment

Before deploying a high-risk system, you must complete a conformity assessment. For most high-risk systems, this is a self-assessment against the requirements above. For certain specific categories (biometric identification, critical infrastructure, law enforcement), third-party assessment by a notified body is required.

Complete the self-assessment and retain the records. You will need them for EU database registration and for any regulatory inquiry.

### EU AI database registration

High-risk AI systems must be registered in the EU AI Office's public database before deployment. The database is operated by the European AI Office. Registration requires the basic information from your technical documentation: provider identity, system name, intended purpose, risk classification, and conformity assessment status.

## Practical compliance checklist

Work through this checklist for each AI system in your inventory.

**Inventory and classification**

- [ ] List every AI system in use or in development, including third-party APIs that make or influence decisions
- [ ] For each system, document its purpose, data inputs, outputs, and affected user groups
- [ ] Classify each system against the four risk tiers using the Act's Annex III categories
- [ ] Flag any system that may meet the prohibited categories for immediate legal review

**For each high-risk system**

- [ ] Assign a named responsible person (the "provider" or "deployer" in the Act's language)
- [ ] Create technical documentation covering design, training data, performance metrics, and known limitations
- [ ] Document data lineage for all training, validation, and testing data
- [ ] Test training data for bias against protected characteristics (age, gender, race, disability, etc.)
- [ ] Benchmark accuracy and robustness against defined performance targets
- [ ] Implement a human override mechanism that operators can actually use
- [ ] Draft user-facing transparency notices explaining what the system does and its limitations
- [ ] Set up a quality management system that meets Article 17. Since October 2026 the harmonised standard **EN 18286:2026** (CEN and CENELEC, referenced through Implementing Decision (EU) 2026/2274) gives a presumption of conformity with the Article 17 requirements it covers; ISO/IEC 42001 alone does not
- [ ] Complete a conformity assessment and retain the records
- [ ] Register the system in the EU AI database before deployment

**For limited-risk systems**

- [ ] Add explicit AI disclosure to all chatbot, virtual assistant, and deepfake interfaces
- [ ] Verify the disclosure is visible at the point of first interaction, not buried in terms of service

**Ongoing obligations**

- [ ] Establish a post-market monitoring process to detect performance drift and adverse incidents
- [ ] Define and test your incident reporting process: serious incidents affecting health, safety, or fundamental rights must be reported to the national supervisory authority within 15 days
- [ ] Map EU AI Act obligations to existing GDPR data governance controls to avoid duplicating work
- [ ] Review and update technical documentation whenever a high-risk system is materially changed
- [ ] Schedule annual AI literacy training for staff involved in AI development, operation, and oversight

## Key deadlines

The Act introduces obligations in stages. Missing a deadline is not a minor procedural issue: fines for non-compliance reach €35 million or 7% of global annual turnover, whichever is higher, for the most serious violations.

| Date | Obligation |
|---|---|
| **1 August 2024** | Act enters into force |
| **2 February 2025** | Prohibited AI systems banned; AI literacy obligation (Article 4) applies |
| **2 August 2025** | GPAI model obligations apply (transparency, copyright compliance, systemic risk controls) |
| **27 July 2026** | Digital Omnibus (Regulation (EU) 2026/1744) enters into force, deferring the high-risk deadlines and replacing Article 4: providers and deployers must now "take measures to support the development of AI literacy" of their staff, and the duty "does not require providers or deployers to guarantee any specific level of AI literacy of any individual" |
| **2 August 2026** | Article 50 transparency obligations enforceable; AI Office gains GPAI enforcement powers |
| **2 December 2026** | Bans on AI systems that generate non-consensual intimate content or CSAM apply (Article 5(1)(ba) and (bb)); Article 50(2) marking applies to generative systems placed on the market before 2 August 2026 |
| **2 December 2027** | Annex III (stand-alone) high-risk AI system obligations apply (originally 2 August 2026) |
| **2 August 2028** | High-risk AI in products regulated under Annex I sectoral law comes into scope (originally 2 August 2027) |

For most enterprises the next hard deadline is **2 December 2027**, when the Annex III high-risk obligations apply after the Digital Omnibus moved them from 2 August 2026. The Omnibus also amended some of the requirements. Among others, it amended the data governance rules in Article 10 and moved the processing of special categories of personal data for bias detection into a new Article 4a. It extended the simplified technical documentation that SMEs already had under Article 11(1) to small mid-caps, extended the simplified quality management system in Article 63(1) from microenterprises to all SMEs, and now names SMEs and small mid-caps in the Article 17(2) rule that quality management must be proportionate to the provider's size. Check your programme against the amended text. (**Correction, 1 January 2027:** this paragraph said "The requirements themselves did not change, only the date.") That gives you until then to complete technical documentation, conformity assessments, and EU database registration for every high-risk system in your portfolio, and the timeline is tighter than it looks once you account for legal review, technical remediation, and procurement processes for third-party systems. Transparency obligations for chatbots and generated content are already enforceable. See [EU AI Act enforcement begins](/news/eu-ai-act-enforcement-begins-2026/) for what changed.

## GPAI models and LLM providers

General Purpose AI (GPAI) models, the foundation models and large language models that power most enterprise AI, face a separate set of obligations that have applied since 2 August 2025 and have been enforceable by the AI Office since 2 August 2026.

**If you use a commercial LLM API** (such as those from Anthropic, OpenAI, or Google), the GPAI model obligations fall primarily on the API provider. Your obligation is to use the model in a way consistent with its intended purpose and the provider's documentation.

**If you fine-tune a foundation model** on your own data and deploy it internally or to customers, you become the GPAI provider for that fine-tuned model. The fine-tuning obligation applies even if the base model came from a third party.

**Systemic risk threshold**: models trained with more than 10^25 floating point operations (FLOPs) face additional obligations, including adversarial testing, incident reporting to the European AI Office, and cybersecurity measures. GPT-4-scale models (2023) were estimated to exceed this threshold, and current frontier models from the major providers do as well. If you are training at this scale, engage the European AI Office proactively.

All GPAI providers must:

- Maintain technical documentation of the model's design, training data, and capabilities
- Comply with EU copyright law regarding training data
- Publish a summary of the training data used (sufficient for copyright compliance verification)
- Put in place policies to comply with EU copyright law

## What Austria-based companies need to know

As of 1 January 2027, Austria has not yet designated its general market surveillance authority under the AI Act; the Datenschutzbehörde (DSB) states on its own site that this is still open ("Es ist noch nicht fixiert, wer dies in Österreich sein wird"). Until then, the **RTR KI-Servicestelle** is the national contact and information point for AI Act questions ([RTR KI-Servicestelle FAQ](https://www.rtr.at/rtr/service/ki-servicestelle/faq/FAQ.de.html)). The DSB covers the GDPR side of any AI system that processes personal data, and under Article 74(8) of the AI Act it is already the market surveillance authority for high-risk AI used in law enforcement, border control, justice and democratic processes ([DSB: KI & Datenschutz](https://dsb.gv.at/kuenstlichebrintelligenz/kuenstliche-intelligenz-datenschutz)).

**GDPR and AI Act overlap**: any AI system that processes personal data faces obligations under both regulations simultaneously. In practice, this means:

- GDPR lawful basis requirements apply to the personal data your AI system uses
- DPIAs already required under GDPR for high-risk processing also support AI Act technical documentation
- Data subject rights (access, erasure, objection to automated decisions under GDPR Article 22) apply to AI-driven decisions about individuals

**Austrian public sector AI**: AI systems used in administrative decisions by Austrian public authorities face stricter rules than their private-sector equivalents. If your company provides AI to Austrian public authorities, the procurement process must include conformity documentation, and the authority must complete its own deployer obligations under the Act.

**Language requirements**: documentation and transparency notices for Austrian users must be available in German. This includes the instructions for use for high-risk systems deployed to Austrian operators.

## Where ISO 42001 helps

ISO/IEC 42001:2023 is the international standard for AI management systems. It defines how organisations should govern AI across its full lifecycle: development, deployment, monitoring, and retirement.

The standard maps directly to many EU AI Act requirements:

| EU AI Act requirement | ISO 42001 clause |
|---|---|
| Technical documentation | 8.4 (AI system documentation) |
| Data governance | 8.3 (Data for AI systems) |
| Risk management | 6.1 (Actions to address risks) |
| Human oversight | 8.6 (Responsible use) |
| Post-market monitoring | 9.1 (Monitoring, measurement, analysis) |
| Incident reporting | 10.1 (Nonconformity and corrective action) |

Achieving ISO 42001 certification does not automatically satisfy EU AI Act conformity assessment, and it carries no presumption of conformity. The first standard that does, for the quality management system duty in Article 17, is **EN 18286:2026**, which the Commission describes as "the only AI QMS standard with a presumption of conformity" and as designed to be layered on top of ISO/IEC 42001, ISO 9001 or ISO 13485 "rather than replace them" (Commission item of 19 October 2026). The Official Journal date was not confirmed for this update. However, a certified management system provides auditable evidence of the governance processes the Act requires. Regulators and notified bodies view ISO 42001 certification favourably when evaluating conformity assessment submissions.

If your organisation is beginning its AI governance programme, implementing ISO 42001 first is a practical approach. The management system you build will contain most of the documentation the EU AI Act requires.

## Further reading

- [First harmonised standard supporting the AI Act published in the Official Journal (European Commission, 19 October 2026)](https://digital-strategy.ec.europa.eu/en/library/first-harmonised-standard-supporting-ai-act-published-official-journal): EN 18286:2026 and the Article 17 presumption of conformity

- [EU AI Act full text (EUR-Lex)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689): the official regulation text, including Annexes I to XIII which define prohibited and high-risk system categories
- [European AI Office](https://digital-strategy.ec.europa.eu/en/policies/european-ai-office): the central EU body overseeing GPAI models and coordinating national supervisory authorities
- [EU AI Act compliance guidance (AI Office)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai): official guidance documents, technical standards references, and the GPAI Code of Practice
- [Austrian Datenschutzbehörde (DSB)](https://www.dsb.gv.at/): Austria's data protection authority, and the AI Act market surveillance authority for high-risk AI in law enforcement, border control, justice and democratic processes; publishes guidance in German and English
- [RTR KI-Servicestelle](https://www.rtr.at/rtr/service/ki-servicestelle/): Austria's contact and information point for the AI Act while the general market surveillance authority is still to be designated
- [EU AI Act risk classification tool (AI Office)](https://artificialintelligenceact.eu/assessment/eu-ai-act-compliance-checker/): interactive tool for classifying your AI systems against the Act's categories
- [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html): the AI management system standard; purchase required, but the scope and structure are publicly available
- [EU AI Act and GDPR interaction (EDPB)](https://www.edpb.europa.eu/): the European Data Protection Board publishes guidance on the intersection of GDPR and AI Act obligations
- [Regulation (EU) 2026/1744 (Digital Omnibus on AI), EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng): the amending regulation that deferred the high-risk deadlines, replaced Article 4 on AI literacy, amended Articles 10, 11(1), 17(2) and 63(1), added the Article 5(1)(ba) and (bb) bans and set the Article 111(4) transition (fetched 2027-01-01)
- [Regulation (EU) 2024/1689 (the AI Act) as published in the Official Journal, EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng): Article 5(1)(c), (f) and (h), the social scoring, emotion recognition and biometric identification bans and their exceptions, and the original Articles 11(1), 17(2) and 63(1) (fetched 2027-01-01)
- [Datenschutzbehörde, "KI & Datenschutz"](https://dsb.gv.at/kuenstlichebrintelligenz/kuenstliche-intelligenz-datenschutz): the DSB's statement that Austria's market surveillance authority is not yet fixed (fetched 2027-01-01)
- [European Commission, "EU ban on AI 'nudification' apps starts to apply" (2 December 2026, fetched 2027-01-01)](https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply): the two new bans and their fines
- [European Commission, consultation on the draft guidelines on prohibited practices for AI systems generating non-consensual intimate material and CSAM (2 December 2026, open until 8 January 2027, fetched 2027-01-01)](https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate)
- [European Commission, "Commission starts enforcing AI Act rules and new transparency requirements" (31 July 2026)](https://ec.europa.eu/commission/presscorner/detail/en/ip_26_1714)
- [EU AI Act: frameworks overview](/frameworks/eu-ai-act-risk-framework/): the wiki's deep-dive into the regulation's structure, definitions, and governance model
