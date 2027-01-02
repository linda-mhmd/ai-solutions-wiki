---
title: "Claude Opus 5.6 and Sonnet 5.6 keep the 5.5 prices, and Opus 5.6 now requires 30-day retention"
description: "Anthropic released Claude Opus 5.6 ($4/$20 per million tokens) and Sonnet 5.6 ($2/$10) on 21 December 2026, the 5.5 prices. Both have 1M context, 128K output and medium default effort. Opus 5.6 needs 30-day retention unless the organisation is eligible for ZDR. Both add breaking changes."
date: 2026-12-21
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [anthropic, claude, opus-5-6, sonnet-5-6, model-release, pricing, migration, breaking-change, data-retention, zero-data-retention, enterprise-frontier-safeguards, amazon-bedrock, managed-agents, claude-code, github-copilot]
related:
  - tools/claude-anthropic
  - tools/claude-code
  - tools/amazon-bedrock
  - tools/github-copilot
  - tools/bedrock-agentcore
  - news/claude-opus-5-5
  - news/claude-sonnet-5-5
  - news/claude-fable-5-2-mythos-5-2
  - news/claude-api-version-2026-10-21
  - news/claude-product-changes-late-december-2026
---

Anthropic released **Claude Opus 5.6** (`claude-opus-5-6`) and **Claude Sonnet 5.6** (`claude-sonnet-5-6`) on 21 December 2026. Per-token prices are the same as Opus 5.5 and Sonnet 5.5: $4 input and $20 output per million tokens for Opus 5.6, $2 and $10 for Sonnet 5.6. Anthropic's models overview now tells developers to start with Opus 5.6 for most workloads.

This is not a drop-in model swap. Opus 5.6 is the only Opus on Anthropic's list of "Covered Models": it requires 30-day data retention unless the organisation is eligible to use it with zero data retention (ZDR). Both models return 400 errors for request patterns that worked on the 5.5 models. The same day, Claude Code 2.1.354 made the new models the default Opus and Sonnet on most plans and providers. This entry also covers two Claude Platform additions from the weeks before: Enterprise Frontier Safeguards (beta since 23 November), one route Anthropic offers to use Opus 5.6 under ZDR, and Claude Managed Agents on Amazon Bedrock (beta since 1 December).

## What is actually different

### Prices and limits

Per Anthropic's pricing page and models overview (Claude API prices per million tokens):

| | Claude Opus 5.6 | Claude Sonnet 5.6 |
| --- | --- | --- |
| Input / output | $4 / $20 | $2 / $10 |
| Cache write, 5 minutes / 1 hour | $5 / $8 | $2.50 / $4 |
| Cache read | $0.20 (0.05x input) | $0.10 (0.05x input) |
| Batch input / output | $2 / $10 | $1 / $5 |
| Fast mode | $8 / $40 on Claude Models on Google Cloud (Anthropic managed); not yet on the Claude API | not listed |
| Context window | 1M tokens | 1M tokens |
| Max output | 128K tokens | 128K tokens |
| Thinking | adaptive, always on | adaptive, always on |
| Default effort | `medium` (same as Opus 5.5) | `medium` (Sonnet 5.5: `high`) |
| Reliable knowledge cutoff | October 2026 | October 2026 |
| Retirement | not sooner than 21 December 2027 | not sooner than 21 December 2027 |
| 30-day retention required | yes, unless eligible for ZDR | not on Anthropic's Covered Models list |

Every price in the table matches the Opus 5.5 and Sonnet 5.5 rows on the same pricing page. Anthropic says Claude 4.6 and later models, Haiku 5.5 excepted, include the full 1M context at standard pricing. Amazon Bedrock and Claude Models on Google Cloud (Google managed) set their own prices. The Bedrock model cards for the 5.6 models give no price and point to the Bedrock pricing page.

### The new starting recommendation

Anthropic's models overview now reads: "If you're unsure which model to use, start with Claude Opus 5.6 for most workloads." It adds Claude Fable 5.2 "for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.6 at higher effort still fall short", and warns ZDR organisations to check the data retention requirements before they choose Opus 5.6 or Fable 5.2. The pricing page gives the same order for cost work: start with Opus 5.6, then try a lower effort level or a cheaper model (Sonnet 5.6 or Haiku 5.5), and compare cost per completed task.

The overview's "latest models" table now lists Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5. Opus 5.5 and Sonnet 5.5 have moved to the "all models" list. Both are still served.

In the Claude apps, Anthropic's release post says Sonnet 5.6 is "the new default model on our Free plan on claude.ai". It also offers "up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans" from 21 December until 3 January at 4 p.m. PT.

### Breaking changes

Anthropic's "What's new" pages list these changes that can break code written for the 5.5 models:

| Change | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- |
| 30-day data retention required, unless eligible for ZDR | yes | not listed |
| Thinking cannot be turned off: `thinking: {"type": "between_tools"}` returns a 400 | not listed | yes |
| Responses can start with `thinking` blocks, and thinking counts toward `max_tokens` | not listed | yes |
| A request whose thinking blocks fail the history check returns a "bound to a different conversation" 400 by default | yes | yes |
| New stop reason `schema_enforcement_failed` for structured outputs and strict tools (Amazon Bedrock returns an error instead) | yes | yes |
| Most nonstandard JSON Schema keywords, such as `nullable`, return a 400 | yes | yes |
| `computer_20251124` returns a 400 (the 5.5 models accept it on Bedrock); use `computer_toolset_20260801` | yes | yes |
| Some MCP connector server names return a 400, for example `localhost:8080` because of the colon | yes | yes |
| The advisor tool returns a 400 if the advisor is Sonnet 5.5 | not listed | yes |
| `speed: "fast"` returns an error where fast mode is not available | yes | not listed |
| The `output-300k-2026-03-24` batch header has no effect, so `max_tokens` above the standard limit errors | yes | yes |

The history check is the one most likely to surprise. When a request sends a thinking block back, the API checks that the system prompt, tools and earlier messages have not changed. Anthropic notes that leaving an empty thinking block out of the history can fail the check, "and so can a change in an MCP server's tool list". The same request "might succeed" on the 5.5 models.

Anthropic says Opus 5.6 "accepts the same thinking, effort, and tool choice settings as Claude Opus 5.5". On Sonnet 5.6, Anthropic's advice for code that ran with thinking off is to move to adaptive thinking at `low` effort.

### Behaviour that changes without an error

- **Thinking summaries no longer stream.** With `display: "summarized"`, both new models return each summary after the reasoning ends; the rest of the response still streams. Anthropic's Opus 5.6 page says the API sends an empty `thinking_delta` event about once a second while the model thinks, and that clients with an idle timeout should reset it on any event. A new beta, thinking titles (`display: "titles"`, header `thinking-display-titles-2026-12-01`), streams short status lines instead.
- **Effort levels are recalibrated.** Both models start at `medium`, but Anthropic says "a level doesn't mean the same amount of thinking" as on the 5.5 models. To keep Sonnet at `high`, set it explicitly.
- **Thinking blocks travel less.** Opus 5.6's blocks do not carry over to other models, and they work only in the account that produced them or a linked one. Sonnet 5.6's blocks carry over only to Opus 5.6. Opus 5.6 reads blocks from Sonnet 5.6, Fable 5.2 and Mythos 5.2; Sonnet 5.6 reads blocks from Opus 5.5 and Opus 5.
- **The API adds the model's writing speed to the system prompt.** It does this even with no system prompt, and no parameter turns it off. The note is not billed, but it counts toward the context window and any task budget. Anthropic says the model's own time estimates usually assume the model does the work.
- **Context editing gives no warning** before it clears old tool results, where the 5.5 models got one.
- **Opus 5.6 writes longer compaction summaries**, so a low `max_tokens` can cut a summary off. It writes more concisely in general, "might read more" with search or document tools, and calls server and client tools in the same response more often.
- **More strict tools.** A request can have 256 strict tools, against 20 on the 5.5 models.
- **Refusals.** Sonnet 5.6 adds the `"cryptanalysis"` refusal category, which Sonnet 5.5 does not return. Opus 5.5 can already refuse with that category; Anthropic says Opus 5.6 is more likely to refuse research that might indirectly help break widely used cryptography, "including some benign work that seems unrelated". Both may decline more biology requests (`"bio"`). Opus 5.6 declines more `"frontier_llm"` requests, such as pretraining research. Server-side fallback (beta) can now retry an Opus 5.6 refusal on Opus 5.5, as well as Opus 5 and Opus 4.8, and a Sonnet 5.6 refusal on Sonnet 5.5 or Sonnet 5. It never retries `"general_harms"` or `"reasoning_extraction"` refusals.

### Data retention and Enterprise Frontier Safeguards

Anthropic's data retention page lists the Covered Models, which "require 30-day data retention unless your organization qualifies to use them with zero data retention": the Fable and Mythos models from 5 to 5.2, and Claude Opus 5.6. Sonnet 5.6 is not on the list as fetched on 31 December. Anthropic says Opus 5.5 "has no such requirement". Anthropic's changelog entry on Opus 5.6 and data retention, updated on 22 December, adds: "There are no changes to data retention for Claude Free, Pro, Max, or Ultra plans, including on Claude Code."

What this means by arrangement, per Anthropic:

- **Standard retention.** "A Claude API organization with standard data retention already meets the 30-day requirement."
- **Legacy ZDR.** Not every Legacy ZDR organisation may use Opus 5.6 under it. Anthropic says to confirm eligibility with the account team, or, without one, to apply in the Verification Portal. The alternatives are to turn on 30-day retention for one workspace, which then covers that workspace's requests to every model, or to use Enterprise Frontier Safeguards.
- **The error.** On the Claude API, a request that does not meet the requirement returns a 400 `invalid_request_error`: "In order to access this model, your organization or workspace must have data retention enabled." On Claude Models on Google Cloud (Google managed) it returns a 403 until data sharing is turned on.

Anthropic's release post puts it this way: Opus 5.6 "is available with Zero Data Retention (ZDR) for enterprise customers on the Claude Platform or through cloud platforms that have a relationship with Anthropic or our partners". For self-serve Claude Platform customers, the post says Opus 5.6 comes with data retention: "Data is stored for 30 days by Anthropic or your cloud provider."

**Enterprise Frontier Safeguards (EFS)** launched in beta on 23 November 2026 on Claude Platform, Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed). The release note reads: "EFS is Zero Data Retention (ZDR) for eligible organizations that use Claude's most capable models. Anthropic doesn't retain your prompts and responses. Encrypted copies of them, called Sealed Safety Data, go to a bucket in your own cloud account." According to the EFS overview:

- The customer's own team reviews the Safety Cases that automated monitoring flags; Anthropic Human Review is always off. The customer's team cannot read the Sealed Safety Data, even in its own bucket.
- On Claude Platform, EFS applies to a whole workspace, to every request to every model. To use it for only some traffic, use separate workspaces.
- "Anthropic doesn't charge for EFS", and it does not change model behaviour, API pricing or rate limits. The cloud provider bills the storage.
- EFS is not a HIPAA-eligible service. It does not cover data that platform features store for their own use, such as code execution containers, Files API uploads, Batch API results and Managed Agents sessions.
- On Claude Platform, an organisation applies, and once Anthropic confirms it is eligible, an admin accepts the terms in the Claude Console. On Claude Models on Google Cloud (Google managed), access goes through the Anthropic account team, and on Amazon Bedrock through AWS.

Since 17 December, approved companies can offer EFS to their own eligible customers, also in beta. On Amazon Bedrock, an AWS documentation history entry of 23 November describes EFS and Enterprise Data Controls for Anthropic models as a public preview.

### Amazon Bedrock and the other platforms

Anthropic's release notes list both models on the Claude API, Amazon Bedrock (`bedrock-runtime`), Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed and Google managed) and Claude in Microsoft Foundry. The release post names "Amazon Web Services, Google Cloud, and Microsoft Foundry" and does not name Bedrock separately.

On Bedrock, per AWS's model cards and documentation history of 21 December:

| | Opus 5.6 | Sonnet 5.6 |
| --- | --- | --- |
| Endpoint | `bedrock-runtime` only | `bedrock-runtime` only |
| Model and profile IDs | `anthropic.claude-opus-5-6`, `us.anthropic.claude-opus-5-6`, `global.anthropic.claude-opus-5-6` | `anthropic.claude-sonnet-5-6`, `us.` and `in.` profiles, `global.anthropic.claude-sonnet-5-6` |
| In-Region inference | none | none |
| From EU Regions | Global profile only | Global profile only |
| AWS GovCloud (US) | geo cross-Region inference, no Global; "available only with ZDR, to customers who are eligible for Enterprise Frontier Safeguards" | geo cross-Region inference, no Global |
| Data retention mode | `aws_review` required unless the account is approved for ZDR | no requirement on the model card |
| Quota burndown | 10x for output tokens | 10x for output tokens |
| Service tiers | Standard only (no Priority, Flex or Reserved) | Standard only |
| Count tokens API | not supported | not supported |
| Price | not on the model card (billed through AWS Marketplace) | not on the model card |

What `aws_review` means, in AWS's words: "Except for accounts approved for ZDR, Amazon Bedrock retains inputs and outputs from all requests for automated offline abuse detection. In Amazon-managed storage, retention is up to 30 days." Flagged traffic "may receive human review". With EFS, the customer's own S3 lifecycle rules decide when copies are deleted. Anthropic's EFS overview adds that on Bedrock eligible customers can qualify for ZDR on Opus 5.6 without a bucket.

The 5.6 models are not yet on Bedrock's `bedrock-mantle` endpoint, according to the Claude Code changelog. On Google Cloud, Anthropic launched fast mode for Opus 5.6 on both the Anthropic-managed and Google-managed offerings on 21 December; Google sets the Google-managed price. The release post says fast mode is "coming soon to the native Claude Platform".

### Claude Managed Agents on Amazon Bedrock

On 1 December 2026 Anthropic launched Claude Managed Agents in beta on Amazon Bedrock: "AWS operates it and bills your usage, and AWS IAM controls access." Anthropic's pricing page says its own Managed Agents rates, including $0.08 per session-hour of runtime, do not apply there. According to Anthropic's Bedrock guide:

- The agent's built-in tools run in a sandbox in the customer's AWS account (Amazon Bedrock AgentCore Runtime) or on the customer's own machine.
- An agent's `model` is a Bedrock inference profile ID, and `execution_identity` names the IAM role that its sessions run as.
- MCP servers are AgentCore Gateways, named by ARN. The built-in web search and web fetch tools are not available; AWS's own Web Search Tool can be added through a gateway.
- Features not available on Bedrock include credential vaults, dynamic workflows, fast mode, GitHub repository resources, session outcomes, webhooks, scheduled deployments (use Amazon EventBridge Scheduler) and session budgets. Only the `coordinator` multiagent type works.
- Default permissions differ. The agent toolset and MCP toolsets default to `auto`, so "a call can run without your approval". The memory toolset defaults to `always_allow`, including deletes.

### Claude Code 2.1.354

Claude Code 2.1.354 was published to npm at 6:16 pm UTC on 21 December. Its changelog says:

- Opus 5.6 and Sonnet 5.6 are "now the default Opus model" and default Sonnet "on most plans and providers", with 1M context.
- Effort starts at `medium` on both, and "a level or auto-compact window you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over". Saved 5.5 picks move to 5.6; model IDs written in settings stay.
- "On Enterprise plans, Opus 5.6 and Sonnet 5.6 are off at first, and an admin can turn them on", and "the default stays on Opus 5.5 for now".
- "Changed the default Opus to one that requires data retention, unless your organization is confirmed for zero data retention with it; to stay on Opus 5.5, set `ANTHROPIC_DEFAULT_OPUS_MODEL`."
- Breaking: Sonnet 5.6 gives an error if `CLAUDE_CODE_EXTRA_BODY` sets thinking to `disabled` or `between_tools`. Drop the setting, or pin Sonnet 5.5.
- The default model on Microsoft Foundry is now Sonnet 5.6. On Bedrock, Claude Code stays on older models in the EU, Japan and Australia "while they have no 5.6 profile". Where Claude Code moves to 5.6 on Bedrock or Google Cloud's Agent Platform without quota, "requests fail or hang".

Anthropic's release post says Sonnet 5.6 "pulls more tools into its context and costs around 10% more at default levels in Claude Code". The latest Claude Code release on 31 December is 2.1.358; none of the releases after 2.1.354 changes these defaults.

### GitHub Copilot and Kiro

GitHub made both models available in Copilot on 21 December. Opus 5.6 is for Pro+, Max, Business and Enterprise users; Sonnet 5.6 adds Pro. GitHub writes that "Claude Opus 5.6 requires data retention by default to operate Anthropic's safety classifiers". GitHub says the model is off by default for every organisation except eligible enterprises enrolled in ZDR, and that "administrators must review the data retention notice and enable the Claude Opus 5.6 policy in Copilot settings". Both models are billed at provider list pricing under usage-based billing, and the rollout is gradual.

Kiro added Sonnet 5.6 on 24 December with "experimental support", a 1M-token context window and a 1.3x credit multiplier. It is for Pro, Pro+, Pro Max and Power customers and Kiro Enterprise organisations in us-east-1 (N. Virginia). Kiro's changelog has no Opus 5.6 entry.

### Benchmarks, all from Anthropic's post

| Benchmark | Opus 5.6 | Opus 5.5 | Sonnet 5.6 | Sonnet 5.5 | GPT-6.3 Astra | Gemini 4 Neon |
| --- | --- | --- | --- | --- | --- | --- |
| FrontierCode 2.0 Main | 57.6% (Xhigh) | 47.3% | 52.1% (Xhigh) | 42.2% | 44.1% | 46.2% (High) |
| Terminal-Bench 4.1 | 73.0% | 69.2% | 67.9% | 68.8% | 67.3% | 65.2% |
| AA Intelligence Index v5.1 | 65 | 55 | 59 | 52 | 61 | 59 |
| AutomationBench 1.5 | 63.0% | 27.0% | 50.0% | 35.0% | 45.0% | 71.0% |

Anthropic's footnote says that "unless otherwise noted, scores are at each model's highest effort setting where reported". The API default is `medium`. Other rows include RoboDojo Sim, where Anthropic reports Opus 5.6 at 82.2% against 39.4% for Opus 5.5 ("All scores are from our own runs"), and BenchCAD 2.1 (with tools), 91.4% against 65.3%.

Read the table with care:

- **The figures come from Anthropic's post and have not been reproduced independently.** The AA Intelligence Index row names Artificial Analysis's index, so it is a score Anthropic quotes from Artificial Analysis, not a reproduction of Anthropic's other benchmarks. Artificial Analysis's own page labels the index v5.1.1 and lists Opus 5.6 at 65 at Max effort, the figure Anthropic shows, and at 59 at Medium, the API default. The other cells in that row were not checked against Artificial Analysis.
- **Some jumps are too large for a point release.** AutomationBench 1.5 more than doubles (27.0% to 63.0%), as does RoboDojo Sim; treat those as unconfirmed until someone outside Anthropic reproduces them.
- **Not every row goes up.** On Anthropic's own table, Sonnet 5.6 scores below Sonnet 5.5 on Terminal-Bench 4.1 (67.9% against 68.8%), and Gemini 4 Neon leads AutomationBench 1.5.
- **Do not compare figures across Anthropic's posts.** Anthropic's 9 November Fable 5.2 post lists Opus 5.5 at 45.5% on "FrontierCode 2.0". This post lists it at 47.3% on "FrontierCode 2.0 Main". The row names differ.
- Anthropic notes that its external testers did not review the post "and they do not necessarily agree with any of the included claims".

### Other Claude Platform changes in the same weeks

From Anthropic's release notes:

- **9 December:** async tools on the Messages API. A slow tool call can be answered at once with a `tool_result` whose `status` is `"running"`, and Claude keeps working.
- **16 December:** a Rust SDK in public beta (`cargo add anthropic`); minor releases can break until 1.0.
- **18 December:** TLS certificates for the Claude API, Console and claude.ai move to P-384 keys, and "The Claude API will require TLS 1.3 in the future." No date is given.
- **22 December:** Resumable Messages in beta (header `resumption-2026-10-08`). A response that stops at `max_tokens`, the server timeout or `pause_turn` can return a token to continue from where it stopped.

## Why it matters for builders

**Decide on data retention before you switch Opus.** If your organisation runs under Legacy ZDR, confirm eligibility with Anthropic, turn on retention for one dedicated workspace, or apply for EFS. On Bedrock, set the `aws_review` mode or get ZDR approval through AWS. In Claude Code, the default Opus now needs retention, so pin `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5` where retention is not acceptable. In GitHub Copilot, an admin must enable the Opus 5.6 policy. Sonnet 5.6 carries no retention requirement on today's Covered Models list; check that list again before you rely on it.

**Search your code for the breaking patterns.** Look for `nullable` and other nonstandard schema keywords, `between_tools` or `disabled` thinking, `computer_20251124`, MCP server names with colons or other punctuation, the `output-300k-2026-03-24` header, and `speed: "fast"`. Handle `schema_enforcement_failed` before you parse JSON or run a strict tool call. See [structured output](/glossary/structured-output/) and [the MCP protocol](/tools/mcp-protocol/).

**Stop editing earlier turns.** Harnesses that rewrite the system prompt with a timestamp, swap tools mid-conversation, drop empty thinking blocks or let an MCP server change its tool list now get a 400 by default. Keep history unchanged once it is sent. Anthropic advises applying system prompt or tool changes in new conversations.

**Fix streaming and timeouts.** Thinking summaries now arrive after the reasoning, so a progress UI built on them goes quiet, and an idle timeout can fire. Reset timeouts on any event, and consider the thinking titles beta for status lines.

**Re-tune effort and re-measure cost.** Sonnet 5.6 silently drops from `high` to `medium`. Claude Code users lose saved effort and auto-compact settings. Per-token prices are unchanged, so any cost difference comes from tokens per task: Anthropic itself says Sonnet 5.6 costs about 10% more in Claude Code at default levels, and Opus 5.6 may read more with search tools. Measure cost per completed task on your own traffic before you change a budget. See [LLM cost optimization](/guides/llm-cost-optimization/) and [prompt caching](/glossary/prompt-caching/).

**Check model switching and multi-account routing.** Opus 5.6 thinking blocks are dropped when a conversation moves to another model or another account. Keep sending the full history, continue each conversation in the account where it started, and add `claude-opus-5-5` or `claude-sonnet-5-5` to your fallback list if you name fallbacks yourself.

**On Bedrock, plan for residency and quota.** There is no EU geo profile and no In-Region option for the 5.6 models, so a workload that must stay in the EU cannot use them on Bedrock yet without global routing. Output tokens burn quota at 10x, and only the Standard tier is offered. Check quota before Claude Code or your own defaults move you to 5.6.

**Treat Managed Agents on Bedrock as a different product surface.** It gives IAM control and AWS billing, but many Claude Platform features are missing. Because toolsets default to `auto` and the memory toolset to `always_allow`, set `always_ask` wherever a person must approve an action. See [Amazon Bedrock AgentCore](/tools/bedrock-agentcore/).

## What is not known yet

- **Bedrock prices for the 5.6 models:** not published on the model cards, which point to the Bedrock pricing page. A price for either model could not be confirmed there on 31 December.
- **Fast mode on the Claude API:** "coming soon", with no date.
- **Whether the 5.6 models work with Managed Agents on Bedrock:** Anthropic's guide gives `us.anthropic.claude-sonnet-5-5` as an example. AWS's preview limitations page says agents take the "Claude models that Amazon Bedrock offers in the endpoint's Region, named by inference profile ID", but names no 5.6 model. Explicit support for Opus 5.6 or Sonnet 5.6 there is not published.
- **When Claude Code's Enterprise default moves to Opus 5.6**, and when the 5.6 models reach `bedrock-mantle`: no dates published.
- **Geo profiles on Bedrock for the EU, Japan and Australia:** none for the 5.6 models at launch, and no date published.
- **When the Claude API will require TLS 1.3:** no date published.

## Sources

1. Anthropic, "Introducing Claude Opus 5.6 and Claude Sonnet 5.6" (21 December 2026): [https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
2. Anthropic, "Models overview" (fetched 2026-12-31): [https://platform.claude.com/docs/en/about-claude/models/overview](https://platform.claude.com/docs/en/about-claude/models/overview)
3. Anthropic, "Pricing" (fetched 2026-12-31): [https://platform.claude.com/docs/en/about-claude/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
4. Anthropic, "What's new in Claude Opus 5.6" (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
5. Anthropic, "What's new in Claude Sonnet 5.6" (fetched 2026-12-31): [https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6](https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6)
6. Anthropic, "Claude Platform release notes", entries of 23 November to 22 December 2026 (fetched 2026-12-31): [https://platform.claude.com/docs/en/release-notes/overview](https://platform.claude.com/docs/en/release-notes/overview)
7. Anthropic, "API and data retention", section "Model-specific data retention requirements" (fetched 2026-12-31): [https://platform.claude.com/docs/en/manage-claude/api-and-data-retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
8. Anthropic, "Enterprise Frontier Safeguards" (fetched 2026-12-31): [https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview](https://platform.claude.com/docs/en/manage-claude/enterprise-frontier-safeguards/overview)
9. Anthropic, "Claude Managed Agents for Amazon Bedrock" (fetched 2026-12-31): [https://platform.claude.com/docs/en/managed-agents/amazon-bedrock](https://platform.claude.com/docs/en/managed-agents/amazon-bedrock)
10. Anthropic, Claude Code CHANGELOG, version 2.1.354 (npm publish 21 December 2026; fetched 2026-12-31): [https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
11. npm registry, "@anthropic-ai/claude-code" version publish times (fetched 2026-12-31): [https://registry.npmjs.org/@anthropic-ai/claude-code](https://registry.npmjs.org/@anthropic-ai/claude-code)
12. AWS, "Claude Opus 5.6", Amazon Bedrock model card (21 December 2026; fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-6.html](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-opus-5-6.html)
13. AWS, "Claude Sonnet 5.6", Amazon Bedrock model card (21 December 2026; fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-6.html](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-6.html)
14. AWS, "Document history for the Amazon Bedrock User Guide", entries of 23 November and 21 December 2026 (fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html](https://docs.aws.amazon.com/bedrock/latest/userguide/doc-history.html)
15. AWS, "Claude Managed Agents preview availability and limitations", Amazon Bedrock User Guide (fetched 2026-12-31): [https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-limitations.html](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-limitations.html)
16. GitHub Changelog, "Claude Opus 5.6 and Claude Sonnet 5.6 in GitHub Copilot" (21 December 2026): [https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)
17. Kiro, "Changelog", Claude Sonnet 5.6 entry (24 December 2026; fetched 2026-12-31): [https://kiro.dev/changelog/](https://kiro.dev/changelog/)
18. Artificial Analysis, "Claude Opus 5.6" model page, Intelligence Index v5.1.1 (independent benchmarker; fetched 2026-12-31): [https://artificialanalysis.ai/models/claude-opus-5-6](https://artificialanalysis.ai/models/claude-opus-5-6)
19. Anthropic, "Introducing Claude Fable 5.2 and Claude Mythos 5.2" (9 November 2026), for the earlier FrontierCode 2.0 figure: [https://www.anthropic.com/claude-fable-and-mythos-5-2](https://www.anthropic.com/claude-fable-and-mythos-5-2)
20. Anthropic, Claude changelog, "Claude Opus 5.6 and data retention" (21 December 2026, updated 22 December 2026; fetched 2027-01-01): [https://claude.com/changelog/claude-opus-5-6-data-retention](https://claude.com/changelog/claude-opus-5-6-data-retention)

## Further reading

- [Claude Opus 5.5 Launches at $4/$20, With Thinking Always On](/news/claude-opus-5-5/): the model Opus 5.6 replaces as the starting recommendation.
- [Claude Sonnet 5.5 Lands at $2/$10](/news/claude-sonnet-5-5/): the Sonnet that Sonnet 5.6 replaces.
- [Claude Fable 5.2 and Mythos 5.2](/news/claude-fable-5-2-mythos-5-2/): the other Covered Models, and the earlier EFS notes.
- [Claude API version 2026-10-21](/news/claude-api-version-2026-10-21/): the API version change that removed sampling parameters.
- [Claude and Anthropic](/tools/claude-anthropic/): the full lineup and access routes.
- [Claude Code](/tools/claude-code/): Anthropic's terminal coding agent.
- [Amazon Bedrock](/tools/amazon-bedrock/): the AWS model platform and its Claude lineup.
- [GitHub Copilot](/tools/github-copilot/): plans and model access.
- [Anthropic and OpenAI report weaknesses in internet cryptography](/news/ai-found-cryptography-weaknesses/): the background to the stricter `"cryptanalysis"` refusals.
- [Anthropic's safety publications, December 2026](/news/anthropic-safety-publications-december-2026/): Anthropic's December safety work, including its plans on LLM pretraining research.
- [Model retirements, December 2026](/news/model-retirements-december-2026/): this run's lifecycle roundup.
- [AI agent security roundup, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): this run's agent security entry.
- [MCP, A2A and agent frameworks, December 2026](/news/mcp-a2a-agent-frameworks-december-2026/): this run's protocol and framework roundup.
- [OpenAI GPT-6.2 and GPT-6.3](/news/openai-gpt-6-2-gpt-6-3/): the OpenAI models in Anthropic's comparison table.
- [Gemini 4 Neon and Helium](/news/gemini-4-neon-and-helium/): the Google models in Anthropic's comparison table.
- [Claude changes, 21 to 31 December 2026](/news/claude-product-changes-late-december-2026/): the Claude Code advisor turn-off, the auto mode deadline and the other product changes after this launch.
