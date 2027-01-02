---
title: "Getty loses UK appeal, Google to pay $1 billion over Gemini for children, acquihire HSR policy"
description: "UK Court of Appeal dismisses Getty's appeal against Stability AI (10 December 2026). FTC says Google will pay $1 billion over Gemini on by default for under-13s (16 December). FTC and DOJ say license-and-hire deals can need HSR filings. Plus the Third Circuit's ROSS fair-use ruling."
date: 2026-12-17
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [ai-copyright, litigation, legal, regulation, fair-use, stability-ai, google, gemini, ftc, coppa, children, privacy, antitrust, hsr-act]
related:
  - news/ai-copyright-litigation-2026
  - news/openai-nyt-fair-use-government-brief
  - news/doe-v-github-ninth-circuit
  - news/ai-privacy-regulation-2026
  - news/us-ai-policy-preemption-2026
  - guides/ai-regulatory-compliance-checklist
  - tools/stable-diffusion
  - tools/google-gemini
---

Three actions in December 2026 matter for teams that train, ship or buy AI. On 10 December the Court of Appeal of England and Wales dismissed Getty Images' appeal against Stability AI. It held that the secondary infringement provisions Getty relied on, sections 22 and 23 of the Copyright, Designs and Patents Act 1988, cover only tangible objects, and that model weights holding no copy of a work are not an "infringing copy". On 16 December the US Federal Trade Commission announced that Google will pay $1 billion to settle charges that it turned its Gemini chatbot on by default for children under 13. On 17 December the FTC and the Department of Justice said that "reverse acquihires", deals that license a firm's technology and hire its key staff, are acquisitions of assets that must be notified under the Hart-Scott-Rodino (HSR) Act when they meet the statutory thresholds.

This entry also records a ruling the wiki missed. On 29 September 2026 the US Court of Appeals for the Third Circuit held in Thomson Reuters v. ROSS Intelligence that using Westlaw headnotes to train a competing, non-generative legal search tool was not fair use. The [copyright litigation page](/news/ai-copyright-litigation-2026/) left it out when it was last verified on 25 October 2026 and now carries a short update.

## What is actually different

### 1. Getty Images v Stability AI: the UK appeal fails

The judgment is *Getty Images (US) Inc & Ors v Stability AI Limited* [2026] EWCA Civ 1599 (Case No CA-2026-000007), handed down on 10 December 2026 after a hearing on 11 and 12 November. Lord Justice Arnold gave the lead judgment. Lord Justice Meade and Lord Justice Moylan agreed (paras 183 and 184).

The appeal was narrow. According to the judgment, Getty abandoned its primary copyright and database right claims at first instance (para 11). Among other things, it accepted there was no evidence that training took place in the UK. What was left on appeal was secondary infringement, the claim that importing and distributing Stable Diffusion in the UK infringed UK copyright. Getty also accepted that "the Model does not contain any copy of the whole or any substantial part of any of the Copyright Works" (para 2), and the court notes that memorisation of the works was not alleged.

| Issue | High Court (Joanna Smith J, November 2025) | Court of Appeal (10 December 2026) |
|---|---|---|
| Can an "article" in sections 22 and 23 of the Copyright, Designs and Patents Act 1988 be intangible, such as a download? | Yes | No. The court holds, "in respectful disagreement with the judge", that "article" means a tangible object (para 110). Downloads of the model weights are not tangible, so the claim cannot succeed. |
| Are the model weights an "infringing copy"? | No | Agrees with the judge: an article is an infringing copy only if it "consists of or contains a copy of the whole or a substantial part of the copyright work" (para 167). |
| Did Stability distribute the weights in the UK? | Yes | "The judge was wrong to find that Stability had distributed the Model Weights in the UK" (para 181). The court gives no concluded view on the model licensing programme (para 180) and says this "makes no difference to the result". |

Paragraph 110 says that because the downloads are not tangible objects, Getty's secondary infringement claim "cannot succeed". The court went on to decide the other two issues as well. The High Court's finding of trade mark infringement "to a very limited and historic extent" was not part of this appeal (paras 13 and 15).

### 2. FTC v. Google: $1 billion over Gemini for children under 13

The FTC's release of 16 December 2026 says Google "will pay a record $1 billion" and calls it "the largest amount ever obtained for a violation of the Children's Online Privacy Protection Rule" (COPPA Rule). These are the FTC's allegations, as stated in the release:

- Google turned its Gemini chatbot and the "Gemini-powered chatbot features" it integrated into Google Search on by default for children under 13, "without adequately notifying parents and schools and obtaining their consent".
- In April 2025 Google updated the COPPA notice it gives parents, but the FTC says it included only "a few oblique references" to Gemini and "generative AI", "buried behind 'show more' buttons".
- In May 2025 Google "pushed out the same version of its Gemini chatbot that it deployed to teens".
- "Its Gemini-powered Search AI mode cannot be disabled by parents or schools."
- Under the FTC Act, Google deceived parents about their control over Gemini and did not disclose that Gemini was not tailored for children.

The release does not say whether Google admits or denies the allegations.

The proposed order, as the FTC summarises it, would require Google to:

| Requirement | What the FTC release says |
|---|---|
| Payment | $1 billion penalty |
| Search for under-13s | A version of Search without "SI-powered chatbot modes" |
| Data | Delete any personal information collected from any child through Gemini, unless a parent consented to keeping it or a school manages deletion |
| Choice | A control that lets parents and schools give children "Google Search Web mode", with no higher price or other retaliation for choosing it |
| Parental control | An on and off control for Gemini |
| Compliance | A programme to make conversational "SI" services comply with the COPPA Rule, and a ban on misrepresenting how far they are designed for children or what parental controls cover |

The release writes "SI", which it spells out as "super intelligence", where it describes the chatbot features. For the background to that wording, see the wiki's [US preemption entry](/news/us-ai-policy-preemption-2026/) on Executive Order 14434; this entry did not re-check the order's text.

Status: the Commission voted 2-0 to let staff file the complaint and a stipulated order in the US District Court for the Northern District of California. The FTC notes that stipulated orders "have the force of law when approved and signed by the District Court judge." On 31 December 2026 the FTC case page (matter 2423011) still listed the case as pending, with only the complaint and the "Stipulated Order for Permanent Injunction, Civil Penalty Judgment, and Other Relief" dated 16 December. It showed no signed order.

### 3. Reverse acquihires: license-and-hire deals can need an HSR filing

On 17 December 2026 the FTC and DOJ issued a "Joint Policy Statement ... on the Reportability of Reverse Acquihire Transactions". The agencies say they "will ordinarily consider" a deal an acquisition of "assets" under the HSR Act if it has both of these features:

- **Technology transfer.** Rights in patents, trademarks, copyrights, trade secrets or other know-how pass to the acquirer by licence, assignment or otherwise, "regardless of whether the parties characterize any license as exclusive or non-exclusive". A release, waiver or covenant not to sue can have the same effect.
- **Talent transfer.** Key employees who know the technology move to the acquirer. The statement lists as key employees the founders, officers, employees who own 5 percent or more of the target, or "a majority of the technical employees working on the transferred technology".

Other points in the statement:

- The deal is judged "holistically by examining the cumulative effect of all the related agreements."
- Value is the higher of fair market value and acquisition price, and parties "should carefully account for 'all consideration'". When key employees who move across own part of the target, the agencies will ordinarily include payments for giving up their stake, up-front payments, and other consideration such as stock awards or incentives "in excess of the usual and customary payments to employees of like skill and experience". Parties should also consider the acquirer's valuation of the assets and the target's valuation before and after the deal.
- The statement does not address a non-exclusive licence without a talent transfer, or hiring without a technology transfer. For deals with both elements, it supersedes any inconsistent past guidance from FTC staff.
- It applies to all industries, not only technology. If a reportable deal is not notified, the agencies may ask a court to block it, order a filing, or award monetary penalties.
- The statement does not bind the agencies or the public (footnote 11). It does not use the words "artificial intelligence".

The FTC's release adds that the HSR Act requires 30 days' notice before a qualifying deal closes, and that the agencies "have granted early termination for over 1,100 mergers since January 2025." It describes, without naming it, a "large technology firm" that licensed "the technology of a company working on super intelligence" and hired many of its key employees without filing. FTC staff "recommended filing an enforcement action to enjoin the transaction", and the parties "ultimately elected to submit HSR Act filings". FTC Chairman Andrew N. Ferguson said the goal is "to clear up uncertainty about when reverse acquihires trigger reporting obligations." Neither document gives the dollar thresholds or a Commission vote.

### 4. Thomson Reuters v. ROSS: no fair use for a competing, non-generative tool

The Third Circuit opinion in *Thomson Reuters Enterprise Centre GmbH v. ROSS Intelligence Inc.*, No. 25-2153, was argued on 11 June 2026 and filed on 29 September 2026. Judge Montgomery-Reeves wrote it for a panel with Judges Restrepo and Bove. It is an interlocutory appeal from the District of Delaware, where Circuit Judge Stephanos Bibas sat by designation. The certified questions were whether the West headnotes and the Key Number System are original, and whether ROSS's use was fair. ROSS never argued the Key Number System point, so the court did not decide it.

The facts, as the opinion records them: ROSS built a search engine that answered plain-language legal questions with passages from about ten million judicial opinions. "ROSS's AI was not a generative AI, meaning it would not create any new expression." To train it, a contractor wrote about 25,000 memos using Westlaw headnotes to frame the questions. The appeal covers 2,243 of those headnotes.

| Fair-use factor | The court's finding |
|---|---|
| 1. Purpose and character | Against fair use. The use was commercial and "minimally transformative, at best", because ROSS and Westlaw share the same purpose. ROSS could have used the public opinions; "Unlike necessity, ease is not a justification for copying." |
| 2. Nature of the work | Slightly in favour of fair use |
| 3. Amount used | Against fair use |
| 4. Market effect | Against fair use. ROSS built a competing platform in Westlaw's own market. The court also found that "the market for licensing headnotes as text to train AI is rapidly developing", and that ROSS "usurped Thomson Reuters's opportunity to enter that derivative market". |

Footnote 7 separates this case from generative models. It cites the DOJ's statement of interest in In re OpenAI (S.D.N.Y., 1 September 2026) and says: "Unlike the AI models in Bartz and In re: OpenAI, ROSS's AI platform cannot generate original expression." It adds that ROSS trained its AI "for the purpose of creating a commercial substitute for Westlaw." The court held the headnotes copyrightable and the use not fair, and affirmed partial summary judgment for Thomson Reuters.

## Why it matters for builders

**Distributing a model in the UK.** Under this judgment, making model weights available for download in the UK is not secondary infringement under sections 22 and 23, because a download is not an "article". The infringing-copy holding rests on Getty's concession that the model holds no copy of its works. The court did not decide a case where a model has memorised works. Keep evidence that your model does not reproduce its training data, such as memorisation and regurgitation tests on the model you ship. This is UK law only. For the US cases, see [AI copyright litigation in 2026](/news/ai-copyright-litigation-2026/).

**Training a retrieval or ranking model on a competitor's content.** The Third Circuit held, on these facts, that using a rival's editorial work to train a tool built to replace that rival was not fair use. It also found a "rapidly developing" market for licensing headnotes as AI training data. Teams building search, classification or RAG products should license editorial content (headnotes, summaries, annotations), or build their training data from the public underlying material. The court tied its reasoning to a non-generative tool that substitutes for the original. For generative models the question is still open; see [the DOJ brief in the OpenAI case](/news/openai-nyt-fair-use-government-brief/).

**AI features in products that children or schools use.** The FTC case is about a default. If your product can reach users under 13 or schools:

- Do not switch a generative feature on by default without a COPPA notice and verifiable parental consent for that change.
- Do not put the material change behind "show more" text.
- Give parents and schools an off switch, also for AI that sits inside another feature such as search.
- Keep a way to delete children's chat data.

See [AI solutions for education](/solutions/education/) and the [regulatory compliance checklist](/guides/ai-regulatory-compliance-checklist/).

**Selling a startup through a license-and-hire deal.** If a deal moves both technology rights and key people, the agencies say they will ordinarily treat it as an asset acquisition. Calling the licence non-exclusive does not change that. Count all consideration against the HSR thresholds. For key employees who own part of the target and move across, that includes stock and incentive payments above the usual pay for the role. Plan for the 30-day waiting period in the deal timeline, and ask for early termination if the deal raises no competition issue.

## What is not known yet

- **Getty.** This entry found no statement on whether Getty will ask the UK Supreme Court for permission to appeal. The Court of Appeal judgment's cover page cites the High Court decision as [2025] EWHC 2862 (Ch), but paragraph 12 cites [2025] EWHC 2863 (Ch). The High Court judgment itself, on The National Archives' Find Case Law, carries the neutral citation [2025] EWHC 2863 (Ch), case IL-2023-000007, and Find Case Law has no judgment at [2025] EWHC 2862 (Ch). Cite the High Court decision as [2025] EWHC 2863 (Ch). Getty's separate US case against Stability AI is not covered here.
- **Google.** The court had not signed the order as far as the FTC case page shows on 31 December 2026. On 1 January 2027 the FTC's site answered our requests with an error page, even for its home page, so this was not rechecked. The civil action number is not on the FTC page. This entry did not read the complaint or the order in full, and did not check Google's own statement.
- **Reverse acquihires.** The deal the FTC describes is not named. No Commission vote or effective date is published in the release or the statement.
- **ROSS.** The appeal was interlocutory: the court affirmed a partial summary judgment, and this entry did not check the District of Delaware docket for what comes next. A denial of rehearing on 2 December 2026 has been reported, but this entry could not confirm it on a primary source, so treat it as unconfirmed. Courts outside the Third Circuit are not bound by the ruling.

## Sources

1. Court of Appeal of England and Wales, via The National Archives Find Case Law, "Getty Images (US) Inc & Ors v Stability AI Limited [2026] EWCA Civ 1599" (10 December 2026; fetched 2026-12-31, cover page and paragraph 12 read again 2027-01-01): [https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599](https://caselaw.nationalarchives.gov.uk/ewca/civ/2026/1599)
2. Federal Trade Commission, "FTC Will Require Google to Pay Record $1 Billion to Settle Charges it Violated Children's Privacy Law by Turning its Gemini Service on by Default for Children" (16 December 2026; fetched 2026-12-31): [https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law](https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law)
3. Federal Trade Commission, "Google Gemini" case page, matter 2423011 (last updated 16 December 2026; fetched 2026-12-31): [https://www.ftc.gov/legal-library/browse/cases-proceedings/2423011-google-gemini](https://www.ftc.gov/legal-library/browse/cases-proceedings/2423011-google-gemini)
4. Federal Trade Commission, "FTC, DOJ Issue Antitrust Policy Statement on 'Reverse Acquihires'" (17 December 2026; fetched 2026-12-31): [https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-doj-issue-antitrust-policy-statement-reverse-acquihires](https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-doj-issue-antitrust-policy-statement-reverse-acquihires)
5. Federal Trade Commission and US Department of Justice, "Joint Policy Statement of the Federal Trade Commission and the Department of Justice on the Reportability of Reverse Acquihire Transactions" (17 December 2026, the date on its FTC Legal Library page; the PDF itself is undated; fetched 2026-12-31): [https://www.ftc.gov/system/files/ftc_gov/pdf/joint-ftc-doj-reverse-acquihire-statement.pdf](https://www.ftc.gov/system/files/ftc_gov/pdf/joint-ftc-doj-reverse-acquihire-statement.pdf)
6. US Court of Appeals for the Third Circuit, "Thomson Reuters Enterprise Centre GmbH v. ROSS Intelligence Inc., No. 25-2153, Opinion of the Court" (filed 29 September 2026; fetched 2026-12-31): [https://www2.ca3.uscourts.gov/opinarch/252153p.pdf](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)
7. High Court of England and Wales, via The National Archives Find Case Law, "Getty Images (US) Inc & Ors v Stability AI Limited [2025] EWHC 2863 (Ch)", case IL-2023-000007 (fetched 2027-01-01): [https://caselaw.nationalarchives.gov.uk/ewhc/ch/2025/2863](https://caselaw.nationalarchives.gov.uk/ewhc/ch/2025/2863)

## Further reading

- [AI copyright litigation broadens in 2026](/news/ai-copyright-litigation-2026/): the other live copyright cases, including the High Court Getty ruling.
- [DOJ backs OpenAI's fair-use defense against the New York Times](/news/openai-nyt-fair-use-government-brief/): the brief the Third Circuit distinguished.
- [Ninth Circuit upholds dismissal of DMCA claims in Doe v. GitHub](/news/doe-v-github-ninth-circuit/): an appellate ruling on AI code tools, September 2026.
- [The US moves to preempt state AI laws in 2026](/news/us-ai-policy-preemption-2026/): Executive Order 14434 and the "SI" wording.
- [AI privacy in 2026](/news/ai-privacy-regulation-2026/): the wider privacy picture.
- [AI rules from January 2027](/news/ai-rules-january-2027/): what takes effect next.
- [AI regulatory compliance checklist](/guides/ai-regulatory-compliance-checklist/): provenance, records and consent.
- [AI solutions for education](/solutions/education/): building for schools and children.
- [Stable Diffusion](/tools/stable-diffusion/) and [Google Gemini](/tools/google-gemini/): the products at issue.
