---
title: "GitHub Copilot: AI Pair Programmer"
description: "GitHub Copilot is Microsoft's multi-model AI coding assistant for VS Code, JetBrains, Vim and GitHub.com: completions, chat, agents and PR review. Covers the model lineup and deprecation waves to December 2026, MAI Code 2, agentic autofix, billing, the Local harness, CVE-2026-132567 and Doe v. GitHub."
date: 2026-06-22
categories: [Tools]
tags: ["github-copilot", "ai-coding", "microsoft", "openai", "developer-tools", "ide", "code-completion", "pair-programming"]
tool_category: "Frontend"
related:
  - tools/cursor-ai
  - tools/openai-api
  - basics/what-is-github
  - basics/what-is-version-control
  - basics/what-is-vibe-coding
  - news/microsoft-mai-models
  - news/cursor-becomes-grok-build
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-12-31
---

GitHub Copilot is Microsoft's AI coding assistant, released publicly in 2022 and now the most widely deployed AI tool in enterprise software development. It is now a multi-model product. The model picker spans OpenAI (GPT-5.3-Codex, GPT-5.6 Luna and Sol, GPT-6 Astra, Sol and Luna, GPT-6.1 Sol and Terra, GPT-6.2 Astra and Sol, GPT-6.3 Astra), Anthropic (Claude Haiku 5.5, Sonnet 5, 5.5 and 5.6, Opus 5.5 and 5.6, Fable 5.1 and 5.2), Google (Gemini 4 Carbon, Hydrogen and Neon, Gemini Helium), SpaceXSI, formerly xAI (Grok 4.7), Moonshot AI (Kimi K3.1 Pro) and Microsoft's own MAI Code 2 and MAI Code 2 Flash, with an Auto mode that picks per prompt. GPT-Ada is in private preview for a select group of Business and Enterprise customers. The list follows GitHub's changelog and the model table in GitHub's plan documentation, both checked 31 December 2026. That table also still lists Claude Opus 4.8 and Claude Haiku 4.5, which GitHub keeps only for individual subscribers on annual plans, Claude Sonnet 4.6 on Pro and Pro+, and Grok 4.5, which GitHub deprecated on 19 October. See [Models and policy changes, November and December 2026](#models-and-policy-changes-november-and-december-2026) below. It is integrated directly into the editors and platforms developers already use: VS Code, JetBrains IDEs, Vim, Neovim, and GitHub.com. It generates inline code completions as you type, answers questions about your codebase in a chat sidebar, reviews pull requests, and in its Enterprise tier, understands the full context of your GitHub repositories.

The problem Copilot solves is friction at the implementation layer. A developer who knows what to build still spends significant time on boilerplate, remembering API signatures, writing tests for obvious cases, and translating intent into working syntax. Copilot compresses that gap by making the next line of code available before you have finished thinking about it.

<figure class="bz-figure">
  <img src="/img/juggling/juggler-brain-circuit-notext.png" alt="A silhouette juggler with a red and green circuit-brain pattern traced above their head: two intelligences coordinating, the human directing, the AI completing." loading="lazy">
  <figcaption>Copilot does not replace the developer. It handles the next line while you think about the next decision.</figcaption>
</figure>

## Integration stack

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Editor</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">VS Code</span>
      <span class="bz-arch-chip">JetBrains IDEs</span>
      <span class="bz-arch-chip">Vim / Neovim</span>
      <span class="bz-arch-chip">GitHub.com</span>
      <span class="bz-arch-chip">GitHub CLI</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Context</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Current file</span>
      <span class="bz-arch-chip">Open tabs</span>
      <span class="bz-arch-chip">Comments and docstrings</span>
      <span class="bz-arch-chip">Repository index (Enterprise)</span>
      <span class="bz-arch-chip-note">Enterprise tier indexes your full GitHub organisation for semantic search across all repos</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">AI Backend</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">GPT-6 / 6.1 / 6.2 / 6.3</span>
      <span class="bz-arch-chip">Claude Opus 5.6 / Sonnet 5.6 / Fable 5.2</span>
      <span class="bz-arch-chip">Gemini 4 Carbon / Hydrogen / Neon, Gemini Helium</span>
      <span class="bz-arch-chip">Grok 4.7</span>
      <span class="bz-arch-chip">Kimi K3.1 Pro</span>
      <span class="bz-arch-chip">MAI Code 2 / Code 2 Flash</span>
      <span class="bz-arch-chip-note">Users pick per session (plan-dependent); Business and Enterprise admins control availability through model policies</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Features</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Inline completion</span>
      <span class="bz-arch-chip">Copilot Chat</span>
      <span class="bz-arch-chip">CLI assistant</span>
      <span class="bz-arch-chip">PR review</span>
      <span class="bz-arch-chip">Cloud agent</span>
      <span class="bz-arch-chip">GitHub.com chat</span>
    </div>
  </div>
</div>

## Installation

### VS Code

1. Open the Extensions panel (`Cmd+Shift+X` on macOS, `Ctrl+Shift+X` on Windows/Linux).
2. Search for **GitHub Copilot** and install the extension published by GitHub.
3. Install **GitHub Copilot Chat** for the sidebar chat panel.
4. Sign in with your GitHub account when prompted.
5. Accept the inline suggestion that appears on your next keystroke with `Tab`.

### JetBrains IDEs (IntelliJ, PyCharm, WebStorm, etc.)

1. Open **Settings > Plugins > Marketplace**.
2. Search for **GitHub Copilot** and click Install.
3. Restart the IDE and sign in with your GitHub account from the status bar.

### Vim / Neovim

Using vim-plug:

```vim
Plug 'github/copilot.vim'
```

Then run `:PlugInstall` and authenticate:

```vim
:Copilot setup
```

Accept suggestions with `Tab`. Dismiss with `Ctrl+]`. Cycle through alternatives with `Alt+]` and `Alt+[`.

### GitHub CLI

```bash
gh extension install github/gh-copilot
gh copilot suggest "how do I find the process using port 3000"
gh copilot explain "git rebase -i HEAD~3"
```

---

## Core features

### Inline completion

Copilot predicts the next line, block, or function body as you type. The suggestion appears as grey ghost text. Press `Tab` to accept. Press `Esc` to dismiss. Press `Alt+]` to see the next suggestion if the first is not what you want.

Copilot is most accurate when you give it clear context:

- Write a comment describing what the function should do before the function signature.
- Name your functions and variables descriptively. `processUserPayment()` generates better completions than `doThing()`.
- Keep related code in open tabs. Copilot reads all open files for context.

Example: write this comment, then let Copilot complete the function:

```python
# Parse a JWT token without verification, return the payload as a dict.
# Raise ValueError if the token is malformed.
def decode_jwt_payload(token: str) -> dict:
```

Copilot generates the base64 decode, the JSON parse, and the error handling.

### Copilot Chat

The chat panel (sidebar in VS Code, tool window in JetBrains) accepts natural language questions about your code and slash commands that operate on selected text.

**Slash commands:**

| Command | What it does |
|---|---|
| `/explain` | Explains the selected code in plain English |
| `/fix` | Identifies and fixes the bug in the selection |
| `/tests` | Generates unit tests for the selected function or file |
| `/doc` | Writes a docstring for the selected function |
| `/simplify` | Rewrites the selection with less complexity |

**Example: `/explain` on a selected function**

> **You:** `/explain`
>
> **Copilot:** This function implements a debounce pattern. It returns a new function that delays calling the original function until `delay` milliseconds have passed since the last invocation. If the returned function is called again before the delay expires, the timer resets. This is typically used on input event handlers to avoid firing an API call on every keystroke.

**Example: `/fix` on a bug**

> **You:** `/fix`
>
> **Copilot:** The issue is on line 12: `user.permissions.includes(role)` will always return `false` because `permissions` is an array of objects, not strings. Change it to `user.permissions.some(p => p.role === role)`.

**Example: `/tests` for a utility function**

> **You:** `/tests`
>
> **Copilot:** Generates a full test suite with describe/it blocks covering the happy path, empty input, null input, boundary values, and the known edge case in line 8.

**Natural language requests:**

```
Add error handling to this fetch call. Use try/catch. Log the error with the URL and status code. Return null on failure instead of throwing.
```

Copilot rewrites the selected fetch call with the requested error handling in place.

### GitHub.com integration

On GitHub.com, open any repository and press `.` to open the web editor, or navigate to any file and use the Copilot button in the top right to open a chat panel. Ask questions about the repository, a specific PR, or an issue:

- "What does this repository do and what are its main modules?"
- "Summarise the changes in PR #847."
- "Find all places where this function is called."
- "What issues are blocking the v2.1 milestone?"

### PR review

Copilot can review your pull request automatically when you open it, or on demand from the PR page. It reads the diff and leaves comments on specific lines calling out potential bugs, missing error handling, security issues, and deviations from patterns elsewhere in the codebase.

To trigger a review: on the PR page, click **Copilot** in the Reviewers section and select **Request review**. Copilot adds inline comments within a few seconds. Each comment includes a suggested fix you can accept with one click.

### Copilot cloud agent (formerly Copilot Workspace)

Copilot Workspace, the GitHub Next technical preview that planned multi-file changes from an issue, has been discontinued: its site (copilot-workspace.githubnext.com) now returns 404 and it no longer appears in GitHub's plan documentation. Its successor is **Copilot cloud agent** (earlier called the coding agent). You assign it an issue, start a session from the agents panel on GitHub.com, VS Code or chat integrations, or mention `@copilot` on a pull request. It researches the repository, proposes a plan, makes changes on a branch in the background, and opens a pull request when you are ready. On Business and Enterprise, an administrator must enable the cloud agent policy first. For multi-file work inside your local editor, use agent mode in VS Code or JetBrains.

---

## PR review workflow with Copilot

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Open PR</span>
    <span class="bz-flow-step-desc">Push your branch and open a pull request on GitHub.com as normal.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Request Copilot review</span>
    <span class="bz-flow-step-desc">Add Copilot as a reviewer from the Reviewers panel. Copilot reads the full diff.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Review suggestions</span>
    <span class="bz-flow-step-desc">Copilot adds inline comments on specific lines with a rationale and a suggested fix for each.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Accept or dismiss</span>
    <span class="bz-flow-step-desc">Accept a suggestion with one click to apply the fix directly to the branch, or dismiss with a note.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 5</span>
    <span class="bz-flow-step-name">Push and merge</span>
    <span class="bz-flow-step-desc">Accepted fixes commit automatically. Human reviewers see a cleaner diff with mechanical issues already resolved.</span>
  </div>
</div>

---

## Models and policy changes, November and December 2026

This section covers what GitHub's changelog announced between 9 November and 21 December 2026, read on 31 December 2026.

**New models.** Each was announced as generally available unless marked otherwise; GitHub's MAI Code 2 post does not use either label, though GitHub's supported-models table, checked 1 January 2027, lists both MAI models as GA. GitHub bills them under usage-based billing, the third-party models at the provider's list price.

| Model | Date | Plans | Notes |
|---|---|---|---|
| Claude Fable 5.2 | 9 Nov 2026 | Pro+, Max, Business, Enterprise | Off by default; requires data retention by default |
| Gemini 4 Carbon | 10 Nov 2026 | Pro+, Max, Business, Enterprise | Suggested alternative to Gemini 4 Argon |
| Gemini 4 Hydrogen | 13 Nov 2026 | Pro, Pro+, Max, Business, Enterprise | Suggested alternative to Gemini 3.8 Flash |
| GPT-6.2 Astra, GPT-6.2 Sol | 17 Nov 2026 | Pro+, Max, Business, Enterprise | |
| MAI Code 2 | 17 Nov 2026 | Pro, Pro+, Max, Business, Enterprise | Microsoft's own coding model; the changelog gives no GA or preview label, GitHub's supported-models table lists it as GA; see [Microsoft's MAI models](/news/microsoft-mai-models/) |
| MAI Code 2 Flash | 17 Nov 2026 | Pro, Pro+, Max, Business, Enterprise; the changelog adds Free and Student, where GitHub's documentation gives model access through Auto model selection only | Listed as GA in GitHub's supported-models table; suggested alternative to the MAI-Code-1.1-Flash cloud model |
| Gemini 4 Neon | 18 Nov 2026 | Pro+, Max, Business, Enterprise | |
| GPT-6.3 Astra | 11 Dec 2026 | Pro+, Max, Business, Enterprise | GitHub says it "caught nearly twice as many real issues as GPT-6.1 Sol" in code review, with no counts or method published |
| Kimi K3.1 Pro | 15 Dec 2026 | Pro, Pro+, Max, Business, Enterprise | Open-weight, hosted by GitHub on Fireworks AI; metered in AI Credits at Moonshot AI's per-token list rates; off by default on Business and Enterprise; not on annual subscriptions that still use premium requests |
| Gemini Helium | 18 Dec 2026 | Pro, Pro+, Max, Business, Enterprise | Not on annual subscriptions that still use premium requests |
| Claude Opus 5.6 | 21 Dec 2026 | Pro+, Max, Business, Enterprise | Requires data retention by default; off by default except in enterprises enrolled in zero data retention |
| Claude Sonnet 5.6 | 21 Dec 2026 | Pro, Pro+, Max, Business, Enterprise | Normal default model enablement |
| GPT-Ada | 21 Dec 2026 | Private preview, a select group of Business and Enterprise customers | Access through the GitHub account team |

**Three deprecation waves are done, plus one single-model retirement.** The 16 November and 14 December waves applied "across most GitHub Copilot experiences", the 30 November retirement and the 18 December wave "across all GitHub Copilot experiences". GitHub posted the 14 December wave on 15 December.

| Model | Deprecated | Suggested alternative |
|---|---|---|
| Claude Opus 4.8 | 16 Nov 2026 | Claude Opus 5.5 |
| Claude Opus 5 | 16 Nov 2026 | Claude Opus 5.5 |
| GPT-5.6 Terra | 16 Nov 2026 | GPT-6.1 Sol or GPT-6 Luna |
| Claude Opus 4.8 (fast) | 30 Nov 2026 | Latest Claude Opus model |
| Claude Fable 5 | 14 Dec 2026 | Claude Fable 5.2 |
| Claude Haiku 4.5 | 14 Dec 2026 | Claude Haiku 5.5 |
| Gemini 3.8 Flash | 14 Dec 2026 | Gemini 4 Hydrogen |
| Gemini 4 Argon | 14 Dec 2026 | Gemini 4 Carbon |
| Grok 4.6 | 14 Dec 2026 | Grok 4.7 |
| Kimi K3 | 18 Dec 2026 | Kimi K3.1 Pro |
| MAI-Code-1.1-Flash (cloud model) | 18 Dec 2026 | MAI Code 2 Flash |

Exceptions, in GitHub's words: Claude Opus 4.8 "is still available to individual GitHub Copilot subscribers on annual plans", and "Claude Haiku 4.5 remains available to individual GitHub Copilot subscribers on annual plans." Claude Opus 5 left the model picker but "remains available for runtime refusal fallback through existing authorized access." Kimi K3 was first listed for 14 December and moved to 18 December. GitHub retired Claude Opus 4.8 (fast) after "Anthropic's decision to end access to the model". The MAI-Code-1.1-Flash retirement covers the cloud model only: GitHub says the local model stays available to Windows users with an NVIDIA GPU, installed from the Copilot app or Copilot CLI. On Business and Enterprise, GitHub says the suggested alternatives for the November and 14 December retirements are switched on under default model enablement unless an administrator has turned that default off. For the 18 December wave it says administrators "may need to enable access", and Kimi K3.1 Pro is off by default on those plans. Any workflow, policy or eval pinned to a model in the table has lost it on most Copilot surfaces.

**VS Code retires the Local harness in February 2027 (announced 16 November 2026).** VS Code 1.146 deprecates the Local harness for Copilot agent sessions, and "The Local harness will be removed in February 2027." The replacement, the Microsoft Copilot harness, is built into VS Code and has been the default for new sessions since VS Code 1.143. The enterprise-managed setting `vscode.temporaryDefaultToLocalHarness` goes away with the Local harness, so keeping it set will not keep Local. Before February, administrators should check their workflows, permission controls and sandbox configuration on the Copilot harness. GitHub notes that selecting the Copilot harness does not turn on sandboxing by itself, and that customizations may not all convert automatically.

**GitHub Enterprise Server accounts in the Copilot app (13 November 2026).** GHES support in the GitHub Copilot app "was previously an opt-in preview, and is now generally available", from app version 1.2.0. You sign in with a GitHub.com or GHE.com account first, then add the GHES account under Settings. "Cloud sessions aren't available for GHES."

**CVE-2026-132567: Copilot CLI on Windows (8 December 2026).** Microsoft published CVE-2026-132567, "GitHub Copilot Remote Code Execution Vulnerability", for GitHub Copilot CLI for Windows. It is an uncontrolled search path element (CWE-427) that, in Microsoft's words, "allows an unauthorized attacker to execute code locally." Microsoft rates it Important, CVSS 3.1 7.8, says customer action is required, and names Copilot CLI 1.0.60 as the fixed build. That release, published on 5 June 2026, includes the line "On Windows, executables are no longer discovered in the working directory when invoking by bare name". Microsoft does not say which line of the release notes is the fix; this one matches the weakness class. By our arithmetic the CVE came out 186 days after the fixed release. If you run Copilot CLI on Windows, make sure it is 1.0.60 or later.

**Decision models in the Copilot SDK and Copilot CLI (12 December 2026, public preview).** GitHub's changelog says agents and automation often need fast classification or routing calls, such as whether an issue needs escalation, which tool or workflow to pick, or how to score an output, "without spending a full chat turn". Decision models "answer structured yes-no, multiple-choice, and scoring questions with probabilities for each answer in a single pass". In the Copilot SDK, the `decisions.ask` RPC asks up to 32 structured questions over shared context in one request, and `models.list` shows the available decision models, "including gpt-6-luna-decisions and microsoft-decision-1-1". In the noninteractive Copilot CLI, `copilot -p` takes a `--decision` option (boolean or multiple-choice), uses piped standard input as the shared context, and returns concise text or JSONL for scripts, skills and workflows. The preview is open on all Copilot plans, but only in the SDK and the noninteractive CLI: decision models "are not available in interactive clients or model pickers", which is why they are not in the model table above. The post gives no price, no AI Credit or premium-request rate and no minimum CLI or SDK version (read 1 January 2027). Microsoft announced a routing model called Decision-1.1 at Ignite on 17 November ([Microsoft Ignite 2026](/news/microsoft-ignite-2026/)); GitHub's post says nothing more about `microsoft-decision-1-1`. For the pattern, see [model tier routing](/patterns/model-tier-routing/).

## Models and policy changes, October 2026

This section covers what GitHub announced between 13 and 19 October 2026. Earlier waves (1 September and 2 October) are in the changelog posts listed under Sources.

**Gemini 4 Argon is generally available (13 October 2026).** GitHub's changelog: "Gemini 4 Argon, Google's newest frontier model, is now generally available in GitHub Copilot." It is available to Copilot Pro+, Max, Business and Enterprise users, in VS Code, Visual Studio, Copilot CLI, JetBrains IDEs, Xcode and Eclipse, with a gradual rollout, and "is billed at provider list pricing under usage-based billing." GitHub's claim that it "solved more tasks than previous Gemini models on every coding benchmark" is GitHub's, with no figures published. Google's own list price is $2 / $10 per MTok until 30 November 2026 and $4 / $20 from 1 December; see [Gemini 4 Argon](/news/gemini-4-argon/). **Update, 31 December 2026:** GitHub deprecated Gemini 4 Argon on 14 December 2026, with Gemini 4 Carbon as the suggested alternative.

**The 19 October wave is done.** On 19 October 2026 GitHub deprecated these models "across most GitHub Copilot experiences", as announced on 18 September:

| Model | Deprecated | Suggested alternative |
|---|---|---|
| Gemini 3.7 Flash | 19 Oct 2026 | Gemini 3.8 Flash |
| GPT-5.5 | 19 Oct 2026 | GPT-6.1 Sol |
| GPT-5.4 | 19 Oct 2026 | GPT-6.1 Sol |
| GPT-5.4 mini | 19 Oct 2026 | GPT-6 Luna |
| GPT-5 mini | 19 Oct 2026 | GPT-6 Luna |
| Grok 4.5 | 19 Oct 2026 | Grok 4.7 |

**The 16 November 2026 wave is done.** Announced on 15 October and carried out on 16 November "across most GitHub Copilot experiences" (see the section above):

| Model | Deprecation date | Suggested alternative |
|---|---|---|
| Claude Opus 4.8 | 16 Nov 2026 | Claude Opus 5.5 |
| Claude Opus 5 | 16 Nov 2026 | Claude Opus 5.5 |
| GPT-5.6 Terra | 16 Nov 2026 | GPT-6.1 Sol or GPT-6 Luna |

One exception, in GitHub's words: "Claude Opus 4.8 will remain available to individual GitHub Copilot subscribers on annual plans so they retain an Opus offering." For Business and Enterprise, the suggested alternatives are enabled automatically under default model enablement unless an administrator has turned the global default off.

**Agentic autofix for code scanning is generally available (15 October 2026).** Assigning a code scanning alert to Copilot makes it propose a fix, rerun CodeQL to check that the fix closes the alert, and open a draft pull request. You can select "up to 25 alerts for Copilot to fix together in a single pull request", and only alerts on the default branch can be assigned. It is available to GitHub Code Security and GitHub Advanced Security customers on GitHub Enterprise Cloud, including data residency, needs an enterprise administrator to enable the new "Agentic autofix" policy, and consumes AI Credits from the Code Security budget plus GitHub Actions minutes. When enabled it replaces the free "Generate Fix" button on individual alerts with "Assign to Copilot".

---

## Enterprise features

**Copilot Enterprise** is the tier aimed at large organisations on GitHub Enterprise Cloud. Key additions over the Business tier:

- **Repository indexing:** Copilot builds a semantic index of your entire GitHub organisation. Chat questions can draw on code from repos you do not have open locally.
- **Model policies:** Admins control which models users can pick. Under "default model enablement", new generally available models are switched on automatically unless an admin has turned off the global default or disabled that model. GitHub's documentation lists the models outside that default, which are disabled by default whatever the policy setting: pre-GA models; open-weight models such as Kimi K3.1 Pro (15 December 2026), which GitHub asks administrators to review against their security, compliance and data governance requirements first; Claude Fable 5.1 and Claude Fable 5.2 (9 November 2026), which GitHub's data retention agreement does not cover (GitHub says Anthropic retains prompts and outputs from these models by default); Claude Opus 5.6 (21 December 2026), which follows the default only in enterprises approved for zero data retention; and, in enterprises that restrict models to data-resident or FedRAMP-compliant ones, any model outside those policies. Options span GPT-6, Claude, Gemini, Grok, Kimi and MAI models, depending on your organisation's preference or data residency requirements. See [OpenAI API](/tools/openai-api/), [Claude Anthropic](/tools/claude-anthropic/), and [Google Gemini](/tools/google-gemini/) for the current lineups.
- **Copilot cloud agent:** Background, multi-file task completion starting from an issue or the agents panel (described above); on Business and Enterprise an admin enables it by policy.
- **Custom completion models (unconfirmed):** GitHub previously previewed completion models fine-tuned on an organisation's private code. The feature does not appear in GitHub's current plan documentation (checked 25 September and again 31 December 2026), so confirm availability with GitHub before planning around it.
- **Admin controls:** Usage dashboards show which developers are using Copilot, how frequently, and how many suggestions they accept. Seat assignment and policy management are centralised.
- **Content exclusions:** Exclude specific files or directories from Copilot's context, for example secrets files, generated code, or licensed third-party source.
- **IP indemnity:** Microsoft provides legal indemnification if Copilot-generated code is found to infringe a copyright claim (Business and Enterprise tiers).

---

## Pricing

| Plan | Price | Who it is for |
|---|---|---|
| **Free** | $0 | Individual developers: limited agent use, an allowance of GitHub AI Credits, up to 2,000 completions/month, Auto model selection only |
| **Student** | $0 | Verified students: agents included (no third-party agents), Auto model selection only |
| **Pro** | $10/month | Individuals: a selection of models, 1,000 base + 500 flex AI credits per month (free for some users, such as verified teachers and popular open-source maintainers) |
| **Pro+** | $39/month | Power users: access to premium models, 3,900 base + 3,100 flex AI credits per month |
| **Max** | $100/month | High-volume individuals: priority access to premium models, 10,000 base + 10,000 flex AI credits per month |
| **Business** | $19/seat/month | Organisations: 1,900 AI credits per user per month, admin controls, policy management, IP indemnity |
| **Enterprise** | $39/seat/month | GitHub Enterprise Cloud customers: 3,900 AI credits per user per month, priority access to premium models, enterprise-grade controls |
| **Copilot access** | $0 with a GitHub Enterprise Cloud licence; $10/user/month standalone | For eligible enterprises, with the same feature and model eligibility as Enterprise. No included AI credits, metered usage billed separately, priority access to premium models. GitHub's plan documentation does not say when this option launched |

Prices in USD from GitHub's plan documentation, checked 31 December 2026; the plan prices are unchanged since our 25 September check. The documentation still says "Copilot is not currently available for GitHub Enterprise Server." Since 13 November 2026, though, the GitHub Copilot app (1.2.0 and later) can add GHES accounts, without cloud sessions; see above. Usage beyond a plan's GitHub AI Credits is billed under usage-based billing, so treat the seat price as a floor, not a total. The September billing changes are listed below.

**Doe v. GitHub: Ninth Circuit affirms dismissal of the DMCA claims (16 September 2026).** In the long-running suit by anonymous open-source developers against GitHub and OpenAI, a unanimous Ninth Circuit panel upheld the dismissal of claims under DMCA §1202. The court held that Copilot and Codex create new works rather than copies from which copyright management information was stripped. Judge Eric Miller wrote that the court declined "to transform run-of-the-mill copyright infringement claims into DMCA claims." The ruling does not settle whether Copilot output can infringe copyright. The panel expressly left ordinary infringement claims open and found the plaintiffs had standing. For buyers, the practical takeaway is unchanged: keep Copilot's duplicate-detection filter on and rely on the IP indemnity terms in Business and Enterprise contracts, since ordinary copyright risk still exists. Full writeup: [Doe v. GitHub at the Ninth Circuit](/news/doe-v-github-ninth-circuit/).

## Copilot vs alternatives

| | GitHub Copilot | Cursor (now Grok Build) | Devin Desktop (formerly Windsurf/Codeium) | Amazon Q Developer (formerly CodeWhisperer) |
|---|---|---|---|---|
| **IDE support** | VS Code, JetBrains, Vim, GitHub.com | VS Code fork (Cursor IDE only) | VS Code fork | VS Code, JetBrains, Visual Studio, CLI |
| **Multi-file editing** | Agent mode (IDE), cloud agent (GitHub.com) | Composer and Agent (local, all tiers) | Cascade agent | Agentic coding in IDE and CLI |
| **Codebase context** | Repo index (Enterprise), open tabs (all) | Full local codebase index (all tiers) | "Fast context" (per Devin plans page) | Workspace context |
| **PR review** | Yes, native GitHub integration | Yes (Bugbot) | Not documented | Not documented |
| **Enterprise admin controls** | Yes, usage dashboards, seat management | Yes (Teams, Enterprise) | Yes (Teams, Enterprise) | Yes, IAM Identity Center integration (Pro) |
| **Model choice** | GPT-6, Claude, Gemini, Grok, Kimi, MAI (plan-dependent) | Grok and Composer models; third-party models (Claude, GPT-6, Gemini, Meta Muse) on Premium and above only, billed at API list price, none on Free or Plus; legacy Pro, Pro+, Ultra and Teams plans include them through the Other Models pool | Frontier models from "OpenAI, Claude, Gemini, and SpaceXAI" (Devin's wording), open models, SWE-2 | Claude models |
| **Price per seat (USD/month)** | Free / $10 / $39 / $100 / $19 / $39 | Grok plans: Free / $8 / $30 / $100 / $200; Cursor's old plans continue as legacy plans for existing customers | Free / $20 / $200; Teams $80 flat | Free / $19 (Pro) |
| **Best for** | GitHub-native teams, PR-centric workflows | Multi-file refactors in local IDE | Teams also using Cognition's Devin agents | AWS-native teams |

Amazon CodeWhisperer was folded into **Amazon Q Developer**; AWS also sells a separate agentic IDE, **Kiro** (Free, then $20 to $200 per user per month). Codeium renamed itself Windsurf, and windsurf.com now redirects to Cognition's Devin Desktop. Devin's Teams plan is now a flat $80 a month with shared on-demand credits for up to 100 members, where this table earlier showed $80 plus $40 per seat; Devin's pricing page does not say when that changed. Cursor became the Grok Build desktop app on 30 November 2026, after SpaceX completed its acquisition of Cursor in August, and cursor.com/pricing now redirects to grok.com/pricing. New seats are Grok plans with one usage pool; Cursor's Hobby, Start, Pro, Pro+, Ultra and Teams Standard and Premium seats continue for existing customers and "keep working as they are, with two monthly usage pools and on-demand usage." See [Cursor is now Grok Build](/news/cursor-becomes-grok-build/).

---

## When not to use GitHub Copilot

**You need multi-file Composer-style editing in your local IDE.** Copilot's agent mode now edits across files locally, and the cloud agent works on GitHub.com in the background. If you want Composer-style multi-file refactors with a codebase-wide semantic index on every paid tier, compare Cursor before committing.

**Your environment is air-gapped or has strict data residency requirements.** Copilot sends code context to Microsoft's servers. Even with Business or Enterprise data agreements, the model runs remotely. If your security policy prohibits sending source code to any external service, you need a self-hosted solution such as Continue.dev with a local model, or a model you host yourself behind your own network controls.

**You need to avoid GitHub vendor lock-in.** Copilot's strongest features, PR review, repository indexing and the cloud agent, are GitHub-specific. If your organisation uses GitLab, Bitbucket, or Azure DevOps as its primary SCM, Copilot's GitHub-native advantages do not apply.

**Model choice flexibility matters more than ecosystem depth.** Copilot now has a model picker on individual plans too, but access is tiered: GPT-6 Astra, GPT-6 Sol, Claude Opus 5.5 and Claude Fable 5.1 need Pro+ or higher, and so do GPT-6.2 Astra and Sol, GPT-6.3 Astra, Claude Opus 5.6, Claude Fable 5.2, Gemini 4 Carbon and Gemini 4 Neon. Pro gets GPT-6 Luna and Grok 4.7, and since November and December also MAI Code 2, Gemini 4 Hydrogen, Kimi K3.1 Pro, Gemini Helium and Claude Sonnet 5.6. GitHub's changelog puts MAI Code 2 Flash on every plan, Free and Student included, though the plan documentation lists Free and Student as "Auto model selection only". GitHub's supported-models page lists MAI Code 2 Flash among the models Auto can choose from, but does not say whether Auto uses it on Free and Student. Premium models bill under usage-based billing. If model choice decides it, compare Grok Build (formerly Cursor), where third-party models need the $30 Premium plan or above and are billed at API list price.

**You are primarily a solo developer on a tight budget.** The free tier covers light use. Devin Desktop (formerly Windsurf) advertises unlimited Tab completions on its free plan, and Amazon Q Developer's free tier includes 50 agentic requests a month. Compare those before paying for Copilot Pro if cost is the primary constraint.

---

## Further reading

- [GitHub Copilot documentation](https://docs.github.com/en/copilot): official docs covering installation, features, and admin configuration for all tiers
- [GitHub Copilot trust centre](https://resources.github.com/copilot-trust-center/): data handling, privacy policy, and security posture for enterprise evaluation
- [GitHub Copilot for Business: getting started](https://docs.github.com/en/copilot/managing-copilot/managing-github-copilot-in-your-organization): seat management, policy controls, and usage monitoring
- [About GitHub Copilot cloud agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent): what the background agent that replaced Copilot Workspace can do, and how admins enable it
- [Copilot Chat slash commands](https://docs.github.com/en/copilot/using-github-copilot/asking-github-copilot-questions-in-your-ide): full reference for `/explain`, `/fix`, `/tests`, `/doc`, and context variables
- [GitHub Copilot in the CLI](https://docs.github.com/en/copilot/github-copilot-in-the-cli/about-github-copilot-in-the-cli): `gh copilot suggest` and `gh copilot explain` reference
- [What is vibe coding](/basics/what-is-vibe-coding/): how AI coding tools change the development workflow and what skills still matter
- [Cursor AI](/tools/cursor-ai/): the main alternative to Copilot for multi-file, locally-indexed AI editing, now sold as Grok Build
- [OpenAI API](/tools/openai-api/): the GPT-6 models offered in Copilot
- [Microsoft's MAI models](/news/microsoft-mai-models/): where MAI Code 2 and MAI Code 2 Flash come from
- [Plugin4Shell](/news/plugin4shell-coding-agents-rce/): the September 2026 plugin flaw report that covered Copilot alongside Claude Code, Codex and Gemini CLI

## Sources

1. GitHub Changelog, 22 September 2026, "OpenAI's GPT-6 Sol and GPT-6 Luna now available": [https://github.blog/changelog/2026-09-22-openais-gpt-6-sol-and-gpt-6-luna-now-available](https://github.blog/changelog/2026-09-22-openais-gpt-6-sol-and-gpt-6-luna-now-available)
2. GitHub Changelog, 22 September 2026, "Claude Opus 5.5 is now available in GitHub Copilot": [https://github.blog/changelog/2026-09-22-claude-opus-5-5-is-now-available-in-github-copilot](https://github.blog/changelog/2026-09-22-claude-opus-5-5-is-now-available-in-github-copilot)
3. GitHub Changelog, 21 September 2026, "Grok 4.7 is now available in GitHub Copilot": [https://github.blog/changelog/2026-09-21-grok-4-7-is-now-available-in-github-copilot](https://github.blog/changelog/2026-09-21-grok-4-7-is-now-available-in-github-copilot)
4. GitHub Changelog, 4 September 2026, "GPT-6 Astra is generally available in GitHub Copilot": [https://github.blog/changelog/2026-09-04-gpt-6-astra-is-generally-available-in-github-copilot](https://github.blog/changelog/2026-09-04-gpt-6-astra-is-generally-available-in-github-copilot)
5. GitHub Changelog, 3 September 2026, "Gemini 3.8 Flash is now available in GitHub Copilot": [https://github.blog/changelog/2026-09-03-gemini-3-8-flash-is-now-available-in-github-copilot](https://github.blog/changelog/2026-09-03-gemini-3-8-flash-is-now-available-in-github-copilot)
6. GitHub Changelog, 1 September 2026, "Claude Fable 5.1 is generally available in GitHub Copilot": [https://github.blog/changelog/2026-09-01-claude-fable-5-1-generally-available-in-github-copilot](https://github.blog/changelog/2026-09-01-claude-fable-5-1-generally-available-in-github-copilot)
7. GitHub Changelog, 31 August 2026, "Selected GitHub Copilot models deprecated" (1 September wave): [https://github.blog/changelog/2026-08-31-selected-github-copilot-models-deprecated](https://github.blog/changelog/2026-08-31-selected-github-copilot-models-deprecated)
8. GitHub Changelog, 3 September 2026, "Upcoming deprecation of selected GitHub Copilot models" (2 October wave): [https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models](https://github.blog/changelog/2026-09-03-upcoming-deprecation-of-selected-github-copilot-models)
9. GitHub Changelog, 18 September 2026, "Upcoming deprecation of selected GitHub Copilot models in mid-October" (19 October wave): [https://github.blog/changelog/2026-09-18-upcoming-deprecation-of-selected-github-copilot-models-in-mid-october](https://github.blog/changelog/2026-09-18-upcoming-deprecation-of-selected-github-copilot-models-in-mid-october)
10. GitHub Changelog, 10 September 2026, "MAI-Code-1-Flash deprecated": [https://github.blog/changelog/2026-09-10-mai-code-1-flash-deprecated](https://github.blog/changelog/2026-09-10-mai-code-1-flash-deprecated)
11. GitHub Changelog, 28 August 2026, "Upcoming changes to GitHub Copilot policies and billing": [https://github.blog/changelog/2026-08-28-upcoming-changes-to-github-copilot-policies-and-billing](https://github.blog/changelog/2026-08-28-upcoming-changes-to-github-copilot-policies-and-billing)
12. GitHub Changelog, 3 September 2026, "Reopening Copilot Business and Enterprise signups": [https://github.blog/changelog/2026-09-03-reopening-copilot-business-and-enterprise-signups](https://github.blog/changelog/2026-09-03-reopening-copilot-business-and-enterprise-signups)
13. GitHub Changelog, 31 August 2026, "Copilot model access update for GitHub Team plans": [https://github.blog/changelog/2026-08-31-copilot-model-access-update-for-github-team-plans](https://github.blog/changelog/2026-08-31-copilot-model-access-update-for-github-team-plans)
14. GitHub Changelog, 14 September 2026, "Configure cost and quality in Copilot auto model selection": [https://github.blog/changelog/2026-09-14-configure-cost-and-quality-in-copilot-auto-model-selection](https://github.blog/changelog/2026-09-14-configure-cost-and-quality-in-copilot-auto-model-selection)
15. GitHub Changelog, 24 September 2026, "Default Enablement of Copilot features for Copilot Business and Enterprise": [https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise](https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise)
16. heise online, 21 September 2026, "Critical flaw in Claude Code, OpenAI Codex, GitHub Copilot, and Gemini CLI" (Plugin4Shell; Copilot unpatched, GitHub not responding): [https://www.heise.de/en/news/Critical-flaw-in-Claude-Code-OpenAI-Codex-GitHub-Copilot-and-Gemini-CLI-11460259.html](https://www.heise.de/en/news/Critical-flaw-in-Claude-Code-OpenAI-Codex-GitHub-Copilot-and-Gemini-CLI-11460259.html)
17. Courthouse News Service, 16 September 2026, "Coders lose appeal in copyright fight against AI tools" (Doe v. GitHub, Ninth Circuit): [https://www.courthousenews.com/coders-lose-appeal-in-copyright-fight-against-ai-tools/](https://www.courthousenews.com/coders-lose-appeal-in-copyright-fight-against-ai-tools/)
18. Gibson Dunn, "Ninth Circuit clarifies limits of DMCA liability for AI-generated code": [https://www.gibsondunn.com/ninth-circuit-clarifies-limits-of-dmca-liability-for-ai-generated-code/](https://www.gibsondunn.com/ninth-circuit-clarifies-limits-of-dmca-liability-for-ai-generated-code/)
19. This wiki, "Plugin4Shell": [/news/plugin4shell-coding-agents-rce/](/news/plugin4shell-coding-agents-rce/)
20. This wiki, "Doe v. GitHub at the Ninth Circuit": [/news/doe-v-github-ninth-circuit/](/news/doe-v-github-ninth-circuit/)
21. GitHub Changelog, 13 October 2026, "Gemini 4 Argon in GitHub Copilot": [https://github.blog/changelog/2026-10-13-gemini-4-argon-in-github-copilot](https://github.blog/changelog/2026-10-13-gemini-4-argon-in-github-copilot)
22. GitHub Changelog, 15 October 2026, "Upcoming deprecation of selected GitHub Copilot models in mid-November" (16 November wave): [https://github.blog/changelog/2026-10-15-upcoming-deprecation-of-selected-github-copilot-models-in-mid-november](https://github.blog/changelog/2026-10-15-upcoming-deprecation-of-selected-github-copilot-models-in-mid-november)
23. GitHub Changelog, 19 October 2026, "GitHub Copilot models deprecated on October 19, 2026": [https://github.blog/changelog/2026-10-19-github-copilot-models-deprecated-on-october-19-2026](https://github.blog/changelog/2026-10-19-github-copilot-models-deprecated-on-october-19-2026)
24. GitHub Changelog, 15 October 2026, "Agentic autofix for code scanning alerts general availability": [https://github.blog/changelog/2026-10-15-agentic-autofix-for-code-scanning-alerts-general-availability](https://github.blog/changelog/2026-10-15-agentic-autofix-for-code-scanning-alerts-general-availability)
25. GitHub Docs, "Plans for GitHub Copilot" (plan prices, AI credit allowances, Copilot access and the GHES statement), checked 31 December 2026: [https://docs.github.com/en/copilot/get-started/plans](https://docs.github.com/en/copilot/get-started/plans)
26. GitHub Docs, "About GitHub Copilot cloud agent": [https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent)
27. AWS, Amazon Q Developer pricing (Free, Pro $19/user/month), checked 31 December 2026: [https://aws.amazon.com/q/developer/pricing/](https://aws.amazon.com/q/developer/pricing/); Kiro pricing: [https://kiro.dev/pricing/](https://kiro.dev/pricing/)
28. Devin plans and pricing (windsurf.com/pricing redirects to devin.ai/pricing), checked 31 December 2026: [https://devin.ai/pricing](https://devin.ai/pricing)
29. GitHub Changelog index (github.blog/changelog now redirects to blog.github.com/changelog), read 31 December 2026: [https://blog.github.com/changelog/](https://blog.github.com/changelog/)
30. GitHub Changelog, 9 November 2026, "Claude Fable 5.2 in GitHub Copilot": [https://blog.github.com/changelog/2026-11-09-claude-fable-5-2-in-github-copilot/](https://blog.github.com/changelog/2026-11-09-claude-fable-5-2-in-github-copilot/)
31. GitHub Changelog, 10 November 2026, "Gemini 4 Carbon in GitHub Copilot": [https://blog.github.com/changelog/2026-11-10-gemini-4-carbon-in-github-copilot/](https://blog.github.com/changelog/2026-11-10-gemini-4-carbon-in-github-copilot/)
32. GitHub Changelog, 13 November 2026, "Gemini 4 Hydrogen in GitHub Copilot": [https://blog.github.com/changelog/2026-11-13-gemini-4-hydrogen-in-github-copilot/](https://blog.github.com/changelog/2026-11-13-gemini-4-hydrogen-in-github-copilot/)
33. GitHub Changelog, 13 November 2026, "GitHub Enterprise Server support in the GitHub Copilot app": [https://blog.github.com/changelog/2026-11-13-github-enterprise-server-support-in-the-github-copilot-app/](https://blog.github.com/changelog/2026-11-13-github-enterprise-server-support-in-the-github-copilot-app/)
34. GitHub Changelog, 16 November 2026, "GitHub Copilot models deprecated on November 16, 2026": [https://blog.github.com/changelog/2026-11-16-github-copilot-models-deprecated-on-november-16-2026/](https://blog.github.com/changelog/2026-11-16-github-copilot-models-deprecated-on-november-16-2026/)
35. GitHub Changelog, 16 November 2026, "VS Code retires the Local harness in February 2027": [https://blog.github.com/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/](https://blog.github.com/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/)
36. GitHub Changelog, 17 November 2026, "MAI Code 2 and MAI Code 2 Flash in GitHub Copilot": [https://blog.github.com/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/](https://blog.github.com/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/)
37. GitHub Changelog, 17 November 2026, "OpenAI's GPT-6.2 Astra and GPT-6.2 Sol now available": [https://blog.github.com/changelog/2026-11-17-openais-gpt-6-2-astra-and-gpt-6-2-sol-now-available/](https://blog.github.com/changelog/2026-11-17-openais-gpt-6-2-astra-and-gpt-6-2-sol-now-available/)
38. GitHub Changelog, 18 November 2026, "Gemini 4 Neon in GitHub Copilot": [https://blog.github.com/changelog/2026-11-18-gemini-4-neon-in-github-copilot/](https://blog.github.com/changelog/2026-11-18-gemini-4-neon-in-github-copilot/)
39. GitHub Changelog, 11 December 2026, "GPT-6.3 Astra in GitHub Copilot": [https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/)
40. GitHub Changelog, 15 December 2026, "GitHub Copilot models deprecated on December 14, 2026": [https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)
41. GitHub Changelog, 15 December 2026, "Kimi K3.1 Pro is now available in GitHub Copilot": [https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)
42. GitHub Changelog, 18 December 2026, "Gemini Helium in GitHub Copilot": [https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/)
43. GitHub Changelog, 18 December 2026, "GitHub Copilot models deprecated on December 18, 2026": [https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)
44. GitHub Changelog, 21 December 2026, "Claude Opus 5.6 and Claude Sonnet 5.6 in GitHub Copilot": [https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)
45. GitHub Changelog, 21 December 2026, "GPT-Ada is now in private preview for GitHub Copilot": [https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)
46. Microsoft Security Response Center, CVE-2026-132567, "GitHub Copilot Remote Code Execution Vulnerability" (8 December 2026; affected product, score and fixed build read from the MSRC update guide API, fetched 31 December 2026): [https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132567](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132567)
47. GitHub, Copilot CLI v1.0.60 release notes (5 June 2026), the fixed build MSRC names: [https://github.com/github/copilot-cli/releases/tag/v1.0.60](https://github.com/github/copilot-cli/releases/tag/v1.0.60)
48. Grok, "Cursor is now Grok Build" (30 November 2026): [https://grok.com/news/cursor-is-now-grok-build](https://grok.com/news/cursor-is-now-grok-build)
49. Grok pricing (target of the cursor.com/pricing redirect), fetched 31 December 2026 and 1 January 2027: [https://grok.com/pricing](https://grok.com/pricing)
50. Grok Build docs, models and pricing (target of the cursor.com/docs/models-and-pricing redirect; no date on the page), fetched 31 December 2026 and 1 January 2027: [https://docs.grok.com/build/agents-window/models-and-pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
51. GitHub Changelog, 17 November 2026, "Upcoming deprecation of MAI-Code-1.1-Flash in December" (cloud model retired, local model kept): [https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/](https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/)
52. GitHub Changelog, 30 November 2026, "Claude Opus 4.8 (fast) deprecated on November 30, 2026": [https://blog.github.com/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026/](https://blog.github.com/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026/)
53. GitHub Docs, "Supported AI models in GitHub Copilot" (release status, models for Auto model selection, models per plan, the note that Free and Student reach models through Auto only, and the models outside default enablement), checked 1 January 2027: [https://docs.github.com/en/copilot/reference/ai-models/supported-models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
54. Grok Build docs, "Legacy Grok Build plans" (which legacy plans include the Other Models pool), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans)
55. GitHub Changelog, 12 December 2026, "Decision models in GitHub Copilot" (public preview in the Copilot SDK and noninteractive Copilot CLI), read 1 January 2027: [https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/)
56. Copilot SDK repository, the documentation the changelog post links to: [https://github.com/microsoft/copilot-sdk](https://github.com/microsoft/copilot-sdk)
