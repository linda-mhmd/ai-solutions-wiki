---
title: "Claude Code vs Cursor vs Codex"
description: "A neutral 2026 comparison of three AI coding tools: Anthropic's Claude Code, the Cursor IDE (since 30 November 2026 the Grok Build desktop app), and OpenAI Codex, covering interface, models, pricing, and best use."
date: 2026-06-25
tags: ["comparison", "ai-coding", "claude-code", "cursor", "codex", "developer-tools"]
lastmod: 2026-12-31
last_updated: 2026-12-31
last_verified: 2026-09-25
---

<figure class="bz-figure">
  <img src="/img/dark-cherry/terminal-interface.png" alt="A dark industrial terminal with a glowing red screen, suggesting a command-line coding session." loading="lazy">
  <figcaption>All three tools wrap a large language model around your codebase. The difference is where you sit while it works.</figcaption>
</figure>

Claude Code, Cursor, and OpenAI Codex are three of the most widely used AI coding tools in 2026. Each pairs a frontier large language model with your repository so it can read files, write code, run commands, and complete multi-step tasks. They differ in where the work happens: Claude Code lives in the terminal, Cursor is a full code editor, and Codex spans a command-line tool, an editor extension, and a cloud agent. This page explains what each one is, how it works, what it costs, and when to choose it.

## What each tool is

**Claude Code** is Anthropic's agentic coding tool. It started as a command-line program that runs in your terminal, reads your codebase, edits files, and runs shell commands. It now also ships as a Visual Studio Code extension, a desktop app, and a browser surface that runs sessions in Anthropic-hosted cloud environments, all built on the same underlying engine. On 17 September 2026 Anthropic relaunched Claude Code projects in beta for selected Pro and Max users: a coordinator splits a goal into parallel threads, each a full cloud session on its own branch (see [Claude Code relaunches projects as parallel cloud threads](/news/claude-code-projects-cloud-threads/)). Claude Code uses Anthropic's Claude models and supports the Model Context Protocol, subagents, and hooks for extending its behaviour.

**Cursor** is an AI-native code editor, a fork of Visual Studio Code that Anysphere built. On 30 November 2026 SpaceX's Grok site announced that "Cursor becomes the Grok Build desktop app". The same post says "In August, SpaceX completed its acquisition of Cursor", and gives no price, no terms and no exact closing date. It adds that "the IDE, your agent sessions, and third-party models all work as they did before." You write and edit code inside the editor itself, and the AI features sit alongside the file tree, the diff view, and the integrated terminal. Grok Build does not lock you to one model. Its docs list models from Anthropic (including Claude Sonnet 5.6 and Opus 5.6), Google, Meta (Muse Ember 1.1 and Muse Wonder), OpenAI and SpaceXSI, plus its own Composer 2.5, which Cursor described in September 2026 as tuned for low-latency edits and codebase-wide search; the Grok Build docs do not repeat that description. On new plans, Grok 4.5 to 4.7 and Composer 2.5 draw on "a weekly pool of usage for included models, shared across Grok and Grok Build". Third-party models are not in the pool: "on Premium and above" they are billed at API list price from prepaid credit, and "Plus and Free don't include third-party models." The old Cursor plans (Pro, Pro+, Ultra, Start, and Teams Standard and Premium seats) are now legacy plans: "They keep working as they are, with two monthly usage pools and on-demand usage." The post asked anyone who tags @Cursor in Slack, GitHub, Linear, Jira or other apps to switch to @Build starting 7 December 2026. See [Cursor is now Grok Build](/news/cursor-becomes-grok-build/).

**OpenAI Codex** is OpenAI's coding agent. It is an umbrella over several surfaces that share one account and one underlying model: a terminal CLI (open source, Apache-2.0 licensed), extensions for VS Code and JetBrains IDEs, a cloud agent inside ChatGPT, a macOS desktop app, and a GitHub bot. The cloud agent provisions a sandboxed environment, clones your repository, and works a task while you do other things.

## How each one works

The three tools follow the same broad loop: read the code, plan, edit, run, and check. Where they differ is the interface and how much runs locally versus in the cloud.

<div class="bz-flow">
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 1</span><span class="bz-flow-step-name">Read context</span><span class="bz-flow-step-desc">The tool indexes or scans your repository to understand the code.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 2</span><span class="bz-flow-step-name">Plan</span><span class="bz-flow-step-desc">The model breaks the task into steps, sometimes shown to you first.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 3</span><span class="bz-flow-step-name">Edit and run</span><span class="bz-flow-step-desc">It changes files, runs tests, and executes shell commands.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 4</span><span class="bz-flow-step-name">Review</span><span class="bz-flow-step-desc">You inspect the diff and approve, reject, or ask for changes.</span></div>
</div>

Claude Code runs this loop locally against your working directory, with the terminal or the VS Code panel as the control surface. Cursor runs it inside the editor, so the diff and the file you are editing are the same view. Codex can run it locally through its CLI or extension, or hand the whole task to a cloud sandbox and return a pull request. This is the core trade-off: a local agent keeps your code on your machine and gives you tight control, while a cloud agent lets you delegate long-running work and run several tasks in parallel.

## Side-by-side comparison

| | Claude Code | Cursor | OpenAI Codex |
|---|---|---|---|
| **What it is** | Agentic coding tool from Anthropic | AI-native code editor, now the Grok Build desktop app from SpaceX | Coding agent from OpenAI |
| **Interface** | Terminal CLI, VS Code extension, desktop, browser | Full code editor (VS Code fork) | CLI, IDE extension, cloud agent, desktop app, GitHub bot |
| **Where work runs** | Local working directory, or Anthropic cloud sessions | Local editor, or Grok Build Cloud Agents | Local or cloud sandbox |
| **Model support** | Anthropic Claude models | Multiple: Claude, GPT, Gemini, Grok, Muse, own Composer model (third-party models on Premium and above) | OpenAI GPT models |
| **Extensibility** | Model Context Protocol, subagents, hooks | MCP, model switching per request | MCP, structured agent commands |
| **Pricing model** | Flat Claude subscription or pay-as-you-go API | Grok subscription with one weekly pool for Grok and Composer models; third-party models from prepaid credit | Included with ChatGPT plan, or pay-as-you-go API |
| **Entry price** | Pro at €20 (about $20) per month | Free Grok plan with limited Grok Build agent requests; Plus at $8 per month without third-party models; Premium at $30 per month (US list prices) | Bundled with ChatGPT Plus from €20 (about $20) per month |
| **Best for** | Deep multi-file work in the terminal | Everyday coding with a visual editor | Delegating background and parallel tasks |

Prices are converted from US dollar list prices and rounded. Check each vendor's pricing page for current figures and regional VAT.

## Pricing in detail

**Claude Code** is billed through your Claude plan or an API account. The Pro plan is about $20 per month and suits a few hours of use per day. Max is $100 per month, "with five times Pro's usage every five hours and every week". Ultra, called Max 20x until 30 October 2026, is $200 per month on the web and "includes 10 times the Pro plan's usage every week", with no five-hour limit for verified accounts and a separate weekly limit for Fable. Anthropic's pages do not explain how the old "20x" figure relates to the new weekly "10 times" figure. Anthropic's Help Center says Pro and Max have "a five-hour session limit and a weekly limit", while Ultra has a weekly limit and no five-hour limit for verified accounts. Heavy teams can instead pay per token through the Anthropic API.

**Cursor** (now Grok Build) sells new seats as Grok subscriptions. On 31 December 2026, grok.com/pricing, where cursor.com/pricing now redirects, lists Free at $0, Plus at $8, Premium at $30, Super at $100 and Ultra at $200 per month. The Premium, Super and Ultra cards say "Third-party models in Grok Build are billed separately", and the docs say Plus and Free do not include third-party models. The Grok Build docs say a team member gets "a Premium, Super, or Ultra seat at the same price and with the same weekly usage as the matching individual plan". The pricing page sends Enterprise buyers to sales. The Cursor plans described next were the price list until 30 November 2026; the paid ones now continue as legacy plans for existing customers. Cursor had six main tiers, plus a lower-priced Start plan for developers in India. Hobby is free with limited completions and agent requests. Pro is about $20 per month and includes two monthly usage pools (a larger one for Cursor's own Composer and Grok models, and one for third-party models billed at their API price), frontier model access, and cloud agents. Pro+ is about $60 per month with more credits, and Ultra is about $200 per month for the heaviest individual use. Teams is about $40 per user per month with central billing and admin controls, and Enterprise is custom-priced.

**Codex** has no separate price for the assistant. Access is bundled with ChatGPT plans (Free, Plus, Pro, Business, Enterprise), with usage limits that scale by tier. Since 14 December 2026, on Plus, Pro and Business, "ChatGPT and Codex now share a usage allowance", rolling out on the web, desktop and mobile; the changelog entry gives no size for the allowance. Codex CLI 0.177.3 (11 December 2026) made GPT-6.3 Astra "the default model in the bundled catalog" and made it available on Amazon Bedrock and Google Vertex AI, and 0.178.0 (15 December) made new chats default to GPT-6.3 Astra for eligible accounts with no model configured. Codex CLI 0.175.0 (9 December) removed the legacy `codex cloud` and `codex apply` commands; use `codex exec --cloud` for non-interactive cloud runs. The open-source Codex CLI can also authenticate against an API key, in which case you pay standard GPT token rates. OpenAI has indicated that heavy Codex use can average roughly $100 to $200 per developer per month, with wide variance by workload.

## Strengths and weaknesses

**Claude Code.** Strengths: strong performance on multi-file reasoning, full and reliable use of its large context window, and deep terminal control with scripting, subagents, and hooks. It is the natural fit for engineers who live in the command line. Weaknesses: it is tied to Anthropic models, so you cannot switch providers, and the terminal-first design has a steeper learning curve than a graphical editor for newcomers.

**Cursor (Grok Build).** Strengths: a familiar editor experience, model flexibility (you can pick Claude, GPT, Gemini, Grok, Muse or Composer per request, with third-party models on Premium and above), and codebase-wide semantic search built in. It lowers the barrier for developers who want AI inside an IDE they already know. Weaknesses: on the new plans only Grok and Composer models draw on the weekly pool, while Claude, GPT, Gemini and other third-party models are billed at API list price from prepaid credit, so heavy agent use on them can be expensive and harder to predict, and routing across many models means behaviour can vary depending on which model you select.

**Codex.** Strengths: multiple surfaces under one account, an open-source CLI, and a cloud agent that runs long tasks and parallel work without tying up your machine. Token efficiency on equivalent tasks can keep API bills lower. Weaknesses: it is limited to OpenAI models, and the spread of surfaces (CLI, IDE, cloud, app, GitHub) can be confusing until you settle on one workflow.

## When to use which

Choose **Claude Code** when your work is deep, multi-file editing and you are comfortable in the terminal. It rewards engineers who want to script the agent, isolate context with subagents, and keep the whole loop on their own machine, with cloud sessions available when you want to hand work off.

Choose **Cursor** when you want AI assistance inside a full editor and value the ability to switch between models. It suits day-to-day coding where you stay in one window and want autocomplete, refactors, and an agent in the same view.

Choose **Codex** when you want to delegate work to a cloud agent or run several tasks in parallel, especially if your team already pays for ChatGPT. It fits background tasks, automated pull requests, and workflows that hand off between local and cloud surfaces.

Whichever you pick, treat plugins and extensions as code you are choosing to run. In September 2026 researchers disclosed Plugin4Shell, a zero-click flaw in how Claude Code, Codex, GitHub Copilot and Gemini CLI handled marketplace-pinned plugin commits; Anthropic and OpenAI patched their tools (see [Plugin4Shell](/news/plugin4shell-coding-agents-rce/)).

Many teams use more than one. A common pattern is Cursor for interactive editing, a terminal agent for heavy refactors, and a cloud agent for queued background tasks. All three are [AI agents](/glossary/ai-agents/) that run [agentic loops](/glossary/agentic-loops/) over your code, so the underlying mechanics are similar even when the surfaces differ.

## Further reading

- [The LLM landscape in 2026](/comparisons/llm-landscape-2026/): how the models behind these tools compare
- [What are AI agents?](/glossary/ai-agents/): the concept these coding tools are built on
- [Agentic loops](/glossary/agentic-loops/): the read-plan-edit-run cycle explained
- [Claude Code product page](https://claude.com/product/claude-code): Anthropic's official overview
- [Grok Build documentation](https://docs.grok.com/build): the former Cursor docs (cursor.com/docs now redirects here) and model list
- [OpenAI Codex](https://openai.com/codex/): OpenAI's official Codex page

## Sources

- [Claude Code overview, Anthropic](https://code.claude.com/docs/en/overview)
- [Claude Code product page, Anthropic](https://claude.com/product/claude-code)
- [Plans and pricing, Anthropic](https://claude.com/pricing)
- [What is the Max plan, Anthropic Help Center](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)
- [Models and pricing, Cursor Docs (usage pools, Composer 2.5, Grok 4.7), checked 25 September 2026](https://cursor.com/docs/models-and-pricing); this address now redirects to the Grok Build docs below
- [Cursor is now Grok Build, Grok (30 November 2026)](https://grok.com/news/cursor-is-now-grok-build)
- [Grok pricing, fetched 31 December 2026 and 1 January 2027](https://grok.com/pricing)
- [Models and pricing, Grok Build docs (new plans, legacy plans, usage pools, model list, team seats), fetched 31 December 2026 and 1 January 2027](https://docs.grok.com/build/agents-window/models-and-pricing)
- [The Max 20x plan is now called Ultra, Claude changelog (30 October 2026)](https://claude.com/changelog/ultra-plan)
- [What is the Ultra plan, Anthropic Help Center, fetched 31 December 2026](https://support.claude.com/en/articles/17728952)
- [Use Claude Code with your Pro, Max, or Ultra plan, Anthropic Help Center, fetched 1 January 2027](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan)
- [ChatGPT and Codex changelog, entries of 9, 11, 14 and 15 December 2026, fetched 31 December 2026](https://learn.chatgpt.com/docs/changelog); developers.openai.com/codex/changelog redirects here
- [Codex, OpenAI](https://openai.com/codex/)
- [Introducing the Codex app, OpenAI](https://openai.com/index/introducing-the-codex-app/)
- [Codex CLI repository, OpenAI on GitHub](https://github.com/openai/codex)
- [Using Codex with your ChatGPT plan, OpenAI Help Center](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
