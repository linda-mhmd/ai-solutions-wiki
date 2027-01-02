---
title: "Google's Gemini Agent: One Agent for Work, Coworker Agents With Their Own Email"
description: "At Gemini at Work 2026 on 8 October, Google Cloud introduced the Gemini agent: a single agent for chat, tasks and code that spawns sub-agents, gives persistent coworker agents their own identity and email address, and routes work to Gemini or Claude models."
date: 2026-10-08
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-10-08
categories: [News]
tags: [google, gemini, ai-agents, enterprise, agent-identity, multi-agent, governance]
related:
  - tools/google-gemini
  - tools/meta-muse
  - news/gemini-4-argon
  - news/gemini-4-neon-and-helium
  - news/microsoft-copilot-autopilot
  - glossary/multi-agent-orchestration
---

Google Cloud CEO Thomas Kurian used the Gemini at Work 2026 keynote on 8 October to introduce **the Gemini agent**: one agent that answers questions, does knowledge work, creates media and writes and runs code, through one interface and one API. It arrived a month after Meta's consumer [Muse](/tools/meta-muse/) and nine days after OpenAI's dots, and it is aimed squarely at enterprises.

**Update, 31 December 2026:** On 9 December 2026 Thomas Kurian announced that Google is "rolling out global access to the Gemini agent for organizations of every size". It is "a phased global rollout across web and mobile, with a native desktop app coming soon". New self-service Google Workspace customers get it gradually, and existing Workspace customers over the following weeks. Personal and team "minis" are in preview: a team mini gets its own verified corporate identity, an address such as `name@agents.yourcompany.com` and a Workspace account, with no default access to private email, chats or files. Google says the agent is tuned for Gemini 4 Neon and routes across Gemini 4 Argon and Gemini 4 Hydrogen; Google's Helium launch post of 18 December then made Helium the agent's default model. Administrators can opt in to Claude Opus 5.5 and Claude Sonnet 5.5 on Google Cloud, with OpenAI models "rolling out inside the Gemini agent in preview next week", that is, the week after 9 December, with no exact date. The editions named are Team Standard, with a 30-day free trial for up to 5 seats, Team Premium, Enterprise and pay-as-you-go. The post publishes no prices and no country or language list, and it does not use the words "general availability". See [Gemini 4 Neon and Gemini Helium](/news/gemini-4-neon-and-helium/).

## What is actually different

**Sub-agents and coworker agents.** For a multi-step job, Gemini creates temporary, job-specific sub-agents, each with its own identity, and coordinates them in parallel or in sequence over hours or days. **Coworker agents** are the persistent version: an agent with a defined role, its own storage, access only to the context a team gives it, and its own identity, including an `@agents.company.com` email address. In Google Workspace a coworker agent gets a full account with email, calendar, Drive and a directory entry, can be @mentioned in Chat, and suggests edits in Docs under its own name in version history.

**Model choice, including Claude.** Gemini routes each job to the model it judges best. Google says that today includes Gemini models and Anthropic's Claude models, with other private and open models planned. A "Smart Routing" option picks the cheapest model that meets the bar.

**Memory, in four kinds.** Google names session, semantic, procedural (including skills the agent writes for itself) and episodic memory, with one memory and personalisation graph across devices.

**Reach.** Web, iOS, Android, Windows, Mac, the command line, Workspace, Microsoft 365 and Slack, plus a headless mode for embedding in other apps. Connectors cover Confluence, Jira, Salesforce, ServiceNow, BigQuery, Databricks, Snowflake, Postgres and more, and any MCP server.

**Governance.** Each agent has a cryptographically attested identity with least-privilege permissions approved by security administrators; every action is logged against the agent, not a person; agents run in an **Agent Sandbox** with their own network boundary; and an **Agent Gateway** acts as a policy firewall for all agent traffic. Spend caps can pause a project's agent when its budget is hit.

**What Google did not say.** The keynote post gives no pricing, no general-availability date and no regional availability for the agent itself. Launch coverage describes it as a private preview for enterprise customers. Industry versions for financial services and legal are in preview; government, healthcare and retail are "coming soon". **Update, 31 December 2026:** Since 9 December the agent is in a phased global rollout, so "private preview" no longer describes it. Prices are still not published.

## Why it matters for builders

The identity model is the real news. An agent with its own mailbox, calendar, directory entry and audit trail is treated as a member of staff rather than as a feature of someone's account, which is what security teams have been asking for: you can scope it, review its access and revoke it like a service account. It is the opposite design choice to Muse, which acts *as you* inside your accounts. Microsoft's [Copilot Autopilot](/news/microsoft-copilot-autopilot/) went the same way as Google in September. Expect "does the agent have its own identity?" to become a standard procurement question.

The Claude routing is also worth noting. Google's flagship agent product sends some work to a competitor's models, which says a lot about how much model choice now matters to enterprise buyers, and it means data-processing reviews have to cover more than one model provider behind a single product.

For EU teams: nothing announced is generally available yet, so there is no residency or regional detail to plan against. Ask for it before any pilot. **Update, 1 January 2027:** The first half of this no longer holds: since 9 December the agent has been in "a phased global rollout across web and mobile", so it is more than an announcement, although Google's post does not use the words "general availability". The second half does: the post names no countries, regions or languages, and it promises "additional residency and compliance controls for regulated industries expanding in early 2027", with no detail yet, so the advice to ask before a pilot stands.

## Sources

- Google Cloud, "Welcome to Gemini at Work 2026: Introducing the Gemini agent", Thomas Kurian (8 October 2026): https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
- TechCrunch, "Google brings agentic AI to Gemini, starting with businesses" (8 October 2026), secondary, for preview status: https://techcrunch.com/2026/10/08/google-brings-agentic-ai-to-gemini-starting-with-businesses/
- Google Cloud, "Scaling the Gemini agent for every business", Thomas Kurian (9 December 2026, rechecked 1 January 2027): https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent
- Google, "Introducing Gemini Helium", Koray Kavukcuoglu (18 December 2026, updated 23 December 2026), for Helium as the agent's default model: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/

## Further reading

- [Meta Muse, explained in full](/tools/meta-muse/): the consumer agent, with a comparison of Muse, dots, Gemini and Cowork.
- [Gemini 4 Argon](/news/gemini-4-argon/): the frontier model Google names as the agent's reasoning tier.
- [Microsoft Copilot Autopilot](/news/microsoft-copilot-autopilot/): Microsoft's agents with their own identity.
- [Multi-agent orchestration](/glossary/multi-agent-orchestration/): the pattern behind sub-agents.
