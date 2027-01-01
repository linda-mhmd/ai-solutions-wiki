---
title: "Google Gemini"
description: "Google's family of frontier multimodal models: the lineup as of December 2026 (4 Carbon, 4 Neon, Helium, 4 Hydrogen, 3.8 Flash, 3.1 Pro, Flash-Lite, Omni, Deep Think, Live and TTS), what each tier costs, and how Gemma 4 fits alongside it."
date: 2026-09-03
tags: ["gemini", "google", "multimodal", "foundation-models", "llm", "gemma"]
tool_category: "AI"
related:
  - glossary/foundation-models
  - glossary/llm
  - tools/claude-anthropic
  - tools/azure-openai
  - tools/google-vertex-ai
  - comparisons/llm-landscape-2026
  - news/gemini-3-8-flash-cyber
  - news/gemini-4-argon
  - news/gemini-4-hydrogen
  - news/gemini-4-neon-and-helium
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-10-25
---

<figure class="bz-figure">
  <img src="/img/juggling/neural-network-nodes-notext.png" alt="Interconnected glowing nodes forming a network, representing a frontier multimodal model family." loading="lazy">
  <figcaption>Gemini is a family of models, not one model. Each tier trades cost against capability while sharing the same multimodal core.</figcaption>
</figure>

Google Gemini is Google DeepMind's family of frontier multimodal models. The models process text, images, audio, video, PDFs, and code in a single request, and the current generation accepts roughly a million tokens of input. Gemini solves a common problem for builders: instead of stitching together separate models for vision, speech, and text, you send mixed inputs to one model and get one reasoned answer back.

Gemini is one of the three widely used frontier model families alongside OpenAI's GPT and Anthropic's [Claude](/tools/claude-anthropic/). For background on what a [foundation model](/glossary/foundation-models/) is and what a [large language model](/glossary/llm/) does, follow those links first.

## The family

Google ships Gemini as tiers, not a single model. The naming follows a generation number plus a tier label - but the generation numbers no longer line up across tiers, and that was the most important thing to understand about the lineup on 25 September 2026. Since December 2026 the newest Gemini API models form three tiers: Gemini 4 Carbon at the top, Gemini 4 Neon in the middle, and Gemini Helium, which succeeds Gemini 4 Hydrogen, for everyday work. Gemini 4 Argon, the first Gemini 4 model, has been deprecated on the Gemini API since 15 December 2026.

**The Flash line has run ahead of the Pro line.** Google shipped three Flash releases in six weeks - Gemini 3.6 Flash on 21 July 2026, Gemini 3.7 Flash on 13 August, and Gemini 3.8 Flash on 2 September - while the Pro tier is still on Gemini 3.1 Pro from 19 February 2026. Gemini 3.5 Pro was trailed at Google I/O on 19 May 2026 for a June launch and has not shipped: on 1 January 2027 neither the Gemini API models page nor its deprecations page lists a 3.5 Pro model, and DeepMind's Pro page, which earlier carried a "3.5 Pro coming soon" note, now redirects to its general Gemini page. Press reporting (Bloomberg, Axios, Forbes, 9to5Google) attributes the repeated slips to coding-benchmark shortfalls. Until Argon reached general availability on 13 October 2026, **Gemini 3.8 Flash was Google's flagship shipping model**, and any guidance written since mid-2026 that assumes a 3.5 Pro exists is wrong. 3.8 Flash is still the newest Flash model, though Google's models page now calls it "Our previous-generation Flash model". Its introductory price ran to 31 December 2026. Since 1 January 2027 its input and output prices match Hydrogen and Helium at $1.50 / $7.50, but its cached input, at $0.15, costs twice theirs at $0.075 (arithmetic).

**Gemini 4 Argon was generally available on the Gemini API from 13 October to 15 December 2026, and is now deprecated there.** Google announced it on 30 September and released it first to vetted cyber defenders through the Fairwind Program, for whom it ran **without cyber guardrails**. On 13 October the Gemini API release notes listed `gemini-4-argon` as "generally available (GA)" on paid tiers. Its introductory $2 / $10 per MTok ended on 30 November 2026, and from 1 December it cost $4 / $20, as planned. The same day Google announced that Argon would leave AI Studio on 15 December. Since 15 December, according to the Gemini API deprecations page, requests to `gemini-4-argon` from existing projects route to `gemini-4-carbon` and are billed at Carbon rates, and new projects cannot call `gemini-4-argon` at all. A pinned Argon call now gets Carbon's answers, so re-run your evaluations; a pipeline that creates new projects gets errors, not routing. Google Cloud's lifecycle table still lists Argon's retirement as "October 13, 2027 or later", so the same model ID now behaves differently on the two surfaces. See [Gemini 4 Argon](/news/gemini-4-argon/) for the limits, tier prices and vendor claims as they stood at launch.

**Gemini 4 Carbon has been generally available to developers since 10 November 2026.** Announced on 28 October as "our strongest model with state-of-the-art cybersecurity and long horizon capabilities", `gemini-4-carbon` reached paying developers and enterprises on 10 November through the Gemini API, AI Studio, Gemini for business and Google Cloud, with an allowlisted `gemini-4-carbon-cyber-permissive` variant for defensive security. Its introductory $2 / $10 per MTok ended on 30 November 2026. Since 1 December the standard paid rate is $4 / $20, with cached input at $0.20, and it is not on the Free tier. Google Cloud's pricing page lists the same $4.00 / $20.00 on the global endpoint and $4.40 / $22.00 on non-global endpoints from 1 December, so check the endpoint you call.

**Gemini 4 Neon, generally available since 18 November 2026, is the middle tier.** `gemini-4-neon` costs $3 / $15 per MTok, with cached input at $0.15, has a 1M-token context and four thinking levels (`low`, `medium`, `high` as the default, and `xhigh`), and is not on the Free tier. Google's launch post places it between Carbon, for the hardest long-horizon work, and Hydrogen, for fast everyday work: Neon "balances depth and efficiency". Google says that at its default setting a task costs 32% less on Neon than on Carbon; the post does not say which Carbon price that uses, and on 18 November Carbon was still on its $2 / $10 introductory price. Google quotes 61 on the third-party Artificial Analysis Intelligence Index at `xhigh`, and reports 65.2% on Terminal-Bench 4.1 and 71.3% on HLE-Diamond. None is independently reproduced. On Google Cloud it is GA on the global endpoint and in the US and EU multi-regions, at $3.00 / $15.00 global and $3.30 / $16.50 on non-global endpoints.

**Gemini 4 Hydrogen, released 12 November 2026, was the everyday model for five weeks.** `gemini-4-hydrogen` is adapted from Carbon, priced at $1.50 / $7.50 per MTok "flat across its entire 1 million-token context window" ($1.65 input on non-global Google Cloud endpoints), and available on all tiers of the Gemini API and AI Studio, in the Gemini app and in Google Search. Google's migration guidance pointed `gemini-3.8-flash` users to it and says it finishes tasks 2.5 times faster than 3.8 Flash at its default setting. Thinking levels run LOW to XHIGH (default HIGH), and the knowledge cutoff is March 2026. It stays available: the deprecations page lists "No shutdown date announced". See [Gemini 4 Hydrogen](/news/gemini-4-hydrogen/).

**Gemini Helium, released 18 December 2026, succeeds Hydrogen at the same price.** The Gemini API release notes say "Succeeding `gemini-4-hydrogen`, Helium delivers best-in-class intelligence". The ID is `gemini-helium`, with no generation number, so code that parses model names by generation will not match it. Google still counts it as a Gemini 4 model: its models page lists Helium under "All Gemini 4 models", and its deprecations page puts `gemini-helium` in its "Gemini 4 models" table, so Google's terms for Gemini 4 models, such as the cache-write charge below, cover it. It costs $1.50 / $7.50 per MTok, with cached input at $0.075 through implicit caching only, and it is on the free and paid tiers of the Gemini API and AI Studio. The context window is 1M tokens, with a 64K-token default per request. It has five thinking levels: Google brings back `minimal`, alongside `low`, `medium`, `high` (the default) and `xhigh`. Google makes Helium the default model of the Gemini agent, and free Gemini app users get it through automatic model selection when it fits the prompt. Google reports 55 on the Artificial Analysis Intelligence Index v5.1 at `xhigh` against 50 for Hydrogen, 64.7% on HLE-Diamond against 58.8%, and 86.8% on GraphWalks (256K to 1M tokens) against 58.5%. None is independently reproduced, and a GraphWalks gain of about 28 points (arithmetic from Google's figures) five weeks after Hydrogen is a large jump to take on the vendor's word. On Google Cloud, Helium is GA "to verified enterprise customers in select regions", at $1.50 / $7.50 global and $1.65 / $8.25 on non-global endpoints. Google publishes no knowledge cutoff for Helium. Google's models page, in its note on the Gemini 2.5 models, says: "For any new projects, use our latest models: Gemini Helium or 3.5 Flash-Lite." Teams leaving 3.8 Flash should now evaluate Helium rather than Hydrogen. See [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/).

**The Gemini agent, announced 8 October 2026, is a product rather than a model.** At Gemini at Work 2026 Google Cloud introduced a single agent for chat, tasks and code that spawns sub-agents, gives persistent "coworker" agents their own identity and `@agents.company.com` email address, and routes each job to a Gemini model or, notably, to Anthropic's Claude models. At launch Google published no price, no general-availability date and no regions. On 9 December 2026 it began "a phased global rollout across web and mobile", with Google Workspace customers getting it gradually. Personal and team "minis" are in preview. Google says the agent is tuned for Gemini 4 Neon and routes across Argon and Hydrogen, and that administrators can opt in to Claude Opus 5.5 and Claude Sonnet 5.5, with OpenAI models to follow in preview. The Helium launch post of 18 December makes Helium its default model. Prices are not published, and residency and compliance controls for regulated industries are promised for early 2027. See [Google's Gemini agent](/news/google-gemini-agent-gemini-at-work/).

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Access surface</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Gemini app</span>
      <span class="bz-arch-chip">Google AI Studio</span>
      <span class="bz-arch-chip">Gemini API</span>
      <span class="bz-arch-chip">Gemini Enterprise Agent Platform</span>
      <span class="bz-arch-chip-note">consumer chat through to enterprise deployment</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Self-serve model tiers</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">4 Carbon (paid tiers)</span>
      <span class="bz-arch-chip">4 Neon (paid tiers)</span>
      <span class="bz-arch-chip">Helium</span>
      <span class="bz-arch-chip">4 Hydrogen</span>
      <span class="bz-arch-chip">3.8 Flash</span>
      <span class="bz-arch-chip">3.1 Pro (preview)</span>
      <span class="bz-arch-chip">3.5 Flash-Lite</span>
      <span class="bz-arch-chip">Omni 1.2 Flash</span>
      <span class="bz-arch-chip-note">pick a tier by cost against capability</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Gated and open</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Deep Think (AI Ultra)</span>
      <span class="bz-arch-chip">Cyber variants (Fairwind)</span>
      <span class="bz-arch-chip">Titanium (Fairwind Beacon)</span>
      <span class="bz-arch-chip">Gemma 4 (Apache 2.0)</span>
      <span class="bz-arch-chip-note">not ordinary API tiers - you apply, subscribe, or self-host</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Multimodal core</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Text</span>
      <span class="bz-arch-chip">Images</span>
      <span class="bz-arch-chip">Audio</span>
      <span class="bz-arch-chip">Video</span>
      <span class="bz-arch-chip">PDFs and code</span>
      <span class="bz-arch-chip-note">mixed inputs in one request; Omni also outputs video</span>
    </div>
  </div>
</div>

### Flash: the previous generation

Flash is no longer the working default. Google's models page calls Gemini 3.8 Flash "Our previous-generation Flash model for software engineering" and 3.6 Flash "Our previous-generation Flash model", and it points new projects to "Gemini Helium or 3.5 Flash-Lite". Since 1 January 2027, 3.8 Flash costs the same per input and output token as Helium, with cached input at twice Helium's price.

**Gemini 3.8 Flash** (`gemini-3.8-flash`) reached general availability on 2 September 2026 with a 1,048,576-token input window and 65,536-token output limit. Google positions it for long-horizon software engineering, autonomous agents, and complex enterprise workflows, and ships it across the Gemini API, AI Studio, Android Studio, Gemini Enterprise, Google Antigravity, Search AI Mode, Google Sheets, and the Gemini app for AI Pro and AI Ultra subscribers. **Gemini 3.6 Flash** (21 July 2026) remains listed as stable and priced, and the Gemini API deprecations page gives it no shutdown date. Google Cloud is different: its 3.6 Flash page says "New and inactive projects are blocked from using Gemini 3.6 Flash as of November 19, 2026" and "Existing active projects retain access until permanent shutdown on January 28, 2027". Cloud's lifecycle table gives 3.7 Flash the same 28 January 2027 date and names `gemini-4-hydrogen` as the replacement for both. **Gemini 3.7 Flash** (13 August 2026) and **Gemini 3.5 Flash** (19 May 2026) were deprecated on 8 October 2026. The release notes say `gemini-3.7-flash` "is no longer available to select in Google AI Studio, and API requests to `gemini-3.7-flash` are automatically routed to `gemini-3.8-flash`", and the same for `gemini-3.5-flash`, routed to `gemini-3.6-flash`. The deprecations page adds that "the endpoint is not shutting down", so there is no shutdown date; the old ID keeps answering, from a different model. Neither model is on the pricing page any more.

### Pro - capable, and still in preview

**Gemini 3.1 Pro** (`gemini-3.1-pro-preview`) launched on 19 February 2026 with a 1,048,576-token input window and 65,536-token output limit, and claimed 77.1% on ARC-AGI-2 at launch. More than ten months on (arithmetic), it is **still a preview model**: on 1 January 2027 the Gemini API deprecations page lists `gemini-3.1-pro-preview` under its preview models, with "No shutdown date announced". Google said at launch that general availability would follow; no GA has been announced. There is therefore no GA Pro-tier Gemini 3.x model today, which matters if your change-management process forbids shipping on preview endpoints.

### Flash-Lite - the cost floor

**Gemini 3.5 Flash-Lite** (`gemini-3.5-flash-lite`), GA on 21 July 2026, is the current cost-efficient tier for high-throughput execution. **Gemini 3.1 Flash-Lite** (preview 3 March 2026, GA 7 May 2026) is still listed and, counter-intuitively, is still the cheapest Gemini text model on the price sheet - $0.25 input against the newer tier's $0.30. It has a published shutdown date, though: **7 May 2027**, with `gemini-3.5-flash-lite` as the named replacement, so the saving has a fixed end.

### Gemini 2.5 - two of three models now routed

On **18 September 2026** Google limited access to the Gemini 2.5 models to users "who have actively used them in the past", and directed new work to 3.5 Flash-Lite or 3.8 Flash. On 2 November it deprecated two of them, and since **1 December 2026** the Gemini API routes them to newer models: `gemini-2.5-pro` goes to `gemini-3.8-flash`, billed at 3.8 Flash rates, and `gemini-2.5-flash` goes to `gemini-3.5-flash-lite`, billed at 3.5 Flash-Lite rates. The old IDs keep answering, from a different model, and a 2.5 Flash caller now lands on the smaller Flash-Lite tier, so quality can drop without an error. Grounding with Google Search and Google Maps on these routed calls also switches from per-prompt to per-query billing, and one prompt can run several queries. The deprecation notice lists breaking changes, among them `thinking_level` replacing `thinking_budget`. Only `gemini-2.5-flash-lite` "is not deprecated and remains available through the API until further notice", still only for projects that used Gemini 2.5 before. Google Cloud's lifecycle table lists 20 October 2026 as the retirement date of all three. Separately, the Gemini API deprecations page now gives `gemini-2.5-flash-image` a shutdown date of 15 March 2027, with `gemini-3.1-flash-lite-image` as the replacement. Earlier versions of this page gave 2 October 2026 for the Gemini API; that is not what Google's page says today.

### Deep Think - a gated mode, not a tier you can call

Deep Think is easy to mistake for a fourth tier alongside Flash and Pro. It is not. **Gemini 3 Deep Think** is a parallel-reasoning mode - the model explores multiple hypotheses simultaneously - that is generally available *in the Gemini app to Google AI Ultra subscribers only*. Gemini API access exists solely through an early-access programme that researchers, engineers, and enterprises must apply to. You cannot pick it from the model list and start billing against it.

Its current published figures come from Google's 12 February 2026 upgrade post: 48.4% on Humanity's Last Exam without tools, 84.6% on ARC-AGI-2, a Codeforces Elo of 3455, and IMO 2025 gold-medal-level performance. Several secondary write-ups still quote 41.0% and 45.1% - those are the December 2025 launch numbers, not the current ones. No Deep Think refresh had shipped as of 25 October 2026; this was not rechecked on 31 December.

### Omni - the family generates video, it does not just watch it

**Gemini Omni** was announced at I/O on 19 May 2026 and is a distinct tier, not a Flash variant: text, image, audio, or video in, and **video with native audio out**, with conversational multi-turn editing. **Gemini Omni 1.1 Flash** (`gemini-omni-1.1-flash`) shipped on 27 August 2026, adding first/last-frame interpolation, scene extension in 10-second increments to 40 seconds total, resolution control up to 4K, and a 360p draft mode roughly 60% faster at about a third of the cost - cheap iteration before an upscale. **Gemini Omni 1.2 Flash** (`gemini-omni-1.2-flash`) has been GA since 5 November 2026, with video of up to 15 seconds per generation, better character consistency across up to six reference images, and what Google calls "30% lower video output pricing ($12.00 per 1M tokens)". Since 10 December 2026 `gemini-omni-1.1-flash` is deprecated: requests to it route to `gemini-omni-1.2-flash` at Omni 1.2 Flash rates. The older `gemini-omni-flash-preview` endpoint is marked shut down on the deprecations page with a date of 22 October 2026, not the 30 September this page gave earlier, and the page now names `gemini-omni-1.2-flash` as its replacement. Consumer access runs through Google Flow for AI Plus, Pro, and Ultra, scene extension in the Gemini app, and free Remix in YouTube Shorts.

### Cyber models - variants you cannot simply buy

Alongside 3.8 Flash on 2 September 2026, Google announced **Gemini 3.8 Flash Cyber**, a cybersecurity-specialised variant for autonomous vulnerability discovery, security research, and automated patching, paired with Google's CodeMender remediation agent. It is not publicly available. Access runs through the new **Fairwind Program**, which gives prioritised access to vetted government authorities, critical infrastructure operators, and maintainers of widely used software. Google DeepMind's programme page sets the terms: applicants must show "a proven track record of ethical operations and research"; participants may grant access only to internal cybersecurity, incident-response, or penetration-testing teams and must enforce phishing-resistant MFA; and partners "may not share, redistribute, or sell access" to the model. Google does not say whether Fairwind participants call it through the ordinary Gemini API, but it does state that zero data retention is available when the model is accessed through the Gemini Enterprise Agent Platform. See [Google ships Gemini 3.8 Flash and a gated cybersecurity variant](/news/gemini-3-8-flash-cyber/).

Carbon, Neon and Helium each now have an allowlisted cyber variant on Google Cloud. `gemini-4-carbon-cyber-permissive` came with Carbon. `gemini-4-neon-cyber-permissive` has been GA since 23 November 2026 for workloads "approved through the Fairwind Program allowlist", on the global endpoint and in the US and EU multi-regions. `gemini-helium-cyber-permissive` has been GA since 23 December 2026 "with short-term availability through the Fairwind Program allowlist", only on the global and US endpoints.

**Gemini Titanium** sits above them. Google DeepMind introduced it on 16 December 2026 as "our frontier cybersecurity model with state-of-the-art performance for cyber defense", priced at $6 per million input tokens and $30 output. You cannot reach it through ordinary Fairwind. Access runs through **Fairwind Beacon**, a new, more tightly governed tier of the programme: "Access to Fairwind Beacon is limited to vetted organizations that meet eligibility and security standards", namely critical infrastructure operators, allied governments, and authorised red-team and security research providers. Google says additional select partners, government agencies and critical infrastructure providers will reach it in Gemini for business via API "as the rollout progresses". No model ID and no context window are published, and none of the December entries in the Google Cloud release notes mentions Titanium. Google's claims, none independently reproduced: 140 previously unknown vulnerabilities found in Chromium, and, according to Mandiant, a program rebuilt "nearly 99.05%" byte-for-byte against under 1% for Google's previous cyber model. A jump of that size needs an independent check before it is relied on.

**Ordinary models refuse more cryptanalysis work since 27 December 2026.** Google DeepMind is "rolling out safeguards on our latest Gemini models (presently Carbon and Neon)" against requests that would weaken widely used cryptography, and will say so explicitly in its Generative AI Prohibited Use Policy. Google expects the guardrails to "affect a limited number of very specific requests" and says they "can occasionally result in unnecessary refusals". Security teams building on Carbon or Neon should test for them.

**A copy of Gemini 4 code was taken in December 2026.** Alphabet reported under Item 1.05 of a Form 8-K (date of report 24 December 2026, signed 29 December) that an attacker who exploited a vulnerability involving an employee credential obtained copies of code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon from a standalone cloud testing environment on 24 and 25 December. Alphabet says it sees no sign of model tampering or of access to customer, user or training data, and that products run normally. The filing does not say whether model weights were among what was copied. See [AI security incidents, late December 2026](/news/ai-security-incidents-late-december-2026/).

### Live and speech - the voice stack

Google rebuilt its real-time voice line in September 2026 and again in December 2026. Each step replaces a model that many voice agents still call, and some of the old previews now have shutdown dates.

- **Gemini 3.8 Live** (`gemini-3.8-live`) and **Gemini 3.8 Live Extended Thinking** (`gemini-3.8-live-extended-thinking`) reached **general availability on 15 September 2026**. Both are audio-to-audio models on the Live API: 3.8 Live was Google's default for low-latency voice agents, with interleaved reasoning and asynchronous function calling on by default; the Extended Thinking variant adds background reasoning during the conversation. Paid-tier pricing is **$0.75 per MTok text / $3.00 audio input and $4.50 text / $12.00 audio output**. On 24 September Google added **Live Avatar** - lip-synced, near-real-time video of a visual persona paired with 3.8 Live - available in Gemini Enterprise. The models page now files 3.8 Live as previous generation, and the deprecations page names `gemini-live-1` as its replacement, with no shutdown date.
- **Gemini 4 Live** (`gemini-4-live`, 2 December 2026) "unifies fast default dialogue and deeper background reasoning on one endpoint", at 3.8 Live's token prices with higher paid-tier rate limits. **Gemini Live 1** (`gemini-live-1`) has been GA on the free and paid tiers since 16 December 2026, on the Live Interactions API and `BidiGenerateContent`, and the pricing page lists it at the same token prices as 3.8 Live and 4 Live. `gemini-4-live` "remains active with no announced shutdown date for existing BidiGenerateContent integrations". **Gemini Live Duplex 1** (`gemini-live-duplex-1`), released on `v1beta` the same day, is billed by session time ($0.09 a minute for audio) rather than by token. The deprecations page names `gemini-live-1` as the replacement for `gemini-3.1-flash-live-preview` (no shutdown date) and for `gemini-2.5-flash-native-audio-preview-12-2025`, which **shuts down on 31 March 2027**.
- **Gemini 3.8 Flash TTS** (`gemini-3.8-flash-tts`) and **Gemini 3.8 Flash-Lite TTS** (`gemini-3.8-flash-lite-tts`) reached **GA on 22 September 2026**, together with a new Voices endpoint (`/v1beta/voices`), voice design from text prompts, voice replication **with consent verification**, and a library of 150+ prebuilt and custom voices. They replace `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts` and `gemini-2.5-pro-preview-tts`, all three of which **shut down on 30 January 2027**. From 1 January 2027 the pricing page lists 3.8 Flash TTS at $1.00 per MTok text input and $18.00 audio output (it was $0.50 and $9.00), and 3.8 Flash-Lite TTS at $1.00 and $12.00 (it was $0.50 and $6.00).
- **Gemini 3.5 Transcribe** (`gemini-3.5-transcribe`) and **Gemini 3.5 Transcribe Live** (`gemini-3.5-transcribe-live`) reached GA on 26 August 2026 as dedicated speech-to-text models: 85+ languages, speaker diarization, word-level timestamps, and custom vocabulary biasing up to 1,000 terms; the Live variant streams over WebSockets. Since 10 December 2026 **Gemini Transcribe 1** (`gemini-transcribe-1`) and **Gemini Transcribe Live 1** (`gemini-transcribe-live-1`) are their drop-in upgrades. Transcribe 1 costs $1.25 per MTok audio input and $7.50 text output, which Google calls 37% lower than 3.5 Transcribe's $2.00 / $12.00 (arithmetic: 37.5%). The 3.5 models have no shutdown date.

### Antigravity Agent - a managed agent with a breaking tool change

The Gemini API's managed coding agent moved to **`antigravity-preview-09-2026`** on 17 September 2026. The previous `antigravity-preview-05-2026` was shut down on 5 October 2026. Integrations that only read final output on a remote sandbox just change the agent string; anything that runs tools locally or parses `function_call` steps must be rewritten, because the built-in tools were renamed (`write_file` became `write_to_file` and `replace_file_content`, `read_file` became `view_file`), parameters switched to PascalCase, file edits now use line-range replacement, and dedicated `find_by_name` and `grep_search` tools were added.

### Deep Research agent - one version retired

The Deep Research agent `deep-research-pro-preview-12-2025` was deprecated on 8 October 2026 with a shutdown date of 23 October 2026. The replacements are `deep-research-preview-04-2026`, which Google describes as "designed for speed and efficiency", and `deep-research-max-preview-04-2026`, for "maximum comprehensiveness". On 25 October the deprecations page still listed the old agent without the grey shading it uses for models already shut down, so whether the endpoint has stopped answering was not confirmed; plan as if it has.

### Task-specific models on the same API

The tiers above are the general-purpose models, but the Gemini API catalogue is wider. Image generation runs on **Nano Banana Pro** (`gemini-3-pro-image`) and, since 6 October 2026, **Nano Banana 2.1** (`gemini-nano-banana-2.1`, GA), an update to Nano Banana 2 that adds wide and panoramic aspect ratios (1:4, 4:1, 1:8, 8:1) at 1K, 2K and 4K. Its paid-tier price is $1.50 per MTok input, $7.50 text output and $30.00 image output, which the pricing page converts to $0.0336 per 1K image, $0.0504 per 2K and $0.113 per 4K. Since 8 December 2026 **Nano Banana 3** (`gemini-nano-banana-3`) is GA on the paid tier only, with native alpha transparency, layer decomposition and output up to 8K. It has the same $30.00 per MTok image output rate, which the pricing page converts to $0.113 per 4K image and $0.3402 per 8K image. Nano Banana 2.1 "remains available with no announced shutdown date". **Nano Banana 2** (`gemini-3.1-flash-image`) was deprecated on 6 October with no shutdown date announced, and the deprecations page now names `gemini-nano-banana-3` as the replacement for it and for **Imagen 4**, which was shut down on 17 August 2026. The **Veo 3.1** preview IDs (`veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview`, `veo-3.1-lite-generate-preview`) are marked shut down as of 22 October 2026, and the deprecations page now names `gemini-omni-1.2-flash` as the replacement, so Omni 1.2 Flash is the Gemini API's video model. For music, **Lyria 4** (`lyria-4`) has been GA since 15 December 2026 on the paid tier only, at $0.10 per request, "including each edit turn". **Lyria 3.5** (`lyria-3.5`, GA 3 September 2026, full-length songs as 44.1 kHz stereo from text and image input) is now labelled previous generation, as is Lyria 3 Pro. **Lyria RealTime** (`lyria-realtime-exp`) and the Live Music API (`BidiGenerateMusic`) were shut down on 15 December 2026 with no automatic rerouting, so anything still calling them fails; Google points to `lyria-4`, `lyria-3.5` or `lyria-3-clip-preview` for non-real-time music and names no real-time replacement. Alongside them sit **Gemini Embedding 2** for retrieval, and **Gemini Robotics ER 2** for embodied reasoning. Since 27 October 2026 Robotics ER 2 is also "available in public preview on the Gemini platform" on Google Cloud, through Model Garden as `gemini-robotics-er-2-preview`; Google describes it as "a robot's high-level brain" that combines "spatial and temporal video understanding with long-horizon planning", reports 91.3% accuracy at pinpointing the video frame of a critical event (its own figure), and publishes no price in the announcement. The Gemini API pricing page lists `gemini-robotics-er-2-preview` at $1.00 input and $5.00 output per MTok through 31 December 2026 and at $2.00 and $10.00 from 1 January 2027, with context caching up from $0.10 to $0.20 and cache storage from $0.50 to $1.00 per MTok per hour. Batch is half the Standard input, output and caching rates. `gemini-robotics-er-2-streaming-preview` doubled the same way, to $2.00 input and $10.00 output. Google DeepMind's **Genie 4** world model, announced the same day for "a limited group of trusted testers", has been GA on the paid tier of the Gemini API since 19 November 2026 as `genie-4`. It streams interactive 24 fps video with stereo audio on the Interactions API, at $1.50 per MTok input, $9.00 text output and $17.50 video output, and it is not on the Free tier. Several of these carry preview labels; check the models page for the current status of any you intend to ship on.

### Gemma - Google's open-weight family

Gemma is a separate, smaller open-weight family, not a self-hostable Gemini, but it is the answer when Gemini's hosted-only model is the obstacle. **Gemma 4** arrived on 2 April 2026 in E2B, E4B, 26B A4B (mixture-of-experts), and 31B dense sizes, with a unified **Gemma 4 12B** added on 3 June 2026. Context runs to 128K on E2B and E4B and 256K on the 12B, 26B, and 31B. All sizes handle text and image; E2B, E4B, and 12B also handle audio. The 12B uses a unified, encoder-free architecture and runs locally on a laptop with 16GB of VRAM or unified memory.

The headline is the licence. **Gemma 4 is Apache 2.0**, replacing the bespoke Gemma Terms of Use that governed Gemma 3 - a real liberalisation, and the thing to check if you evaluated Gemma before April 2026 and ruled it out on licensing. Google also ships specialised variants including EmbeddingGemma, ShieldGemma 2, DiffusionGemma, FunctionGemma, PaliGemma, and RecurrentGemma.

## What it costs

Gemini API rates, per million tokens, paid tier, as published on the pricing page on 31 December 2026 (the Helium, Hydrogen, Flash, TTS and Robotics ER 2 rows rechecked on 1 January 2027):

| Model | Model ID | Status | Input / output per MTok |
|---|---|---|---|
| Gemini 4 Carbon | `gemini-4-carbon` | GA, 10 Nov 2026 (paid tiers only) | $4.00 / $20.00 since 1 Dec 2026 (introductory $2.00 / $10.00 ended 30 Nov) |
| Gemini 4 Neon | `gemini-4-neon` | GA, 18 Nov 2026 (paid tiers only) | $3.00 / $15.00 |
| Gemini Helium | `gemini-helium` | GA, 18 Dec 2026, free and paid tiers; succeeds Hydrogen | $1.50 / $7.50 |
| Gemini 4 Hydrogen | `gemini-4-hydrogen` | GA, 12 Nov 2026, all tiers; no shutdown date | $1.50 / $7.50, flat across the 1M context |
| Gemini 4 Argon | `gemini-4-argon` | Deprecated 15 Dec 2026; existing projects routed to `gemini-4-carbon` at Carbon rates, new projects blocked | no longer listed (was $4.00 / $20.00 from 1 Dec 2026) |
| Gemini 3.8 Flash | `gemini-3.8-flash` | GA, 2 Sep 2026 | $1.50 / $7.50 since 1 Jan 2027 (introductory $0.75 / $3.75 ended 31 Dec 2026) |
| Gemini 3.7 Flash | `gemini-3.7-flash` | Deprecated 8 Oct 2026; requests routed to `gemini-3.8-flash` | no longer listed |
| Gemini 3.6 Flash | `gemini-3.6-flash` | GA, 21 Jul 2026; no shutdown date on the Gemini API (Google Cloud: new and inactive projects blocked since 19 Nov 2026, shutdown 28 Jan 2027) | $1.50 / $7.50 since 1 Jan 2027 (introductory $0.75 / $3.75 ended 31 Dec 2026) |
| Gemini 3.5 Flash | `gemini-3.5-flash` | Deprecated 8 Oct 2026; requests routed to `gemini-3.6-flash` | no longer listed (was $1.50 / $9.00) |
| Gemini 3.1 Pro | `gemini-3.1-pro-preview` | Preview, 19 Feb 2026 | $2.00 / $12.00 up to 200K tokens; $4.00 / $18.00 above |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | GA, 21 Jul 2026 | $0.30 / $2.50 |
| Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite` | GA, 7 May 2026 | $0.25 text/image/video, $0.50 audio / $1.50 |
| Gemini Omni 1.2 Flash | `gemini-omni-1.2-flash` | GA, 5 Nov 2026; `gemini-omni-1.1-flash` routed to it since 10 Dec 2026 | $1.50 / $9.00 text out, $12.00 video out |
| Gemini Live 1 | `gemini-live-1` | GA, 16 Dec 2026, free and paid tiers | $0.75 text, $3.00 audio / $4.50 text, $12.00 audio |
| Gemini 4 Live | `gemini-4-live` | Released 2 Dec 2026 | $0.75 text, $3.00 audio / $4.50 text, $12.00 audio |
| Gemini 3.8 Live | `gemini-3.8-live` | GA, 15 Sep 2026; previous generation, no shutdown date | $0.75 text, $3.00 audio / $4.50 text, $12.00 audio |
| Gemini Transcribe 1 | `gemini-transcribe-1` | Released 10 Dec 2026 | $1.25 audio / $7.50 text |
| Gemini 3.8 Flash TTS | `gemini-3.8-flash-tts` | GA, 22 Sep 2026 | $1.00 text / $18.00 audio since 1 Jan 2027 ($0.50 / $9.00 through 31 Dec 2026) |
| Gemini 3.8 Flash-Lite TTS | `gemini-3.8-flash-lite-tts` | GA, 22 Sep 2026 | $1.00 text / $12.00 audio since 1 Jan 2027 ($0.50 / $6.00 through 31 Dec 2026) |
| Gemini Robotics ER 2 | `gemini-robotics-er-2-preview` | Preview | $2.00 / $10.00 since 1 Jan 2027 (was $1.00 / $5.00) |
| Gemma 4 | open weights | GA, Apache 2.0 | Free, including on the Gemini API |

Notes on the Gemini 4 rows: cached input is $0.20 per MTok on Carbon, $0.15 on Neon and $0.075 on Helium and Hydrogen, through implicit caching only, because explicit caching is not supported. Carbon and Neon are not offered on the Free tier. Batch and Flex are half the Standard rate. Priority is $7.20 / $36.00 on Carbon, $5.40 / $27.00 on Neon and $2.70 / $13.50 on Helium.

**Cache writes cost extra from 12 January 2027.** The pricing page says: "Starting January 12, 2027, cache writes on all Gemini 4 models cost 1.25x your service tier's base input rate." The notice does not list the models. Google's models page lists Carbon, Neon, Helium and Hydrogen under "All Gemini 4 models", together with Live 1, Live Duplex 1, 4 Live and 4 Live Translate, and the caching guide says "Caching behavior and pricing do not change for Gemini 3 or earlier models", so 3.6 and 3.8 Flash are not affected. Cached reads keep their 95% discount, with a default minimum time to live of 5 minutes. Arithmetic at the Standard tier: a cache write will cost $5.00 per MTok on Carbon, $3.75 on Neon and $1.875 on Helium or Hydrogen. Google publishes no cache-write price per model; these figures are 1.25 times each model's input price. From that date the first call that writes a prefix costs 25% more than an uncached call (arithmetic), so workloads with little cache reuse will pay more. Google adds: "You can opt out of cache writes ahead of time." Since 4 December 2026 Gemini 4 models can also keep evicted implicit cache prefixes on encrypted SSD for up to 12 hours with no storage fee; projects with an approved zero data retention exception stay on in-memory caching.

**Routed is not the same as unchanged.** Arithmetic from this table: a caller still sending `gemini-3.5-flash` now lands on a model the table lists at $1.50 / $7.50 since 1 January 2027 ($0.75 / $3.75 before that) instead of the $1.50 / $9.00 it listed for 3.5 Flash, and on a model with different behaviour. For the routings from 1 December onwards Google says the request is billed at the new model's rates: the deprecations page says so for 2.5 Pro, 2.5 Flash and Argon, and the release notes of 5 November and 10 December say so for Omni 1.1 Flash. For the October routings of 3.5 and 3.7 Flash it does not say, so check the invoice rather than assume. In every case re-run your evaluations, because the model behind the ID has changed.

**The Flash price doubled on 1 January 2027.** The $0.75 / $3.75 rate on 3.6 and 3.8 Flash was introductory and ran to 31 December 2026. Since 1 January 2027 the pricing page lists $1.50 / $7.50, with cached input at $0.15 instead of $0.075 and cache storage at $1.00 per million tokens per hour instead of $0.50. 3.6 and 3.8 Flash now have the same input and output prices as Hydrogen and Helium, but their cached input costs twice as much, $0.15 against $0.075 (arithmetic). Calls to `gemini-2.5-pro` route to 3.8 Flash at 3.8 Flash rates, so routed 2.5 Pro traffic took the same step. Gemini 3.5 Flash, which was *more* expensive than the newer Flash models, is now deprecated and routed to 3.6 Flash.

On the consumer side, Google restructured its subscriptions at I/O on 19 May 2026: it added a second AI Ultra level with 5x AI Pro's usage limits and 20 TB of storage, and cut the top AI Ultra plan's price. Google's I/O post gives those as round numbers - a new "$100" tier and the top plan "from $250 to $200" - while the US list prices on Google's own subscriptions page were $99.99 and $199.99/month when last read from the US. The page serves local prices; on 31 December 2026 it served euro prices to our fetch, so the US figures were not rechecked. Below those sit a free tier, Google AI Plus, and Google AI Pro; independent outlets report Plus at $4.99/month with 400 GB (cut from $7.99 and 200 GB on 8 June 2026) and Pro at $19.99/month with 5 TB, so treat those two numbers as secondary-verified.

What matters architecturally is the gating, and Google's subscriptions page states it directly. As read on 31 December 2026: the free tier gets automatic model selection with no model named (Google's Helium post says free users get Helium that way when it fits the prompt), Plus gets Helium and limited Omni Flash in the Gemini app, Pro gets Helium, Neon and Omni Flash in the Gemini app and Carbon in AI Mode in Google Search, and Ultra gets the highest access to Helium, Neon and Carbon. Omni video generation reaches down to Plus through Flow credits (200 on Plus, 1,000 on Pro, 10,000 or 25,000 on Ultra).

## How to access it and how it fits

You reach the same underlying models through several surfaces, chosen by who you are and what you are building.

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Try</span>
    <span class="bz-flow-step-name">Gemini app</span>
    <span class="bz-flow-step-desc">Consumer chat interface. No code. Good for testing prompts and multimodal input by hand.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Prototype</span>
    <span class="bz-flow-step-name">Google AI Studio</span>
    <span class="bz-flow-step-desc">Browser development environment. Tune prompts, generate an API key, export starter code.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Build</span>
    <span class="bz-flow-step-name">Gemini API</span>
    <span class="bz-flow-step-desc">Direct HTTP and SDK access for developers. Fastest path from a key to a working call.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Deploy</span>
    <span class="bz-flow-step-name">Gemini Enterprise Agent Platform</span>
    <span class="bz-flow-step-desc">Google Cloud's production platform, renamed from Vertex AI in April 2026. Regional infrastructure, governance, and enterprise controls.</span>
  </div>
</div>

The Gemini API through Google AI Studio suits a solo developer who wants a key and a quick integration. The Gemini Enterprise Agent Platform - the April 2026 rename of Vertex AI, covered in full at [Google Vertex AI](/tools/google-vertex-ai/) - suits teams that need regional data controls, identity and access management, and production reliability. Google Cloud's Gemini model pages now live under `docs.cloud.google.com/gemini/platform/`; the older `docs.cloud.google.com/gemini-enterprise-agent-platform/` model addresses answer with a permanent redirect there (checked 31 December 2026), while the release notes stay at the old path. The Gemini API documentation moved too: the `ai.google.dev/gemini-api/docs/` changelog, pricing, deprecations and models pages redirect to `aistudio.google.com/docs/`. The consumer app and the developer API keep the Gemini name. Both surfaces call the same model tiers. You choose the surface, not a different model.

Where it sits in a stack: Gemini is the reasoning and generation layer. Your application sends structured or mixed-media input, the model returns text, structured output, or video, and your code handles storage, retrieval, and orchestration around it. It plays the same architectural role that GPT or Claude does in a typical build. See the wider picture in the [LLM landscape for 2026](/comparisons/llm-landscape-2026/).

## Compared to the alternatives

All three families are frontier multimodal models with large context windows. The differences that matter in practice are the access surfaces, the cloud you are already on, and the tooling around each.

| | Google Gemini | Anthropic Claude | OpenAI GPT | Amazon Nova |
|---|---|---|---|---|
| **Vendor** | Google DeepMind | Anthropic | OpenAI | Amazon |
| **Native cloud** | Gemini Enterprise Agent Platform (ex-Vertex AI) | Amazon Bedrock, others | Azure, OpenAI API | AWS Bedrock |
| **Multimodal** | Text, image, audio, video in; video with audio out via Omni | Text, image | Text, image, audio | Text, image, video |
| **Open-weight sibling** | Gemma 4, Apache 2.0 | none | none | none |
| **Consumer app** | Gemini app | Claude app | ChatGPT | none direct |
| **Best fit** | Google Cloud teams, video and audio work, cheap high-volume Flash-Lite | Long-form reasoning, coding | Broad ecosystem, tooling | AWS-native builds |

Treat this table as a starting point for a shortlist, not a verdict. Model rankings shift with each release - Google alone shipped three Flash models between July and September 2026 - so benchmark the current tiers on your own workload before committing. Compare [Claude](/tools/claude-anthropic/) and the Azure-hosted GPT option in [Azure OpenAI](/tools/azure-openai/) alongside Gemini.

## When not to use it

Gemini is not always the right call.

- **You are standardised on AWS with no Google Cloud footprint.** If your data, identity, and networking all live in AWS, a model served through [Amazon Bedrock](/tools/amazon-bedrock/) or [Amazon Nova](/tools/amazon-nova/) keeps traffic and governance in one place.
- **You need a fully self-hosted or open-weights model.** The hosted Gemini models are proprietary. Google's own answer is Gemma 4 - Apache 2.0 since 2 April 2026, five sizes from E2B to a 31B dense model, free to download and run - but it is a smaller, separate family, not a self-hosted Gemini. If you need frontier-tier capability on your own hardware, Gemini is not the family.
- **You are starting a new project on Gemini 2.5.** Since 1 December 2026 `gemini-2.5-pro` and `gemini-2.5-flash` route to other models, and `gemini-2.5-flash-lite` is open only to prior users; start on Helium or 3.5 Flash-Lite instead, the two models Google's models page names for new projects.
- **Your compliance process bars preview endpoints and you want the Pro tier.** The Pro tier is only available as `gemini-3.1-pro-preview`. If preview status is a blocker, the GA options at the top end are Gemini 4 Carbon and Neon.
- **You need Deep Think or a cyber model on ordinary commercial terms.** Deep Think is an AI Ultra subscription feature with API access by application only; the cyber variants are restricted to Fairwind Program participants, and Titanium to the stricter Fairwind Beacon tier. None of them is something you can procure by adding a credit card.
- **Your task is narrow and small.** A frontier multimodal model is overkill for simple classification or extraction that a small specialised model - or a Gemma 4 E2B running locally - handles at a fraction of the cost.
- **You cannot send data to a third-party API.** If regulation forbids sending inputs off-premises, a hosted API of any vendor is a poor fit.

Match the tier to the task even when Gemini is the right family. Flash-Lite for high volume, Helium for most agentic and coding work, Neon or Carbon for the hardest work you can reach through the API. Since 1 January 2027 3.8 Flash costs the same per input and output token as Helium, with cached input at twice the price, so keep a workload on it only if your own evaluations favour it. Paying Carbon rates for a Flash-Lite job wastes money.

## Further reading

- [Foundation models](/glossary/foundation-models/): what a general-purpose pretrained model is and why tiers exist.
- [What is an LLM](/glossary/llm/): the language model concepts behind every tier of Gemini.
- [Google Vertex AI](/tools/google-vertex-ai/): the enterprise surface and what the April 2026 rename to Gemini Enterprise Agent Platform changed.
- [Google ships Gemini 3.8 Flash and a gated cybersecurity variant](/news/gemini-3-8-flash-cyber/): the 2 September 2026 release and the Fairwind Program.
- [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/): the November and December 2026 tiers, the Argon routing and the cache-write charge.
- [Google I/O 2026](/news/google-io-2026/): where Gemini Omni, agentic Search, and the subscription restructure were announced.
- [Claude by Anthropic](/tools/claude-anthropic/): the closest comparable frontier family, useful for a side-by-side trial.
- [The LLM landscape in 2026](/comparisons/llm-landscape-2026/): how Gemini, GPT, and Claude compare across the market.
- [Gemini API models](https://aistudio.google.com/docs/models): the current, authoritative list of model versions and identifiers.

## Sources

- Gemini API models (fetched 31 December 2026; rechecked 1 January 2027): https://aistudio.google.com/docs/models - current model list, model IDs, and status labels, including Argon as deprecated and 3.8 Live, 3.5 Transcribe and Lyria 3.5 as previous generation; on 1 January 2027, Helium under "All Gemini 4 models", 3.8 and 3.6 Flash as previous-generation Flash models, "Gemini Helium or 3.5 Flash-Lite" for new projects, and no 3.5 Pro. The former ai.google.dev/gemini-api/docs/ addresses redirect here.
- Gemini API pricing (fetched 31 December 2026; Helium, Hydrogen, 3.6 Flash, 3.8 Flash, 3.8 Flash TTS, 3.8 Flash-Lite TTS and Robotics ER 2 rows and the cache-write notice rechecked 1 January 2027): https://aistudio.google.com/docs/pricing - per-MTok rates for Carbon, Neon, Helium, Hydrogen and the Flash, Pro, Flash-Lite, Omni 1.2, Live, Transcribe and Genie 4 models by tier, the 1 January 2027 Flash price step, the cache-write charge from 12 January 2027, Nano Banana 2.1 and Nano Banana 3 image pricing, and Lyria 4 at $0.10 per request.
- Gemini API deprecations (fetched 31 December 2026; rechecked 1 January 2027 for `gemini-helium` in the "Gemini 4 models" table and `gemini-3.1-pro-preview` under preview models): https://aistudio.google.com/docs/deprecations - the Argon routing to Carbon from 15 December 2026, the 2.5 Pro and 2.5 Flash routing from 1 December 2026 with the grounding billing change, 2.5 Flash-Lite not deprecated, Hydrogen and 3.6 Flash with no shutdown date, the Omni 1.1 Flash routing from 10 December 2026, the Lyria RealTime shutdown on 15 December 2026, the TTS preview shutdowns on 30 January 2027 and the 2.5 native-audio preview on 31 March 2027, the 3.7 Flash and 3.5 Flash routing with no shutdown, `gemini-3.1-flash-image` deprecated with no shutdown date, `deep-research-pro-preview-12-2025` on 23 October 2026, the `gemini-omni-flash-preview` and Veo 3.1 preview shutdowns on 22 October 2026, `antigravity-preview-05-2026` on 5 October 2026, `gemini-2.5-flash-image` on 15 March 2027 and `gemini-3.1-flash-lite` on 7 May 2027, and the Live, TTS, image and video replacement mappings.
- Gemini API context caching guide (fetched 1 January 2027), for the 1.25x cache-write charge on "all Gemini 4 models" from 12 January 2027 and "Caching behavior and pricing do not change for Gemini 3 or earlier models": https://aistudio.google.com/docs/caching
- Gemini API release notes (fetched 31 December 2026): https://aistudio.google.com/docs/changelog - dated entries for Helium (18 December), Live 1 and Live Duplex 1 (16 December), the Argon routing, Lyria 4 and the Lyria RealTime shutdown (15 December), the cache-write charge (11 December), Transcribe 1 and the Omni 1.1 routing (10 December), Nano Banana 3 (8 December), durable implicit caching (4 December), Gemini 4 Live (2 December), the end of the Carbon and Argon introductory price (1 December), Genie 4 (19 November), Neon (18 November), Omni 1.2 Flash (5 November), the 2.5 Pro and 2.5 Flash deprecations (2 November), Gemini 4 Argon GA (13 October), the 3.7 Flash, 3.5 Flash and Deep Research deprecations (8 October), Nano Banana 2.1 (6 October), 3.8/3.7/3.6 Flash, 3.5 and 3.1 Flash-Lite, Omni 1.1 Flash, 3.5 Transcribe (26 August), Lyria 3.5 (3 September), 3.8 Live (15 September), Antigravity 09-2026 (17 September), the Gemini 2.5 access restriction (18 September), and 3.8 Flash TTS / Flash-Lite TTS (22 September).
- Google, "Introducing Gemini 4 Neon", Koray Kavukcuoglu, 18 November 2026, last updated 23 November 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ - price, context, placement between Carbon and Hydrogen, the 32% cost-per-task claim and the benchmark figures.
- Google, "Introducing Gemini Helium", Koray Kavukcuoglu, 18 December 2026, updated 23 December 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ - price, the minimal thinking level, Helium as the Gemini agent's default, free-tier access through automatic model selection, and the benchmark figures.
- Google, "Advancing frontier cyber defense with Gemini Titanium", 16 December 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/ - price, Fairwind Beacon access and the vendor claims.
- Google DeepMind, "Dedicated cryptanalysis safeguards for Gemini", 27 December 2026: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/
- Google Cloud, Gemini Enterprise Agent Platform release notes (entries of 18 and 23 November and 18 and 23 December 2026, fetched 31 December 2026): https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes - Neon and Helium GA on Google Cloud and the Neon and Helium cyber variants.
- Google Cloud, model versions and lifecycle (fetched 31 December 2026): https://docs.cloud.google.com/gemini/platform/models/model-versions - Argon's "October 13, 2027 or later", the 28 January 2027 date for 3.6 and 3.7 Flash, and the 20 October 2026 date for the 2.5 models.
- Google Cloud, "Scaling the Gemini agent for every business", Thomas Kurian, 9 December 2026: https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent
- Google Cloud, Agent Platform pricing (fetched 31 December 2026): https://cloud.google.com/model-garden/pricing - Carbon, Neon, Helium and Hydrogen prices on global and non-global endpoints.
- Google, "Introducing Gemini 3.8 Live with Live Avatar", 24 September 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-with-live-avatar/
- Gemini 3.8 Flash and 3.8 Flash Cyber announcement, 2 September 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/
- The Fairwind Program: https://blog.google/innovation-and-ai/technology/safety-security/fairwind-program/ - the announcement and CodeMender pairing.
- Google DeepMind, Fairwind Program page: https://deepmind.google/fairwind-program/ - the eligibility groups, the "proven track record of ethical operations and research" vetting standard, and participant obligations.
- Gemini 3.1 Pro announcement, 19 February 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/
- Gemini 3 Deep Think upgrade, 12 February 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/
- Google DeepMind, Gemini Flash: https://deepmind.google/models/gemini/flash/ - general availability and the 1M/64K context figures.
- Google DeepMind, Gemini Pro, earlier the source for 3.1 Pro as the current Pro tier and the "3.5 Pro coming soon" note; on 1 January 2027 this address redirects to https://deepmind.google/models/gemini/, which does not mention 3.5 Pro: https://deepmind.google/models/gemini/pro/
- Google AI subscriptions at I/O 2026: https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/ - the restructure and the rounded Ultra price points.
- Google AI plans and pricing: https://gemini.google/subscriptions/ - list prices, per-tier model access, and Flow credit allowances.
- Gemma 4 model card: https://ai.google.dev/gemma/docs/core/model_card_4 - sizes, parameter counts, context windows, modalities, and the Apache 2.0 licence.
- Gemma 4 12B developer guide, 3 June 2026: https://developers.googleblog.com/gemma-4-12b-the-developer-guide/
- Google Cloud model docs, now under the gemini/platform path: https://docs.cloud.google.com/gemini/platform/models/gemini/3-1-pro
- Google, "Gemini 4 Argon: our next era of frontier intelligence", 30 September 2026, fetched 3 October 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/ - the one million token output limit, the $2/$10 introductory pricing, the 95% cached-input discount, the Fairwind-first rollout, the guardrail-free defender build, and the US government voluntary pre-release access process.
- Google Cloud, "Welcome to Gemini at Work 2026: Introducing the Gemini agent", Thomas Kurian, 8 October 2026, fetched 8 October 2026: https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026 - the Gemini agent, sub-agents, coworker agents, Claude routing and governance features.
- Google, "Gemini 4 Argon: Built to solve your hardest problems", Koray Kavukcuoglu, 13 October 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/ - general availability, surfaces, and the introductory price footnote.
- Google AI for Developers, "What's new in Gemini 4 Argon" (last updated 16 October 2026, fetched 25 October 2026): https://ai.google.dev/gemini-api/docs/latest-model - long decode, thinking levels, caching and the migration checklist. On 31 December 2026 this address redirects to a "Latest Gemini models" hub that no longer mentions Argon.
- Google, "The latest AI news we announced in September 2026", 2 October 2026: https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-september-2026/ - the Gemini 3.8 series line-up alongside Argon.
- Google, "Introducing Gemini 4 Hydrogen for Agentic Workflows", 12 November 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/ - price, context, availability; Google Cloud's developer guide (https://docs.cloud.google.com/gemini/platform/models/guides/gemini-4-hydrogen) for the model ID, thinking levels and endpoints.
- Google, "Gemini 4 Carbon is now available", 10 November 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ - developer availability and the 1 December price.
- Google Cloud, Gemini 3.6 Flash model page (fetched 31 December 2026), for the 19 November 2026 block on new and inactive projects and the 28 January 2027 shutdown: https://docs.cloud.google.com/gemini/platform/models/gemini/3-6-flash
- Google, "Introducing Gemini 4 Carbon", Koray Kavukcuoglu, 28 October 2026: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/
- Google Cloud, "Gemini Robotics Embodied Reasoning 2 is now available on Google Cloud", Carolina Parada and Adrian Jones, 27 October 2026: https://cloud.google.com/blog/products/ai-machine-learning/gemini-robotics-embodied-reasoning-2-is-now-available-on-google-cloud
- Google DeepMind, "Introducing Genie 4", 27 October 2026: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-genie-4/
- U.S. Securities and Exchange Commission, EDGAR, Alphabet Inc., Form 8-K, Item 1.05 (date of report 24 December 2026, signed 29 December 2026; read 2027-01-01): https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm
