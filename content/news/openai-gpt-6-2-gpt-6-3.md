---
title: "OpenAI ships GPT-6.2 Astra and Sol, then GPT-6.3 Astra, with cyber, voice and Codex changes"
description: "GPT-6.2 Astra (17 November) costs $8/$40 per million tokens, 20% below GPT-6 Astra. GPT-6.3 Astra (11 December) keeps that price and adds audio input and 24-hour persistent reasoning. Also: no Flex on new models, GPT-Live 1.2 video, GPT-6.2 Cyber at $40/$200, Codex defaults, Voyager."
date: 2026-12-11
lastmod: 2026-12-31
last_updated: 2026-12-31
last_verified: 2026-12-31
categories: [News]
tags: [openai, gpt-6, model-release, pricing, responses-api, codex, gpt-live, voice, cybersecurity, daybreak, model-lifecycle]
related:
  - tools/openai-api
  - comparisons/llm-landscape-2026
  - news/openai-gpt-6-1-sol
  - news/gpt-6-sol-and-luna
  - news/openai-astra-critical-cyber-threshold
  - news/openai-gpt-live
  - guides/voice-ai-implementation
  - comparisons/claude-code-vs-cursor-vs-codex
---

OpenAI shipped two rounds of frontier models in under four weeks. GPT-6.2 Astra and GPT-6.2 Sol reached the API on 17 November 2026. Astra got 20% cheaper, and the Responses API changed how it treats reasoning, instructions and Flex. GPT-6.3 Astra followed on 11 December at the same price. It adds audio input, a video tool and a beta that lets one turn run for up to 24 hours, and it is now the default model in Codex.

Around the two releases came discounted background completion windows (17 November), GPT-Live 1.1 and 1.2 for voice (19 November and 18 December), GPT-6.2 Cyber for approved security teams (21 December), and Voyager, an invitation-only programme whose first model, GPT-Ada, is not in the public API (21 December). This entry is dated to the GPT-6.3 Astra release. Every figure below is OpenAI's own unless stated otherwise.

## What is actually different

### 1. GPT-6.2 Astra and GPT-6.2 Sol (17 November)

The three new general models side by side, from OpenAI's pricing page and model pages (fetched 2026-12-31). Prices are per million tokens, as input / cached input / output.

| | `gpt-6.2-astra` | `gpt-6.2-sol` | `gpt-6.3-astra` |
| --- | --- | --- | --- |
| Released | 17 Nov 2026 | 17 Nov 2026 | 11 Dec 2026 |
| Standard price | $8.00 / $0.40 / $40.00 | $2.00 / $0.10 / $10.00 | $8.00 / $0.40 / $40.00 |
| Above 272K input tokens | $16.00 / $0.80 / $60.00 | $4.00 / $0.20 / $15.00 | $16.00 / $0.80 / $60.00 |
| Batch API | $4.00 / $0.20 / $20.00 | $1.00 / $0.05 / $5.00 | $4.00 / $0.20 / $20.00 |
| Context window | 1,050,000 | 1,050,000 | 1,050,000 |
| Max output tokens | 128,000 | 128,000 | 128,000 |
| Knowledge cutoff | 18 May 2026 | 1 June 2026 | 18 May 2026 |
| Input | text, image | text, image | text, image, audio |
| Endpoints | Responses, Chat Completions, Batch | Responses, Chat Completions, Batch | Responses, Chat Completions, Batch |
| Flex processing | not supported | not supported | not supported |
| Ultrafast | 3x Standard until 28 Feb 2027, then 6x | 3x Standard until 28 Feb 2027, then 6x | not supported; Fast mode instead |

GPT-6 Astra still lists at $10 / $1 / $50. By arithmetic, GPT-6.2 Astra is 20% lower on input and output and 60% lower on cached input, and OpenAI's launch post states the same. GPT-6.2 Sol keeps GPT-6.1 Sol's $2 / $0.10 / $10. The changelog says tool calling on both models requires the Responses API.

**Behaviour changes.** OpenAI's GPT-6.2 migration guide lists changes that come with the model-string swap:

- "The Responses API drops reasoning items after mid-conversation edits to the conversation history (prefix edits)." The guide advises keeping the prefix unchanged.
- "Models starting with GPT-6.2 append top-level `instructions` after `input` in the Responses API." To keep reusable instructions cacheable, the guide says to put them in a `developer` message as the first item in `input`.
- "GPT-6.2 Astra and Sol don't support Flex processing (`service_tier: flex`)." The guide points to discounted completion windows in background mode instead.
- Both model pages say the API rejects reasoning effort `none`. The guide says to start new integrations at `medium` and to move `none` or `minimal` to `low`.
- `temperature`, `top_p` and `top_logprobs` must be omitted, plus `logprobs` on Chat Completions. On Responses, `message.output_text.logprobs` comes out of `include`.
- Code coming from GPT-5.5 or earlier should replace `prompt_cache_retention` with `prompt_cache_options.ttl` set to `"30m"`.

Separately, OpenAI's post on adversarial distillation (20 November) says: "We also prevent older model families with weaker safeguards from reading GPT-6.2 Astra and Sol's protected reasoning."

**Benchmarks.** OpenAI reports that GPT-6.2 Astra scores 5.2 points higher than GPT-6 Astra on Agents' Last Exam "at less than a third of the cost". It also reports 1,318 Elo on AA-3D, ahead of Claude Fable 5.2 at 1,271 and GPT-6.2 Sol at 1,259, and 62.5% of AA-AnalystAgent questions answered correctly on all five attempts. These are vendor-reported and have not been reproduced independently here. One point to check before relying on the cost claim: input and output prices are only 20% lower, so at the same token mix a cost below one third would need fewer than about 42% of GPT-6 Astra's input and output tokens per task (arithmetic: 0.8 x 0.42 is about one third). Only cached input is cheaper by more, at 60%.

**Safety ratings.** The GPT-6.2 system card (published 17 November, last changed 22 November) rates both models Critical for cybersecurity and High for biological and chemical capabilities. GPT-6.2 Astra also meets the High threshold for AI self-improvement and GPT-6.2 Sol does not. OpenAI calls GPT-6.2 Astra "our first externally released model to meet the High threshold for AI Self-improvement." The launch post says its cyber results used "internal testing configurations with cybersecurity safeguards and classifiers disabled."

**Where it runs.** In ChatGPT, both models went first to Work and Codex. The launch post names Plus, Pro, Enterprise and Edu, and the release notes of 17 November call it a preview in Work and Codex desktop. On 23 November OpenAI began rolling out a version of GPT-6.2 tuned for the Chat tab to Plus, Pro, Business and Enterprise. On 24 November the API changelog said: "We recommend leveraging the GPT-6.2 model family for production API usage." On Daybreak, the programme that OpenAI's pricing page lists as "Cyber Trusted Access", the launch post said only: "We will work to bring GPT-6.2 models to Daybreak."

**Ultrafast.** The pricing page lists GPT-6.2 Astra Ultrafast at $24 / $1.20 / $120 and GPT-6.2 Sol at $6 / $0.30 / $30, which is 3x Standard. It says: "Promotional Ultrafast pricing for GPT-6.2 Astra and Sol ends February 28, 2027 (Pacific time)" and "Starting March 1, Ultrafast costs 6× the Standard rate for these models." By arithmetic, for requests up to 272K input tokens, that is $48 / $2.40 / $240 for Astra and $12 / $0.60 / $60 for Sol.

### 2. Background windows, Flex and GPT-5.6 Sol

On 17 November OpenAI added two-hour and eight-hour background completion windows to the Responses API, in public beta. The changelog says: "Model token rates are 30% lower than Standard for the two-hour window and 40% lower for the eight-hour window." The changelog entry names GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna, and the pricing page now adds GPT-6.3 Astra. By arithmetic, GPT-6.2 Astra input and output cost $5.60 / $28 in the two-hour window and $4.80 / $24 in the eight-hour window. The Batch API stays cheaper at $4 / $20.

The same entry says: "New models will not support Flex processing. Flex remains available on supported models while the beta winds down." The deprecations page carries no Flex notice and no end date. The Flex table on the pricing page still lists GPT-6 Astra, GPT-6 Sol, GPT-6 Luna, GPT-6.1 Sol, GPT-6.1 Terra and older models, but none of GPT-6.2 Astra, GPT-6.2 Sol or GPT-6.3 Astra.

GPT-5.6 Sol now lists at $5 / $0.50 / $30 on both the pricing page and its model page, with no promotional note. At its check of 25 October 2026, this wiki's [OpenAI API page](/tools/openai-api/) recorded a promotional $4 / $0.40 / $20 that OpenAI's pricing page and model page then said was "available at least through November 21, 2026". That footnote is gone from both pages, so this earlier rate rests on the wiki's October record, not on a page that can be read today. OpenAI has not published the date the price changed back. By arithmetic, an unchanged GPT-5.6 Sol workload now costs 25% more on input and cached input and 50% more on output than at the promotional rate.

### 3. GPT-6.3 Astra (11 December)

GPT-6.3 Astra is available in the Responses API and Chat Completions. The launch post says: "In the API, prices per million tokens are unchanged from GPT-6.2 Astra." The model page adds audio as an input modality and lists reasoning effort as "low, medium, high, xhigh, or max". The changelog says that in the Responses API you can send audio directly and ask about speech or other sounds without transcribing first. The model page lists no audio price, but the pricing page does: audio input at $8 per million tokens ($0.40 cached), with the note "OpenAI bills 20 input tokens per second, or 1,200 per minute." By arithmetic, that is about $0.0096 per minute of audio input, before output and reasoning tokens.

Two Responses API features shipped the same day:

- **`video_read`**, a video understanding tool that, per the changelog, lets GPT-6.3 Astra "choose which parts of a video to inspect". It can revisit a segment to sample more frames or listen to the audio.
- **Persistent reasoning**, in beta: "Give GPT-6.3 Astra a goal and up to 24 hours per turn to use tools, check its work, and try another approach." The changelog's worked example sets a deadline under `reasoning.experimental.persistent`, uses the hosted `clock` tool and omits `reasoning.effort`. "The only supported deadline is `24h`." It warns the model "can also use more tokens than a standard request". You poll the response while it is `queued` or `in_progress`, and an expired deadline shows as `incomplete_details.reason` set to `reasoning_deadline_exceeded`.

OpenAI's "Using GPT-6.3" guide says: "GPT-6.3 Astra doesn't support Pro mode or Ultrafast mode." The model page says it "supports Fast mode but doesn't support Ultrafast mode." For code moving from GPT-6.2 Astra, the guide says to remove `mode` from the `reasoning` object if it is set to `"pro"`, and to change `service_tier` from `"ultrafast"` to `"fast"` or omit it to use the project's default tier. The pricing page lists GPT-6.3 Astra Fast mode at $16 / $0.80 / $80, which is 2x Standard (arithmetic).

OpenAI's benchmark table in the launch post, all vendor-reported and not reproduced independently. Costs are as printed by OpenAI.

| Benchmark | GPT-6.3 Astra | Claude Opus 5.5 | Claude Fable 5.2 | Gemini 4 Neon |
| --- | --- | --- | --- | --- |
| Terminal-Bench 4.1 (agentic coding) | 67.3% ($4.40) | 65.8% ($14.30) | 65.8% ($49.98) | 61.2% ($5.82) |
| Vals Index v2.3 (professional work) | 71.7% ($15.94) | 68.6% ($24.93) | 70.4% ($17.93) | 69.8% ($7.36) |
| AA Intelligence Index v5.0.2 (general) | 64.0 ($6.13) | 59.1 ($10.04) | 64.8 ($26.54) | 61.5 ($6.44) |

In OpenAI's own table, Claude Fable 5.2 leads the AA Intelligence Index row. OpenAI also reports persistent-mode results: 78.5% against 67.3% at max effort on difficult open math research problems, and 76.5% against 60.8% on KernelGen 1P. Those runs had up to 24 hours per problem, so they do not compare with single-turn scores.

The GPT-6.3 Astra system card, published 11 December, rates it Critical for cybersecurity and High for biological and chemical capabilities and for AI self-improvement, the same as GPT-6.2 Astra. The launch post says it is rolling out in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise, and that OpenAI is "increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra" for Plus, Pro and Business.

On 14 December the Agents API public beta added outcomes: you "set an outcome to have a separate evaluator check the agent's work." With `outcome.max_iterations` set to `2`, the agent gets one revision if the first verdict is `needs_revision`.

### 4. GPT-6 Cyber and GPT-6.2 Cyber

| | `gpt-6-cyber` | `gpt-6.2-cyber` |
| --- | --- | --- |
| Released | 5 Nov 2026 | 21 Dec 2026 |
| Access | "all API organizations with Daybreak Red" | "Daybreak Red and approval for GPT-6.2 Cyber" |
| Price up to 272K input tokens | $20 / $2 / $100 | $40 / $2 / $200 |
| Price above 272K | $40 / $4 / $150 | $80 / $4 / $300 |
| Endpoint | Responses only | Responses |
| Context window / max output | 1,050,000 / 128,000 | 1,050,000 / 128,000 |
| Knowledge cutoff | not published | not published |

Source: the two model pages and the pricing page, fetched 2026-12-31. The GPT-6.2 Cyber launch post gives no price. By arithmetic, GPT-6.2 Cyber costs twice GPT-6 Cyber and five times GPT-6.2 Astra per input and output token.

OpenAI's launch post of 21 December says GPT-6.2 Cyber is "available to select customers, including through Amazon Bedrock", within Daybreak Red. All Daybreak Red customers also get GPT-6.3 Astra with fewer refusals, though it "retains restrictions on certain offensive security tasks". OpenAI is inviting a larger set of individuals and companies to test GPT-6 Astra and GPT-6.1 Sol with fewer refusals in Daybreak Blue.

Vendor-reported results, not reproduced independently:

- **ExploitBench Plus:** the test is whether a model can use a known vulnerability to reach arbitrary code execution in Chrome's renderer. OpenAI reports 82.7% for GPT-6.2 Cyber, 63.5% for Gemini Titanium and 36.5% for Mythos 5.2.
- **RemoteExploitBench:** 100% for GPT-6.2 Cyber and 0% for GPT-6.3 Astra. A gap that size between models of one generation does not read as a capability measure, and OpenAI's footnote says: "We expect both Astra models to refuse these requests." OpenAI says GPT-6.2 Cyber was built for authorised offensive testing that GPT-6.3 Astra would ordinarily refuse.
- **UK AI Security Institute "Zero Energy" evaluation, as reported by OpenAI:** with safeguards disabled, GPT-6.2 Astra succeeded in 12 of 12 runs and GPT-6 Astra in 11 of 11. GPT-5.6 Sol scored 0 of 12, and the post does not say whether its safeguards were disabled. These figures were not checked against an AISI publication.

The deprecations page lists `gpt-5.5-cyber-preview` for shutdown on 1 February 2027, with "the most capable cyber model available to you" as the replacement.

### 5. GPT-Live 1.1 and 1.2

GPT-Live-1.1 shipped on 19 November. The changelog says it "improves pronunciation, accent consistency, and transcription in multilingual voice conversations", and adds standby for GPT-Live-1 and 1.1 WebRTC sessions, which pauses inference during inactivity and resumes when someone speaks.

GPT-Live-1.2 shipped on 18 December on `v1/live/sessions`. It "accepts live video input during a voice conversation": callers can share a camera through the WebRTC offer without restarting the call. The changelog adds ten built-in voices, which the launch post says brings the API total to 40. A new `session.speech_eagerness` setting takes `"low"`, `"medium"` (the default) or `"high"`. Responses delegation can now send the caller's latest audio along with the transcript.

| Model | Active | Active with video | Standby | Status |
| --- | --- | --- | --- | --- |
| `gpt-live-1.2` | $0.05/min | $0.07/min | $0.02/min | current |
| `gpt-live-1.1` | $0.05/min | not listed | $0.02/min | replacement for `gpt-live-1` |
| `gpt-live-1` | $0.05/min | not listed | $0.02/min | shuts down 1 June 2027 (notice 1 Dec 2026) |

Source: pricing page, `gpt-live-1.2` model page and deprecations page, fetched 2026-12-31. The model page says: "Backend model and tool usage is billed separately."

In ChatGPT, OpenAI retired Advanced and Standard Voice on 11 December, and "ChatGPT Voice now uses GPT-Live by default." Live video and screen sharing on iOS and Android still used Advanced Voice at that point. The ChatGPT release notes of 18 December say Live 1.2 is for "audio-only conversations" on Free and Go, and that camera and screen sharing on Plus and Pro is "available only in the ChatGPT apps for iOS and Android". The launch post names more plans: live video and screen sharing on iOS and Android "for all Plus, Pro, Business, and Enterprise" users. The two OpenAI pages do not agree on Business and Enterprise. ChatGPT added 15 voices, a separate count from the ten API voices.

### 6. Codex

| Date | Release | Change |
| --- | --- | --- |
| 9 Dec | Codex CLI 0.175.0 | "Removed the legacy `codex cloud` and `codex apply` commands. Use `codex exec --cloud` for non-interactive Cloud runs." `-c` and `--config` are deprecated and restricted to legacy configuration keys |
| 11 Dec | Codex CLI 0.177.3 | GPT-6.3 Astra becomes the default in the bundled catalog and is available on Amazon Bedrock and Google Vertex AI. Persistent reasoning options are hidden on Bedrock and Vertex AI, and Fast mode on Vertex AI |
| 14 Dec | ChatGPT and Codex | On Plus, Pro and Business, "ChatGPT and Codex now share a usage allowance." The ChatGPT release notes add that text chats on Instant stay unlimited |
| 15 Dec | Codex CLI 0.178.0 | "New chats default to GPT-6.3 Astra for eligible consumer and business accounts with no model configured." |
| 23 Dec | Codex CLI 0.180.0 | Latest stable release on GitHub at the time of writing |

The Codex changelog moved: `developers.openai.com/codex/changelog` now answers with a permanent redirect (HTTP 308) to `learn.chatgpt.com/docs/changelog`.

### 7. Voyager and GPT-Ada (21 December)

OpenAI describes Voyager as "a new program that brings companies and research organizations closer to the AI frontier", starting with "a small group" of them. GPT-Ada "is the first we're making available through Voyager". Participants can use it in Codex, through the OpenAI API and through partner platforms. The Voyager page shows testimonials from companies including AMD, Shopify and Epic Games, but gives no full list of participants.

The GPT-Ada addendum to the GPT-6.3 Astra system card, published 21 December, calls it a "limited, invitation-only preview for a select group of trusted enterprises". Access requires eligibility checks, geographic requirements and preview terms with restrictions beyond OpenAI's usage policies. OpenAI rates GPT-Ada Critical for cybersecurity, High for biological and chemical capabilities, and High but not Critical for AI self-improvement. The Voyager page says OpenAI plans "to bring many of these capabilities to our broadly available models", with no date.

## Why it matters for builders

- **Treat the model-string swap as a migration.** Before moving to `gpt-6.2-*` or `gpt-6.3-astra`, test four things. Do you edit earlier turns, which now discards reasoning? Where do your `instructions` sit, which now land after `input` and can change cache hits? Do you set `none` or `minimal` effort, or `temperature`, `top_p` or logprobs parameters? Do you use `service_tier: flex`?
- **Re-price Astra work.** GPT-6.2 and GPT-6.3 Astra cost less per token than GPT-6 Astra. Recheck cost models that still use GPT-5.6 Sol at the promotional rate, and put 1 March 2027 in the budget if you use GPT-6.2 Ultrafast.
- **Plan the Ultrafast exit on GPT-6.3 Astra.** It has no Ultrafast. Code that sends `service_tier: "ultrafast"` needs `"fast"` or no tier, and you should measure whether Fast mode latency is enough.
- **Pick a Flex replacement.** For new models the choices are the Batch API at half price or background windows at 30% or 40% off. Batch is cheaper per token; the windows run on the Responses API with a two-hour or eight-hour completion window. Existing Flex users on older models have no published end date, so check the changelog before you rely on it.
- **Build persistent reasoning as a background job.** One turn can run for up to 24 hours and use more tokens than a normal request. Set budgets and alerts per request, use polling rather than open connections, and handle `reasoning_deadline_exceeded`. Through Codex on Bedrock or Vertex AI the option is hidden.
- **Reconsider transcription pipelines.** GPT-6.3 Astra takes audio directly and reads video with `video_read`, so a transcribe-then-reason chain can become one call. The pricing page bills audio input at 1,200 tokens per minute and $8 per million tokens, about $0.0096 per minute before output and reasoning tokens (arithmetic). Measure the full cost on a sample before switching.
- **Voice agents:** a video minute costs 40% more than an audio minute ($0.07 against $0.05, arithmetic), plus backend model and tool usage. Model standby time too. Move off `gpt-live-1` before 1 June 2027.
- **Codex in CI:** scripts calling `codex cloud` or `codex apply` fail on 0.175.0 and later; use `codex exec --cloud`. Pin the model if you do not want unpinned runs to switch to GPT-6.3 Astra. On Plus, Pro and Business, heavy Codex use now draws from the same allowance as ChatGPT.
- **Security teams:** vulnerability research on OpenAI models goes through Daybreak, not a model swap. GPT-6.2 Cyber needs separate approval on top of Daybreak Red. If you still use `gpt-5.5-cyber-preview`, it shuts down on 1 February 2027.
- **Do not plan on GPT-Ada.** It is invitation-only, with no published price, model ID or general-availability date.

## What is not known yet

- The size of the shared ChatGPT and Codex allowance: not published.
- An end date for Flex on the models that still support it: not published.
- The date GPT-5.6 Sol went back to $5 / $30: not published.
- Knowledge cutoffs for GPT-6 Cyber and GPT-6.2 Cyber: not published.
- GPT-Ada's price, model ID, context window, knowledge cutoff and participant list: not published. The Voyager page mentions a "real-time robotics API" without documentation.
- None of the benchmark figures above has been reproduced independently.

## Sources

1. OpenAI, "Introducing GPT-6.2 Astra and Sol" (17 November 2026, date from OpenAI's news feed, the page shows none; fetched 2026-12-31): [https://openai.com/index/introducing-gpt-6-2-astra-sol](https://openai.com/index/introducing-gpt-6-2-astra-sol)
2. OpenAI, "GPT-6.2 System Card" (17 November 2026, last changed 22 November 2026; fetched 2026-12-31): [https://deploymentsafety.openai.com/gpt-6-2-astra-sol](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)
3. OpenAI, "Using GPT-6.2", the GPT-6.2 migration guide (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/guides/latest-model/gpt-6.2-astra.md](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.2-astra.md)
4. OpenAI, "gpt-6.2-astra" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-6.2-astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra)
5. OpenAI, "gpt-6.2-sol" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-6.2-sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
6. OpenAI, "API Pricing" (undated; Standard, long-context, Batch, Ultrafast, Fast, Flex, background-window, audio understanding, GPT-Live and cyber rows; fetched 2026-12-31): [https://developers.openai.com/api/docs/pricing](https://developers.openai.com/api/docs/pricing)
7. OpenAI, "API changelog" (entries of 5 November to 21 December 2026; fetched 2026-12-31): [https://developers.openai.com/api/docs/changelog](https://developers.openai.com/api/docs/changelog)
8. OpenAI, "Combatting adversarial distillation" (20 November 2026; fetched 2026-12-31): [https://openai.com/index/combatting-adversarial-distillation](https://openai.com/index/combatting-adversarial-distillation)
9. OpenAI Help Center, "ChatGPT release notes" (entries of 17 November to 18 December 2026; fetched 2026-12-31): [https://help.openai.com/en/articles/6825453-chatgpt-release-notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
10. OpenAI, "Introducing GPT-6.3 Astra" (11 December 2026, date from OpenAI's news feed; fetched 2026-12-31): [https://openai.com/index/introducing-gpt-6-3-astra](https://openai.com/index/introducing-gpt-6-3-astra)
11. OpenAI, "gpt-6.3-astra" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-6.3-astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
12. OpenAI, "Using GPT-6.3" latest-model guide (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/guides/latest-model](https://developers.openai.com/api/docs/guides/latest-model)
13. OpenAI, "GPT-6.3 Astra System Card" (11 December 2026; fetched 2026-12-31): [https://deploymentsafety.openai.com/gpt-6-3-astra](https://deploymentsafety.openai.com/gpt-6-3-astra)
14. OpenAI, "gpt-5.6-sol" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-5.6-sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol)
15. OpenAI, "Deprecations" (gpt-live-1 notice of 1 December 2026, gpt-5.5-cyber-preview notice of 5 November 2026; fetched 2026-12-31): [https://developers.openai.com/api/docs/deprecations](https://developers.openai.com/api/docs/deprecations)
16. OpenAI, "Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak" (21 December 2026; fetched 2026-12-31): [https://openai.com/index/introducing-gpt-6-2-cyber](https://openai.com/index/introducing-gpt-6-2-cyber)
17. OpenAI, "gpt-6-cyber" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-6-cyber](https://developers.openai.com/api/docs/models/gpt-6-cyber)
18. OpenAI, "gpt-6.2-cyber" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-6.2-cyber](https://developers.openai.com/api/docs/models/gpt-6.2-cyber)
19. OpenAI, "Introducing GPT-Live-1.2 with full-duplex video" (18 December 2026; fetched 2026-12-31): [https://openai.com/index/introducing-gpt-live-1-2](https://openai.com/index/introducing-gpt-live-1-2)
20. OpenAI, "gpt-live-1.2" model page (undated; fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-live-1.2](https://developers.openai.com/api/docs/models/gpt-live-1.2)
21. OpenAI, "Introducing OpenAI Voyager" (21 December 2026, date from OpenAI's news feed; fetched 2026-12-31): [https://openai.com/index/voyager](https://openai.com/index/voyager)
22. OpenAI, "Addendum to GPT-6.3 Astra System Card: GPT-Ada" (21 December 2026; fetched 2026-12-31): [https://deploymentsafety.openai.com/gpt-ada](https://deploymentsafety.openai.com/gpt-ada)
23. OpenAI, "ChatGPT and Codex changelog" (entries of 9 to 15 December 2026; fetched 2026-12-31): [https://learn.chatgpt.com/docs/changelog](https://learn.chatgpt.com/docs/changelog)
24. GitHub, "openai/codex releases" (rust-v0.175.0 9 December, rust-v0.177.3 11 December, rust-v0.178.0 15 December, rust-v0.180.0 23 December 2026; fetched 2026-12-31): [https://github.com/openai/codex/releases](https://github.com/openai/codex/releases)
25. OpenAI, "News RSS feed" (publication dates of the launch posts; fetched 2026-12-31): [https://openai.com/news/rss.xml](https://openai.com/news/rss.xml)

## Further reading

- [OpenAI API](/tools/openai-api/): endpoints, model IDs, service tiers and retirements.
- [LLM Landscape 2026](/comparisons/llm-landscape-2026/): how the OpenAI lineup compares with other vendors.
- [GPT-6.1 Sol and DevDay 2026](/news/openai-gpt-6-1-sol/): the Sol release and the Ultrafast tier these models build on.
- [GPT-6 Sol and GPT-6 Luna](/news/gpt-6-sol-and-luna/): the start of the GPT-6 family.
- [Astra crosses the Critical cyber threshold](/news/openai-astra-critical-cyber-threshold/): the background to Daybreak and the cyber ratings.
- [OpenAI's distillation campaign disclosure](/news/openai-moonshot-distillation-campaign/): why OpenAI now protects reasoning across models.
- [GPT-Live launch](/news/openai-gpt-live/) and the [Voice AI Implementation Guide](/guides/voice-ai-implementation/): the voice model line and how to build on it.
- [Claude Code vs Cursor vs Codex](/comparisons/claude-code-vs-cursor-vs-codex/): where Codex sits among coding agents.
- [OpenAI shuts down self-serve fine-tuning](/news/openai-fine-tuning-shutdown/): the other OpenAI API change of December.
- [Model retirements, December 2026](/news/model-retirements-december-2026/): the dates to plan around across vendors.
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/) and [Gemini 4 Neon and Helium](/news/gemini-4-neon-and-helium/): the competing releases of the same weeks.
- [AI agent security roundup, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): the security context for the cyber models.
