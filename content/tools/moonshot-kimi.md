---
title: "Moonshot AI (Kimi)"
description: "Moonshot AI's Kimi models: Kimi K3.2 Flash (December 2026), Kimi K3.1 Pro and Highspeed (October 2026, weights now on Hugging Face), Kimi K3 (2.8T total, 104B active MoE, 1M context), the revenue triggers in their licences, API prices, cloud availability and the K2 retirement."
date: 2026-10-28
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-10-28
tags: ["open-weight", "llm", "moonshot", "kimi", "mixture-of-experts", "model-provider", "api", "licensing"]
tool_category: "AI"
related:
  - glossary/mixture-of-experts
  - glossary/llm
  - tools/deepseek
  - tools/minimax
  - tools/alibaba-qwen
  - tools/amazon-bedrock
  - comparisons/llm-landscape-2026
  - news/open-weight-models-october-2026
  - guides/software-licensing-and-vendor-lock-in
---

**Moonshot AI** builds the **Kimi** models and the Kimi assistant apps, and sells API access through its developer platform. Its current models are **Kimi K3.2 Flash** (announced 22 December 2026), **Kimi K3.1 Pro** and **K3.1 Pro Highspeed** (announced 23 October 2026) and **Kimi K3** (July 2026). Kimi K3 and Kimi K3.1 Pro (repository created 2 November 2026) are published as open weights under bespoke licences with the same revenue triggers. K3.2 Flash is on the Kimi API, but its weights and licence are not yet published as of 31 December 2026. Every benchmark on this page is Moonshot's own unless it says otherwise.

Moonshot AI is based in Beijing and was founded in March 2023 by Yang Zhilin, Zhou Xinyu and Wu Yuxin (per Wikipedia, citing TechCrunch and Moonshot). The wiki groups it with the Chinese open-weight labs in the [2026 LLM landscape](/comparisons/llm-landscape-2026/).

## The current line-up

As of 31 December 2026:

| Model | Announced | Shape | Context | Weights and licence |
|---|---|---|---|---|
| **Kimi K3.2 Flash** | 22 December 2026 (page metadata; the post shows no date) | Not published | 1M tokens | Weights and licence not yet published (the post promises them "in the coming weeks"); the API is already listed in Moonshot's docs |
| **Kimi K3.1 Pro** | 23 October 2026 | 2.8T total, 104B active MoE, 93 layers (model card) | 1,048,576 tokens | On Hugging Face (repository created 2 November 2026); Kimi K3.1-Pro License (revenue triggers, see below) |
| **Kimi K3.1 Pro Highspeed** | 23 October 2026 | Same model, served faster | 1,048,576 tokens | API only; the weights are K3.1 Pro's |
| **Kimi K3** | 16 July 2026; weights 27 July 2026 | 2.8T total, 104B active MoE, 16 of 896 experts per token | 1,048,576 tokens | Kimi K3 License (revenue triggers, see below) |

Moonshot's pricing page states: "All K3 series models support a 1,048,576-token context window."

### Kimi K3.1 Pro

Moonshot introduces it as "the first model in our new K3.1 series and our most capable 3T-class open-weight model to date" and "a post-trained version of Kimi K3". The Highspeed variant "delivers 2-3× the speed of K3.1 Pro"; Moonshot's model overview says `kimi-k3.1-pro-highspeed` "has the same parameters as" `kimi-k3.1-pro` and does not describe any other difference.

**Weights.** Moonshot's launch post said "The full model weights will be released by Nov 4." The repository `moonshotai/Kimi-K3.1-Pro` was created, with its first commit, on 2 November 2026 (Hugging Face Hub API); this page found no dated Moonshot note on the release. The card gives 2.8T total and 104B active parameters, the same as Kimi K3, with 93 layers, a 1,048,576-token context, "MXFP4 weights / MXFP8 activations" and "Text, Image" as its modalities. The one architecture change it names: "Compared with Kimi K3, we replace the full-attention Gated MLA layers with Gated DeepSeek Sparse Attention (Gated DSA) layers".

Moonshot is unusually direct about one limit: "K3.1 Pro's cyber capability remains behind that of frontier proprietary models that have been publicly available for at least three months", and its weights policy says it aims "not to release open weights that would extend the absolute frontier of cyber capability."

**Moonshot-reported, not reproduced:** 65.7% on Terminal-Bench 4.0 (listing Claude Opus 5.5 at 66.4% and GPT-6 Astra at 58.2%), 64.4 on OfficeQA Pro v2, and a hallucination rate of 8.3% on its own Kimi Hallu Bench (hard, with tools) against 23.4% for K3. **Independent:** Artificial Analysis measured 67% on Terminal-Bench 4.0 and scores the model 46 on its Intelligence Index v5.0 (27 October 2026); Vals ranks it ninth of 29 on Vals Index v2.2 at 62.52%.

### Kimi K3.2 Flash

Moonshot's first Flash model. The blog post shows no date; its page metadata gives 22 December 2026. Moonshot places it below K3.1 Pro: "within the Kimi model family, K3.1 Pro is still stronger on more demanding tasks". The post gives a 1M context window and says the model "has been adapted and optimized on a variety of chips", naming Huawei Ascend 950DT and T-Head Zhenwu M890. It publishes no parameter count, no licence and no benchmark figures in text (the results are in an image).

The post says "We'll roll out API access and open the model weights in the coming weeks." Moonshot's own docs had moved faster by 31 December: the models overview lists `kimi-k3.2-flash`, and the quickstart says "Before calling Kimi K3.2 Flash, make sure your account has an available balance", with `max_completion_tokens` defaulting to 131,072 and settable up to 1,048,576. This page did not test a call. There is no K3.2 Flash repository in Moonshot's Hugging Face organisation as of 31 December 2026, so the weights are still to come.

### Kimi K3

Natively multimodal (text, image and video). The weights are on Hugging Face as `moonshotai/Kimi-K3`, with a native MXFP4 checkpoint. On Amazon Bedrock it has been generally available since 18 September 2026 with the full 1M context and explicit prompt caching.

### Earlier models

Moonshot's line ran through Kimi K1.5 (January 2025, per Wikipedia), Kimi K2 (weights July 2025, under a modified MIT licence), K2 Thinking (November 2025), K2.5 (January 2026), K2.6 (April 2026) and K2.7 Code (June 2026), the K2-generation dates being when each Hugging Face repository was created. **Moonshot planned to retire the K2 generation by the end of December 2026.** Its pricing page says K2-series models closed to new users from 31 October 2026, and on 1 January 2027 it still reads "We plan to retire all K2 series models by the end of December 2026". Its docs carry no notice that the retirement took place, and the models overview still lists `kimi-k2.7-code` and `kimi-k2.6` that day. Migrate to K3, K3.1 Pro or K3.2 Flash.

## Licence

**Kimi K3 License.** Moonshot pre-announced a "Modified MIT" licence for K3 and then shipped a bespoke licence. It requires a separate commercial agreement for Model-as-a-Service businesses with more than US$20 million revenue over any consecutive 12 months, and "Kimi K3" attribution above 100 million monthly active users or US$20 million monthly revenue. Internal use is exempt. It is one of several revenue-triggered licences that became common among Chinese open-weight labs in mid-2026; the [October open-weights roundup](/news/open-weight-models-october-2026/) compares how each measures its trigger.

**Kimi K3.1-Pro License.** Published with the weights; it is in the repository's first commit of 2 November 2026. A line-by-line comparison on 31 December 2026 found it identical to the Kimi K3 License except for the model name in the title and in the attribution line, which must read "Kimi K3.1-Pro". So the same triggers apply: a separate agreement for MaaS businesses whose group revenue "exceeds 20 million US dollars (or the equivalent in other currencies) in total over any consecutive 12 months", and attribution above 100 million monthly active users or US$20 million monthly revenue. The LICENSE file has not changed since the first commit. A procurement review done for K3 carries over.

**Kimi K3.2 Flash.** No weights and no licence published as of 31 December 2026. Do not assume it will match K3's.

## API prices

From Moonshot's pricing page (USD per million tokens, excluding taxes, first fetched 28 October 2026). The developer platform moved from `platform.moonshot.ai` to `platform.kimi.ai`, which the old host redirects to. The pricing tables do not render in a text reader, so on 1 January 2027 all four rows below were checked against the page source, which gives the same figures. The K3.2 Flash row also matches Moonshot's K3.2 Flash post and quickstart (31 December 2026).

| Model | Input | Cached input | Output | Cache write, 5 min | Cache write, 1 h |
|---|---|---|---|---|---|
| `kimi-k3.2-flash` | $0.30 | $0.006 | $1.20 | $0.30 | $0.60 |
| `kimi-k3.1-pro` | $2.00 | $0.20 | $10.00 | $2.00 | $4.00 |
| `kimi-k3.1-pro-highspeed` | $4.00 | $0.20 | $20.00 | $4.00 | $8.00 |
| `kimi-k3` | $3.00 | $0.30 | $15.00 | $3.00 | $6.00 |

K3.2 Flash costs 15% of K3.1 Pro on input and 12% on output (arithmetic), and Moonshot says its cached input is "98% less than uncached input". K3.1 Pro is a third cheaper than K3 on input and output. Highspeed doubles the price of K3.1 Pro for input, output and cache writes, not for cached input. Zero Data Retention is not a standard API option: Moonshot's ZDR guide says "ZDR is available on request to enterprise customers" whose business handles sensitive data or has data-retention requirements, through its sales team, and that the Batch API does not support it.

## Where to run it

| Route | K3.1 Pro | K3 |
|---|---|---|
| Kimi API (`platform.kimi.ai`) | Yes | Yes |
| Kimi apps (Kimi.ai, Kimi Work, Kimi Code) | Yes | Not checked |
| OpenRouter | Yes, Moonshot as the only provider | Not checked |
| Amazon Bedrock | Not as of 28 October 2026 | GA since 18 September 2026 |
| Alibaba Cloud Model Studio | Since 4 November 2026 (International) and 8 December 2026 (Global) | Since 19 August 2026 |
| Self-hosting from Hugging Face | Yes, under the Kimi K3.1-Pro License (repository created 2 November 2026) | Yes, under the Kimi K3 License |

Moonshot's docs list K3.2 Flash on the Kimi API on 31 December 2026; other hosts were not checked for it, and it has no weights to self-host yet. The Amazon Bedrock row was not re-checked on 31 December.

## When to use it

- **K3.1 Pro on the API** is worth evaluating against other frontier-adjacent models for agentic coding and office work, at a lower price than K3. Check data-residency requirements first: the Kimi API is Moonshot's own service.
- **K3 or K3.1 Pro self-hosted** are among the strongest open-weight options, but at 2.8T total parameters they need multi-node serving, and the licences' revenue triggers matter if you sell model access.
- **K3.2 Flash** is Moonshot's low-cost tier at $0.30 input and $1.20 output. With no published size, licence, weights or benchmark text, treat it as an API to test, not one to plan a self-hosted system around.
- **Anyone still on K2** should move now. New users have been cut off since 31 October 2026, and Moonshot planned to retire the K2 series by the end of December 2026. On 1 January 2027 its docs still listed two K2 models, so check that your K2 calls still answer until you have moved.

## Sources

1. Moonshot AI, "Kimi K3.1 Pro" (23 October 2026, per the post's image paths and independent coverage; the post shows no date): [https://www.kimi.ai/blog/kimi-k3-1-pro](https://www.kimi.ai/blog/kimi-k3-1-pro)
2. Moonshot AI, Kimi API pricing (fetched 28 October 2026): [https://platform.kimi.ai/docs/pricing/chat](https://platform.kimi.ai/docs/pricing/chat)
3. Moonshot AI, Kimi API models overview (fetched 28 October 2026): [https://platform.kimi.ai/docs/api/models-overview](https://platform.kimi.ai/docs/api/models-overview)
4. Moonshot AI, Kimi K3 model card and licence on Hugging Face: [https://huggingface.co/moonshotai/Kimi-K3](https://huggingface.co/moonshotai/Kimi-K3)
5. Moonshot AI, "Kimi K3" blog post: [https://www.kimi.com/blog/kimi-k3](https://www.kimi.com/blog/kimi-k3)
6. Amazon Bedrock, Kimi K3 model card: [https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html)
7. Artificial Analysis, "Kimi K3.1 Pro launch benchmarks" (23 October 2026): [https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks](https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks)
8. Artificial Analysis, Kimi K3.1 Pro model page (fetched 28 October 2026): [https://artificialanalysis.ai/models/kimi-k3-1-pro](https://artificialanalysis.ai/models/kimi-k3-1-pro)
9. Vals AI, Kimi K3.1 Pro (fetched 28 October 2026): [https://www.vals.ai/models/kimi_kimi-k3.1-pro](https://www.vals.ai/models/kimi_kimi-k3.1-pro)
10. Wikipedia, "Moonshot AI" (fetched 28 October 2026; secondary, for company founding facts): [https://en.wikipedia.org/wiki/Moonshot_AI](https://en.wikipedia.org/wiki/Moonshot_AI)
11. Moonshot AI, Kimi K3.1 Pro model card and LICENSE on Hugging Face (repository created and first commit 2 November 2026 per the Hub API; fetched 31 December 2026 and compared line by line with the Kimi K3 LICENSE): [https://huggingface.co/moonshotai/Kimi-K3.1-Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
12. Moonshot AI, "Kimi K3.2 Flash" (page metadata dates it 22 December 2026; the post shows no date; fetched 31 December 2026): [https://www.kimi.ai/blog/kimi-k3-2-flash](https://www.kimi.ai/blog/kimi-k3-2-flash)
13. Moonshot AI, Kimi K3.2 Flash quickstart (prices, 1M context, output limit; fetched 31 December 2026): [https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)
14. Moonshot AI, Kimi API models overview and pricing page, fetched again 31 December 2026 and 1 January 2027 (`kimi-k3.2-flash` listed, K2 models still listed, the K2 retirement sentence, the Highspeed sentence, and on 1 January all four price rows read from the page source): sources 2 and 3 above
15. Alibaba Cloud Model Studio, newly released models (`kimi-k3.1-pro` 4 November International and 8 December 2026 Global; updated 31 December 2026): [https://www.alibabacloud.com/help/en/model-studio/newly-released-models](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
16. Moonshot AI, "What is Zero Data Retention (ZDR)?" (fetched 1 January 2027): [https://platform.kimi.ai/docs/guide/zero-data-retention](https://platform.kimi.ai/docs/guide/zero-data-retention)

## Further reading

- [Gemini 4 Carbon, GPT-6.1 Terra, Kimi K3.1 Pro](/news/frontier-models-late-october-2026/): the K3.1 Pro launch in context
- [The 2026 LLM landscape](/comparisons/llm-landscape-2026/)
- [Open-weight models, October 2026](/news/open-weight-models-october-2026/)
- [DeepSeek](/tools/deepseek/), [MiniMax](/tools/minimax/) and [Alibaba Qwen](/tools/alibaba-qwen/): the other Chinese open-weight labs
- [Software licensing and vendor lock-in](/guides/software-licensing-and-vendor-lock-in/)
