---
title: "Model Retirements and Price Changes, November 2026 to January 2027: The Dates to Plan Around"
description: "Two dozen model retirements, deprecations and price steps across Microsoft Foundry, GitHub Copilot, Amazon Bedrock, Google Cloud, the Claude API, the Gemini API and Mistral between 9 November 2026 and 30 January 2027, with replacements, each checked against the vendor's own page."
date: 2026-11-13
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-11-13
categories: [News]
tags: [model-lifecycle, deprecation, retirement, pricing, azure, bedrock, vertex-ai, github-copilot, anthropic, google]
related:
  - news/claude-fable-5-2-mythos-5-2
  - news/gemini-4-hydrogen
  - tools/claude-anthropic
  - tools/google-gemini
  - tools/amazon-bedrock
  - tools/mistral-ai
  - news/gemini-4-argon
  - news/gemini-4-neon-and-helium
---

The next seven weeks hold an unusual number of model retirements and price changes, spread across six platforms. Several apply on one platform but not another: Claude Sonnet 4.5 left the Claude API on 30 November, while Amazon Bedrock gives it an end of life of 8 April 2027 in the commercial Regions AWS lists (see the update of 31 December below). (Corrected 1 January 2027: the example here was Claude Haiku 4.5 leaving Microsoft Foundry on 15 November; Microsoft's schedule now lists it with no retirement date, see the Foundry update below.) Here is the list, in date order, checked against each vendor's own page.

**Update, 1 January 2027:** The recheck of 31 December below widened the list: it adds dates from 9 November 2026 to 30 January 2027 and a seventh platform, Mistral.

## The calendar

| Date | Platform | What changes | Replacement or action |
| --- | --- | --- | --- |
| **15 Nov 2026** | Microsoft Foundry | **Claude Haiku 4.5** retires (both versions) (corrected 1 January 2027: Microsoft's schedule now lists both versions as GA with no retirement date, see the Foundry update below) | Microsoft lists no replacement. `claude-haiku-5-5` is the current Haiku on Foundry |
| **15 Nov 2026** | Microsoft Foundry | **codex-mini** (2025-05-16) retires (1 January 2027: Microsoft's schedule now gives 17 November 2026, see the Foundry update below) | None listed |
| **16 Nov 2026** | GitHub Copilot | **Claude Opus 4.8**, **Claude Opus 5** and **GPT-5.6 Terra** deprecated in all Copilot experiences | Opus 5.5 for the Claude models; GPT-6.1 Sol or GPT-6 Luna for Terra. Opus 4.8 stays for individual subscribers on annual plans |
| **19 Nov 2026** | Microsoft Foundry | **o1** and **o1-pro** retire | `gpt-5.6-sol` |
| **19 Nov 2026** | Gemini API and Google Cloud | **Gemini 3.6 Flash** retires (corrected 31 December 2026: it did not retire outright, see the update below) | Gemini 3.8 Flash, or Gemini 4 Hydrogen, which Google now recommends for 3.8 Flash users |
| **26 Nov 2026** | Amazon Bedrock | **AI21 Jamba 1.5 Large** and **Jamba 1.5 Mini** reach end of life | No replacement found on AWS's pages |
| **30 Nov 2026** | Claude API | **Claude Sonnet 4.5** (`claude-sonnet-4-5-20250929`) retires | `claude-sonnet-5-5` (31 December 2026: Anthropic's deprecations page now names `claude-sonnet-5-6`) |
| **30 Nov 2026** | Google Cloud | **Claude Sonnet 4.5** shuts down (deprecated 29 Sep 2026, existing customers only) | Claude Sonnet 5 or 5.5 on Google Cloud (31 December 2026: Google Cloud now gives 8 Dec 2026 as the shutdown date and names Claude Sonnet 4.6, see the update below) |
| **30 Nov 2026** | Amazon Bedrock | **TwelveLabs Marengo Embed 2.7** reaches end of life | Marengo Embed 3.0, listed in us-east-1, eu-west-1 and ap-northeast-2, and Legacy in ap-northeast-2 (corrected 1 January 2027: this row said 3.0 was listed only in ap-northeast-2, see the correction below) |
| **30 Nov 2026** | Claude API | **Fast mode on Claude Opus 4.8** removed. Requests with `speed: "fast"` will return an error | Opus 5.5 fast mode. Opus 4.8 itself stays Active |
| **1 Dec 2026** | Gemini API | **Gemini 4 Argon** and **Gemini 4 Carbon** introductory prices end: $2/$10 becomes **$4/$20** per MTok | Budget for the doubling, or move suitable work to Hydrogen |
| **1 Jan 2027** | Gemini API | **Gemini 3.8 Flash** introductory price ends: $0.75/$3.75 becomes **$1.50/$7.50** | Gemini 4 Hydrogen has the same input and output prices from then, but half the cached input price: $0.075 against 3.8 Flash's new $0.15 (corrected 1 January 2027: this row said Hydrogen "costs the same"). Gemini Helium, Hydrogen's successor since 18 December, has Hydrogen's prices |

**Update, 31 December 2026:** We rechecked the Google, Anthropic and AWS rows on the vendors' own pages, and added a Mistral retirement below. These happened as listed: Sonnet 4.5 retired on Anthropic-operated platforms on 30 November, and the Claude API now answers it with a 404 `not_found_error`; fast mode on Opus 4.8 was removed the same day, and "Claude Opus 4.8 itself remains available"; the Argon and Carbon price step took effect on 1 December, at $4.00/$20.00; the 3.8 Flash step to $1.50/$7.50 on 1 January 2027 still stands. AWS still gives Jamba 1.5 an end of life of 26 November and Marengo Embed 2.7 one of 30 November, but on 31 December both were still in its table of models with a scheduled end of life, not in its table of models that have reached it, so AWS's page does not confirm the removal. The Microsoft Foundry and GitHub Copilot rows were not rechecked. Four rows need correcting:

- **Gemini 3.6 Flash did not retire on 19 November.** On Google Cloud, "New and inactive projects are blocked from using Gemini 3.6 Flash as of November 19, 2026", and "Existing active projects retain access until permanent shutdown on January 28, 2027". Google Cloud lists the same 28 January date for 3.7 Flash, with `gemini-4-hydrogen` as the replacement for both. The Gemini API lists no shutdown date for `gemini-3.6-flash`, and its price steps from $0.75/$3.75 to $1.50/$7.50 on 1 January 2027, like 3.8 Flash.
- **The Sonnet 4.5 replacement changed.** Anthropic's deprecations page now names `claude-sonnet-5-6`, while its 30 November release note recommends Claude Sonnet 5.5. On Amazon Bedrock, Sonnet 4.5 has been Legacy since 8 October 2026, with public extended access (prices may rise) from 8 January 2027 and end of life on 8 April 2027 in the commercial Regions AWS lists.
- **Claude Sonnet 4.5 on Google Cloud shut down on 8 December, not 30 November.** Google Cloud's partner model deprecations page, which covers the Claude models Google manages, now says "Claude Sonnet 4.5 is no longer available", gives 8 December 2026 as the shutdown date and names Claude Sonnet 4.6 as the replacement. It does not say whether the date moved. On Anthropic-managed Google Cloud, Anthropic's 30 November date applies. The same Google Cloud page gives Claude Opus 4.5 a shutdown date of 22 January 2027.
- **Marengo Embed 3.0 is Legacy in ap-northeast-2.** AWS's lifecycle page lists it as Legacy in that Region since 22 September 2026, with end of life there on 22 March 2027, so in Seoul it is a short-lived target for a re-index. It stays Active in AWS's other Regions, see the correction under "Embeddings are the hard case".

**Update, 1 January 2027: the Foundry rows.** Microsoft's retirement schedule for Foundry, last updated on 16 December 2026 and read on 1 January 2027, lists `claude-haiku-4-5` versions 1 and 2 as GA, with no retirement date and no replacement. It gives `codex-mini` (2025-05-16) a retirement date of 17 November 2026, and `o1` and `o1-pro` 19 November 2026, as listed above. The page does not say whether the 15 November date for Haiku 4.5 was withdrawn. Anthropic's deprecations page, read the same day, lists `claude-haiku-4-5-20251001` as Active, with retirement "Not sooner than October 15, 2026". The GitHub Copilot rows were not rechecked.

These dates were missing from the calendar, or were announced after it was written:

| Date | Platform | What changes | Replacement or action |
| --- | --- | --- | --- |
| **9 Nov 2026** | Amazon Bedrock | All 16 **Stability AI** models entered the Legacy state (AWS added this to its docs on 9 December) | End of life on 9 May 2027. Migrate to an Active model |
| **23 Nov 2026** | Claude API | **Claude Opus 4.5** deprecated, including the `claude-opus-4-5` alias | Retires 22 Jan 2027, see below |
| **1 Dec 2026** | Gemini API | **Gemini 2.5 Pro** routes to `gemini-3.8-flash` and **Gemini 2.5 Flash** to `gemini-3.5-flash-lite`, billed at the new model's rates. Search and Maps grounding on these calls moves to per-query billing | `gemini-2.5-flash-lite` is not deprecated. Re-run evaluations on routed traffic |
| **10 Dec 2026** | Gemini API | **Gemini Omni 1.1 Flash** routes to `gemini-omni-1.2-flash` | Omni 1.2 Flash rates apply |
| **15 Dec 2026** | Gemini API | **Gemini 4 Argon** leaves AI Studio. Existing projects route to `gemini-4-carbon` at Carbon rates; new projects cannot call it | Google Cloud still lists Argon's retirement as "October 13, 2027 or later" |
| **15 Dec 2026** | Gemini API | **Lyria RealTime** (`lyria-realtime-exp`) and the Live Music API shut down, with no rerouting | `lyria-4`, `lyria-3.5` or `lyria-3-clip-preview` for non-real-time music |
| **31 Dec 2026** | Mistral | **Codestral 25.08** (`codestral-2508`, `codestral-latest`) retires, deprecated on 30 Nov 2026 | Mistral lists no replacement |
| **8 Jan 2027** | Amazon Bedrock | **Claude Opus 4.1** reaches end of life in us-east-1, us-east-2 and us-west-2 | AWS names no replacement. Migrate to an Active Claude model |
| **12 Jan 2027** | Gemini API | **Cache writes** on all Gemini 4 models cost 1.25x the base input rate | Check cache reuse. Google says "You can opt out of cache writes ahead of time" |
| **22 Jan 2027** | Claude API | **Claude Opus 4.5** retires | `claude-opus-5-6` or `claude-opus-5-5`. Organisations that cannot meet Opus 5.6's data retention requirement should move to Opus 5.5 |
| **28 Jan 2027** | Google Cloud | **Gemini 3.6 Flash** shuts down for existing active projects, and **3.7 Flash** retires | `gemini-4-hydrogen` |
| **30 Jan 2027** | Gemini API | The **2.5 Flash and 2.5 Pro TTS previews** and `gemini-3.1-flash-tts-preview` shut down | `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` |

## What to watch for

**Retirement means errors, not a slower model.** On Bedrock, AWS says an end-of-life model "becomes completely inaccessible across all AWS Regions", and migration "doesn't happen automatically". Microsoft says retirement dates are not extendable. Anthropic's fast mode page says requests to the removed configuration "will return an error". Search your code and infrastructure for these model IDs now, including in prompt templates, configuration files and evaluation harnesses.

**The same model can retire on one platform and stay on another.** Claude Haiku 4.5 is still listed as Active on the Claude API, even though its own published floor of 15 October 2026 has passed. (Corrected 1 January 2027: this sentence said Haiku 4.5 retires on Foundry on 15 November; Microsoft's schedule now lists both versions as GA with no retirement date.) Claude Sonnet 4.5 retires on 30 November on both the Claude API and Google Cloud (corrected 31 December 2026: Google Cloud's own page now gives 8 December for the Claude models it manages, see the update above), and Bedrock sets its own date. Check the platform you actually call, not the model vendor's page alone.

**Copilot changes defaults for you.** GitHub says the suggested replacements are enabled automatically for Copilot Business and Enterprise unless an administrator has turned off default model enablement. If your organisation pins models for compliance reasons, review the setting before 16 November.

**Embeddings are the hard case.** Moving from Marengo Embed 2.7 to 3.0 is not a drop-in swap: vectors from different embedding models are not comparable, so the index has to be rebuilt. AWS lists Marengo Embed 3.0 in us-east-1 (N. Virginia), eu-west-1 (Ireland) and ap-northeast-2 (Seoul). It is Legacy in Seoul, with end of life there on 22 March 2027, and Active in the other two Regions, so EU workloads can use it in Ireland. **Correction, 1 January 2027:** This paragraph said AWS listed Marengo Embed 3.0 only in ap-northeast-2, which might be a data-residency question for EU workloads, and it did not say that 3.0 had been Legacy in that Region since 22 September 2026. AWS's model card for 3.0, in an archived copy of 1 November 2026 and again on 1 January 2027, lists all three Regions and says "Legacy in ap-northeast-2; Active in other Regions". AWS also says "New customers can't use Legacy models", so in Seoul a team that has not used 3.0 before cannot move to it.

**Price steps are also deadlines.** The 1 December Argon and Carbon step and the 1 January 3.8 Flash step double the cost of unchanged workloads. Put both in your cost model now.

**Not this month:** Claude Opus 4.5 has a retirement floor of 24 November 2026 on the Claude API, but no deprecation notice. Anthropic commits to at least 60 days' notice, so it cannot retire in November. **Update, 31 December 2026:** Anthropic deprecated Claude Opus 4.5 on 23 November 2026, with retirement on 22 January 2027 on Anthropic-operated platforms, 60 days later (arithmetic). On Amazon Bedrock it has been Legacy since 23 November 2026, with end of life on 23 May 2027.

## Sources

- Microsoft, "Model retirement schedule - Microsoft Foundry" (last updated 16 December 2026; fetched 1 January 2027 for the Haiku 4.5, codex-mini and o1 rows): https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule
- Microsoft, "Foundry Models lifecycle and support policy": https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements
- GitHub Changelog, "Upcoming deprecation of selected GitHub Copilot models in mid-November" (15 October 2026): https://github.blog/changelog/2026-10-15-upcoming-deprecation-of-selected-github-copilot-models-in-mid-november/
- Google Cloud, Gemini 3.6 Flash model page and lifecycle table: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash and https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions
- Google Cloud, partner model deprecations (Claude Sonnet 4.5): https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations/partner-models
- AWS, Amazon Bedrock model lifecycle (Legacy), with the Jamba 1.5 and Marengo Embed 2.7 dates: https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
- AWS, Marengo Embed v2.7 model card: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-twelvelabs-marengo-embed-v2-7.html
- AWS, Jamba 1.5 Large model card: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-ai21-labs-jamba-1-5-large.html
- Anthropic, Model deprecations (fetched 13 November 2026): https://platform.claude.com/docs/en/about-claude/model-deprecations
- Anthropic, Fast mode (fetched 13 November 2026): https://platform.claude.com/docs/en/build-with-claude/fast-mode
- Google, "Gemini 4 Carbon is now available" (10 November 2026), for the 1 December price: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- Google, Gemini Developer API pricing, for the Argon and 3.8 Flash price steps: https://ai.google.dev/gemini-api/docs/pricing
- Anthropic, Model deprecations (fetched 31 December 2026), for the Sonnet 4.5 retirement, the new replacement and the Opus 4.5 deprecation: https://platform.claude.com/docs/en/about-claude/model-deprecations
- Anthropic, Claude Platform release notes, 23 and 30 November 2026 entries (fetched 31 December 2026): https://platform.claude.com/docs/en/release-notes/overview
- Anthropic, Model deprecations (fetched 1 January 2027), for Haiku 4.5 still Active: https://platform.claude.com/docs/en/about-claude/model-deprecations
- Google, Gemini API deprecations (fetched 31 December 2026), for the 2.5 Pro, 2.5 Flash, Omni 1.1, Argon, Lyria RealTime and TTS preview dates, and the 3.6 Flash entry with no shutdown date: https://aistudio.google.com/docs/deprecations
- Google, Gemini API release notes, 2 November to 15 December 2026 entries (fetched 31 December 2026): https://aistudio.google.com/docs/changelog
- Google, Gemini API pricing (fetched 31 December 2026), for the 1 January 2027 Flash step and the 12 January 2027 cache-write charge: https://aistudio.google.com/docs/pricing
- Google Cloud, Gemini 3.6 Flash model page and lifecycle table, at their new addresses (fetched 31 December 2026): https://docs.cloud.google.com/gemini/platform/models/gemini/3-6-flash and https://docs.cloud.google.com/gemini/platform/models/model-versions
- Google Cloud, Gemini 3.7 Flash model page (fetched 31 December 2026), for "Gemini 3.7 Flash will be retired on January 28, 2027": https://docs.cloud.google.com/gemini/platform/models/gemini/3-7-flash
- Google Cloud, partner model deprecations, at its new address (fetched 31 December 2026), for the 8 December 2026 Claude Sonnet 4.5 shutdown, the Claude Sonnet 4.6 replacement and the Claude Opus 4.5 dates: https://docs.cloud.google.com/gemini/platform/models/deprecations/partner-models
- AWS, Amazon Bedrock model lifecycle (Legacy) (fetched 31 December 2026), for the Stability AI, Claude Sonnet 4.5, Opus 4.1, Opus 4.5 and Marengo Embed 3.0 dates: https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
- AWS, Document history for the Amazon Bedrock User Guide, 9 December 2026 entry: https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html
- Mistral, Models overview and deprecation table (fetched 31 December 2026), for Codestral 25.08: https://docs.mistral.ai/getting-started/models/
- AWS, Amazon Bedrock model lifecycle (Legacy) (fetched 1 January 2027), for Marengo Embed 3.0's Legacy state and 22 March 2027 end of life in ap-northeast-2, and "New customers can't use Legacy models": https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html
- AWS, Marengo Embed 3.0 model card (fetched 1 January 2027), for its three Regions and "Legacy in ap-northeast-2; Active in other Regions": https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-twelvelabs-marengo-embed-3-0.html, and the Wayback Machine copy of 1 November 2026, which shows the same: https://web.archive.org/web/20261101002948/https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-twelvelabs-marengo-embed-3-0.html
- Google, Gemini API pricing (fetched 1 January 2027), for 3.8 Flash's $0.15 cached input from 1 January 2027 against $0.075 for Hydrogen and Helium: https://aistudio.google.com/docs/pricing, and the Wayback Machine copy of 13 November 2026, which already lists the same schedule: https://web.archive.org/web/20261113155340/https://aistudio.google.com/docs/pricing

## Further reading

- [Claude Fable 5.2 and Mythos 5.2](/news/claude-fable-5-2-mythos-5-2/) and [Gemini 4 Hydrogen](/news/gemini-4-hydrogen/): this month's new models, and the obvious replacements for some of the above.
- [Claude by Anthropic](/tools/claude-anthropic/), [Google Gemini](/tools/google-gemini/) and [Amazon Bedrock](/tools/amazon-bedrock/): current lineups per platform.
- [Gemini 4 Argon](/news/gemini-4-argon/) and [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/): the Argon deprecation and the models released since.
- [Mistral AI](/tools/mistral-ai/): the Codestral retirement and the Mistral lineup.
