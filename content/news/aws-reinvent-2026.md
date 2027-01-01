---
title: "AWS re:Invent 2026: Amazon Ergo open weights, Claude and OpenAI on-premises, agent spend caps"
description: "At re:Invent 2026 Amazon released Ergo, a 1.1T-parameter open-weight coding model at $1/$3 per million tokens on Bedrock, brought Claude and OpenAI models into customer data centres through AI Factories, and previewed dollar spend caps and policy checks for agents."
date: 2026-12-01
lastmod: 2026-12-31
last_updated: 2026-12-31
last_verified: 2026-12-31
categories: [News]
tags: [aws, reinvent, amazon-ergo, amazon-bedrock, open-weights, claude, openai, ai-agents, aws-ai-factories, on-premises, ai-gateway, agent-governance, trainium, nvidia]
related:
  - tools/amazon-bedrock
  - tools/amazon-nova
  - tools/bedrock-agentcore
  - tools/claude-anthropic
  - tools/openai-api
  - tools/moonshot-kimi
  - tools/nvidia-ai
  - comparisons/on-premise-vs-cloud-ai
  - comparisons/llm-landscape-2026
  - patterns/ai-gateway-pattern
  - patterns/model-tier-routing
  - news/open-weight-models-october-2026
  - news/ai-compute-buildout-2026
---

AWS used re:Invent 2026 in Las Vegas to move in three directions at once. On 1 December, Amazon released **Amazon Ergo**, a 1.1 trillion parameter open-weight model for coding and agent work. The weights are downloadable, and Bedrock serves it at $1 per million input tokens and $3 per million output tokens. In the same days AWS moved Claude and OpenAI closer to the customer. **Claude Managed Agents for Amazon Bedrock** runs the agent's tools and code in the customer's own AWS account, and **AWS AI Factories** now deliver Claude and OpenAI models into the customer's own data centre through Bedrock.

The third direction is control. AWS previewed **Amazon Bedrock Gateway**, which enforces dollar limits per user, group or IAM role before a request reaches a model. Next to it came smart routing, **AWS Greenlight** for rule checks on every agent action, and a generally available **AWS Context**. On hardware, AWS showed Trainium3SR, which splits prompt processing and token generation across two chips, raised its Trainium4 targets, and made NVIDIA Vera Rubin instances generally available. Much of it is in preview. The launch posts from Amazon, AWS and OpenAI are dated 29 November to 2 December 2026. Later changes in AWS's documentation carry their own dates below.

## What is actually different

### 1. Amazon Ergo: a downloadable coding model, on Bedrock at $1 and $3

The announcement is bylined "Amazon Frontier Model Research (FMR)" and dated 1 December 2026. It says: "We're also excited to be releasing Ergo as a fully open-weights model." The announcement states the headline figures itself: 1.1 trillion total and 55 billion active parameters, a 1M-token context window, "over 400 output tokens per second" on Bedrock, and "$1 per million input tokens and $3 per million output tokens". The detail below comes from AWS's Bedrock model card and the Hugging Face model card.

| | Amazon Ergo-1.0 | Where it is stated |
| --- | --- | --- |
| Architecture | [Mixture of experts](/glossary/mixture-of-experts/), 1.1T total parameters, 55B active per token | Bedrock model card, Hugging Face card |
| Context window and max output | 1M tokens; 128K (131,072) output tokens | Bedrock model card, Hugging Face card |
| Knowledge cutoff | June 2026 | Bedrock model card |
| Bedrock price, Global cross-Region | $1.00 input, $3.00 output, $0.03 cache read, $1.25 cache write (30-minute TTL), per million tokens | Bedrock model card |
| Bedrock price, US Geo cross-Region | $1.10 input, $3.30 output, $0.033 cache read, $1.375 cache write | Bedrock model card |
| Speed on Bedrock | "over 400 output tokens per second" | Bedrock model card |
| Bedrock routing | US Geo and Global cross-Region inference only; "In-Region inference is not supported" | Bedrock model card |
| Weights | Hugging Face `Amazon-FMR/Ergo`: MXFP4 (626 GB), MXFP8 (1.17 TB) and BF16 (2.22 TB) | Hugging Face card |
| Licence | Amazon Ergo Open-Weights License | Hugging Face card, LICENSE.md |

Arithmetic: 55B active out of 1.1T total is 5 per cent of the parameters per token, and the US Geo price is 10 per cent above the Global price.

What builders will meet on Bedrock, according to the model card and the Bedrock document history:

- **Reasoning effort is fixed.** A correction on 14 December says values from `low` to `max` "are accepted but don't change how much the model reasons". A value of `none` returns a 400 error. The same correction fixed the US Geo table, which had listed only US East (Ohio) as a destination. It now lists N. Virginia, Ohio, N. California and Oregon.
- **APIs and harnesses.** Ergo takes the Responses, Chat Completions, Converse and InvokeModel APIs. AWS lists Claude Code (through a LiteLLM proxy), Codex, Kiro and OpenCode as compatible harnesses.
- **Not supported:** Knowledge Bases, intelligent prompt routing, count tokens and watermarking.
- **Data handling.** AWS says Ergo on Bedrock runs with Zero Data Retention and Zero Operator Access.
- **No EU geography.** EU Regions such as Frankfurt, Ireland, Paris and Stockholm get Global cross-Region inference only. There is no EU geographic profile. Hong Kong, UAE (me-central-1) and Bahrain have no access at all.

**The licence.** LICENSE.md grants permission "free of charge" to use, run, fine-tune, modify, distribute, sublicense and sell copies of the model. Two conditions apply: include the licence in copies, and follow the Acceptable Use Policy in Exhibit A, dated 1 December 2026. Section 3 adds one trigger. If you or your affiliates run a "Model as a Service business" and your combined gross revenue "exceeds US$20,000,000" in "any consecutive 12 month period", you need "a separate written agreement with Amazon" before you offer Ergo in that business. Section 3 does not apply to internal use, research, other commercial activity, or Ergo used as a component of your own product. The Hugging Face card text does not mention this clause; LICENSE.md and the AWS product page do. The name is spelled two ways. Hugging Face uses "Amazon Ergo Open-Weights License". The AWS product page uses that name in most places and "Amazon Ergo Open Weight License" in one answer.

**Two things Amazon does not say.** It does not call Ergo its first open-weight model. Amazon's main Hugging Face organisation already lists 58 models, including the Chronos-3 time series forecasting family, and Ergo sits in a separate organisation, `Amazon-FMR`. It does not present Ergo as a Nova model either: the AWS product page treats Ergo as its own product and does not mention [Amazon Nova](/tools/amazon-nova/), and the announcement's compute efficiency chart lists Nova 2 as a separate model.

**Benchmarks, as Amazon reports them.** The AWS product page says: "Among U.S. open weight models, Ergo ranks first on all seven coding benchmarks." The next sentence narrows it: "Among all open weight models we compared, it ranks first on four of those seven benchmarks." Three of the seven are Amazon's internal FMR-Bench tests: AI SWE, Ultra Long Horizon and Code Quality. The announcement names the open models it compared (Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small and Nemotron 3 Ultra). It does not say which of them it counts as U.S. models. Selected rows from the announcement's table:

| Benchmark | Ergo | Kimi K3.1 Pro | Claude Opus 5.5 |
| --- | --- | --- | --- |
| AI SWE (internal, pass@1) | 65.4 | 58.6 | 85.3 |
| Ultra Long Horizon (internal, pass@1) | 20.5 | 13.1 | 60.1 |
| DeepSWE (pass@1) | 74.2 | 77.9 | 71.3 |
| Terminal-Bench 4.0 (pass@1) | 46.2 | 63.3 | 65.2† |
| ProgramBench ("Almost resolved") | 23.5 | 24.1 | 68.8 |

† Amazon marks this cell as "Result from an independently run public leaderboard." Unmarked cells are, in Amazon's words, "our runs". By Amazon's own table, [Kimi K3.1 Pro](/tools/moonshot-kimi/) scores higher than Ergo on three of the seven coding benchmarks: DeepSWE, Terminal-Bench 4.0 and ProgramBench. On AutomationBench-AA, which Amazon marks as a leaderboard result for both models, Ergo scores 70.0 against 73.3 for Kimi K3.1 Pro. None of Amazon's own runs has been reproduced independently. One flag: Amazon's runs score Nemotron 3 Ultra at 0.0 on Terminal-Bench 4.0, ProgramBench and Ultra Long Horizon, flat zeros that look implausible and that the page does not explain, although its one leaderboard result in the table, 3.0 on AutomationBench-AA, is also far below every other model.

Amazon's efficiency claim is on its internal benchmark: "On AI SWE, it averages 14.3 minutes and $1.41 per task: 50% faster than Kimi K3.1 Pro, at about 10% lower cost." Its chart gives Kimi K3.1 Pro 21.7 minutes and $1.58 per task. Arithmetic: Ergo takes about 34 per cent less time per task, which equals about 52 per cent more tasks per hour, so "50% faster" is the throughput reading. The cost per task is about 11 per cent lower.

### 2. Claude and OpenAI inside your AWS account and your data centre

**Claude Managed Agents for Amazon Bedrock (preview, 1 December).** AWS calls it "a fully managed service that AWS operates". In its words, "your agents' tools and code run in your own AWS account". Access to each agent and session is controlled with IAM, and CloudTrail and CloudWatch record and trace the activity. AWS says the preview is "available in 14 AWS Regions across North America, South America, Europe, and Asia Pacific" and that "There's no additional charge for Claude Managed Agents". You pay for the Claude models and the AWS resources the agents use. Anthropic's pricing page leaves the Bedrock bill to AWS. On the Claude API, Managed Agents bills session runtime at $0.08 per session-hour on top of tokens, but "On Amazon Bedrock, AWS bills Claude Managed Agents usage, and the rates in this section don't apply."

**Claude on-premises (2 December).** Amazon writes: "For the first time, Claude models are available on-premises in AWS AI Factories, through Amazon Bedrock", "with inference running inside customers' own data centers for the first time." It names "Claude models such as Claude Opus, Claude Sonnet, Claude Haiku, and Claude Fable", without versions. The offer has no preview or GA label, no date, no price and no country list. Akbank and Forlex are named as "among the organizations looking to bring Claude on-premises", which is interest, not a deployment.

**OpenAI on Bedrock and on-premises (1 December).** OpenAI's post says "Amazon Bedrock Managed Agents for OpenAI is available in public preview". That is OpenAI's account only. Amazon's partnership article, its re:Invent news briefing and the Bedrock document history do not mention the product. Both companies say OpenAI models now reach customers' data centres through Bedrock in AWS AI Factories. Amazon calls this a first; OpenAI says inference is "processed within the customer's security perimeter". Neither gives a date, Region or price for it.

**OpenAI's Daybreak models on Bedrock.** Bedrock lists Daybreak Blue among its trusted access programs. From the Bedrock document history:

- **1 December:** Daybreak Red: GPT-6 Cyber, Daybreak Blue: GPT-6 Sol and Daybreak Blue: GPT-6 Luna added. "Access to these models is limited to eligible customers."
- **8 December:** a new preview topic says you apply for Daybreak Blue with the trusted access program API and request Daybreak Red through your AWS account team.
- **21 December:** Daybreak Red: GPT-6.2 Cyber added, "built on GPT-6.2 Astra", for eligible customers with Daybreak Red "and an additional OpenAI policy check". It "isn't eligible for zero data retention (ZDR)".

OpenAI pays for the start. Its post offers "up to $25 million in OpenAI-funded AWS credits" to eligible customers in essential services industries, with "$50,000 in credits toward qualifying Daybreak models on Amazon Bedrock" each, and says "Credits expire March 31, 2027." Amazon's article gives the same amounts and no expiry date.

Data handling for OpenAI models on Bedrock changed too. On 1 December AWS added Private Safety Processing (public preview). It keeps the inputs and outputs that Bedrock retains for automated safety review in your own S3 bucket, encrypted with your own KMS key. On 14 December AWS added zero data retention for OpenAI models, also in preview.

### 3. A control layer for agents

| Launch | Status | What AWS says it does | Price and Regions |
| --- | --- | --- | --- |
| Amazon Bedrock Gateway | Gated preview (1 Dec) | Connects to Okta, Microsoft Entra ID or IAM. Sets "daily, weekly, or monthly dollar limits" per user, group or IAM role, "enforced before a request reaches a model". Controls which models each user and group can use. Routes to Bedrock models, to "supported external model providers" with your own credentials, and to models customers host themselves. Fallback models. Logs each request to your S3 bucket with caller, model and cost. | Not published |
| Smart routing | Gated preview (1 Dec) | Picks a model per request by task complexity. In the preview it "works with models from Anthropic and OpenAI". Shadow mode shows its choices and projected savings on live traffic before you switch. | Not published |
| AWS Context | Generally available (1 Dec) | Builds context graphs of how a company's data connects, for agents to query. Ontologies and Snowflake and Databricks catalogs are in preview; ClickHouse is "coming soon". | Graph creation and storage free across AWS database and analytics services, including Aurora, RDS, DynamoDB, Athena, Redshift and S3 Tables; other prices and Regions not published |
| AWS Greenlight | Preview (1 Dec) | Turns rules written in natural language into deterministic rules with automated reasoning, and "checks every agent action against the rules, blocking any action that breaks one". The rules run outside the agent's harness, "where the agent can't see or change them". Deployed to Strands Box, an open source agent sandbox; also offered as a Kiro power and as a plugin for Claude Code and Codex. | Not published |
| AgentCore payments | No label (29 Nov) | Checkout inside shopping agents through Stripe, PayPal and Amazon Pay. The buyer approves items and total for each charge, payment details stay away from the agent, and merchants can set spending limits. | N. Virginia, Ohio, Oregon, Ireland, Paris; price not stated in the post |
| Shared Kiro Crew | No label (30 Nov) | One crew per team with "the same memory, skills, and schedules"; one developer's corrections become skills for everyone. Kiro memory sync and enterprise management (Kiro Governance Language, OpenTelemetry usage and cost telemetry) are "generally available today". | Not published |

On the savings claim: AWS's What's New post says early results show "comparable quality at 40 to 50% lower inference cost" than always using the most capable model in the family. Amazon's article puts it as "up to 50% lower cost" in its key takeaways. Amazon's article also says Bundesliga cut the service costs of its AI fan companion by 35 per cent, "with the same accuracy", by sending simple questions to a cheaper model and harder ones to a more capable model; the article does not say Bundesliga used smart routing. In the same article, monday.com says smart routing matched the quality of its most capable models "at an average of 57% lower cost" on its internal evaluation benchmark. These are AWS's and its customers' own figures, not reproduced independently.

### 4. Chips: prompt processing and token generation on different silicon

- **Trainium3SR (limited preview, 1 December)** pairs Trainium3 for prefill with "a specialized SRAM-based chip" for decode. AWS does not name the new chip. On the pair, AWS says Ergo "reaches up to 2,200 output tokens per second, nearly 5x Ergo's already industry-leading standard speed". Arithmetic: 2,200 divided by 5 is 440, so "nearly 5x" implies a standard speed a little above 440 tokens per second; the model card says only "over 400", and the AWS product page gives 400, which would make it 5.5x. The figure is AWS's and has not been reproduced independently.
- **Trainium4.** In December 2025 AWS "set a goal of at least 6x the compute and 4x the memory bandwidth of Trainium3". It now says "Trainium4 is now on track for 10x the compute, 5x the memory bandwidth, and 2x the memory capacity of Trainium3" and "will be available in the second half of 2027". These are targets for a chip that has not shipped; raising the compute target from 6x to 10x a year before launch is a projection, not a measurement. The page states no earlier memory capacity goal, so it does not show the 2x as a raised figure.
- **P7-VeraRubin and P7-Rubin (generally available, 1 December).** P7-VeraRubin UltraServers use NVIDIA Vera Rubin NVL72, with 72 Rubin GPUs in one NVLink domain, in US East (N. Virginia). P7-Rubin instances carry 8 Rubin GPUs each, in US West (Oregon). For P7-VeraRubin, AWS claims "2.3x the GPU compute and 2.4x the GPU memory bandwidth of P6e-GB300 UltraServers"; for P7-Rubin, "2.6x the GPU compute and 2x the GPU memory bandwidth of P6-B300 instances". Both are sold through EC2 Capacity Blocks for ML and are also available in AWS AI Factories.
- **Not AWS, same day.** At GTC Washington, D.C., NVIDIA and Cerebras announced a multiyear collaboration. The initial system "pairs NVIDIA GB300 NVL72 systems for prompt processing with Cerebras CS-3 systems for token generation", orchestrated by NVIDIA Dynamo. It was "expected to be available through Cerebras Cloud this year", which means 2026. The release gives no performance figures, and we did not check whether it shipped.

## Why it matters for builders

- **Test Ergo on your own tasks before you switch.** At $1 and $3 per million tokens it is cheap for a 1M-context coding model, and it runs in Claude Code (through LiteLLM), Codex, Kiro and OpenCode. But almost every score is Amazon's own run, and Kimi K3.1 Pro beats it on three of the seven coding benchmarks in Amazon's own table. Measure cost per finished task on your own repositories, the way Amazon measures it on AI SWE.
- **Do not tune reasoning effort on Ergo.** AWS says it has no effect. Keep `max_completion_tokens` at 8,192 or more: AWS's sample code notes that reasoning uses part of this budget.
- **Check data residency before you call Ergo from Europe.** From EU Regions, Bedrock offers only Global cross-Region inference, which AWS describes as routing "anywhere worldwide when there are no residency constraints". If your data must stay in the EU, Ergo on Bedrock does not meet that today. Self-host the weights (626 GB in MXFP4; the card names SGLang and vLLM support) or pick a model with an EU profile. See [data sovereignty](/glossary/data-sovereignty/).
- **Read the licence if you sell inference to others.** The US$20 million revenue trigger applies only to a Model as a Service business. Internal use and Ergo built into your own product are outside it.
- **Choose an agent runtime on purpose.** On AWS there are now three routes for Claude agents: build your own on [AgentCore](/tools/bedrock-agentcore/), use Claude Managed Agents on Bedrock (preview, no runtime fee, code in your account), or use Anthropic's own Managed Agents ($0.08 per session-hour plus tokens). For OpenAI agents on Bedrock, there is only OpenAI's statement so far.
- **Treat on-premises frontier models as a question for AWS, not a plan.** It changes the [on-premise versus cloud](/comparisons/on-premise-vs-cloud-ai/) calculation for regulated buyers. But neither Claude nor OpenAI in AI Factories has a published date, price, list of model versions or country list. Ask for them in writing.
- **Put budgets in front of the model.** Per-identity dollar limits, fallback models and per-request cost logs are the job of an [AI gateway](/patterns/ai-gateway-pattern/). Bedrock Gateway also covers non-Bedrock and self-hosted models, so if you run your own gateway, compare the two during the preview.
- **Run smart routing in shadow mode first.** The savings figures are AWS's and its customers'. Check quality on your own traffic. [Model tier routing](/patterns/model-tier-routing/) covers the design trade-offs.
- **Keep rules where the agent cannot reach them.** Greenlight checks each action against rules the agent cannot see or change. Whether or not you adopt it, enforce [guardrails](/glossary/guardrails/) for agents with real permissions outside the agent's own harness.
- **OpenAI says the Daybreak credits expire on 31 March 2027.** If you qualify, plan usage before then. GPT-6.2 Cyber on Bedrock is not eligible for zero data retention; check that against your data policy.
- **Treat the chips as input for 2027 capacity plans.** Trainium3SR is a limited preview, the Trainium4 numbers are targets, and Vera Rubin capacity is generally available in one Region per instance type.

## What is not known yet

- Prices and Regions for Bedrock Gateway, smart routing and Greenlight, and the prices of the paid parts of AWS Context.
- For AWS AI Factories: dates, prices, countries and the exact Claude and OpenAI models.
- The 14 Regions for Claude Managed Agents on Bedrock. AWS keeps the list in its documentation; we did not read it.
- An AWS primary source for Amazon Bedrock Managed Agents for OpenAI.
- Independent results for Ergo, and which of the compared models Amazon counts as U.S. models.
- Whether the NVIDIA and Cerebras system shipped in 2026.
- A GA date for any of the previews.

## Sources

1. Amazon Frontier Model Research, "Introducing Amazon Ergo" (1 December 2026): [https://www.aboutamazon.com/amazon-ergo](https://www.aboutamazon.com/amazon-ergo)
2. AWS, "Amazon Ergo" product page (undated; fetched 2026-12-31): [https://aws.amazon.com/products/ergo/](https://aws.amazon.com/products/ergo/)
3. AWS, Amazon Bedrock User Guide, "Amazon Ergo-1.0" model card (model launch 1 December 2026; fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
4. Amazon FMR on Hugging Face, "Amazon-FMR/Ergo" model card (1 December 2026; fetched 2026-12-31): [https://huggingface.co/Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
5. Amazon FMR on Hugging Face, "Amazon Ergo Open-Weights License", LICENSE.md (Exhibit A dated 1 December 2026; fetched 2026-12-31): [https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md)
6. Hugging Face, "amazon" organisation page (fetched 2026-12-31): [https://huggingface.co/amazon](https://huggingface.co/amazon)
7. AWS, Amazon Bedrock User Guide, "Document history" (entries of 1, 8, 14 and 21 December 2026; fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html](https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html)
8. AWS What's New, "Claude Managed Agents for Amazon Bedrock is now available in preview" (1 December 2026): [https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/](https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/)
9. Amazon, "AWS and Anthropic extend partnership to help even more organizations expand their use of AI" (2 December 2026): [https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents)
10. Anthropic, "Pricing", Claude Managed Agents pricing section (fetched 2026-12-31): [https://platform.claude.com/docs/en/about-claude/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
11. OpenAI, "OpenAI and AWS expand partnership at re:Invent" (1 December 2026): [https://openai.com/index/openai-aws-reinvent-2026](https://openai.com/index/openai-aws-reinvent-2026)
12. Amazon, "AWS and OpenAI partner to help enterprises secure, build, and scale AI" (1 December 2026, updated 2 December 2026): [https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai](https://www.aboutamazon.com/news/aws/aws-openai-partnership-enterprise-ai)
13. AWS What's New, "Amazon Bedrock Gateway and smart routing are now available in gated preview" (1 December 2026): [https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-gateway-smart-routing-gated-preview/)
14. Amazon, "New cost controls and smart routing in Amazon Bedrock give companies even more confidence to scale AI in production" (1 December 2026): [https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs](https://www.aboutamazon.com/news/aws/amazon-bedrock-gateway-smart-routing-reduced-ai-costs)
15. Amazon, "AWS Context now generally available with free graph creation" (1 December 2026): [https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation)
16. Amazon, "AWS Greenlight lets organizations trust AI agents with their most complex work" (1 December 2026): [https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents)
17. AWS What's New, "AgentCore payments introduces agentic commerce capabilities, with Stripe, PayPal and Amazon Pay" (29 November 2026): [https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/](https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/)
18. Amazon, "Kiro launches a shared, self-learning AI workspace to help teams ship software faster" (30 November 2026): [https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise](https://www.aboutamazon.com/news/aws/kiro-crew-shared-ai-agent-enterprise)
19. Amazon, "Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton, and Nitro advancements" (1 December 2026): [https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)
20. AWS What's New, "Amazon EC2 P7-VeraRubin UltraServers and P7-Rubin instances are now generally available" (1 December 2026): [https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-ec2-p7-verarubin-rubin-available/)
21. NVIDIA, "Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference" (1 December 2026): [https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference](https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference)
22. Amazon, "AWS re:Invent 2026: AI innovations, AWS news and launches" (updated 4 December 2026; fetched 2026-12-31): [https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)

## Further reading

- [Amazon Bedrock](/tools/amazon-bedrock/): models, prices and Regions on Bedrock
- [Amazon Nova](/tools/amazon-nova/): Amazon's other model family
- [Amazon Bedrock AgentCore](/tools/bedrock-agentcore/): the build-your-own agent runtime on AWS
- [Moonshot Kimi](/tools/moonshot-kimi/): Kimi K3.1 Pro, the open model Amazon compares Ergo against
- [On-premise vs cloud for AI workloads](/comparisons/on-premise-vs-cloud-ai/): where on-premises frontier models change the decision
- [AI gateway pattern](/patterns/ai-gateway-pattern/): budgets, routing and logging in one control point
- [Model tier routing](/patterns/model-tier-routing/): matching request complexity to model cost
- [The 2026 AI compute buildout](/news/ai-compute-buildout-2026/): Vera Rubin and the capacity race
- [Open-weight models, December 2026](/news/open-weight-models-december-2026/): the other open releases of the month
- [OpenAI GPT-6.2 and GPT-6.3](/news/openai-gpt-6-2-gpt-6-3/): OpenAI's December models
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): Anthropic's December models
- [Microsoft Ignite 2026](/news/microsoft-ignite-2026/): Microsoft's agent and model announcements
