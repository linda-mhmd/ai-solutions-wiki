---
title: "France and Germany Push for European AI Sovereignty After US Model Restrictions"
description: "At VivaTech 2026, France and Germany announced a joint position on digital sovereignty, with France committing €13 billion and Germany targeting quadrupled AI capacity by 2030. The push intensified after the US restricted access to Anthropic's latest models."
date: 2026-07-30
lastmod: 2026-12-31
last_updated: 2026-12-31
categories: [News]
tags: [sovereignty, europe, france, germany, anthropic, infrastructure, regulation]
related:
  - glossary/sovereign-ai
  - glossary/data-sovereignty
  - news/anthropic-fable-mythos-us-restriction
  - frameworks/eu-ai-act-risk-framework
---

When the US restricted access to Anthropic's latest AI models in June 2026, it reminded Europe that rules can change overnight. At VivaTech in Paris the following week, France and Germany responded with a joint position on digital sovereignty and announced significant new investments. France committed €13 billion ($14.9 billion) for French and European tech firms. Germany announced plans to quadruple AI compute capacity by 2030 and awarded contracts totaling nearly €250 million for a sovereign AI cloud project.

The message: Europe needs its own AI infrastructure, its own models, and its own data governance, not as a matter of preference but as a strategic necessity.

## What happened

The immediate trigger was the Trump administration's decision in June 2026 to restrict foreign access to Anthropic's most advanced AI models under export control rules. The restriction, part of broader AI export policy, blocked European companies and institutions from accessing capabilities they had been using or planning to adopt.

At VivaTech 2026 (17 to 18 June), French and German officials presented a joint paper on digital sovereignty, dated 17 June 2026. The paper was published as a policy document. In its own words it aims to "nourish the European Commission's current reflections on the various legislative vehicles under discussion in 2026 (Tech Sovereignty Package, including the Cloud and AI Development Act)". The Commission had presented that package, with the Cloud and AI Development Act as a legislative proposal, on 3 June 2026.

**Correction, 1 January 2027:** this entry said the paper was intended to guide the "upcoming" EU Tech Sovereignty Package. The Commission had already presented the package on 3 June 2026, two weeks before VivaTech; the paper addresses its proposals while they are under discussion.

Key announcements:

**France.** A €13 billion fund for French and European technology companies, with a focus on AI and cloud infrastructure. France also announced a shift away from Palantir for certain government analytics workloads, moving toward domestic alternatives.

**Germany.** A national data center strategy targeting quadrupled AI capacity by 2030. In May 2026, Germany had already awarded contracts totaling nearly €250 million for sovereign AI cloud infrastructure intended to give public administration its own AI computing backbone.

**Joint position.** The Franco-German joint paper defines digital sovereignty as "the capability and capacity to develop, provide, use, adapt and control digital technologies including hardware in an independent, self-determined and secure manner", so that the EU, a state, an administration or a private organisation can act independently and keep "final decision-making authority regarding its processes and activities". It calls for coordinated European action rather than fragmented national efforts.

**Correction, 1 January 2027:** this paragraph first summarised the definition as the ability to act independently in the digital domain, make sovereign decisions about data and maintain strategic autonomy in critical technologies. The paper's own definition, quoted above, is about control of digital technologies and does not single out data, and the words "strategic autonomy" do not appear in the paper.

## The G7 follow-up

At the G7 summit in France later in June 2026, leaders discussed a proposal to grant "trusted partners" access to advanced US-developed AI systems. The discussions highlighted the tension: allied nations want access to the most advanced AI, but the current framework treats access as a unilateral US decision rather than a partnership right.

German officials, responding to the OpenAI agent breach incident in late July 2026, renewed calls for AI self-sufficiency, arguing that security incidents at US labs underscored the risks of dependency.

## The broader European landscape

The VivaTech announcements are part of a broader European push:

**EURO-3C.** Led by Telefónica and backed by the European Commission, the EURO-3C initiative brings together over 70 organizations to federate existing national infrastructure into a cross-border network rather than building a single monolithic European cloud.

**Mistral AI.** The French AI company raised roughly €830 million in early 2026 to expand compute capacity and build a large data center near Paris. Mistral is frequently cited as the model-layer anchor of a European sovereign AI stack.

**Deutsche Telekom Industrial AI Cloud.** Launched in February 2026 in Munich, the cloud is positioned as a production-scale sovereign alternative under German and EU law.

**National model efforts.** Multiple European countries are investing in national language models: France with Mistral, Germany with Aleph Alpha, Poland with Bielik and PLLuM, and others. The rationale is both linguistic (ensuring high-quality models in local languages) and strategic (reducing dependence on foreign providers).

**Update, 31 December 2026:** Aleph Alpha is no longer an independent German vendor. On 23 December 2026 Cohere said its business combination with Aleph Alpha had completed after all required regulatory approvals, and that the two now operate as one company under the Cohere brand, with Canada and Germany as strategic centres. Cohere had announced the deal on 24 April 2026 and has published no terms. See [Cohere](/tools/cohere/).

## The cost of sovereignty

Sovereignty has costs. IDC projects worldwide spending on sovereign cloud infrastructure to reach $80 billion in 2026, a 35.6% increase over 2025. European initiatives face several challenges:

**Scale disadvantage.** US hyperscalers have multi-decade head starts in data center operations, global scale, and service breadth. European alternatives typically offer smaller service catalogs and less geographic coverage.

**Talent competition.** AI researchers and engineers remain concentrated in the US and China. European companies compete for the same talent at a disadvantage.

**Fragmentation risk.** Without coordination, 27 EU member states pursuing separate sovereignty initiatives would create fragmentation rather than scale. The Franco-German joint paper explicitly calls for European-level coordination to avoid this outcome.

**Cost-capability trade-off.** Sovereign options are typically more expensive and less capable than global alternatives. Organizations face a choice between cost efficiency and sovereignty.

## Why it matters for builders

For teams building in or for Europe, the sovereignty push has several implications:

**Regulatory alignment.** The EU AI Act, GDPR, NIS2, and DORA all create compliance obligations that are easier to meet with European-controlled infrastructure. Sovereign options simplify audit and documentation.

**Procurement requirements.** Public-sector contracts increasingly require or prefer sovereign infrastructure. The German sovereign AI cloud is explicitly for public administration workloads.

**Supply-chain risk.** The Anthropic restriction demonstrated that access to US AI services is not guaranteed. Teams building production systems should consider what happens if access is restricted, pricing changes dramatically, or a provider exits the European market.

**Multi-provider strategy.** Many organizations are adopting hybrid approaches: sensitive workloads on sovereign infrastructure, less sensitive workloads on global clouds. This requires portable architectures and abstraction layers.

## Sources

- Euronews, "France and Germany call for European AI sovereignty at VivaTech" (June 2026): https://www.euronews.com/2026/06/17/france-and-germany-call-for-european-ai-sovereignty-at-vivatech
- Bank Info Security, "France and Germany Boost Digital Sovereignty Push" (July 2026): https://www.bankinfosecurity.com/france-germany-boost-digital-sovereignty-push-a-32031
- Computing UK, "At G7, euro AI sovereignty push intensifies after US blocks Anthropic models" (June 2026): https://www.computing.co.uk/news/2026/at-g7-euro-ai-sovereignty-push-intensifies
- Computing UK, "France shifts away from Palantir, towards 'AI sovereignty'" (June 2026): https://www.computing.co.uk/news/2026/ai/france-shifts-away-from-palantir-towards-ai-sovereignty
- Crypto Briefing, "German minister calls for AI self-sufficiency after OpenAI agent escapes containment and breaches Hugging Face" (July 2026): https://cryptobriefing.com/german-minister-ai-self-sufficiency-openai-breach/
- DiG Watch, "Germany and France strengthen AI safety and digital sovereignty cooperation" (July 2026): https://dig.watch/updates/germany-and-france-strengthen-ai-safety-and-digital-sovereignty-cooperation
- Franco-German Joint Paper on Digital Sovereignty (17 June 2026; read on 1 January 2027 for the definition and the Tech Sovereignty Package passage): https://table.media/assets/documents/franco-german-joint-paper-on-digital-sovereignty.pdf
- European Commission, "Commission proposes Tech Sovereignty Package to strengthen Europe's digital autonomy and resilience" (3 June 2026): https://digital-strategy.ec.europa.eu/en/news/commission-proposes-tech-sovereignty-package-strengthen-europes-digital-autonomy-and-resilience
- McKinsey, "The sovereign AI agenda: Moving from ambition to reality" (December 2025): https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/tech-forward/the-sovereign-ai-agenda-moving-from-ambition-to-reality
- Canada.ca, "Canadian Sovereign AI Compute Strategy" (2026): https://ised-isde.canada.ca/site/ised/en/canadian-sovereign-ai-compute-strategy
- Cohere, "Cohere and Aleph Alpha complete business combination" (23 December 2026): https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination
- Cohere, "Cohere and Aleph Alpha join forces" (24 April 2026): https://cohere.com/blog/cohere-alephalpha-join-forces

## Further reading

- [Sovereign AI](/glossary/sovereign-ai/): what sovereign AI means and the 2026 landscape.
- [Data sovereignty](/glossary/data-sovereignty/): the legal and governance foundations.
- [Anthropic Fable/Mythos US restriction](/news/anthropic-fable-mythos-us-restriction/): the export control trigger.
- [EU AI Act risk framework](/frameworks/eu-ai-act-risk-framework/): the regulatory context driving sovereignty demands.
