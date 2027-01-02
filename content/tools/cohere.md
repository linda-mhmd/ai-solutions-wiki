---
title: "Cohere"
description: "Enterprise-focused model provider, combined with Germany's Aleph Alpha since December 2026, offering Command generation models plus Embed, Rerank, Parse and Transcribe models, with cloud, VPC, on-premises and Apache 2.0 open-weight deployment."
date: 2026-06-29
last_updated: 2026-12-31
lastmod: 2026-12-31
last_verified: 2026-12-31
tags: ["ai", "llm", "rag", "enterprise", "embeddings", "open-weights"]
tool_category: "AI"
related:
  - glossary/foundation-models
  - glossary/rag
  - glossary/llm
  - tools/mistral-ai
  - tools/claude-anthropic
  - comparisons/llm-landscape-2026
  - glossary/sovereign-ai
---

<figure class="bz-figure">
  <img src="/img/dark-cherry/prism-precision.png" alt="A black prism splitting a red laser, representing an enterprise-focused model provider." loading="lazy">
  <figcaption>Cohere positions itself around precise retrieval and generation for regulated enterprises rather than a single flagship chat model.</figcaption>
</figure>

Cohere is a model provider that builds [foundation models](/glossary/foundation-models/) for enterprises that need to keep data inside their own boundaries. Its model families are Command and North models for generation, Embed models for turning text and images into vectors, Rerank models that reorder search results by relevance, Parse for turning documents into structured Markdown, Transcribe for speech recognition, and the multilingual Aya research models. Cohere's positioning centres on search and [retrieval-augmented generation](/glossary/rag/), plus deployment flexibility for companies that cannot send data to a public API.

The company packages these models under North, an enterprise AI platform for workplace productivity, Compass, a search and discovery system, and since 17 December 2026 **North Code**, a coding-agent platform. The underlying models are also available directly through Cohere's API and through major cloud marketplaces.

**Cohere and Aleph Alpha are now one company.** On 23 December 2026 Cohere said its business combination with Germany's Aleph Alpha "has officially completed following all required regulatory approvals", and that the two are "operating globally as one combined company under the Cohere brand", with Canada and Germany as "strategic centers". Cohere first announced the deal on 24 April 2026, together with Schwarz Group's stated plan to lead Cohere's next funding round, the Series E, and a planned sovereign AI service on Schwarz Group's STACKIT cloud. On 29 October 2026 Cohere announced "the initial close of its Series E funding round targeting up to CAD $7 Billion", "led by Schwarz Group"; Cohere's post states no valuation. Not published for the Aleph Alpha deal: its terms, its valuation, which regulators approved it, and what happens to Aleph Alpha's own products such as PhariaAI. If your organisation contracted with Aleph Alpha, your counterparty is now part of Cohere; check which legal entity your contract names.

In 2026 Cohere's licensing stance changed materially. Command A+ (May 2026), North Mini Code (June 2026) and **Transcribe 2** (December 2026) were all released with downloadable weights under a full Apache 2.0 licence. The long-standing summary of Cohere as "private deployment, but not permissively open" no longer holds. It is not uniform either: **North Small Translate** (September 2026) ships open weights under the **non-commercial CC BY-NC 4.0** licence, so check each model.

## Where Cohere sits in the stack

Cohere spans two roles in a typical AI application: it supplies the generation model that writes answers, and it supplies the retrieval models that decide which documents feed those answers.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Application</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">North platform</span>
      <span class="bz-arch-chip">Compass search</span>
      <span class="bz-arch-chip">North Code</span>
      <span class="bz-arch-chip-note">Enterprise workplace agents, search and coding agents</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Generation</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Command A+</span>
      <span class="bz-arch-chip">Command A</span>
      <span class="bz-arch-chip">North Mini Code</span>
      <span class="bz-arch-chip">North Small Translate</span>
      <span class="bz-arch-chip">Command R7B</span>
      <span class="bz-arch-chip-note">Tool use, agents, RAG, agentic coding</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Retrieval</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Embed v5.0-pro / v5.0-fast</span>
      <span class="bz-arch-chip">Rerank v5.0-pro / v5.0-fast</span>
      <span class="bz-arch-chip">Parse 5.1</span>
      <span class="bz-arch-chip">Transcribe 2</span>
      <span class="bz-arch-chip-note">Vectors, relevance scoring, document parsing and speech transcription for RAG</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Deployment</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Cohere API</span>
      <span class="bz-arch-chip">VPC</span>
      <span class="bz-arch-chip">On-premises</span>
      <span class="bz-arch-chip">Bedrock / Azure / SageMaker / OCI</span>
    </div>
  </div>
</div>

## How to access it and how it fits

You can reach Cohere's models four ways: the hosted Cohere API, a private deployment inside your own virtual private cloud (VPC), a fully on-premises install, and cloud marketplaces. Cohere lists availability across Amazon Bedrock, Amazon SageMaker, Microsoft Azure, and Oracle Generative AI Service. In September 2025 the company added Model Vault, a dedicated inference platform that runs Command, Embed, and Rerank inside isolated VPC or on-premises environments.

The models divide by job:

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Embed</span>
    <span class="bz-flow-step-desc">Convert documents into vectors with Embed 5 (Pro to index, Fast to query, in one shared space). It handles text, images, and mixed text-and-image pages with a 128K context window.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Retrieve</span>
    <span class="bz-flow-step-desc">A vector search returns candidate documents for a query.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Rerank</span>
    <span class="bz-flow-step-desc">Rerank v5.0-pro or v5.0-fast reorders candidates by relevance with a 32K context, and can return the most relevant passages inside each document.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Generate</span>
    <span class="bz-flow-step-desc">A Command model reads the top documents and writes a grounded answer with citations.</span>
  </div>
</div>

### The model lineup

**Command A+** (`command-a-plus-05-2026`, announced 20 May 2026) is the flagship and the most consequential release Cohere has made in years. It is the company's first [mixture-of-experts](/glossary/mixture-of-experts/) model, at 218B total parameters with 25B active, handling 128K input tokens and up to 64K generated tokens across 48 languages including every official EU language. Cohere released it under Apache 2.0 and positions it explicitly for sovereign and air-gapped deployment. The licence is stated by Cohere itself, not only by coverage of it: the Command A+ docs page says the model "is available under an Apache 2.0 License on Hugging Face", and the weights sit in the CohereLabs repository there. As always, read the licence file in the repository before you build a deployment that depends on it.

**North Mini Code 1.0** (9 June 2026) is Cohere's first fully open developer-facing model, and the first in a new North model family: a 30B MoE with about 3B active parameters, purpose-built for agentic software engineering, with 256K input and 64K output and Apache 2.0 weights that run on a single H100 in FP8. The production model id reached the Chat V2 API in August 2026.

**Embed 5** (30 September 2026) replaces Embed 4 as Cohere's current embeddings family, in two variants: `embed-v5.0-pro`, "Optimized for the highest retrieval quality", and `embed-v5.0-fast`, "Optimized for low latency and high throughput". The two share one embedding space, so a corpus indexed with one can be queried with the other; Cohere's advice is "We recommend indexing with Pro and querying with Fast." It embeds text, images and mixed text-and-image inputs such as PDF pages in a single vector, covers over 100 languages, has a 128K context window, and returns Matryoshka embeddings at 256, 512, 768, 1024, 1536 or 2048 dimensions as float, int8 or binary. The shared space Cohere describes is between Pro and Fast; the changelog says nothing about compatibility with Embed 4 vectors, so do not mix Embed 4 and Embed 5 vectors in one index without testing. (Contrast Rerank 5 below, where Cohere says upgrading needs no re-indexing.)

**Rerank 5** (21 October 2026) replaces Rerank 4: `rerank-v5.0-pro` for the highest ranking quality on "complex, reasoning-heavy queries", and `rerank-v5.0-fast` for latency and throughput. Cohere claims Rerank 5 Fast "outperforms our previous-generation Rerank 4 Pro model"; that is Cohere's own evaluation. New in this generation: **Context Focus**, off by default, which returns "the most relevant passages within each document, as scored character spans" in a `relevant_spans` list, and calibrated relevance scores that Cohere says are "consistent across queries and domains, so you can set one threshold". It supports over 100 languages, a 32K context window, and JSON, tables and other records as YAML strings. Upgrading needs no re-indexing: "Rerank reads raw text at query time". Both families are on the Cohere API, Microsoft Foundry, Amazon SageMaker and Cohere's single-tenant Model Vault. The changelog entries publish no prices for either.

**North Small Translate 1.0** (`north-small-translate-1-0`, 9 September 2026) is a mixture-of-experts model built only for machine translation, covering **more than 50 languages and locale variants**. It has **218B total and 25B active parameters** and a **16K context window**. It is on the **free tier of the Chat V2 API**, and the weights are on Hugging Face (`CohereLabs/North-Small-Translate-1.0`) in W4A16, FP8 and BF16 formats under **CC BY-NC 4.0, so non-commercial use only**. Cohere's suggested hardware is two H100s (or one B200) for W4A16, four H100s for FP8 and eight H100s for BF16. For commercial translation workloads, use the API or talk to Cohere about a licence; do not assume the Apache 2.0 terms of Command A+ carry over.

**Cohere Parse 5.1** (`parse-v5.1`, 16 December 2026) is the current version of Cohere's document parser, which converts complex documents into structured Markdown for downstream AI pipelines. It is a "drop-in upgrade" to Parse 5.0: a **2.3B-parameter** model with an **8,192-token context** that reads page images and returns Markdown with bounding boxes for visual elements. Cohere says it averages 78.5 across 12 document parsing benchmarks, "more than nine points higher than Parse 5.0", and processes 8.7 pages per second on one H100; those are Cohere's own figures. Language coverage grows from 9 to 80. It costs **$1.00 per 1,000 pages** on the Cohere API, "down from $1.50", and is on Model Vault, Microsoft Foundry and Amazon SageMaker. Upgrading means changing the model parameter; inputs and outputs are unchanged. **Parse 5.0** (`parse-v5.0`, 27 August 2026) is deprecated on **15 February 2027**: requests return a deprecation notice until then, and Parse 5.0 containers for private deployments no longer receive updates. Parse is the ingestion step in front of Embed and Rerank in a Cohere RAG stack.

**Transcribe 2** (`cohere-transcribe-2.0`, 2B parameters) and **Transcribe 2 Nano** (`cohere-transcribe-2.0-nano`, 450M), 7 December 2026, are open-weight speech recognition models under **Apache 2.0**, trained on 14 languages: English, French, German, Italian, Spanish, Portuguese, Greek, Dutch, Polish, Mandarin Chinese, Japanese, Korean, Vietnamese and Arabic. They return word-level timestamps, detect the language automatically and can produce verbatim or cleaned transcripts. Cohere reports a word error rate of 4.39% on the seven public English datasets of the leaderboard and calls Transcribe 2 "the highest-ranked open-weight model on the Hugging Face Open ASR Leaderboard"; that is Cohere's reading of a public leaderboard, so check the leaderboard itself before you repeat the rank. Weights are on Hugging Face (`CohereLabs/cohere-transcribe-2.0`). On the Cohere API access is free and rate-limited, and production use runs in Model Vault. Cohere's sources disagree on OpenRouter: the launch post gives OpenRouter prices of $0.000025 (Transcribe 2) and $0.00000833 (Nano) per second of audio, while the changelog and the models overview, read on 31 December 2026, still say OpenRouter access is "coming soon". Cohere says both models beat Cohere Transcribe Arabic on Arabic audio, and its launch post adds: "For Arabic-language users, this means you no longer need a dedicated model for premium performance." That is Cohere's claim, not a retirement: its models overview, read on 1 January 2027, still lists `cohere-transcribe-arabic-07-2026` as live, with no deprecation date.

**North Code** (17 December 2026) is Cohere's coding-agent platform for enterprises, combining coding agents, optional security review on pull requests and central governance. Cohere says it "is available for enterprise deployments starting today", running "on dedicated Cohere infrastructure today, with your own cloud account and on-premises planned for 2027". No price is published; Cohere asks interested teams to contact sales.

The rest of the Command line covers narrower jobs: **Command A** (`command-a-03-2025`, 256K) for tool use, agents, and RAG; **command-a-reasoning-08-2025** (256K); **command-a-vision-07-2025** (128K); **command-a-translate-08-2025** (8K); and **Command R7B** (128K), a small fast model for RAG and tool use. For speech, Cohere still lists the first-generation **cohere-transcribe-03-2026** (which its models overview calls open-weight; we have not checked its licence) and **cohere-transcribe-arabic-07-2026** as live. Cohere also ships the multilingual **Aya** research models (`c4ai-aya-expanse-32b`, `c4ai-aya-vision-32b`, and the small open `tiny-aya` series). In early September 2026 Cohere Labs added three 3.35B-parameter models to the tiny-aya series on Hugging Face: **`tiny-aya-en-thinker`** and **`tiny-aya-l2-thinker`** (2 September, reasoning variants) and **`tiny-aya-base-32K`** (8 September, a long-context base model). All three are gated behind an access form and licensed **CC BY-NC 4.0**, so they are research models, not commercial building blocks.

Check deprecations before you pin an old id. Cohere deprecated `command-r-03-2024`, `command-r-plus-04-2024`, `command`, `command-light`, and the `command-r` / `command-r-plus` aliases on 15 September 2025, and retired `c4ai-aya-expanse-8b` and `c4ai-aya-vision-8b` on 4 April 2026. `parse-v5.0` is deprecated on 15 February 2027; move to `parse-v5.1`.

## Compared to other model providers

Cohere is narrower than the general-purpose labs but deeper on retrieval. Here is how it lines up.

| | Cohere | [Anthropic](/tools/claude-anthropic/) | [Mistral AI](/tools/mistral-ai/) | [AI21 Labs](/tools/ai21-labs/) |
|---|---|---|---|---|
| **Core focus** | Enterprise RAG and search | Frontier reasoning models | Open-weight and hosted models | Jamba long-context models, now discontinued |
| **Retrieval models** | Embed, Rerank, Parse | None first-party | Embed model | None first-party |
| **Deployment** | API, VPC, on-prem, clouds, Apache 2.0 weights | API and cloud marketplaces | API, cloud, Apache 2.0 weights | API and cloud, existing endpoints only |
| **Best for** | Regulated RAG at scale, sovereign deployment | Complex reasoning tasks | Cost-flexible general use | Nothing new: AI21 stopped selling standalone models in May 2026 |

For a wider view of how these vendors relate, see the [LLM landscape 2026 comparison](/comparisons/llm-landscape-2026/).

## When not to use it

Cohere is a focused choice, not a default. Consider alternatives when:

- **You want the top reasoning benchmarks.** The largest frontier chat models from other labs often lead on public reasoning leaderboards. Cohere optimises for enterprise retrieval and deployment, not headline scores.
- **You need a large consumer ecosystem.** Cohere sells to enterprises. If you want a broad third-party plugin and app ecosystem, other providers offer more.
- **You only need a chatbot.** If you are not doing search or RAG, the Embed and Rerank strengths that differentiate Cohere go unused, and a simpler single-model provider may cost less.
- **You need open weights across the whole catalogue.** This is no longer a blanket objection: Command A+, North Mini Code and Transcribe 2 ship under Apache 2.0. But Embed, Rerank, Parse, and the older Command models remain API and private-deployment only, and North Small Translate and the tiny-aya models are open but non-commercial (CC BY-NC 4.0). Check the specific model you need rather than assuming the whole line is downloadable or commercially usable.

## Further reading

- [What are foundation models?](/glossary/foundation-models/): the model category Cohere builds within.
- [What is RAG?](/glossary/rag/): the retrieval pattern Cohere's Embed and Rerank models serve.
- [What is an LLM?](/glossary/llm/): background on the generation models behind Command.
- [LLM landscape 2026](/comparisons/llm-landscape-2026/): how Cohere compares to other model providers.
- [Cohere Rerank documentation](https://docs.cohere.com/docs/rerank): official details on the reranking model and its use in search.
- [Cohere models overview](https://docs.cohere.com/docs/models): the current list of Command, North, Embed, Rerank, Parse, Transcribe and Aya models, plus the deprecation table.
- [Command A+ announcement](https://cohere.com/blog/command-a-plus): the Apache 2.0 release and its architecture.

## Sources

- [Cohere and Aleph Alpha complete business combination, Cohere blog, 23 December 2026](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination): completion after regulatory approvals, one company under the Cohere brand, Canada and Germany as strategic centres; no terms published.
- [Cohere and Aleph Alpha join forces, Cohere blog, 24 April 2026](https://cohere.com/blog/cohere-alephalpha-join-forces): the original announcement, the Schwarz Group Series E plan and the STACKIT sovereign AI service.
- [Who Gets to Build the Frontier for AI, Cohere blog, 29 October 2026](https://cohere.com/blog/who-gets-to-build-the-frontier-for-ai), read on 1 January 2027: the initial close of the Series E, targeting up to CAD $7 billion, led by Schwarz Group; no valuation stated.
- [Introducing Transcribe 2, Cohere blog, 7 December 2026](https://cohere.com/blog/transcribe-2): 2B and 450M models, Apache 2.0, 14 languages, the 4.39% English WER and the leaderboard claim, OpenRouter per-second prices, and the Arabic comparison (re-read on 1 January 2027).
- [Introducing North Code, Cohere blog, 17 December 2026](https://cohere.com/blog/introducing-north-code): availability for enterprise deployments, dedicated Cohere infrastructure, on-premises planned for 2027.
- [Parse 5.1, Cohere blog, 16 December 2026](https://cohere.com/blog/parse-5-1): the release date, $1.00 per 1,000 pages, 9 to 80 languages and the 78.5 average over 12 benchmarks. The release notes entry below carries no visible date.
- [Cohere release notes](https://docs.cohere.com/changelog) (fetched 31 December 2026): Parse 5.1 (`parse-v5.1`, 2.3B, 8,192 context, 80 languages, $1.00 per 1,000 pages, Parse 5.0 deprecated on 15 February 2027) and Transcribe 2 (7 December 2026: model IDs, Apache 2.0, availability).
- [An Overview of Cohere's Models](https://docs.cohere.com/docs/models), checked 31 December 2026 and again on 1 January 2027: `parse-v5.1` live and `parse-v5.0` deprecated, the Transcribe models and their status (`cohere-transcribe-arabic-07-2026` still live), and the model families.
- [Cohere homepage](https://cohere.com/): product lines, deployment options, and sovereign AI positioning.
- [An Overview of Cohere's Models](https://docs.cohere.com/docs/models): current model names, context lengths, cloud availability, deprecations, and retirements, checked 25 September 2026.
- [Cohere release notes](https://docs.cohere.com/changelog) (fetched 25 October 2026): Rerank 5 (21 October 2026: `rerank-v5.0-pro` and `-fast`, Context Focus, calibrated scores, 32K context, availability) and Embed 5 (30 September 2026: `embed-v5.0-pro` and `-fast`, shared space, multimodal, 128K context, Matryoshka dimensions and output types); North Small Translate (9 September 2026: 218B / 25B active, 16K context, 50+ languages, free-tier Chat V2 API, CC BY-NC 4.0 weights in W4A16/FP8/BF16) and Cohere Parse (27 August 2026: `parse-v5.0`, 2.3B, 8K context).
- [North Small Translate 1.0 on Hugging Face](https://huggingface.co/CohereLabs/North-Small-Translate-1.0): open weights, CC BY-NC 4.0.
- [tiny-aya-en-thinker](https://huggingface.co/CohereLabs/tiny-aya-en-thinker), [tiny-aya-l2-thinker](https://huggingface.co/CohereLabs/tiny-aya-l2-thinker) (2 September 2026) and [tiny-aya-base-32K](https://huggingface.co/CohereLabs/tiny-aya-base-32K) (8 September 2026) on Hugging Face: 3.35B parameters, gated, CC BY-NC 4.0.
- [Introducing Command A+, Cohere blog, 20 May 2026](https://cohere.com/blog/command-a-plus): 218B total / 25B active, 128K context, 48 languages, Apache 2.0.
- [VentureBeat on Command A+](https://venturebeat.com/technology/cohere-cracks-lossless-quantization-and-native-citations-with-first-full-apache-2-0-licensed-open-model-command-a): independent corroboration of the Apache 2.0 licence.
- [North Mini Code 1.0, Cohere docs](https://docs.cohere.com/docs/north-mini-code-1.0): 30B total / 3B active MoE, Apache 2.0.
- [Introducing North Mini Code, Cohere Labs](https://huggingface.co/blog/CohereLabs/introducing-north-mini-code): Cohere's own announcement of its first developer model.
- [Cohere Command models](https://cohere.com/command): Command model capabilities and enterprise focus.
- [Cohere Rerank](https://cohere.com/rerank): Rerank model positioning for enterprise search and retrieval.
