---
title: "Perplexity - AI Search Engine"
description: "Perplexity is an AI-powered answer engine that combines real-time web search with LLM synthesis. It cites its sources inline, making it the alternative to Google Search for technical research and competitive intelligence."
date: 2026-06-22
tags: ["perplexity", "ai-search", "llm", "research", "web-search", "rag", "citation"]
tool_category: "AI"
related:
  - glossary/rag
  - glossary/llm
  - comparisons/llm-landscape-2026
  - tools/openai-api
  - tools/claude-anthropic
last_updated: 2026-12-31
lastmod: 2026-12-31
last_verified: 2026-09-26
---

<figure class="bz-figure">
  <img src="/img/shaping-ai/eye-neural-network-notext.png" alt="Extreme close-up of a human eye with a red neural network web visible in the iris: AI perception scanning the web in real time." loading="lazy">
  <figcaption>Perplexity does not retrieve pages. It reads the web and tells you what it found.</figcaption>
</figure>

Perplexity is an answer engine that queries the live web, retrieves the most relevant sources, and synthesizes a cited response using a large language model. It is not a chatbot you prime with a system prompt. It is a research tool: fast, sourced, and designed for questions that need current information rather than pre-trained knowledge. For technical teams, it replaces the workflow of "Google it, open five tabs, skim, summarize mentally."

Official site: https://www.perplexity.ai  
API documentation: https://docs.perplexity.ai  
Pricing: https://www.perplexity.ai/pro

---

## How it works

Perplexity is a RAG (retrieval-augmented generation) system built on top of live web search. When you submit a query, Perplexity runs a web search, retrieves the top-k most relevant pages, and feeds those pages into an LLM alongside your question. The model synthesizes a response and marks every factual claim with a numbered citation linking to its source.

This page used to say the free tier answers with Perplexity's own Sonar model; we could not confirm that on a Perplexity page on 31 December 2026, so treat it as unverified. Pro subscribers can also pick third-party frontier models per query. This page has not re-verified the consumer app's exact model picker, and the old Sonar Small / Large / Huge names it used to list are no longer current. Perplexity's product changelog does name some additions: OpenAI's GPT-6.3 Astra in Search and Computer (16 December 2026), and Gemini Helium in Search and Computer plus research with "the open-weight Hydra 1 Flash" (22 December 2026). The developer API's Agent API does publish its catalog. As of 25 September 2026 it included **GPT-6 Sol and GPT-6 Luna, Claude Opus 5.5, Grok 4.7 and Gemini 3.8 Flash**, all added in September, alongside GPT-5.6, Claude Sonnet 5 and Fable 5.1. In December 2026 it added Perplexity's own **Hydra 1 Flash** (16 December), Gemini Helium (18 December) and Claude Opus 5.6 and Sonnet 5.6 (21 December), among others (see [OpenAI API](/tools/openai-api/) and [Claude Anthropic](/tools/claude-anthropic/) for the full current lineups).

This pipeline is distinct from a standard LLM chat session. The model's knowledge cutoff is irrelevant: every response draws on pages retrieved seconds before the answer is written. That makes Perplexity reliable for current pricing, recent product launches, live API documentation, and breaking technical news.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Query</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">User question (natural language)</span>
      <span class="bz-arch-chip-note">Plain question or pasted text. No prompt engineering required.</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Search</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Real-time web crawl</span>
      <span class="bz-arch-chip">Perplexity index</span>
      <span class="bz-arch-chip-note">Focus modes narrow the index: Web, Academic, YouTube, Reddit, Wolfram Alpha.</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Retrieval</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Top-k relevant pages</span>
      <span class="bz-arch-chip">Citation tracking</span>
      <span class="bz-arch-chip-note">Each retrieved page is numbered and linked in the final response.</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Synthesis</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Sonar</span>
      <span class="bz-arch-chip">Hydra 1 Flash</span>
      <span class="bz-arch-chip">GPT-6 Sol / Luna</span>
      <span class="bz-arch-chip">Claude Opus 5.5</span>
      <span class="bz-arch-chip">Grok 4.7</span>
      <span class="bz-arch-chip">Gemini 3.8 Flash</span>
      <span class="bz-arch-chip-note">Pro users select the synthesis model per query; API users pick a model or an effort level in the Agent API.</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Response</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Cited answer</span>
      <span class="bz-arch-chip">Follow-up questions</span>
      <span class="bz-arch-chip">Related searches</span>
      <span class="bz-arch-chip-note">Sources are clickable. Answers can be exported or shared as a permalink.</span>
    </div>
  </div>
</div>

---

## Research workflow

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Enter question</span>
    <span class="bz-flow-step-desc">Type a natural-language question. Use Pro Search for broader research with more sources retrieved.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Sources retrieved</span>
    <span class="bz-flow-step-desc">Perplexity searches the web and selects the most relevant pages, displayed as numbered references.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Answer synthesized</span>
    <span class="bz-flow-step-desc">The LLM writes a response with inline citation numbers. Each claim maps to a specific source.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Verify sources</span>
    <span class="bz-flow-step-desc">Click any citation to open the original page. Confirm the claim before using it in a deliverable.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 5</span>
    <span class="bz-flow-step-name">Ask follow-up</span>
    <span class="bz-flow-step-desc">Perplexity maintains thread context. Drill into a sub-topic without repeating the original question.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 6</span>
    <span class="bz-flow-step-name">Export or share</span>
    <span class="bz-flow-step-desc">Copy the thread as markdown, share a permalink, or save it to a Space for team access.</span>
  </div>
</div>

---

## Key features

**Inline citations**: Every factual claim in the response carries a numbered superscript. Click it to open the exact source page. This is the single most important difference from ChatGPT or Claude without web search. You can verify the claim in under five seconds.

**Pro Search mode**: Runs a deeper research pass. More sources retrieved, longer synthesis, more thorough cross-referencing. Use it for competitive intelligence, market sizing, or any question where the standard pass feels thin.

**Focus modes**: Narrow the search index before retrieval. Options include Web (default), Academic (peer-reviewed sources), YouTube (video transcripts), Reddit (community discussion), and Wolfram Alpha (mathematical computation). Academic mode is practical for literature reviews. Reddit mode surfaces practitioner opinions that do not appear in documentation.

**Spaces**: Shared research collections for teams. A Space is a persistent thread environment with its own system prompt, shared history, and access controls. Use it to run ongoing competitive monitoring or to build a shared research base for a client engagement.

**File upload**: Upload a PDF and ask questions against it. Perplexity combines document retrieval with web search in the same response. Useful for cross-referencing a vendor whitepaper against current market conditions.

**API (Agent API, formerly Sonar, and the Orchestrator API)**: Perplexity exposes live web search to developers through an OpenAI-compatible REST API and returns cited responses in JSON. Support for the Sonar Chat Completions API ended on 27 September 2026, and the Agent API replaces it. Since November 2026 the Orchestrator API also serves other vendors' models through one Perplexity key. Covered in detail below.

---

## Perplexity API

> **Sonar Chat Completions support ended on 27 September 2026.** That is the wording of Perplexity's migration guide, read on 31 December 2026. The same guide says "Synchronous and streaming requests keep working: they are being reformulated as Agent API requests, rolling out gradually by model", and "Asynchronous Sonar requests are not reformulated and are no longer supported"; move those to background mode. Perplexity gives no end date for the reformulation. Until 27 September this box carried the deadline as a future date. The Sonar example further down is kept for reference only. Start new work on the Agent API.

**Agent API (current).** The endpoint is `POST https://api.perplexity.ai/v1/agent`, with `POST /v1/responses` accepted as an alias for OpenAI SDK compatibility. It follows the Open Responses format: you send an `input` and get back a typed `output` array, with a `message` item for the answer and a `search_results` item for the sources, instead of `messages` and `choices`. You either name a model from any supported provider (OpenAI, Anthropic, Google, xAI, Z.AI, Moonshot AI, NVIDIA, or Perplexity's own models) or set an **effort level**. Perplexity renamed `preset` to `effort` in October 2026, "a naming change only"; `preset` is still accepted as a deprecated alias. The effort levels are `fast`, `low`, `medium`, `high`, `xhigh` and, since November 2026, `ultra`; the old `wide-research` alias now selects `xhigh`. The Agent API does not accept Sonar model IDs: Perplexity's migration guide (where the old Sonar models URL now redirects) says a request with `"model": "sonar"` returns a 400 error, and to use an effort level or `"model": "perplexity/sonar"` with the `web_search` tool instead. Built-in tools include web search, URL fetching, a code sandbox, MCP servers and finance and people search. September 2026 added GPT-6 Sol and Luna, Claude Opus 5.5, Grok 4.7 and Gemini 3.8 Flash to the catalog, plus a cheaper Fast Search mode at $1.00 per 1,000 `web_search` calls. In September Perplexity announced it would retire `openai/gpt-5.4`, `gpt-5.4-mini`, `gpt-5.4-nano`, `gpt-5.2`, `gpt-5.1`, `gpt-5` and `gpt-5-mini` on 24 October 2026, and this page repeated that date. Perplexity's changelog now carries a correction: "This retirement did not occur. As of December 2, 2026, the seven model IDs are still available on the Agent API and the Orchestrator API." Separately, Perplexity's changelog says OpenAI shut down `gpt-5`, `gpt-5-mini` and `gpt-5-nano` on 11 December 2026 and tells users to move off those IDs, so check any fallback chain that still names them.

**Hydra 1 Flash, Perplexity's own open-weight model.** Since 16 December 2026 the Agent API and the Orchestrator API serve `perplexity/hydra-1-flash` at $0.15 input, $0.03 cached input and $0.50 output per million tokens, with a 1,048,576-token context. Perplexity's changelog first gave its maximum output as 32,768 tokens, then corrected it: "The maximum output of `perplexity/hydra-1-flash` is 128,000 tokens on the Agent API and the Orchestrator API, not 32,768." The weights are on Hugging Face (`perplexity-ai/hydra-1-flash`) under the **MIT licence**, ungated. The model card describes a mixture-of-experts model with "321B total parameters" and "8 of 288 experts active per token", post-trained with reinforcement learning and LoRA from Z.ai's `zai-org/GLM-5.3-Flash`. Not published: the active parameter count, and on the model card a context window or an absolute release date. Its benchmark claims are Perplexity's own (WANDR) plus Vals AI leaderboard placements; we have not checked those on Vals AI. Later in December the `medium` effort level switched to Hydra 1 Flash, as version `medium@2026-12-17.0` (the changelog entry gives no day); on 22 December Perplexity switched `medium` back to `medium@2026-11-11.0`, which uses `openai/gpt-6-luna`. The Hydra configuration stays available if you pin `medium@2026-12-17.0`.

```python
from perplexity import Perplexity

client = Perplexity()  # reads PERPLEXITY_API_KEY

response = client.responses.create(
    effort="low",  # everyday research with inline citations
    input="What replaced the OpenAI Assistants API after its 26 August 2026 shutdown?",
)

print(response.output_text)
```

The `effort` parameter needs Perplexity's Python SDK 0.46.0 or TypeScript SDK 0.41.0 or later; older SDKs send `preset`. An effort level called by name is not version-pinned. Perplexity updates the underlying model and configuration as its evals improve, as the December `medium` switch shows, so if you need reproducible behaviour, pin a version such as `medium@2026-11-11.0` or copy its current values into the request as a frozen configuration.

**Orchestrator API.** In November 2026 Perplexity took the Orchestrator API out of private preview (the changelog gives no day). It "serves Anthropic, OpenAI, Google, xAI, and open-weight models through one Perplexity API key and one credit balance", accepts the OpenAI Chat Completions, OpenAI Responses and Anthropic Messages formats, and is stateless, so you send the full conversation each time. Set `model` to `perplexity/auto` and a decision model picks the model per request. Some models need a higher usage tier, and usage is billed per token at each model's rate with no per-request fee. Since 14 December 2026 it also generates images and video.

**Other new APIs, October to November 2026.** The **Decisions API** (October) answers yes-or-no, choice and score questions about text, JSON or images with probabilities instead of generated text, using Perplexity's Decider models; in November `pplx-decider-v1.3` (27B) and `pplx-decider-flash-v1.3` (4B) cost $0.02 and $0.01 per million input tokens, with free output. The **Context API** (November) returns the content of pages you already have URLs for, at $1.00 per 1,000 fetched URLs. The **Monitor API** (November) checks the web on a schedule, at $0.001 per successful Search run. **Time Machine** (November) adds `snapshot_as_of` to the Search API and the Context API, so results come from Perplexity's saved copy of a page at a past time, up to 365 days back.

**Sonar Chat Completions (legacy; support ended 27 September 2026).** The original API gave access to the Sonar model family with live web search built in, in the OpenAI chat completions format.

**Base URL**: `https://api.perplexity.ai`

**Sonar models, and their Agent API replacements**:

| Model | Context | Best for | Migration guide maps it to |
|---|---|---|---|
| `sonar` | 127k tokens | Standard web-grounded Q&A | `fast` |
| `sonar-pro` | 200k tokens | Deeper research, more sources | `fast` |
| `sonar-reasoning-pro` | 200k tokens | Complex multi-step research tasks | `low` |
| `sonar-deep-research` | not published | Exhaustive multi-source research reports | `high` |

Perplexity no longer publishes a separate Sonar model list: the old Sonar models URL redirects to the migration guide, which, read on 1 January 2027, maps only these four models to effort levels and does not mention `sonar-reasoning`. Context figures are from this page's June 2026 version and have not been re-checked.

**Python example**:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["PERPLEXITY_API_KEY"],
    base_url="https://api.perplexity.ai",
)

response = client.chat.completions.create(
    model="sonar-pro",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a technical research assistant. "
                "Return concise answers with all sources cited."
            ),
        },
        {
            "role": "user",
            "content": (
                "What is the current pricing for Amazon Bedrock Claude Sonnet "
                "in eu-west-1 as of June 2026?"
            ),
        },
    ],
)

answer = response.choices[0].message.content
citations = response.citations  # list of URLs used in the response

print(answer)
print("\nSources:")
for i, url in enumerate(citations, start=1):
    print(f"  [{i}] {url}")
```

The `response.citations` field returns the list of URLs that the model used to construct the answer. Store these alongside any extracted facts if you are building a research pipeline that requires audit trails.

**Cost**: Sonar was priced per token plus a per-request fee that depends on search context size. As of 26 September 2026: `sonar` costs $1 input / $1 output per million tokens plus $5 / $8 / $12 per 1,000 requests (low / medium / high context); `sonar-pro` costs $3 / $15 per million tokens plus $6 / $10 / $14 per 1,000 requests; `sonar-reasoning-pro` costs $2 / $8 per million tokens with the same request fees as Pro; `sonar-deep-research` costs $2 / $8 plus $2 per million citation tokens, $5 per 1,000 searches and $3 per million reasoning tokens. Sonar Chat Completions support ended on 27 September 2026, and these Sonar prices have not been re-checked since 26 September; the migration guide does not say how reformulated Sonar requests are billed. The Agent API instead bills model tokens at the per-model rates on its models page, plus a per-call fee for tools such as `web_search`. Check the official pricing page for current rates: https://docs.perplexity.ai/docs/getting-started/pricing

---

## Comparison

| | Perplexity | Google Search | ChatGPT Browse | Claude (web search) | You.com |
|---|---|---|---|---|---|
| **Real-time web** | Yes | Yes | Yes | Yes | Yes |
| **Inline citations** | Yes, every claim | No | Partial | Partial | Yes |
| **API access** | Yes (Agent API and Orchestrator API; Sonar support ended 27 Sep 2026) | Custom Search JSON API closed to new customers; Google's discontinuation date is 1 Jan 2027 | No | No (via API only) | Yes |
| **File upload** | Yes (Pro) | No | Yes (Plus) | Yes | Yes |
| **Focus modes** | Yes (Academic, Reddit, YouTube, Wolfram) | Limited filters | No | No | Yes |
| **Spaces (team)** | Yes | No | No | No | No |
| **Free tier** | Yes (limited queries) | Yes | Yes (search included on free plan) | Yes | Yes |
| **Pro cost/month** | $17 (annual billing) | N/A | ~$20 | ~$20 | ~$15 |

---

## When to use Perplexity

**Technical research**: Ask "What replaced the OpenAI Assistants API after it shut down on 26 August 2026?" and get a sourced answer in fifteen seconds. No tab-opening required.

**Competitive intelligence**: "What are the key differences between Snowflake Cortex and Amazon Bedrock Knowledge Bases?" returns a comparison synthesized from current vendor documentation, analyst posts, and community discussion.

**Documentation lookup**: Use it for current pricing, quota limits, and feature availability. Official docs change frequently. Perplexity retrieves the live page, not a cached version from training data.

**Replacing long-form Google sessions**: When a question requires synthesizing five or more sources, Perplexity does the synthesis. Use this for market sizing, vendor shortlisting, or technology selection research.

**Academic focus mode**: Surface peer-reviewed papers on a topic without using Google Scholar directly. Useful as a starting point before going deeper into a literature review.

---

## When not to use Perplexity

**When you need to verify every claim independently**: Perplexity is a synthesis tool. It can misread or misrepresent sources. For high-stakes decisions, open the citations and read the originals yourself. Do not treat the synthesized answer as a primary source.

**When you need deep analysis, not synthesis**: Perplexity is fast and broad. For nuanced interpretation of a complex topic (for example, a detailed code review or architectural trade-off analysis), a long-context LLM with your own curated context will outperform it.

**When API cost matters for non-search tasks**: Perplexity's Agent API is built around web search, which adds latency and cost compared to a standard LLM completion. Every Agent API effort level includes the `web_search` tool, and the `fast` level is told to call it before answering. Each `web_search` call costs $0.0025, or $0.001 with Fast Search, on top of model tokens (Perplexity's effort and pricing pages, read on 1 January 2027). If your task does not require live web data (classification, summarization of a document you already have, code generation), call a model provider's API directly, or use Perplexity's Orchestrator API, which Perplexity describes as "direct model access with your own prompts and tools". The web search overhead is unnecessary.

**When you need reproducible outputs**: Web search results change. The same query submitted twice may produce a different answer if the top-k retrieved pages differ. For deterministic pipelines, use a static knowledge base.

**When source quality needs strict control**: Perplexity retrieves from the open web. The Academic focus mode narrows this, but the default mode may cite blog posts, forums, or vendor marketing. For regulated industries (healthcare, finance, legal), validate every source before relying on the output.

---

## Further reading

- [Perplexity API documentation](https://docs.perplexity.ai): Official reference for the Agent API, Search API, Orchestrator API, Context API, Decisions API, Embeddings API and Monitor API. The old Router API pages now redirect to the Orchestrator API, and the legacy Sonar documentation to the migration guide.
- [Perplexity API pricing](https://docs.perplexity.ai/docs/getting-started/pricing): Current model, request and tool rates.
- [Sonar models](https://docs.perplexity.ai/docs/sonar/models): on 31 December 2026 this URL redirects to the migration guide, which shows how sonar, sonar-pro, sonar-reasoning-pro and sonar-deep-research map to Agent API effort levels and notes that support ended on 27 September 2026.
- [Perplexity Spaces documentation](https://www.perplexity.ai/hub/faq/what-are-spaces): How to create shared research collections and configure custom system prompts for team use.
- [What is RAG?](/glossary/rag/): Explains retrieval-augmented generation, the architecture that underlies Perplexity's answer pipeline.
- [What is an LLM?](/glossary/llm/): Background on large language models, which Perplexity uses for synthesis.
- [LLM Landscape 2026](/comparisons/llm-landscape-2026/): Model comparison covering the Sonar family alongside GPT-5.6, Claude, and Gemini.
- [Perplexity research hub](https://www.perplexity.ai/hub): Blog posts and product announcements from the Perplexity team.

## Sources

1. Perplexity, "Migrate from Sonar to the Agent API" ("Sonar Chat Completions support ended on September 27, 2026"; synchronous and streaming requests reformulated, asynchronous requests no longer supported; the mapping of `sonar` and `sonar-pro` to `fast`, `sonar-reasoning-pro` to `low` and `sonar-deep-research` to `high`), fetched 31 December 2026 and again on 1 January 2027: [https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview](https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview)
2. Perplexity, Agent API quickstart (`/v1/agent` endpoint, `/v1/responses` alias): [https://docs.perplexity.ai/docs/agent-api/quickstart](https://docs.perplexity.ai/docs/agent-api/quickstart)
3. Perplexity, Agent API models: [https://docs.perplexity.ai/docs/agent-api/models](https://docs.perplexity.ai/docs/agent-api/models)
4. Perplexity, Effort levels, formerly Presets (effort level names, version pinning, frozen configurations; the old presets URL redirects here as of 31 December 2026; read again on 1 January 2027: every level includes `web_search`, and the `fast` system prompt requires a search before answering): [https://docs.perplexity.ai/docs/agent-api/effort](https://docs.perplexity.ai/docs/agent-api/effort)
5. Perplexity, API changelog, fetched 31 December 2026 (September 2026: GPT-6 Sol/Luna, Claude Opus 5.5, Grok 4.7, Gemini 3.8 Flash, Fast Search, and the announced 24 October 2026 OpenAI model retirements with the later correction that they "did not occur"; October 2026: `preset` renamed to `effort`, the Decisions API; November 2026: Orchestrator API out of private preview, the Context API, the Monitor API, Time Machine, the `ultra` effort level; December 2026: Hydra 1 Flash on 16 December with the 128,000-token output correction, the `medium` switch to `medium@2026-12-17.0` (no day given) and its reversal on 22 December, Gemini Helium, Claude Opus 5.6 and Sonnet 5.6, the OpenAI GPT-5 shutdown on 11 December): [https://docs.perplexity.ai/docs/resources/changelog](https://docs.perplexity.ai/docs/resources/changelog)
6. Perplexity, Sonar models (on 31 December 2026 this URL redirects to the migration guide in source 1, which says the Agent API rejects `"model": "sonar"` and to use `perplexity/sonar` or an effort level), fetched 31 December 2026: [https://docs.perplexity.ai/docs/sonar/models](https://docs.perplexity.ai/docs/sonar/models)
7. OpenAI, Deprecations (Assistants API shut down 26 August 2026): [https://developers.openai.com/api/docs/deprecations](https://developers.openai.com/api/docs/deprecations)
8. Google for Developers, Custom Search JSON API overview (closed to new customers; discontinued 1 January 2027): [https://developers.google.com/custom-search/v1/overview](https://developers.google.com/custom-search/v1/overview)
9. Perplexity, perplexity-ai/hydra-1-flash model card on Hugging Face (MIT licence, 321B total parameters, 8 of 288 experts active, post-trained from GLM-5.3-Flash), fetched 31 December 2026: [https://huggingface.co/perplexity-ai/hydra-1-flash](https://huggingface.co/perplexity-ai/hydra-1-flash)
10. Perplexity, product changelog (16 December 2026: GPT-6.3 Astra in Search and Computer; 22 December 2026: Gemini Helium and the open-weight Hydra 1 Flash), fetched 31 December 2026: [https://www.perplexity.ai/changelog](https://www.perplexity.ai/changelog)
11. Perplexity, Pricing (Agent API billed per token plus tool fees; `web_search` $0.0025 per invocation, $0.001 with Fast Search), fetched 1 January 2027: [https://docs.perplexity.ai/docs/getting-started/pricing](https://docs.perplexity.ai/docs/getting-started/pricing)
12. Perplexity, API documentation home (Agent API, Search API, Orchestrator API, Context API, Decisions API, Embeddings API, Monitor API), fetched 1 January 2027: [https://docs.perplexity.ai](https://docs.perplexity.ai)
13. Perplexity, Orchestrator API quickstart ("Use the Orchestrator API for direct model access with your own prompts and tools"; on 1 January 2027 the old Router quickstart and models URLs, /docs/router/quickstart and /docs/router/models, 308-redirect to the Orchestrator pages), fetched 1 January 2027: [https://docs.perplexity.ai/docs/orchestrator/quickstart](https://docs.perplexity.ai/docs/orchestrator/quickstart)
