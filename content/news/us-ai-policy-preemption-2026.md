---
title: "The US Moves to Preempt State AI Laws in 2026"
description: "Through the first half of 2026 the US federal government pushed to override the patchwork of state AI laws: Executive Order 14409, a National AI Legislative Framework, an FTC preemption statement, and DOJ intervention against Colorado's AI Act."
date: 2026-06-02
lastmod: 2027-01-01
last_updated: 2027-01-01
categories: [News]
tags: [ai-regulation, us-policy, preemption, ai-governance, executive-order, state-law]
related:
  - news/eu-ai-act-august-2026-obligations
  - guides/ai-regulatory-compliance-checklist
  - guides/ai-governance-implementation
---

While the EU AI Act moves toward its [2 August 2026 milestone](/news/eu-ai-act-august-2026-obligations/), the United States spent the first half of 2026 pushing in a different direction: toward one federal AI policy that would override state AI laws. A run of executive, agency, and litigation actions turned "federal preemption of a state patchwork" from a talking point into concrete moves. For anyone building AI in or for the US market, the rules you must follow, and who sets them, are actively being contested.

## What happened

The federal effort advanced on four tracks, all building on Executive Order 14365 of 11 December 2025, which created a Department of Justice AI Litigation Task Force.

- **Executive Order 14409** ("Promoting Advanced Artificial Intelligence Innovation and Security"), signed 2 June 2026, is the marquee action. It directs a Treasury-led AI cybersecurity information clearinghouse, a classified benchmarking process for "covered frontier models," and prioritised DOJ enforcement against criminal misuse of AI. It follows through on the July 2025 AI Action Plan.
- A **National AI Legislative Framework**, unveiled 20 March 2026, formally asks Congress to codify a uniform federal AI policy that preempts state laws. It is a framework, not enacted law.
- The **Federal Trade Commission** proposed a policy statement on 1 July 2026 arguing that, under Section 5 of the FTC Act, state laws requiring changes to "truthful outputs of AI models" are impliedly preempted where they conflict with a federal scheme. It was published as a proposal, open for comment until 31 July 2026. (**Update, 1 January 2027:** the comment period has closed, and the FTC's list of policy statements still shows only the proposed policy statement, dated 1 July 2026; no final statement is listed.)
- The **Department of Justice intervened in xAI v. Colorado** on 24 April 2026, arguing Colorado's AI Act (SB24-205) violates the Equal Protection Clause of the Fourteenth Amendment - by requiring companies to prevent unintentional disparate impact based on protected characteristics, and by exempting liability for discrimination framed as advancing "diversity." DOJ's own press release does not raise federal preemption as a legal theory in this intervention; it sits alongside the preemption push described above as part of the same executive-branch campaign, not as a preemption argument itself. It is the first concrete court action from the new task force.

States, meanwhile, kept legislating. Colorado repealed and rewrote its first-in-nation AI Act via **SB26-189** (signed 14 May 2026). The legislature lists the act's effective date as 14 May 2026 (Chapter 131); its summary says the developer duty to give deployers technical documentation starts on 1 January 2027. (**Correction, 1 January 2027:** this sentence said SB26-189 was "resetting the effective date to 1 January 2027". The legislature gives 14 May 2026, the day the governor signed it, as the effective date; 1 January 2027 is when the developer duty starts.) Texas's Responsible AI Governance Act took effect 1 January 2026, and California's SB 53 transparency duties for frontier developers are in force across the period.

**Update, 31 December 2026:** More state rules start on 1 January 2027. New York's RAISE Act, as amended by S8828 (signed 27 March 2026 as chapter 96), takes effect on that date. Frontier developers must report critical safety incidents to a new office in the Department of Financial Services within 72 hours, and the attorney general can seek civil penalties of up to $1 million for a first violation and $3 million for each later one against a large frontier developer (annual gross revenue above $500 million). California's CCPA regulations require a business that already uses automated decisionmaking technology (ADMT) for significant decisions to comply with the ADMT rules "no later than January 1, 2027" (section 7200(b)). Colorado's HB26-1263 (signed 29 May 2026) also applies from 1 January 2027: operators of conversational AI services must disclose that the service is AI and use "commercially reasonable methods or generally accepted methods" to estimate the age of a consumer who has or opens an account. See [AI rules at the turn of 2027](/news/ai-rules-january-2027/).

## Why it matters for builders

The practical question for any US AI deployment is which rules bind you, and that answer is now genuinely uncertain. The federal push wants one national standard; the states have live, differing obligations on transparency, incident reporting, and algorithmic-discrimination review. Until Congress passes a preemption statute or a court settles it, both layers apply.

Two things follow. First, do not assume the state laws will be swept away: they are in force now, and the preemption framework and FTC statement are proposals, not law. Second, track the litigation, because *xAI v. Colorado* and any ruling on the FTC statement could reshape the landscape quickly. This contrasts sharply with the EU, where the [AI Act](/news/eu-ai-act-august-2026-obligations/) sets one supranational baseline. Build your [governance](/guides/ai-governance-implementation/) to the strictest obligation that applies to you, and revisit it as these actions resolve.

## Update, October 2026: Executive Order 14434 renames "AI" inside the executive branch

On 29 September 2026 the President signed **Executive Order 14434, "Inaugurating the Era of Super Intelligence"** (Federal Register, Vol. 91, No. 190, 2 October 2026, page 63129). It changes vocabulary, not law. Section 1 sets the policy that "to the maximum extent permitted by law, the executive branch shall use the terms 'Super Intelligence' and 'SI' in place of 'Artificial Intelligence' and 'AI' and will not acknowledge the usage of 'Artificial Intelligence' and 'AI' in any applicable setting." Section 2 applies this to "official correspondence, public communications, websites, reports, policy documents, and other non-statutory documents", and adds that nothing in it "requires the alteration of previously issued regulations, Presidential actions, contracts, grants, or other historical documents."

What "SI" means is, for now, unchanged: Section 3 defines it as "the technologies and systems encompassed by the term 'artificial intelligence' as defined in section 9401(3) of title 15, United States Code", the existing statutory definition. Within 60 days the Assistant to the President for Science and Technology was to submit to the President proposed legislative language for a federal definition of "Super Intelligence", including whether it should "modify, expand upon, or otherwise supersede" the statutory definition of artificial intelligence. Arithmetic: 60 days from 29 September 2026 is 28 November 2026. (**Update, 1 January 2027:** that period has ended. The order sends the proposal to the President, not to the public, and no published proposal was found on whitehouse.gov or in the Federal Register.)

For builders and compliance teams the practical effect is on search and mapping, not obligations: federal guidance, procurement notices and agency reports may now say "SI" where they said "AI", while statutes, existing regulations and contracts keep the old term. Policy trackers and keyword alerts that look only for "AI" will miss new federal documents.

One related item is unverified. Anthropic wrote on 15 October 2026 that it "signed the White House Accord on Super Intelligence, in which companies pledged to partner with independent external auditors or evaluators". No White House text of that accord was found on whitehouse.gov for this update, so its terms and signatories are known only from Anthropic's description.

## Sources

- The White House, "Promoting Advanced Artificial Intelligence Innovation and Security" (EO 14409, 2 June 2026): https://www.whitehouse.gov/presidential-actions/2026/06/promoting-advanced-artificial-intelligence-innovation-and-security/
- The White House, "President Donald J. Trump Unveils National AI Legislative Framework" (20 March 2026): https://www.whitehouse.gov/releases/2026/03/president-donald-j-trump-unveils-national-ai-legislative-framework/
- FTC, "FTC Seeks Public Comment on Policy Statement Addressing AI Accuracy" (1 July 2026; comments due 31 July 2026; fetched 2027-01-01): https://www.ftc.gov/news-events/news/press-releases/2026/07/ftc-seeks-public-comment-policy-statement-addressing-ai-accuracy
- FTC, Legal Library, Policy Statements (fetched 2027-01-01): https://www.ftc.gov/legal-library/browse/policy-statements
- DOJ, "Justice Department Intervenes in xAI Lawsuit Challenging Colorado's Algorithmic Discrimination [Act]" (24 April 2026): https://www.justice.gov/opa/pr/justice-department-intervenes-xai-lawsuit-challenging-colorados-algorithmic-discrimination
- Colorado General Assembly, SB26-189 (signed 14 May 2026; fetched 2027-01-01): https://leg.colorado.gov/bills/sb26-189
- Colorado General Assembly, HB26-1263, "Conversational Artificial Intelligence Service Operator Requirements" (signed 29 May 2026; fetched 2026-12-31): https://leg.colorado.gov/bills/hb26-1263
- New York State Senate, S8828 bill status (signed 27 March 2026, chapter 96; fetched 2026-12-31): https://www.nysenate.gov/legislation/bills/2025/S8828
- New York State Senate, S8828 bill text (introduced 8 January 2026; fetched 2026-12-31): https://legislation.nysenate.gov/pdf/bills/2025/S8828
- California Privacy Protection Agency, "CCPA Updates, Cyber, Risk, ADMT, and Insurance Regulations", final regulations text (September 2025; fetched 2026-12-31): https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf
- The White House, EO 14365 (11 December 2025): https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/

- The White House, Executive Order 14434, "Inaugurating the Era of Super Intelligence" (29 September 2026): https://www.whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/
- Federal Register, Vol. 91, No. 190, 2 October 2026, Executive Order 14434 (PDF): https://www.whitehouse.gov/wp-content/uploads/2026/09/eo-14434.pdf
- Federal Register, FR Doc. 2026-20321, Executive Order 14434, full text, section 3(b) (fetched 2027-01-01): https://www.federalregister.gov/documents/full_text/text/2026/10/02/2026-20321.txt
- Anthropic, "Anthropic update on independent evaluators" (15 October 2026): https://www.anthropic.com/news/an-update-on-independent-evaluators

## Further reading

- [EU AI Act: what takes effect on 2 August 2026](/news/eu-ai-act-august-2026-obligations/): the contrasting single-baseline approach in Europe.
- [AI regulatory compliance checklist](/guides/ai-regulatory-compliance-checklist/): how to classify your systems and obligations.
- [AI rules at the turn of 2027](/news/ai-rules-january-2027/): the New York, California and Colorado rules that start on 1 January 2027.
- [AI governance implementation](/guides/ai-governance-implementation/): building the controls that satisfy the strictest applicable rule.
