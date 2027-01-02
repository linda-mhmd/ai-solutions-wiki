---
title: "Gemini 4 Neon and Gemini Helium ship, Argon routes to Carbon, cache writes priced from January"
description: "Google shipped Gemini 4 Neon ($3/$15 per MTok, paid only) on 18 November and Gemini Helium ($1.50/$7.50), Hydrogen's successor, on 18 December. Argon now routes to Carbon on the Gemini API, and Gemini 4 cache writes cost 1.25x input from 12 January 2027."
date: 2026-12-18
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [google, gemini, model-release, pricing, deprecation, prompt-caching, cybersecurity, ai-agents, voice-ai, vertex-ai]
related:
  - tools/google-gemini
  - tools/google-vertex-ai
  - news/gemini-4-hydrogen
  - news/gemini-4-argon
  - news/model-retirements-november-2026
  - news/google-gemini-agent-gemini-at-work
  - news/gemini-3-8-flash-cyber
  - news/google-generative-media-2026
  - glossary/prompt-caching
---

Google changed most of the Gemini lineup between 18 November and 23 December 2026. Two new text models shipped on the Gemini API. **Gemini 4 Neon** (`gemini-4-neon`) arrived on 18 November as a paid-only tier between Carbon and Hydrogen, at $3 per million input tokens and $15 output. **Gemini Helium** (`gemini-helium`) arrived on 18 December, and Google's release notes describe it as "Succeeding `gemini-4-hydrogen`" at the same $1.50/$7.50. In between, the introductory price of Gemini 4 Carbon and Argon ended on 30 November. Google marked Argon deprecated on the Gemini API on 1 December, and since 15 December calls to it from existing projects route to Carbon.

Google also announced that cache writes on every Gemini 4 model will cost 1.25 times the input rate from 12 January 2027. It launched a gated cyber-defence model, Gemini Titanium, added cyber variants of Neon and Helium, and released new voice, transcription, image and music models. On Google Cloud, the Gemini agent began a phased global rollout on 9 December, with Anthropic's Claude Opus 5.5 and Claude Sonnet 5.5 available to administrators who opt in.

## What is actually different

### 1. The Gemini 4 text lineup on the Gemini API

Prices are Standard tier, per million tokens, from Google's pricing page as fetched on 31 December 2026. Release and shutdown dates are from Google's deprecations page.

| | Gemini 4 Carbon | Gemini 4 Neon | Gemini Helium | Gemini 4 Hydrogen |
|---|---|---|---|---|
| Model ID | `gemini-4-carbon` | `gemini-4-neon` | `gemini-helium` | `gemini-4-hydrogen` |
| Release date | 10 Nov 2026 | 18 Nov 2026 | 18 Dec 2026 | 12 Nov 2026 |
| Free tier | No | No | Yes | Yes |
| Input / output | $4.00 / $20.00 | $3.00 / $15.00 | $1.50 / $7.50 | $1.50 / $7.50 |
| Cached input | $0.20 | $0.15 | $0.075 | $0.075 |
| Cache write from 12 Jan 2027 (our arithmetic, 1.25x input) | $5.00 | $3.75 | $1.875 | $1.875 |
| Shutdown date | None announced | None announced | None announced | None announced |

All four support implicit caching only. The pricing page says "explicit caching is not supported" for each of them.

The cache-write row is our arithmetic, not a price Google publishes. The pricing page applies the 1.25x charge to "all Gemini 4 models" without listing them. We apply it to Helium because Google's models page lists `gemini-helium` under "All Gemini 4 models" and its deprecations page puts it in the "Gemini 4 models" table, with Carbon, Neon and Hydrogen (both pages checked on 1 January 2027).

**Neon.** Google's launch post places it in the middle of the family: "While Carbon tackles your hardest, long-horizon projects and Hydrogen handles fast everyday execution, Neon balances depth and efficiency." The release notes list four thinking levels (`low`, `medium`, `high` as the default, and `xhigh`), a unified 1M-token context window and long decode up to 1M tokens. The pricing page states: "Gemini Neon is not available on the Free tier." On Google Cloud's Gemini Enterprise Agent Platform, Neon has been GA since 18 November on the global endpoint and in the US and EU multi-regions, and the release notes there say setting `thinking_level="MINIMAL"` "returns an HTTP 400 validation error".

Google reports a score of 61 on the Artificial Analysis Intelligence Index at the xhigh thinking level, not the default. It also reports 65.2% on Terminal-Bench 4.1 and 71.3% on HLE-Diamond. It says that at the default high level Neon has "a 32% lower cost per task than Carbon". The post does not say which Carbon price that figure uses. On 18 November Carbon was still at its introductory $2/$10, below Neon's per-token price, and it moved to $4/$20 on 1 December. None of these figures has been reproduced independently. The Artificial Analysis index is a third-party index that Google quotes; we did not check the score on Artificial Analysis's own site.

**Helium.** The release notes say Helium is GA "on both the free and paid tiers in Google AI Studio and the Gemini API". It has "a unified 1M-token context window (with a 64K-token per-request default)" and five thinking levels: `minimal` "for near-off thinking", `low`, `medium`, `high` (the default) and `xhigh`. Google's post says it is "reintroducing a minimal thinking level for developers via the API, making it easier to move latency-sensitive routing and high-volume workloads from earlier Flash models to Helium." In the Gemini app, "free users will get access to Gemini Helium via auto model selection when it's the appropriate model for the prompt." The ID drops the generation number: it is `gemini-helium`, not `gemini-4-helium`, although Google's models and deprecations pages group it with the Gemini 4 models. The launch post gives no model ID and no knowledge cutoff; the ID comes from the release notes.

Benchmarks for Helium against Hydrogen, as Google reports them:

| Benchmark | Helium | Hydrogen |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1, xhigh | 55 | 50 |
| HLE-Diamond, xhigh | 64.7% | 58.8% |
| GraphWalks, 256K to 1M tokens | 86.8% | 58.5% |
| Agents' Last Exam v1.1, ALE-Claw harness | 74.3% | 67.3% |

(**Update, 1 January 2027:** the Agents' Last Exam row is new, from the Helium model card. Google's evaluation notes say all models in that row were self-computed "using the default ALE-Claw harness". Hydrogen's own model card gives it 71.6% on the same v1.1 benchmark, measured with Google's Antigravity CLI harness, so the two Hydrogen figures are not comparable; see [Gemini 4 Hydrogen](/news/gemini-4-hydrogen/).) None of these has been reproduced independently. The GraphWalks gain is 28.3 points (our arithmetic) in the 36 days between Hydrogen's release and Helium's, which is a large jump for a same-priced successor, and only Google reports it.

"Succeeding" is not a retirement. The deprecations page, fetched on 31 December, still lists `gemini-4-hydrogen` with "No shutdown date announced". On Google Cloud, the 18 December release notes say Helium "is generally available (GA) on the Gemini platform to verified enterprise customers in select regions". We did not check Helium's Google Cloud price for this entry.

### 2. The 1 December price step and Argon's deprecation

The price step happened as Google had said. The 1 December release notes: "The introductory pricing period for Gemini Carbon (`gemini-4-carbon`) and Gemini 4 Argon (`gemini-4-argon`) ended on November 30, 2026. Standard paid-tier rates are now $4.00 per 1M input tokens, $20.00 per 1M output tokens (including thinking tokens), and $0.20 per 1M cached input tokens". The pricing page, fetched on 31 December, lists Carbon at $2.00/$10.00 on Batch and Flex and $7.20/$36.00 on Priority.

The same day, Google announced Argon's deprecation and said "All API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon`". The 15 December entry is narrower: "API requests to `gemini-4-argon` from existing projects automatically route to `gemini-4-carbon` at Gemini Carbon rates. New projects cannot call `gemini-4-argon`." Argon can no longer be selected in Google AI Studio, and it no longer appears on the pricing page as fetched on 31 December. Argon was GA from 13 October, so it was selectable for 63 days (our arithmetic). The release notes give no reason for the deprecation.

Google's 1 December note warns that "`gemini-4-carbon` can spend more thinking tokens on complex tasks, which can raise your output token spend and latency per request", and tells users to review `thinking_level`, `max_output_tokens` and client timeouts.

Google Cloud did not follow. Its model versions page, fetched on 31 December, still lists `gemini-4-argon` with a retirement date of "October 13, 2027 or later".

### 3. Cache writes cost 1.25x from 12 January 2027

The 11 December release notes: "Starting January 12, 2027, cache writes on all Gemini 4 models cost 1.25x your service tier's base input rate. In exchange, prompt caching becomes more predictable with a default minimum 5-minute TTL for the 95% read discount (0.05x)." The pricing page carries the same notice. Today, according to Google's caching guide, "Cache writes have no surcharge".

- **Opting out.** The caching guide says callers can "disable new cache writes on a request to pay your service tier's base input rate (1.0x) instead of 1.25x" by sending `cache_control` with `mode` set to `off`. It can be added now and "takes effect when paid cache writes begin on January 12, 2027." On the Interactions API it is not inherited across turns, so it must be sent on every turn. The Batch API rejects `cache_control` with HTTP 400. Batch jobs are not part of the change: the guide says they "continue to use free implicit caching with no cache-write charges for now".
- **Minimum size.** The caching guide lists a 4,096-token minimum for implicit caching on Carbon, Neon, Helium and Hydrogen.
- **Durable cache.** Since 4 December, "Gemini 4 models can now store evicted implicit cache prefixes in encrypted durable storage (SSD) for up to 12 hours to increase cache hit rates, at no extra storage fee." Projects with an approved zero data retention exception stay on in-memory caching.
- **Google Cloud.** The Agent Platform's 18 November Neon note says that starting on 12 January 2027, "Cache writes are billed at 1.25x the standard input token price by default, and longer retention costs more." CodeMender sessions on Neon and on Helium also bill cache writes from that date.

Arithmetic, from the published multipliers: a cache write costs 0.25x input more than an uncached call, and each later read within the TTL saves 0.95x. One cache hit more than pays back the write. A prefix that is written and never read again costs 25% more than it does today.

### 4. Gemini Titanium, the cyber variants and the cryptanalysis safeguards

On 16 December Google introduced **Gemini Titanium**, "our frontier cybersecurity model with state-of-the-art performance for cyber defense." The post states: "Titanium is priced at $6 per million input tokens and $30 per million output tokens." That is 1.5 times Carbon's Standard rate (our arithmetic). Access runs through Fairwind Beacon, a tier of Google's Fairwind Program with stricter eligibility: "Access to Fairwind Beacon is limited to vetted organizations that meet eligibility and security standards." The post says "Access is reserved for approved critical infrastructure operators, allied governments, and authorized red-team and security research providers that meet these additional review standards", and that "additional select partners, government agencies, and critical infrastructure providers will be able to access the model in Gemini for business via API as the rollout progresses". It gives no date for that. Model ID: not published. Context window: not published.

Google reports that Titanium found "140 previously unknown vulnerabilities" in Chromium's codebase, and that in Mandiant's tests it "rebuilt nearly 99.05% of a standalone program byte-for-byte" against "under 1% with our prior cyber model". These figures come from Google's post and are not independently reproduced. A jump from under 1% to 99% between two of Google's own cyber models is too large to accept without an outside check.

Two cyber variants of the new text models went GA on Google Cloud through the Fairwind Program allowlist:

| Model ID | GA on Google Cloud | Limits stated in the release notes |
|---|---|---|
| `gemini-4-neon-cyber-permissive` | 23 Nov 2026 | Global endpoint and US and EU multi-regions |
| `gemini-helium-cyber-permissive` | 23 Dec 2026 | "short-term availability"; global and us endpoints only; no data residency at rest, CodeMender, explicit context caching, supervised fine-tuning or Live API |

On 27 December Google DeepMind said it will update its Generative AI Prohibited Use Policy "to make it even more explicit that using our models to reduce the security of widely used cryptography is prohibited", and that it has "started rolling out safeguards on our latest Gemini models (presently Carbon and Neon)". Google says these guardrails "can occasionally result in unnecessary refusals" and that it expects them "to affect a limited number of very specific requests".

### 5. Voice, transcription, video, image and music models

From the Gemini API release notes, deprecations page and pricing page. Prices are paid tier.

| Model | ID | Date | What Google states |
|---|---|---|---|
| Gemini 4 Live | `gemini-4-live` | 2 Dec | "unifies fast default dialogue and deeper background reasoning on one endpoint"; token pricing matches Gemini 3.8 Live |
| Gemini 4 Live Translate | `gemini-4-live-translate` | 2 Dec | Speech-to-speech translation across more than 70 languages |
| Gemini Live 1 | `gemini-live-1` | 16 Dec, GA | Free and paid tiers; $0.75 text and $3.00 audio input, $4.50 text and $12.00 audio output |
| Gemini Live Duplex 1 | `gemini-live-duplex-1` | 16 Dec | On `v1beta`, Live Interactions API only, free and paid tiers with concurrent-session caps |
| Gemini Transcribe 1 | `gemini-transcribe-1` | 10 Dec | $1.25 audio input and $7.50 text output; Google says "37% lower than `gemini-3.5-transcribe`" |
| Gemini Transcribe Live 1 | `gemini-transcribe-live-1` | 10 Dec | Drop-in upgrade from `gemini-3.5-transcribe-live` |
| Gemini Omni 1.2 Flash | `gemini-omni-1.2-flash` | GA 5 Nov; 1.1 routes to it since 10 Dec | $12.00 per MTok video output, about $0.07 per second of 720p video |
| Genie 4 | `genie-4` | 19 Nov, GA | Paid only; $1.50 input, $9.00 text output, $17.50 video output (about $0.10 per second) |
| Nano Banana 3 | `gemini-nano-banana-3` | 8 Dec, GA | Paid only; $30.00 per MTok image output, which the pricing page gives as $0.113 per 4K image and $0.3402 per 8K image |
| Lyria 4 | `lyria-4` | 15 Dec, GA | Paid only; $0.10 per request, "including each edit turn" |
| Lyria RealTime | `lyria-realtime-exp` | Shut down 15 Dec | "the API doesn't automatically reroute requests" |

Arithmetic on Transcribe 1: $1.25 against $2.00 and $7.50 against $12.00 are both 37.5% lower, which Google rounds to 37%.

Not everything was replaced. The release notes say `gemini-4-live` "remains active with no announced shutdown date", and Nano Banana 2.1 and Lyria 3.5 remain available. Since 15 December, Lyria RealTime calls fail: "Live Music API sessions fail with WebSocket close errors, REST calls to `lyria-realtime-exp` return HTTP `4xx` errors".

Shutdowns ahead, from the deprecations page: `gemini-2.5-flash-preview-tts`, `gemini-2.5-pro-preview-tts` and `gemini-3.1-flash-tts-preview` on 30 January 2027, with `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` as replacements; and `gemini-2.5-flash-native-audio-preview-12-2025` on 31 March 2027, with `gemini-live-1` as the replacement.

### 6. Agent features on the Gemini API and Google Cloud

- **Tool retrieval (Preview, 19 November).** The Interactions API "can now search your tool library and load function schemas on demand, so large tool sets no longer have to be sent in full on every request." Tools are marked `defer_loading: true`, with a `tool_search` tool added. It works with Gemini 3.6 and later, including all Gemini 4 models.
- **Mid-conversation system instructions (Public Preview, 3 December).** `system_input` steps change instructions or add and remove tools "without invalidating the prompt cache", on Gemini 4 models in the Interactions API.
- **Managed Agents Dashboard (8 December).** In Google AI Studio under Observe, Agents, to "observe, configure, trigger, and debug API-deployed Gemini Managed Agents".
- **Agent templates and persistent environments (22 December, `v1beta`).** "`Agent.base_environment` is now deprecated and scheduled for removal on January 15, 2027." Google's guidance: single-user persistent agents can switch to `environment`; multi-user or multi-tenant agents should move to Agent templates "so each user gets an isolated environment".
- **Gemini Decision 2 (15 December).** It "directly returns probability scores for each option in one step" instead of generating text, "at the same price of $0.10 per 1M input tokens with $0 output tokens", the price of Decision 1, which launched with the Decisions API on 11 November. On Google Cloud, the Decisions API and Decision 2 are in Preview.
- **Deferred tier on Google Cloud (GA, 16 November).** Agent and model calls queued for off-peak hours are "billed at a 50% discount compared to Standard PayGo rates, and deferred requests don't fall back to Standard PayGo". The models listed that day were Carbon, Argon and several 3.x models. Hydrogen, released four days earlier, was not in the list.
- **Security oversight agent (Google DeepMind, 21 December).** It "governs what an autonomous agent does before it acts", inspecting actions rather than only prompts and outputs. Google says it "already protects tens of millions of live internal developer actions at Google" and that an "initial rollout" has begun "for individuals in Google Antigravity's Auto mode" and "for code execution in the Gemini app". Google reports that nearly 99% of actions in its internal workflows pass without interruption. The one outside figure: in Gray Swan AI evaluations on an agent using Gemini 3.8 Flash, adding the oversight agent to existing safeguards cut successful prompt injection attacks by nearly 3x compared with those safeguards alone.

### 7. The Gemini agent: phased global rollout, Claude opt-in

On 9 December, Google Cloud CEO Thomas Kurian wrote: "Starting December 9, the Gemini agent begins a phased global rollout across web and mobile, with a native desktop app coming soon." Workspace rollout is gradual: it starts with "new self-service Google Workspace customers", and existing customers "will begin seeing it roll out in their accounts over the coming weeks." "Personal and team minis are in preview now and will be rolling out over the next 10 days."

On models, the post says: "The Gemini agent is tuned for Gemini 4 Neon on frontier-level reasoning and multi-step synthesis, while routing dynamically across Gemini 4 Argon and Gemini 4 Hydrogen." And: "Your administrators can opt in to Anthropic Claude Opus 5.5 and Claude Sonnet 5.5 on Google Cloud today, with OpenAI models rolling out inside the Gemini agent in preview next week, and expanding over the coming weeks." No exact date is given for the OpenAI models.

Self-serve plans are Team Standard, "starting with a 30-day free trial for up to 5 seats", and Team Premium, "with 5x more usage for power users and developers". Prices: not published in the post. For regulated industries, "additional residency and compliance controls" are "expanding in early 2027".

Three facts sit beside this post. Argon, one of the routed models, had been marked deprecated on the Gemini API on 1 December, eight days before the post, and its calls began routing to Carbon six days after it (our arithmetic). On 18 December Google's Helium post said it was "making Helium the default model for the new Gemini agent, which launched earlier this week"; the post does not say whether that is the same rollout as the 9 December business agent, and 9 December fell in the week before the post, not the same week (our arithmetic). And Google Cloud's release notes list Claude Opus 5.6 as GA in Model Garden on 21 December; the 9 December post names only the 5.5 models for the agent.

## Why it matters for builders

1. **Pick your everyday model before the 1 January 2027 price step.** The pricing page lists Gemini 3.8 Flash at $0.75/$3.75 through 31 December 2026 and $1.50/$7.50 from 1 January 2027, the input and output price of Hydrogen and Helium. Its cached input goes to $0.15 on the same date, twice their $0.075. If you planned to move to Hydrogen, run the same evaluation on Helium, which Google names as Hydrogen's successor. Hydrogen has no shutdown date, so nothing forces the move yet.
2. **Check code that sorts models by name.** `gemini-helium` has no generation number. Allowlists, routing tables and cost reports that match on `gemini-4-` will not catch it.
3. **Find every `gemini-4-argon` pin.** On the Gemini API, existing projects now get Carbon's answers at Carbon's rates, and Google warns Carbon may spend more thinking tokens. Re-run your evaluations, and review `thinking_level`, `max_output_tokens` and client timeouts. Pipelines that create new projects get no routing: Google says "New projects cannot call `gemini-4-argon`." On Google Cloud, Argon keeps "October 13, 2027 or later", so one model ID now behaves differently on two surfaces.
4. **Decide on cache writes before 12 January.** Read `usage.total_cached_tokens` to measure hit rates per workload. Add `cache_control` with `mode: "off"` to one-off long prompts now, send it on every Interactions turn, and keep it out of Batch API requests. Keep static content at the front of the prompt, because implicit caching matches from the first token. See [prompt caching](/glossary/prompt-caching/).
5. **Treat Neon as a separate option to test, not a cheaper Carbon.** Per token it is 25% below Carbon and twice Helium (our arithmetic). It is paid only, so free-tier prototypes cannot try it. Measure cost per task on your own work, since Google's 32% figure does not say which Carbon price it used.
6. **Fix media pipelines now.** Calls to `lyria-realtime-exp` have failed since 15 December, with no fallback. Omni 1.1 callers now get 1.2's output at 1.2's rates. Put 30 January 2027 (the TTS previews) and 31 March 2027 (the 2.5 native-audio preview) in the plan.
7. **Move managed agents off `base_environment` by 15 January 2027.** If you send large tool sets on every call, test tool retrieval. For classification, gating and routing, the Decisions API bills no output tokens.
8. **Expect some refusals on cryptography work.** On 27 December Google said it has started rolling out safeguards on Carbon and Neon against breaking widely used cryptography, and that they "can occasionally result in unnecessary refusals". Titanium cannot be bought self-serve; it needs Fairwind Beacon approval.
9. **For Gemini agent pilots in the EU or regulated sectors, get terms in writing.** Prices are not published, and the additional residency and compliance controls for regulated industries are described only as "expanding in early 2027". Ask which models will process your data, including when Claude or OpenAI models are switched on.
10. **Update your documentation links.** On 31 December, `ai.google.dev/gemini-api/docs/` pages for the changelog, pricing and deprecations answered with HTTP 301 redirects to `aistudio.google.com/docs/`. Google Cloud's model versions page also moved, to `docs.cloud.google.com/gemini/platform/models/model-versions`.

## What is not known yet

- Knowledge cutoffs for Neon and Helium: not given in the launch posts.
- Titanium's model ID and context window: not published. A date for access through Gemini for business: not given.
- Gemini agent prices, country and language list, and desktop app date: not published. Google has not said how the agent's model routing changed after Argon's deprecation and Helium's release.
- Helium's price on Google Cloud: not checked for this entry.
- Whether Neon's "32% lower cost per task than Carbon" uses Carbon's introductory or standard price: not stated.
- No benchmark in this entry has been reproduced independently.

## Sources

1. Google AI Studio, "Release notes, Gemini API" (entries of 13 October to 22 December 2026; fetched 31 December 2026): [https://aistudio.google.com/docs/changelog](https://aistudio.google.com/docs/changelog)
2. Google AI Studio, "Gemini Developer API pricing" (fetched 31 December 2026): [https://aistudio.google.com/docs/pricing](https://aistudio.google.com/docs/pricing)
3. Google AI Studio, "Gemini deprecations" (fetched 31 December 2026; rechecked 1 January 2027 for `gemini-helium` in the "Gemini 4 models" table): [https://aistudio.google.com/docs/deprecations](https://aistudio.google.com/docs/deprecations)
4. Google AI Studio, "Context caching" (fetched 31 December 2026): [https://aistudio.google.com/docs/caching](https://aistudio.google.com/docs/caching)
5. Google, "Introducing Gemini 4 Neon" (18 November 2026; last updated 23 November 2026): [https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
6. Google, "Introducing Gemini Helium" (18 December 2026; updated 23 December 2026): [https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
7. Google, "Advancing frontier cyber defense with Gemini Titanium" (16 December 2026): [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)
8. Google DeepMind, "Dedicated cryptanalysis safeguards for Gemini" (27 December 2026): [https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)
9. Google, "Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1" (16 December 2026): [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)
10. Google, "Gemini Decision 2: A frontier decision model" (15 December 2026): [https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)
11. Google DeepMind, "Bringing real-time security oversight to AI agents" (21 December 2026): [https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)
12. Google Cloud, "Scaling the Gemini agent for every business" (9 December 2026): [https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)
13. Google Cloud, "Gemini platform release notes" (entries of 16 November to 23 December 2026; fetched 31 December 2026): [https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)
14. Google Cloud, "Model versions and lifecycle" (fetched 31 December 2026): [https://docs.cloud.google.com/gemini/platform/models/model-versions](https://docs.cloud.google.com/gemini/platform/models/model-versions)
15. Google AI Studio, "Gemini models" (fetched 1 January 2027), for Helium under "All Gemini 4 models": [https://aistudio.google.com/docs/models](https://aistudio.google.com/docs/models)
16. Google DeepMind, Gemini Helium model card (published 18 December 2026; fetched 1 January 2027, Agents' Last Exam v1.1 "ALE Claw" row) and the Helium evaluation notes (fetched 1 January 2027): [https://deepmind.google/models/model-cards/gemini-helium/](https://deepmind.google/models/model-cards/gemini-helium/) and [https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_model_evaluation.pdf](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_model_evaluation.pdf)

## Further reading

- [Google Gemini](/tools/google-gemini/): the full lineup, prices and access options.
- [Gemini 4 Hydrogen](/news/gemini-4-hydrogen/): the everyday model that Helium succeeds.
- [Gemini 4 Argon](/news/gemini-4-argon/): the first Gemini 4 model, now routed to Carbon on the Gemini API.
- [Google's Gemini agent](/news/google-gemini-agent-gemini-at-work/): the October announcement behind the December rollout.
- [Model retirements and price changes, November 2026](/news/model-retirements-november-2026/): the dates that led into this period.
- [Model retirements, December 2026](/news/model-retirements-december-2026/): retirement dates across vendors for this period.
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): Anthropic's December models, now in Model Garden.
- [Prompt caching](/glossary/prompt-caching/): how prefix caching works and what it saves.
- [Google Vertex AI](/tools/google-vertex-ai/): now the Gemini Enterprise Agent Platform, Google Cloud's surface for the same models.
