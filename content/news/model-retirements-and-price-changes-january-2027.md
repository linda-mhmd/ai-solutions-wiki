---
title: "Model retirements and price changes, January 2027: Gemini rates double, Foundry drops Phi-4"
description: "On 1 January 2027 Google doubled its Gemini 3.x Flash, Flash TTS and Robotics ER 2 rates. Meta removed its Contributor tier on 16 December. Microsoft Foundry lists 38 model versions to retire in January and February, Phi-4 among them, and dates Opus 4.5 a month after Anthropic does."
date: 2027-01-01
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2027-01-01
categories: [News]
tags: [model-lifecycle, deprecation, retirement, pricing, migration, google, gemini, meta, muse-spark, microsoft-foundry, azure, phi, openai, anthropic, claude-code, claude-desktop]
related:
  - news/model-retirements-december-2026
  - news/claude-product-changes-late-december-2026
  - news/ai-2027-dates-set-so-far
  - tools/google-gemini
  - tools/meta-llama
  - tools/microsoft-phi
  - tools/azure-openai
  - tools/claude-code
  - guides/llm-cost-optimization
  - comparisons/llm-landscape-2026
---

Two price changes landed at the turn of the year, and the first weeks of 2027 carry a long run of retirement dates. On 1 January Google's pricing page doubled the rates for Gemini 3.6 and 3.8 Flash, the two Gemini 3.8 Flash TTS models and Gemini Robotics ER 2. On 16 December Meta removed the Contributor variants of Muse Spark, a discounted tier that let Meta train on what users sent, and calls to them now fail. Microsoft Foundry's retirement schedule lists 38 model versions for January and February 2027 by our count, among them five Phi-4 models on 17 January. Two Llama models appear in two sections of that schedule, and we count them once. Anthropic has four dated Claude product changes between 5 January and 16 February.

This entry adds these to our [December calendar](/news/model-retirements-december-2026/), which already lists the OpenAI, Anthropic, Google and Amazon Bedrock model dates for January to March. Numbers in the Sources column refer to the numbered list at the end.

## What is actually different

### Took effect, 4 December 2026 to 1 January 2027

| Date | Vendor and surface | What changed | What to do | Sources |
| --- | --- | --- | --- | --- |
| 4 to 15 Dec | Microsoft Foundry | `MAI-Transcribe-2-Streaming` (Preview, 4 Dec), `gpt-chat-latest` 2026-05-28 (Preview, 8 Dec), `Ministral-3B` and `mistral-medium-2505` (9 Dec) and `DeepSeek-V4-Pro-0813` (Preview, 15 Dec) passed their retirement dates | `ministral-ministral-4b-instruct` for Ministral-3B and `mistral-medium-3-5` for mistral-medium-2505. None listed for the others | 5 |
| 16 Dec | Meta Model API and Muse Code pay-as-you-go | `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` removed, and requests to them fail. They cost $0.10 input, $0.002 cached and $0.20 output per million tokens, in exchange for letting Meta train on prompts and completions | Switch to `muse-spark-1.3` or `muse-spark-1.2` ($1.25 / $0.15 / $4.25), or test `muse-ember-1.1` ($0.07 / $0.002 / $0.35) | 1, 2 |
| 1 Jan | Gemini API | A price step on the Standard paid tier, detailed in the next table | Budget for the doubling | 3, 4 |

### The Gemini price step on 1 January

Per million tokens, Standard paid tier, from Google's pricing page:

| Model | Through 31 December 2026 | From 1 January 2027 |
| --- | --- | --- |
| Gemini 3.8 Flash and Gemini 3.6 Flash | $0.75 input, $3.75 output, $0.075 cached input, $0.50 cache storage per hour | $1.50, $7.50, $0.15 and $1.00 |
| Gemini 3.8 Flash TTS (`gemini-3.8-flash-tts`) | $0.50 text input, $9.00 audio output | $1.00 and $18.00 |
| Gemini 3.8 Flash-Lite TTS (`gemini-3.8-flash-lite-tts`) | $0.50 text input, $6.00 audio output | $1.00 and $12.00 |
| Gemini Robotics ER 2 Preview (`gemini-robotics-er-2-preview`) | $1.00 input, $5.00 output, $0.10 cached input, $0.50 cache storage per hour; Batch $0.50 and $2.50 | $2.00, $10.00, $0.20 and $1.00; Batch $1.00 and $5.00 |
| Gemini Robotics ER 2 Streaming Preview | $1.00 input, $5.00 output | $2.00 and $10.00 |

Google's release notes say that "Effective December 1, 2026" calls to `gemini-2.5-pro` route to `gemini-3.8-flash` and are billed at the new model's rates, so those calls double too [4]. No other row on the pricing page carries a 1 January date [3]. We found no change dated 1 January 2027 on Anthropic's or OpenAI's pricing pages, and DeepSeek's change log has no entry after 25 December 2026 [7, 8, 9].

### Dated for January and February 2027

The December calendar has the dates for the vendors' own APIs. This table adds Microsoft Foundry, the Gemini and Meta billing dates and the Claude product dates.

| Date | Vendor and surface | What retires or changes | Replacement or action the vendor names | Sources |
| --- | --- | --- | --- | --- |
| 5 Jan (UTC) | Claude Code | The advisor turns off for Claude subscriptions and Anthropic Console accounts | Pick one strong model, or set `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` (Claude Code 2.1.353 or later), which keeps it "for now" | 10, 11 |
| 5 Jan | Microsoft Foundry | `FLUX-1.1-pro` and `FLUX.1-Kontext-pro` (Black Forest Labs) | None listed | 5 |
| 6 Jan, at the earliest | Claude Desktop in third-party mode | A server in `managedMcpServers` no longer keeps users' and repositories' own MCP servers out of Claude Code | Update all devices to 19.56994.1, then set `strictPluginOnlyCustomization: ["mcp"]` | 12 |
| 12 Jan | Gemini API | Cache writes on all Gemini 4 models cost 1.25x the service tier's base input rate | Budget for it | 3, 4 |
| 12 Jan | Microsoft Foundry | `gpt-chat-latest` 2026-08-06 (Preview) | None listed | 5 |
| 14 Jan | Microsoft Foundry | `gpt-4o` 2024-05-13, in all remaining offers. Global Standard and Data Zone Standard deployments upgrade to `gpt-5.1` (2025-11-13) automatically. Provisioned deployments are not upgraded | `gpt-5.1` (2025-11-13). Create Provisioned replacements and move traffic yourself | 5 |
| 15 Jan | Gemini API | `Agent.base_environment` is removed | The agent-owned environments and versioned templates Google released on 22 December | 4 |
| 15 Jan, 11:59pm UTC | Meta Model API | The pilot in which code execution is not charged ends. Requests that use the `code_interpreter` tool already bill their tokens | We did not find the later price on the page | 1 |
| 15 Jan | Microsoft Foundry | `Cohere-parse-v5` (Preview) | None listed | 5 |
| 17 Jan | Microsoft Foundry | Phi-4, Phi-4-mini-instruct, Phi-4-mini-reasoning, Phi-4-multimodal-instruct and Phi-4-reasoning, listed among the models from partners and community | `microsoft--phi-4` on Foundry Managed Compute | 5 |
| 20 Jan (UTC) | Claude Code | The advisor turns off for Enterprise organisations billed through AWS Marketplace, and on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) | As for 5 January | 10, 11 |
| 20 Jan | Microsoft Foundry | `tts` and `tts-hd` (001), `gpt-4o-mini-tts` 2025-03-20 (Preview), `gpt-4o-mini-transcribe` 2025-03-20, `gpt-realtime-2` (Preview), `FLUX.2-flex` and `FLUX.2-pro` | Speech: Azure Text to speech, Azure Speech DragonHD or DragonHDOmni, MAI-Voice-2.1 or MAI-Voice-2.1-Flash. Transcription: `gpt-live-transcribe`, `gpt-transcribe`, Azure Transcribe, Azure LLM Speech or MAI-Transcribe-2.5. `gpt-realtime-2.1` for `gpt-realtime-2`. None for FLUX | 5 |
| 26 Jan | Microsoft Foundry | `Kimi-K2.5` (Preview) | None listed | 5 |
| 27 Jan | Microsoft Foundry | `model-router` 2025-05-19 and 2025-08-07 (Preview) | None listed. `model-router` 2025-11-18 (GA) runs to 20 May 2027 | 5 |
| 2 Feb | Microsoft Foundry | `gpt-chat-latest` 2026-10-07 (Preview) | None listed | 5 |
| 3 Feb | Microsoft Foundry | `grok-4`, `grok-code-fast-1`, Llama-3.3-70B-Instruct, Llama-4-Maverick-17B-128E-Instruct-FP8 and Llama-4-Scout-17B-16E-Instruct | None listed | 5 |
| 4 Feb | Microsoft Foundry | `Microsoft-Decision-1` (Preview) | None listed | 5 |
| 9 Feb | Microsoft Foundry | `gpt-5` and `gpt-5-nano` (2025-08-07). OpenAI shut both down on its own API on 11 December 2026 | None listed | 5, 14 |
| 15 Feb | Microsoft Foundry | `cohere-command-a`, `Cohere-embed-v3-english`, `Cohere-embed-v3-multilingual`, `Codestral-2501`, `mistral-small-2503` and `mistral-document-ai-2512` | Command A+ builds from Cohere's Hugging Face collection on managed compute (`coherelabs-command-a-plus-05-2026-fp8`, `-bf16` or `-w4a4`); `Cohere-embed-v5-fast` or `Cohere-embed-v5-pro`; `mistral-large-4-latest`; `mistralai-mistral-small-4-119b-2603`; `mistral-ocr-4-0` | 5 |
| 16 Feb | Claude Code and Claude Desktop | Auto mode requires server-side safety checks, and client-side checks stop working | Claude Code 2.1.345 or later and Claude Desktop 19.9903.1 or later. Gateways must pass requests and responses through unchanged. Remove `CLAUDE_CODE_AUTO_MODE_SERVER=0` on self-hosted runners | 13 |
| 22 Feb | Microsoft Foundry | `claude-opus-4-5` version 1, hosted on Anthropic infrastructure. Anthropic gives 22 January (see below) | `claude-opus-5-5` | 5, 6 |
| 26 Feb | Microsoft Foundry | `gpt-4o-transcribe` 2025-03-20 and `whisper` (001) | `gpt-transcribe`, `gpt-live-transcribe`, Azure Transcribe, Azure LLM Speech or MAI-Transcribe-2.5. For translation, `gpt-realtime-translate` or Azure LLM Speech | 5 |
| 28 Feb | OpenAI API | "Promotional Ultrafast pricing for GPT-6.2 Astra and Sol ends February 28, 2027 (Pacific time)." From 1 March Ultrafast costs 6x Standard for both | Recost Ultrafast workloads | 8, 15 |

### One model, two dates: Claude Opus 4.5 on Microsoft Foundry

Anthropic's deprecations page says: "The dates on this page apply to Anthropic-operated platforms: the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Microsoft Foundry." It lists `claude-opus-4-5-20251101` as deprecated on 23 November 2026, with a tentative retirement date of 22 January 2027, and names `claude-opus-5-6` or `claude-opus-5-5` as the replacement [6].

Microsoft Foundry's retirement schedule, updated 16 December 2026, says Foundry offers Claude models in two versions: "Version 1: Hosted on Anthropic infrastructure" and "Version 2: Hosted on Azure". It lists `claude-opus-4-5` version 1 as GA, with a retirement date of 2027-02-22 and `claude-opus-5-5` as the replacement [5].

The two pages are a month apart for the same model on the same platform. For Sonnet 4.5 they agree: Foundry lists `claude-sonnet-4-5` version 1 with a retirement date of 2026-11-30, the day Anthropic retired it [5, 6]. We cannot tell which Opus 4.5 date Foundry will apply. Plan for 22 January, and check the model list in your own Foundry subscription. Our [2027 outlook](/news/ai-2027-dates-set-so-far/) lists two more Claude models where the pages differ.

## Why it matters for builders

**Recost Gemini work now.** Anything on Gemini 3.6 or 3.8 Flash, the 3.8 Flash TTS models or Robotics ER 2 costs twice as much per token from 1 January, and routed `gemini-2.5-pro` calls with it. For the 3.8 Flash TTS model, audio output at $18.00 per million tokens is now 18 times the text input rate (our arithmetic). See [LLM cost optimization](/guides/llm-cost-optimization/).

**Search for `-contributor`.** Code, configuration and fallback chains that name `muse-spark-1.3-contributor` or `muse-spark-1.2-contributor` now fail. The Standard rate for Muse Spark 1.3 is 12.5 times the old Contributor input rate and 21.25 times its output rate (our arithmetic), so a pipeline switched to it without a budget check can overrun. Meta points cost-sensitive users at Muse Ember 1.1, at $0.07 input and $0.35 output. Teams on Muse Code subscriptions should check the Contributor setting, which [our Meta page](/tools/meta-llama/) says is on by default.

**Foundry keeps its own calendar.** `gpt-5` left OpenAI's API on 11 December and stays on Foundry until 9 February. `gpt-4o` 2024-05-13 on Global Standard and Data Zone Standard becomes `gpt-5.1` on 14 January without a code change, so run your evaluation set against `gpt-5.1` first. Phi-4's Foundry listings go on 17 January; the schedule says nothing about the MIT weights on Hugging Face. See [Microsoft Phi](/tools/microsoft-phi/) and [Azure OpenAI](/tools/azure-openai/).

**Speech stacks on Foundry have an early deadline.** `tts`, `tts-hd`, `gpt-4o-mini-tts` 2025-03-20 and `gpt-realtime-2` go on 20 January. For the voices, the replacements Microsoft names are Azure Speech and MAI-Voice-2.1, not an OpenAI model, while `gpt-4o-mini-tts` 2025-12-15 stays until 15 June 2027. Test voice quality and latency before the date.

**Claude users have three deadlines.** The advisor on 5 January (20 January on the AWS and Google Cloud routes), the MCP lockdown key in Claude Desktop third-party mode from 6 January, and server-side checks for auto mode on 16 February. [Our Claude entry](/news/claude-product-changes-late-december-2026/) has the details, and [Claude Code](/tools/claude-code/) the settings.

## What is not known yet

- **Which Opus 4.5 date applies on Foundry.** The two vendors' pages differ, as above.
- **MAI-Voice-2.1 and MAI-Voice-2.1-Flash.** Foundry names them as replacements. We did not read a Microsoft page with their release date or price.
- **Meta's code-execution price after 15 January.** We did not find it on the pricing page.
- **How long the advisor variable works.** Anthropic gives no end date.
- **OpenAI's rates after its promotions.** On 1 January the pricing page still said "promotional pricing is available at least through December 31, 2026" for GPT-6 Rosalind, the two older Astra for Law configurations and the healthcare configurations, and named no later rate. For GPT-6.3 Astra for Law it says "through March 31, 2027" [8].

## Sources

1. Meta, "Pricing and rate limits", Meta Model API docs (fetched 2027-01-01): [https://dev.meta.ai/docs/pricing-rate-limits](https://dev.meta.ai/docs/pricing-rate-limits)
2. This wiki, "Meta Muse Spark and Llama", for the former Contributor rates as Meta published them (verified 25 October 2026): [/tools/meta-llama/](/tools/meta-llama/)
3. Google, "Gemini Developer API pricing" (fetched 2027-01-01): [https://aistudio.google.com/docs/pricing](https://aistudio.google.com/docs/pricing)
4. Google, "Gemini API release notes", entries of 1, 11 and 22 December 2026 (fetched 2027-01-01): [https://aistudio.google.com/docs/changelog](https://aistudio.google.com/docs/changelog)
5. Microsoft Learn, "Model retirement schedule", Microsoft Foundry (updated 16 December 2026; fetched 2027-01-01): [https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-lifecycle-retirement](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-lifecycle-retirement)
6. Anthropic, "Model deprecations" (fetched 2027-01-01): [https://platform.claude.com/docs/en/about-claude/model-deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
7. Anthropic, "Pricing" (fetched 2027-01-01): [https://platform.claude.com/docs/en/about-claude/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
8. OpenAI, "Pricing" (fetched 2027-01-01): [https://developers.openai.com/api/docs/pricing](https://developers.openai.com/api/docs/pricing)
9. DeepSeek, API Docs "Change log", latest entry 25 December 2026 (fetched 2027-01-01): [https://api-docs.deepseek.com/updates](https://api-docs.deepseek.com/updates)
10. Anthropic, Claude changelog, "The experimental advisor in Claude Code turns off in January" (21 December 2026; fetched 2027-01-01): [https://claude.com/changelog/claude-code-advisor-turns-off-by-default](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)
11. Anthropic, Claude Code docs, "Escalate hard decisions with the advisor tool" (fetched 2027-01-01): [https://code.claude.com/docs/en/advisor](https://code.claude.com/docs/en/advisor)
12. Anthropic, Claude Desktop changelog, version 19.56994.1 (22 December 2026; fetched 2027-01-01): [https://claude.com/docs/cowork/changelog.md](https://claude.com/docs/cowork/changelog.md)
13. Anthropic, Claude changelog, "Auto mode changes on February 16, 2027" (18 December 2026; fetched 2027-01-01): [https://claude.com/changelog/auto-mode-changes-february-16](https://claude.com/changelog/auto-mode-changes-february-16)
14. This wiki, "Model retirements from 14 November to 31 December 2026, and the dates due in early 2027", for the 11 December 2026 shutdown of `gpt-5` and `gpt-5-nano` on OpenAI's API (verified 2026-12-31): [/news/model-retirements-december-2026/](/news/model-retirements-december-2026/)
15. This wiki, "OpenAI API", for the 6x Ultrafast multiplier from 1 March 2027 (pricing page fetched 2026-12-31): [/tools/openai-api/](/tools/openai-api/)

## Further reading

- [Model retirements from 14 November to 31 December 2026](/news/model-retirements-december-2026/): the OpenAI, Anthropic, Google and Amazon Bedrock dates for January to March 2027.
- [Claude changes, 21 to 31 December 2026](/news/claude-product-changes-late-december-2026/): the advisor, auto mode and Claude Desktop changes in detail.
- [AI in 2027: the dates set so far](/news/ai-2027-dates-set-so-far/): the Foundry dates after February and the other pages that disagree.
- [Google Gemini](/tools/google-gemini/), [Meta Muse Spark and Llama](/tools/meta-llama/), [Microsoft Phi](/tools/microsoft-phi/), [Azure OpenAI](/tools/azure-openai/) and [Claude Code](/tools/claude-code/): the vendor and product pages.
- [LLM cost optimization](/guides/llm-cost-optimization/): how to rebuild a cost model after a price step.
- [The LLM landscape in 2026](/comparisons/llm-landscape-2026/): where the affected models sit.
