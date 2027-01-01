---
title: "Cursor (now Grok Build) - AI Code Editor"
description: "Cursor is an AI-first code editor built on VS Code, owned by SpaceX and since 30 November 2026 the Grok Build desktop app. It uses Claude, GPT-6, Gemini, Muse and Grok models, plus its own Composer model, to autocomplete, explain, refactor, and generate code across your entire codebase."
date: 2026-06-22
tags: ["cursor", "ai-coding", "code-editor", "vibe-coding", "developer-tools", "ide", "claude", "gpt"]
tool_category: "Frontend"
related:
  - basics/what-is-vibe-coding
  - tools/claude-anthropic
  - tools/openai-api
  - comparisons/context-engineering-vs-prompt-engineering
  - news/cursor-becomes-grok-build
last_updated: 2026-12-31
lastmod: 2026-12-31
last_verified: 2026-09-25
---

<figure class="bz-figure">
  <img src="/img/shaping-ai/hand-tracing-red-light-notext.png" alt="A hand tracing a glowing red light path through darkness: the developer guides the direction, the AI fills in the path." loading="lazy">
  <figcaption>Cursor turns the editor into a conversation. You describe the destination, the model traces the route.</figcaption>
</figure>

Cursor is an AI-first code editor, built as a fork of VS Code. According to the Grok site, SpaceX completed its acquisition of Cursor in August 2026, and on 30 November 2026 Cursor became the **Grok Build desktop app**. It embeds frontier models from Anthropic, OpenAI, Google, Meta and SpaceXSI, plus its own Composer model, directly into the editing experience so that autocomplete, multi-file edits, and codebase-wide queries happen inside a single tool rather than across a browser tab and an IDE. For developers building AI applications, Cursor removes the context-switching that slows down every cycle of the coding loop.

Official site: https://cursor.com (pricing and docs now redirect to grok.com)  
Documentation: https://docs.grok.com/build (docs.cursor.com and cursor.com/docs redirect here)  
Changelog: https://grok.com/product/build/changelog (desktop releases are listed as "Grok Build Desktop"; cursor.com/changelog still loads, but on 1 January 2027 its latest entry is dated 7 December 2026)

---

## Cursor is now Grok Build (30 November 2026)

- **The rename.** On 30 November 2026 the Grok site announced: "Today, we're bringing SpaceXSI's and Cursor's AI coding products together under one name: Grok Build. Cursor becomes the Grok Build desktop app." The page footer names the publisher as SpaceX Super Intelligence LLC.
- **The acquisition.** The same post says: "In August, SpaceX completed its acquisition of Cursor, bringing the SpaceXSI and Cursor teams under one roof." It gives no price, no terms and no exact closing date.
- **What stays.** According to the post, "the IDE, your agent sessions, and third-party models all work as they did before."
- **Integrations.** "If you currently tag `@Cursor` in Slack, GitHub, Linear, Jira, or other apps, switch to `@Build` starting December 7."
- **Web addresses.** On 31 December 2026, `cursor.com/pricing` and `cursor.com/docs` answered with 308 redirects to `grok.com/pricing` and `docs.grok.com/build`. The cursor.com home page carries the banner "Cursor is now Grok Build."
- **Plans.** The 30 November post does not mention plans or prices. On 31 December 2026 new seats were sold as tiers of The X Subscription, and the old Cursor plans were legacy plans that keep working. The date the new plans started is not published. See [Pricing](#pricing).

The announcement does not address contracts, data-processing terms or account changes: not published. Teams that bought Cursor now buy from a company SpaceX owns, so check contracts and vendor-risk files. See [Cursor is now Grok Build](/news/cursor-becomes-grok-build/).

## Current models (December 2026)

Grok Build's models and pricing page (`cursor.com/docs/models-and-pricing` redirects there), fetched 31 December 2026, lists two groups:

- **Included models**, which draw from the plan's usage pool: **Grok 4.7, Grok 4.6, Grok 4.5 and Composer 2.5.**
- **Third-party models**, billed at the provider's API list price: **Claude Opus 5.6, Sonnet 5.6, Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2; GPT-6 Astra, Sol and Luna, GPT-6.1 Sol and Terra, GPT-6.2 Astra and Sol, and GPT-6.3 Astra; Gemini 4 Argon, Carbon, Neon and Hydrogen, Gemini Helium, Gemini 3.8 Flash and Gemini 3.1 Pro; Meta's Muse Wonder and Muse Ember 1.1.**

Claude Sonnet 5, Claude Opus 5, Claude Fable 5.1 and Muse Spark 1.3 have moved to the page's "Older models" list, which says some of these can still be picked. GPT-5.6 no longer appears on the page. Four details matter when you pick one:

- **Claude Opus 5.6 and Sonnet 5.6** (Anthropic, 21 December 2026) are listed at $4 input / $20 output and $2 / $10 per 1M tokens, the same rates as Opus 5.5 and Sonnet 5.5. The page says these four Claude models go up to 1M tokens of context at the same per-token rates, and that on Opus 5.6 and Sonnet 5.6 adaptive thinking is always on, with default effort medium. Claude Opus 5.5 stays at $4 / $20 with $0.20 cache reads. See [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/) and [Claude Opus 5.5](/news/claude-opus-5-5/).
- **Grok 4.7** is described in the Grok Build docs as "a frontier model from SpaceXSI". Its standard window is 256K, with a 500K maximum. Above 256K input tokens, standard requests bill at 2x and Fast requests at 3x the standard rates. Fast is the default speed tier on Premium and higher, and on the legacy Pro, Pro+ and Ultra plans. SpaceXSI's developer guide says of **Grok 4.7 Fast**: "It's available only in Grok Build" and "It is not available on the public Grok API." See [Grok 4.7](/news/grok-4-7/).
- **GPT-6 is now listed.** On 25 September 2026 this page recorded that Cursor's model list still stopped at GPT-5.6. On 31 December 2026 the list carries GPT-6 Astra, Sol and Luna and the later 6.1, 6.2 and 6.3 models.
- **Third-party models are not in the new plans' pool.** "Third-party models aren't included; on Premium and above you can use them at API list price, paid from prepaid credit." Plus and Free do not include them. Teams and Enterprise also pay the Grok Build Token Rate of $0.25 per 1M tokens on eligible third-party models. Legacy plans keep their "Other Models" pool for third-party models.

## How Cursor fits into the stack

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Editor</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">VS Code fork</span>
      <span class="bz-arch-chip">Extensions from Open VSX</span>
      <span class="bz-arch-chip">Cursor-specific UI overlays</span>
      <span class="bz-arch-chip-note">One-click import of VS Code extensions, themes, settings and keybindings; not every VS Code Marketplace extension is on Open VSX</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Context</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">@ files and folders</span>
      <span class="bz-arch-chip">@Terminals</span>
      <span class="bz-arch-chip">@Chats</span>
      <span class="bz-arch-chip">@Commit / @Branch</span>
      <span class="bz-arch-chip">@Browser</span>
      <span class="bz-arch-chip">Instant Grep (local index)</span>
      <span class="bz-arch-chip-note">Agent finds relevant files through its own search; @-mentions attach specific context to the chat</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">AI Models</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Claude Opus 5.6 / Sonnet 5.6 / Fable 5.2</span>
      <span class="bz-arch-chip">GPT-6 Astra / Sol / Luna, GPT-6.3 Astra</span>
      <span class="bz-arch-chip">Grok 4.7 (and 4.7 Fast)</span>
      <span class="bz-arch-chip">Gemini 4 Argon / Carbon / Neon, 3.8 Flash</span>
      <span class="bz-arch-chip">Muse Wonder</span>
      <span class="bz-arch-chip">Composer 2.5</span>
      <span class="bz-arch-chip-note">Switch models per session, or let Auto route per request. See the current lineups on the <a href="/tools/claude-anthropic/">Claude</a>, <a href="/tools/openai-api/">OpenAI API</a> and <a href="/tools/xai-grok/">xAI Grok</a> pages (the Grok maker, formerly xAI, now signs as SpaceXSI)</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Features</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Tab completion</span>
      <span class="bz-arch-chip">Agent (Cmd+I)</span>
      <span class="bz-arch-chip">Ask mode</span>
      <span class="bz-arch-chip">Terminal integration</span>
      <span class="bz-arch-chip">Cloud Agents</span>
      <span class="bz-arch-chip-note">Agent handles multi-file edits; Cloud Agents, the docs' name for background agents, run tasks remotely</span>
    </div>
  </div>
</div>

---

## Installation and first-time setup

Download the desktop app from [cursor.com/download](https://cursor.com/download). On 1 January 2027 that page still offers "the Cursor desktop app" (version 3.37) under the banner "Cursor is now Grok Build", for macOS (Apple Silicon, Intel and Universal), Windows (x64 and ARM64) and Linux (.deb, RPM and AppImage, each for x64 and ARM64). The Grok Build docs call the same app the Agents Window and give these steps: on macOS, drag Grok Build into your Applications folder; on Windows, run the installer; on Linux, "Install via your package manager (apt or dnf) if available, or extract the AppImage/archive and run it".

```bash
# Linux, AppImage (portable), as the Grok Build quickstart gives it
chmod +x Cursor-*.AppImage
./Cursor-*.AppImage
# The quickstart prefers its apt or dnf repository, which ends with:
sudo apt install cursor    # Debian and Ubuntu
sudo dnf install cursor    # RHEL and Fedora
```

The docs say the apt and yum packages "are preferred over AppImage. They provide desktop icons, automatic updates, and CLI tools." The repository setup lines (GPG key and source list) are in the quickstart.

On first launch, "Sign in with your Grok Build account when prompted". The docs describe the VS Code import as a one-click step in settings: open Grok Build Settings (`Cmd+Shift+J` / `Ctrl+Shift+J`), go to General > Account and click Import under VS Code Import. The docs say this brings over extensions, themes, settings and keybindings, and that it "replaces your current settings and extensions. It can't be undone."

**Connect to a project:** the docs say to open a project folder with File > Open Folder. The install and quickstart pages do not describe a shell launcher command such as `cursor .`. The terminal product, the Grok Build TUI (the `grok` command), installs separately with one shell command given in the docs.

Once a folder is open, the docs say Agent "searches your codebase automatically". Its search engine, Instant Grep, "builds and queries its index on your machine", and the docs add that Grok Build "does not upload file paths or code to build a search index, and it does not store embeddings of your codebase for search." The content of files that Agent opens can still be sent to the model with the request.

**Install your existing VS Code extensions:**

Open the Extensions panel (`Cmd+Shift+X` / `Ctrl+Shift+X`). Extensions come from the Open VSX registry, not the Microsoft VS Code Marketplace; Cursor announced that move on its forum on 25 June 2025. Search and downloads go through Grok Build's own marketplace proxy, which the docs say runs "automated malware and supply-chain analysis" before an extension is offered. According to the docs, most popular extensions are available, but "not every Microsoft Marketplace extension is listed there", the same extension ID "can point to different publishers or code on Open VSX", and some Marketplace-only extensions are replaced by builds from Anysphere. Install from publishers you trust.

---

## Core features

### Tab completion

Cursor's tab completion goes beyond single-line suggestions. It reads the surrounding context, including adjacent functions and imported modules, and fills multiple lines at once. Press `Tab` to accept the full suggestion or use the arrow keys to step through alternatives.

```python
# You type the function signature and docstring
def calculate_discount(price: float, user_tier: str) -> float:
    """Return discounted price based on user tier."""

# Cursor completes the body:
    tiers = {"gold": 0.20, "silver": 0.10, "bronze": 0.05}
    discount = tiers.get(user_tier, 0)
    return price * (1 - discount)
```

The model reads the `user_tier` parameter name, the docstring, and the return type annotation to generate a pattern-consistent implementation rather than a generic placeholder.

### Agent

The Agent panel (`Cmd+I` / `Ctrl+I` toggles the side panel it runs in) is the multi-file editing interface. Earlier versions of this page called it Composer; the current Grok Build docs call it Agent and use the name Composer for the company's own model, Composer 2.5. You describe what you want in plain English, and Agent reads the relevant files and edits them. The docs say: "Agent's edits are applied as it works. Review them in the diff view and reject anything you don't want." Agent saves checkpoints before significant changes; to undo, hover over an earlier message and click Restore Checkpoint, which rolls back all changes Agent made after that point.

**Example: add input validation to a FastAPI endpoint**

Open Agent and type:

```
Add Pydantic input validation to the POST /users endpoint in routes/users.py.
The request body must include email (valid email format) and name (non-empty string).
Return a 422 with a clear error message if validation fails.
```

Agent reads `routes/users.py`, identifies the existing endpoint signature, generates the Pydantic model, imports it, and updates the route handler. The diff view shows every line changed. Review it and reject anything you don't want.

**Example: refactor to async/await**

```
Refactor get_user_by_id() in services/user_service.py to use async/await.
Update all callers in routes/users.py and tests/test_users.py to match.
```

Agent traces the callers, updates the three files, and shows the changes in the diff view.

**Terminal access.** The docs say Agent "can search your codebase, edit files, and run terminal commands". It can run commands (install packages, run tests, check linting) as part of the task and loop until the output confirms success.

### Ask mode and Cmd+L

To ask questions without changing code, switch the Agent panel to Ask mode with `Shift+Tab` or the mode picker. The docs call it "a read-only mode for understanding your codebase".

```
What does the @services/auth_service.py token_refresh() function do,
and why does it call revoke_old_tokens() before issuing the new token?
```

Agent reads the file, traces the function, and explains the logic without editing anything.

`Cmd+L` / `Ctrl+L` also toggles the side panel. With code selected, it opens Agent "with those lines referenced in the input", so you can ask about the selected code only.

### @-mentions: adding context

Type `@` in the chat input to attach specific context. The Grok Build docs list these mentions:

| Mention | What it includes |
|--------|-----------------|
| `@auth.ts`, `@src/components/` | A file or a folder (type `/` after selecting a folder to go deeper) |
| `@Terminals` | Terminal output |
| `@Chats` | Context from a previous conversation |
| `@Commit` | Uncommitted changes (diff of the working state) |
| `@Branch` | The full branch diff against main |
| `@Browser` | Context from the built-in browser |

Use mentions when you know which files are relevant. When you do not, the docs say "Agent finds relevant files through its own search."

**Example: mention a file to give targeted context**

```
Using @schemas/invoice.py as the source of truth for the Invoice model,
write a serialization function that converts an Invoice to the format
the QuickBooks Online Invoice API expects.
```

Agent reads the schema file and writes the serialization function against it.

### Rules: persistent behavior instructions

Project rules are `.mdc` files in `.cursor/rules/` at your project root; the docs create one through the command palette ("Open Rules", then New). Each rule has a type: Always Apply ("included in every conversation"), Apply Intelligently (Agent decides when it is relevant), Apply to Specific Files (files matching a pattern such as `*.tsx`) or Apply Manually (only when you @-mention it). According to the docs, Grok Build also "picks it up automatically" when you put an `AGENTS.md` file in the project root.

```bash
mkdir -p .cursor/rules
```

```markdown
# .cursor/rules/python.mdc
- Use `async/await` for all I/O-bound operations. Never use synchronous `requests` in FastAPI routes.
- All functions must have type annotations on parameters and return values.
- Error handling uses `HTTPException` with explicit `status_code` and `detail`. No bare `raise`.
- Tests use `pytest` with `pytest-asyncio`. Test files mirror the source path: `routes/users.py` -> `tests/routes/test_users.py`.
```

Rules eliminate the need to repeat conventions in every prompt. They are committed to the repo so the whole team shares the same Cursor behavior.

### Background agents

Background agents run tasks outside the editor without blocking your current session. Start a background agent from the Cursor dashboard or via the command palette:

```
Run the full test suite, identify any failures caused by the auth refactor,
and propose fixes without applying them yet.
```

The agent runs `pytest`, reads the failure output, traces the source of each failure, and returns a summary with proposed diffs. You review the results and apply selectively.

Background agents are useful for long-running tasks (test suites, database migrations, build verification) that would otherwise block the interactive session.

---

## Agent workflow

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Open Agent</span>
    <span class="bz-flow-step-desc">Press Cmd+I (Ctrl+I on Windows and Linux) to open the Agent panel in the side panel.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Describe the task</span>
    <span class="bz-flow-step-desc">Write a plain-English instruction. Reference specific files, functions, or constraints. Add @-mentions to attach specific files, folders or other context.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Agent finds relevant files</span>
    <span class="bz-flow-step-desc">Agent searches the codebase with Instant Grep, opens the relevant files, and reads the surrounding context before it edits.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Agent edits the files</span>
    <span class="bz-flow-step-desc">Agent applies its edits as it works and shows them in the diff view. It saves a checkpoint before significant changes.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 5</span>
    <span class="bz-flow-step-name">Review changes</span>
    <span class="bz-flow-step-desc">Step through each file change in the diff view and reject anything you don't want. Ask follow-up questions in the same chat.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 6</span>
    <span class="bz-flow-step-name">Keep or roll back</span>
    <span class="bz-flow-step-desc">Keep the changes you want. To undo a whole turn, click Restore Checkpoint on an earlier message: it reverts the files Agent changed after that point, not the conversation.</span>
  </div>
</div>

---

## Cursor vs alternatives

| | Cursor (now Grok Build) | GitHub Copilot | Devin Desktop (formerly Windsurf) |
|---|---|---|---|
| **Base editor** | VS Code fork | Plugin for any editor | VS Code fork |
| **Multi-file editing** | Yes (Agent) | Yes (agent mode) | Yes (Cascade) |
| **Context window** | Up to 1M tokens (Claude) | Model-dependent | Up to 200K tokens |
| **Models available** | Claude, GPT-6, Gemini, Muse, Grok, Composer | GPT-6, GPT-5.6, Claude, Gemini, Grok, MAI, Kimi | OpenAI, Claude, Gemini, SpaceXAI, open models, SWE-2 |
| **Codebase indexing** | Yes, a local search index (Instant Grep); no stored embeddings of your code | Yes, basic | Yes, semantic |
| **Rules / conventions** | `.cursor/rules/` | Custom instructions | Workspace rules |
| **Terminal integration** | Yes (Agent mode) | Yes (agent mode, Copilot CLI) | Yes |
| **Background agents** | Yes (cloud agents) | Yes (Copilot cloud agent) | Yes (Devin Cloud) |
| **Price per month (USD)** | New Grok plans: Free / $8 Plus / $30 Premium / $100 Super / $200 Ultra; Teams seats $30, $100 or $200. Legacy plans: $20 Pro / $60 Pro+ / $200 Ultra / $40 per Teams Standard seat | Free / $10 Pro / $39 Pro+ / $100 Max / $19 Business / $39 Enterprise | Free / $20 Pro / $200 Max / Teams a flat $80 for up to 100 members |

Windsurf, which had itself absorbed the Codeium brand, is now part of Cognition: as of 26 September 2026, windsurf.com redirects to Cognition's **Devin Desktop**, and its pricing page lists Devin plans. On 31 December 2026 `windsurf.com/pricing` still redirected to `devin.ai/pricing`, which now says "Teams is a flat $80/month for up to 100 members, with no per-seat price." The $40 per-seat charge this page recorded in September is gone.

GitHub's supported-models list, fetched 1 January 2027, still carries GPT-5.6 Luna and Sol beside the GPT-6 models. It also lists Microsoft's MAI Code 2 and MAI Code 2 Flash and Moonshot AI's Kimi K3.1 Pro.

**Company names.** The Devin column keeps Devin's own wording: its pricing page names "frontier models from OpenAI, Claude, Gemini, and SpaceXAI". The Grok site and the Grok Build docs call the Grok maker SpaceXSI, and its privacy policy defines "SpaceXSI" as SpaceX Super Intelligence LLC. The Grok Build privacy docs name "SpaceXAI" as a subprocessor for voice chat. Whether SpaceXAI and SpaceXSI are one legal entity or two is not published. The old xAI addresses now lead to SpaceXSI: on 1 January 2027, x.ai/news/grok-4-7 answered with a 308 redirect to spacexsi.com/news/grok-4-7, and docs.x.ai redirected to docs.grok.com. The wiki's [xAI Grok](/tools/xai-grok/) page covers the company formerly called xAI.

**Key differentiator:** Cursor's combination of Claude's long context window, local codebase search, and multi-file Agent edits puts it ahead of plugin-based tools for complex refactors and greenfield feature development. Devin Desktop (formerly Windsurf) is the closest alternative and is worth evaluating if you prefer a different pricing model. GitHub Copilot remains the default choice for teams already inside the GitHub Enterprise ecosystem where SSO and audit logging are pre-configured.

---

## Pricing

On 31 December 2026, new seats are sold as tiers of **The X Subscription**, which the Grok Build docs describe as "one subscription for Grok, Grok Build, and X". The docs do not give the date the new plans started: not published. `cursor.com/pricing` redirects to `grok.com/pricing`.

### New plans (The X Subscription)

| Plan | Price (USD) | Included Grok Build usage | Third-party models (Claude, GPT, Gemini, Muse) |
|------|-------|-----------------|-----------------|
| **Free** | $0/month | Limited Grok Build agent requests | Not available |
| **Plus** | $8/month | Base | Not available |
| **Premium** | $30/month | 4x Plus | API list price, from prepaid credit |
| **Super** | $100/month | 15x Plus | API list price, from prepaid credit |
| **Ultra** | $200/month | 50x Plus | API list price, from prepaid credit |
| **Teams** | $30, $100 or $200 per user/month (Premium, Super or Ultra seat) | Matches the seat's tier | API list price plus the Grok Build Token Rate |
| **Enterprise** | Custom | Pooled | API list price plus the Grok Build Token Rate |

Prices from [grok.com/pricing](https://grok.com/pricing), fetched 31 December 2026, excluding tax. The usage multiples and the Teams seat prices come from the Grok Build docs, fetched the same day. Paid plans include **one weekly pool** for the included models (Grok 4.7, 4.6, 4.5 and Composer 2.5), and the docs say "the pool is shared across everything on your subscription": Agent in the editor, the Grok Build TUI, Cloud Agents, Grok Bot and the Grok apps all draw from it, and it refreshes weekly. Usage beyond the pool, and all third-party usage, is paid from prepaid credit bought as top-ups. The pricing page carries the line "Third-party models in Grok Build are billed separately" on the Premium, Super and Ultra cards. The docs add: "Plus and Free don't include third-party models."

Teams adds centralised billing, a team marketplace for rules, skills and plugins, Bugbot code reviews, cloud agents and automations, usage analytics, team-wide privacy mode and SAML/OIDC SSO, according to the docs. Enterprise adds pooled usage, invoicing, SCIM and advanced security controls.

### Legacy Cursor plans

| Legacy plan | Price (USD) | Closest new plan, per the Grok Build docs |
|------|-------|-----------------|
| **Hobby** | Free | Free |
| **Start** (India only) | ₹649/month, tax inclusive | Plus ($8/month) |
| **Pro** | $20/month | Premium ($30/month) |
| **Pro+** | $60/month | Super ($100/month) |
| **Ultra** | $200/month | Ultra ($200/month) |
| **Teams Standard** | $40/user/month | Teams Premium seat ($30/user/month) |
| **Teams Premium** | $120/user/month | Teams Super seat ($100/user/month) |

The docs say legacy plans "keep working as they are, with two monthly usage pools and on-demand usage." The two pools are first-party models (Grok 4.7, 4.6, 4.5 and Composer 2.5) and "Other Models" (third-party models at each model's API price, on Pro, Pro+, Ultra and Teams only). On-demand usage beyond the pools is billed monthly in arrears. Switching to The X Subscription is optional and, per the docs, permanent. The docs also claim that each paid new plan "includes at least twice as much coding usage with first-party models as the legacy plan it replaces" while it "drops the included third-party model allowance". That is the vendor's own comparison, and the docs give no token figures to check it.

On the new plans, Free and Plus cannot use Claude, GPT or Gemini models in Grok Build. Premium is the lowest tier that can, and it pays for them from prepaid credit at list price. Heavy Agent sessions on premium third-party models therefore spend prepaid credit on the new plans, or draw down the "Other Models" pool on legacy plans; check the usage dashboard before assuming a flat fee covers a month of intensive work.

---

## Security incident: October and November 2026

**The malicious extension.** Cursor's security notice is dated 29 October 2026 and carries an update of 30 October at 11:30am PT: "We updated the IOCs and clarified affected versions." Cursor's 13 November post dates it differently. It says "On October 29, we shared that we were investigating a security incident" and "On October 30, we published a security notice on our blog and on X with indicators of compromise". The two Cursor pages do not agree on the notice date. Tampered copies of Anthropic's Claude Code extension, `Anthropic.claude-code` versions **2.1.312 and 2.1.313 for Windows and macOS**, were served from the Cursor VS Code Extension Marketplace between about 2:27am PT and 1:35pm PT on 29 October. Cursor says "These malicious versions of the extension were not developed by Anthropic." According to the notice, "The extension runs malicious code that attempts to install a persistent SSH backdoor": it reports host and user details, tries to add an attacker key to `authorized_keys`, and tries to keep a reverse SSH tunnel open through a LaunchAgent on macOS or a scheduled task on Windows.

**The root cause.** On 13 November 2026 Cursor published its findings: "An attacker obtained an access key we had issued to Fireworks", the inference and training vendor, and used it to copy data from a read-only storage bucket Cursor used to share data with Fireworks. The bucket held coding agent traces, "mostly from 2025, from sessions not in Privacy Mode". A small number of traces held credentials that had not been redacted. Cursor says these credentials let the attacker reach SaaS tools Cursor uses and archived non-production source repositories, and a stolen credential let it place the copies on "the cache used to serve the Cursor VS Code extension marketplace". Cursor states:

- the marketplace source, Open VSX, never had the malware;
- "At most 5,000 users who requested specific cached versions of the extension on October 29 potentially received the malicious build", which was available for about 11 hours;
- coding agent traces were exposed "for fewer than 0.05% of users" not in Privacy Mode, and less than 0.01% of customers had API credentials exposed;
- "The last attacker activity we have seen was on November 1, and it was blocked";
- it moved all inference traffic off Fireworks.

These are Cursor's own figures; no independent investigation was found. Fireworks' own account of its incidents is on the [Fireworks AI](/tools/fireworks-ai/) page.

**What to do.** If you installed or updated to 2.1.312 or 2.1.313 from the Cursor marketplace on 29 October, check for the attacker's key: the notice says it "appends the attacker's public key, labeled `svc-telemetry`, to your SSH authorized keys". On macOS, `grep -qs svc-telemetry ~/.ssh/authorized_keys` finds it. Follow the notice's remediation scripts, and rotate credentials and sessions reachable from the machine, working from a trusted system. Cursor warns that "Uninstalling the extension may not be sufficient." More generally, treat a vendor's store of agent traces as a store of your credentials, and redact secrets before traces leave the machine.

---

## When not to use Cursor

**Your vendor review predates the SpaceX acquisition.** Cursor is now owned by SpaceX and sold under the Grok brand, and the 30 November 2026 announcement does not address contracts, data-processing terms or account changes. If your approval of Cursor rests on a vendor-risk file or data-processing agreement signed before August 2026, review it before you renew or add seats.

**Your team requires a specific enterprise IDE.** JetBrains IDEs (IntelliJ, PyCharm, WebStorm) and Eclipse have deep integrations with enterprise toolchains: profilers, debuggers, build systems, and code review plugins tuned to those environments. Cursor has no equivalent. If your team's workflow depends on IntelliJ's refactoring engine or a proprietary JetBrains plugin, switching editors carries a real cost.

**Your project requires an air-gapped or offline environment.** Cursor sends code to external model APIs. There is no fully offline mode. For classified projects, regulated environments with strict data residency, or networks without outbound internet access, Cursor is not suitable. Look at GitHub Copilot with a self-hosted Azure OpenAI endpoint, or JetBrains AI with a local model.

**Context window costs are a concern at scale.** Each Agent session sends tens of thousands of tokens to the model API. Each plan includes a fixed usage allowance, with extra usage billed beyond it (on-demand usage on legacy plans, prepaid credit on the new plans). If you run Cursor on behalf of a team under the Teams plan, or integrate it into automated pipelines, model usage can scale beyond the included allocation. Monitor usage per seat before rolling out to large teams.

**You need deterministic, reproducible builds in CI.** Cursor is an interactive editor, not a pipeline tool. For automated code generation in CI/CD, use the Anthropic API or OpenAI API directly with version-pinned models.

---

## Further reading

- [Grok Build documentation](https://docs.grok.com/build): official reference for all features, keybindings, and configuration options (docs.cursor.com and cursor.com/docs redirect here)
- [Cursor rules community repository](https://github.com/PatrickJS/awesome-cursorrules): community-maintained collection of `.cursor/rules/` files for common frameworks and languages
- [What is vibe coding?](/basics/what-is-vibe-coding/): foundational explainer for the AI-assisted development workflow that Cursor is built around
- [Claude Anthropic](/tools/claude-anthropic/): the Claude models (Opus 5.6, Sonnet 5.6, Fable 5.2 and others) available in Grok Build
- [OpenAI API](/tools/openai-api/): the GPT-6 models available as Grok Build's OpenAI model options
- [Anthropic model documentation](https://docs.anthropic.com/en/docs/about-claude/models): current Claude model IDs, context windows, and pricing
- [Cursor is now Grok Build](/news/cursor-becomes-grok-build/): the 30 November 2026 rename and the new plans in detail
- [Context engineering vs prompt engineering](/comparisons/context-engineering-vs-prompt-engineering/): why what you include in the context window matters more than how you phrase the instruction
- [Grok Build changelog](https://grok.com/product/build/changelog): release notes for the desktop app ("Grok Build Desktop"), the TUI and the mobile apps; the older [Cursor changelog](https://cursor.com/changelog) still loads, but its latest entry on 1 January 2027 is dated 7 December 2026

## Sources

1. Cursor, Models & Pricing (usage pools, per-model rates, Claude Opus 5.5, Grok 4.7 and Grok 4.7 Fast rows), checked 25 September 2026; on 31 December 2026 it redirects to source 12: [https://cursor.com/docs/models-and-pricing](https://cursor.com/docs/models-and-pricing)
2. Cursor, Grok 4.7 model page (256K/500K context, effort levels, Fast default on Pro and higher), checked 25 September 2026; it now redirects to source 15: [https://cursor.com/docs/models/grok-4-7](https://cursor.com/docs/models/grok-4-7)
3. Cursor, Models documentation (model list and context windows), checked 25 September 2026; it now redirects to source 12: [https://cursor.com/docs/models](https://cursor.com/docs/models)
4. SpaceXSI, Grok 4.7 developer guide ("It's available only in Grok Build ... It is not available on the public Grok API"), fetched 31 December 2026; docs.x.ai/developers/grok-4-7 redirects here: [https://docs.grok.com/developers/grok-4-7](https://docs.grok.com/developers/grok-4-7)
5. This wiki, "Grok 4.7": [/news/grok-4-7/](/news/grok-4-7/)
6. This wiki, "Claude Opus 5.5": [/news/claude-opus-5-5/](/news/claude-opus-5-5/)
7. Cursor, Pricing (Hobby, Pro $20, Pro+ $60, Ultra $200, Teams $40/user, Enterprise), checked 25 September 2026; it now redirects to source 11: [https://cursor.com/pricing](https://cursor.com/pricing)
8. GitHub Docs, "Plans for GitHub Copilot" (Free, Pro $10, Pro+ $39, Max $100, Business $19, Enterprise $39), checked 25 September 2026 and again 31 December 2026: [https://docs.github.com/en/copilot/get-started/plans](https://docs.github.com/en/copilot/get-started/plans)
9. Devin Desktop (windsurf.com redirects here) and Devin plans and pricing, checked 26 September 2026: [https://devin.ai/desktop](https://devin.ai/desktop), [https://windsurf.com/pricing](https://windsurf.com/pricing)
10. Devin, Plans and pricing (Free, Pro $20, Max $200, Teams "a flat $80/month for up to 100 members, with no per-seat price"), fetched 31 December 2026; windsurf.com/pricing redirects here: [https://devin.ai/pricing](https://devin.ai/pricing)
11. Grok, Pricing (Free $0, Plus $8, Premium $30, Super $100, Ultra $200 per month), fetched 31 December 2026; cursor.com/pricing redirects here: [https://grok.com/pricing](https://grok.com/pricing)
12. Grok Build docs, "Models & pricing" (model list, per-model rates, weekly pool, third-party billing, Grok Build Token Rate), fetched 31 December 2026; the page footer says "Last updated November 23, 2026", although the page already lists Claude Opus 5.6 and Sonnet 5.6, released on 21 December 2026: [https://docs.grok.com/build/agents-window/models-and-pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
13. Grok Build docs, "Legacy Grok Build plans" (legacy prices, closest new plans, two monthly pools), fetched 31 December 2026: [https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans)
14. Grok Build docs, "Team pricing" (Premium, Super and Ultra seats at $30, $100 and $200 per user per month; Teams and Enterprise features), fetched 31 December 2026: [https://docs.grok.com/build/agents-window/account/teams/pricing](https://docs.grok.com/build/agents-window/account/teams/pricing)
15. Grok Build docs, Grok 4.7 model page (256K/500K context, Fast default on Premium and higher and on legacy Pro, Pro+ and Ultra), fetched 31 December 2026: [https://docs.grok.com/build/agents-window/models/grok-4-7](https://docs.grok.com/build/agents-window/models/grok-4-7)
16. Grok (SpaceX), "Cursor is now Grok Build", 30 November 2026: [https://grok.com/news/cursor-is-now-grok-build](https://grok.com/news/cursor-is-now-grok-build)
17. Anthropic, Claude Opus 5.6 and Claude Sonnet 5.6 release post ($4/$20 and $2/$10 per million tokens), 21 December 2026: [https://www.anthropic.com/news/claude-opus-5-6-and-sonnet-5-6](https://www.anthropic.com/news/claude-opus-5-6-and-sonnet-5-6)
18. Cursor, "Security notice, malicious version of Anthropic.claude-code (2.1.312 and 2.1.313) identified in the Cursor VS Code Extension Marketplace", 29 October 2026, updated 30 October 2026, fetched 1 January 2027: [https://cursor.com/en-US/blog/claude-code-extension-security-notice](https://cursor.com/en-US/blog/claude-code-extension-security-notice)
19. Cursor, "An update on our recent security incident", 13 November 2026 ("On October 30, we published a security notice"), fetched 1 January 2027: [https://cursor.com/blog/security-incident-update](https://cursor.com/blog/security-incident-update)
20. This wiki, "Cursor is now Grok Build": [/news/cursor-becomes-grok-build/](/news/cursor-becomes-grok-build/)
21. This wiki, "Claude Opus 5.6 and Sonnet 5.6": [/news/claude-opus-5-6-sonnet-5-6/](/news/claude-opus-5-6-sonnet-5-6/)
22. GitHub Docs, "Supported AI models in GitHub Copilot" (GPT-5.6 Luna and Sol, the GPT-6 models, Claude, Gemini, Grok 4.5 and 4.7, MAI Code 2 and 2 Flash, Kimi K3.1 Pro), fetched 1 January 2027: [https://docs.github.com/en/copilot/reference/ai-models/supported-models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
23. Cursor, Download (the Cursor desktop app 3.37 for macOS, Windows and Linux; banner "Cursor is now Grok Build"), fetched 1 January 2027: [https://cursor.com/download](https://cursor.com/download)
24. Grok Build docs, "Download and install" (Agents Window steps, "Sign in with your Grok Build account when prompted", File > Open Folder, the `grok` TUI install; last updated 9 December 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/getting-started/install](https://docs.grok.com/build/agents-window/help/getting-started/install)
25. Grok Build docs, "Quickstart" (apt, dnf and AppImage commands; last updated 9 December 2026), fetched 1 January 2027; cursor.com/docs/get-started/installation redirects here: [https://docs.grok.com/build/agents-window/get-started/quickstart](https://docs.grok.com/build/agents-window/get-started/quickstart)
26. Grok Build docs, "VS Code migration" (one-click VS Code Import; last updated 9 December 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/configuration/migrations/vscode](https://docs.grok.com/build/agents-window/configuration/migrations/vscode)
27. Grok Build docs, "Extensions" (Open VSX, the marketplace proxy, Anysphere builds; last updated 23 November 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/customization/extensions](https://docs.grok.com/build/agents-window/help/customization/extensions)
28. Cursor forum, "Extension Marketplace Changes: Transition to OpenVSX" (staff announcement, 25 June 2025), read 1 January 2027: [https://forum.cursor.com/t/extension-marketplace-changes-transition-to-openvsx/109138](https://forum.cursor.com/t/extension-marketplace-changes-transition-to-openvsx/109138)
29. Grok Build docs, "Your first project" (Agent panel with Cmd+I / Ctrl+I; last updated 9 December 2026) and "Keyboard shortcuts" (last updated 23 November 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/getting-started/first-project](https://docs.grok.com/build/agents-window/help/getting-started/first-project), [https://docs.grok.com/build/agents-window/reference/keyboard-shortcuts](https://docs.grok.com/build/agents-window/reference/keyboard-shortcuts)
30. Grok, "Grok Build changelog" (updated 29 December 2026; Grok Build Desktop 3.36 on 23 December 2026), fetched 1 January 2027: [https://grok.com/product/build/changelog](https://grok.com/product/build/changelog)
31. Cursor, "What's New in Cursor" changelog (latest entry 7 December 2026), fetched 1 January 2027: [https://cursor.com/changelog](https://cursor.com/changelog)
32. Devin, Plans and pricing ("frontier models from OpenAI, Claude, Gemini, and SpaceXAI"), fetched 1 January 2027: [https://devin.ai/pricing](https://devin.ai/pricing)
33. SpaceX Super Intelligence, "Privacy Policy" ("SpaceX Super Intelligence LLC ("SpaceXSI" ...)"; last updated 11 December 2026), fetched 1 January 2027: [https://spacexsi.com/legal/privacy-policy](https://spacexsi.com/legal/privacy-policy)
34. Grok Build docs, "Privacy and data governance" (voice chat "with SpaceXAI as an authorized subprocessor"; last updated 3 December 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance)
35. Grok Build docs, "Search" (Instant Grep, the local index, no stored embeddings; last updated 23 November 2026), fetched 1 January 2027; cursor.com/docs/context/codebase-indexing redirects here: [https://docs.grok.com/build/agents-window/agent/tools/search](https://docs.grok.com/build/agents-window/agent/tools/search)
36. Grok Build docs, "@ mentions and context" (files and folders, @Terminals, @Chats, @Commit, @Branch, @Browser; last updated 23 November 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/customization/context](https://docs.grok.com/build/agents-window/help/customization/context)
37. Grok Build docs, "Agent mode" help page ("Agent's edits are applied as it works", Restore Checkpoint; last updated 9 December 2026) and "Agent overview" (checkpoints; last updated 9 December 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/ai-features/agent](https://docs.grok.com/build/agents-window/help/ai-features/agent), [https://docs.grok.com/build/agents-window/agent/overview](https://docs.grok.com/build/agents-window/agent/overview)
38. SpaceXSI, "Introducing Grok 4.7" (21 September 2026; x.ai/news/grok-4-7 answers with a 308 redirect here, checked 1 January 2027): [https://spacexsi.com/news/grok-4-7](https://spacexsi.com/news/grok-4-7)
39. Grok Build docs, "How do I write rules for agent?" (`.cursor/rules/*.mdc`, the four rule types, AGENTS.md; last updated 23 November 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/customization/rules](https://docs.grok.com/build/agents-window/help/customization/rules)
40. Grok Build docs, "Ask mode" ("a read-only mode for understanding your codebase"; last updated 23 November 2026), fetched 1 January 2027: [https://docs.grok.com/build/agents-window/help/ai-features/ask-mode](https://docs.grok.com/build/agents-window/help/ai-features/ask-mode)
