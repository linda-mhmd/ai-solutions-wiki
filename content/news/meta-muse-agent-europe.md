---
title: "Meta's Muse agent reaches the UK, the EU and India; Muse Charm on sale; Ember and Glimmer 1.5"
description: "Meta launched Muse in the UK (23 November), the EU (7 December) and India (15 December), sold the $299 Muse Charm in the US, and shipped Muse Ember 1.1 at $0.07/$0.35 per million tokens and Muse Glimmer 1.5, a 30B Apache 2.0 model with a 1M+ context."
date: 2026-12-07
lastmod: 2026-12-31
last_updated: 2026-12-31
last_verified: 2026-12-31
categories: [News]
tags: [meta, muse, ai-agents, personal-agent, eu-availability, muse-ember, muse-glimmer, open-weight, model-release, pricing, image-generation, video-generation, voice-ai, multi-agent-systems]
related:
  - tools/meta-muse
  - tools/meta-llama
  - news/meta-muse-first-month
  - news/meta-muse-wonder-and-spark-open
  - news/meta-muse-spark-model-api
  - news/open-weight-models-october-2026
  - glossary/prompt-injection
  - glossary/multi-agent-systems
  - comparisons/gdpr-vs-eu-ai-act
  - guides/self-hosting-llms-hardware-and-economics
---

Meta took its Muse personal AI agent to the UK, the EU and India in the last weeks of 2026. According to Meta's newsroom, Muse launched in the UK on 23 November and in the EU on 7 December, for users aged 18 and over, and in India on 15 December, for "anyone aged 18" in the India post's wording. Meta's UK post also links a Singapore launch dated 27 October. On 3 December Meta wrote that Muse Charm, a $299 pocket device for Muse, had gone on sale in the US "earlier this week". On 21 December it added Muse Network, which lets one person's Muse coordinate with the Muses of people they trust.

On the developer side, Meta added a low-cost model tier and refreshed its small open-weight model. Muse Ember 1.1 (`muse-ember-1.1`, 7 December) costs $0.07 per million input tokens and $0.35 per million output tokens, by Meta's figures. Muse Glimmer 1.5, released on 18 December under Apache 2.0 according to Meta's research post, keeps the 30B dense size, and its model card raises the context to "1M+". Muse Image 2 and Muse Video 2 followed on 15 December, and Muse Realtime Voice, a speech-to-speech model, on 17 December. The US launch and the first weeks of controversy are in [Muse's first month](/news/meta-muse-first-month/).

## What is actually different

### 1. Where Muse is available

Dates and platforms are as Meta's own posts state them.

| Market | Launch date | Platforms, per Meta | Notes |
|---|---|---|---|
| United States | 8 September 2026 | iOS, Android, muse.ai | The launch post, which carries a second date, 18 December 2026, with no update note, still says "rolling out in the US" and "coming soon to AI glasses". |
| Singapore | 27 October 2026 | iOS, Android, muse.ai | "Coming soon to AI glasses". The page states no age limit. |
| United Kingdom | 23 November 2026 | iOS, Android, muse.ai and WhatsApp | 18 and over. The page carries a second date, 24 November, with no update note. |
| European Union | 7 December 2026 | iOS, Android and muse.ai, with chat "directly in WhatsApp" | 18 and over. Glasses support "in the months ahead". |
| India | 15 December 2026 | iOS and WhatsApp, "with Android coming soon" | Meta's wording is "anyone aged 18". The page carries a second date, 16 December, with no update note. |

The EU post repeats the privacy claims of the other launches. Meta says "Your conversations with Muse, and the data in your virtual machine, aren't shared with Meta's advertising systems." It says each Muse gets its own virtual computer in the cloud and that "Your information and logins are kept there, not in Meta's other services, and no one else's Muse can access them." On training, it says "You'll be able to decide whether we can use your interactions with Muse to train and improve AI at Meta", with a switch in Settings, and that Meta does not use interactions containing private messages. The post does not say whether that switch starts on or off.

The EU post also leaves things out. It names no member states, and it does not mention the EEA countries outside the EU, Switzerland, a data location, the GDPR, the Digital Markets Act or any regulator. On price it says only that Muse is "free to use for most of what people need, with subscription plans for those who want to do even more". No subscription prices are on any of the regional launch posts.

### 2. Muse Charm

Meta's post of 3 December describes Muse Charm as "the first device built just for your Muse". According to that post:

- **Price:** "It's $299 and this first run is limited".
- **Where:** the US only, for ages 18 and over. It went on sale "through Muse earlier this week" and is "also available at Meta Lab stores while supplies last". No exact sale date is published.
- **Connectivity:** Verizon 5G, with 12 months of wireless service included. A footnote says "Paid plan required after 12 months". The price of that plan is not published.
- **Hardware:** a 2-inch OLED screen, a fingerprint sensor, 5G, Wi-Fi and Bluetooth, front (5MP) and back (9MP) cameras, a speaker, and up to 24 hours of battery life. Meta says the cameras capture images only when you ask for a photo or tap the screen.

The post does not say whether a paid Muse subscription is needed to use the device. The page carries a second date, 18 December, with no update note.

### 3. Muse Network

Muse Network, announced on 21 December, connects your Muse with the Muses of people you choose, such as family or colleagues, to coordinate plans, reminders and follow-ups. Meta says the Muses "communicate directly over an encrypted channel" and that you can follow their conversation on the connection page. You set what your Muse may share with each connection, and by default it checks with you "before sharing details beyond what you've allowed for that connection". Meta says Muse Network "will be available everywhere Muse is", including in WhatsApp. The newsroom post itself names no protocol, but it links a design post Meta published the same day on muse.ai, "How We Built Muse Network". According to that post, "Muses talk over an encrypted channel directly from one person's VM to the other's", "Inside TLS, we run a hybrid Noise handshake over a WebSocket", the handshake combines ML-KEM-768, which the post calls "NIST's standardized post-quantum key-encapsulation mechanism", with the P-521 elliptic curve, and "Muse Network messages are end to end encrypted between VMs." It says Muse Network is covered by Meta's bug bounty programme from that day. Neither post mentions a developer API.

### 4. The new Muse models

Prices are per million tokens unless stated, from Meta's posts and model pages as fetched on 31 December 2026.

| Model | ID | Date | Price, per Meta | Context | Input | Weights |
|---|---|---|---|---|---|---|
| Muse Ember 1.0 | `muse-ember-1.0` | 9 November 2026 | $0.10 in, $0.50 out up to 200K input; $0.30 in, $1.50 out above 200K | Not stated in the post | Text, image, audio, video | Not stated |
| Muse Ember 1.1 | `muse-ember-1.1` | 7 December 2026 | $0.07 in, $0.002 cached in, $0.35 out, "no long-context premium" | 1M (model page; the blog post states none) | Text, images, audio, video | Not stated |
| Muse Glimmer 1.5 | Hugging Face `meta-models/Muse-Glimmer-1.5-30B` | 18 December 2026 (research post; the card says "December 2026") | Free download; no hosted price found | "1M+" | Text, image, video; text out; no audio | Apache 2.0, about 29.6B, dense |
| Muse Glimmer 1.0, for comparison | Hugging Face `meta-models/Muse-Glimmer-30B` | "August 2026" | Free download | "131,072+" | Text, image | Apache 2.0, about 29.6B |
| Muse Image 2 | `muse-image-2.0` | 15 December 2026 | $0.01 per image (model page) | Not applicable | Text and reference images | Not stated |
| Muse Video 2 | `muse-video-2.0` | 15 December 2026 | $0.08 per second in and $0.08 per second out (model page) | 720p, 4 to 30 seconds, six aspect ratios from 21:9 to 9:16, with sound | Text, images, video, audio | Not stated |
| Muse Realtime Voice | `muse-realtime-voice-1.0` (model page only) | 17 December 2026 | $0.02 per minute of session time, plus reasoning tokens from delegation | Sessions up to 60 minutes | Speech, 11 languages | Not stated |

**Muse Ember.** Meta calls Ember 1.0 "our smallest, most efficient model". For 1.1, Meta says "This marks a 30% decrease in costs over Muse Ember 1.0". Our arithmetic agrees for prompts up to 200K tokens ($0.07 against $0.10, $0.35 against $0.50). Above 200K tokens, where Ember 1.0 charged $0.30 and $1.50, the 1.1 prices are about 77 percent lower (our arithmetic). Meta's 1.1 post lists Meta Model API, Muse Code, Google Cloud, Microsoft Foundry, Oracle, OpenRouter, Vercel and OpenCode as places to use it. The model page lists a shorter set: Meta Model API, Muse Code, OpenRouter, Google Cloud and Microsoft Foundry. We did not check the partners' own catalogues. Meta's Ember 1.0 post reports an Artificial Analysis Intelligence Index score of 36 at max effort, level with Claude Haiku 5.5 at max effort in the same table. The 1.1 post shows its benchmark results only in charts. We have not seen either reproduced outside Meta's posts.

**Muse Glimmer 1.5.** Meta's research post introducing it is dated 18 December 2026 and says the model "is available now" on dev.meta.ai and Hugging Face. Meta's card says 1.5 is "Built on the Muse Glimmer 1.0 architecture" and improves agentic and coding work, reasoning efficiency, long context and local inference "without increasing model size". Besides the jump from a 131,072+ token context to 1M+, the input list gains video. The card lists no access gate, and Meta's model page says "Download the weights under Apache 2.0". The card offers INT4 and NVFP4 4-bit variants "optimized for inference on 24/32 GB consumer hardware". Meta's research post adds that "With 4-bit KV-cache quantization, 32 GB of RAM is enough for a million tokens of context", and that "24 GiB GPUs fit 512K context or 1M with vision encoder CPU offloading." Meta's Hugging Face organisation also lists GGUF and ExecuTorch repositories. The card says "Until native Muse Glimmer 1.5 support lands in upstream engines" users should follow Meta's own guide. It gives setup steps for vLLM, SGLang, Docker Model Runner and Transformers, and says the quantised versions work in llama.cpp, Ollama and LM Studio.

Meta's card reports Glimmer 1.5 at 34 on the Artificial Analysis Intelligence Index (v5.0.2), against 6 for Glimmer 1.0, and at 74.1 on DeepSWE v1.1, against 4.4 for 1.0. On the same table it places Qwen 3.8-27B at 49.1 and Qwen4-35B-A3B at 63.0 on DeepSWE. Glimmer 1.5 was run at "xhigh" effort and 1.0 at "high", and the 74.1 carries an asterisk the card does not explain. A rise of about 17 times on DeepSWE (our arithmetic) between two versions of the same size, run at different effort settings, is too large to read as a like-for-like gain. These are Meta's own figures and have not been reproduced independently.

**Muse Image 2 and Muse Video 2.** Meta's post of 15 December says Image 2 makes images from text and reference images and edits them in natural language, and claims better realism, factual accuracy including infographics, and character consistency than Muse Image 1. Video 2 makes video with sound from text, reference images, video and audio, can extend a clip and can edit a video's look, camera, motion or sound. Both are "available on Meta Model API and Muse Code". The post names fal, Higgsfield and Runway as partners, with Adobe Firefly to follow "soon". The post gives no prices and no benchmarks. The prices in the table come from the model pages. The post says nothing about watermarks or other provenance marks.

**Muse Realtime Voice.** Meta calls it "a frontier speech-to-speech model built for low-latency, natural conversation in agentic settings". The voice model handles the conversation while your own agent or a Muse model does the reasoning. It is metered per second while a session is connected, and sessions last up to 60 minutes. The post lists 11 languages (English, French, German, Spanish, Portuguese, Italian, Mandarin, Japanese, Korean, Hindi and Malay) and over 200 voices. It gives a configurable endpointing delay of 200 to 1,000 milliseconds, but no measured response latency. The post gives no model ID and no separate rate for the delegated reasoning tokens. It is available on the Meta Model API.

**What did not change.** Muse Wonder is still `muse-wonder-1.0` at $4.00 input, $0.20 cached input and $20.00 output, and Muse Wonder Full is still "Available by subscription in Muse Code", per Meta's model page. The newest Muse Spark on Meta's developer site is still 1.3. Muse Code plans listed on Meta's model pages run from $5.00 to $200.00 a month.

## Why it matters for builders

- **If you serve EU or UK users, Muse is now in your market.** Meta's EU post says people can connect their email and calendar, and that Meta is "working with local brands and retailers to make their websites easier for Muse to use". If your site or service may be browsed or called by an agent, decide now whether you allow it and how you tell agent traffic apart. Amazon's block in September, covered in [Muse's first month](/news/meta-muse-first-month/), is one precedent.
- **Do not read the EU launch as a business offer.** The EU post names no data location, no legal basis and no business terms. Before anyone connects a work mailbox or calendar, check Meta's terms for that use, and check the training switch, because the post does not say how it starts. Our [Muse explainer](/tools/meta-muse/#muse-and-the-eu) sets out what the EU launch leaves open.
- **Treat Muse Network as a new trust boundary.** A message from a trusted person's Muse is still untrusted input to yours, and [prompt injection](/glossary/prompt-injection/) does not stop at a friendly sender. Review what each connection is allowed to share, because the default only asks before going beyond that setting. Meta's posts mention no developer API, so you cannot build on it yet. The encryption design is as Meta describes it; we have not seen it audited outside Meta.
- **Move Ember 1.0 work to Ember 1.1.** It is cheaper on input and output at every prompt length by Meta's prices, and the gap is widest on long prompts. Pin `muse-ember-1.1` explicitly. Meta does not say whether Ember's weights will be released, so plan for a hosted-only model. If you want it through Google Cloud, Microsoft Foundry or Oracle, check that cloud's own catalogue and region list first.
- **Test Glimmer 1.5 before you swap it in.** Apache 2.0, no gate and a 1M+ context make it a strong candidate for local agents. But the headline benchmark jump is not a reason to switch: run your own evaluation at the effort setting you will use. Check that your serving stack supports 1.5, since the card says native support has not yet reached upstream engines. Meta's memory figures for 24 GiB and 32 GB at long context are its own and assume 4-bit quantisation, so measure memory at the context length you need. See [self-hosting LLMs](/guides/self-hosting-llms-hardware-and-economics/) for the sizing method.
- **Budget media and voice by the clock.** At $0.08 per output second, one 30-second Muse Video 2 clip costs $2.40 before any input video (our arithmetic). At $0.02 per minute, an hour of connected Realtime Voice costs $1.20 before delegated reasoning tokens (our arithmetic). Voice is metered while the session is connected, so close idle sessions. Meta states no provenance marking for Image 2 or Video 2, so if you publish the output, add your own labelling and check your duties under the EU AI Act; see [synthetic media and the AI Act](/guides/synthetic-media-eu-ai-act-transparency/).

## What is not known yet

- **EU detail:** which member states are covered, whether the EEA countries outside the EU or Switzerland are included, where EU data is processed, and whether the training switch starts on or off. Meta's EU post states none of these.
- **Users:** none of the regional posts gives a user or download figure.
- **Prices:** Muse subscription prices are not on the launch posts. The Muse Charm plan after 12 months is not priced, and no exact Charm sale date is published.
- **Models:** whether Ember's weights are open or closed; Muse Image 2 resolutions; the rate for Realtime Voice's delegated reasoning tokens.
- **Muse Network:** any developer access, and the Noise handshake pattern, which Meta's design post does not name.
- **India:** a date for Android.

## Sources

1. Meta, "Meet Muse: Your Personal AI Agent, Now in the EU" (7 December 2026): [https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)
2. Meta, "Introducing Muse in the UK: A Personal AI Agent You Control" (23 November 2026; page also dated 24 November 2026; fetched 2026-12-31): [https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/)
3. Meta, "Muse Is Now Available in India: The World's First Personal AI Agent Built for Everyone" (15 December 2026; page also dated 16 December 2026; fetched 2026-12-31): [https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/)
4. Meta, "Muse Is Now Available in Singapore: The World's First Personal AI Agent Built for Everyone" (27 October 2026): [https://about.fb.com/news/2026/10/muse-is-now-available-in-singapore-the-worlds-first-personal-ai-agent-built-for-everyone/](https://about.fb.com/news/2026/10/muse-is-now-available-in-singapore-the-worlds-first-personal-ai-agent-built-for-everyone/)
5. Meta, "Introducing Muse: The World's First Personal AI Agent Built for Everyone" (8 September 2026; page also dated 18 December 2026; fetched 2026-12-31): [https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
6. Meta, "Meet Muse Charm, the First Device Made Just for Your Muse" (3 December 2026; page also dated 18 December 2026; fetched 2026-12-31): [https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/)
7. Meta, "Muse Network: Connect Your Muses and Get More Done Together" (21 December 2026): [https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/)
8. Meta on muse.ai, "How We Built Muse Network" (21 December 2026; fetched 2026-12-31): [https://muse.ai/blog/how-we-built-muse-network](https://muse.ai/blog/how-we-built-muse-network)
9. Meta developer site, "Start building with Muse Ember, our smallest, most efficient model" (9 November 2026): [https://dev.meta.ai/resources/blog/build-with-muse-ember](https://dev.meta.ai/resources/blog/build-with-muse-ember)
10. Meta developer site, "Build for everyday coding and agent workflows with Muse Ember 1.1" (7 December 2026): [https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1)
11. Meta developer site, "Muse Ember" model page (fetched 2026-12-31): [https://dev.meta.ai/models/muse-ember](https://dev.meta.ai/models/muse-ember)
12. Meta Superintelligence Labs on Hugging Face, "Muse-Glimmer-1.5-30B" model card (December 2026; fetched 2026-12-31): [https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
13. Meta research blog, "Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models" (18 December 2026): [https://research.meta.ai/blog/muse-glimmer-1-5](https://research.meta.ai/blog/muse-glimmer-1-5)
14. Meta on Hugging Face, "Muse-Glimmer-30B" model card (August 2026; fetched 2026-12-31): [https://huggingface.co/meta-models/Muse-Glimmer-30B](https://huggingface.co/meta-models/Muse-Glimmer-30B)
15. Meta on Hugging Face, "meta-models" organisation page, list of repositories (fetched 2026-12-31): [https://huggingface.co/meta-models](https://huggingface.co/meta-models)
16. Meta developer site, "Muse Glimmer" model page (fetched 2026-12-31): [https://dev.meta.ai/models/muse-glimmer](https://dev.meta.ai/models/muse-glimmer)
17. Meta developer site, "Start creating with Muse Image 2 and Muse Video 2" (15 December 2026): [https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2](https://dev.meta.ai/resources/blog/build-with-muse-image-2-and-muse-video-2)
18. Meta developer site, "Muse Image" model page (fetched 2026-12-31): [https://dev.meta.ai/models/muse-image](https://dev.meta.ai/models/muse-image)
19. Meta developer site, "Muse Video" model page (fetched 2026-12-31): [https://dev.meta.ai/models/muse-video](https://dev.meta.ai/models/muse-video)
20. Meta developer site, "Muse Realtime Voice: Give a voice to your agent" (17 December 2026): [https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice)
21. Meta developer site, "Muse Realtime Voice" model page (fetched 2026-12-31): [https://dev.meta.ai/models/muse-realtime-voice](https://dev.meta.ai/models/muse-realtime-voice)
22. Meta developer site, "Muse Wonder" model page (fetched 2026-12-31): [https://dev.meta.ai/models/muse-wonder](https://dev.meta.ai/models/muse-wonder)
23. Meta developer site, home page and model list (fetched 2026-12-31): [https://dev.meta.ai/](https://dev.meta.ai/)

## Further reading

- [Meta Muse, explained in full](/tools/meta-muse/): the architecture, the Sentinel approval design, the controversies and what the EU launch leaves open.
- [Muse's first month](/news/meta-muse-first-month/): the US launch, the Amazon block and the privacy reporting.
- [Meta Muse Spark and Llama](/tools/meta-llama/): the full Meta model line-up and its licences.
- [Muse Wonder and Muse Spark Open](/news/meta-muse-wonder-and-spark-open/): Meta's October top model and its large open-weight release.
- [Muse Spark 1.1 and the Meta Model API](/news/meta-muse-spark-model-api/): how Meta's developer API began.
- [Open-weight models, December 2026](/news/open-weight-models-december-2026/): where Glimmer 1.5 sits among this month's open releases.
- [MCP, A2A and agent frameworks, December 2026](/news/mcp-a2a-agent-frameworks-december-2026/): the open protocols for agent-to-agent traffic.
- [AI agent security, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): incidents and fixes in agents with delegated access.
- [AI rules from January 2027](/news/ai-rules-january-2027/): what changes for teams shipping AI in the new year.
- [GDPR vs EU AI Act](/comparisons/gdpr-vs-eu-ai-act/): which law covers what in a European agent launch.
- [Prompt injection](/glossary/prompt-injection/): why input from another agent is still untrusted.
