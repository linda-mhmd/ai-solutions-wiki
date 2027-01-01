---
title: "Claude Code - Anthropic's Terminal Coding Agent"
description: "Claude Code is Anthropic's agentic coding tool that lives in your terminal and IDE, edits and runs real code, and is included with a Pro, Max or Ultra subscription or billed through the API."
date: 2026-06-25
categories: [Tools]
tags: ["ai-ml", "claude", "claude-code", "coding-agent", "developer-tools", "cli"]
tool_category: "AI"
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-09-25
---

<figure class="bz-figure">
  <img src="/img/dark-cherry/terminal-interface.png" alt="A dark industrial terminal glowing with a red screen, representing a command-line coding agent that works inside your shell." loading="lazy">
  <figcaption>Claude Code lives where developers already work: the terminal and the IDE, talking straight to the model with no extra backend in between.</figcaption>
</figure>

Claude Code is Anthropic's agentic coding tool. It runs in your terminal, reads your whole project, and edits files, runs commands, and works through multi-step tasks while you watch. It solves the problem of context-switching between a chat window and your editor: instead of copying snippets back and forth, you hand Claude Code a task in plain language and it works directly in your repository. It is the same agentic engine that powers [Claude Cowork](/tools/claude-cowork/) for knowledge work, pointed at code.

## Where it lives

Claude Code is primarily a program you run on your own machine, and it connects straight to the Claude model API with no backend server or remote code index in between. It can also run as a cloud session on Anthropic-managed infrastructure (or your organization's self-hosted environment), started from the browser, phone, desktop app, or terminal; cloud sessions are available on Pro, Max, Ultra and Team plans and for Enterprise seats that include Claude Code.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Where you run it</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Terminal</span>
      <span class="bz-arch-chip">VS Code and forks</span>
      <span class="bz-arch-chip">Cursor</span>
      <span class="bz-arch-chip">JetBrains (IntelliJ, PyCharm)</span>
      <span class="bz-arch-chip">GitHub Actions</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">The agent</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Claude Code</span>
      <span class="bz-arch-chip-note">Plans a task, edits files, runs commands, checks the result</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">The model</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Claude Opus 5.6</span>
      <span class="bz-arch-chip">Claude Sonnet 5.6</span>
      <span class="bz-arch-chip">Claude Fable 5.2</span>
      <span class="bz-arch-chip-note">Reached directly over the API, no remote index</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Your environment</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Local files and git</span>
      <span class="bz-arch-chip">Shell commands</span>
      <span class="bz-arch-chip">MCP tools and servers</span>
    </div>
  </div>
</div>

## Install it

Anthropic's recommended install is the native installer, which updates itself in the background. Homebrew (`brew install --cask claude-code`), WinGet (`winget install Anthropic.ClaudeCode`), Linux package managers, and npm (`npm install -g @anthropic-ai/claude-code`) are also supported. Once installed, it runs inside any project directory.

```bash
# Install once (macOS, Linux, WSL)
curl -fsSL https://claude.ai/install.sh | bash

# Start an interactive session in your project
cd my-project
claude
```

## What it is for

Once a session is open, you describe work in plain language and Claude Code carries it out across your files.

```text
> explain how authentication flows through this codebase
> fix the failing test in tests/login.spec.ts, then run the suite
> add a rate limiter to the /api/upload route and update the docs
```

For automation and scripting, the headless mode runs a one-shot task and prints the result, which is useful in CI and shell pipelines.

```bash
# Headless: run a single task and print the output
claude -p "summarize the changes in the last 5 commits"
```

A typical task moves through the same loop every time, which is what makes it an [agentic loop](/glossary/agentic-loops/) rather than a single answer.

<div class="bz-flow">
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 1</span><span class="bz-flow-step-name">Describe</span><span class="bz-flow-step-desc">You hand Claude Code a task in plain language inside your project.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 2</span><span class="bz-flow-step-name">Plan</span><span class="bz-flow-step-desc">It reads the relevant files and breaks the work into concrete steps.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 3</span><span class="bz-flow-step-name">Act</span><span class="bz-flow-step-desc">It edits files and runs commands, asking before risky actions.</span></div>
  <div class="bz-flow-arrow">&rarr;</div>
  <div class="bz-flow-step"><span class="bz-flow-step-tag">Step 4</span><span class="bz-flow-step-name">Check</span><span class="bz-flow-step-desc">It runs tests or builds, reads the output, and fixes what broke.</span></div>
</div>

## Recent changes

- **Projects as multi-agent cloud threads (17 September 2026).** Anthropic relaunched Projects in Claude Code as a way to run several agents under one goal. A coordinator scopes the request and delegates it to parallel **threads**; each thread is a full Claude Code **cloud session working on its own git branch and copy of the repo**, and can split its work further with subagents. Where threads touch the same code, the overlap surfaces as an ordinary merge conflict. Threads run in the cloud at launch, with local tools and code support described as coming soon. It is a beta for select Pro and Max subscribers (Team and Enterprise later), and Anthropic warns that because every thread is a full session, projects reach usage limits faster. This is distinct from the older claude.ai Projects workspaces. Unlike the local terminal flow shown above, this mode runs on Anthropic's infrastructure rather than your machine. See [Claude Code relaunches Projects as coordinated parallel cloud threads](/news/claude-code-projects-cloud-threads/).
- **Claude Opus 5.5 (22 September 2026).** The new Opus model is available in Claude Code, including fast mode (up to 2.5x faster output at $8/$40 per million tokens on API billing). See [Claude Opus 5.5 launches at $4/$20, with thinking always on](/news/claude-opus-5-5/) and [Claude by Anthropic](/tools/claude-anthropic/) for the full lineup and pricing.
- **Plugin4Shell (disclosed 17-18 September 2026).** AIR Security disclosed a zero-click remote-code-execution flaw affecting Claude Code, OpenAI Codex, GitHub Copilot and Gemini CLI: an attacker who controls a plugin repository could create a branch named like the marketplace's pinned 40-character commit SHA, so the agent's background plugin update checked out malicious code while appearing to honour the pin. According to AIR, **Anthropic fixed it in Claude Code 2.1.179** (released 16 June 2026), and no in-the-wild exploitation is known. If you run an older build or install plugins from Bitbucket, GitLab or self-hosted marketplaces, update Claude Code and review which plugins auto-update. See [Plugin4Shell: a zero-click plugin flaw in coding agents](/news/plugin4shell-coding-agents-rce/). Anthropic's own advisory followed on 9 October 2026 as **GHSA-pq7j-f95f-qfcv / CVE-2026-86063** (High, CVSS 4.0 7.7 in Anthropic's advisory; the CVE record on NVD gives 7.5), and it says Claude Desktop's plugin install flow was affected too.
- **Security advisories disclosed in October 2026, all fixed in earlier releases.** Anthropic published four advisories that month. The minimum safe versions are the fixed versions they name, so a pinned Claude Code needs 2.1.251 or later:

  | Advisory | What | Severity (Anthropic) | Fixed in |
  |---|---|---|---|
  | GHSA-5xjx-9qx6-jcrv / CVE-2026-88968 (26 Oct) | TOCTOU race in the Edit tool: on macOS, a process inside Claude Code's Bash sandbox could swap an in-workspace parent directory for a symlink after validation, so the unsandboxed Edit tool overwrote a user-writable file outside the workspace. Exploiting it required running attacker-controlled code inside the sandbox, such as through a malicious repository or dependency script (CWE-59, CWE-367) | High, CVSS 4.0 7.7 | Claude Code 2.1.251 (published to npm on 28 August 2026) |
  | GHSA-pq7j-f95f-qfcv / CVE-2026-86063 (9 Oct) | Plugin commit SHA pin bypass, Claude Code and Claude Desktop (CWE-494, CWE-829) | High, CVSS 4.0 7.7 | Claude Code 2.1.179 |
  | GHSA-4p2j-qj3c-6x84 / CVE-2026-88066 (13 Oct) | Claude Desktop on Windows ran `git.exe` without an absolute path, so a `git.exe` planted in a project directory ran when the project was opened (CWE-427) | High, CVSS 4.0 7.5 | Claude Desktop 1.8089.0 |
  | GHSA-5j29-h97v-84ch / CVE-2026-103435 (5 Oct) | Write-time symlink following (TOCTOU): a path checked at permission time was re-resolved at write time, so an attacker with write access to a shared workspace could redirect a write outside the project (CWE-22, CWE-61, CWE-367) | High, CVSS 4.0 7.7 | Claude Code 2.1.129 |

  Each advisory says users on standard auto-update have received the fix. If you pin versions or update by hand, check that you are at or above these. The [October 2026 agent security roundup](/news/ai-agent-security-roundup-october-2026/) covers all four alongside the MCP SDK and framework advisories, the 26 October one in a dated update. The repository lists no newer Claude Code advisory up to 31 December 2026. The changelog lists one later security fix without an advisory: 2.1.325 (13 November 2026) "Fixed a security issue in how zstd-compressed responses are decoded". Separately, 2.1.346 (11 December 2026) changed the sandbox on macOS and Linux "to keep Claude Code's own program read-only".
- **Standalone Claude Design closed (Claude Code 2.1.349, 16 December 2026).** Claude Code removed `/design-login`, `/design consent` and `/design revoke` "now that standalone Claude Design has closed", and `/design-sync` now publishes only to Design System artifacts. See [Claude Design](/tools/claude-design/).
- **Claude Opus 5.6 and Sonnet 5.6 become the defaults (Claude Code 2.1.354, 21 December 2026).** The changelog adds Opus 5.6 as "now the default Opus model on most plans and providers" and Sonnet 5.6 as the default Sonnet, both with 1M context, at $4/$20 and $2/$10 per million tokens. Four changes to check:
  - **Data retention.** 2.1.354 "Changed the default Opus to one that requires data retention, unless your organization is confirmed for zero data retention with it". To stay on Opus 5.5, set `ANTHROPIC_DEFAULT_OPUS_MODEL`.
  - **Enterprise.** "On Enterprise plans, Opus 5.6 and Sonnet 5.6 are off at first, and an admin can turn them on"; until then "the default stays on Opus 5.5 for now".
  - **Effort.** Effort starts at `medium` on both models, and "a level or auto-compact window you saved for Opus 5.5 or Sonnet 5.5 doesn't carry over".
  - **Thinking.** A breaking change: "Sonnet 5.6 gives an error if `CLAUDE_CODE_EXTRA_BODY` sets thinking to `disabled` or `between_tools`"; drop that setting or pin Sonnet 5.5.

  Provider details from the same release: the default model on Microsoft Foundry becomes Sonnet 5.6, the new models are not yet on Amazon Bedrock's `bedrock-mantle` endpoint, and fast mode for Opus 5.6 runs on Google Cloud. Anthropic's release post says Sonnet 5.6 "costs around 10% more at default levels in Claude Code". On 31 December 2026 npm listed 2.1.358 as `latest` and 2.1.352 as `stable`. See [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/) and [Claude by Anthropic](/tools/claude-anthropic/) for the API side.
- **The advisor turns off, and auto mode needs server-side checks (announced 18 and 21 December 2026).** The advisor turns off on 5 January 2027 (UTC) for Claude subscriptions and Anthropic Console accounts, in the CLI, Claude Desktop and VS Code. On 20 January 2027 it turns off for Enterprise organisations billed through AWS Marketplace, and on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) with 2.1.353 or later. Anthropic's reason: "most tasks no longer need a second model's input." `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` keeps it "for now" (2.1.353 or later), and its calls count toward plan limits or are billed. From 16 February 2027 auto mode "will require server-side safety checks, and client-side checks will stop working". To keep it, Anthropic lists Claude Code 2.1.345 or later, Claude Desktop 19.9903.1 or later, gateways that pass requests and responses through unchanged, Agent SDK 0.3.345 (TypeScript) or 0.2.192 (Python) or later, the GitHub Action at `@v1` or v1.0.298 or later, and removing `CLAUDE_CODE_AUTO_MODE_SERVER=0` on self-hosted runners. Otherwise, Anthropic warns, CI jobs and runners "may fail, in some cases without a clear error." See [Claude changes, late December 2026](/news/claude-product-changes-late-december-2026/).
- **Titles sent to a fraud vendor (disclosed at the turn of 2027).** Anthropic says Claude Code on the web (January to May 2026) and Claude Code in Claude Desktop (January to December 2026) were among the surfaces that sent chat, project and artifact titles to its fraud-prevention vendor Sift. Anthropic says no titles were sent from Claude Code in the terminal, and that its separate device-check test in Claude Desktop (15 to 27 December) never ran there either. See [the Sift entry](/news/anthropic-sift-chat-titles-disclosure/).

## Which subscription you need

Claude Code is covered by a normal Claude subscription, so you do not pay separately for the chat apps and the coding agent.

- **Pro** (about 19 EUR per month, listed at 20 US dollars): includes Claude Code in the terminal and in supported IDEs, alongside the web, desktop, and mobile apps on one subscription.
- **Max** (about 92 EUR per month, listed at 100 US dollars): the same access with five times Pro's usage every five hours and every week, and priority access to new models.
- **Ultra** (about 185 EUR per month, listed at 200 US dollars on the web): the plan called Max 20x until 30 October 2026, renamed with no price change. Anthropic describes it as "10 times the Pro plan's usage every week", with no five-hour limit for verified accounts and a separate weekly limit for Fable. Anthropic's pages do not explain how the old "20x" figure relates to the new weekly "10 times" figure.
- **Team Premium and Enterprise**: Claude Code for organizations, with admin controls and billing.
- **API**: pay-per-token billing for automation, through a Claude Console organization and an API key.

Programmatic use on a subscription counts against the plan. Anthropic's Help Center says that when you are signed in with your Claude plan, the Claude Agent SDK and `claude -p` "still draw from your subscription limits". In an update dated 7 October 2026 it says Max, Ultra and Team plans now include monthly API credits, which cover the Agent SDK and `claude -p` "when you run them with an API key from your linked Claude Console organization". Anthropic's API docs give the amounts, $100 a month on Max, $200 on Ultra and up to $500 pooled on Team, and list the Claude API, Claude Managed Agents and the Claude Agent SDK as covered and Claude Code as not covered. That page does not mention `claude -p`.

**Correction, 1 January 2027:** This page said that since 15 June 2026 programmatic use drew from a separate monthly Agent SDK credit at standard API rates. Anthropic's Help Center notice dated 15 June 2026 says that announced change was paused, and that "Claude Agent SDK, `claude -p`, and third-party app usage still draw from your subscription limits."

## The Claude product family

Claude Code is one of several products built on the same models. They differ mainly in where they run and what they produce.

| | Where it lives | What it is for | Plan needed |
|---|---|---|---|
| **[Claude Code](/tools/claude-code/)** | Terminal and IDEs | Editing, running, and shipping code | Pro, Max, Ultra, Team Premium, or API |
| **[Claude Design](/tools/claude-design/)** | Inside Claude conversations, as an artifact type (the standalone claude.ai/design site closed on 14 December 2026) | Designing UI and documents as HTML | Every plan, Free included |
| **[Claude Cowork](/tools/claude-cowork/)** | Claude app (desktop, and since September 2026 web and mobile) | Autonomous multi-step knowledge work | Paid plans (Pro and Max first for the merged app) |
| **[Claude apps and API](/tools/claude-anthropic/)** | Web, mobile, desktop, API | Chat, analysis, building on the model | Free and up |

## When not to use it

- **You do not write or run code.** For document and file work without a terminal, [Claude Cowork](/tools/claude-cowork/) fits better.
- **You want a chat answer, not file edits.** The [Claude apps](/tools/claude-anthropic/) are the lighter choice for questions and drafting.
- **You need a visual prototype.** [Claude Design](/tools/claude-design/) produces editable interface and document layouts; Claude Code produces working code.
- **Your budget is strict and usage is heavy.** Watch the plan limits, since large agent runs consume usage quickly, and runs with an API key bill at API rates.

## Further reading

- [AI agent security roundup, October 2026](/news/ai-agent-security-roundup-october-2026/): the Claude Code and Claude Desktop advisories in context

- [Claude Cowork](/tools/claude-cowork/): the same agent architecture for knowledge work instead of code
- [Claude Design](/tools/claude-design/): turning conversation into editable HTML and document layouts
- [Claude by Anthropic](/tools/claude-anthropic/): the models and apps underneath all of these products
- [Claude Code vs Cursor vs Codex](/comparisons/claude-code-vs-cursor-vs-codex/): how the leading coding agents compare
- [Agentic loops](/glossary/agentic-loops/): the plan, act, and check cycle behind agent coding tools
- [Claude Code by Anthropic (official product page)](https://claude.com/product/claude-code): features, supported IDEs, and setup
- [Set up Claude Code (Anthropic docs)](https://code.claude.com/docs/en/setup): install methods, release channels, and updates
- [Use Claude Code in the cloud (Anthropic docs)](https://code.claude.com/docs/en/claude-code-on-the-web): cloud sessions and plan availability
- [Use Claude Code with your Pro, Max, or Ultra plan (Anthropic Help Center, fetched 1 January 2027)](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan): what each plan covers
- [Use the Claude Agent SDK with your Claude plan (Anthropic Help Center, fetched 1 January 2027)](https://support.claude.com/en/articles/15036540): the 15 June 2026 pause, the 7 October 2026 API credits, and subscription limits for the Agent SDK and `claude -p`
- [API credits for Max, Ultra, and Team plans (Anthropic docs, fetched 1 January 2027)](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers): credit amounts and what they cover
- [Projects redesigned: from folder to conversation (Anthropic, 17 September 2026)](https://claude.com/blog/projects-redesigned): Anthropic's announcement of the Projects beta
- [Claude Code relaunches Projects to manage multiple AI agents in the cloud (The Verge, 17 September 2026)](https://www.theverge.com/ai-artificial-intelligence/997134/anthropic-claude-code-projects): threads, coordinator, and beta scope
- [Claude Code revamps projects so you can work and pay in parallel (The Register, 18 September 2026)](https://www.theregister.com/ai-and-ml/2026/09/18/claude-code-revamps-projects-so-you-can-work-and-pay-in-parallel/5297532): usage-limit warning and plan availability
- [Introducing Claude Opus 5.5 (Anthropic, 22 September 2026)](https://www.anthropic.com/claude-opus-5-5): the new Opus model and fast mode in Claude Code
- [Critical flaw in Claude Code, OpenAI Codex, GitHub Copilot and Gemini CLI (heise, 21 September 2026)](https://www.heise.de/en/news/Critical-flaw-in-Claude-Code-OpenAI-Codex-GitHub-Copilot-and-Gemini-CLI-11460259.html): Plugin4Shell and the Claude Code 2.1.179 fix
- [Plugin4Shell zero-click RCE hits Claude Code, Codex, Copilot and Gemini CLI (Cyber Security News, 18 September 2026)](https://cybersecuritynews.com/plugin4shell-zero-click-rce/): technical details of the SHA-pinning bypass
- [GHSA-pq7j-f95f-qfcv, Anthropic, 9 October 2026](https://github.com/anthropics/claude-code/security/advisories/GHSA-pq7j-f95f-qfcv): plugin SHA pin bypass, fixed in 2.1.179, Claude Desktop also affected
- [GHSA-4p2j-qj3c-6x84, Anthropic, 13 October 2026](https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84): Claude Desktop for Windows `git.exe` search path, fixed in 1.8089.0
- [GHSA-5j29-h97v-84ch, Anthropic, 5 October 2026](https://github.com/anthropics/claude-code/security/advisories/GHSA-5j29-h97v-84ch): symlink TOCTOU file write, fixed in 2.1.129
- [GHSA-5xjx-9qx6-jcrv, Anthropic, 26 October 2026](https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv): Edit tool TOCTOU race on macOS, fixed in 2.1.251
- [Claude Code CHANGELOG (Anthropic, fetched 31 December 2026)](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md): 2.1.325, 2.1.346, 2.1.349 and 2.1.354; publish dates from the [npm registry](https://www.npmjs.com/package/@anthropic-ai/claude-code)
- [Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (Anthropic, 21 December 2026)](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6): the new models and the Claude Code cost note
- [The experimental advisor in Claude Code turns off in January (Claude changelog, 21 December 2026)](https://claude.com/changelog/claude-code-advisor-turns-off-by-default) and [Escalate hard decisions with the advisor tool (Anthropic docs, fetched 1 January 2027)](https://code.claude.com/docs/en/advisor): the turn-off dates and the environment variable
- [Auto mode changes on February 16, 2027 (Claude changelog, 18 December 2026)](https://claude.com/changelog/auto-mode-changes-february-16): the versions and gateway rules for server-side checks
- [Chat titles and location data erroneously shared with our fraud prevention provider (Anthropic Help Center, page modified 1 January 2027, fetched 1 January 2027)](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider): the Claude Code surfaces and periods
- [Removing a fraud prevention test from Claude (Anthropic Help Center, page modified 29 December 2026, fetched 1 January 2027)](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude): which products the device test skipped
- [The Max 20x plan is now called Ultra (Claude changelog, 30 October 2026)](https://claude.com/changelog/ultra-plan) and [What is the Ultra plan? (Anthropic Help Center, fetched 31 December 2026)](https://support.claude.com/en/articles/17728952): Ultra and Max usage
- [Claude Design has moved into Claude (Claude changelog, 1 December 2026)](https://claude.com/changelog/claude-design-has-moved-into-claude): the closing of the standalone Design site
