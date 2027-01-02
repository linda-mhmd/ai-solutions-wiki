---
title: "Model retirements from 14 November to 31 December 2026, and the dates due in early 2027"
description: "Sonnet 4.5, GPT-5, o3, Gemini 2.5 Pro and Flash, Codestral 25.08, grok-build-0.1, Jules and standalone Claude Design retired between 14 November and 31 December 2026. Next: gpt-4o and gpt-4.1 on 14 January 2027, Opus 4.5 on 22 January, gpt-image-2 on 10 February."
date: 2026-12-31
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [model-lifecycle, deprecation, retirement, migration, anthropic, openai, google, mistral, xai, spacexsi, github-copilot, kiro, claude-design, amazon-bedrock]
related:
  - news/model-retirements-november-2026
  - news/openai-fine-tuning-shutdown
  - news/aws-service-deprecations-2026
  - tools/claude-anthropic
  - tools/openai-api
  - tools/google-gemini
  - tools/mistral-ai
  - tools/xai-grok
  - tools/github-copilot
  - tools/claude-design
  - tools/amazon-bedrock
---

Between 14 November and 31 December 2026, models and products retired at Anthropic, OpenAI, Google, Mistral and SpaceXSI (formerly xAI), and inside GitHub Copilot, Kiro and Claude Design. Some calls now fail with an error. Others still succeed but are answered by a different model: Google routes `gemini-2.5-pro` to `gemini-3.8-flash`, and SpaceXSI serves two older image slugs from another model. This entry lists both kinds in date order, then the retirements vendors have set for January to March 2027. Every row was checked against the vendor's own page on 31 December 2026.

It also corrects our [November calendar](/news/model-retirements-november-2026/) in five places (see Caveats). Where a replacement is a new model, such as `gpt-6.2-sol` or `claude-opus-5-6`, its launch has its own entry under Further reading. Numbers in the Sources column refer to the numbered list at the end.

## What is actually different

### Took effect, 14 November to 31 December 2026

| Date | Vendor and surface | What retired | Replacement the vendor names | Sources |
| --- | --- | --- | --- | --- |
| 16 Nov | GitHub Copilot | Claude Opus 4.8, Claude Opus 5 and GPT-5.6 Terra deprecated | Claude Opus 5.5; GPT-6.1 Sol or GPT-6 Luna. Opus 4.8 stays for individual subscribers on annual plans. Opus 5 stays only "for runtime refusal fallback" | 26 |
| 19 Nov | Grok API (SpaceXSI) | `grok-build-0.1` "reached end of life on November 19, 2026 and is no longer served on the API" | None named | 24 |
| 19 Nov | Google Cloud | Gemini 3.6 Flash blocked for new and inactive projects. Existing active projects keep it until 28 January 2027 | Gemini Hydrogen | 18 |
| 26 to 30 Nov | Amazon Bedrock | End-of-life dates passed for AI21 Jamba 1.5 Large and Mini (26 Nov, us-east-1), Claude 3 Haiku and Claude 3 Sonnet in ca-central-1 (27 Nov) and TwelveLabs Marengo Embed v2.7 (30 Nov) | None listed. See Caveats on Marengo Embed 3.0 | 4 |
| 30 Nov | Claude API and the other Anthropic-operated platforms | Claude Sonnet 4.5 (`claude-sonnet-4-5-20250929` and `claude-sonnet-4-5`). On the Claude API, calls return a 404 `not_found_error` | `claude-sonnet-5-6`, according to the deprecations page. The 30 November release note recommended Sonnet 5.5. Sonnet 4.5 is still served as a deprecated model on Amazon Bedrock (`bedrock-runtime`) | 1, 2 |
| 30 Nov | Claude API | Fast mode on Claude Opus 4.8. Requests with `speed: "fast"` return an error. Opus 4.8 itself stays Active | Opus 5.5 with `speed: "fast"`, or remove `speed` to stay on Opus 4.8 | 2 |
| 30 Nov | OpenAI API | `/v1/prompts` and reusable prompt objects; the Evals API and dashboard, Datasets, prompt optimizer and graders; Agent Builder | "Move prompts into code"; Promptfoo or fine-tuning; the Agents SDK or ChatGPT Workspace Agents | 9 |
| 1 Dec | OpenAI API | `gpt-image-1-mini`, `gpt-image-1.5` and `chatgpt-image-latest`. The `gpt-image-1.5` page says OpenAI "shut down gpt-image-1.5 and its gpt-image-1.5-2025-12-16 snapshot on December 1, 2026" | `gpt-image-2.6-sunburst` or `gpt-image-2.6-flare` | 9, 12 |
| 1 Dec | Gemini API | `gemini-2.5-pro` routes to `gemini-3.8-flash`, and `gemini-2.5-flash` to `gemini-3.5-flash-lite`, billed at the new model's rates. Grounding with Google Search and Google Maps on these calls moves from per-prompt to per-query billing | Use the new model string. `gemini-2.5-flash-lite` "is not deprecated and remains available through the API until further notice" | 15, 16 |
| 10 Dec | Gemini API | `gemini-omni-1.1-flash` routes to `gemini-omni-1.2-flash` | `gemini-omni-1.2-flash` | 15, 16 |
| 11 Dec | OpenAI API | `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`, `o3` and `o3-pro`, with their snapshots. The `o3` and `gpt-5` model pages mark both "Shut down" | `gpt-6.2-sol` for gpt-5 and o3; `gpt-6.1-terra` for gpt-5-mini; `gpt-6-luna` for gpt-5-nano; `gpt-6.2-sol` with `reasoning.mode: pro` in the Responses API for the two pro models | 9, 10, 11 |
| 14 Dec | Claude Design | The standalone site at claude.ai/design closed | Claude Design "now lives inside Claude as an artifact type on every plan" | 6, 7, 8 |
| 14 Dec | GitHub Copilot | Claude Fable 5, Claude Haiku 4.5, Gemini 3.8 Flash, Gemini 4 Argon and Grok 4.6 deprecated | Claude Fable 5.2, Claude Haiku 5.5, Gemini 4 Hydrogen, Gemini 4 Carbon and Grok 4.7. Haiku 4.5 stays for individual subscribers on annual plans | 27 |
| 15 Dec | Gemini API and AI Studio | `gemini-4-argon`: calls from existing projects route to `gemini-4-carbon` at Carbon rates, new projects cannot call it, and it can no longer be selected in AI Studio | `gemini-4-carbon` | 15, 16 |
| 15 Dec | Gemini API | `lyria-realtime-exp` removed. Live Music API sessions "fail with WebSocket close errors", and the API does not reroute requests | None. For music generation that is not real time, Google points to `lyria-4`, `lyria-3.5` and `lyria-3-clip-preview` | 15, 16 |
| 15 Dec | OpenAI API | Self-serve fine-tuning API and dashboard. "You can no longer create jobs or retrieve job history" | "Use existing models and manage checkpoint access". See our [fine-tuning entry](/news/openai-fine-tuning-shutdown/) | 9, 14 |
| 16 Dec | Claude Code 2.1.349 | `/design-login`, `/design consent` and `/design revoke` removed. `/design-sync` now publishes only to Design System artifacts | None needed | 5 |
| 17 Dec | Kiro IDE 1.7.54 | Tab Autocomplete: "inline code suggestions no longer appear as you type" | None given | 30 |
| 18 Dec | Kiro for VS Code 1.7.54 | Tab Autocomplete. Kiro now ignores `kiroExtension.enableTabAutocomplete` | None given | 30 |
| 18 Dec | GitHub Copilot | Kimi K3 and MAI-Code-1.1-Flash deprecated "across all GitHub Copilot experiences" | Kimi K3.1 Pro and MAI Code 2 Flash | 28 |
| 31 Dec | Mistral API | Codestral 25.08 (`codestral-2508`, `codestral-latest`), deprecated on 30 November | None listed | 21, 22 |
| 31 Dec | Google Jules | Jules winds down. Sessions could be finished until 11 November; after that it was read-only | No formal successor. Google says the work is "shaping products across Google, including our agent-first platform, Google Antigravity" | 20 |

### Announced for January to March 2027

See also [Model retirements and price changes, January 2027](/news/model-retirements-and-price-changes-january-2027/): the Microsoft Foundry calendar for January and February, the Opus 4.5 date conflict on Foundry, Meta's removed Contributor tier and the Claude product dates.

| Date | Vendor and surface | What retires or changes | Replacement the vendor names | Sources |
| --- | --- | --- | --- | --- |
| 1 Jan | Gemini API | A price step, not a retirement. On the Standard paid tier, Gemini 3.6 Flash and 3.8 Flash go from $0.75 to $1.50 input, $3.75 to $7.50 output and $0.075 to $0.15 cached input per million tokens. Routed `gemini-2.5-pro` calls are billed at 3.8 Flash rates, so they rise too. Cache storage for 3.6 and 3.8 Flash goes from $0.50 to $1.00 per million tokens per hour. Gemini 3.8 Flash TTS goes to $1.00 text in and $18.00 audio out (from $0.50 and $9.00), 3.8 Flash-Lite TTS to $1.00 and $12.00 (from $0.50 and $6.00), and Gemini Robotics ER 2 Preview and Streaming Preview to $2.00 input and $10.00 output (from $1.00 and $5.00) | Budget for the doubling | 15, 17 |
| 6 Jan | OpenAI API | `tts-1`, `tts-1-hd` and `gpt-4o-mini-tts` with its snapshots | `gpt-realtime-2.1-mini`. OpenAI says this replacement "can't run on /v1/audio/speech" and points to the Realtime API | 9 |
| 8 Jan | Amazon Bedrock | Claude Opus 4.1 end of life in us-east-1, us-east-2 and us-west-2. Claude Code 2.1.353 added a warning for it. The same day Claude Sonnet 4.5 enters "public extended access" in the commercial Regions AWS lists (27 January in the two GovCloud Regions), where AWS says to "expect higher pricing, which will be set by the model provider" | None named on the AWS page | 4, 5 |
| 11 Jan | OpenAI API | GPT-5.2, GPT-5.4 and GPT-5.4 mini with EU data residency and `service_tier` set to `fast` or `priority` | The same models with EU data residency on Standard processing (`service_tier: default`), or the GPT-6.2 family | 9 |
| 14 Jan | OpenAI API | `gpt-4o`, `gpt-4o-mini`, `gpt-4.1` and `gpt-4.1-mini`, with their snapshots | `gpt-6-luna` | 9 |
| 20 Jan | OpenAI API | `gpt-realtime`, `gpt-realtime-mini`, `gpt-4o-realtime`, `gpt-4o-mini-realtime`, `gpt-audio`, `gpt-audio-mini`, `gpt-4o-audio`, `gpt-4o-mini-audio` and `gpt-4o-mini-transcribe-2025-03-20` | `gpt-realtime-2.1` or `gpt-realtime-2.1-mini` for realtime; `gpt-audio-1.5` for audio; `gpt-4o-mini-transcribe-2025-12-15` for the transcribe snapshot | 9 |
| 22 Jan | Claude API and the other Anthropic-operated platforms | Claude Opus 4.5 (`claude-opus-4-5-20251101` and `claude-opus-4-5`), deprecated on 23 November | `claude-opus-5-6` or `claude-opus-5-5` | 1, 2 |
| 28 Jan | Google Cloud | Gemini 3.6 Flash and Gemini 3.7 Flash permanent shutdown | `gemini-4-hydrogen` | 18, 19 |
| 30 Jan | Gemini API | `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts` and `gemini-2.5-pro-preview-tts` | `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts` | 15 |
| 1 Feb | OpenAI API | `gpt-5.5-cyber-preview` | "The most capable cyber model available to you." | 9 |
| 10 Feb | OpenAI API | `gpt-image-2` and `gpt-image-2-2026-04-21` | `gpt-image-2.6-sunburst` or `gpt-image-2.6-flare`. The Flare page shows only the two Image API endpoints, `v1/images/generations` and `v1/images/edits`, as supported, and greys out `v1/responses` | 9, 13 |
| February, no day given | VS Code with GitHub Copilot | The Local harness for Copilot agent sessions is removed, and the `vscode.temporaryDefaultToLocalHarness` setting goes with it | The Microsoft Copilot harness, "the default for new sessions since VS Code 1.143" | 29 |
| 23 Feb | Amazon Bedrock | Claude Opus 4.5 enters public extended access. Its end of life on Bedrock is 23 May 2027 | None named | 4 |
| 26 Feb | OpenAI API | `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` (including its `2025-12-15` snapshot) and `gpt-4o-transcribe-diarize`, and the `/v1/audio/translations` endpoint | `gpt-live-transcribe` or `gpt-transcribe`; `/v1/realtime/translations` | 9 |
| 9 to 22 Mar | Amazon Bedrock | Writer Palmyra X4 (9 Mar) and Palmyra X5 (21 Mar); TwelveLabs Marengo Embed 3.0 (in ap-northeast-2, the only Region its row names) and Pegasus v1.2 (22 Mar) | None listed | 4 |
| 15 Mar | Gemini API and Google Cloud | `gemini-2.5-flash-image` | `gemini-3.1-flash-lite-image` | 15, 19 |
| 30 Mar | Amazon Bedrock | 26 Legacy models by our count, among them Llama 3, 3.1 and 3.3, Llama 4 Maverick and Scout, DeepSeek-R1 and V3.1, Gemma 3, MiniMax M2 and M2.1, Devstral 2, Mistral 7B, Mixtral 8x7B, Voxtral, Qwen3 Coder, GLM 4.7, Kimi K2 Thinking and Nemotron Nano. Llama 3 70B and 8B in us-gov-west-1 follow on 9 May | None listed | 4 |
| 31 Mar | Gemini API and Google Cloud | `gemini-2.5-flash-native-audio-preview-12-2025` on the Gemini API; `gemini-live-2.5-flash-native-audio` on Google Cloud | `gemini-live-1` on the Gemini API; `gemini-3.8-live` on Google Cloud | 15, 19 |

### Already dated for later in 2027

- **1 April.** OpenAI retires `gpt-5.1` and `gpt-5.3-codex` (replacement `gpt-6.2-sol`) and `gpt-5.4-nano` (replacement `gpt-6-luna`) [9]. Google Cloud retires `text-embedding-005`, `text-embedding-004`, `text-multilingual-embedding-002` and `multimodalembedding@001`, with no replacement listed [19].
- **8 April.** Claude Sonnet 4.5 reaches end of life on Bedrock in the commercial Regions AWS lists, and on 27 April in the two GovCloud Regions [4].
- **30 April.** Mistral retires Mistral Large 3 and Mistral Medium 3.5, both with Mistral Large 4 as the alternative, and Voxtral Mini Transcribe 2, Voxtral Mini Transcribe Realtime and Voxtral TTS, each with a version 3 successor [21]. Mistral's Large 4 weights post gives $0.70 input, $0.07 cached input and $2.10 output per million tokens, and says that "businesses that operate a Model-as-a-Service offering must obtain a separate commercial license from Mistral" [23].
- **7 May.** `gemini-3.1-flash-lite` shuts down on the Gemini API, with `gemini-3.5-flash-lite` as the replacement [15].
- **23 May.** Claude Opus 4.5 reaches end of life on Bedrock [4].
- **1 June.** OpenAI retires `gpt-realtime-2` (replacement `gpt-realtime-2.1`) and `gpt-live-1` (replacement `gpt-live-1.1`) [9].

## Why it matters for builders

**Search for the IDs that now fail.** Anthropic says a request to a retired model on the Claude API returns a 404 `not_found_error`. Look for `claude-sonnet-4-5`, `speed: "fast"` on `claude-opus-4-8`, `gpt-5`, `o3`, `gpt-image-1.5`, `codestral-latest` and `grok-build-0.1` in code, prompt templates, configuration files, evaluation harnesses and fallback chains. Anthropic's 30 November note adds that each Claude Managed Agents agent that sets `speed: "fast"` on Opus 4.8 must be updated, and that the update creates a new agent version.

**Routed calls do not fail, so test them.** Calls to `gemini-2.5-pro`, `gemini-2.5-flash`, `gemini-4-argon` and `gemini-omni-1.1-flash` still return answers, from a different model. `gemini-2.5-flash` now lands on a Flash-Lite model, a smaller tier. Requests to SpaceXSI's `grok-imagine-image-quality` and `grok-imagine-image-pro` "are now served by `grok-imagine-image-2.0-low`" [24]. SpaceXSI dates the `grok-imagine-image-quality` retirement 2 November 2026, before this window, so it is not in the table. Run your evaluation set against the routed model before you trust the output. Google's 2 November note lists breaking API changes for the 2.5 move, among them "`thinking_level` replacing `thinking_budget`" [16]. Check the bill as well: routed 2.5 Pro traffic is charged at 3.8 Flash rates, which double on 1 January, and grounded calls are now billed per query.

**Opus 4.5 has three weeks.** It retires on 22 January (22 days from today, our arithmetic). Anthropic names two replacements. Claude Opus 5.6 "requires 30-day data retention unless your organization is eligible to use it with zero data retention (ZDR)", and on the Claude API a request that does not meet the requirement returns a 400 error [3]. If your organisation cannot meet it, the deprecations page says to move to Opus 5.5 instead [1]. The Opus 5.6 migration guide lists breaks from Opus 4.5 that also return 400 errors: thinking budgets and prefill do, and sampling parameters "can return a 400 error, even at the default value" [3].

**Two weeks for gpt-4o and gpt-4.1.** `gpt-4o`, `gpt-4o-mini`, `gpt-4.1` and `gpt-4.1-mini` shut down on 14 January, with `gpt-6-luna` as the one named replacement [9]. EU-resident workloads on GPT-5.2 or GPT-5.4 using `fast` or `priority` lose those tiers three days earlier, on 11 January.

**Use the platform's clock, not the model vendor's.** Sonnet 4.5 is gone on the Claude API but stays on Bedrock until 8 April in the commercial Regions AWS lists, with possible higher prices from 8 January. Opus 4.5 leaves the Claude API on 22 January and Bedrock on 23 May. Gemini 3.6 Flash has no shutdown date on the Gemini API, but leaves Google Cloud on 28 January. Haiku 4.5 is Active on the Claude API but deprecated in Copilot. Two notes from the vendors limit how far you can lean on a later date. On Bedrock, AWS says "New customers can't use Legacy models and existing customers may lose access to Legacy models after 15 days of inactivity" [4]. Anthropic says to check "which retirement dates apply to you instead of relying on an email" when you use a cloud platform, even one that Anthropic operates [1].

**Embeddings mean a re-index.** Our November calendar named Marengo Embed 3.0 as the replacement for 2.7. AWS lists 3.0 itself as Legacy in ap-northeast-2, the only Region its row names, with end of life on 22 March 2027 [4]. AWS says a model can stay Active in Regions a row does not name, so check the Region you use. Google Cloud's four older embedding models go on 1 April with no replacement listed [19]. Vectors from different embedding models cannot be compared, so each move means rebuilding the index. Plan one move to a model with a later date rather than two.

**Copilot administrators: check model policies.** GitHub says the alternatives in the 14 December wave "are enabled by default for Copilot Business and Copilot Enterprise" unless an administrator turned off default model access [27]. For the 18 December wave it says administrators "may need to enable access to alternative models" [28]. Before February, review any exception that uses `vscode.temporaryDefaultToLocalHarness`, and "verify your required workflows, permission controls, and sandbox configuration" on the Copilot harness, as GitHub asks [29]. Our [GitHub Copilot page](/tools/github-copilot/) has the plan details.

**Tools that lost a feature.**

- **Kiro** no longer offers inline completions as you type. Teams moving from Amazon Q Developer's IDE plugins to Kiro, the successor AWS names (see our [AWS deprecations entry](/news/aws-service-deprecations-2026/)), need another source for tab completion if they rely on it.
- **Claude Design** projects can still be moved from the Artifacts page in Claude, one at a time through "Move to Claude" or several at once, and downloaded one at a time through "Download project". Anthropic's help article warns that "Moving and downloading won't be available forever" and that "Anything left there is deleted some time after it closes" [8]. A move "can't be undone", and chats and comments do not move by either route [6, 8].
- **Codestral** has no alternative on Mistral's table [21]. Pick a model and test it on your own code-completion workload before you switch.
- **Jules** export covers settings, environment variables, scheduled tasks, connected repositories, memories, setup scripts and session history, through Jules Tools (`npm install -g @google/jules`). Code, branches and pull requests "already live in GitHub, so they stay where they are" [20].

## Caveats

**Five corrections to our November calendar.**

1. Gemini 3.6 Flash did not retire on 19 November. On the Gemini API it has "No shutdown date announced" [15]. On Google Cloud, new and inactive projects were blocked that day, and existing active projects keep access until 28 January 2027 [18].
2. The replacement Anthropic now lists for Sonnet 4.5 is `claude-sonnet-5-6`, not `claude-sonnet-5-5` [1].
3. Opus 4.5 now has a deprecation notice, dated 23 November, with retirement on 22 January 2027 [1].
4. Marengo Embed 3.0, given as the replacement for 2.7, has been Legacy on Bedrock in ap-northeast-2 since 22 September 2026, with end of life on 22 March 2027 [4].
5. It left out Codestral 25.08's retirement on 31 December [21] and the 1 December routing of Gemini 2.5 Pro and 2.5 Flash [15].

**Inconsistent vendor pages.** Anthropic's 23 November release note recommends Opus 5.5 for Opus 4.5 users, and its 30 November note recommends Sonnet 5.5 for Sonnet 4.5 users. The deprecations page now lists `claude-opus-5-6` first and `claude-sonnet-5-6` alone [1, 2]. OpenAI's `o3` page says it was "succeeded by GPT-5", which is also shut down [10]. The `gpt-5` page recommends GPT-6.3 Astra, while the deprecations table names `gpt-6.2-sol` [9, 11]. OpenAI's table lists "Fine-tuning" as a replacement for the Evals API, although self-serve fine-tuning shut down on 15 December [9, 14]. It also names `gpt-4o-mini-transcribe-2025-12-15` as the replacement for the `2025-03-20` snapshot on 20 January, then lists that same `2025-12-15` snapshot for shutdown on 26 February [9].

**What "retired" rests on.** AWS still lists Jamba 1.5, Claude 3 Haiku and Claude 3 Sonnet in ca-central-1, and Marengo Embed v2.7 under "Models with a scheduled EOL date", not under "Models that have reached EOL" [4]. We did not test calls to them. The past-deprecations table on OpenAI's page has no status column. For the 30 November endpoints (prompts, Evals, Agent Builder) we confirmed only that they are listed under past deprecations, while the `gpt-5`, `o3` and `gpt-image-1.5` model pages do read "Shut down". GitHub uses "deprecated" for models it has removed from Copilot. SpaceXSI's release-note headings carry no year; we read the November section as 2026 because the `grok-build-0.1` entry gives the full date. For the 2027 dates on the Gemini API, Google says the shutdown dates in its table "indicate the earliest possible dates on which a model might be retired" [15].

## What is not known yet

- **Opus 4.6 and Sonnet 4.6.** Their floors are 5 and 17 February 2027, but neither has a deprecation notice [1]. Anthropic gives "at least 60 days' notice" for publicly released models, so if a notice came today, the earliest retirement would be 1 March 2027 (our arithmetic).
- **Haiku 4.5** is still Active on the Claude API, although its floor of 15 October 2026 has passed. No notice is published.
- **Gemini 3.6 Flash and 3.8 Flash on the Gemini API:** no shutdown date announced.
- **Claude Design deletion date:** not published. Anthropic says only "some time after it closes".
- **Jules refunds or subscription changes:** not published in the changelog entry.
- **Kiro:** the changelog gives no reason for retiring Tab Autocomplete. We read only the entries from 17 to 24 December.
- **The price of `grok-imagine-image-2.0-low`:** not listed on SpaceXSI's models page, which shows only `grok-imagine-image` and `grok-imagine-image-2.0`. The release notes say only "at a lower per-image price".
- **The day in February** when VS Code removes the Local harness: not published.
- **Gemini 2.5 Pro and 2.5 Flash on Google Cloud:** the lifecycle table lists retirement on 20 October 2026, before this window. We did not check what calls there return.

## Sources

1. Anthropic, "Model deprecations" (fetched 2026-12-31): [https://platform.claude.com/docs/en/about-claude/model-deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
2. Anthropic, "Release notes", entries of 23 and 30 November 2026 (fetched 2026-12-31): [https://platform.claude.com/docs/en/release-notes/overview](https://platform.claude.com/docs/en/release-notes/overview)
3. Anthropic, "Claude Opus 5.6 migration guide", data retention and breaking changes from Opus 4.5 (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/opus-5-6/migration-guide](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
4. AWS, "Model lifecycle (Legacy)", Amazon Bedrock User Guide (fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html)
5. Anthropic, "Claude Code CHANGELOG", versions 2.1.349 (npm, 16 December 2026) and 2.1.353 (npm, 18 December 2026) (fetched 2026-12-31): [https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
6. Anthropic, "Claude Design has moved into Claude" (1 December 2026): [https://claude.com/changelog/claude-design-has-moved-into-claude](https://claude.com/changelog/claude-design-has-moved-into-claude)
7. Anthropic, Claude changelog, "Claude Design is now built into Claude" (14 December 2026; fetched 2026-12-31): [https://claude.com/changelog?feature=artifacts](https://claude.com/changelog?feature=artifacts)
8. Anthropic, "Move from standalone Claude Design to Claude", Claude Help Center (no date shown; fetched 2026-12-31): [https://support.claude.com/en/articles/17440474](https://support.claude.com/en/articles/17440474)
9. OpenAI, "Deprecations" (fetched 2026-12-31): [https://developers.openai.com/api/docs/deprecations](https://developers.openai.com/api/docs/deprecations)
10. OpenAI, "o3" model page (fetched 2026-12-31): [https://developers.openai.com/api/docs/models/o3](https://developers.openai.com/api/docs/models/o3)
11. OpenAI, "GPT-5" model page (fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-5](https://developers.openai.com/api/docs/models/gpt-5)
12. OpenAI, "gpt-image-1.5" model page (fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-image-1.5](https://developers.openai.com/api/docs/models/gpt-image-1.5)
13. OpenAI, "gpt-image-2.6-flare" model page (fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-image-2.6-flare](https://developers.openai.com/api/docs/models/gpt-image-2.6-flare)
14. OpenAI, "Changelog", entry of 15 December 2026 (fetched 2026-12-31): [https://developers.openai.com/api/docs/changelog](https://developers.openai.com/api/docs/changelog)
15. Google, "Gemini API deprecations" (fetched 2026-12-31): [https://aistudio.google.com/docs/deprecations](https://aistudio.google.com/docs/deprecations)
16. Google, "Gemini API release notes", entries of 2 November and 1, 10 and 15 December 2026 (fetched 2026-12-31): [https://aistudio.google.com/docs/changelog](https://aistudio.google.com/docs/changelog)
17. Google, "Gemini Developer API pricing" (fetched 2026-12-31; the TTS, Robotics ER 2 and cache storage rows fetched 2027-01-01): [https://aistudio.google.com/docs/pricing](https://aistudio.google.com/docs/pricing)
18. Google Cloud, "Gemini 3.6 Flash" model page (fetched 2026-12-31): [https://docs.cloud.google.com/gemini/platform/models/gemini/3-6-flash](https://docs.cloud.google.com/gemini/platform/models/gemini/3-6-flash)
19. Google Cloud, "Model versions and lifecycle" (fetched 2026-12-31): [https://docs.cloud.google.com/gemini/platform/models/model-versions](https://docs.cloud.google.com/gemini/platform/models/model-versions)
20. Google, "Jules changelog", "Jules Turndown" entry (29 October 2026; fetched 2026-12-31): [https://jules.google/docs/changelog/](https://jules.google/docs/changelog/)
21. Mistral AI, "Models" overview with the deprecation table (fetched 2026-12-31): [https://docs.mistral.ai/getting-started/models/](https://docs.mistral.ai/getting-started/models/)
22. Mistral AI, "Codestral 25.08" model page (fetched 2026-12-31): [https://docs.mistral.ai/models/codestral-25-08](https://docs.mistral.ai/models/codestral-25-08)
23. Mistral AI, "Mistral Large 4 (Le Chonk) is now open weight" (no date on the page; fetched 2026-12-31): [https://mistral.ai/news/mistral-large-4-oss/](https://mistral.ai/news/mistral-large-4-oss/)
24. SpaceXSI, "Release notes" (fetched 2026-12-31): [https://docs.grok.com/developers/release-notes](https://docs.grok.com/developers/release-notes)
25. SpaceXSI, "Models and pricing" (fetched 2026-12-31): [https://docs.grok.com/developers/models](https://docs.grok.com/developers/models)
26. GitHub, "GitHub Copilot models deprecated on November 16, 2026" (16 November 2026): [https://blog.github.com/changelog/2026-11-16-github-copilot-models-deprecated-on-november-16-2026/](https://blog.github.com/changelog/2026-11-16-github-copilot-models-deprecated-on-november-16-2026/)
27. GitHub, "GitHub Copilot models deprecated on December 14, 2026" (15 December 2026): [https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)
28. GitHub, "GitHub Copilot models deprecated on December 18, 2026" (18 December 2026): [https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)
29. GitHub, "VS Code retires the Local harness in February 2027" (16 November 2026): [https://blog.github.com/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/](https://blog.github.com/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/)
30. Kiro, "Changelog", Kiro IDE 1.7.54 (17 December 2026) and Kiro for VS Code 1.7.54 (18 December 2026) (fetched 2026-12-31): [https://kiro.dev/changelog/](https://kiro.dev/changelog/)

## Further reading

- [Model retirements, November 2026 to January 2027](/news/model-retirements-november-2026/): the previous calendar, corrected above.
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): the models Anthropic now names as replacements.
- [GPT-6.2 and GPT-6.3](/news/openai-gpt-6-2-gpt-6-3/): GPT-6.2 Sol, the replacement OpenAI names for `gpt-5`, `o3`, `gpt-5.1` and `gpt-5.3-codex`.
- [OpenAI shuts down self-serve fine-tuning](/news/openai-fine-tuning-shutdown/): the 15 December shutdown in detail.
- [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/): Google's newer tiers, and the Argon move to Carbon in detail.
- [Open-weight models, December 2026](/news/open-weight-models-december-2026/): the month's open-weight releases and licences.
- [Cursor becomes Grok Build](/news/cursor-becomes-grok-build/): another coding tool that changed shape, on 30 November.
- [AWS consolidates its AI stack](/news/aws-service-deprecations-2026/): Amazon Q Developer's IDE plugins and the move to Kiro.
- [Claude by Anthropic](/tools/claude-anthropic/), [OpenAI API](/tools/openai-api/), [Google Gemini](/tools/google-gemini/), [Mistral AI](/tools/mistral-ai/) and [xAI Grok](/tools/xai-grok/): current lineups per vendor.
- [Amazon Bedrock](/tools/amazon-bedrock/), [GitHub Copilot](/tools/github-copilot/) and [Claude Design](/tools/claude-design/): the platforms and products with their own retirement rules.
