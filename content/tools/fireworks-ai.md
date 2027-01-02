---
title: "Fireworks AI"
description: "Fireworks AI is a low-latency inference and fine-tuning platform that serves open-weight and custom models through an OpenAI-compatible API."
date: 2026-06-29
tags: ["inference", "open-models", "fine-tuning", "api"]
tool_category: "AI"
related:
  - glossary/inference
  - glossary/fine-tuning
  - tools/together-ai
  - tools/groq
  - tools/amazon-bedrock
  - comparisons/llm-landscape-2026
last_updated: 2026-12-31
lastmod: 2026-12-31
last_verified: 2026-09-25
---

<figure class="bz-figure">
  <img src="/img/dark-cherry/cable-sparks.png" alt="An industrial cable throwing red sparks at a junction, representing fast model-serving APIs." loading="lazy">
  <figcaption>Fireworks AI sits at the junction between your application and open-weight models, carrying token traffic at low latency.</figcaption>
</figure>

Fireworks AI is an inference and fine-tuning platform for generative AI models. It runs open-weight and custom models on optimised infrastructure and exposes them through an API, so you call a hosted endpoint instead of buying GPUs and building a serving stack. The company was founded by engineers from Meta's PyTorch team, and it targets teams that want open-model economics without operating their own model servers.

The problem it solves is the gap between a model's weights and a production endpoint. Downloading an open-weight model is free, but serving it at low latency, scaling it under load, and keeping it warm is hard engineering work. Fireworks handles that serving layer. It hosts a large library of open models across text, vision, audio, and image generation (in September 2026 including DeepSeek, GLM and Kimi models), and since 23 September 2026 also its own model, **Ember-1**, which Fireworks says matches Kimi K3's quality with 40% fewer tokens (a vendor claim), and lets you [fine-tune](/glossary/fine-tuning/) them and deploy the result on the same platform.

## Where it sits in the stack

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Your application</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Chat feature</span>
      <span class="bz-arch-chip">Agent</span>
      <span class="bz-arch-chip">RAG pipeline</span>
      <span class="bz-arch-chip-note">Sends prompts, receives completions</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">API layer</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">OpenAI-compatible endpoint</span>
      <span class="bz-arch-chip">Function calling</span>
      <span class="bz-arch-chip-note">Swap base URL and key to switch providers</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Fireworks serving</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Serverless</span>
      <span class="bz-arch-chip">On-demand deployments</span>
      <span class="bz-arch-chip">Reserved capacity</span>
      <span class="bz-arch-chip-note">FireAttention inference engine, multi-LoRA</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Models</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Open-weight LLMs</span>
      <span class="bz-arch-chip">Vision and audio</span>
      <span class="bz-arch-chip">Your fine-tuned checkpoints</span>
    </div>
  </div>
</div>

## How to access it

Fireworks AI is an API service, so there is no local install. You create an account, generate an API key, and call an HTTP endpoint. The chat completions API is compatible with the OpenAI format, which means most existing OpenAI client code works after you change the base URL and key. Fireworks also accepts the Anthropic Messages format: the Anthropic SDK works with `base_url="https://api.fireworks.ai/inference"`. The examples below use GLM-5.3-Flash, the model Fireworks' own quickstart uses in September 2026; browse the model library for current IDs, since the catalogue turns over quickly.

You choose a model by its identifier and send a request. Fireworks handles the [inference](/glossary/inference/) behind the endpoint.

```bash
curl https://api.fireworks.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer $FIREWORKS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "accounts/fireworks/models/glm-5p3-flash",
    "messages": [
      {"role": "user", "content": "Summarise this support ticket in one line."}
    ]
  }'
```

Because the API follows the OpenAI schema, you can point the official OpenAI Python client at Fireworks by overriding the base URL:

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.fireworks.ai/inference/v1",
    api_key="YOUR_FIREWORKS_API_KEY",
)

response = client.chat.completions.create(
    model="accounts/fireworks/models/glm-5p3-flash",
    messages=[{"role": "user", "content": "Draft a release note for a caching fix."}],
)
print(response.choices[0].message.content)
```

### Typical use: fine-tune, then serve

A common workflow is to start on a serverless base model, then fine-tune it once you have production data and want better quality or lower cost. Fireworks supports LoRA (Low-Rank Adaptation), a technique that adapts a model without retraining all of its weights, and on 31 August 2026 it made its **Training API** generally available for post-training open models, including reinforcement-learning loops (Fireworks cites Harvey post-training Kimi K3 with asynchronous RL). Fine-tuned models deploy onto the same serving setup as the base models, and the platform lets you keep multiple fine-tuned versions available so you can compare and swap them.

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Prototype</span>
    <span class="bz-flow-step-desc">Call a serverless open model with pay-per-token pricing.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Fine-tune</span>
    <span class="bz-flow-step-desc">Train a LoRA adapter on your task data.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Deploy</span>
    <span class="bz-flow-step-desc">Serve the fine-tuned checkpoint through the same API.</span>
  </div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Scale</span>
    <span class="bz-flow-step-desc">Move to on-demand or reserved capacity for steady load.</span>
  </div>
</div>

## How it compares

Fireworks competes with other open-model inference providers and with hyperscaler managed-model APIs. The differences come down to model breadth, custom fine-tuning, and how much you manage yourself.

| | Fireworks AI | [Together AI](/tools/together-ai/) | [Groq](/tools/groq/) | [Amazon Bedrock](/tools/amazon-bedrock/) |
|---|---|---|---|---|
| **What it is** | Open-model inference and fine-tuning | Open-model inference and fine-tuning | Low-latency inference on custom hardware | Managed model API on AWS |
| **Model range** | Broad open-weight library | Broad open-weight library | Selected open models | Multiple vendors plus open models |
| **Custom fine-tuning** | LoRA fine-tuning and serving | Fine-tuning offered | Not the focus | Via SageMaker and providers |
| **API style** | OpenAI-compatible | OpenAI-compatible | OpenAI-compatible | AWS SDK and API |
| **Best for** | Fast serving of open and tuned models | Open-model serving with training | Latency-critical inference | Teams standardised on AWS |

Together AI and Fireworks occupy a similar niche: both serve a wide range of open-weight models and both offer fine-tuning through an OpenAI-compatible API. Groq focuses more narrowly on very low latency using its own inference hardware. Bedrock suits teams that want models inside the AWS ecosystem with AWS billing and access controls.

## Security incidents: August to October 2026

Fireworks' [security bulletins page](https://fireworks.ai/security-bulletins) (fireworks.ai/security/bulletins redirects there), fetched 31 December 2026, carries three entries: 10 October, 9 November and 17 November 2026. The first entry is dated 10 October on the page; its own timeline says it was published on 9 October at 10pm PDT. The 17 November update says the activity was two separate incidents:

- **First incident (3 August to 7 October 2026).** "Using stolen Fireworks credentials and a vulnerability in one of our services", an unauthorized party misused the platform, and "for a small number of customers, they accessed secrets, model files, and datasets." Fireworks says Palo Alto Networks Unit 42 has completed its forensic investigation and that the incident is contained and remediated.
- **Second incident (23 to 30 October 2026).** "An unauthorized party gained access to Fireworks development machines hosted on a third-party cloud provider that had experienced a security incident and used that access to reach part of our production systems." The party "accessed account and billing information for all accounts created before Oct 30th", and for a small number of customers datasets, models and/or secrets. Fireworks says billing information does not include payment card numbers, which it does not store. It says this incident is also contained and remediated, with a forensic investigation under way.

The 9 November bulletin links the activity to a financially motivated group "aimed at selling tokens from unauthorized access to Large Language Models", known as "LLMJacking". It says Fireworks has "not detected any impact to Inference, Training SDK and Nexus, which are all zero data retention (ZDR) by default", and that it disabled self-serve dataset uploads and downloads for Batch Inference and dataset-based training while it investigates. Fireworks gives no count of affected customers and names no downstream customer.

**The downstream effect.** Cursor's 13 November 2026 post says its own incident "started at Fireworks": "An attacker obtained an access key we had issued to Fireworks. The key was exposed by Fireworks", and the attacker used it to copy coding agent traces Cursor had shared with Fireworks. From credentials in those traces the attacker reached SaaS tools Cursor uses, and with a stolen credential it placed malicious copies of Anthropic's Claude Code extension on the cache that serves Cursor's extension marketplace. Cursor says it moved all inference traffic off Fireworks. See the [Cursor page](/tools/cursor-ai/) for that incident and what to check. Neither company explains in more detail how the key was exposed.

**What to do.** Fireworks' 10 October bulletin lists steps for customers it notified directly: replace revoked API keys, rotate third-party credentials stored as Fireworks secrets with the providers that issued them ("Removing a stored secret alone does not invalidate the underlying credential"), review the access logs of those credentials, and check for API keys, users, evaluators, training jobs and datasets you do not recognise. That bulletin, first published on 9 October before the second incident began, says that without a notice "no incident-specific action is currently required". If your account was created before 30 October 2026, it falls inside the scope of the second incident as Fireworks describes it, so rotating your Fireworks API keys and any secrets stored on the platform is a reasonable precaution even without a notice. If you share data such as agent traces with an inference vendor, redact credentials first.

## When not to use it

Fireworks is a strong fit for open-weight models, but it is not always the right choice.

- **You need a specific closed model.** If your product depends on a frontier proprietary model, go to that vendor's API. For Claude, use [Claude and Anthropic](/tools/claude-anthropic/); for a comparison of proprietary options, see the [LLM landscape 2026](/comparisons/llm-landscape-2026/).
- **You are locked into one cloud.** If procurement, data residency, or existing billing tie you to AWS or Azure, a managed API like [Bedrock](/tools/amazon-bedrock/) or [Azure OpenAI](/tools/azure-openai/) may fit governance better.
- **You want to own the hardware.** If you need full control over the GPUs, run models on rented compute instead of a serving API.
- **Your workload is tiny and rare.** For occasional, low-volume calls, the effort of adding another provider may outweigh the benefit.

## Further reading

- [What is inference?](/glossary/inference/): the runtime step Fireworks optimises when it serves a model.
- [What is fine-tuning?](/glossary/fine-tuning/): the technique behind Fireworks LoRA training.
- [Together AI](/tools/together-ai/): the closest direct alternative for open-model serving and fine-tuning.
- [Groq](/tools/groq/): a latency-focused inference provider to compare against.
- [Amazon Bedrock](/tools/amazon-bedrock/): the managed-model API alternative inside AWS.
- [Cursor](/tools/cursor-ai/): the downstream incident that started with a key Cursor had issued to Fireworks.
- [From zero to production](/guides/from-zero-to-production/): how a model API fits into shipping a real app.
- [Fireworks AI documentation](https://docs.fireworks.ai/): official developer docs for the API, models, and fine-tuning.

## Sources

- Fireworks AI homepage: https://fireworks.ai/
- Fireworks AI documentation: https://docs.fireworks.ai/
- Fireworks AI supervised fine-tuning docs: https://docs.fireworks.ai/fine-tuning/fine-tuning-models
- Fireworks AI fine-tuning launch blog: https://fireworks.ai/blog/fine-tune-launch
- Fireworks AI quickstart (GLM-5.3-Flash examples; OpenAI and Anthropic SDK compatibility), checked 26 September 2026: https://docs.fireworks.ai/getting-started/quickstart
- Fireworks AI, "Train past the frontier: Training API now generally available", 31 August 2026: https://fireworks.ai/blog/train-past-the-frontier-training-api-now-generally-available
- Fireworks AI, "Introducing Ember-1", 23 September 2026: https://fireworks.ai/blog/ember-1
- Fireworks AI, Security bulletins (entries of 10 October, 9 November and 17 November 2026; the 17 November entry is at #november-17-2026), fetched 31 December 2026; fireworks.ai/security/bulletins redirects here: https://fireworks.ai/security-bulletins
- Cursor, "An update on our recent security incident", 13 November 2026: https://cursor.com/blog/security-incident-update
