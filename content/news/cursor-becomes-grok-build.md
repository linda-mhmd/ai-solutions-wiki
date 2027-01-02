---
title: "Cursor is now Grok Build: SpaceX moves the editor, plans and docs under the Grok brand"
description: "On 30 November 2026 Cursor became the Grok Build desktop app, after SpaceX completed its Cursor acquisition in August. New seats are Grok plans at $0 to $200 a month, with one weekly pool on paid plans. Pro, Pro+, Ultra and Teams become legacy plans that keep working."
date: 2026-11-30
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [cursor, grok-build, spacex, spacexsi, acquisition, ai-coding, pricing, developer-tools, data-privacy, vendor-risk]
related:
  - tools/cursor-ai
  - tools/xai-grok
  - news/grok-4-7
  - comparisons/claude-code-vs-cursor-vs-codex
  - tools/github-copilot
  - news/coding-agents-2026
---

On **30 November 2026** the Grok site announced that SpaceXSI's and Cursor's coding products now share one name: **Grok Build**. The page footer names the publisher as SpaceX Super Intelligence LLC. **The Cursor editor becomes the Grok Build desktop app.** The Grok Build TUI becomes its companion terminal product and now runs Cursor's agent harness. The same post says: "In August, SpaceX completed its acquisition of Cursor, bringing the SpaceXSI and Cursor teams under one roof." It gives no price, no terms and no exact closing date. The wiki had not recorded that acquisition before this entry.

The post says the core experience is unchanged: "the IDE, your agent sessions, and third-party models all work as they did before." The commercial side did change. On 31 December 2026, `cursor.com/pricing` and `cursor.com/docs` answered with 308 redirects to `grok.com/pricing` and `docs.grok.com/build`, and the cursor.com home page carried the banner "Cursor is now Grok Build." New seats are sold as tiers of "The X Subscription", which the docs describe as "one subscription for Grok, Grok Build, and X". The old Cursor plans are now called legacy plans and keep working.

## What is actually different

### Products and names

- **Desktop app.** SpaceXSI says it rewrote the Agents Window, which "is also no longer built on top of the IDE's VS Code internals". It claims the new window "loads faster, uses less memory, and is 3x more responsive". That figure is the vendor's own and has not been measured independently. The new Agents Window was in open beta on 30 November, with a broader rollout "in the coming weeks".
- **Terminal.** The Grok Build TUI keeps the Grok Build interface and runs "a new, improved version of Cursor's agent harness underneath", now with third-party models. The Grok Build changelog lists this as Grok Build 2.0.5 on 30 November. It names two switch commands: `grok update --channel unified` from the legacy Grok CLI, and `cursor-agent update --channel grok` from the legacy Cursor CLI. According to the changelog, both keep your settings, MCP servers, skills, hooks and sessions. The post adds that `/import-claude` brings over Claude Code settings, including permissions, environment variables, MCP servers and hooks, and that `/resume-claude` and `/resume-codex` pick up earlier Claude Code or Codex sessions.
- **Brand line-up.** The post lists Grok (chat assistant), Grok Build (coding app), Grok Bot (AI teammates for knowledge work), Grok API (voice, image and more) and Grok Origin ("agent-first code repository").
- **Mentions.** "If you currently tag @Cursor in Slack, GitHub, Linear, Jira, or other apps, switch to @Build starting December 7." The post adds that command-line and API automations calling `agent` "will keep working as written".
- **Shared-surface agents.** Cursor's changelog entry of 7 December says agents started in Slack, Microsoft Teams, Linear, GitHub and Jira now run under team-owned service accounts, and that "Multiplayer agents no longer load personal secrets, personal files, or personal skills."

### Plans and prices

The Grok Build docs map each legacy Cursor plan to a "comparable" new plan, and say that "Comparable means the closest tier, not an identical one."

| Legacy plan | Legacy price | Comparable plan on The X Subscription | New price |
|---|---|---|---|
| Hobby | Free | Free | $0 |
| Start (India only) | ₹649/mo, tax inclusive | Plus | $8/mo |
| Pro | $20/mo | Premium | $30/mo |
| Pro+ | $60/mo | Super | $100/mo |
| Ultra | $200/mo | Ultra | $200/mo |
| Teams Standard | $40/user/mo | Teams, Premium seat | $30/user/mo |
| Teams Premium | $120/user/mo | Teams, Super seat | $100/user/mo |

Source: Grok Build docs, "Legacy Grok Build plans". The docs call Start to Plus "an analogy only": when a paid account switches, it is offered Premium and above. The Grok pricing page lists the same five personal prices and says they exclude taxes such as VAT.

Arithmetic (ours): moving from Pro to Premium costs $10 more a month, Pro+ to Super $40 more, and a Teams Standard seat to a Premium seat $10 less per seat.

The pricing page states usage only relative to Plus: Premium has 4x, Super 15x and Ultra 50x the usage of Plus. The size of the Plus pool itself is not published; the comparison table calls it "Basic". The docs say each new paid plan "includes at least twice as much coding usage with first-party models as the legacy plan it replaces". With no absolute usage figures published for either generation, that claim cannot be checked from outside.

### How usage is counted

| | Legacy plans | The X Subscription |
|---|---|---|
| Included usage | Two monthly pools: first-party models, and Other Models | One weekly pool for first-party models, shared with Grok |
| Reset | Monthly, with the billing cycle | Weekly |
| Third-party models | Included through the Other Models pool on Pro, Pro+, Ultra and Teams | Not included. API list price from prepaid credit, on Premium and above only |
| Extra usage | On-demand usage, billed monthly in arrears | Top-ups of prepaid credit, with optional Auto Top-up |
| Spend control | On-demand spend limit | Monthly additional usage limit |
| Grok and X benefits | Not included | Included |

Source: Grok Build docs, "Legacy Grok Build plans" and "Models & pricing".

- **What the pool covers.** Grok 4.7, Grok 4.6, Grok 4.5 and Composer 2.5. The docs say: "The pool is shared across everything on your subscription: Agent in the editor, the Grok Build TUI, Cloud Agents, Grok Bot, and the Grok apps." The Grok API is billed separately and does not draw from the pool.
- **Plus is a restricted tier.** Plus gets Grok Build's own models only, at fixed settings: "Fast is off, effort is medium, and Grok 4.7 uses the 256k context window." It has no Auto, Cloud Agents, Automations, Bugbot, Origin, third-party models or own API keys. The line "Third-party models in Grok Build are billed separately" appears on the Premium, Super and Ultra cards only.
- **Teams.** Teams are priced per seat. Each member gets a Premium, Super or Ultra seat "at the same price and with the same weekly usage as the matching individual plan", and Plus is not available for teams. Enterprise prices are not published; the pricing page sends you to sales.
- **Grok Build Token Rate.** On Teams and Enterprise, eligible third-party model requests carry an extra $0.25 per million tokens on top of the model's API price, including requests sent with your own API key. Individual plans do not pay it. Included models, Cost mode requests, and third-party models whose cache-read price is below $0.10 per million tokens on every pricing tier are exempt.
- **Switching.** "Switching to The X Subscription is optional and permanent." A legacy plan, its price and its features continue unless you change or cancel. At the switch, eligible subscriptions are cancelled with a prorated refund, on-demand usage not yet invoiced is billed in one final invoice, and a subscription bought through the Apple App Store must be cancelled by you. The docs give no end date for legacy plans.

### Contracts and data handling

- **The announcement does not cover it.** The 30 November post says nothing about accounts, contracts, privacy terms or data handling. Its footer links to the SpaceXSI legal pages.
- **Cursor's own legal pages still name Anysphere.** The Cursor Privacy Policy (last updated 6 November 2026) is written in the name of Anysphere, Inc., with a privacy contact address on the spacexsi.com domain. The Data Processing Addendum that the Grok Build docs link to governs "Anysphere, Inc.'s" processing under "the Master Services Agreement between Anysphere and Customer". It was last updated on 5 November 2025, before the acquisition.
- **SpaceXSI's privacy policy lists Anysphere on its own.** The SpaceX Super Intelligence privacy policy (last updated 11 December 2026) lists Anysphere, Inc. as a recipient apart from "our related companies". It says Anysphere "operates the app's sign-in on cursor.com" for the Grok Bot desktop app, and may receive a grok.com visitor identifier when both advertising and analytics cookies are on. Neither policy says how Anysphere now relates to SpaceX.
- **Privacy Mode and zero data retention.** The Grok Build docs (last updated 3 December 2026) say Privacy Mode "is on by default for Enterprise teams", and that with it "your code is never used for training by Grok Build or other AI model providers". Most models run under zero-data-retention (ZDR) agreements with providers, but the guarantees do not cover "requests sent with your own API keys".
- **What is stored.** Cloud Agents "are the only feature that requires Grok Build to store code": encrypted copies of the repositories they work on.
- **Models outside ZDR.** Claude Fable 5, 5.1 and 5.2 need data-retention approval before Enterprise customers and Privacy Mode users can call them, because Anthropic stores their inputs and outputs for harm-prevention reviews.
- **A SpaceX subprocessor.** Voice chat "runs on Grok Voice with SpaceXAI as an authorized subprocessor" under the ZDR agreement.
- **Data residency.** US-only data residency is for Enterprise, enabled per team, at "a 10% uplift on Model pricing for eligible Models". It does not cover your own API keys, and no other region is offered.
- **With Privacy Mode off.** The Data Use page (last updated 3 September 2026) says: "we may use and store codebase data, prompts, editor actions, code snippets, and other code data and actions to improve our AI features and train our models." It does not say which company's models "our models" means after the acquisition.

## Why it matters for builders

1. **Re-run vendor due diligence.** Your coding tool is now owned by SpaceX, according to the post. Check which legal entity your order form, master agreement and DPA name. The public DPA still names Anysphere, Inc. and predates the deal. Ask for the current sub-processor list: the docs already name "SpaceXAI" as a subprocessor for voice chat. If your rules weigh the ultimate parent or concentration with Grok and X, treat this as a fresh review. See [xAI Grok](/tools/xai-grok/) for SpaceX's ownership of xAI.
2. **Do not switch plans by default.** The switch is optional and cannot be undone. If your team uses Claude, GPT or Gemini models inside the editor, the legacy Other Models pool covers part of that today. On the new plans all of it is billed at API list price from prepaid credit, plus $0.25 per million tokens on eligible models on Teams and Enterprise. Export a month of usage by model and price it both ways before you switch.
3. **Check what Plus leaves out.** Plus has no third-party models, no Cloud Agents, no Auto, no Fast mode and fixed medium effort.
4. **Plan for weekly resets and prepaid credit.** Usage on new plans resets weekly, and extra usage comes from prepaid top-ups instead of on-demand usage billed monthly in arrears. Set the monthly additional usage limit and any Auto Top-up threshold on purpose.
5. **Rename the bot in your workflows.** Replace `@Cursor` with `@Build` in Slack, Linear and Jira workflows, runbooks and issue templates. For GitHub the vendor's own pages disagree (see Caveats), so test on one repository first. CLI and API automations that call `agent` keep working as written, per the post. Move anything that relied on personal secrets, files or skills in shared-surface agents to team or environment configuration.
6. **Move the CLI on purpose.** The changelog's migration command for the legacy Cursor CLI is `cursor-agent update --channel grok`. Pin the version in CI images before you change it, and check that hooks and MCP servers came across.
7. **Enforce privacy settings at team level.** Turn on Privacy Mode for the team and enforce it. The docs also describe an Allowed Team IDs policy for managed devices, which stops staff signing in with personal accounts. Requests sent with your own API keys fall outside both ZDR and US data residency.
8. **Fix links and price comparisons.** Bookmarks, internal docs and procurement notes that point to `cursor.com/pricing` or `cursor.com/docs` now land on Grok pages. Any comparison that prices Cursor at $20, $60 and $200 a month, or $40 a seat, describes legacy plans. This wiki's [GitHub Copilot](/tools/github-copilot/) and [Claude Code vs Cursor vs Codex](/comparisons/claude-code-vs-cursor-vs-codex/) pages now cover the change: both list the new Grok plans and say the old Cursor plans continue as legacy plans. The [Cursor](/tools/cursor-ai/) page lists both the new and the legacy plans.

## Caveats

- **GitHub mentions.** The 30 November post lists GitHub among the apps where users should switch to `@Build`. Cursor's 7 December changelog says: "Mention `@Build` in any Slack or Microsoft Teams channel or thread, or `@cursor` on GitHub PRs". The two vendor pages do not match.
- **Company names.** The post and the docs say SpaceXSI. The page footers say SpaceX Super Intelligence LLC. The docs' voice chat section and Cursor's Data Use page say SpaceXAI. All three appear on the vendor's own pages. This wiki now uses SpaceXSI for the company and SpaceX Super Intelligence LLC where a contract or another legal act is meant, and keeps SpaceXAI only in quotes; until 1 January 2027 some of its pages used SpaceXAI.
- **Date stamps.** The "Models & pricing" page carries a "last updated November 23, 2026" stamp, but it lists Claude Opus 5.6, which Anthropic announced on 21 December 2026. Treat the stamp as unreliable and re-check prices before you rely on them.

## What is not known yet

- The acquisition price, terms and exact closing date: not published.
- Whether contracts and the DPA will move from Anysphere, Inc. to a SpaceX entity: not published.
- An end date for legacy plans: not published. The docs say only that they "continue for existing customers".
- The absolute size of the weekly pool on any plan, and Enterprise prices: not published.
- An independent measurement of the "3x more responsive" Agents Window: none found.

## Sources

1. SpaceXSI (Grok), "Cursor is now Grok Build" (30 November 2026): [https://grok.com/news/cursor-is-now-grok-build](https://grok.com/news/cursor-is-now-grok-build)
2. Grok, "Plans and pricing", the target of the cursor.com/pricing redirect (undated; fetched 2026-12-31): [https://grok.com/pricing](https://grok.com/pricing)
3. Grok Build docs, "Models & pricing", the target of the cursor.com/docs/models-and-pricing redirect (page stamp 23 November 2026; fetched 2026-12-31): [https://docs.grok.com/build/agents-window/models-and-pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
4. Grok Build docs, "Legacy Grok Build plans" (last updated 9 December 2026; fetched 2026-12-31): [https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans](https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans)
5. Grok Build docs, "Privacy and data governance" (last updated 3 December 2026; fetched 2026-12-31): [https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance](https://docs.grok.com/build/agents-window/enterprise/privacy-and-data-governance)
6. Grok, "Grok Build changelog", entry Grok Build 2.0.5 (30 November 2026; page updated 29 December 2026; fetched 2026-12-31): [https://grok.com/product/build/changelog](https://grok.com/product/build/changelog)
7. Cursor, "Changelog", entry "Multiplayer Agents Everywhere you Work" (7 December 2026; fetched 2026-12-31): [https://cursor.com/changelog](https://cursor.com/changelog)
8. Cursor, home page with the banner "Cursor is now Grok Build." (fetched 2026-12-31): [https://cursor.com/](https://cursor.com/)
9. Anysphere (Cursor), "Privacy Policy" (last updated 6 November 2026; fetched 2026-12-31): [https://cursor.com/privacy](https://cursor.com/privacy)
10. Anysphere (Cursor), "Data Processing Addendum" (last updated 5 November 2025; fetched 2026-12-31): [https://cursor.com/terms/dpa](https://cursor.com/terms/dpa)
11. Anysphere (Cursor), "Data Use & Privacy Overview" (last updated 3 September 2026; fetched 2026-12-31): [https://cursor.com/data-use](https://cursor.com/data-use)
12. SpaceX Super Intelligence, "Privacy Policy" (last updated 11 December 2026; fetched 2026-12-31): [https://spacexsi.com/legal/privacy-policy](https://spacexsi.com/legal/privacy-policy)
13. Anthropic, "Introducing Claude Opus 5.6 and Claude Sonnet 5.6" (21 December 2026), cited only for its date: [https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)

## Further reading

- [Cursor](/tools/cursor-ai/): the tool page, with the rename and both the new and the legacy plans.
- [xAI Grok](/tools/xai-grok/): the Grok models and SpaceX's ownership of xAI.
- [Grok 4.7](/news/grok-4-7/): the model at the centre of Grok Build's included pool.
- [Claude Code vs Cursor vs Codex](/comparisons/claude-code-vs-cursor-vs-codex/): how the three coding tools compare, with Cursor's new Grok plans and its legacy plans.
- [GitHub Copilot](/tools/github-copilot/): the main alternative for teams reviewing their vendor.
- [Claude Code](/tools/claude-code/): Anthropic's terminal agent, which Grok Build's TUI can import settings from.
- [Coding agents in 2026](/news/coding-agents-2026/): how coding tools moved in the first half of the year.
- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): third-party models that Grok Build now bills separately.
- [AI agent security roundup, November to December 2026](/news/ai-agent-security-roundup-november-december-2026/): incidents to weigh in a coding-agent review.
