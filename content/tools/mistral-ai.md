---
title: "Mistral AI"
description: "A French model provider offering open-weight and commercial LLMs plus a hosted API platform, positioned around EU infrastructure and data control. Current lineup, licensing tracks, pricing, and API usage."
date: 2026-06-29
aliases: ["/tools/mistral/"]
tags: ["llm", "mistral", "open-weight", "open-source", "european-ai", "model-provider", "api", "multilingual"]
tool_category: "AI"
related:
  - glossary/llm
  - glossary/foundation-models
  - comparisons/llm-landscape-2026
  - tools/alibaba-qwen
  - tools/claude-anthropic
  - tools/amazon-bedrock
  - tools/openai-api
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-12-31
---

<figure class="bz-figure">
  <img src="/img/dark-cherry/prism-precision.png" alt="A black prism splitting a red laser, representing a European model provider with open and commercial models." loading="lazy">
  <figcaption>Mistral splits its offering two ways: open-weight models you can run yourself, and commercial models you rent through an API.</figcaption>
</figure>

Mistral AI is a French artificial intelligence company that builds [large language models](/glossary/llm/) and sells access to them. It solves a specific problem for European teams: how to use frontier-grade AI while keeping data inside the EU and, when needed, running the model on your own hardware. Mistral was founded in 2023 in Paris by Arthur Mensch, Guillaume Lample, and Timothée Lacroix. Its distinctive move is a split catalogue - some models ship as open weights under permissive licences, and others stay commercial and API-only.

That split is the whole story, and by December 2026 it runs to four tracks:

- **Apache 2.0 open weights.** Mistral Large 3 (announced 2 December 2025), the flagship until October 2026 and the most recent Mistral flagship under Apache 2.0, is a sparse mixture-of-experts model of roughly 675B total and 41B active parameters with a 256K context window and image input - and Mistral published both base and instruct weights under Apache 2.0. Mistral deprecated it on 31 October 2026; it retires from the API on 30 April 2027, and the models page names Large 4 as the replacement. Mistral Small 4 (16 March 2026) and the Ministral 3 line at 14B, 8B and 3B (2 December 2025) are Apache 2.0 too, as are Voxtral Small, Shieldstral, Leanstral and Mistral Multimodal Embed (Clipstral, 30 November 2026). The older exemplars, Mistral 7B and the Mixtral models, are superseded: Mistral's deprecation table lists every versioned Mistral 7B and Mixtral model as retired on 30 March 2025, with Ministral 3 (8B) named as the replacement for Mistral 7B and Small 4 for Mixtral, although the pricing page still lists an unversioned Mistral 7B (see the lineup below).
- **Modified MIT.** Mistral Medium 3.5 (late April 2026), a 128B dense model that merges the former Magistral reasoning and Devstral 2 coding lines, publishes its weights under a "Modified MIT" licence: commercial use is permitted, with a carve-out for high-revenue companies. It is neither fully open nor API-only, so read the licence before you assume either. Medium 3.5 was deprecated on 31 October 2026 and retires from the API on 30 April 2027, with Large 4 named as the replacement.
- **Mistral Ecosystem Open-Weight licences.** Two new Mistral licences, both described as modified MIT, cover the newest weights, and they are not the same. The **Mistral Ecosystem Open-Weight License** (Large 4, 29 October 2026) has no revenue threshold: if you or any affiliate "operates a Model as a Service business", you "must enter into a separate commercial license with Mistral before using the Model or its derivative works for any commercial purpose". Internal use that does not make the model available to third parties is exempt, as is use through Mistral's own products. The **Mistral 5 Ecosystem Open-Weight License** (Mistral 5 Nano and Flash, December 2026) goes further. The separate licence is needed by any MaaS operator, or by any licensee whose group revenue "exceeds 1 billion US dollars" over any consecutive 12 months, "before using the Model or its derivative works for any purpose". Its internal-use exemption covers only use "on a temporary basis and solely to test, evaluate or benchmark the Model". Mistral's blog calls it the "Mistral Ecosystem Open-Weight 5 license", and the docs label both licences "Mistral Ecosystem Open Weight License", so read the LICENSE file in the repository you download.
- **Commercial and premier.** Mistral OCR, Moderation 2, Mistral Embed and Codestral Embed stay closed and are served only through Mistral's hosted API. Codestral 25.08 sat in this track too; it was deprecated on 30 November 2026 and was scheduled to retire on 31 December 2026 (see the coding section below).

**Update since October 2026: Large 4 weights are out and the API is GA.** Mistral published the Large 4 weights as `mistralai/Mistral-Large-4-1T-A52B`. The release post shows no date; Mistral's news index lists it on 29 October 2026, and the repository's "Initial release" commit is dated the same day (Hugging Face Hub API). The licence is the Mistral Ecosystem Open-Weight License above. The Large 4 model page now gives the status as GA; neither that page nor the changelog gives a GA date. On 17 December 2026 Mistral added two open-weight previews, Mistral 5 Nano and Mistral 5 Flash.

That gives you a spectrum: self-host an open model for full data control, or call a commercial model when you want a capability Mistral does not release as weights.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Models</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Mistral Large 4</span>
      <span class="bz-arch-chip">Mistral 5 Flash (preview)</span>
      <span class="bz-arch-chip">Mistral 5 Nano (preview)</span>
      <span class="bz-arch-chip">Mistral Small 4</span>
      <span class="bz-arch-chip">Ministral 3 (14B / 8B / 3B)</span>
      <span class="bz-arch-chip">Mistral Large 3 (deprecated)</span>
      <span class="bz-arch-chip">Mistral Medium 3.5 (deprecated)</span>
      <span class="bz-arch-chip-note">Apache 2.0 open weights: Large 3, Small 4, Ministral 3. Medium 3.5 ships under a Modified MIT licence. Large 4 and Mistral 5 ship under Mistral's own Ecosystem Open-Weight licences</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Access</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">la Plateforme API</span>
      <span class="bz-arch-chip">Vibe (formerly Le Chat)</span>
      <span class="bz-arch-chip">Microsoft Foundry</span>
      <span class="bz-arch-chip">AWS Bedrock</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Self-host</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Ollama</span>
      <span class="bz-arch-chip">vLLM</span>
      <span class="bz-arch-chip">Hugging Face</span>
      <span class="bz-arch-chip-note">Ministral 3 runs on a single GPU or a laptop; Mistral 5 Nano fits one H100 or H200 in FP8; Large 3 needs a multi-GPU node</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Specialised</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Codestral (deprecated, retirement set for 31 Dec 2026)</span>
      <span class="bz-arch-chip">Mistral OCR 4.1</span>
      <span class="bz-arch-chip">Voxtral 3 and 3.1 (speech, preview)</span>
      <span class="bz-arch-chip">Timestral (time series)</span>
      <span class="bz-arch-chip">Mistral Embed / Clipstral</span>
      <span class="bz-arch-chip">Moderation 2 / Shieldstral</span>
    </div>
  </div>
</div>

## Current model lineup

The lineup turned over completely between December 2025 and April 2026. Mistral's deprecation table lists Mistral Large 2, Pixtral Large, every Mistral 7B version (0.1 to 0.3) and the Mixtral models as retired, and gives 31 July 2026 as the retirement date of Magistral Small 1.2 and Magistral Medium 1.2.

**Mistral's docs contradict themselves on three of these.** On 1 January 2027 the pricing page still lists **Mistral 7B** at $0.25 input and $0.25 output per million tokens, **Magistral Small** at $0.50 and $1.50, and **Magistral Medium** at $2 and $5, the models page lists all three among its generalist models, and their model pages carry a "GA" label with no version and no model id. The versioned pages say the opposite: Mistral 7B 0.3 (`open-mistral-7b`) "is retired since March 30, 2025", with Ministral 3 (8B) named for new integrations, and Magistral Small 1.2 and Magistral Medium 1.2 are marked deprecated, with Small 4 and Medium 3.5 named for new integrations. Mistral does not explain the difference, and this page did not test a call. Do not start new work on any of the three.

- **Mistral Large 4** (`mistral-large-4-0`, alias `mistral-large`, version 26.10) went into public preview on **6 October 2026** and is now **GA** on its model page (no GA date published). It is Mistral's top model and, in Mistral's words, "our largest and most capable model to date". The model page gives **1050B total and 52B active parameters**. The Hugging Face card says "1 trillion-parameter" with "49 billion active parameters per token (52 billion including embeddings and output layers)", 128 routed experts (4 active per token) plus 1 shared expert, and a **1M context window**; the October model page also listed a **1.6B vision encoder**. It is a hybrid instruct-and-reasoning model with text and image input, trained on 3,800 NVIDIA Grace Blackwell GPUs in Mistral's own European data centres. **Weights:** published on 29 October 2026 under the Mistral Ecosystem Open-Weight License (see the licence tracks above). **Price:** the weights post says "Starting today, Mistral Large 4 is priced at $0.70 input / M, $0.07 cached input / M, and $2.10 output / M tokens", and the model page and the pricing page show the same rates on 31 December 2026. That is about half the $1.36 / $0.14 / $4.18 this page recorded from the preview model page on 25 October (arithmetic: 0.70 / 1.36 = 51%, 2.10 / 4.18 = 50%). Neither the weights post nor the current model page states an earlier price, and the October figure may have been the 50%-off launch rate announced on 6 October, so the size of the cut is not confirmed. On 29 October the changelog also narrowed the options: "Mistral Large 4 reasoning effort now supports low, medium, and high only". Before the weights came out, Mistral said it was red-teaming with "cybersecurity leaders, vetted partners, and state authorities, who will access the same model with reduced moderation and expanded cyber capabilities." Vendor claims, not reproduced: 61.7% on DeepSWE v1.1, 28.3% on Terminal-Bench 4, 59.9% on AutomationBench, and 82% on one Artificial Analysis Cyber Index test, "the highest of any model". On that last figure Mistral itself notes that Claude Opus 5.5 and GPT-6 Astra "score near zero on the same test because they refuse to perform the task", so the lead measures willingness as much as capability.
- **Mistral 5 Nano and Mistral 5 Flash** (`mistral-5-nano` and `mistral-5-flash`, version 5.0, **public preview since 17 December 2026**) are open-weight mixture-of-experts models. Flash has 422.1B total and 24.1B active parameters; Nano has 95.2B total and 6.7B active and, per its card, runs on "1x H100 or 1x H200 (FP8)". The blog rounds these to 422B (24B active) and 95B (7B active). Both have a 1M context and 256K maximum output (the docs model pages; the 17 December post states no context window), with text and image in and text out. The Flash card says the model "was jointly pretrained with NVIDIA through the Nemotron Coalition". The weights are at `mistralai/NemoChonk-Flash-422B-A24B-Preview` and `mistralai/NemoChonk-Nano-95B-A7B-Preview`; the repositories were created on 16 December and their public history starts on 17 December. Mistral does not explain the NemoChonk name. Prices per MTok: Flash $0.21 input, $0.025 cached input, $0.60 output; Nano $0.105, $0.0125 and $0.30. The licence is the Mistral 5 Ecosystem Open-Weight License, which is stricter than the Large 4 licence (see the licence tracks above). Mistral writes: "These are preview releases; more improvement coming soon." Vendor claims, not reproduced: "Our 95B Mistral 5 Nano outperforms Mistral Large 4 while running over 15x faster!", and Flash at 40.4 on the Artificial Analysis Intelligence Index. On Mistral's own Flash card, that 40.4 (Intelligence Index v5.0.2) sits just below DeepSeek V4.1 Flash 1214 at 40.6. The blog also says Flash is "clearly outperforming every US-built open-weight model" without saying which models it counted.
- **Mistral Large 3** (announced 2 December 2025) was the flagship until Large 4's preview and is Mistral's largest Apache 2.0 model: a sparse mixture-of-experts model with roughly 675B total and 41B active parameters, a 256K context window, image input, and coverage of 40+ languages. Mistral released both the base and instruct weights under Apache 2.0. It was **deprecated on 31 October 2026** and **retires from the API on 30 April 2027**; the models page names Large 4 as the replacement.
- **Mistral Medium 3.5** (late April 2026 - Mistral's own sources vary between 28, 29 and 30 April) is a 128B dense model that folds the former Magistral reasoning line and Devstral 2 coding line into a single checkpoint with configurable reasoning effort, 256K context, and image input. Its weights are published under a "Modified MIT" licence that permits commercial use with a carve-out for high-revenue companies, so it is neither Apache 2.0 nor API-only. Like Large 3, it was **deprecated on 31 October 2026** and **retires on 30 April 2027**, with Large 4 as the named replacement.
- **Mistral Small 4** (16 March 2026) is a 119B-total / ~6B-active MoE under Apache 2.0, with 256K context. It is the first Mistral model to unify reasoning, vision and agentic coding in one self-hostable checkpoint.
- **Ministral 3** (2 December 2025) covers 14B, 8B and 3B, each shipping base, instruct and reasoning variants with image understanding, all Apache 2.0. Mistral names Ministral 3 (8B) as the replacement for the retired Mistral 7B versions.

Choosing between them is mostly a cost-versus-capability call, and now a licence call too: Ministral 3 or Small 4 for high-volume, cost-sensitive work under Apache 2.0, Mistral 5 Nano or Flash where a cheap 1M-context model is worth a preview endpoint and a restrictive licence, and Large 4 for Mistral's strongest results with 1M context on a GA endpoint. Large 3 and Medium 3.5 still answer on the API but retire on 30 April 2027, so plan the move rather than starting new work on them.

Alongside its own catalogue, Mistral serves third-party models from Z.ai and DeepSeek on la Plateforme. **GLM 5.3** (`zai-glm-5-3`) became generally available on 28 September 2026, and **GLM 5.2** (`zai-glm-5-2`) was deprecated and **retired on 31 October 2026**, with GLM 5.3 "at the same price" as the replacement. On 22 October 2026 Mistral added **GLM 5.3 Flash** (`zai-glm-5-3-flash`), which the changelog describes as "A multimodal 320B-parameter (18B active) Mixture-of-Experts model from Z.ai with a 1M-token context window", priced at **$0.15 input, $0.03 cached input and $0.50 output per MTok**. On **2 December 2026** Mistral added **GLM 5.4** (`zai-glm-5-4`), Z.ai's Loop Transformer model, which "reuses 28 layers of the GLM-5 base model across two iterations". Z.ai's GitHub lists it at 744B total and 40B active parameters ("744B-A40B"). Mistral's post gives up to 1M tokens in and 128K out and "Same list API pricing as GLM-5.3": $1.4 input and $4.4 output per MTok. Mistral's own pages disagree on the cached-input price ($0.14 in the post's detail table, $0.18 in the post's model card and on the pricing page), and the post's "750B Active Parameters" conflicts with Z.ai's figures, so take the size from Z.ai. Mistral also hosts **DeepSeek V4.1 Flash 1017** (`deepseek-v4-1-flash-1017`) as a Public Preview "third-party open weight model from DeepSeek", which it says "is served without Mistral modifications", with a 1M context and 128K maximum output, at $0.30 input, $0.007 cached input and $1.20 output per MTok (model page and pricing page, 1 January 2027; neither gives the date it was added). That is DeepSeek's October checkpoint: DeepSeek's own API moved to the 1214 checkpoint on 14 December 2026 (see [DeepSeek](/tools/deepseek/)).

### Speech: Voxtral 3

On **20 October 2026** (changelog date; the announcement page carries 22 October in its metadata) Mistral released the **Voxtral 3** family, all four models in **Public Preview** on the API: Voxtral TTS 3 (`voxtral-mini-tts-3-0`), Voxtral Mini Transcribe 3 (`voxtral-mini-transcribe-3-0`), Voxtral Mini Transcribe Realtime 3 (`voxtral-mini-transcribe-realtime-3-0`) and Voxtral Small Transcribe 3 (`voxtral-small-transcribe-3-0`), plus a managed Voice Agents pipeline and SDK. Mistral gives transcription in 50+ languages, TTS in "35+ languages and 50+ dialects", Voxtral Mini Transcribe 3 at 4B parameters and $0.0035 per minute, and Voxtral TTS at $13 per 1M characters. The post says the family is available "for self-deployment on your own infrastructure", but as of 25 October 2026 **no Voxtral 3 weights are on Mistral's Hugging Face organisation** and no licence is named, so self-deployment appears to be by arrangement rather than by download. Mistral's quality charts use `gemini-3.8-flash` as the judge for its TTS evaluations, which is worth knowing when reading them.

**Voxtral 3.1.** The changelog of **21 December 2026** reads "Voxtral 3.1 audio model family in Public Preview". The models page lists Voxtral Mini Transcribe 3.1, Voxtral Mini Transcribe Realtime 3.1, Voxtral Small Transcribe 3.1 and Voxtral Mini TTS 3.1, and the pricing page (31 December 2026) gives $0.0035 per minute for Mini Transcribe 3.1, $0.008 per minute for Mini Transcribe Realtime 3.1, $0.004 per minute for Small Transcribe 3.1 and $13 per 1M characters for Mini TTS 3.1. The older Voxtral TTS (26.03), Voxtral Mini Transcribe 2 and Voxtral Mini Transcribe Realtime (26.02) were deprecated on 31 October 2026 and retire on 30 April 2027, with the Voxtral 3 models named as replacements.

### Embeddings: Clipstral

**Mistral Multimodal Embed**, which Mistral also calls **Clipstral** (30 November 2026), maps images at their native size, 16-frame video clips and text into one 1024-dimensional space. Mistral gives 1.24B parameters (a 409M vision transformer, a 50M video encoder and a 783M text encoder) and publishes the weights under Apache 2.0 as [`mistralai/Mistral-Multimodal-Embed-1B`](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) (Mistral's docs link the shorter name `mistralai/Mistral-Multimodal-Embed`, which only redirects there). The announcement names no API id and no price, and the pricing page does not list one.

### Time series: Timestral

**Timestral** (15 October 2026) is Mistral's first family of time-series foundation models: four sizes, 5M, 28M, 123M and 209M parameters, producing probabilistic multivariate forecasts (21 quantiles) with past and known-future covariates, and running on CPU. The announcement lists the licence as **"Modified MIT"**, and the weights are on Hugging Face (`mistralai/Timestral-209M` and the smaller sizes, ungated, licence tagged "other"). Mistral says the 209M model "ranks first on all three of the field's main public benchmarks, GIFT-Eval, TIME, and fev-bench"; it also says the results "have been submitted" to the leaderboards, so check the live leaderboards rather than the claim.

### Specialist models: OCR and Lean

- **Mistral OCR 4.1** (`mistral-ocr-4-1`) was released on 16 July 2026 and became **generally available on 31 August 2026**. The `mistral-ocr-latest` and `mistral-ocr-4` aliases point to it. It is API-only and priced at $4 per 1,000 pages (see pricing below). If you pinned `mistral-ocr-4-0` (June 2026), move to the 4.1 id or the alias.
- **Leanstral 1.5** (`labs-leanstral-1-5`, 30 June 2026), the Apache 2.0 Lean 4 formal-proof engineering model, **retired from the API on 30 September 2026** (as did OCR 4.0, `mistral-ocr-4-0`); Mistral announced the date when it released the model. The models page lists no hosted successor, so if you relied on it, self-host the open weights or use another provider. (Its predecessor, `labs-leanstral-2603`, retired on 30 June 2026.)

### Company news: Pimento acquisition

Sifted reported on 22 September 2026, citing company filings, that Mistral is **acquiring Pimento**, a Paris-based startup that builds AI-assisted advertising creation, in a **cash-and-shares deal worth €12.7 million**. Sifted and FW.media both describe it as Mistral's third acquisition of 2026, after Koyeb (infrastructure) and Emmi AI (industrial engineering). FW.media and other coverage link the purchase to Mistral's Vibe assistant and business applications. Mistral had not published its own announcement in its changelog as of 25 September 2026, so treat the deal terms as reported rather than confirmed.

## Where Mistral sits in your stack

Mistral is a model provider, not a full application platform. It supplies the intelligence layer that your application calls, whether you self-host the weights or hit the hosted API.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Your application</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Web app</span>
      <span class="bz-arch-chip">Backend service</span>
      <span class="bz-arch-chip">Agent</span>
      <span class="bz-arch-chip-note">Sends prompts, receives completions</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Access path</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Hosted API</span>
      <span class="bz-arch-chip">Le Chat / Vibe</span>
      <span class="bz-arch-chip">Self-hosted weights</span>
      <span class="bz-arch-chip-note">Pick per data-control need</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Models</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Open-weight (Apache 2.0)</span>
      <span class="bz-arch-chip">Modified MIT (Medium 3.5)</span>
      <span class="bz-arch-chip">Ecosystem Open-Weight (Large 4, Mistral 5)</span>
      <span class="bz-arch-chip">Commercial / premier</span>
      <span class="bz-arch-chip-note">Text, code, vision, speech, OCR</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Compute</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Mistral EU infrastructure</span>
      <span class="bz-arch-chip">Cloud partners</span>
      <span class="bz-arch-chip">Your own hardware</span>
    </div>
  </div>
</div>

## How to access it

You reach Mistral three ways, depending on how much control you want.

**Le Chat, now Vibe.** The consumer-facing chat product, comparable to other chat assistants. It runs Mistral's models behind a web and mobile interface. Mistral rebranded it to Vibe in May 2026; sources disagree on the exact day, and the Vibe name had already been used for a separate terminal coding agent earlier that year. Use it to try the models before building anything.

**The hosted API.** Mistral serves both open-weight and commercial models through la Plateforme, an API with a developer console. You send a prompt, you get a completion, and Mistral runs the [inference](/glossary/llm/) on its own infrastructure. Mistral states that its servers are hosted in the EU, which matters for teams with data-residency requirements. The platform is no longer Mistral-only: it also resells Z.ai's GLM 5.3, GLM 5.3 Flash and GLM 5.4 and DeepSeek's V4.1 Flash 1017, each with a 1M context window (GLM 5.2 retired on 31 October 2026). Mistral's own Large 4 and the Mistral 5 previews reach 1M as well.

**Self-hosting the open weights.** For the open-weight models, you download the weights and run them on your own GPUs or through a third-party inference host. This keeps every request inside your own perimeter. It costs more operationally, and you own the scaling and reliability work.

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Prototype in Vibe</span>
    <span class="bz-flow-step-desc">Test whether the models handle your task at all.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Build on the API</span>
    <span class="bz-flow-step-desc">Wire the hosted API into your app for speed of delivery.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Decide on control</span>
    <span class="bz-flow-step-desc">If data must stay in-house, move an open model onto your own compute.</span>
  </div>
</div>

## Using the API

Mistral's API is OpenAI-compatible. Use the official SDK, or point the `openai` package at Mistral's base URL.

```bash
pip install mistralai
```

```python
from mistralai import Mistral

client = Mistral(api_key="YOUR_MISTRAL_API_KEY")

response = client.chat.complete(
    model="mistral-large-latest",
    messages=[{"role": "user", "content": "Summarise the EU AI Act in three bullet points."}]
)
print(response.choices[0].message.content)
```

Via the `openai` SDK (drop-in replacement):

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_MISTRAL_API_KEY",
    base_url="https://api.mistral.ai/v1"
)

chat = client.chat.completions.create(
    model="mistral-small-latest",
    messages=[{"role": "user", "content": "What is RAG?"}]
)
```

### Function calling

Mistral supports OpenAI-compatible function calling on all large models.

```python
import json
from mistralai import Mistral

client = Mistral(api_key="YOUR_MISTRAL_API_KEY")

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_company_info",
            "description": "Return firmenbuch (company register) data for an Austrian company.",
            "parameters": {
                "type": "object",
                "properties": {
                    "company_name": {"type": "string", "description": "Legal name of the company"},
                    "country": {"type": "string", "enum": ["AT", "DE", "CH"]}
                },
                "required": ["company_name", "country"]
            }
        }
    }
]

response = client.chat.complete(
    model="mistral-large-latest",
    messages=[{"role": "user", "content": "Look up Erste Bank AG in Austria."}],
    tools=tools,
    tool_choice="auto"
)

tool_call = response.choices[0].message.tool_calls[0]
args = json.loads(tool_call.function.arguments)
print(args)  # {'company_name': 'Erste Bank AG', 'country': 'AT'}
```

### Code generation after Codestral

Codestral 25.08 (`codestral-2508`, alias `codestral-latest`), Mistral's dedicated code-completion model in the Premier tier, was **deprecated on 30 November 2026** and was **scheduled to retire on 31 December 2026**. Mistral's deprecation table names no replacement, and the pricing page no longer lists it. On 1 January 2027 its model page still read "This model is deprecated since November 30, 2026", and Mistral had published no notice that the retirement took place, so do not count on `codestral-2508` or `codestral-latest` still answering. Codestral Embed (25.05) is not affected. The older MNPL-licensed 22B Codestral was already superseded. Mistral's models page describes Large 4 and Mistral 5 Flash as aimed at agentic and coding work, and Small 4 remains the Apache 2.0 model to self-host; Medium 3.5, which absorbed the Devstral line, is itself deprecated. Test any of them on your own code before you switch. The example below uses Large 4's model id.

```python
client = Mistral(api_key="YOUR_MISTRAL_API_KEY")

response = client.chat.complete(
    model="mistral-large-4-0",
    messages=[
        {
            "role": "user",
            "content": "Write a FastAPI endpoint that accepts a PDF and returns extracted text using AWS Textract."
        }
    ]
)
print(response.choices[0].message.content)
```

## Pricing (la Plateforme, checked 1 January 2027)

Mistral publishes per-model rates in US dollars on its pricing page, which now lives at docs.mistral.ai (the old mistral.ai/pricing/api address redirects there). Earlier versions of this page quoted euro figures for a lineup that no longer exists.

| Model | Input per 1M tokens | Output per 1M tokens |
|---|---|---|
| **Mistral Large 4** | $0.70 | $2.10 |
| **Mistral 5 Flash** (preview) | $0.21 | $0.60 |
| **Mistral 5 Nano** (preview) | $0.105 | $0.30 |
| **Mistral Small 4** | $0.15 | $0.60 |
| **Ministral 3 14B** | $0.20 | $0.20 |
| **Ministral 3 8B** | $0.15 | $0.15 |
| **Ministral 3 3B** | $0.10 | $0.10 |
| **Mistral Large 3** (deprecated, retires 30 April 2027) | Not listed (was $0.50 on 9 September 2026) | Not listed (was $1.50) |
| **Mistral Medium 3.5** (deprecated, retires 30 April 2027) | Not listed (was $1.50 on 9 September 2026) | Not listed (was $7.50) |
| **Codestral 25.08** (deprecated; retirement was scheduled for 31 December 2026) | Not listed (was $0.30 on 9 September 2026) | Not listed (was $0.90) |
| **Mistral Embed** | $0.10 | n/a |
| **Codestral Embed** | $0.15 | n/a |
| **Z.ai GLM 5.3** (third party) | $1.40 | $4.40 |
| **Z.ai GLM 5.3 Flash** (third party) | $0.15 | $0.50 |
| **Z.ai GLM 5.4** (third party) | $1.40 | $4.40 |
| **DeepSeek V4.1 Flash 1017** (third party, preview) | $0.30 | $1.20 |

Cached input, where the pricing page lists it: Large 4 $0.07, Mistral 5 Flash $0.025, Mistral 5 Nano $0.0125, GLM 5.3 $0.14, GLM 5.3 Flash $0.03, GLM 5.4 $0.18 (see the GLM 5.4 note above for the conflicting $0.14) and DeepSeek V4.1 Flash 1017 $0.007. The pricing page also still lists Mistral 7B ($0.25 input, $0.25 output), Magistral Small ($0.50, $1.50) and Magistral Medium ($2, $5); the table leaves them out because Mistral's deprecation table lists those lines as retired (see the lineup section above). The pricing page no longer shows Large 3, Medium 3.5 or Codestral 25.08; the figures in brackets are this page's 9 September 2026 record, not current quotes. The specialised models price on their own units: Mistral OCR 4.1 at $4 per 1,000 pages, and the Voxtral 3.1 rates given in the speech section above. The deprecated Voxtral TTS and Voxtral Mini Transcribe 2 were listed on 9 September 2026 at $0.016 per 1,000 characters and $0.003 per audio minute. For Voxtral 3, the announcement gives $0.0035 per minute for Voxtral Mini Transcribe 3 and $13 per 1M characters for Voxtral TTS 3.

## Typical use

Teams reach for Mistral when European data residency or the option to self-host is a hard requirement, not a nice-to-have. Common patterns:

- **Regulated workloads** where data cannot leave EU infrastructure, so an EU-hosted API or self-hosted weights is the deciding factor.
- **On-premise or private-cloud deployment** using an Apache 2.0 open-weight model, where owning the weights removes vendor lock-in.
- **Cost-sensitive backends** that run a smaller open model locally instead of paying per-token for a commercial API.
- **Multilingual and code tasks**. Mistral's Large 4 model page calls it "natively fluent in 160+ languages", and Mistral ships dedicated models for speech (Voxtral), document OCR, embeddings (including Clipstral for images and video) and moderation alongside the general-purpose line. Its dedicated coding model, Codestral, was scheduled to retire on 31 December 2026.

## How it compares

At the provider level, the distinguishing axes are where the company is based, whether you can get the weights, and where inference runs.

| | Mistral AI | Anthropic (Claude) | Alibaba (Qwen) | Amazon Bedrock |
|---|---|---|---|---|
| **Origin** | France | United States | China | United States |
| **Open weights** | Yes, including Large 4 (since 29 Oct 2026) and the Mistral 5 previews, under Mistral's own Ecosystem licences | No | Yes, some models | No, it is a hosting layer |
| **Access model** | API and self-host | API only | API and self-host | Managed multi-model API |
| **Data hosting** | EU infrastructure | US-based | China / global | Your chosen AWS region |
| **Best for** | EU residency, self-host option | Strongest reasoning via API | Open-weight multilingual | One API over many providers |

Model against model, the flagship comparison looks like this:

| | Mistral Large 4 | GPT-5.6 | Claude Sonnet 5 | Llama 3.3 70B |
|---|---|---|---|---|
| **Data residency** | EU (Paris) | US | US | Self-host or US |
| **Open weight** | Yes (Mistral Ecosystem Open-Weight License; a separate licence for any MaaS business) | No | No | Yes (community licence) |
| **Languages** | "160+" (Mistral's figure) | 50+ | 10+ | 50+ |
| **Context window** | 1M | 128K | 1M | 128K |
| **Image input** | Yes | Yes | Yes | Text-only base model |
| **Price (input/1M)** | $0.70 | ~$4.50 (indicative) | $2.00 | ~$0.80 (host-dependent) |
| **GDPR DPA** | Yes (EU entity) | SCCs required | SCCs required | Self-host |
| **Best for** | EU-regulated enterprise, self-host at frontier scale if you run no Model-as-a-Service business | General purpose | Long documents | Cost-sensitive |

Only the Mistral column is quoted from the vendor: its licence, languages, context window, image input and price come from Mistral's Large 4 model page and pricing page, as of 1 January 2027. Earlier versions of this table compared Mistral Large 3 (Apache 2.0, 256K context, 40+ languages, $0.50 input on 9 September 2026), which is deprecated, retires on 30 April 2027 and no longer appears on the pricing page. GPT-5.6 and Llama figures above are indicative - check [OpenAI API](/tools/openai-api/) for current context windows and pricing across its Sol/Terra/Luna tiers. Claude Sonnet 5's $2.00/MTok input price is now Anthropic's permanent standard rate (see [Claude Anthropic](/tools/claude-anthropic/) for the full current lineup and pricing table). Note that Llama is no longer Meta's frontier line - see [Meta Llama](/tools/meta-llama/) for what replaced it. The [2026 LLM landscape comparison](/comparisons/llm-landscape-2026/) places all these providers side by side.

## When not to use it

- **You want a single API across many vendors.** A managed aggregator like [Amazon Bedrock](/tools/amazon-bedrock/) or [Azure OpenAI](/tools/azure-openai/) lets you switch models without changing providers.
- **You need a permissive licence on a large open model.** Mistral's Apache 2.0 weights now stop at Large 3, which is deprecated, plus Small 4 and Ministral 3. Large 4 needs a separate licence for any Model-as-a-Service business, and Mistral 5 Nano and Flash need one for any MaaS business or any company above US$1 billion in revenue, even for internal production use. (Long context is no longer a reason to look elsewhere: Large 4 is GA with a 1M window.)
- **You need video or audio-native reasoning.** Large 4, Mistral 5 Nano and Flash, Small 4 and Ministral 3 all accept image input (as do the deprecated Large 3 and Medium 3.5), so still images are no longer a reason to route elsewhere. Speech is handled by the separate Voxtral models rather than in the chat models, and the chat models take no video input. For a single model that reasons over video, use [Gemini](/tools/google-gemini/).
- **You need the strongest available reasoning right now.** Benchmark the specific task against [Claude](/tools/claude-anthropic/) and others rather than assuming any single provider leads. See [how AI models are evaluated](/guides/how-ai-models-are-evaluated/).
- **You have no data-residency or self-host requirement.** Mistral's main differentiators are EU hosting and open weights. Without those needs, choose on capability and price alone.
- **You lack the operations capacity to self-host.** Running open weights yourself means owning GPU provisioning, scaling, and uptime. If you cannot staff that, stay on a hosted API.

## Further reading

- [What is an LLM?](/glossary/llm/): plain-English explanation of large language models.
- [What are foundation models?](/glossary/foundation-models/): the broader model category Mistral builds within.
- [The 2026 LLM landscape](/comparisons/llm-landscape-2026/): how providers compare across capability and access.
- [Alibaba Qwen](/tools/alibaba-qwen/): another provider that ships open-weight models.
- [Building RAG systems](/guides/building-rag-systems/): how to build a retrieval-augmented generation pipeline with any LLM provider.
- [LLM gateway architecture](/guides/llm-gateway-architecture/): route between Mistral, OpenAI, and Anthropic with fallback logic.
- [la Plateforme documentation](https://docs.mistral.ai/): API reference, model cards, rate limits.
- [Mistral on Hugging Face](https://huggingface.co/mistralai): the downloadable weights, each repository with its own licence file.

## Sources

- [Mistral AI homepage](https://mistral.ai/)
- [Mistral models and deprecations](https://docs.mistral.ai/getting-started/models/) (fetched 31 December 2026 and 1 January 2027): the authoritative current lineup, version stamps, and retired models; Codestral 25.08 deprecated 30 November 2026 with a scheduled retirement date of 31 December 2026 and no replacement listed; every Mistral 7B and Mixtral version retired 30 March 2025; Magistral Small 1.2 and Medium 1.2 with a retirement date of 31 July 2026; Large 3, Medium 3.5, Voxtral TTS (26.03) and Voxtral Mini Transcribe 2 deprecated 31 October 2026 and retiring 30 April 2027; GLM 5.2 retired 31 October 2026.
- [Mistral changelog](https://docs.mistral.ai/getting-started/changelog/) (fetched 25 October 2026): Mistral Large 4 public preview and the 50%-off launch pricing (6 October 2026), Voxtral 3 (20 October), GLM 5.3 Flash and its price (22 October), GLM 5.3 GA (28 September) and the GLM 5.2 retirement on 31 October 2026, OCR 4.1 released 16 July and GA 31 August 2026, Leanstral 1.5 and OCR 4.0 retired 30 September 2026. Fetched again 31 December 2026 for the Large 4 reasoning-effort change (29 October), Mistral Multimodal Embed (30 November), GLM 5.4 (2 December), Mistral 5 Nano and Flash in Public Preview (17 December) and Voxtral 3.1 in Public Preview (21 December 2026).
- [Introducing Mistral Large 4, Mistral, 6 October 2026](https://mistral.ai/news/mistral-large-4/): parameters, training hardware, the weights promise, the red-teaming access, and the benchmark claims including the refusal note.
- [Mistral model page for Large 4](https://docs.mistral.ai/models/mistral-large-4-0) (fetched 25 October 2026: version 26.10, Public Preview, 1.05T / 52B, 1.6B vision encoder, 1M context, $1.36 / $0.14 / $4.18; fetched again 31 December 2026: GA, 1050B / 52B, 1M context, $0.7 / $0.07 / $2.1, Mistral Ecosystem Open Weight License, no GA date stated; fetched 1 January 2027: "natively fluent in 160+ languages", text and image input).
- [Le Chonk: Built for Coders, Trusted by Defenders, Mistral](https://mistral.ai/news/mistral-large-4-oss/) (the post shows no date; [Mistral's news index](https://mistral.ai/news) lists it on 29 October 2026; fetched 31 December 2026): the Large 4 weights release, the new $0.70 / $0.07 / $2.10 price and the Model-as-a-Service condition.
- [Mistral-Large-4-1T-A52B model card and LICENSE, Hugging Face](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) ("Initial release" commit 29 October 2026 per the Hub API; fetched 31 December 2026): ~1T total, 49B active per token (52B with embeddings and output layers), 128 routed experts plus 1 shared, 1M context, Mistral Ecosystem Open-Weight License text.
- [Mistral 5. Nano and Flash., Mistral, 17 December 2026](https://mistral.ai/news/mistral-5/): sizes, licence name, prices, the preview status and the benchmark claims.
- [Mistral 5 Flash model page](https://docs.mistral.ai/models/mistral-5-flash) and [Mistral 5 Nano model page](https://docs.mistral.ai/models/mistral-5-nano) (fetched 31 December 2026): Public Preview, 422.1B / 24.1B and 95.2B / 6.7B, 1M context, 256K maximum output.
- [NemoChonk-Flash-422B-A24B-Preview model card and LICENSE.md, Hugging Face](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) and [NemoChonk-Nano-95B-A7B-Preview model card](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) (repositories created 16 December 2026; fetched 31 December 2026): the Mistral 5 Ecosystem Open-Weight License terms, the Nemotron Coalition sentence, hardware and the Artificial Analysis rows.
- [Introducing Mistral Multimodal Embed, Mistral, 30 November 2026](https://mistral.ai/news/mistral-multimodal-embed/): Clipstral's size, Apache 2.0 licence and 1024 dimensions.
- [GLM-5.4 is now available on Mistral Cloud, on day zero, Mistral, 2 December 2026](https://mistral.ai/news/glm-5-4/): model id, limits, price and the conflicting figures noted above.
- [zai-org/GLM-5 on GitHub, Z.ai](https://github.com/zai-org/GLM-5) (fetched 31 December 2026): GLM-5.4 listed as 744B-A40B.
- [Mistral pricing](https://docs.mistral.ai/inference/pricing) (fetched 31 December 2026 and again 1 January 2027): every rate in the pricing table above, and the Mistral 7B and Magistral rows.
- [Voxtral 3, Mistral, October 2026](https://mistral.ai/news/voxtral-3/): models, languages, prices and the self-deployment statement.
- [Timestral, Mistral, 15 October 2026](https://mistral.ai/news/timestral/): sizes, benchmarks and the Modified MIT licence; weights at [huggingface.co/collections/mistralai/timestral](https://huggingface.co/collections/mistralai/timestral).
- [Exclusive: Mistral acquires adtech startup Pimento in €12.7m cash-and-shares deal, filings show, Sifted, 22 September 2026](https://sifted.eu/articles/exclusive-mistral-pimento-acquisition) (secondary source)
- [MISTRAL AI acquires Pimento, moving further into business applications, FW.media, September 2026](https://www.fw.media/mistral-ai-acquires-pimento-moving-further-into-business-applications/557) (secondary source)
- [Mistral model pages for Mistral 7B](https://docs.mistral.ai/models/mistral-7b), [Magistral Small](https://docs.mistral.ai/models/magistral-small), [Magistral Medium](https://docs.mistral.ai/models/magistral-medium), [Mistral 7B 0.3](https://docs.mistral.ai/models/mistral-7b-0-3), [Magistral Small 1.2](https://docs.mistral.ai/models/magistral-small-1-2-25-09), [Magistral Medium 1.2](https://docs.mistral.ai/models/magistral-medium-1-2-25-09) and [Codestral 25.08](https://docs.mistral.ai/models/codestral-25-08) (fetched 1 January 2027): the "GA" labels and prices on the unversioned pages, the retired and deprecated notices on the versioned ones, and Codestral's "deprecated since November 30, 2026".
- [Mistral model page for DeepSeek V4.1 Flash 1017](https://docs.mistral.ai/models/deepseek-v4-flash-1017) (fetched 1 January 2027): Public Preview, third party, 1M context, 128K maximum output.
- [Mistral-Multimodal-Embed-1B model card, Hugging Face](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) (fetched 1 January 2027): the repository name, Apache 2.0, 1.24B parameters, 1,024 dimensions.
- [Mistral 3 announcement, 2 December 2025](https://mistral.ai/news/mistral-3): Mistral Large 3 and Ministral 3 under Apache 2.0.
- [Mistral Small 4 announcement, 16 March 2026](https://mistral.ai/news/mistral-small-4)
- [Mistral Medium 3.5 model card](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B): the Modified MIT licence terms.
- [Mistral API pricing](https://mistral.ai/pricing/api): the former address of the per-model USD rates; it now redirects to the docs pricing page above.
- [Mistralai Python SDK on PyPI](https://pypi.org/project/mistralai/): package source and changelog.
- [Mistral AI on Wikipedia](https://en.wikipedia.org/wiki/Mistral_AI)
