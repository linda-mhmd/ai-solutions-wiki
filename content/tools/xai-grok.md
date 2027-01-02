---
title: "xAI Grok"
description: "SpaceX Super Intelligence (SpaceXSI), formerly xAI and now a SpaceX subsidiary, builds the Grok family of large language models, offered through a developer API and a consumer app."
date: 2026-06-29
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-09-25
tags: ["llm", "foundation-models", "api", "frontier-models"]
tool_category: "AI"
related:
  - glossary/llm
  - glossary/foundation-models
  - comparisons/llm-landscape-2026
  - comparisons/claude-vs-chatgpt
  - tools/claude-anthropic
  - tools/azure-openai
  - tools/amazon-bedrock
---

<figure class="bz-figure">
  <img src="/img/enterprise-dark/circuit-board-angled-notext.png" alt="A dark angled circuit board with red traces, representing a frontier model provider." loading="lazy">
  <figcaption>Grok sits at the model layer of your stack, reached through an API rather than run on your own hardware.</figcaption>
</figure>

SpaceXSI (SpaceX Super Intelligence), the company formerly called xAI, builds the Grok family of [large language models](/glossary/llm/). Grok is available two ways: as a consumer chat app and as a developer API that you call from your own applications. If you build software that needs to generate text, hold a conversation, use tools, or work with images and voice, SpaceXSI is one of several [foundation model](/glossary/foundation-models/) providers you can wire into your product. This page explains what Grok is, where it fits among frontier model providers, and how you access it.

**Who you are actually buying from.** xAI is no longer an independent company. SpaceX acquired it in an all-stock deal that closed on 2 February 2026, making xAI a wholly owned subsidiary, and the business was rebranded in July 2026. Press reports at the time called it "SpaceXAI", and this page used to quote an x.ai footer reading "&copy; 2026 SpaceXAI LLC". **The vendor's own pages now use SpaceX Super Intelligence, short form SpaceXSI.** On 1 January 2027 the spacexsi.com home page is titled "SpaceX Super Intelligence", its footer reads "&copy; 2026 SpaceX Super Intelligence LLC", and the privacy policy (last updated 11 December 2026) begins "At SpaceX Super Intelligence LLC ("SpaceXSI", "our", "us" or "we")"; the developer docs are titled "SpaceXSI Docs". This page therefore calls the company SpaceXSI, uses SpaceX Super Intelligence LLC where a contract or another legal act is meant, keeps xAI for the company before the rebrand, and leaves quotes in their source's wording. Other sources still differ: AWS's 19 October 2026 Bedrock announcement says "SpaceXAI", and the Grok Build privacy document (last updated 3 December 2026) says voice chat "runs on Grok Voice with SpaceXAI as an authorized subprocessor". The vendor does not say whether SpaceXAI LLC and SpaceX Super Intelligence LLC are the same entity, and x.ai answered 403 to an automated request on 1 January 2027, so its footer was not re-checked. Press reporting puts xAI's value in the deal at roughly $250bn and the combined entity at around $1.25tn, and SpaceX itself listed on Nasdaq in June 2026; those valuation figures come from secondary sources rather than a filing. The models are still called Grok, and the docs call the developer API the Grok API. The developer documentation has moved: docs.x.ai now 301-redirects to docs.grok.com, and the docs read on 31 December 2026 use `https://api.grok.com/v1` as the base URL in every example, where this page used to give `api.x.ai/v1`. The release notes do not mention the change or say whether `api.x.ai` is retired. The change of name and owner does change your counterparty for procurement, due diligence, and vendor-risk paperwork, so check which legal entity your contract names.

**Cursor is now part of the same group.** On 30 November 2026 the Grok site announced that "In August, SpaceX completed its acquisition of Cursor, bringing the SpaceXSI and Cursor teams under one roof", and that "Cursor becomes the Grok Build desktop app". The post gives no price, terms or exact closing date. Cursor and Grok Build are therefore one product since 30 November 2026; integrations that tag `@Cursor` switch to `@Build` from 7 December 2026. See [Cursor](/tools/cursor-ai/).

## Where Grok sits in your stack

You do not host Grok. SpaceXSI runs the models and exposes them over an HTTP API. Your application sends a request, SpaceXSI runs [inference](/glossary/inference/), and returns a response. This is the same pattern used by other hosted model providers.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Your app</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Backend service</span>
      <span class="bz-arch-chip">Agent or workflow</span>
      <span class="bz-arch-chip-note">Sends prompts, tool calls, and context</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">API layer</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">api.grok.com/v1</span>
      <span class="bz-arch-chip">OpenAI-SDK compatible</span>
      <span class="bz-arch-chip-note">Responses, Voice, and Imagine endpoints</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Model layer</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Grok chat and coding models</span>
      <span class="bz-arch-chip">Image and voice models</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Infrastructure</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">SpaceXSI compute</span>
      <span class="bz-arch-chip-note">Managed by SpaceXSI, not by you</span>
    </div>
  </div>
</div>

## How to access it

There are two front doors.

**Consumer app.** Grok is available as a chat product for end users. This is the fastest way to try the model with no code, useful for evaluating tone and behaviour before you commit to an integration.

**Developer API.** For product work, you use the Grok API. The base endpoint in SpaceXSI's current docs is `https://api.grok.com/v1` (this page gave `https://api.x.ai/v1` until its 31 December 2026 update). According to the official docs, the API is compatible with OpenAI's client library, so you point the OpenAI SDK at the Grok API base URL and pass your API key as a bearer token (the docs' examples read it from `XAI_API_KEY`). That compatibility matters: if your code already targets an OpenAI-style client, switching to Grok is mostly a configuration change rather than a rewrite.

The API groups its capabilities into a few families:

- **Responses API** - generate text, hold conversations, and call functions and tools.
- **Voice API** - text-to-speech, speech-to-text, and real-time voice.
- **Imagine API** - generate and edit images, and generate video from text or images.

### The current models

**Grok 4.7 (`grok-4.7`) is the flagship, released in September 2026 and still the generally available flagship on 1 January 2027.** On 31 December 2026 SpaceXSI's docs described it as "the most capable model we've built"; the models page, updated later that day, recommends Grok 4.7 for text, reasoning and code, "or Grok 5 Beta if your team has beta access", and dedicated models for audio, image and video. It was released on **21 September 2026**, the date on its announcement, and GitHub added it to Copilot the same day. For the launch story, see [Grok 4.7](/news/grok-4-7/). Key facts from the Grok 4.7 overview, as read on 31 December 2026 (on 1 January 2027 its address redirects to the Grok 5 Beta page):

- **500K context window**, text and image input, text-only output, no text output limit, **May 2026 knowledge cutoff**.
- **Same price as Grok 4.6**: $2.00 input / $0.50 cached / $6.00 output per 1M tokens below 200K prompt tokens, and $4.00 / $1.00 / $12.00 above that.
- **Reasoning effort** `low`, `medium`, `high` (default) or `xhigh`.
- **Encrypted reasoning is always returned on the Responses API.** `reasoning.encrypted_content` comes back even when `include` does not ask for it, so pass reasoning items back unchanged in the next turn's `input`. Chat Completions behaviour is unchanged.
- **Caching needs a routing key.** SpaceXSI "highly recommends" setting `prompt_cache_key` (Responses API) or the `x-grok-conv-id` header (Chat Completions), because without it requests land on cache-cold servers and pay full input price.
- Also served on the **US regional endpoint** `https://us.api.grok.com/v1` (formerly given as `us.api.x.ai`) at a 10% premium, which keeps inference in the United States. It is also available through OpenRouter, Vercel and Cloudflare gateways.
- **Grok 4.7 Fast** is the same model on faster infrastructure. SpaceXSI says it "costs 2x the standard token rates, or 1.5x for long-context requests", and lists it at $4.00 / $1.00 cached / $12.00 below 200K prompt tokens and $6.00 / $1.50 / $18.00 above. It is available **only in Grok Build**, billed through your Grok Build plan, not in Grok Build's free tier and not on the public Grok API. This page used to say "only in Cursor and Grok Build"; since 30 November 2026 Cursor is the Grok Build desktop app, so these are one product. The Grok Build docs call Fast "the default speed tier on Premium and higher" and on the legacy Pro, Pro+ and Ultra plans. This page also quoted Cursor describing Grok 4.7 as "jointly trained by Cursor and SpaceXAI"; that Cursor page now redirects to the Grok Build docs, which do not repeat the claim.

Grok 4.6, announced on 12 August 2026, is now the **previous generation, superseded by Grok 4.7**. It remains listed at the same price, and Google made it generally available in Vertex AI Model Garden on 18 September 2026. Like every Grok model, both are closed-weight: you rent them, you cannot download them. This page said on 31 December 2026 that the models page, pricing page and release notes listed no Grok 4.8 and no Grok 5; SpaceXSI announced Grok 5 in beta the same day.

**Grok 5 Beta (`grok-5-beta`), announced 31 December 2026, limited access.** SpaceXSI's post says "We're launching Grok 5 in beta, our new frontier model for coding, engineering, and knowledge work", asks others to apply for the beta and tells enterprise customers to "contact your account team to discuss beta access". The docs, read on 1 January 2027, say "API access is limited to selected enterprise teams during the beta. Teams without access won't see the model." Facts from the Grok 5 Beta docs page (last updated 31 December 2026):

- **576,000-token context window, "covering input and output"**; output limit "128,000 tokens by default (includes reasoning and tool calls)"; text and image input, text output; Responses API only; function calling, web search, X search and code execution.
- **Reasoning effort** `low`, `medium` (default), `high` or `max`. Requests with `n > 1` return a 400 error.
- **List price** $2.00 input / $0.20 cached / $6.00 output per 1M tokens below 256K prompt tokens, and $4.00 / $0.40 / $12.00 from 256K, with 50% off during the beta ($1.00 / $0.10 / $3.00 and $2.00 / $0.20 / $6.00). The post adds that "Long context (1M) will be available at 3x the standard price after the beta period"; the docs' window is 576,000 tokens for now.
- **Size, as SpaceXSI states it:** "a 1.8 trillion parameter looped transformer model, trained on 100 trillion tokens". Closed-weight.
- **Not published:** a knowledge cutoff, a date for general availability, and the model card, which the post calls "upcoming". The release notes, read on 1 January 2027, have no Grok 5 entry; the newest is the 14 December ramp limits.
- **Benchmarks are SpaceXSI's own.** The post's table gives Grok 5 Beta 60 on the Artificial Analysis Intelligence Index v5.1.1, against 65 for Claude Opus 5.6 and 61 for GPT-6.3 Astra (Grok 4.7: 34), and claims that "On real world SpaceX and Tesla engineering benchmarks, Grok 5 exceeds all publicly available models"; those engineering benchmarks are not public, so the claim cannot be checked.

The lineup has one counter-intuitive shape worth knowing before you pick: the older Grok 4.3 has a **larger** context window than the newer 4.5, 4.6 and 4.7, and costs less. Every model also has a two-tier price that roughly doubles once a prompt crosses 200K tokens.

| Model | Context | Input / output per 1M tokens (<200K prompt) | Input / output (&ge;200K prompt) | Notes |
|---|---|---|---|---|
| **grok-4.7** | 500K | $2.00 / $6.00 | $4.00 / $12.00 | Current flagship (September 2026); cached input $0.50 / $1.00 |
| **grok-4.6** | 500K | $2.00 / $6.00 | $4.00 / $12.00 | Previous generation, superseded by Grok 4.7; announced 12 August 2026 |
| **grok-4.5** | 500K | $2.00 / $6.00 | $4.00 / $12.00 | Superseded by 4.6 and 4.7; cached input $0.30, cheaper than 4.6/4.7; GitHub deprecated it across most Copilot experiences on 19 October 2026, with Grok 4.7 as the suggested alternative; x.ai's announcement page is stamped 16 July 2026, though some reports date it to 8 July |
| **grok-4.3** | 1M | $1.25 / $2.50 | $2.50 / $5.00 | Cheapest route to a very long context |
| **grok-4.20-0309** | 1M | $1.25 / $2.50 | $2.50 / $5.00 | Priced as grok-4.3; billed separately as `-reasoning`, `-non-reasoning`, and `-multi-agent` ids |
| **grok-build-0.1** | 256K | $1.00 / $2.00 | $2.00 / $4.00 | **Retired.** "`grok-build-0.1` reached end of life on November 19, 2026 and is no longer served on the API." Was a smaller coding-focused model; SpaceXSI's models page now recommends Grok 4.7 for code |

Figures are from SpaceXSI's own pricing page as of 31 December 2026, where grok-4.7, 4.6, 4.5 and 4.3 are shown and grok-4.20-0309 sits under "Show hidden models"; the grok-build-0.1 prices are the last ones listed, in September 2026. Check that page for the current list before you build, because the lineup changes quickly: three flagship releases (4.5, 4.6, 4.7) landed between July and September 2026, and the next, Grok 5, came only as a limited beta on 31 December 2026. On 1 January 2027 the pricing page also lists `grok-5-beta`.

**Model retirements.** If your code pins `grok-build-0.1`, it has been failing since 19 November 2026; move it to `grok-4.7`. Since 2 November 2026 requests to `grok-imagine-image-quality` **and** `grok-imagine-image-pro` "are now served by `grok-imagine-image-2.0-low`: `grok-imagine-image-2.0` with `quality` set to `low`, at a lower per-image price". No request changes are needed, but you silently get low-quality output, so switch explicitly to `grok-imagine-image-2.0` and pin the `quality` you want.

**Ramp limits (14 December 2026).** "Sudden sharp increases in usage on a model can return a 429 with code `slow_down`." Make sure your retry logic treats that code as a rate limit.

**October changes on the API.** On **14 October 2026** SpaceXSI released **Grok Voice 3.0**: "`grok-voice-3.0` is now available with Speech to Speech, at the same price as Grok Voice 2.0. `grok-voice-latest` now points to `grok-voice-3.0`, so sessions that use the alias are upgraded automatically. The API is unchanged." The same day `grok-voice-2.0` was deprecated, with no end-of-life date given. And `grok-voice-transcribe-1.0` reached **end of life on 2 October 2026**; "All requests to that slug are routed to `grok-voice-transcribe-2.0` at the same price". (This page said in September that 1.0 remained the default for speech-to-text. The release-note entry for Grok Voice Transcribe 2.0, as read on 25 October, says "the default is `grok-voice-transcribe-2.0`", and since 2 October the question is moot.)

**Grok 4.7 was SpaceXSI's frontier text model through October**, and it reached Amazon Bedrock in **AWS GovCloud (US)** on 19 October 2026, per AWS.

**Other September changes on the API.** On 2 September 2026 SpaceXSI announced that **`grok-imagine-image-quality` would retire on 2 November 2026**; this page then gave the lower price as $0.04 against $0.05. The retirement went ahead and also covered `grok-imagine-image-pro`, as described under Model retirements above. The original `grok-imagine-image` (1.0) is not affected. SpaceXSI does not publish a release date for grok-4.3 on its docs page, so treat the ordering above as the catalogue's, not a dated timeline.

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Get a key</span>
    <span class="bz-flow-step-desc">Create an account and generate a Grok API key.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Point your client</span>
    <span class="bz-flow-step-desc">Set the base URL to api.grok.com/v1 in an OpenAI-compatible SDK.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Pick a model</span>
    <span class="bz-flow-step-desc">Choose a Grok model that fits the task, chat, reasoning, or coding.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Send requests</span>
    <span class="bz-flow-step-desc">Call the Responses API with prompts, tools, or images.</span>
  </div>
</div>

## How it compares

Grok is one of four frontier model families you will weigh most often. The others are OpenAI's GPT models, Anthropic's Claude models, and Google's Gemini models. They cover similar ground: text generation, tool use, code, and multimodal input. The differences that matter for a buyer are ecosystem, integration surface, and how each provider is packaged in the clouds you already use.

| | SpaceXSI Grok | OpenAI GPT | Anthropic Claude | Google Gemini |
|---|---|---|---|---|
| **Maker** | SpaceXSI (SpaceX Super Intelligence), formerly xAI, a SpaceX subsidiary | OpenAI | Anthropic | Google DeepMind |
| **Consumer app** | Grok | ChatGPT | Claude | Gemini |
| **API style** | OpenAI-SDK compatible | Native OpenAI SDK | Anthropic SDK | Google SDK |
| **Cloud packaging** | Also via third-party clouds | Azure OpenAI | Amazon Bedrock, others | Google Cloud |
| **Best for** | Teams wanting an OpenAI-style swap-in | Broad ecosystem and tooling | Long-context reasoning work | Google Cloud shops |

The OpenAI-compatible surface is Grok's most practical selling point for engineering teams: you can trial it against existing code with little friction. For a wider view of how the model market fits together, see the [LLM landscape for 2026](/comparisons/llm-landscape-2026/) and the head-to-head on [Claude versus ChatGPT](/comparisons/claude-vs-chatgpt/).

## When not to use it

Grok is not always the right pick.

- **You need a specific cloud's contract and controls.** If your procurement, data residency, or billing has to sit inside one cloud, a model packaged natively there, such as [Azure OpenAI](/tools/azure-openai/) or a model on [Amazon Bedrock](/tools/amazon-bedrock/), may be the cleaner fit.
- **You have standardised on another SDK and ecosystem.** If your team already runs deeply on [Anthropic's Claude](/tools/claude-anthropic/) or another provider, the migration cost can outweigh the benefit of switching.
- **You require a capability Grok does not document.** Match your requirements to the official model and API docs. Do not assume a feature exists.
- **You need open weights or an on-premises deployment.** Every current Grok model is closed-weight and hosted by SpaceXSI. Weights exist only for older generations, published when the company was still xAI (Grok-1 under Apache 2.0 in March 2024, and Grok 2 on Hugging Face in August 2025), which are far behind the current API models. If your requirement is to run the model inside your own perimeter, look at an open-weight family such as [Mistral](/tools/mistral-ai/) instead.
- **Your vendor-risk process is sensitive to ownership changes.** Grok is now built inside SpaceX. If your governance rules care about ultimate parent, jurisdiction, or concentration risk, that is a fresh review rather than a formality.
- **You need reproducible, benchmarked evidence for a regulated use case.** Run your own evaluation against your tasks rather than relying on marketing claims. See [how AI models are evaluated](/guides/how-ai-models-are-evaluated/).

## Further reading

- [What is an LLM?](/glossary/llm/): plain-English explanation of the model type Grok belongs to.
- [What are foundation models?](/glossary/foundation-models/): why hosted models like Grok are a shared base layer.
- [The LLM landscape in 2026](/comparisons/llm-landscape-2026/): where Grok sits among the frontier providers.
- [Claude versus ChatGPT](/comparisons/claude-vs-chatgpt/): a detailed head-to-head of two of Grok's main rivals.
- [How AI models are evaluated](/guides/how-ai-models-are-evaluated/): run your own tests before you commit.
- [SpaceXSI developer documentation](https://docs.grok.com/): the official Grok API docs (docs.x.ai redirects here).
- [SpaceXSI models list](https://docs.grok.com/developers/models): the current, authoritative model lineup, context windows, and pricing.

## Sources

- [SpaceX Super Intelligence](https://spacexsi.com/), fetched 1 January 2027: page title "SpaceX Super Intelligence", footer "&copy; 2026 SpaceX Super Intelligence LLC".
- [SpaceXSI privacy policy](https://spacexsi.com/legal/privacy-policy), last updated 11 December 2026, fetched 1 January 2027: defines "SpaceX Super Intelligence LLC ("SpaceXSI", "our", "us" or "we")".
- [x.ai](https://x.ai/): the former company site; this page used to quote its footer "&copy; 2026 SpaceXAI LLC". It refused automated access on 25 October 2026 and answered 403 on 1 January 2027, so that footer was not re-checked.
- [Introducing Grok 5, SpaceXSI news](https://spacexsi.com/news/grok-5), dated 31 December 2026, fetched 1 January 2027: the beta, list and beta prices, the 1M long-context plan, the 1.8 trillion parameter figure, SpaceXSI's own benchmark table, the upcoming model card.
- [Grok 5 Beta, SpaceXSI docs](https://docs.grok.com/developers/grok-5-beta), last updated 31 December 2026, fetched 1 January 2027: `grok-5-beta`, access limited to selected enterprise teams, 576,000-token context, 128,000-token default output limit, effort levels, prices below and from 256K prompt tokens.
- [SpaceXSI models documentation](https://docs.grok.com/developers/models) (docs.x.ai now 301-redirects to docs.grok.com): Grok 4.7 as "the most capable model we've built" and the model to use for code, checked 31 December 2026 (page last updated 7 December 2026); re-read 1 January 2027 (page last updated 31 December 2026): Grok 4.7 still the model for code and chat, `grok-5-beta` added.
- [Grok 4.7 overview, SpaceXSI docs](https://docs.grok.com/developers/grok-4-7): context, cutoff, pricing, effort levels, encrypted reasoning, Fast variant, the `api.grok.com` and `us.api.grok.com` endpoints, checked 31 December 2026 (page last updated 17 December 2026); on 1 January 2027 the address 307-redirects to the Grok 5 Beta page.
- [Grok 4.7 announcement](https://spacexsi.com/news/grok-4-7): dated 21 September 2026; the original x.ai address 308-redirects here on 1 January 2027.
- [SpaceXSI pricing](https://docs.grok.com/developers/pricing): grok-4.7, 4.6, 4.5 and 4.3 token prices, the hidden grok-4.20-0309 entry, and the 1.1x US regional endpoint multiplier, checked 31 December 2026; re-read 1 January 2027, when it lists `grok-5-beta` although its stamp still says last updated 17 December 2026.
- [This wiki: Grok 4.7](/news/grok-4-7/).
- [SpaceXSI release notes](https://docs.grok.com/developers/release-notes) (fetched 31 December 2026 and 1 January 2027): ramp limits and the 429 `slow_down` code (14 December 2026), `grok-build-0.1` end of life (19 November 2026), the `grok-imagine-image-quality` and `grok-imagine-image-pro` retirement (2 November 2026), Grok Voice 3.0 and the Grok Voice 2.0 deprecation (14 October 2026), `grok-voice-transcribe-1.0` end of life (2 October 2026), Grok 4.7, Grok Voice Transcribe 2.0, and the "SpaceXSI" name.
- [Cursor is now Grok Build, Grok news, 30 November 2026](https://grok.com/news/cursor-is-now-grok-build): SpaceX's August 2026 acquisition of Cursor, the Grok Build desktop app, the `@Build` switch from 7 December.
- [Grok 4.7 in the Grok Build docs](https://docs.grok.com/build/agents-window/models/grok-4-7), checked 31 December 2026: Fast at $4 / $1 / $12 per million tokens, the default speed tier on Premium and higher; target of the old cursor.com model page redirect.
- [AWS What's New, "Grok 4.7 is now available on Amazon Bedrock in AWS GovCloud (US)"](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-bedrock-grok-4-7-govcloud/): 19 October 2026, naming the vendor "SpaceXAI".
- [Grok 4.7 is now available in GitHub Copilot, GitHub Changelog](https://github.blog/changelog/2026-09-21-grok-4-7-is-now-available-in-github-copilot): 21 September 2026.
- [GitHub Copilot models deprecated on October 19, 2026, GitHub Changelog](https://github.blog/changelog/2026-10-19-github-copilot-models-deprecated-on-october-19-2026/), read on 1 January 2027: Grok 4.5 deprecated "across most GitHub Copilot experiences" on 19 October 2026, suggested alternative Grok 4.7.
- [Cursor, Grok 4.7 model page](https://cursor.com/docs/models/grok-4-7): Fast variant pricing and "jointly trained by Cursor and SpaceXAI", as read in September 2026; on 31 December 2026 it 308-redirects to the Grok Build docs above.
- [Google Cloud release notes](https://cloud.google.com/feeds/gcp-release-notes.xml): Grok 4.6 GA in Vertex AI Model Garden, 18 September 2026.
- [Grok 4.6 announcement](https://x.ai/news/grok-4-6): flagship release, stamped 12 August 2026.
- [Grok 4.5 announcement](https://x.ai/news/grok-4-5): stamped 16 July 2026.
- [SpaceXAI, Wikipedia](https://en.wikipedia.org/wiki/SpaceXAI): acquisition close date, rebrand, and reported valuations. Secondary source; the article's address uses "SpaceXAI", while the vendor's own pages now say SpaceX Super Intelligence (see above). The valuation figures are not corroborated by a primary source.
- [xai-org on Hugging Face](https://huggingface.co/xai-org): open-weight releases of Grok-1 (Apache 2.0, March 2024) and Grok 2 (August 2025), checked 25 September 2026.
