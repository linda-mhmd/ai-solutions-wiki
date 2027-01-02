---
title: "Microsoft Builds Its Own MAI Models to Reduce OpenAI Reliance"
description: "Through 2026 Microsoft shipped its own MAI model family, from Foundry-available speech and image models in April and seven new models led by MAI-Thinking-1 at Build in June to MAI Code 2 in GitHub Copilot at Ignite in November, plus the open-weight Phi-4-reasoning-vision."
date: 2026-06-02
lastmod: 2027-01-01
last_updated: 2027-01-01
categories: [News]
tags: [microsoft, mai, phi, model-release, reasoning, foundry]
related:
  - comparisons/llm-landscape-2026
  - glossary/reasoning-models
  - news/claude-opus-4-8
  - news/microsoft-ignite-2026
  - tools/github-copilot
  - tools/microsoft-phi
---

Through the first half of 2026 Microsoft moved from being primarily a consumer of OpenAI's models to shipping a growing family of its own, called MAI. At Build on 2 June 2026 it unveiled seven new in-house MAI models led by MAI-Thinking-1, its first in-house reasoning model, after opening its first MAI models to developers in April. Microsoft states the models were trained from scratch without distillation from third-party models, which is the strategic point: reducing dependence on OpenAI.

## What happened

The rollout came in stages. On 2 April 2026 Microsoft released its first in-house models into Microsoft Foundry for third-party developers: MAI-Transcribe-1 (multilingual speech-to-text), MAI-Voice-1 (fast expressive text-to-speech with voice cloning), and MAI-Image-2 (its highest-capability text-to-image model), the same models already powering Copilot and Bing. On 4 March 2026 Microsoft Research had released Phi-4-reasoning-vision, a 15-billion-parameter open-weight multimodal reasoning model that extends the small-model Phi line into vision and document understanding.

At Build on 2 June 2026, Microsoft AI unveiled the broader MAI family, led by MAI-Thinking-1 (a mid-weight reasoning model) alongside image, speech, voice, and code models. The consistent message is that these are Microsoft's own models, trained in-house, positioned to run its products and to be offered to developers through Foundry.

**Update, 28 October 2026.** On 27 October Microsoft AI released **MAI-Image-2.7** in preview, "our latest image editing model". It starts with editing only: "We're starting with editing, with text-to-image generation coming soon." Microsoft says it launched at No. 3 on Arena's image-editing leaderboard and No. 2 on Artificial Analysis's, above OpenAI's GPT Image 2.5 Flare there, and that it improves on MAI-Image-2.6 in all 10 use cases and 7 editing actions Artificial Analysis evaluates; these are Microsoft's statements of third-party rankings at launch, which move as models are added. It can be tried on Arena, Artificial Analysis and MAI Playground. Microsoft gives no API price or Foundry availability in the announcement.

**Update, 31 December 2026:** At Ignite on 17 November 2026 Microsoft AI announced what it calls "seven new world-class models": MAI Code 2, MAI Code 2 Flash, MAI Cyber 2 Flash, MAI Image 2.7 (with a Flash variant), MAI Realtime 1, Dragon Copilot Transcribe and Decision 1.1. The same post lists the Maia 200 accelerator, which is hardware. Every benchmark and cost ratio below is Microsoft's own claim, and none has been reproduced independently. Full coverage: [Microsoft Ignite 2026](/news/microsoft-ignite-2026/).

- **MAI Code 2 and MAI Code 2 Flash** are coding models. GitHub's changelog put both in GitHub Copilot on 17 November: MAI Code 2 for Pro, Pro+, Max, Business and Enterprise, and Code 2 Flash for those plans plus Free and Student. GitHub's plan documentation adds that on Free and Student "access to models is available through auto model selection only". GitHub's supported-models page lists Code 2 Flash among the models Auto can choose from, but does not say whether Auto uses it on those two plans. In Microsoft Foundry, Code 2 Flash is in limited-access preview and Code 2 is "coming soon", per Microsoft's Foundry blog of 24 November. Microsoft says MAI Code 2 "gives you 98% of the performance of GPT-6.1 Sol at 40% of the cost" and 96% of Claude Opus 5.5's performance at 5% of the cost. That is an average over DeepSWE 1.1, Terminal Bench 2.1, SWE-Atlas and FrontierCode v1.1. Microsoft ran the first three on MSBench, its internal eval platform, with the GitHub Copilot CLI, and shows MAI Code 2's cost "at its 50% promotional price". By our arithmetic, at full price the same runs would cost about 80% and 10% of the comparison models. Microsoft published no per-token price, context window or model ID. On 18 December GitHub retired the MAI-Code-1.1-Flash cloud model, with MAI Code 2 Flash as the suggested alternative. GitHub says the local MAI-Code-1.1-Flash model stays available to Windows users with an NVIDIA GPU, installed from the GitHub Copilot app or Copilot CLI.
- **MAI Image 2.7** now does text-to-image as well as editing. MAI Image 2.7 and MAI Image 2.7 Flash are in public preview in Foundry, at about $35 and about $10 per 1,000 images. Microsoft reports No. 1 on Artificial Analysis's image-editing ranking as of 16 November, and says it ranks No. 4 for text-to-image.
- **MAI Realtime 1** is Microsoft's first speech-to-speech model. Base usage starts at $0.01 per audio minute. Reasoning is billed separately at $1 per million input tokens and $5 per million output tokens. It is in a Foundry limited-access preview by registration, and "preview customers won't be billed until public preview begins." Microsoft says it is compatible with the OpenAI Realtime API.
- **MAI Cyber 2 Flash** is a security model for MDASH, Microsoft's vulnerability-finding harness; Microsoft says it gives "existing MDASH customers a stronger model at a lower price". Microsoft claims it "beats GPT-6 Astra's quality at less than 2% of the cost per task on the CyberGym-E2E benchmark", with output tokens priced 86% lower than MAI Cyber 1.1 Flash.
- **Microsoft-Decision-1.1** is a model-routing model. It is generally available in Foundry and also offered through OpenRouter and Vercel. Foundry pricing "is per input token, starting at $0.042 per million on Global Standard, with output tokens included." Microsoft says 4,000 customers use it and that it is "50x faster and 79x cheaper than GPT-6.1 Sol". That compares a routing model with a frontier model, so it is not like for like.
- **MAI Licensed Weights** lets an organisation deploy and customise MAI models "in their own Azure environments". Microsoft says it is "coming soon through our Frontier Company engagements". It does not say which models are covered (its customer examples cite customised MAI Code 2 and Code 2 Flash), gives no price, and does not say the weights can be downloaded.
- **Maia 200**, Microsoft's second-generation accelerator, "is now in production running our largest models, achieving 1.7x more tokens per watt." Microsoft does not say what the 1.7x is measured against.

On 3 December 2026 Microsoft AI released **MAI Transcribe 2.5**, at $0.10 per hour of audio, through Microsoft Foundry, OpenRouter, Microsoft Labs and Vercel. Microsoft says it covers 65 languages, accepts up to 10,000 keywords for biasing and cuts word error rate by 23% relative to MAI Transcribe 2 on the 60 languages that model supported; these are Microsoft's own figures. Microsoft AI's 2026 year in review (30 December) adds no price or availability changes.

## Why it matters for builders

For years the Microsoft AI story was Azure plus OpenAI. A full in-house stack, spanning reasoning, image, speech, and code, changes the relationship: Microsoft now has models it controls end to end, which affects pricing, availability, and roadmap independence for anyone building on its platforms. It also adds another serious [reasoning model](/glossary/reasoning-models/) option to evaluate.

The open-weight Phi-4-reasoning-vision matters for a different reason: it is small enough to self-host and run on modest hardware, which suits agentic and document workflows where you want control and low cost rather than a frontier API. If you build on Microsoft Foundry, you now have first-party MAI models alongside OpenAI and Anthropic models in one place; benchmark them against your workload rather than assuming the default. See the [2026 LLM landscape](/comparisons/llm-landscape-2026/) for the wider field.

## Sources

- Microsoft AI, "Building a hill-climbing machine: launching seven new MAI models" (2 June 2026): https://microsoft.ai/news/building-a-hillclimbing-machine-launching-seven-new-mai-models/
- Microsoft AI, "Announcing 3 new world-class MAI models available in Foundry" (2 April 2026): https://microsoft.ai/news/today-were-announcing-3-new-world-class-mai-models-available-in-foundry/
- Microsoft Research, "Phi-4-reasoning-vision and the lessons of training a multimodal reasoning model" (4 March 2026): https://www.microsoft.com/en-us/research/blog/phi-4-reasoning-vision-and-the-lessons-of-training-a-multimodal-reasoning-model/
- Microsoft AI, "MAI-Image-2.7" announcement (27 October 2026): https://microsoft.ai/news/mai-image-2-7-debut/
- Microsoft AI, "Seven new world-class models at scalable price-performance" (17 November 2026): https://microsoft.ai/news/microsoft-ignite-2026/
- Microsoft AI, "MAI Code 2 and Code 2 Flash: Everyday coding at scalable prices" (17 November 2026): https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/
- Microsoft AI, MAI Image 2.7 announcement (17 November 2026): https://microsoft.ai/news/introducing-mai-image-2-7/
- Microsoft AI, MAI Realtime 1 announcement (17 November 2026): https://microsoft.ai/news/introducing-mai-realtime-1/
- Microsoft AI, MAI Licensed Weights announcement (17 November 2026): https://microsoft.ai/news/introducing-mai-licensed-weights/
- Microsoft Foundry Blog, what's new in Microsoft Foundry at Ignite 2026 (24 November 2026): https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/
- GitHub Changelog, "MAI Code 2 and MAI Code 2 Flash in GitHub Copilot" (17 November 2026): https://blog.github.com/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/
- GitHub Changelog, "GitHub Copilot models deprecated on December 18, 2026" (18 December 2026): https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/
- Microsoft AI, MAI 2026 year in review (30 December 2026): https://microsoft.ai/news/mai-2026-year-in-review/
- Microsoft AI, "MAI Transcribe 2.5: The new frontier of speech recognition" (3 December 2026): https://microsoft.ai/news/mai-transcribe-2-5
- GitHub Changelog, "Upcoming deprecation of MAI-Code-1.1-Flash in December" (17 November 2026), on the cloud and local models: https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/
- GitHub Docs, "Plans for GitHub Copilot" (Free and Student: Auto model selection only), checked 1 January 2027: https://docs.github.com/en/copilot/get-started/plans
- GitHub Docs, "Supported AI models in GitHub Copilot" (models for Auto model selection), checked 1 January 2027: https://docs.github.com/en/copilot/reference/ai-models/supported-models

## Further reading

- [The 2026 LLM landscape](/comparisons/llm-landscape-2026/): where MAI sits among the frontier and open models.
- [What are reasoning models?](/glossary/reasoning-models/): the class MAI-Thinking-1 belongs to.
- [Claude Opus 4.8](/news/claude-opus-4-8/): one of the third-party models still offered alongside MAI in Foundry.
- [Microsoft Ignite 2026](/news/microsoft-ignite-2026/): the November launch of MAI Code 2 and the other Ignite models.
- [Microsoft Phi](/tools/microsoft-phi/): Microsoft's open-weight small models, with a table of every MAI release.
- [GitHub Copilot](/tools/github-copilot/): where MAI Code 2 and Code 2 Flash sit in the model picker.
