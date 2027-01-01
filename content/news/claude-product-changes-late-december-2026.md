---
title: "Claude changes, 21 to 31 December 2026: the advisor turns off, Desktop admin defaults shift"
description: "Claude Code's advisor turns off on 5 January 2027, and auto mode needs server-side checks from 16 February. In late December Anthropic added 3D Builds and project messaging in beta, changed its cost reports, and shipped Claude Desktop releases for third-party deployments that ask before fewer actions."
date: 2026-12-31
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2027-01-01
categories: [News]
tags: [anthropic, claude, claude-code, claude-desktop, advisor, auto-mode, deprecation, admin-controls, microsoft-365, slack, mcp, cost-reporting, claude-duet, projects]
related:
  - tools/claude-code
  - tools/claude-anthropic
  - tools/claude-cowork
  - news/claude-opus-5-6-sonnet-5-6
  - news/anthropic-sift-chat-titles-disclosure
  - news/anthropic-claude-agents-in-slack
  - guides/llm-gateway-architecture
  - glossary/human-in-the-loop
---

Between 21 and 31 December 2026, Anthropic's changelogs record a run of product changes beyond the launch of Claude Opus 5.6 and Sonnet 5.6, which has [its own entry](/news/claude-opus-5-6-sonnet-5-6/). Two come with dates in early 2027 that can break a workflow. Claude Code's advisor turns off on 5 January. Auto mode will need server-side safety checks from 16 February, a change Anthropic announced on 18 December. In the same weeks, three Claude Desktop releases for third-party deployments changed several defaults so that Claude asks a person before fewer actions.

This entry lists what changed and, where Anthropic names one, the setting that keeps the earlier behaviour. The privacy notices of 28 and 31 December are covered in [a separate entry](/news/anthropic-sift-chat-titles-disclosure/).

## What is actually different

### Dates to plan for

| Date | Change | Who it affects |
| --- | --- | --- |
| 3 January 2027, 4 p.m. PT | The double-usage offer that came with the 5.6 models ends | Eligible Pro, Max, Ultra, Team and seat-based Enterprise plans |
| 5 January 2027 (UTC) | The advisor in Claude Code turns off | Claude subscriptions and Anthropic Console accounts |
| 6 January 2027, at the earliest | A server in `managedMcpServers` no longer keeps users' and repositories' own MCP servers out of Claude Code | Claude Desktop in third-party deployments |
| 20 January 2027 (UTC) | The advisor turns off for Enterprise organisations billed through AWS Marketplace, and on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) with Claude Code 2.1.353 or later | Those accounts and platforms |
| 16 February 2027 | Auto mode requires server-side safety checks, and client-side checks stop working | Claude Code, Claude Desktop, gateways, CI jobs and self-hosted runners |

### Claude Code: the advisor turns off

The advisor lets a main model consult a stronger model during a task. From 5 January 2027 it turns off "in the Claude Code CLI, Claude Desktop, and VS Code when you use Claude Code through Anthropic's own API and apps, except Claude Enterprise in AWS Marketplace." Anthropic's reason: "Models have become much more capable since we introduced the advisor, so most tasks no longer need a second model's input."

- **To keep it.** Claude Code's docs say to set `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` to `1` and restart. The variable needs Claude Code 2.1.353 or later. The changelog says this works "for now".
- **Cost.** When the advisor is on, its calls "count toward your plan's usage limits or are billed, depending on your plan and the advisor model."
- **Anthropic's advice.** Choose a single strong model with `/model`. For a second opinion, "ask Claude to use a subagent with that model."
- **Not the API tool.** The advisor server tool on the Claude API is still listed as beta, under the `advisor-tool-2026-03-01` header, with no deprecation notice in the part of its page we read.

The docs add that the advisor "isn't available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry."

### Claude Code: auto mode needs server-side checks from 16 February

Anthropic's 18 December notice says that "auto mode will require server-side safety checks, and client-side checks will stop working." To keep auto mode:

- **Claude products:** Claude Code 2.1.345 or later, Claude Desktop 19.9903.1 or later.
- **Gateways:** an LLM gateway or proxy must pass requests and responses through unchanged and route them to a Claude model.
- **Scripts and CI:** update Claude Code wherever `claude -p` runs. Agent SDK 0.3.345 or later for TypeScript, 0.2.192 or later for Python. For GitHub Actions, `@v1` or v1.0.298 or later.
- **Self-hosted runners:** Claude Code 2.1.345 or later, and remove `CLAUDE_CODE_AUTO_MODE_SERVER=0`.

"Otherwise, you may lose access to auto mode, and scripts, CI jobs, and runners may fail, in some cases without a clear error." From that date, settings that turn off the server-side checks no longer apply in Claude Code 2.1.345 or later.

Claude Code itself shipped 2.1.355 to 2.1.358 between 22 and 24 December. Three say only "Bug fixes and reliability improvements". In 2.1.358, auto mode on Windows now checks an `rm` in Git Bash whose target is not written out, "instead of asking or refusing". On 1 January the npm `latest` tag was 2.1.358 and the `stable` tag 2.1.352.

### Claude apps

- **Claude 3D Builds (21 December, beta).** Claude designs a 3D model from a description, photo, sketch or CAD file. It can simulate the design or run a stress test, which Anthropic calls "an estimate, so test anything that holds weight or affects safety in real life too." It exports STL or 3MF files for 3D printing and STEP files for other CAD software. Pro, Max and Ultra plans, on the web, the desktop app, iOS and Android.
- **Projects can message each other (22 December, beta).** One project can message your other projects. The first message asks for permission, with "Allow once" and "Always allow". Messaging can be turned off per project. Pro, Max and Ultra plans.
- **Model and effort in Claude Duet (21 December).** Users pick a model and effort level for chat and tasks in Settings. Pro, Max and Ultra plans, and Team plans where the organisation allows it.

### Claude Platform and admin APIs

From the Claude Platform release notes:

- **Cost and usage reports (22 December).** Reports "can now have `null` in `model`, `product`, and `context_window`", for data from 1 November 2026 (UTC), in the Usage and Cost Analytics API and the Claude Enterprise Analytics API. They also "show some costs during the month instead of after it closes. They aren't new charges." November and December totals can be higher than in reports saved earlier. Anthropic says to request both months again and replace the saved rows.
- **Claude Tag API (22 December, beta).** It can now manage a Claude Tag Bundle's service credentials and its allowed or blocked domains. Claude Enterprise only, with the `experimental-claude-tag-2026-10-21` header and an Enterprise Admin API key with the `write:claude_tag` scope.
- **Claude Academy enrollments (21 December).** The Admin API returns which members took which Claude Academy courses and who completed them, with the `read:academy` scope. Not available to organisations with HIPAA readiness enabled.

### Claude Desktop in third-party deployments: defaults that changed

Claude Desktop on third-party (3P) is a mode that "routes all model inference through a provider you configure", such as Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry or a gateway. Its 22, 29 and 31 December releases changed these defaults:

| Release | Change | To keep the earlier behaviour |
| --- | --- | --- |
| 19.56994.1 (22 December) | Where `autoModeEnabled` is `true`, new scheduled tasks and projects with a main chat start in Auto mode, where "its safety check decides on most actions in place of a person" | Not named; projects and tasks keep a mode a person picked |
| 19.56994.1 | A live artifact "no longer asks before it first uses Claude"; its requests count toward the organisation's usage | `artifactsClaudeEnabled: false` |
| 19.56994.1 | Claude can search earlier chats and read one when a user refers to it | "Search and reference chats" in Settings; admins can add the two `mcp__session_info__` tools to `disabledBuiltinTools` |
| 20.10192.0 (29 December) | Where the Enterprise Admin Console manages Desktop, Skip all approvals in tasks also covers Claude in Chrome; with Auto mode on, "Claude no longer asks about most websites" | Not named |
| 20.10192.0 | The built-in browser in Code sessions keeps users signed in to websites after Claude quits, and shares those sign-ins with tasks | Set Keep cookies to "Until quit" |
| 20.10192.0 | "Always allow" for `managedMcpServers` tools over SSH can last for later sessions on that host | `mcpPersistentAlwaysAllowEnabled: false` |
| 20.10192.0 | Web search results show each site's icon, "which the app gets from Google by the site's main domain" | `disableNonessentialServices` |
| 20.12914.0 (31 December) | In Code, most write tools of the built-in Microsoft 365 connector, "such as those that share or delete files, don't ask in Bypass permissions, or in Auto if Claude's safety check passes". Mail, Teams posts and calendar changes still ask | `ask` in `toolPolicy` |
| 20.12914.0 | A self-hosted Microsoft 365 server whose entry is named "Microsoft 365" or "m365" lets Claude read mail, calendars, Teams chats and files without asking | `ask` in `toolPolicy` |
| 20.12914.0 | Outside Auto mode, Claude saves a Slack draft in the user's own Slack without asking; sending still asks | `slack_send_message_draft` set to `ask` |
| 20.12914.0 | "Sync automatically" is on by default for new plugin marketplaces added in the Claude tab, so plugins "update about daily, with any new hooks and programs" | `disableNonessentialTelemetry` or `disableAutoUpdates` |
| 20.12914.0 | With `builtinBrowserDefaultDomainPolicy: block`, sites in `builtinBrowserAllowedDomains` open even if `allowedEgressHosts` leaves them out | Remove the site, or add it to `builtinBrowserBlockedDomains` |

The same releases add switches that are off by default or turn something off: `deniedModels` blocks single models or a family; `incognitoChatsEnabled` allows chats that "stay out of their history, memory, search, and your telemetry", although "your model provider still gets what they send"; `locationMetadataEnabled: false` stops Claude being told a user's time zone; `rateChatsEnabled: false` removes the rating buttons. Two new switches, off by default, widen what Claude can reach when turned on: `builtinBrowserDataImportEnabled` imports another browser's cookies so Claude can use those sites signed in, and with `mcpFileMentionsEnabled`, "what they type after @ goes to that service before they send the message." Release 19.56994.1 also removed `chatAdvancedFileAnalysisEnabled`, marked as breaking.

For MCP servers, 19.56994.1 adds `strictPluginOnlyCustomization: ["mcp"]`, which keeps MCP servers from users' and repositories' Claude Code files out. A server in `managedMcpServers` does the same "only until January 6, 2027, at the earliest." To keep them out after that, Anthropic says to update all devices to 19.56994.1, then set the key.

## Why it matters for builders

- **Find your advisor settings before 5 January.** Search scripts and team settings for `advisorModel`, `--advisor` and `/advisor`. Either pick one strong model, or set `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` knowing that Anthropic calls the feature deprecated and says the variable works "for now".
- **Audit every auto mode path before 16 February.** That means each CI job that runs `claude -p`, your Agent SDK and GitHub Action versions, self-hosted runners with `CLAUDE_CODE_AUTO_MODE_SERVER=0`, and any gateway that rewrites requests or responses. Anthropic warns that some failures come "without a clear error". See [LLM gateway architecture](/guides/llm-gateway-architecture/).
- **Desktop 3P admins: review your policy after the 29 and 31 December releases.** If your rules say a person approves writes to Microsoft 365, reads of a self-hosted Microsoft 365 server, or Slack drafts, set those tools to `ask` in `toolPolicy`. Decide whether plugins may update themselves with new hooks. See [human in the loop](/glossary/human-in-the-loop/).
- **Move MCP lockdown to the new key before 6 January.** If you rely on `managedMcpServers` to keep users' own MCP servers out, update devices to 19.56994.1 and set `strictPluginOnlyCustomization`. See [the MCP protocol](/tools/mcp-protocol/).
- **Fix cost dashboards.** Accept `null` in `model`, `product` and `context_window`, and pull November and December again. Totals you saved earlier for those months can be too low.
- **Do not trust a 3D Builds stress test for safety.** Anthropic's own words are that it is an estimate.

## What is not known yet

- **How long the advisor variable works.** Anthropic says "for now" and gives no end date.
- **The API advisor tool.** No deprecation notice in the part of its page we read; we did not read the last part of the page.
- **Project messaging.** The changelog does not say what one project can see of another, and we did not read the help article.
- **Later changes.** The Claude apps changelog had no entry after 22 December, and the Claude Platform release notes none after 22 December, when we read them on 1 January. The Claude status page refused our connection on 1 January, so incidents after the [outages entry](/news/ai-platform-outages-november-december-2026/) are not checked.

## Sources

1. Anthropic, Claude changelog, "The experimental advisor in Claude Code turns off in January" (21 December 2026; fetched 2027-01-01): [https://claude.com/changelog/claude-code-advisor-turns-off-by-default](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)
2. Anthropic, Claude Code docs, "Escalate hard decisions with the advisor tool" (fetched 2027-01-01): [https://code.claude.com/docs/en/advisor](https://code.claude.com/docs/en/advisor)
3. Anthropic, Claude Platform docs, "Advisor tool" (fetched 2027-01-01): [https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool)
4. Anthropic, Claude changelog, "Auto mode changes on February 16, 2027" (18 December 2026; fetched 2027-01-01): [https://claude.com/changelog/auto-mode-changes-february-16](https://claude.com/changelog/auto-mode-changes-february-16)
5. Anthropic, Claude Code CHANGELOG, versions 2.1.355 to 2.1.358 (fetched 2027-01-01): [https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
6. npm registry, "@anthropic-ai/claude-code" publish times and dist-tags (fetched 2027-01-01): [https://registry.npmjs.org/@anthropic-ai/claude-code](https://registry.npmjs.org/@anthropic-ai/claude-code)
7. Anthropic, Claude changelog, "Introducing Claude 3D Builds, now in beta" (21 December 2026; fetched 2027-01-01): [https://claude.com/changelog/design-3d-parts-in-claude](https://claude.com/changelog/design-3d-parts-in-claude)
8. Anthropic, Claude changelog, "Projects can now message each other" (22 December 2026; fetched 2027-01-01): [https://claude.com/changelog/projects-can-message-each-other](https://claude.com/changelog/projects-can-message-each-other)
9. Anthropic, Claude changelog, "You can now choose a model and effort level in Claude Duet" (21 December 2026; fetched 2027-01-01): [https://claude.com/changelog/choose-claude-duet-model-on-more-plans](https://claude.com/changelog/choose-claude-duet-model-on-more-plans)
10. Anthropic, Claude Platform release notes, entries of 21 and 22 December 2026 (fetched 2027-01-01): [https://platform.claude.com/docs/en/release-notes/overview](https://platform.claude.com/docs/en/release-notes/overview)
11. Anthropic, Claude Desktop changelog, versions 19.56994.1 (22 December), 20.10192.0 (29 December) and 20.12914.0 (31 December 2026) (fetched 2027-01-01): [https://claude.com/docs/cowork/changelog.md](https://claude.com/docs/cowork/changelog.md)
12. Anthropic, "Claude Desktop on third-party: Overview" (fetched 2027-01-01): [https://claude.com/docs/third-party/claude-desktop/overview.md](https://claude.com/docs/third-party/claude-desktop/overview.md)
13. Anthropic, "Introducing Claude Opus 5.6 and Claude Sonnet 5.6" (21 December 2026; fetched 2027-01-01), for the usage offer: [https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)

## Further reading

- [Claude Opus 5.6 and Sonnet 5.6](/news/claude-opus-5-6-sonnet-5-6/): the model launch of 21 December and Claude Code 2.1.354.
- [Anthropic says Claude sent chat titles to its fraud vendor Sift](/news/anthropic-sift-chat-titles-disclosure/): the privacy notices of the same week.
- [Claude Code](/tools/claude-code/): the terminal agent, auto mode and its settings.
- [Claude Cowork](/tools/claude-cowork/): Anthropic's desktop agent for knowledge work.
- [Claude and Anthropic](/tools/claude-anthropic/): the lineup and access routes.
- [Claude Tag in Slack](/news/anthropic-claude-agents-in-slack/): the product the Claude Tag API manages.
- [LLM gateway architecture](/guides/llm-gateway-architecture/): what a gateway must pass through unchanged.
- [Human in the loop](/glossary/human-in-the-loop/): deciding which actions a person approves.
- [Model retirements and price changes, January 2027](/news/model-retirements-and-price-changes-january-2027/): the dated changes of the coming weeks across vendors, including these Claude dates.
- [Outage reports, November to December 2026](/news/ai-platform-outages-november-december-2026/): Claude incidents to 31 December.
