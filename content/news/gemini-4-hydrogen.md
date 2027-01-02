---
title: "Gemini 4 Hydrogen: Google's New Workhorse at $1.50/$7.50, Flat Across 1M Tokens"
description: "Google released Gemini 4 Hydrogen on 12 November 2026, the successor to Gemini 3.8 Flash, at $1.50 per million input tokens and $7.50 output, flat across its 1M-token context, on every tier of the Gemini API. Gemini 4 Carbon became available to developers two days earlier."
date: 2026-11-12
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-11-13
categories: [News]
tags: [google, gemini, model-release, pricing, agents, vertex-ai]
related:
  - tools/google-gemini
  - news/gemini-4-argon
  - news/claude-fable-5-2-mythos-5-2
  - news/model-retirements-november-2026
  - news/gemini-4-neon-and-helium
---

Google released **Gemini 4 Hydrogen** on 12 November 2026. It is the everyday model of the Gemini 4 generation, adapted from Gemini 4 Carbon according to its model card, and Google positions it for coding, agentic workflows, multimodal analysis and tool use. Its migration guidance points users of `gemini-3.8-flash` to `gemini-4-hydrogen`. Two days earlier, on 10 November, the frontier **Gemini 4 Carbon** became generally available to paying developers.

**Update, 31 December 2026:** On 18 December 2026 Google released Gemini Helium (`gemini-helium`), and its Gemini API release notes call it Hydrogen's successor: "Succeeding `gemini-4-hydrogen`, Helium delivers best-in-class intelligence". Helium costs the same $1.50 / $7.50 per million tokens and is also on the free tier. Hydrogen is not retired: the Gemini API deprecations page lists "No shutdown date announced" for it. Teams moving off 3.8 Flash before its 1 January 2027 price step should now evaluate Helium, not only Hydrogen. Note that the new ID has no generation number. See [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/).

## What is actually different

**Price, and no long-context premium.** Google gives $1.50 per million input tokens and $7.50 output, "flat across its entire 1 million-token context window". Google Cloud's pricing page lists $1.65 input on non-global endpoints. A flat price matters because the previous Pro tier, and Anthropic's Haiku 5.5, charge more once a prompt passes a threshold.

**Limits.** Model ID `gemini-4-hydrogen`. Input and output share a 1,048,576-token limit, which also covers thinking and function calls. Thinking levels are LOW, MEDIUM, HIGH (the default) and XHIGH, with XHIGH new on Hydrogen. The model card gives a March 2026 knowledge cutoff and notes "occasional slowness or timeout issues". Python users need google-genai 2.34.0 or newer.

**Speed.** Google says Hydrogen finishes tasks 2.5 times faster than Gemini 3.8 Flash at its high default setting, and that partners saw 2x to 2.8x in early testing. These are vendor figures.

**Where it is available.** All tiers of Google AI Studio and the Gemini API, Gemini for business, the Gemini app, Google Search globally, Google Antigravity for AI Pro and Ultra subscribers, and Google Cloud's Gemini Enterprise Agent Platform (formerly Vertex AI). On Google Cloud it runs on the global endpoint and in the US and EU multi-regions. Secondary coverage describes Hydrogen as the first Gemini 4 model on the free tier and as the end of the "Flash" name. Google's pages say "all tiers" but we have not seen the Flash point in Google's own words.

**Benchmarks, as Google reports them.** Against Claude Sonnet 5.5 and GPT-6.1 Terra, Google's model card shows Hydrogen ahead on some agent and reasoning tests (Agents' Last Exam v1.1 71.6%, HLE-Diamond 58.8%) and behind Sonnet 5.5 on Terminal-Bench 4.1 (57.0% against 63.9%) and OSWorld-2.1 (77.6% against 83.9%). None of these is independently reproduced. (**Update, 1 January 2027:** the Agents' Last Exam lead depends on the harness. Google's evaluation notes for Hydrogen say its 71.6% was "self-computed on the 122-task v1.1 benchmark using the Antigravity-CLI (agy) version 1.4.8 harness", that Sonnet 5.5's 60.4% was computed with ALE-Claw, and that GPT-6.1 Terra's 69.8% was taken from the public leaderboard. The Helium model card of 18 December gives Hydrogen 67.3% on the same v1.1 benchmark, and Google's notes for it say all models there were self-computed "using the default ALE-Claw harness": there Hydrogen is behind Sonnet 5.5 at 68.8% and ahead of GPT-6.1 Terra at 65.0%. So the 71.6% and the 67.3% are both Google's figures, from different harnesses.)

## Gemini 4 Carbon, now available

Announced on 28 October, `gemini-4-carbon` became generally available on 10 November 2026 through the Gemini API and AI Studio, Gemini for business and Google Cloud, for paying developers and enterprises. A `gemini-4-carbon-cyber-permissive` variant is allowlisted for defensive security work. Carbon's introductory price matches Argon's, **$2/$10 per MTok until 30 November 2026, then $4/$20**. Google Cloud's pricing page shows different introductory figures for some endpoints, so check the endpoint you use. GitHub added Carbon to Copilot the same day.

## Why it matters for builders

- **Moving off 3.8 Flash is now about cost, not just quality.** 3.8 Flash's introductory $0.75/$3.75 ends on 31 December 2026 and becomes $1.50/$7.50 on 1 January 2027, Hydrogen's price. From January the two have the same input and output prices, though 3.8 Flash's cached input, at $0.15, costs twice Hydrogen's $0.075, and Google is steering 3.8 Flash users to Hydrogen. Plan the migration and re-run your evaluations in December rather than discovering the bill in January. **Correction, 1 January 2027:** This line said that from January the two "cost the same". Only the input and output prices match: Google's pricing page lists 3.8 Flash's cached input at $0.075 through 31 December 2026 and $0.15 from 1 January 2027, against $0.075 for Hydrogen. **Update, 1 January 2027:** The introductory price ran to 31 December 2026, and the pricing page lists 3.8 Flash at $1.50/$7.50 from 1 January 2027. Google no longer points only to Hydrogen: on 18 December it released Helium as Hydrogen's successor, at the same prices, cached input included, and its models page now tells new projects to use "Gemini Helium or 3.5 Flash-Lite".
- **Flat long-context pricing changes the arithmetic for retrieval-heavy agents.** If you were chunking aggressively to stay under a price threshold, Hydrogen removes that reason. Latency and the reported timeouts on long decodes are the remaining limits.
- **Two Gemini 4 price steps arrive on 1 December.** Argon and Carbon both double after their introductory period ends on 30 November. See [model retirements and price changes, November 2026](/news/model-retirements-november-2026/). **Update, 31 December 2026:** The step took effect as stated, and Carbon has cost $4.00 / $20.00 since 1 December. Argon has been deprecated on the Gemini API since 15 December, with requests from existing projects routed to Carbon.

## Sources

- Google, "Introducing Gemini 4 Hydrogen for Agentic Workflows" (12 November 2026): https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/
- Google, "Gemini 4 Hydrogen: everyday coding and agentic workflows for developers" (12 November 2026): https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-4-hydrogen/
- Google, "Google Search gets a major upgrade with Gemini 4 Hydrogen" (12 November 2026): https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/
- Google DeepMind, Gemini 4 Hydrogen model card (published 12 November 2026; fetched 1 January 2027 for the Agents' Last Exam row): https://deepmind.google/models/model-cards/gemini-4-hydrogen/
- Google DeepMind, "Gemini 4 Hydrogen Model Evaluation", evaluation notes linked from the model card (fetched 1 January 2027, Agents' Last Exam harness note): https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf
- Google DeepMind, Gemini Helium model card (published 18 December 2026; fetched 1 January 2027, Agents' Last Exam v1.1 "ALE Claw" row) and its evaluation notes: https://deepmind.google/models/model-cards/gemini-helium/ and https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_model_evaluation.pdf
- Google Cloud, "Developer's guide to Gemini 4 Hydrogen": https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen
- Google Cloud, Agent Platform pricing: https://cloud.google.com/model-garden/pricing
- Google, "Gemini 4 Carbon is now available" (10 November 2026): https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
- Google Cloud, Gemini 4 Carbon model page: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon
- Google, Gemini Developer API pricing, for the 3.8 Flash price change: https://ai.google.dev/gemini-api/docs/pricing
- Google, Gemini Developer API pricing at its new address (fetched 1 January 2027), for 3.8 Flash's $0.15 cached input from 1 January 2027 and Hydrogen's and Helium's $0.075: https://aistudio.google.com/docs/pricing, and the Wayback Machine copy of 13 November 2026, which already lists the same 3.8 Flash schedule and $0.075 for Hydrogen: https://web.archive.org/web/20261113155340/https://aistudio.google.com/docs/pricing
- Google, Gemini API models (fetched 1 January 2027), for "Gemini Helium or 3.5 Flash-Lite" for new projects: https://aistudio.google.com/docs/models
- GitHub Changelog, "Gemini 4 Carbon in GitHub Copilot" (10 November 2026): https://github.blog/changelog/2026-11-10-gemini-4-carbon-in-github-copilot/
- MarkTechPost, "Google Releases Gemini 4 Hydrogen" (13 November 2026), secondary, for the free-tier and Flash-name reporting: https://www.marktechpost.com/2026/11/13/google-gemini-4-hydrogen/
- Google, Gemini API release notes, 1 and 18 December 2026 entries (fetched 31 December 2026), for the Carbon price step and Helium as Hydrogen's successor: https://aistudio.google.com/docs/changelog
- Google, Gemini API deprecations (fetched 31 December 2026), for Hydrogen's missing shutdown date and the Argon routing: https://aistudio.google.com/docs/deprecations
- Google, "Introducing Gemini Helium", Koray Kavukcuoglu (18 December 2026, updated 23 December 2026): https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/

## Further reading

- [Google Gemini](/tools/google-gemini/): the full lineup and prices.
- [Gemini 4 Argon](/news/gemini-4-argon/): the first Gemini 4 model.
- [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/): the middle tier and Hydrogen's successor.
- [Claude Fable 5.2 and Mythos 5.2](/news/claude-fable-5-2-mythos-5-2/): Anthropic's release the same week.
- [Model retirements and price changes, November 2026](/news/model-retirements-november-2026/): the dates to plan around.
