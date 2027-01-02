---
title: "Open-weight models, December 2026: Qwen4, GLM-5.4, Mistral 5 and stricter licences"
description: "Open weights from mid November to December 2026: Qwen4-35B-A3B under Apache 2.0, DeepSeek V4.1-Flash-1214 under MIT, GLM-5.4 with its licence trigger cut from US$10 billion to US$1 billion on release day, and Mistral 5 and Tencent Hy4 under stricter licences."
date: 2026-12-23
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [open-weight-models, licensing, model-release, qwen, kimi, glm, deepseek, mistral, minimax, tencent, ernie, meta, nemotron, cohere, perplexity, gemma, granite, ibm, inclusionai, ling, openbmb, minicpm, mixture-of-experts]
related:
  - news/open-weight-models-october-2026
  - news/open-weight-models-september-2026
  - news/kimi-k3
  - news/deepseek-v4-1-flash
  - tools/alibaba-qwen
  - tools/moonshot-kimi
  - tools/deepseek
  - tools/mistral-ai
  - tools/minimax
  - tools/nvidia-ai
  - tools/meta-llama
  - comparisons/llm-landscape-2026
  - guides/software-licensing-and-vendor-lock-in
---

From mid November to the end of December 2026 the large open-weight releases kept coming, and their licences kept getting longer. Alibaba published its first Qwen4 weights under Apache 2.0, and DeepSeek put a new MIT checkpoint behind `deepseek-flash`. But on 23 December Z.ai cut the revenue trigger in the GLM-5.4 licence from US$10 billion to US$1 billion, about four hours after the first upload. Mistral's new Mistral 5 licence binds any company with more than US$1 billion in revenue, for any use. Tencent moved its Hy4 line from Apache 2.0 to its own licence. And MiniMax and Moonshot announced new models with open weights promised, but nothing to download on 31 December.

This entry picks up where the [October roundup](/news/open-weight-models-october-2026/) stopped on 25 October. It also updates two of that roundup's open questions: the weights of Mistral Large 4 and Kimi K3.1 Pro are now published. Every benchmark below is the vendor's own figure, and none has been reproduced independently. Dates marked "repository created" come from the Hugging Face Hub API. They are not announcements.

## What is actually different

### The licence table

Read this first. It decides what you can ship.

| Model | Lab | Weights public | Licence (as the file names it) | Commercial use without a deal? |
| --- | --- | --- | --- | --- |
| Qwen4-35B-A3B | Alibaba Qwen | 3 Dec (repository created) | Apache 2.0 | Yes |
| Qwen4-Max (2.4T / 71B active) | Alibaba | No weights, API only | Not applicable | Not applicable |
| DeepSeek-V4.1-Flash-1214 | DeepSeek | 14 Dec | MIT | Yes |
| ERNIE 5.5 Flash Preview (280B / 14B) | Baidu | 23 Nov | Apache 2.0; its Base model has the ERNIE 5.5 Flash Base Model License Agreement v1.0 | Preview file: yes. Base: written authorisation above US$50M revenue of related products, and no licence at all in the EU, the UK or South Korea |
| Muse Glimmer 1.5 (about 29.6B, dense) | Meta | 18 Dec (Meta's research post; repository created 10 Dec) | Apache 2.0 | Yes |
| Hydra 1 Flash (321B MoE) | Perplexity | Not stated on the card; on the API from 16 Dec | MIT | Yes |
| Transcribe 2 (2B), Transcribe 2 Nano (450M) | Cohere | 7 Dec | Apache 2.0 | Yes |
| Mistral Multimodal Embed (1.24B) | Mistral | 30 Nov | Apache 2.0 | Yes |
| Molmo 3 (4B, 8B) | Ai2 | 3 Dec | Apache 2.0 (Hub tag) | Yes |
| Nemotron 3.5 Decision 8B | NVIDIA | 15 Dec (per the card) | OpenMDW-1.1 | Yes; the card says "ready for commercial or non-commercial use" |
| Nemotron-Labs Cascade-3-30B-A3B | NVIDIA | 18 Dec (repository created) | OpenMDW-1.1 | Not stated on this card |
| Kimi K3.1 Pro (2.8T / 104B) | Moonshot AI | 2 Nov (repository created) | Kimi K3.1-Pro License | Yes, except MaaS above US$20M over 12 months; display rule for large products |
| Amazon Ergo (1.1T / 55B) | Amazon | 1 Dec | Amazon Ergo Open-Weights License | Yes, except MaaS above US$20M over 12 months |
| Hy4, Hy4-flash, Hy4.1-flash | Tencent | Hy4-flash 17 Nov (repository created); Hy4 earliest commit 20 Nov; Hy4.1-flash earliest commit 24 Dec | Tencent Hy License, Version 1.0 | Yes, except a MaaS business above US$50M revenue, or a MaaS business with a product above 100M monthly users |
| GLM-5.4 (744B / 40B) | Z.ai | 23 Dec | GLM-5.4 License | Yes, except MaaS above US$1B over 12 months, which needs Z.ai's security review |
| Mistral Large 4 (about 1T / 52B) | Mistral | 29 Oct | Mistral Ecosystem Open-Weight License | Yes, unless you run a MaaS business of any size |
| Mistral 5 Nano, Mistral 5 Flash (previews) | Mistral | 17 Dec (public history starts) | Mistral 5 Ecosystem Open-Weight License | Only if you run no MaaS business and group revenue is at most US$1B over 12 months |
| MedGemma 2 (E4B, 26B A4B) | Google | 3 Dec; the Hub repositories are gated, with automatic approval | Health AI Developer Foundations terms of use | Read the terms; Google's post names no standard licence |
| Next Olmo (72.6B / 4.1B) | Ai2 | Gated early access (repository created 15 Dec) | Hub tag "other"; licence text is gated | No: "noncommercial research" only |
| MiniMax M4 (2.74T / 66B) | MiniMax | Not published; API since 3 Dec | Not published | Not answerable |
| Kimi K3.2 Flash | Moonshot AI | Not published; promised "in the coming weeks" | Not published | Not answerable |
| Ling-3.3-flash (560B / 25B) | inclusionAI | 24 Dec (repository created) | MIT | Yes |
| MiniCPM-o 5.5 (35B-A3B) | OpenBMB | 28 Dec (repository created) | Apache 2.0 | Yes |
| Nemotron-Labs Dory2.0-4B | NVIDIA | 22 Dec (per the card; repository created 20 Dec) | OpenMDW-1.1 | Yes; the card says "ready for commercial or non-commercial use" |
| Granite Switch 4.2 8B Preview | IBM | 17 Dec (per the card; repository created 14 Dec) | Apache 2.0 | Yes, but IBM calls it "a preview checkpoint and not a production release" |

MaaS means Model-as-a-Service: offering the model to third parties for inference or fine-tuning, typically through an API. The licences define it in slightly different words.

### The trend: stricter licences, measured in more ways

Three labs tightened their terms in this period, and one kept them the same.

- **Mistral, three steps.** Mistral Large 3 is tagged `apache-2.0` on Hugging Face. Mistral Large 4 (29 October) moved to the Mistral Ecosystem Open-Weight License: "If the Licensee or any of its affiliates operates a Model as a Service business", it needs a separate commercial licence "before using the Model or its derivative works for any commercial purpose". There is no revenue threshold, so this applies to a hosting provider of any size. Internal use and use through Mistral's own products are exempt. Mistral 5 (17 December) goes further. Its licence triggers if you run a MaaS business, or if "the aggregate revenue of the Licensee and its affiliates exceeds 1 billion US dollars" over any 12 months. Then you need a commercial licence "before using the Model or its derivative works for any purpose", not only commercial purposes. The internal-use exemption shrinks to use "on a temporary basis" and "solely to test, evaluate or benchmark the Model". Mistral's blog sums it up as "free to use unless you are making a lot of money from them (model hosters or big companies)". That is right in outline. It does not say that a large company's internal production use is no longer exempt.
- **Z.ai, tenfold in four hours.** The GLM-5.3 License sets its MaaS trigger at "10 billion US dollars" over 12 months. The first GLM-5.4 LICENSE, commit `cd20088` at 11:21 am UTC on 23 December, used the same figure. Commit `e123c58`, titled "Update LICENSE", at 3:32 pm UTC the same day changed it to "1 billion US dollars". Above that, "the Licensee must pass Z.AI's security review before using the Software". That is a tenfold cut (arithmetic), and a security review, not a commercial negotiation.
- **Tencent leaves Apache 2.0.** Hy4-preview (repository created 27 August) is tagged `apache-2.0`. Hy4, Hy4-flash and Hy4.1-flash use the "Tencent Hy License, Version 1.0". The file says: "This License is derived from the Apache License, Version 2.0", and also "This License is not the Apache License, Version 2.0". Section 10.2 requires a separate written licence for a MaaS business whose "aggregate worldwide gross revenue exceeds US$50 million" in any consecutive 12 months, counted "whether or not such revenue is derived from the Work". For a MaaS business it also applies, at any revenue, before use in a product with "more than 100 million monthly active users in any calendar month". Purely internal use is exempt.
- **Moonshot, unchanged.** The Kimi K3.1-Pro License carries the same MaaS clause as the Kimi K3 License (above US$20 million over any consecutive 12 months, a separate agreement before commercial use). It has the same display rule ("Kimi K3.1-Pro" on the interface above 100 million monthly users or US$20 million monthly revenue) and the same exemptions, apart from the model name.

**Six revenue tests appear in the table, and each measures something different.** Mistral Large 4 has no threshold for MaaS. Kimi K3.1 Pro and Amazon Ergo both use the revenue of the licensee and its affiliates above US$20 million over 12 months, for MaaS only (Ergo's file says gross revenue). Tencent uses worldwide revenue above US$50 million from any source, for MaaS only. Baidu's ERNIE Base licence uses the revenue of "Related Products or Services" above US$50 million a year, for any commercial use. GLM-5.4 uses US$1 billion, for MaaS only. Mistral 5 uses US$1 billion for any use, plus MaaS at any size.

**The counter-trend.** Eight releases in the table are plain Apache 2.0 or MIT: Qwen4-35B-A3B, DeepSeek-V4.1-Flash-1214, ERNIE 5.5 Flash Preview, Muse Glimmer 1.5, Hydra 1 Flash, Transcribe 2, Mistral Multimodal Embed and Molmo 3. Most are small or mid-size models. Among the large ones, the permissive exceptions are DeepSeek's V4.1 Flash line, Baidu's 280B ERNIE Preview and Perplexity's 321B Hydra 1 Flash.

### Alibaba: Qwen4-Max stays closed, Qwen4-35B-A3B is Apache 2.0

Alibaba announced **Qwen4-Max** on **16 November 2026**. Its press release describes an MoE model with "2.4 trillion total parameters" that "activates only 71 billion per token", with a one-million-token context. It is available on QwenCloud (Token Plan and API), QwenWork and QwenStudio. No weights were released. The release promises only: "Open-weight, smaller-scale models from the Qwen4 series will soon be released to developers worldwide." The only price in the release is US$0.075 per 1M tokens for an implicit cache hit.

Model Studio's model page (last updated 11 December) lists a 1,000,000-token context and 131,072 output tokens without thinking, 262,144 with thinking, with text, image and video input. Per 1M tokens it costs US$1.5 input and US$4.5 output in Singapore (International), and US$1.413 and US$4.24 in Singapore (Global). The page states that "qwen4-max-preview is retired". The old ID now routes to `qwen4-max` at the standard rate. Model Studio added `qwen4-max` for International on 16 November and for Global on 7 December.

The first Qwen4 open weights followed. The **Qwen4-35B-A3B** repository was created on **3 December**, tagged `apache-2.0`. The card gives "35B with 3B activated, plus 20B n-gram embedding and 2B MTP" and "Context Length: 1,048,576 natively". It has a vision encoder, and the card's examples take image and video input. Hugging Face's welcome post (4 December) counts it differently: "~3.8B active parameters per token" and about 56B in total. On 7 December Qwen updated the multi-token prediction module and says the main model weights are unchanged. QwenCloud serves it as `qwen4-35b-a3b` at US$0.06 input, US$0.36 output and US$0.003 for implicit cache hits per 1M tokens, with up to 991K input and 128K output (256K when thinking). Model Studio International added it on 4 December.

See [Alibaba Qwen](/tools/alibaba-qwen/) and [Alibaba Model Studio](/tools/alibaba-model-studio/).

### Moonshot: Kimi K3.1 Pro weights out, Kimi K3.2 Flash without weights

The **Kimi K3.1 Pro** repository was created on **2 November 2026** (4:13 am UTC). The card gives 2.8T total and 104B active parameters, 93 layers, a 1,048,576-token context, "Text, Image" input and "MXFP4 weights / MXFP8 activations". Moonshot says it replaced K3's "full-attention Gated MLA layers with Gated DeepSeek Sparse Attention (Gated DSA) layers". Model Studio listed `kimi-k3.1-pro` on 4 November (International) and 8 December (Global). The licence is covered above. Its clauses read the same as those of [Kimi K3](/news/kimi-k3/), so a review of the K3 terms covers the same ground.

Moonshot's **Kimi K3.2 Flash** post shows no visible date. Its page metadata gives `datePublished` 22 December 2026. Moonshot prices it at US$0.30 input and US$1.20 output per million tokens, and "Cached input costs $0.006 per million tokens". The pricing graphic lists cache writes at US$0.30 (5 minutes) and US$0.60 (1 hour). The context is 1M tokens. Moonshot says it "has been adapted and optimized" on chips including Huawei Ascend 950DT and T-Head Zhenwu M890, and that "K3.1 Pro is still stronger on more demanding tasks". The post says: "We'll roll out API access and open the model weights in the coming weeks." Moonshot's own API models overview already lists `kimi-k3.2-flash` with a 1M context. We did not test a call. On 31 December there was no K3.2 Flash repository in Moonshot's Hugging Face organisation. The parameter count and the licence are not published.

### Z.ai: GLM-5.4, a looped flagship with a licence changed on day one

**GLM-5.4** reached APIs before its weights. Mistral's post of **2 December** says "GLM-5.4 is now available on Mistral Cloud, on day zero", at the "Same list API pricing as GLM-5.3". Model Studio International added it on 4 December. The weights went up on **23 December**.

- **Architecture.** Z.ai's docs say "GLM-5.4 introduces a Loop Transformer architecture that reuses 28 layers of the GLM-5 base model across two iterations". Z.ai claims "intelligence levels comparable to 2T-3T parameter models". The docs give no benchmark figures in text. The claim is Z.ai's own and is not reproduced.
- **Size.** Z.ai's GitHub README lists GLM-5.4, GLM-5.4-FP8 and GLM-5.4-BF16, each "744B-A40B", in MXFP8, FP8 and BF16. Mistral's page gives different parameter and cache figures; use Z.ai's.
- **Context and price.** 1M context and 128K maximum output, with video, image, text and file input. Z.ai's pricing page lists US$1.4 input, US$0.26 cached input and US$4.4 output per 1M tokens, the same row as GLM-5.3, with cached-input storage "Limited-time Free".
- **Licence.** Covered above. Anyone who downloaded in the first four hours received the US$10 billion version.

Z.ai's blog post at z.ai/blog/glm-5.4 returned an empty page when we fetched it, so we read no Z.ai-dated launch note.

### DeepSeek: V4.1-Flash-1214 behind the same name and price

On **14 December 2026** DeepSeek's changelog announced DeepSeek-V4.1-Flash-1214: "The API calling method and pricing remain unchanged", and you "simply use `deepseek-flash`". It also says: "DeepSeek V4.1 Flash was jointly trained on NVIDIA and Ascend 950DT GPUs." The pricing page confirms that `deepseek-flash` is served by 1214. The legacy names `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` are also served by 1214 at the Flash price. `deepseek-v4-pro` still serves V4-Pro-0813. This follows the 1017 swap of 17 October covered in the October roundup.

| Per 1M tokens (off-peak / peak) | Cache hit | Cache miss | Output |
| --- | --- | --- | --- |
| `deepseek-flash` | US$0.003 / US$0.006 | US$0.15 / US$0.30 | US$0.60 / US$1.20 |
| `deepseek-v4-pro` | US$0.022 / US$0.044 | US$0.66 / US$1.32 | US$1.98 / US$3.96 |

Both have a 1M context and 384K maximum output. The weights are MIT. The Hub shows the release commit at 11:39 am UTC on 14 December.

**Benchmarks.** DeepSeek's card scores 1214 against 1017 at 61.1 against 39.2 on Terminal-Bench 4.1 and 46.5 against 11.3 on Terminal-Bench Science 0.1. On OSWorld V2.1 it scores 83.3 against 74.9, on "the official offline subset (82 tasks without internet access)". "Coding-agent benchmarks for DeepSeek-V4.1-Flash-1214 are evaluated using the Claude Code harness." That is a gain of 21.9 and 35.2 points (arithmetic) between two checkpoints of the same model line, two months apart, which is too large to read as model improvement alone. DeepSeek credits parallel tool calls for shorter task times. The card names the Claude Code harness for the 1214 runs and does not say which harness produced the 1017 column. The card also ships a Jinja chat template "for reference only".

On 25 December DeepSeek added image search to its Search API, and "image search is billed at the same rate as text search". See [DeepSeek](/tools/deepseek/).

### Mistral: Large 4 weights, then the Mistral 5 previews

**Mistral Large 4 weights.** Mistral's news index dates the post "Le Chonk: Built for Coders, Trusted by Defenders" to **29 October 2026**. The post itself shows no date. It says: "We release the weights of Le Chonk". The Hugging Face commit "Initial release" is timed at 2:11 pm UTC that day, and a technical report was added on 2 November. The card describes "a 1 trillion-parameter natively multimodal Mixture-of-Experts model" with "49 billion active parameters per token (52 billion including embeddings and output layers)". It has 128 routed experts (4 active per token) and 1 shared expert, and a 1M context. The docs page counts 1,050B total and 52B active and marks the model GA. The post says: "Starting today, Mistral Large 4 is priced at $0.70 input / M, $0.07 cached input / M, and $2.10 output / M tokens." The October roundup recorded US$1.36, US$0.14 and US$4.18 on the preview docs card, so the new price is about half (arithmetic: 51%, 50% and 50%). Mistral publishes no GA date.

Mistral's models table also shows hosted retirements. Mistral Large 3 and Mistral Medium 3.5 were deprecated on 31 October 2026 and retire on 30 April 2027, with Mistral Large 4 as the replacement. Codestral 25.08 was scheduled to retire on 31 December 2026, with no replacement listed. On 1 January 2027 its model page still read "This model is deprecated since November 30, 2026", and Mistral had published no notice that the retirement took place. See [model retirements, December 2026](/news/model-retirements-december-2026/).

**Mistral 5 Nano and Mistral 5 Flash.** Mistral announced both on **17 December 2026** as previews: "These are preview releases; more improvement coming soon." The Hugging Face repositories are named `NemoChonk-Nano-95B-A7B-Preview` and `NemoChonk-Flash-422B-A24B-Preview`. Their public history starts at 4:29 pm UTC on 17 December.

| | Mistral 5 Nano | Mistral 5 Flash |
| --- | --- | --- |
| Parameters (card) | 95.2B total, 6.7B active | 422.1B total, 24.1B active |
| Context | 1M | 1M; docs list 256K maximum output |
| Input | Text and image | Text and image |
| Hardware (card) | "1x H100 or 1x H200 (FP8)", MXFP4 weights | "8xH100, 4xH200, 2xB200 or 2xB300" |
| API price per 1M tokens (input / cached / output) | US$0.105 / US$0.0125 / US$0.30 | US$0.21 / US$0.025 / US$0.60 |

The Flash card says: "Mistral 5 Flash Preview was jointly pretrained with NVIDIA through the Nemotron Coalition." NVIDIA's 1 December press release corroborates the partnership from NVIDIA's side. It lists Mistral among the Nemotron Coalition partners whose datasets, agent traces and expertise feed Nemotron 4.

Mistral says: "Our 95B Mistral 5 Nano outperforms Mistral Large 4 while running over 15x faster!" A model about a tenth the size of Large 4 (arithmetic: 95.2B against 1,050B) beating it is a large claim. It has not been reproduced. The Flash card cites Artificial Analysis: 40.4 for Flash against 40.6 for DeepSeek V4.1 Flash 1214 on the Intelligence Index v5.0.2. On the Coding Agent Index v2.1 it gives 43.1 against 49.0, with Flash run in Mistral Vibe and DeepSeek in its own harness. We did not check these on Artificial Analysis.

The licence has three names: "Mistral Ecosystem Open-Weight 5 license" in the blog, "Mistral 5 Ecosystem Open-Weight License" in the file, and "Mistral Ecosystem Open Weight License" on the Flash docs page. Read the file. It is covered above.

**Also from Mistral:** **Mistral Multimodal Embed** (30 November). It has 1.24B parameters under Apache 2.0 and maps images, video clips (as 16 frames) and text into one 1024-dimension space. Weights and inference code are on Hugging Face.

### MiniMax M4: labelled open-weight, not yet downloadable

MiniMax's release notes list **MiniMax M4** on **3 December 2026**: "New Open-Weight Flagship: Scaling Model Intelligence Under Compute Constraints." The undated blog post gives "2.74 trillion total parameters, 66 billion active parameters per token, and a 1-million-token context window". It says that "All 68 attention layers of M4 adopt our newly proposed sparse attention mechanism, MSA2". On the weights, it says "we will continue to open-source the model weights" and "We hope to complete this within the next few weeks", after internal and third-party safety evaluations. The GitHub README says "We will release the weights soon." It holds the technical report and no licence file. On 31 December the newest repositories in MiniMax's Hugging Face organisation dated from November, and none was M4.

Per 1M tokens, MiniMax-M4 costs US$0.80 input, US$3.10 output and US$0.05 cache read on Standard hosting. With US hosting by partners it costs US$1.20, US$4.65 and US$0.075. MiniMax-M4-Highspeed costs US$1.60, US$6.20 and US$0.10. No cache-write price is published. MiniMax-M3 now sits under "Legacy Models".

MiniMax claims that "M4 deployed on Huawei's 950DT delivers 3× the throughput of Kimi K3.1 deployed on NVIDIA's most advanced GB300", at 100 tokens per second output speed, citing SemiAnalysis for the Kimi data. That compares different chips with a third-party number for the rival, and it is not reproduced. The one benchmark figure in the text is 38.2 on Posttrain Bench v1.2. Earlier, on 10 November, MiniMax's release notes listed **MiniMax H3 Image** as "A leading open-weight image model"; we did not read its licence. See [MiniMax](/tools/minimax/).

### Tencent: the Hy4 line

- **Hy4.** The card says: "The language backbone comprises 770B total parameters, of which 49B are activated per token", with a 1M (1,048,576-token) context. The repository was created on 29 October. Its earliest visible commit is dated 20 November.
- **Hy4-flash** (repository created 17 November) and **Hy4.1-flash** (repository created 22 December, earliest visible commit 24 December). Both cards describe "220B total parameters (including 64B Engram parameters)" and "just 12B active parameters per token". Their tables split that into 11.3B text and 0.43B vision parameters. Both have up to a 1M context and text and image input. Hy4.1-flash also comes as an INT4 build.

None of the cards states a release date, and we read no dated Tencent announcement. The licence is covered above.

### Baidu: ERNIE 5.5 Flash Preview

Baidu's **ERNIE 5.5 Flash Preview** repository was created on **23 November 2026** and is tagged `apache-2.0`. The card gives "280B total parameters, 14B of them active per token, and a 1M-token context window", text in and text out, with thinking on by default. Baidu says: "ERNIE 5.5 Flash Preview is an intermediate checkpoint from post-training." The default repository has FP4 expert weights, and separate FP8 and BF16 repositories are published. On Terminal-Bench 4.0 Baidu reports 46.5. For DeepSeek-V4.1-Flash-1017 it shows 42.3 as reported and 40.9 in Baidu's own run.

The Preview is fine-tuned from **ERNIE 5.5 Flash Base**, which has its own "ERNIE 5.5 Flash Base Model License Agreement v1.0" ("Release date: November 5, 2026"). Section 4.3 covers "Commercial Use with Annual Revenue of Related Products or Services above US$50 million". Above that you need separate prior written authorisation. At or below it, section 4.2 asks for a one-time use notice to Baidu. Commercial products must show "Powered by ERNIE". Section 5.5 forbids using the materials or their outputs "to improve any other artificial intelligence model or machine-learning system", apart from derivative models. Section 1.11 defines the licence Territory as "all geographical areas worldwide other than the European Union, the United Kingdom and South Korea". The Preview card says its Apache 2.0 licence "covers the ERNIE 5.5 Flash Preview weights only" and that the Base "remains under its own license". Baidu does not say whether the Base terms reach the Preview.

### Meta: Muse Glimmer 1.5

The **Muse Glimmer 1.5** card gives "License: apache-2.0", "Model Release Date: December 2026", about 29.6B total parameters in a dense transformer, and a "1M+" context. The repository was created on 10 December and is not gated. Meta's research post is dated **18 December 2026** and says: "Muse Glimmer 1.5 is available now on dev.meta.ai and Hugging Face in full precision, plus two quantized variants and DFlash-2 drafters." It adds: "We're releasing Muse Glimmer 1.5 under Apache 2.0." Meta says 1.5 is stronger "without increasing model size".

On DeepSWE v1.1, Meta's table shows Glimmer 1.5 at 74.1 (run at xhigh effort) against 4.4 for Glimmer 1.0 (run at high effort). In the same table, Qwen4-35B-A3B scores 63.0. A 16.8-fold jump (arithmetic) between two versions of the same size, run at different effort settings, is implausible as a like-for-like gain. The 74.1 also carries an asterisk with no footnote. See [Meta Muse Spark and Llama](/tools/meta-llama/).

### NVIDIA: Nemotron 4 on the roadmap, small Nemotron releases now

At GTC Washington, D.C. on **1 December 2026**, NVIDIA said that "NVIDIA Nemotron 4 Super will be the first to debut in the new Nemotron 4 open model family, coming in early 2027", "followed by Ultra and Lightning models". It claims Nemotron 4 Super "achieves up to 5x higher throughput across coding, math and multilingual benchmarks". It names no baseline, no licence and no parameter count, for a model that is not out yet.

- **Nemotron 3.5 Decision 8B.** The press release calls it "a compact 8-billion-parameter model" for judgments "such as how to classify a document or ticket, which model or tool to select", and when to escalate. The card gives 15 December 2026 as the release date, the OpenMDW-1.1 licence, a 131,072-token maximum input, and "This model is ready for commercial or non-commercial use."
- **Nemotron-Labs Cascade-3-30B-A3B** (repository created 18 December). It is "an open 30B Mixture-of-Experts (MoE) model with 3B activated parameters", post-trained from Nemotron-3-Nano-30B-A3B-Base, under OpenMDW-1.1, with a 1,048,576-token context. The card states no release date.

Hugging Face also lists Nemotron 3.5 Transcribe, Embed and Rerank repositories. The first of them were created in October 2026 (Hub API), before this period. The press release does not mention them, and their release dates are not published. See [NVIDIA AI](/tools/nvidia-ai/) and the [Nemotron 3 entry](/news/nvidia-nemotron-3/).

### Cohere Transcribe 2 and Perplexity Hydra 1 Flash

**Cohere Transcribe 2** (7 December 2026) comes as `cohere-transcribe-2.0` (2B) and `cohere-transcribe-2.0-nano` (450M), both Apache 2.0 and "trained on 14 languages". Cohere reports a 4.39% word error rate across seven English datasets on the Hugging Face Open ASR Leaderboard, and calls it "the most accurate open-weight model on the Open ASR Leaderboard". That is Cohere's reading of a public leaderboard; we did not check the leaderboard. See [Cohere](/tools/cohere/).

**Perplexity Hydra 1 Flash** is Perplexity's own open-weight model. The card gives "License: mit", 321B total parameters with "8 of 288 experts active per token", post-trained from GLM-5.3-Flash with reinforcement learning and rank-32 LoRA. GLM-5.3-Flash is itself tagged MIT. The card does not state the active parameter count, the context window or a release date. Perplexity's API changelog added `perplexity/hydra-1-flash` on 16 December at US$0.15 input, US$0.03 cached and US$0.50 output per million tokens. It has a 1,048,576-token context and, after a correction, a 128,000-token maximum output. A later December entry, with no day given, moved the Agent API `medium` effort level to Hydra as `medium@2026-12-17.0`. On 22 December it went back to the `medium@2026-11-11.0` configuration, which uses GPT-6 Luna. Pin `medium@2026-12-17.0` if you want Hydra. See [Perplexity](/tools/perplexity/).

### Google: Gemma variants, no new core Gemma

Google's Gemma releases page (ai.google.dev/gemma/docs/releases now redirects to gemma.ai) lists no new core model after Gemma 4 12B Unified on 3 June 2026. It lists four specialised releases: EmbeddingGemma 2 (6 October), CellGemma (1 December, E4B), MedGemma 2 (3 December, E4B and 26B A4B) and EmbeddingGemma for Biomedicine (17 December). The last has "440M (text and image) and 270M (text-only) active parameter sizes (740M unified checkpoint)". The releases page gives no licence for these variants. Google Research's MedGemma 2 post describes a 26B MoE model activating 4B parameters per token, built on Gemma 4, with native tool calling for SQL and FHIR queries. It is available on Hugging Face, Ollama, llama.cpp, MLX, LiteRT-LM and Model Garden. The post links to Health AI Developer Foundations terms of use, and says the models are "intended to be used as a starting point". Google reports a relative accuracy gain over Gemma 4 on MedCalc-Bench-Verified of 10% for the 26B model and 56% for E4B. See [Google Gemini](/tools/google-gemini/).

### Ai2 and Amazon

**Ai2** described its next Olmo on **10 December 2026**: "a mixture-of-experts model with 72.6 billion total parameters and 4.1 billion active per token". "Using a single slice of 3,072 Cloud TPU v4 chips, we pretrained the model on 14 trillion tokens in 17.8 days." Checkpoints are available only through early access "for noncommercial research", and "We're targeting an early 2027 release". The Hugging Face repository is manually gated and tagged "other". Ai2 also released **Molmo 3** 4B and 8B weights on 3 December, both tagged `apache-2.0` on the Hub. Its 17 December update says: "We plan to release the full set of training data early next year."

**Amazon Ergo**, in one line: on 1 December Amazon released Ergo with open weights (1.1T total, 55B active, 1M context), under the Amazon Ergo Open-Weights License. That licence needs a separate written agreement only for MaaS businesses above US$20 million revenue in any 12 months. See [AWS re:Invent 2026](/news/aws-reinvent-2026/).

### After 23 December, and two earlier releases

This entry was first written on 23 December. Four open-weight releases came after that date, and two earlier ones were missing. Dates marked "repository created" come from the Hugging Face Hub API, read on 1 January 2027. Every benchmark is the vendor's own.

- **Ling-3.3-flash** (inclusionAI, repository created 24 December). The card gives "560B total parameters and 25B active per token" in a hybrid-linear mixture-of-experts model with 512 routed experts, 1 shared and 8 active, a 1M-token context, and text, image and video input. It is tagged MIT and states no release date. inclusionAI reports 41 on the Artificial Analysis Intelligence Index v5.1.1, against 30 for Ling-3.2-flash; we did not check the index. An MXFP4 build followed on 30 December.
- **MiniCPM-o 5.5** (OpenBMB, repository created 28 December). A 35B-A3B mixture-of-experts model that takes video, audio and text in and returns text and speech, under Apache 2.0 for "model weights and code". OpenBMB calls it "the world's first native full-duplex omni-modal agent model". The card does not state a context window. Its claim to beat three rival models "respectively" pairs its own scores with theirs in an unclear way, and one pairing reads 60.0 against 61.5, so check the benchmarks before you rely on the comparison.
- **LLaDA3.0-Live** (inclusionAI, repository created 28 December, Hub tag Apache 2.0) and **LLaDA3.0-Air-Preview** (30 December, Hub tag MIT). We read only the Hub listings, not the cards.
- **Nemotron-Labs Dory2.0-4B** (NVIDIA, card release date 22 December; BF16 and NVFP4 repositories created 20 December). The card calls it "a 4B-parameter looped language model", with up to 256K tokens of context, text in and text out, under OpenMDW-1.1. It calls it "a research model for general-purpose reasoning" and also says "This model is ready for commercial or non-commercial use." The loop count can be set per request, trading compute for accuracy.
- **Granite Switch 4.2 8B Preview** (IBM, card release date 17 December; repository created 14 December). IBM says it "composes a base model, a Shadow Residual (SR) adapter and eleven activation probes into a single checkpoint": about 9.6B parameters in all on the 8B Granite 4.2 base, with a 131,072-token context, under Apache 2.0. IBM adds: "This is a preview checkpoint and not a production release."

Tencent's Hy4.1-flash, whose repository was created on 22 December, is covered above.

## Why it matters for builders

**Record the licence commit you accepted.** GLM-5.4's licence changed four hours after release, and Tencent's licence changed between preview and final release. Store the LICENSE commit hash next to the weights hash in your model inventory, and recheck it when you pull an update.

**Put the revenue test in your intake form.** Ask four questions every time: is there a revenue clause, what revenue does it count, over what period, and for which entity? Take a company with US$2 billion in annual revenue that does not sell inference. Kimi K3.1 Pro, Ergo, Hy4, Mistral Large 4 and GLM-5.4 need no separate agreement, because their agreement triggers apply to MaaS businesses. Kimi still requires the "Kimi K3.1-Pro" display on products above 100 million monthly users or US$20 million monthly revenue. Mistral 5 Nano and Flash need a signed licence before it uses them for anything beyond temporary testing, even internally. A small inference reseller sees it the other way round: Mistral Large 4 and Mistral 5 require a deal at any size. See [software licensing and vendor lock-in](/guides/software-licensing-and-vendor-lock-in/).

**The single-GPU tier got better, with conditions.** Mistral's card says Mistral 5 Nano runs on one H100 or H200, with a 1M context and image input. That only helps if your company falls below the Mistral 5 thresholds. Otherwise, the openly licensed options of a similar class are Qwen4-35B-A3B (Apache 2.0, 3B active), Muse Glimmer 1.5 (Apache 2.0, about 29.6B dense) and Cascade-3-30B-A3B (OpenMDW-1.1). ERNIE 5.5 Flash Preview (Apache 2.0, 14B active of 280B) and Hy4.1-flash (Tencent Hy License, 12B active of 220B) have small active counts but much larger totals. See [mixture of experts](/glossary/mixture-of-experts/).

**Pin DeepSeek if you need stable behaviour.** `deepseek-flash` changed model twice in two months under the same name and price, and the legacy names moved with it. If your evaluations or regression tests run against the API name, rerun them, or self-host the MIT checkpoint you validated.

**"Open-weight" in a press release is not a download.** MiniMax M4 and Kimi K3.2 Flash were announced as open-weight. On 31 December neither had downloadable weights or a published licence. Do not plan self-hosting or a licence review around either until the files exist.

**Check the gated and domain terms.** MedGemma 2 comes under the Health AI Developer Foundations terms, not core Gemma's licence. The next Olmo is for noncommercial research only until its full release. Qwen4-Max has no weights at all, and anyone on `qwen4-max-preview` now pays the standard rate without changing code.

**Treat this period's benchmark jumps as claims.** DeepSeek's 22-point Terminal-Bench gain, Glimmer's DeepSWE jump from 4.4 to 74.1, Nano beating Large 4 and MiniMax's cross-chip throughput ratio are all vendor figures, and some compare runs at different effort settings or on different hardware. Run your own [evaluations](/guides/llm-evaluation-methods/) on your own tasks.

## What is not known yet

- **Licences not published:** MiniMax M4, Kimi K3.2 Flash and Nemotron 4. Parameter counts are not published for K3.2 Flash or Nemotron 4, and Hydra 1 Flash's active parameter count is not stated.
- **Release dates not published:** Mistral Large 4's GA date, Hydra 1 Flash's weights date, and Tencent's Hy4 line (the cards give none).
- **Counting differences:** Qwen4-35B-A3B is 3B active on the card and about 3.8B in Hugging Face's post. Mistral Large 4 is "1 trillion" on the card and 1,050B in the docs.
- **Legal questions for a lawyer:** whether ERNIE 5.5 Flash Base's terms, including its exclusion of the EU, the UK and South Korea, reach the Apache 2.0 Preview fine-tuned from it. The next Olmo's licence text is gated and we could not read it.
- **Unchecked third-party figures:** the Artificial Analysis scores Mistral cites, the Open ASR Leaderboard rank Cohere cites, and the SemiAnalysis figure MiniMax cites.
- **Late-December gaps:** Ling-3.3-flash's release date and MiniCPM-o 5.5's context window are not stated on their cards.

## Sources

1. Alibaba Cloud, "Alibaba Unveils Qwen4-Max: New AI Teammate for Work, Creativity, and Discovery" (16 November 2026): [https://www.alibabacloud.com/press-room/alibaba-unveils-qwen4-max](https://www.alibabacloud.com/press-room/alibaba-unveils-qwen4-max)
2. Alibaba Cloud Model Studio, "Qwen4-Max" model page (last updated 11 December 2026; fetched 2026-12-31): [https://www.alibabacloud.com/help/en/model-studio/qwen4-max](https://www.alibabacloud.com/help/en/model-studio/qwen4-max)
3. Alibaba Cloud Model Studio, "Newly released models" (fetched 2026-12-31): [https://www.alibabacloud.com/help/en/model-studio/newly-released-models](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
4. Qwen, "Qwen4-35B-A3B" model card (repository created 3 December 2026; fetched 2026-12-31): [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
5. QwenCloud, "Qwen4-35B-A3B" model page (fetched 2026-12-31): [https://www.qwencloud.com/models/qwen4-35b-a3b](https://www.qwencloud.com/models/qwen4-35b-a3b)
6. Hugging Face, "Qwen4" welcome post (4 December 2026; cited for its active-parameter count only): [https://huggingface.co/blog/qwen4](https://huggingface.co/blog/qwen4)
7. Moonshot AI, "Kimi-K3.1-Pro" model card and LICENSE (repository created 2 November 2026; fetched 2026-12-31): [https://huggingface.co/moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
8. Moonshot AI, "Kimi K3 License" (fetched 2026-12-31): [https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE](https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE)
9. Moonshot AI, "Kimi K3.2 Flash" (22 December 2026 per page metadata, no visible date; fetched 2026-12-31): [https://www.kimi.ai/blog/kimi-k3-2-flash](https://www.kimi.ai/blog/kimi-k3-2-flash)
10. Moonshot AI, Kimi API "Models overview" (fetched 2026-12-31): [https://platform.kimi.ai/docs/api/models-overview](https://platform.kimi.ai/docs/api/models-overview)
11. Z.ai, "GLM-5.4" model card, LICENSE and commit history (23 December 2026; fetched 2026-12-31): [https://huggingface.co/zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
12. Z.ai, GLM-5.4 LICENSE at the initial commit cd20088 (23 December 2026): [https://huggingface.co/zai-org/GLM-5.4/blob/cd20088dd857fdd2f08cf7a040e7d82a1133e32c/LICENSE](https://huggingface.co/zai-org/GLM-5.4/blob/cd20088dd857fdd2f08cf7a040e7d82a1133e32c/LICENSE)
13. Z.ai, "GLM-5.3 License" (fetched 2026-12-31): [https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE](https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE)
14. Z.ai, "GLM-5.3-Flash" model card (cited for its MIT tag; fetched 2026-12-31): [https://huggingface.co/zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
15. Z.ai, "zai-org/GLM-5" GitHub README (fetched 2026-12-31): [https://github.com/zai-org/GLM-5](https://github.com/zai-org/GLM-5)
16. Z.ai, "GLM-5.4" developer docs (fetched 2026-12-31): [https://docs.z.ai/guides/llm/GLM-5.4](https://docs.z.ai/guides/llm/GLM-5.4)
17. Z.ai, "Pricing" (fetched 2026-12-31): [https://docs.z.ai/guides/overview/pricing](https://docs.z.ai/guides/overview/pricing)
18. Mistral AI, "GLM-5.4 is now available on Mistral Cloud, on day zero" (2 December 2026): [https://mistral.ai/news/glm-5-4/](https://mistral.ai/news/glm-5-4/)
19. DeepSeek, API Docs "Change log" (entries of 17 October, 14 December and 25 December 2026; fetched 2026-12-31): [https://api-docs.deepseek.com/updates](https://api-docs.deepseek.com/updates)
20. DeepSeek, "Models & Pricing" (fetched 2026-12-31): [https://api-docs.deepseek.com/quick_start/pricing/](https://api-docs.deepseek.com/quick_start/pricing/)
21. DeepSeek, "DeepSeek-V4.1-Flash-1214" model card (14 December 2026; fetched 2026-12-31): [https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
22. Mistral AI, "News" index (cited for the 29 October date; fetched 2026-12-31): [https://mistral.ai/news](https://mistral.ai/news)
23. Mistral AI, "Le Chonk: Built for Coders, Trusted by Defenders" (29 October 2026, per the news index): [https://mistral.ai/news/mistral-large-4-oss/](https://mistral.ai/news/mistral-large-4-oss/)
24. Mistral AI, "Mistral-Large-4-1T-A52B" model card, LICENSE and commit history (29 October 2026; fetched 2026-12-31): [https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
25. Mistral AI, "Mistral Large 4" docs model page (fetched 2026-12-31): [https://docs.mistral.ai/models/mistral-large-4-0](https://docs.mistral.ai/models/mistral-large-4-0)
26. Mistral AI, "Mistral-Large-3-675B-Instruct-2512" model card (cited for its Apache 2.0 tag; fetched 2026-12-31): [https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512)
27. Mistral AI, "Models" overview and deprecation table (fetched 2026-12-31): [https://docs.mistral.ai/getting-started/models/](https://docs.mistral.ai/getting-started/models/)
28. Mistral AI, "Mistral 5. Nano and Flash" (17 December 2026): [https://mistral.ai/news/mistral-5/](https://mistral.ai/news/mistral-5/)
29. Mistral AI, "NemoChonk-Flash-422B-A24B-Preview" model card, LICENSE.md and commit history (17 December 2026; fetched 2026-12-31): [https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
30. Mistral AI, "NemoChonk-Nano-95B-A7B-Preview" model card (fetched 2026-12-31): [https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
31. Mistral AI, "Mistral 5 Flash" docs model page (fetched 2026-12-31): [https://docs.mistral.ai/models/mistral-5-flash](https://docs.mistral.ai/models/mistral-5-flash)
32. Mistral AI, "Introducing Mistral Multimodal Embed" (30 November 2026): [https://mistral.ai/news/mistral-multimodal-embed/](https://mistral.ai/news/mistral-multimodal-embed/)
33. MiniMax, "Release Notes: Models" (entries of 10 November and 3 December 2026; fetched 2026-12-31): [https://platform.minimax.io/docs/release-notes/models](https://platform.minimax.io/docs/release-notes/models)
34. MiniMax, "MiniMax M4: The Intelligence Frontier Under Compute Constraints" (undated post; fetched 2026-12-31): [https://www.minimax.io/blog/m4](https://www.minimax.io/blog/m4)
35. MiniMax, "MiniMax-M4" GitHub repository (3 December 2026; fetched 2026-12-31): [https://github.com/MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4)
36. MiniMax, "Pricing Overview" (fetched 2026-12-31): [https://platform.minimax.io/docs/guides/pricing-paygo](https://platform.minimax.io/docs/guides/pricing-paygo)
37. Tencent, "Hy4.1-flash" model card and LICENSE (repository created 22 December 2026; fetched 2026-12-31): [https://huggingface.co/tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
38. Tencent, "Hy4" model card (repository created 29 October 2026; fetched 2026-12-31): [https://huggingface.co/tencent/Hy4](https://huggingface.co/tencent/Hy4)
39. Tencent, "Hy4-flash" model card (repository created 17 November 2026; fetched 2026-12-31): [https://huggingface.co/tencent/Hy4-flash](https://huggingface.co/tencent/Hy4-flash)
40. Tencent, "Hy4-preview" model card (repository created 27 August 2026; cited for its Apache 2.0 tag; fetched 2026-12-31): [https://huggingface.co/tencent/Hy4-preview](https://huggingface.co/tencent/Hy4-preview)
41. Baidu, "ERNIE-5.5-Flash-Preview" model card and LICENSE (23 November 2026; fetched 2026-12-31): [https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)
42. Baidu, "ERNIE 5.5 Flash Base Model License Agreement v1.0" (release date 5 November 2026): [https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE](https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE)
43. Meta, "Muse-Glimmer-1.5-30B" model card (December 2026; fetched 2026-12-31): [https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
44. NVIDIA, "NVIDIA Open Models Advance Frontier for Enterprises and Industries" (1 December 2026): [https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)
45. NVIDIA, "NVIDIA-Nemotron-3.5-Decision-8B-BF16" model card (release date 15 December 2026 per the card): [https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16)
46. NVIDIA, "Nemotron-Labs-Cascade-3-30B-A3B" model card (repository created 18 December 2026; fetched 2026-12-31): [https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
47. Cohere, "Introducing Transcribe 2" (7 December 2026): [https://cohere.com/blog/transcribe-2](https://cohere.com/blog/transcribe-2)
48. Perplexity, API "Changelog" (entries of 16 and 22 December 2026, and one December 2026 entry with no day; fetched 2026-12-31): [https://docs.perplexity.ai/changelog](https://docs.perplexity.ai/changelog)
49. Perplexity, "hydra-1-flash" model card (fetched 2026-12-31): [https://huggingface.co/perplexity-ai/hydra-1-flash](https://huggingface.co/perplexity-ai/hydra-1-flash)
50. Google, "Gemma releases" (latest entry 17 December 2026; fetched 2026-12-31): [https://gemma.ai/models/releases/](https://gemma.ai/models/releases/)
51. Google Research, "Introducing MedGemma 2: our most capable open model for health AI developers" (3 December 2026): [https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)
52. Ai2, "Training the next Olmo with Google Cloud TPUs" (10 December 2026): [https://allenai.org/blog/google-cloud-neurips](https://allenai.org/blog/google-cloud-neurips)
53. Ai2, "Olmo-Research-Preview-72B-A4B-Base" gated repository (created 15 December 2026; fetched 2026-12-31): [https://huggingface.co/allenai/Olmo-Research-Preview-72B-A4B-Base](https://huggingface.co/allenai/Olmo-Research-Preview-72B-A4B-Base)
54. Ai2, "Molmo 3" (3 December 2026, updated 17 December 2026): [https://allenai.org/blog/molmo3](https://allenai.org/blog/molmo3)
55. Amazon Frontier Model Research, "Introducing Amazon Ergo" (1 December 2026): [https://www.aboutamazon.com/amazon-ergo](https://www.aboutamazon.com/amazon-ergo)
56. AWS, "Amazon Ergo" product page (fetched 2026-12-31): [https://aws.amazon.com/products/ergo/](https://aws.amazon.com/products/ergo/)
57. Amazon FMR, "Amazon Ergo Open-Weights License", LICENSE.md in the Ergo repository (release commit 1 December 2026; fetched 2026-12-31): [https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md)
58. Meta research blog, "Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models" (18 December 2026; fetched 2027-01-01): [https://research.meta.ai/blog/muse-glimmer-1-5](https://research.meta.ai/blog/muse-glimmer-1-5)
59. Mistral AI, "Codestral" 25.08 docs model page (fetched 2027-01-01): [https://docs.mistral.ai/models/codestral-25-08](https://docs.mistral.ai/models/codestral-25-08)
60. inclusionAI, "Ling-3.3-flash" model card (repository created 24 December 2026; fetched 2027-01-01): [https://huggingface.co/inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)
61. Hugging Face Hub API, inclusionAI models, newest first (fetched 2027-01-01): [https://huggingface.co/api/models?author=inclusionAI&sort=createdAt&direction=-1&limit=8](https://huggingface.co/api/models?author=inclusionAI&sort=createdAt&direction=-1&limit=8)
62. OpenBMB, "MiniCPM-o-5_5" model card (repository created 28 December 2026; fetched 2027-01-01): [https://huggingface.co/openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
63. NVIDIA, "NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16" model card (release date 22 December 2026 per the card; fetched 2027-01-01): [https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
64. IBM, "granite-switch-4.2-preview" model card (release date 17 December 2026 per the card; fetched 2027-01-01): [https://huggingface.co/ibm-granite/granite-switch-4.2-preview](https://huggingface.co/ibm-granite/granite-switch-4.2-preview)
65. Hugging Face Hub API, NVIDIA and IBM Granite models, newest first (fetched 2027-01-01): [https://huggingface.co/api/models?author=nvidia&sort=createdAt&direction=-1&limit=20](https://huggingface.co/api/models?author=nvidia&sort=createdAt&direction=-1&limit=20), [https://huggingface.co/api/models?author=ibm-granite&sort=createdAt&direction=-1&limit=8](https://huggingface.co/api/models?author=ibm-granite&sort=createdAt&direction=-1&limit=8)

## Further reading

- [Open-weight models, October 2026](/news/open-weight-models-october-2026/): the previous roundup, with the four US$20 million triggers and the Large 4 preview.
- [September 2026: big open weights, and more non-commercial licences](/news/open-weight-models-september-2026/): the roundup before that, including Hy4-preview.
- [August 2026: the month open weights came with conditions](/news/open-weight-models-august-2026/): the GLM-5.3 licence and the first revenue triggers.
- [Moonshot AI announces Kimi K3](/news/kimi-k3/): the licence K3.1 Pro copies.
- [DeepSeek-V4.1-Flash](/news/deepseek-v4-1-flash/): the architecture behind the 1214 checkpoint.
- [Mistral Small 4](/news/mistral-small-4/): an earlier Mistral release, to compare against the new licences.
- [NVIDIA ships the Nemotron 3 family](/news/nvidia-nemotron-3/): the generation before Nemotron 4.
- [Model retirements, December 2026](/news/model-retirements-december-2026/): the retirement calendar for this period.
- [AWS re:Invent 2026](/news/aws-reinvent-2026/): the event where Amazon launched Ergo.
- [Alibaba Qwen](/tools/alibaba-qwen/), [Moonshot AI (Kimi)](/tools/moonshot-kimi/), [DeepSeek](/tools/deepseek/), [Mistral AI](/tools/mistral-ai/), [MiniMax](/tools/minimax/), [NVIDIA AI](/tools/nvidia-ai/), [Meta Muse Spark and Llama](/tools/meta-llama/), [Cohere](/tools/cohere/) and [Perplexity](/tools/perplexity/): the vendor pages.
- [The LLM landscape in 2026](/comparisons/llm-landscape-2026/): where these models sit against the closed ones.
- [Software licensing and vendor lock-in](/guides/software-licensing-and-vendor-lock-in/): how to read a model licence.
- [Mixture of experts](/glossary/mixture-of-experts/): why total and active parameter counts differ so much.
