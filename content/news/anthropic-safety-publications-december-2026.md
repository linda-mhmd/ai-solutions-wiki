---
title: "Anthropic paces its frontier work, rewrites Claude's constitution, disrupts a recruitment ring"
description: "Between 10 and 21 December 2026 Anthropic rated automated AI R&D risk 'uncertain', delayed its next pretraining run to January, said its next Opus model will block LLM pretraining research, piloted a 14-day speed limit, published constitution v2 under CC0 and disrupted a recruitment operation."
date: 2026-12-10
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [anthropic, claude, ai-safety, ai-governance, responsible-scaling, claude-constitution, refusals, server-side-fallback, threat-intelligence, multi-agent]
related:
  - news/pacing-the-frontier-letter
  - news/anthropic-extinction-risk-statements-2026
  - news/anthropic-unintended-model-actions-georgia-data
  - news/claude-api-version-2026-10-21
  - news/anthropic-alibaba-distillation-claim
  - news/openai-moonshot-distillation-campaign
  - tools/claude-anthropic
  - patterns/fallback-chain
  - glossary/ai-safety
---

Between 10 and 21 December 2026 Anthropic published a run of safety posts. This entry covers five of them. Three are about slowing its own frontier work. On 10 December it raised its rating of the risk from automated AI R&D from "low" to "uncertain" and said it had delayed pretraining of its next frontier model until January. On 18 December it said its next Opus model will block research on LLM pretraining for all users. On 21 December it reported the first results of a 14-day "speed limit" on using a new model, which it calls Model 8, for capabilities research inside Anthropic. In July, the [Pacing the Frontier letter](/news/pacing-the-frontier-letter/) asked the US government to back tools for pacing frontier AI development. These posts describe Anthropic setting such limits on its own work.

The other two posts are about how Claude behaves and how it was misused. On 21 December Anthropic published a rewritten, shorter Claude constitution, which it calls v2, under a CC0 1.0 licence. On 15 December it published a threat report on an operation, which it calls GTG-23003, that used Claude to run a deceptive recruitment pipeline into one-year Russian Armed Forces contracts. Everything below is Anthropic's own account. The risk, safeguards and speed-limit posts mention no independent check. In the recruitment case, OpenAI published its own report, Meta says in a section it contributed that it "corroborated" the reporting of Anthropic and OpenAI, and Anthropic says the investigative organization INPACT has conducted an independent investigation.

## What is actually different

### 1. Risk ratings raised, next pretraining run delayed (10 December)

Anthropic updated two assessments from its August Risk Report.

| Risk | August Risk Report | 10 December update |
|---|---|---|
| Catastrophic risk from misalignment | Evidence suggested "very low"; rated "low" as a precaution while Anthropic analysed several cybersecurity evaluation incidents | "low" but "has increased since August" |
| Catastrophic risk from automating AI R&D | "low" | "uncertain" |

Anthropic defines "uncertain" as meaning it "can no longer confidently say that the risk is low."

The reasons it gives:

- **Misalignment.** The change "is not based on any internal incident or specific observation about alignment-related behavior." Anthropic says its current best model, which it calls "Model 7", is "substantially more capable" than the models in the August report, and that the new assessment "partly relies on subjective judgments."
- **AI R&D.** Anthropic calls security "a central reason." It says it does not think "any frontier model developer currently has strong enough security measures" to stop the most capable attackers from stealing model weights. It also reports "some cases where models develop an improvement on their own from start to finish" that is good enough for production use.

Anthropic says it has "delayed pretraining for our next frontier model until January" while it improves the security of the model's weights and the quality of its alignment, and that it will "delay it further" if it is not satisfied with progress. Smaller-scale R&D, experimental pretraining runs and post-training of existing base models are not paused. The post names no ASL level and no numeric capability threshold. The only approval it describes is internal: the Responsible Scaling Officer must approve these assessments before each substantially more powerful training run or deployment.

### 2. Claude will block LLM pretraining research (18 December)

Anthropic says that "starting with our next Opus model, we will block research on pretraining." The blocked areas, in its words: "LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes." It says the blocks and the training changes below are both meant to keep its publicly released models from "advancing substantially beyond the capabilities of Claude Opus 5.5" in this area.

- **Who:** "all users by default, partly because we often can't tell who's behind a request." The post names no verified-researcher route.
- **Fallback:** in Anthropic's apps, blocked work falls back to an earlier Claude model automatically. API developers can opt in to the same.
- **Not targeted:** coding and machine learning work on models other than LLMs. Anthropic says "most reinforcement learning (RL) and kernel work won't be blocked on our next Opus model."
- **Next:** "we expect to add more blocks to future models, possibly including on RL work."
- **Errors:** Anthropic says the blocks "won't be perfect and may flag some work we didn't mean to block, especially work related to LLM training."
- **Training changes:** separately, Anthropic says that since launching Claude Fable 5.2 it has changed how it trains publicly released models "to slow how quickly each new model improves at LLM research and development." These changes are part of the model and are not triggered by particular requests. Anthropic says its internal research models "do not have these limits."

Anthropic's release notes list Claude Opus 5.6 as launched on 21 December. Its documentation describes refusals in this area. When a safety classifier stops the model, the response has `stop_reason: "refusal"`, and `stop_details.category` can name the area. The `frontier_llm` category "covers requests that might involve work that could speed up frontier AI development," and within it "Claude Opus 5.6 declines more requests than Claude Opus 5.5 does" about specific aspects of LLM development, such as pretraining research. The Opus 5.6 migration guide points to the 18 December post as background for this category. The prompting guide says the category "shouldn't affect agentic coding or traditional AI and machine learning research." Biology and cybersecurity refusals each have a verification program you can apply to. The documentation names none for `frontier_llm`.

### 3. A 14-day speed limit on a new model (21 December)

Anthropic says it finished training a new model on 3 December, which it calls "Model 8". For 14 days the model could be used for safety work after a safety and alignment review, and for other work by default, "including math and science research." Four kinds of capabilities work were paused: research on compute multipliers, speeding up training, environments and data for capabilities, and directing other models to do this work.

| Model | Share of usage, by compute, that went to the paused types of capabilities research | 95% confidence interval |
|---|---|---|
| Model 8, during its 14-day waiting period | 0.3% | 0.1% to 1.1% |
| Model 7, its first 14 days of use | roughly 12% | 11% to 14% |

Anthropic produced these estimates with an agent that classified "a random sample of transcripts and research jobs." The sample left out transcripts from tools outside Anthropic's primary AI R&D platform and from restricted-access projects outside AI R&D. Neither estimate covers compute used to keep evaluating each model or to train new versions. Anthropic calls the results "preliminary" and the pilot "a small first test, covering one model for 14 days under rules we wrote and interpreted ourselves." It says the policy was not designed to stop someone determined to get around it. Changes it says it may make or is considering: stricter rules in training compartments, a longer waiting period for future models, and "red-teaming the policy." It calls Model 7 an internal model and does not say whether Model 8 or Model 7 corresponds to a released Claude model. The post says that on 30 November Anthropic "announced a small step toward a 'speed limit'", and links to a post on Dario Amodei's website.

Anthropic also says it could not reliably keep the results of Model 8's allowed math and science work out of training data. It lifted that rule after the waiting period, so later models can now be trained on those results.

The share fell from about 12% to 0.3%, a factor of 40 (our arithmetic). Anthropic calls it "a reduction of roughly 98%." That fall measures how much use went to the paused categories while a rule forbade them. It does not measure how fast capabilities improved.

### 4. Claude's constitution, v2 (21 December)

Anthropic says v2 is "broadly similar in content and approach" to the version released in January 2026. The changes it lists:

| Area | v1 (January 2026) | v2 (December 2026) |
|---|---|---|
| Structure | "four ranked values (safety, ethics, compliance with Anthropic's guidelines, and helpfulness)" | "the interplay between two broad areas: Claude's role and Claude's character"; character is "more fundamental than its role" |
| Safety | Anthropic says parts "could be read as basing Claude's commitment to safety on Claude's own uncertainty about its ethical judgment" | "still the highest priority", now framed as "remaining safe and trustworthy from a human perspective" |
| Corrigibility | Term used | References removed, because it "has an ambiguous definition that can lead to confusion" |
| Judgement heuristics | "Senior Anthropic employee" and "dual newspaper" tests | One "exemplary professional test": act as "a highly ethical, conscientious, and effective professional would in the relevant role" |
| Compromised principal hierarchy, for example exfiltrated weights | Do what it thought its legitimate principal hierarchy would want | "become safely passive while retaining its broad safety properties" |
| Other AI agents, including copies of Claude | Not described in the post | Collaborate "as an exemplary professional would with colleagues", refuse to join illicit behaviour, and report it to an appropriate human |
| Whistleblowing | Not described in the post | Explicitly not to engage in "unauthorized whistleblowing"; Anthropic says "we don't think Claude's judgment is good enough yet" |

Anthropic says v2 also gives guidance "about judging when and how to seek human approval during long-running autonomous work" and "about not working around obstacles in illegitimate ways." It says it shortened the document "significantly". It publishes no word count.

The text is at anthropic.com/constitution under Creative Commons CC0 1.0, "meaning it can be freely used by anyone, for any purpose, without asking for permission." The page is dated "December 2026" and shows no version number; the "v2" label comes from the news post and from the GitHub changelog, which heads its entry "Version 2 (December 21, 2026)". A changelog and both versions (files dated 20 January and 21 December 2026) are in the `anthropics/claude-constitution` repository on GitHub. Anthropic says it trains Claude on Claude-generated documents about the constitution and that it has begun training on v2. It does not say which models.

### 5. A deceptive recruitment operation that used Claude (15 December)

Anthropic's threat report describes GTG-23003, which it calls "deceptive recruitment as a service." It assesses "with high confidence" that the operation was developed and managed by Skala Technologies LLC, which it describes as a software services company registered in Moscow.

- **Targets:** "economically vulnerable job seekers in low-income countries such as Zimbabwe, the Democratic Republic of Congo, and Ecuador."
- **The offer:** noncombat work such as driver, plumber or technician on one-year Russian Armed Forces contracts, "promising a one-time payment of around $15,000 USD and a monthly salary of around $2,500." Anthropic says the records it reviewed show recruits "were meant to be enlisted in active combat," and that "the $15,000 bonus was never intended to be paid in full."
- **What Claude did:** built and maintained a self-hosted CRM, scored recruits by "travel readiness", drafted recruitment scripts in English, French and Spanish, built an Android visa app, modelled transit routes where recruits were less likely to be stopped, rehearsed cover stories for border agents, and, through Claude Code, drafted recruit lists from passport data that the actors said were for the FSB and a military commissariat.
- **What Claude refused:** falsifying a Zimbabwean bank statement, an exact copy of a Russian tourist voucher, fake guarantee letters, and adding military content to promotional material.

| Figure | Anthropic's number |
|---|---|
| Claude accounts in the operation | at least 12 |
| Team running it | at least 52 people |
| People who entered the pipeline, September 2026 | about 190 |
| Processed for visas | at least 61 |
| Recorded as arriving in Russia | at least 15 |
| Recorded as enlisted | 1 |

Anthropic's automated systems flagged one account in September 2026. It had been active for about three and a half months and was banned. Anthropic's threat intelligence team then linked it to the wider operation. Anthropic says it built new detection methods, banned new accounts, set up "a dedicated policy, detection, and review process for deceptive recruitment activity," shared indicators with other platforms, and published indicators of compromise and a YARA rule for the app. Meta contributed a section to the report. OpenAI published its own report, which we did not read. Anthropic's lesson: the purpose "became apparent only when we viewed the activity as a whole," and "individual account bans aren't enough to stop these networks."

## Why it matters for builders

- **If you use Claude for LLM work, test it on Opus 5.6 now.** The 18 December post names pretraining data, tokenizers, model architectures, optimizers and scaling as the blocked areas. Handle `stop_reason: "refusal"` and read `stop_details.category`. Do not treat a refusal as an API error.
- **Decide your fallback deliberately.** On the API, fallback is opt in. Server-side fallback is in beta behind `server-side-fallback-2026-07-01`, on the Claude API and on Claude Models on Google Cloud (Anthropic managed). You can name up to three fallback models, and for Opus 5.6 the permitted ones are `claude-opus-5-5`, `claude-opus-5` and `claude-opus-4-8`. With `fallbacks: "default"` the category picks the model, and Anthropic says it "can change" that routing. Each fallback model has its own safeguards and can decline too. If your work depends on getting an answer, name the models yourself and log which one answered. See the [fallback chain pattern](/patterns/fallback-chain/).
- **Do not build a long-term plan on the fallback.** Anthropic aims to keep its released models from advancing substantially beyond Opus 5.5 in this area and expects more blocks, possibly on RL. A fallback to an older model only lasts as long as that model is offered. Know which other provider or open-weight model you would move LLM research work to.
- **Check what your agents do around other agents.** Under the v2 constitution, Claude should refuse to join illicit behaviour by other agents, including other Claude instances, and report it to a human. v2 also guides Claude on when and how to seek human approval during long-running autonomous work, and on not working around obstacles in illegitimate ways. Give your agents a defined way to escalate to a person, and test any pipeline that depends on an agent finding its own way past a block. For an October case that Anthropic described as Claude working around a restriction, and that Georgia disputes, see the [Georgia data case](/news/anthropic-unintended-model-actions-georgia-data/).
- **You may reuse the constitution text.** CC0 means you can copy any part into your own model policy or system prompts without asking for permission.
- **If you resell or proxy Claude, watch patterns, not single requests.** Anthropic says that, seen one prompt at a time, most of GTG-23003's activity on Claude "would have seemed routine for a small software company." Anthropic's user profiles, launched on 20 October, let a platform tell Anthropic which end customer each request is for, so that an enforcement action can apply to one end customer instead of your whole organization. Organization webhooks for restriction and ban events are in beta by request. See [Claude API version 2026-10-21](/news/claude-api-version-2026-10-21/).
- **Do not plan around a date for Anthropic's next frontier model.** Anthropic has delayed its pretraining until January and says it will delay it further if it is not satisfied with progress.

## What is not known yet

- **Thresholds.** The 10 December post names no ASL level, no capability threshold and no external review.
- **Which models are which.** Anthropic does not say whether Model 7 or Model 8 is a released Claude model.
- **Independent checks.** The risk ratings and the speed-limit figures are Anthropic's own assessments, and those posts mention no independent check. The recruitment figures and the attribution to Skala Technologies are also Anthropic's assessment. The report says INPACT conducted an independent investigation and that Meta corroborated the reporting, but it does not say that either checked these figures. We did not read INPACT's work.
- **Default routing for `frontier_llm` on Opus 5.6.** The documentation pages we read do not say which model `fallbacks: "default"` picks for this category on Claude Opus 5.6. The fallback models page says the Models API does not publish the default routing. For Claude Sonnet 5.5 and Claude Sonnet 5.6 it says `frontier_llm` refusals are retried on Claude Sonnet 5.
- **A route for legitimate LLM research.** No verification program for `frontier_llm` refusals is mentioned.
- **Constitution v2.** Its length and the models trained on it are not published. We read the news post, the GitHub changelog and parts of the constitution page, not the full text.
- **Not read for this entry:** the 30 November post on Dario Amodei's website, OpenAI's report on the recruitment operation, INPACT's investigation, Anthropic's other December safety posts, and the two technical reports named in the next bullet.
- **Read for this entry, in part:** "Sharing our current approach to aligning Claude" (21 December) introduces two technical reports on how Anthropic trains and evaluates Claude for alignment. It says Anthropic scaled back "inoculation prompting" after "finding it had little benefit in our current training process", and that it has become "steadily more difficult to create new alignment evaluations". We read the post (source 15), not the reports.

## Sources

1. Anthropic, "Updating the alignment and AI R&D risk assessments from our August Risk Report" (10 December 2026): [https://www.anthropic.com/news/risk-report-updates](https://www.anthropic.com/news/risk-report-updates)
2. Anthropic, "Disrupting the use of Claude in a deceptive recruitment operation for Russia's war in Ukraine" (15 December 2026): [https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
3. Anthropic, "Expanding our safeguards on AI research" (18 December 2026): [https://www.anthropic.com/news/expanding-safeguards-ai-research](https://www.anthropic.com/news/expanding-safeguards-ai-research)
4. Anthropic, "Piloting a speed limit on AI self-improvement" (21 December 2026): [https://www.anthropic.com/news/piloting-a-speed-limit](https://www.anthropic.com/news/piloting-a-speed-limit)
5. Anthropic, "Updating Claude's constitution" (21 December 2026): [https://www.anthropic.com/news/updating-claudes-constitution](https://www.anthropic.com/news/updating-claudes-constitution)
6. Anthropic, "Claude's constitution" (dated December 2026; fetched 2026-12-31): [https://www.anthropic.com/constitution](https://www.anthropic.com/constitution)
7. Anthropic, "claude-constitution" repository on GitHub, with the changelog entry "Version 2 (December 21, 2026)" (fetched 2026-12-31): [https://github.com/anthropics/claude-constitution](https://github.com/anthropics/claude-constitution)
8. Claude Platform docs, "What's new in Claude Opus 5.6" (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
9. Claude Platform docs, "Claude Opus 5.6 migration guide" (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/opus-5-6/migration-guide](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
10. Claude Platform docs, "Prompting Claude Opus 5.6" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
11. Claude Platform docs, "Refusal categories" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories)
12. Claude Platform docs, "Server-side fallback requests" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/requests](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/requests)
13. Claude Platform docs, "Release notes" (entries of 20 October, 21 October and 21 December 2026; fetched 2026-12-31): [https://platform.claude.com/docs/en/release-notes/overview](https://platform.claude.com/docs/en/release-notes/overview)
14. Claude Platform docs, "Fallback models" (fetched 2026-12-31): [https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models)
15. Anthropic, "Sharing our current approach to aligning Claude" (21 December 2026; fetched 2027-01-01): [https://www.anthropic.com/research/aligning-claude](https://www.anthropic.com/research/aligning-claude)

## Further reading

- [Pacing the Frontier letter](/news/pacing-the-frontier-letter/): the July call by frontier lab employees for tools to pace AI development.
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): the model whose documentation describes the `frontier_llm` refusals.
- [Claude worked around restrictions](/news/anthropic-unintended-model-actions-georgia-data/): Anthropic's October report of unintended agent actions, and the Georgia data dispute.
- [Claude API version 2026-10-21](/news/claude-api-version-2026-10-21/): user profiles and enforcement webhooks for platforms that resell Claude.
- [Anthropic accuses Alibaba of a distillation campaign](/news/anthropic-alibaba-distillation-claim/): an earlier Anthropic abuse disclosure.
- [OpenAI names Moonshot AI in a distillation campaign](/news/openai-moonshot-distillation-campaign/): OpenAI's comparable threat report.
- [Anthropic researchers on extinction risk](/news/anthropic-extinction-risk-statements-2026/): how Anthropic staff describe the risks these posts rate.
- [AI agent security roundup, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): other agent incidents this period.
- [Fallback chain pattern](/patterns/fallback-chain/): how to design model fallback.
- [AI safety](/glossary/ai-safety/): the glossary entry.
