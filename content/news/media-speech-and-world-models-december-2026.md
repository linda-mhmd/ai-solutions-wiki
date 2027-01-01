---
title: "Media, speech and world models, December 2026: OpenAI sound, SeedWorld and Qwen-Audio-4"
description: "In December 2026 OpenAI added sound generation to ChatGPT and Codex but not the API, ByteDance previewed SeedWorld for invited partners, and Alibaba, Meta, Google and Microsoft shipped new image, video, voice and transcription models. What is callable, at what price, and what is only reported."
date: 2026-12-30
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2027-01-01
categories: [News]
tags: [model-release, multimodal, text-to-speech, speech-to-text, image-generation, video-generation, world-model, openai, bytedance, seed, alibaba, qwen, wan, meta, muse, google, gemini, microsoft, mai, mistral, amazon, chronos, watermarking]
related:
  - news/gemini-4-neon-and-helium
  - news/open-weight-models-december-2026
  - news/microsoft-mai-models
  - tools/openai-api
  - tools/alibaba-model-studio
  - tools/meta-llama
  - tools/google-gemini
  - tools/microsoft-phi
  - glossary/world-model
  - glossary/ai-watermarking
  - glossary/text-to-speech
  - glossary/speech-to-text
  - guides/synthetic-media-eu-ai-act-transparency
  - comparisons/llm-landscape-2026
---

In December 2026 several vendors shipped models for sound, images, video and speech. OpenAI's system card of 23 December describes sound generation in ChatGPT and Codex, and its help centre says it is not available through the API. ByteDance's Seed team published SeedWorld 1.0 Preview on 29 December, a world model open only to invited enterprise partners. Alibaba Cloud's Model Studio listed the Qwen-Audio-4 family and Qwen-Image-3.5 on 30 December, after the Wan 3.0 and HappyWan video models on 7 December. Meta released Muse Image 2, Muse Video 2 and Muse Realtime Voice, Google shipped Nano Banana 3, Lyria 4, Gemini Transcribe 1 and Gemini Live 1, and Microsoft AI released MAI Transcribe 2.5. Mistral and Amazon added two models for the physical world: Crashtral for vehicle crash simulation and Chronos-3 for forecasting.

Numbers in brackets refer to the Sources list at the end.

## What is actually different

### The models at a glance

| Model | Vendor | Date | What it makes | How to get it | Price as published |
| --- | --- | --- | --- | --- | --- |
| Sound generation in ChatGPT and Codex | OpenAI | 23 Dec | Sound effects, ambience, instrumental music and speech from text | Paid ChatGPT plans; not the API | Not published |
| SeedWorld 1.0 Preview | ByteDance Seed | 29 Dec | Interactive 3D scenes with native audio | Invited enterprise partners, waitlist | Not published |
| `qwen-audio-4-asr`, `-asr-streaming`, `-tts`, `-live` | Alibaba Cloud | 30 Dec | Speech recognition, speech synthesis with voice cloning, full-duplex speech to speech | Model Studio API | Not on the release list |
| `qwen-image-3.5` | Alibaba Cloud | 30 Dec | Image generation and editing, RGBA output | Model Studio API | Not on the release list |
| `wan3.0-video`, `wan3.0-video-prime` | Alibaba Cloud | 7 Dec | Video up to 30 seconds | Model Studio API, Global | Not on the release list |
| `happywan`, `happywan-prime` | Alibaba Cloud | 7 Dec | Reference video, 480P to 1080P, up to 45 seconds | Model Studio API, International | Not on the release list |
| `muse-image-2.0`, `muse-video-2.0` | Meta | 15 Dec | Images; video clips of 4 to 30 seconds at 720p with sound | Meta Model API | $0.01 per image; $0.08 per second of generated video and of input video |
| Muse Realtime Voice (`muse-realtime-voice-1.0`) | Meta | 17 Dec | Speech to speech | Meta Model API | $0.02 per minute of session time |
| Nano Banana 3 (`gemini-nano-banana-3`) | Google | 8 Dec, GA | Images | Gemini API, paid tier only | $30 per million image output tokens |
| Lyria 4 (`lyria-4`) | Google | 15 Dec, GA | Music | Gemini API, paid tier only | $0.10 per request, including each edit turn |
| Gemini Transcribe 1 (`gemini-transcribe-1`) | Google | 10 Dec | Transcription | Gemini API | $1.25 per million audio input tokens, $7.50 per million text output tokens |
| MAI Transcribe 2.5 | Microsoft AI | 3 Dec | Transcription in 65 languages | Microsoft Foundry, OpenRouter, Microsoft Labs, Vercel | $0.10 per hour of audio |
| Crashtral (Mistral Crash Dynamics) | Mistral AI | 3 Dec | Frontal crash behaviour from finite-element meshes | Early preview for evaluation | Not published |
| Chronos-3 | Amazon | 4 Dec | Time-series forecasts, steerable with text | Open weights, Apache 2.0 | Not applicable (open weights) |

### OpenAI: sound generation in ChatGPT and Codex, not in the API

OpenAI's Sound System Card, dated 23 December 2026, describes a model that generates sound effects, ambience, instrumental music and speech from text. It says "The model generates new audio from text and does not support editing existing audio recordings", and that sound generation "is available in ChatGPT and Codex on paid plans, starting with Go and above" [1]. The card names no model and gives no model ID or price.

OpenAI's help article says "Sound generation is available globally on all paid ChatGPT plans on web and desktop", in Work mode with higher reasoning, not in Instant mode. It also says: "This sound generation capability isn't currently available through the API." It rules out "Standalone songs, lyrics, and singing", music in a named artist's style, voice cloning and audio input [2]. On 1 January 2027 no model on OpenAI's API pricing page had "sound" in its ID [3].

On safety, two classifiers screen the request and the output. The card says "The combined block rate was lowest for self-harm (96.3%) and sexual content (96.6%)", and that the misses were mainly lower-acuity vocal delivery, such as sexually suggestive but non-explicit speech. Each clip carries an imperceptible SynthID watermark, which the card says can be harder to detect in very short clips or in mixed audio, and OpenAI offers a public tool to check it [1]. See [AI watermarking](/glossary/ai-watermarking/).

### ByteDance Seed: SeedWorld 1.0 Preview, and what the press reports

ByteDance's Seed team publishes its models on its own blog. For November and December 2026 the blog lists Seedream 5.5 (9 November), "Introducing Seed Audio 1.5: Audio Creation for Professional Production" (30 November), "Introducing Seed3D 3.0: Finer Detail, More Control" (14 December) and the SeedWorld post (29 December) [5]. We read only the SeedWorld post.

SeedWorld is what ByteDance calls "a new Programmable World Model paradigm". It generates and simulates 3D scenes with control over layout, motion, camera viewpoint and events, controlled by keyboard, mouse or natural language, and it generates audio natively. The preview "is now available to invited enterprise partners and will gradually expand access based on feedback", with a waitlist. The post mentions no API, weights, licence or price. ByteDance says "SeedWorld 1.0 Preview surpassed the previous best published results across all benchmarks" in its five-benchmark evaluation, and that "VLA policies trained inside it with reinforcement learning succeeded more often on real robots" [4]. Both are ByteDance's own claims. See [world model](/glossary/world-model/).

**Reported, not confirmed by ByteDance.** Press reports say ByteDance's cloud unit, Volcano Engine, announced the **Seedance 2.6** video model, in flagship and Flash versions that take text, image and audio input and make clips of 4 to 30 seconds, at its FORCE conference in Shanghai on 16 December 2026, with API access to follow [7]. The same reports name a **Seed 2.2 Turbo** language model with audio input; only one outlet, aibase, describes it [8]. We saw these reports in search results only. The Seed blog has no post on Seedance 2.6 or Seed 2.2, and the Seedance page on the Seed site lists only Seedance 1.0 [5, 6].

### Alibaba Cloud Model Studio: Qwen-Audio-4, Qwen-Image-3.5, Wan 3.0 and HappyWan

Model Studio's list of newly released models adds these in December, among others [9]:

- **30 December:** `qwen-audio-4-asr` (speech recognition with speaker labels and timestamps), `qwen-audio-4-asr-streaming` (International, real-time, optional speaker labels), `qwen-audio-4-tts` (speech synthesis with voice cloning and finer control of delivery), `qwen-audio-4-live` (International, full-duplex speech to speech that handles tasks in the background) and `qwen-image-3.5` (International and Global, image generation and editing with RGBA transparent output and up to 10 reference images).
- **22 December:** `happyoyster-1.5-adventure` (International), an interactive world model that adds 480p and 720p options and extends sessions to 10 minutes.
- **8 December:** `qwen-image-3.0-pro` (Global, dense layouts and fine text rendering) and `qwen-audio-3.1-understanding` (speech, environmental sounds and music).
- **7 December:** `wan3.0-video` (Global, 480P to 1080P, up to 30 seconds), `wan3.0-video-prime` (Global, up to 30 seconds), `happywan` and the faster `happywan-prime` (International, text, image and reference input, 480P to 1080P, up to 45 seconds), `qwen-image-3.0` (Global) and `qwen3.8-omni-flash` (Global, text, image, audio and video input).

The list gives no prices. Availability differs by deployment, so check the entry for the one your account uses. See [Alibaba Cloud Model Studio](/tools/alibaba-model-studio/).

### Meta: Muse Image 2, Muse Video 2 and Muse Realtime Voice

Meta released **Muse Image 2** (`muse-image-2.0`) and **Muse Video 2** (`muse-video-2.0`) on 15 December. Its post describes video "clips of 4 to 30 seconds at 720p", with sound, from text and reference images, video and audio [11]. On 17 December it released **Muse Realtime Voice**, which it calls "a frontier speech-to-speech model built for low-latency, natural conversation in agentic settings", in 11 languages [12].

Meta's pricing page, read on 1 January 2027, lists `muse-image-2.0` at $0.01 per image returned, `muse-video-2.0` at $0.08 per second of generated video and $0.08 per second of input video, and Muse Realtime Voice at $0.02 per minute of session time, with delegated model calls billed separately. `muse-voice-transcribe-1.0` stays at $0.18 per hour of audio [10]. See [Meta Muse Spark and Llama](/tools/meta-llama/).

### Google: image, music, transcription and live voice

Google's release notes record **Gemini 4 Live** and **Gemini 4 Live Translate** (2 December; Google says Live Translate covers more than 70 languages), **Nano Banana 3** GA on the paid tier only (8 December), **Gemini Transcribe 1** and **Transcribe Live 1** (10 December), **Lyria 4** GA on the paid tier only (15 December) and **Gemini Live 1** GA with **Gemini Live Duplex 1** on `v1beta` (16 December) [13]. On 15 December `lyria-realtime-exp` and the Live Music API shut down; requests to them fail and nothing reroutes automatically [13]. Prices are in the table above [14]. Our [Gemini 4 entry](/news/gemini-4-neon-and-helium/) has the Live rates.

### Microsoft AI: MAI Transcribe 2.5

Microsoft AI released MAI Transcribe 2.5 on 3 December 2026, at $0.10 per hour of audio. The post says it "is available now through" Microsoft Foundry, OpenRouter, Microsoft Labs and Vercel, and gives no preview or GA label. Microsoft says it covers 65 languages, "reduces the word error rate by 23% relative to MAI Transcribe 2" on the 60 languages the earlier model already supported, averages a 4.5% word error rate on FLEURS across 64 languages, "processes an hour of audio in under 6 seconds" and "supports up to 10,000 keywords" for biasing [15]. These are Microsoft's figures. Microsoft Foundry names MAI-Transcribe-2.5 among the replacements for `whisper` and the `gpt-4o` transcription models it retires in January and February 2027 [16]. See [our January 2027 calendar](/news/model-retirements-and-price-changes-january-2027/).

### Two models for the physical world: Crashtral and Chronos-3

**Crashtral.** Mistral's changelog lists "Mistral Crash Dynamics (Crashtral) early preview" on 3 December 2026 [18]. The release note says "Mistral Crash Dynamics (Crashtral) is our first physics foundation model and the latest model in the Forged family". It is a 1.5B-parameter model that "predicts full-vehicle frontal crash behavior directly from finite-element meshes". It is "available in early preview for evaluation", with "open weights on Hugging Face planned for January 2027". The note gives no model ID or licence, and says the model "is not intended for certification or homologation" [17].

**Chronos-3.** Amazon released Chronos-3 on 4 December 2026 in five sizes, "available as open weights under the Apache 2.0 license". It forecasts time series and can be steered with natural-language context. Amazon says text context cuts forecast error by about 30% on average on its own benchmark [19]. Our [LLM landscape](/comparisons/llm-landscape-2026/) has more detail.

### Covered in other entries

- **Cohere Transcribe 2** (7 December): open-weight speech recognition in 2B and 450M sizes under Apache 2.0, in 14 languages. See [Cohere](/tools/cohere/).
- **Voxtral 3.1** (21 December): Mistral's transcription and speech models in public preview. See [Mistral AI](/tools/mistral-ai/).
- **GPT-Live-1.2** (18 December): OpenAI's changelog says it accepts live video during voice calls and adds ten built-in voices [3]. See [OpenAI API](/tools/openai-api/).
- **MiniCPM-o 5.5** (28 December): an open-weight omni model that returns text and speech, under Apache 2.0. See [open-weight models, December 2026](/news/open-weight-models-december-2026/).

## Why it matters for builders

**Check the surface before you plan on a model.** OpenAI's sound generation and ByteDance's SeedWorld have no API you can call today. Seedance 2.6 and Seed 2.2 Turbo have no ByteDance page we could find. Build on what is listed on a pricing page or in a model catalogue: Meta's media models, Google's Nano Banana 3, Lyria 4 and Transcribe 1, Model Studio's Qwen and Wan models, and MAI Transcribe 2.5.

**Transcription prices come in different units.** MAI Transcribe 2.5 is priced per hour of audio, Gemini Transcribe 1 per million tokens, Meta's transcription per hour and Voxtral per minute. Convert each to cost per hour of your own audio before you compare, and test accuracy on your own recordings, not the vendors' benchmarks. See [speech-to-text](/glossary/speech-to-text/) and [voice AI implementation](/guides/voice-ai-implementation/).

**Voice cloning and watermarks need a policy.** `qwen-audio-4-tts` offers voice cloning, while OpenAI's sound generation refuses it. OpenAI watermarks its clips with SynthID, and says the mark is harder to detect in short or mixed clips. If you publish generated audio or video in the EU, read [synthetic media and the EU AI Act](/guides/synthetic-media-eu-ai-act-transparency/).

**World models are early.** SeedWorld is a preview for invited partners, and its benchmark claims are ByteDance's own. HappyOyster 1.5 is callable on Model Studio's International deployment, with no price on the release list. Test either on your own scenes before you plan a product on it.

## What is not known yet

- **OpenAI sound:** the model name, a price, length limits and whether an API will follow.
- **SeedWorld:** access terms, price and licence, and when the waitlist opens further.
- **Seedance 2.6 and Seed 2.2 Turbo:** a ByteDance or Volcano Engine page, model IDs and prices.
- **Model Studio December models:** prices, which the release list does not give.
- **Crashtral:** the licence, and whether the January 2027 weights arrive on time.

## Sources

1. OpenAI, "Sound System Card" (23 December 2026; fetched 2027-01-01): [https://deploymentsafety.openai.com/sound](https://deploymentsafety.openai.com/sound)
2. OpenAI Help Center, article on generating sound in ChatGPT and Codex (fetched 2027-01-01): [https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex)
3. OpenAI, API pricing and API changelog, entry of 18 December 2026 (both fetched 2027-01-01): [https://developers.openai.com/api/docs/pricing](https://developers.openai.com/api/docs/pricing) and [https://developers.openai.com/api/docs/changelog](https://developers.openai.com/api/docs/changelog)
4. ByteDance Seed, SeedWorld launch post (29 December 2026; fetched 2027-01-01): [https://seed.bytedance.com/en/blog/world-model-seedworld-launch](https://seed.bytedance.com/en/blog/world-model-seedworld-launch)
5. ByteDance Seed, model blog list (fetched 2027-01-01): [https://seed.bytedance.com/en/blog_list/models](https://seed.bytedance.com/en/blog_list/models)
6. ByteDance Seed, Seedance page (fetched 2027-01-01): [https://seed.bytedance.com/en/seedance](https://seed.bytedance.com/en/seedance)
7. Press: TechNode, "ByteDance launches Seedance 2.6 with improved video editing and extension" (16 December 2026; seen in search results only): [https://technode.com/2026/12/16/bytedance-launches-seedance-2-6-with-improved-video-editing-and-extension/](https://technode.com/2026/12/16/bytedance-launches-seedance-2-6-with-improved-video-editing-and-extension/)
8. Press: aibase, report on the Volcano Engine FORCE conference (seen in search results only): [https://www.aibase.com/news/32934](https://www.aibase.com/news/32934)
9. Alibaba Cloud Model Studio, "Newly released models" (fetched 2027-01-01): [https://www.alibabacloud.com/help/en/model-studio/newly-released-models](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
10. Meta, "Pricing and rate limits", Meta Model API docs (fetched 2027-01-01): [https://dev.meta.ai/docs/pricing-rate-limits](https://dev.meta.ai/docs/pricing-rate-limits)
11. Meta, "Start creating with Muse Image 2 and Muse Video 2", developer blog (15 December 2026; read on 31 December 2026 for our Meta page): [https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)
12. Meta, "Muse Realtime Voice", developer blog (17 December 2026; read on 31 December 2026 for our Meta page): [https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice)
13. Google, "Gemini API release notes", entries of 2 to 16 December 2026 (fetched 2027-01-01): [https://aistudio.google.com/docs/changelog](https://aistudio.google.com/docs/changelog)
14. Google, "Gemini Developer API pricing" (fetched 2027-01-01): [https://aistudio.google.com/docs/pricing](https://aistudio.google.com/docs/pricing)
15. Microsoft AI, MAI Transcribe 2.5 post (3 December 2026; fetched 2027-01-01): [https://microsoft.ai/news/mai-transcribe-2](https://microsoft.ai/news/mai-transcribe-2)
16. Microsoft Learn, "Model retirement schedule", Microsoft Foundry (updated 16 December 2026; fetched 2027-01-01): [https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-lifecycle-retirement](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/model-lifecycle-retirement)
17. Mistral AI, release note "Mistral Crash Dynamics (Crashtral) early preview" (fetched 2027-01-01): [https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview](https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview)
18. Mistral AI, changelog, entry of 3 December 2026 (fetched 2027-01-01): [https://docs.mistral.ai/getting-started/changelog/](https://docs.mistral.ai/getting-started/changelog/)
19. Amazon Science, "Introducing Chronos-3" (4 December 2026; fetched 2027-01-01): [https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language](https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language)

## Further reading

- [Gemini 4 Neon and Helium](/news/gemini-4-neon-and-helium/): Google's December voice, transcription, image and music models with their rates.
- [Open-weight models, December 2026](/news/open-weight-models-december-2026/): MiniCPM-o 5.5, Cohere Transcribe 2 and the other open releases.
- [Microsoft's MAI models](/news/microsoft-mai-models/): the MAI line, including MAI Transcribe 2.5.
- [Model retirements and price changes, January 2027](/news/model-retirements-and-price-changes-january-2027/): the Foundry speech models that retire in January and February.
- [World model](/glossary/world-model/), [AI watermarking](/glossary/ai-watermarking/), [text-to-speech](/glossary/text-to-speech/), [speech-to-text](/glossary/speech-to-text/) and [multimodal model](/glossary/multimodal-model/): the terms used here.
- [AI image and video generation guide](/guides/ai-image-video-generation-guide/), [voice AI implementation](/guides/voice-ai-implementation/) and [synthetic media and the EU AI Act](/guides/synthetic-media-eu-ai-act-transparency/): how to build with these models.
- [Sora vs Runway vs Veo](/comparisons/sora-vs-runway-vs-veo/): the video generators compared.
