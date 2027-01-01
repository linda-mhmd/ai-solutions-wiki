---
title: "MCP Events and Skills reach the SDKs, A2A spreads, agent frameworks drop Python 3.10 and .NET 8"
description: "No new MCP spec; the next is targeted for 30 March 2027. Events reached Beta, TypeScript SDK 2.6.0 and Python SDK 2.4.0 added Skills, Swift reached Tier 1. OpenAI's Agents SDK gained A2A, ADK and Agent Framework tightened A2A defaults, LangGraph 1.3 dropped Python 3.10."
date: 2026-12-17
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [mcp, model-context-protocol, a2a, agent-skills, agent-frameworks, langgraph, langchain, google-adk, openai-agents-sdk, microsoft-agent-framework, python, dotnet, developer-tools]
related:
  - tools/mcp-protocol
  - glossary/model-context-protocol
  - news/mcp-2026-07-28-stateless
  - news/mcp-turns-one
  - news/a2a-joins-agentic-ai-foundation
  - news/a2a-protocol-linux-foundation
  - news/agent-frameworks-2026
  - news/mcp-security-vulnerabilities-2026
  - tools/langgraph
  - tools/langchain
  - tools/microsoft-agent-framework
  - tools/claude-code
  - tools/github-copilot
---

The Model Context Protocol (MCP) shipped no new specification between mid-November and the end of December 2026. The newest release is still 2026-07-28. The project fixed a calendar instead: one specification every six months, with the next one targeted for 30 March 2027. The work moved into extensions. Events, which lets a client subscribe to upstream events from an MCP server, reached Beta on 20 November. On 17 December the TypeScript SDK 2.6.0 shipped experimental Events, Tasks and Skills, and the MCP project announced that the Swift SDK had reached Tier 1. Six other SDKs already had that status. A day later the Python SDK 2.4.0 added provisional Agent Skills support and dropped Python 3.10. Claude Code and the GitHub Copilot app picked up the extensions on the client side.

The Agent2Agent protocol (A2A) had no specification release either. Its support spread through the agent frameworks, and the new code ships with stricter defaults. The OpenAI Agents SDK gained an A2A client and an A2A executor. Google's Agent Development Kit (ADK) now turns A2A file URIs into a placeholder unless you allow them. Microsoft Agent Framework for .NET checks agent card hosts. In the same weeks several frameworks raised their minimum runtime: LangGraph 1.3.0 and the MCP Python SDK 2.4.0 need Python 3.11, and Agent Framework .NET 1.29.0 removed its .NET 8 and .NET 9 builds.

## What is actually different

### MCP: a fixed release calendar, no new specification

The releases page of the MCP specification repository lists 2026-07-28 (published 28 July 2026) as the newest specification on 31 December 2026. That revision is described in [MCP goes stateless](/news/mcp-2026-07-28-stateless/).

On 11 November the lead maintainers Den Delimarsky and David Soria Parra wrote: "we're moving MCP specification releases to a regular six-month schedule." Releases will generally come on the last Tuesday of March and September. "For the next release, we're targeting March 30, 2027." The version identifier will be `2027-03-30`.

The post gives its milestones as offsets from release day, not as dates. The dates in the right-hand column are this entry's arithmetic from 30 March 2027.

| Milestone, per the MCP release-cycle post | Before release | Date by arithmetic |
|---|---|---|
| Soft freeze: proposals Final and merged, no new features | 2.5 months | around mid-January 2027 |
| Tier 1 SDK betas | 1.5 months | around mid-February 2027 |
| Hard freeze: only critical security or release-blocking fixes | 1 month | around the end of February 2027 |
| Release | none | 30 March 2027 (a Tuesday) |

### MCP extensions: where each one stands

The MCP extensions overview (fetched 31 December) defines three stages: Experimental, Beta and Stable. At Beta, "Real usage is welcome. Breaking changes are documented." Each Beta extension states whether it is meant to become Stable or move into the core specification. The page also says: "Extensions are always disabled by default and require explicit opt-in from the developer, at every stage."

| Extension | Stage on 31 December 2026 | What it does, in the overview's words |
|---|---|---|
| Events | Beta, destination not yet stated | "Subscribe to upstream events and receive them by polling, push or webhook." |
| Skills over MCP | Beta, destination not yet stated | "Discover workflow instructions and read supporting files through MCP resources." |
| MCP Tasks | Beta, to Core | "Asynchronous task execution for long-running operations, with polling, mid-flight input, and durable handles." |
| Server Cards | Beta, destination not yet stated | "Lets clients discover a server's metadata before connecting to it." |
| MCP Apps | Stable | Interactive UI elements (charts, forms, video players) inline in conversations |
| OAuth Client Credentials, Enterprise-Managed Authorization | Stable | Authorization mechanisms beyond the core specification |

The extension repositories date the two Beta moves. The Events specification was committed at Beta on 19 November and merged on 20 November 2026 (ext-events pull request #24, SEP-3415). Skills moved to Beta on 29 October 2026, just before this period (ext-skills commit "Move the Skills specification to specification/beta/").

Agent Skills, the skill format that Skills over MCP serves, joined the Linux Foundation's Agentic AI Foundation on 22 October 2026. The foundation's press release says it was "contributed by Anthropic" and calls it "an open format for giving agents new capabilities and domain expertise." MCP and A2A are already projects of the same foundation; see [A2A joins the Agentic AI Foundation](/news/a2a-joins-agentic-ai-foundation/).

### SDKs and clients that picked up the extensions

| Release | Date | What changed, per its release notes or changelog |
|---|---|---|
| MCP TypeScript SDK 2.6.0 | 17 December | New and experimental: Events (SEP-3415), Tasks ("tools can return a task that the client polls") and Skills ("serve them with `extensions: [skills]`"). `attach()` is deprecated |
| MCP Python SDK 2.4.0 | 18 December | A built-in OAuth client (`mcp.client.oauth`), "provisional Agent Skills support", public extension points and middleware, Python 3.15 support. Drops Python 3.10. `OAuthClientProvider` is deprecated |
| MCP Swift SDK 1.0.0 | 16 December (release), 17 December (Tier 1 post) | Reaches Tier 1 |
| Microsoft Agent Framework .NET 1.29.0 | 7 December | Breaking: replaces its resource- and archive-based skill discovery with the MCP skills extension. Servers must advertise `io.modelcontextprotocol/skills` and implement `skills/list` and `skills/get` |
| Claude Code 2.1.332 | 24 November (npm) | "Added skills from MCP servers (beta)", shown as `server:skill` in the `/` menu |
| Claude Code 2.1.349 | 16 December (npm) | "Added subscribing to events from MCP servers (opt-in beta on Pro, Max and Ultra)" |
| Claude Code 2.1.353 | 18 December (npm) | "Skills from MCP servers are now generally available" |
| GitHub Copilot app | 16 December | "interactive Model Context Protocol (MCP) Apps in the GitHub Copilot app in public preview" |

Claude Code's changelog carries no dates. The dates above are the npm publish times. The newest patch releases on 31 December, according to the GitHub releases pages, are Python SDK 2.4.1 (21 December) and, on the older 1.x line, TypeScript SDK 1.32.3 (17 December). PyPI lists the 2.4.1 files as uploaded on 23 December.

### Swift becomes the seventh Tier 1 SDK

The MCP blog post of 17 December says the Swift SDK reached Tier 1 with its 1.0.0 release, with "a 100% conformance pass rate across both scored spec versions" (2025-11-25 and 2026-07-28). It joins TypeScript, Python, C#, Go, Rust and Ruby. According to the post, Tier 1 means the SDK supports every non-experimental feature and passes all conformance tests. Its maintainers commit to supporting each new specification by its release day, to looking at reported issues within two business days, and to fixing critical bugs within a week. The conformance result is the project's own.

### Scale, by the project's own count

In "Two Years of MCP Builders" (24 November) the maintainers write that "our SDKs just crossed 5 billion total downloads, and more than 4.5 billion of those came in the past year alone." The chart note says the count "covers the Python, TypeScript, C#, Rust, and Ruby SDKs", with C# and Rust "included where monthly data is available". Go and Swift are not in that list. The figure has not been checked independently.

### The MCP Registry: 17 advisories

Between 14 November and 31 December 2026 the official MCP Registry repository published 17 security advisories (1 High, 9 Medium and 7 Low, by count from the GitHub API on 1 January 2027), among them an unauthorized-publishing flaw fixed in v1.8.22 (GHSA-gffq-g4jm-4rph) and a token leak in `mcp-publisher` fixed in 1.8.58 (GHSA-wf9q-5m7r-8266). The [November and December security roundup](/news/ai-agent-security-roundup-november-december-2026/) describes them and gives the minimum versions.

### A2A: no specification release, more framework support, stricter defaults

The newest tag in the A2A repository on 31 December is v1.1.0-rc, from a commit of 29 October 2026. The newest full release is v1.0.1 (28 May 2026). There was no A2A specification release in the period. Support grew in the frameworks instead:

| Framework release | Date | A2A change, per its release notes |
|---|---|---|
| OpenAI Agents SDK 0.28.0 | 18 December | "add an optional typed A2A client for Python agents". A2A fixes in the same release check request size before copying message fields |
| OpenAI Agents SDK 0.29.0 | 21 December | "add an optional A2A Agent executor", which exposes Agents SDK runs over A2A. Rejects malformed agent card entries and oversized continuations |
| Google ADK 2.16.0 | 3 December | The default in-memory A2A task store "now drops finished tasks after 1 hour (capped at 10,000 tasks) and scopes authenticated tasks to their creator". Pass an explicit `task_store` or `task_store_uri` for longer retention |
| Google ADK 2.17.0 | 15 December (GitHub release 17 December) | "A2A file URIs now become a text placeholder by default", to stop untrusted A2A callers "directing the model to fetch arbitrary caller-chosen file URIs". Opt in with `FileUriPolicy.allow_prefixes(...)` or `FileUriPolicy.allow_all()`. `@a2a_experimental` now emits a `DeprecationWarning`. The same release can export a full ADK `App` as an MCP server with `to_mcp_server` |
| Microsoft Agent Framework .NET 1.29.0 | 7 December (GitHub release 8 December) | Breaking: the `Microsoft.Agents.AI.A2A` client becomes a release candidate, and `A2AAgentCardExtensions` becomes `AgentCardExtensions`. Agent card destinations are checked against `allowedHosts`. The default A2A hosting server is message-only and returns `UnsupportedOperation` for task operations |
| Microsoft Agent Framework Python 1.28.0 | 15 December | `FoundryToolbox` works without a protocol host. Serving agents and workflows over A2A needs the optional A2A package |

### Frameworks raise their floors

| Project | Release, date | Floor raised or feature removed, per release notes and PyPI |
|---|---|---|
| LangGraph | 1.3.0, 8 December | Drops Python 3.10 in langgraph, prebuilt, the CLI and the Python SDK. PyPI lists `>=3.11` for 1.3.0. The last 1.2.x release, 1.2.25 (1 December), still allows 3.10. Latest: 1.3.6 (22 December) |
| MCP Python SDK | 2.4.0, 18 December | Python 3.11 or newer: "pip and uv on Python 3.10 will continue installing `2.3.0`." |
| LangChain | 1.5.0, 11 November (just before the period) | PyPI lists Python `>=3.11.0` from 1.5.0 on. The last 1.4.x release, 1.4.10 (10 November), still allows 3.10 |
| Microsoft Agent Framework .NET | 1.29.0, 7 December | "[BREAKING] Add `net11.0` support and remove `net8.0` and `net9.0` assets." Retarget to `net10.0` or `net11.0`. The `netstandard2.0` and `net472` targets stay where packages already had them |
| Google ADK | 2.15.0, 19 November | Breaking: "Interactive Visual Agent Builder removed from ADK Web". Agents built with it are Agent Config YAML and still run. Security hardening: "`McpInstructionProvider` no longer auto-fills prompt arguments from `session.state`." |
| OpenAI Agents SDK | 0.25.0, 17 November | "removes the beta Runloop sandbox provider". Runloop users "should preserve their workspace data before switching providers", or stay on 0.24.0 while they migrate |

LangChain also moved from 1.5 to 1.7. Version 1.6.0 (10 December) adds a "native tool search mode" and tool search middleware. Version 1.7.0 (15 December, UTC) deprecates "the agent's v3 event streaming hooks". Version 1.7.1 (21 December) is the latest.

Two frameworks are still below 1.0: the OpenAI Agents SDK at 0.30.0 (24 December) and LlamaIndex at 0.14.26 (13 November). PyPI shows that OpenAI Agents SDK 0.30.0 still accepts Python 3.10.

## Why it matters for builders

- **Check what a Python 3.10 environment actually installs.** The MCP release notes say pip and uv on Python 3.10 keep installing `mcp` 2.3.0, so an upgrade there does not fail, it stays on the older release. LangGraph 1.3.0 declares the same 3.11 floor on PyPI, so a 3.10 environment cannot install it. Read the versions in your lock file rather than assume an upgrade went through. LangChain has required 3.11 since 1.5.0. If you still run 3.10, plan the move to 3.11 or newer now.
- **Retarget .NET 8 and .NET 9 services before taking Agent Framework 1.29.** The release notes name `net10.0` or `net11.0`. The same release has breaking changes in the A2A, hosting, Copilot, MCP skills and several other packages, so read the migration note for each package you use.
- **Treat Events and Skills over MCP as Beta.** Both are off by default and need explicit opt-in. The TypeScript SDK marks its support experimental and the Python SDK calls Skills provisional. Pin SDK versions. Watch the extension's `revision` string: the overview says a Beta extension that makes a breaking change should increment it, and a peer that sees a revision it does not know should not enable the extension.
- **If you serve skills, move to the extension shape.** Agent Framework .NET 1.29 expects `io.modelcontextprotocol/skills` with `skills/list` and `skills/get`. The TypeScript SDK now serves skills with `extensions: [skills]` and deprecates `attach()`.
- **Put any specification proposal on the calendar.** If you want a change in the 2027-03-30 specification, the soft freeze falls around mid-January 2027 by this entry's arithmetic. Tier 1 SDK betas are due one and a half months before release, around mid-February by the same arithmetic. That is the time to test your servers and clients against them.
- **Decide on the new A2A defaults instead of reverting them.** ADK now blocks caller-chosen file URIs and drops finished tasks after an hour. Agent Framework .NET checks agent card hosts and serves messages only. Each has an opt-in. Prefer `FileUriPolicy.allow_prefixes(...)` with specific prefixes over `allow_all()`, and pass specific hosts to `allowedHosts`: per the release notes, `null` allows any host.
- **A2A without a separate library.** Teams on the OpenAI Agents SDK can now call and expose A2A agents from the SDK itself, as optional features.
- **ADK agents that use MCP prompts** must pass `arguments=` to `McpInstructionProvider`. It no longer fills them from session state.
- **MCP Registry publishers** should check their listings for versions they did not publish, upgrade `mcp-publisher` to 1.8.58 or later, and revoke any token that may have reached an untrusted registry. See the [security roundup](/news/ai-agent-security-roundup-november-december-2026/) for the details.
- **Runloop sandbox users on the OpenAI Agents SDK** need to migrate workspace data before upgrading past 0.24.0.

## What is not known yet

- What goes into the 2027-03-30 specification. Of the Beta extensions, only Tasks has a stated destination (Core). For Events, Skills over MCP and Server Cards the overview says "not yet stated".
- A date for a final A2A 1.1.0. The repository has the v1.1.0-rc tag, and its releases and tags pages give no date for a final release.
- The technical details of the MCP Registry flaw GHSA-gffq-g4jm-4rph, which the advisory withholds.
- Which GitHub Copilot plans include MCP Apps in the Copilot app: not published in the changelog post.
- Independent confirmation. The 5 billion download count and the Swift conformance result are the MCP project's own. Every framework change here comes from the projects' own release notes. This entry did not test the features.

## Sources

1. Model Context Protocol blog, "A More Predictable Release Cycle for MCP" (11 November 2026): [https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/)
2. GitHub, modelcontextprotocol/modelcontextprotocol, specification releases (newest 2026-07-28, published 28 July 2026; fetched 2026-12-31): [https://github.com/modelcontextprotocol/modelcontextprotocol/releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)
3. Model Context Protocol, "Extensions Overview" (documentation page; fetched 2026-12-31): [https://modelcontextprotocol.io/extensions/overview](https://modelcontextprotocol.io/extensions/overview)
4. GitHub, modelcontextprotocol/ext-events, pull request #24, "Add Events extension spec at Beta (SEP-3415)" (merged 20 November 2026): [https://github.com/modelcontextprotocol/ext-events/pull/24](https://github.com/modelcontextprotocol/ext-events/pull/24)
5. GitHub, modelcontextprotocol/ext-skills, commit "Move the Skills specification to specification/beta/ (SEP-3392) (#161)" (29 October 2026): [https://github.com/modelcontextprotocol/ext-skills/commit/ff224337b01f0c9b18b81dcf99eefe66e9a52b5c](https://github.com/modelcontextprotocol/ext-skills/commit/ff224337b01f0c9b18b81dcf99eefe66e9a52b5c)
6. Linux Foundation, "Agentic AI Foundation Announces Four New Projects: Agent Skills, Open Responses, OpenEnv, and OpenSandbox" (22 October 2026): [https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox](https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox)
7. GitHub, MCP TypeScript SDK release "2.6.0" (17 December 2026): [https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0)
8. GitHub, MCP Python SDK release "v2.4.0 - New OAuth client, Skills, extensions API, and middleware" (18 December 2026): [https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0)
9. Model Context Protocol blog, "The Official Swift SDK for MCP Reaches Tier 1" (17 December 2026): [https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)
10. GitHub, MCP Swift SDK release "1.0.0" (16 December 2026): [https://github.com/modelcontextprotocol/swift-sdk/releases/tag/1.0.0](https://github.com/modelcontextprotocol/swift-sdk/releases/tag/1.0.0)
11. Model Context Protocol blog, "Two Years of MCP Builders" (24 November 2026): [https://blog.modelcontextprotocol.io/posts/mcp-turns-two/](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)
12. Anthropic, Claude Code "CHANGELOG.md", entries 2.1.332, 2.1.349 and 2.1.353 (fetched 2026-12-31): [https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
13. npm, "@anthropic-ai/claude-code" registry metadata, publish times (fetched 2026-12-31): [https://registry.npmjs.org/@anthropic-ai/claude-code](https://registry.npmjs.org/@anthropic-ai/claude-code)
14. GitHub Changelog, "MCP Apps in the GitHub Copilot app" (16 December 2026): [https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/](https://blog.github.com/changelog/2026-12-16-mcp-apps-in-ghcp-app-public-preview/)
15. GitHub, MCP Registry advisory GHSA-gffq-g4jm-4rph, "Authentication weakness could allow unauthorized publishing" (6 December 2026): [https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-gffq-g4jm-4rph](https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-gffq-g4jm-4rph)
16. GitHub, MCP Registry advisory GHSA-wf9q-5m7r-8266, "MCP Publisher could send a GitHub personal access token to an unintended registry" (30 December 2026): [https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-wf9q-5m7r-8266](https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-wf9q-5m7r-8266)
17. GitHub, a2aproject/A2A, tags (newest v1.1.0-rc, commit of 29 October 2026; fetched 2026-12-31): [https://github.com/a2aproject/A2A/tags](https://github.com/a2aproject/A2A/tags)
18. GitHub, a2aproject/A2A, releases (newest full release v1.0.1, 28 May 2026; fetched 2026-12-31): [https://github.com/a2aproject/A2A/releases](https://github.com/a2aproject/A2A/releases)
19. GitHub, OpenAI Agents SDK release "v0.28.0" (18 December 2026): [https://github.com/openai/openai-agents-python/releases/tag/v0.28.0](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)
20. GitHub, OpenAI Agents SDK release "v0.29.0" (21 December 2026): [https://github.com/openai/openai-agents-python/releases/tag/v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)
21. GitHub, OpenAI Agents SDK release "v0.25.0" (17 November 2026): [https://github.com/openai/openai-agents-python/releases/tag/v0.25.0](https://github.com/openai/openai-agents-python/releases/tag/v0.25.0)
22. PyPI, "openai-agents 0.30.0" (24 December 2026): [https://pypi.org/project/openai-agents/0.30.0/](https://pypi.org/project/openai-agents/0.30.0/)
23. GitHub, Google ADK release "v2.15.0" (19 November 2026): [https://github.com/google/adk-python/releases/tag/v2.15.0](https://github.com/google/adk-python/releases/tag/v2.15.0)
24. GitHub, Google ADK release "v2.16.0" (3 December 2026): [https://github.com/google/adk-python/releases/tag/v2.16.0](https://github.com/google/adk-python/releases/tag/v2.16.0)
25. GitHub, Google ADK release "v2.17.0" (15 December 2026, published on GitHub 17 December 2026): [https://github.com/google/adk-python/releases/tag/v2.17.0](https://github.com/google/adk-python/releases/tag/v2.17.0)
26. GitHub, Microsoft Agent Framework release "dotnet-1.29.0" (7 December 2026, published on GitHub 8 December 2026): [https://github.com/microsoft/agent-framework/releases/tag/dotnet-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/dotnet-1.29.0)
27. GitHub, Microsoft Agent Framework release "python-1.28.0" (15 December 2026): [https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0)
28. GitHub, LangGraph release "1.3.0" (8 December 2026): [https://github.com/langchain-ai/langgraph/releases/tag/1.3.0](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)
29. PyPI, "langgraph 1.3.0" (8 December 2026): [https://pypi.org/project/langgraph/1.3.0/](https://pypi.org/project/langgraph/1.3.0/)
30. PyPI, "mcp 2.4.0" (18 December 2026): [https://pypi.org/project/mcp/2.4.0/](https://pypi.org/project/mcp/2.4.0/)
31. PyPI, "langchain 1.5.0" (11 November 2026): [https://pypi.org/project/langchain/1.5.0/](https://pypi.org/project/langchain/1.5.0/)
32. GitHub, LangChain release "langchain==1.6.0" (10 December 2026): [https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.6.0](https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.6.0)
33. GitHub, LangChain release "langchain==1.7.0" (15 December 2026, UTC): [https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.7.0](https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.7.0)
34. GitHub, LangChain release "langchain==1.7.1" (21 December 2026): [https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.7.1](https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.7.1)
35. GitHub, LlamaIndex release "v0.14.26" (13 November 2026): [https://github.com/run-llama/llama_index/releases/tag/v0.14.26](https://github.com/run-llama/llama_index/releases/tag/v0.14.26)
36. PyPI, "langgraph" release history (1.2.25 on 1 December 2026, latest 1.3.6 on 22 December 2026; fetched 2026-12-31): [https://pypi.org/project/langgraph/#history](https://pypi.org/project/langgraph/#history)
37. PyPI, "langchain 1.4.10" (10 November 2026): [https://pypi.org/project/langchain/1.4.10/](https://pypi.org/project/langchain/1.4.10/)
38. PyPI, "mcp 2.4.1" (files uploaded 23 December 2026): [https://pypi.org/project/mcp/2.4.1/](https://pypi.org/project/mcp/2.4.1/)
39. GitHub, MCP Python SDK release "v2.4.1" (21 December 2026): [https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1)
40. GitHub, MCP TypeScript SDK release "1.32.3" (17 December 2026): [https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.3](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.3)
41. GitHub, modelcontextprotocol/registry, repository security advisories (17 published 14 November to 31 December 2026; read through the GitHub API on 1 January 2027): [https://github.com/modelcontextprotocol/registry/security/advisories](https://github.com/modelcontextprotocol/registry/security/advisories)

## Further reading

- [Model Context Protocol](/tools/mcp-protocol/): how MCP servers, transports and authorization work.
- [What is MCP?](/glossary/model-context-protocol/): the protocol explained from scratch.
- [MCP goes stateless](/news/mcp-2026-07-28-stateless/): the 2026-07-28 specification, still the current one.
- [MCP turns one](/news/mcp-turns-one/): Tasks, the registry and Apps in the protocol's first year.
- [A2A joins the Agentic AI Foundation](/news/a2a-joins-agentic-ai-foundation/) and [A2A moves to the Linux Foundation](/news/a2a-protocol-linux-foundation/): where A2A is governed.
- [Agent security roundup, November to December 2026](/news/ai-agent-security-roundup-november-december-2026/): the agent security advisories of those weeks.
- [MCP security vulnerabilities in 2026](/news/mcp-security-vulnerabilities-2026/): the earlier MCP CVEs.
- [The agent-framework layer matures](/news/agent-frameworks-2026/): ADK 2.0, Pydantic AI 2.0 and CrewAI 1.15 in mid-2026.
- [LangGraph](/tools/langgraph/), [LangChain](/tools/langchain/) and [Microsoft Agent Framework](/tools/microsoft-agent-framework/): three of the frameworks that raised their floors.
- [Claude Code](/tools/claude-code/) and [GitHub Copilot](/tools/github-copilot/): two clients that picked up MCP extensions.
