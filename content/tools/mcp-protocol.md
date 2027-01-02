---
title: "Model Context Protocol (MCP): Universal Tool Interface for AI Agents"
description: "What the Model Context Protocol is, how it enables AI agents to use tools through a standard interface, and server/client architecture."
date: 2026-03-25
categories: [Tools]
tags: ["ai-agents", "intermediate", "mcp", "tool-use", "agents", "protocol", "integration"]
last_updated: 2026-12-31
lastmod: 2026-12-31
last_verified: 2026-09-25
---

Model Context Protocol (MCP) is an open standard for connecting AI models to external tools, data sources, and services. Developed by Anthropic and released as open source in November 2024, it was donated on 9 December 2025 to the Agentic AI Foundation, a directed fund under the Linux Foundation. It defines a uniform interface through which any AI model can discover and invoke capabilities without bespoke integration code per tool.

Official specification and documentation: https://modelcontextprotocol.io/

## The Problem MCP Solves

Before MCP, integrating an AI model with tools required writing custom integration code for every model-tool combination. A RAG pipeline using Claude needed different code to connect to databases, APIs, and file systems than a similar pipeline using an OpenAI model. If you added a new tool, you rewrote integrations for each model. This created an N x M problem - N models by M tools.

MCP solves this by defining a standard wire protocol. Any MCP-compatible tool (MCP server) can be used by any MCP-compatible model host (MCP client). Build the tool once, use it with any compliant model.

## Architecture: Servers and Clients

**MCP servers** expose capabilities. A server defines:
- **Tools** - functions the model can call (e.g., `search_database`, `create_calendar_event`, `run_code`)
- **Resources** - data the model can read (e.g., file contents, database records)
- **Prompts** - reusable prompt templates the model can invoke

Servers can be local processes (running on the same machine as the model host) or remote services accessed over the Streamable HTTP transport, which replaced the original HTTP plus Server-Sent Events (SSE) transport in 2025.

**MCP clients** are the model hosts - applications that orchestrate model calls and handle tool invocations. Claude Desktop, Claude Code, ChatGPT, GitHub Copilot in VS Code, Cursor (now Grok Build), Gemini CLI, and custom applications built with the MCP client SDK all act as clients.

## How Tool Invocation Works

1. The client connects to (or starts) an MCP server and requests its tool list (`tools/list`). Since the 2026-07-28 specification revision there is no `initialize` handshake or session: each request carries its protocol version and capabilities
2. The tool list is added to the model's context (system prompt or tool definitions)
3. The model generates a tool call (name, arguments as JSON)
4. The client routes the call to the MCP server (`tools/call`)
5. The server executes the tool and returns a result
6. The result is added to the model's context and the loop continues

This protocol is transport-agnostic: local servers use stdio, remote servers use Streamable HTTP. See [MCP goes stateless](/news/mcp-2026-07-28-stateless/) for the 2026-07-28 revision. The client handles transport; the model sees only JSON tool definitions and results.

## Specification releases and extensions (December 2026)

No new specification has shipped since 2026-07-28: on 31 December 2026 that is still the latest release in the specification repository. On 11 November 2026 the project announced that "we're moving MCP specification releases to a regular six-month schedule", generally on the last Tuesday of March and September, and that "For the next release, we're targeting March 30, 2027." The post gives the freezes as offsets from release day: a soft freeze two and a half months before, Tier 1 SDK betas one and a half months before, and a hard freeze one month before. By arithmetic from those offsets, the soft freeze for 2027-03-30 falls around mid-January 2027 and the hard freeze around the end of February 2027.

New features now arrive as **extensions**. Each extension is Experimental, Beta or Stable, and "Extensions are always disabled by default and require explicit opt-in from the developer, at every stage." The official extensions overview, fetched 31 December 2026, lists:

| Extension | Stage | What it does |
|---|---|---|
| OAuth Client Credentials | Stable | Client credentials flow for machine-to-machine authentication |
| Enterprise-Managed Authorization | Stable | Centralised access control for enterprise environments |
| MCP Apps | Stable | Interactive UI elements (charts, forms, video players) inline in conversations |
| MCP Tasks | Beta, to Core | Asynchronous tasks for long-running operations, with polling and durable handles |
| Skills over MCP | Beta, destination not yet stated | Discover Agent Skills and read their files through MCP resources |
| Server Cards | Beta, destination not yet stated | Discover a server's metadata before connecting |
| Events | Beta, destination not yet stated | "Subscribe to upstream events and receive them by polling, push or webhook." |

The Events specification was added at Beta in the `ext-events` repository by pull request #24, opened 19 November and merged 20 November 2026. Beta means breaking changes are allowed but "expected to be rare", so pin SDK versions when you build on Events, Tasks or Skills.

## Building MCP Servers

MCP servers can be written in any language with an available SDK. Seven SDKs are Tier 1: TypeScript, Python, C#, Go, Rust, Ruby and, since its 1.0.0 release (16 December 2026, announced as Tier 1 on 17 December), Swift. A minimal server in Python:

```python
from mcp.server import MCPServer

mcp = MCPServer("my-server")

@mcp.tool()
def get_weather(city: str) -> str:
    """Return the current weather for a city."""
    return fetch_weather(city)
```

This uses the high-level `MCPServer` API from the Python SDK 2.x line; type hints and the docstring become the tool's JSON schema and description. Code written against SDK 1.x imported `FastMCP` from `mcp.server.fastmcp` instead.

Current SDK releases on 31 December 2026:

- **Python `mcp` 2.4.1** (GitHub release 21 December 2026; uploaded to PyPI on 23 December 2026, UTC). Version 2.4.0 (18 December) added a built-in OAuth client (`mcp.client.oauth`) and provisional Agent Skills support (`mcp[skills]`), and it requires Python 3.11 or later. The release notes say: "Python 3.10 is no longer supported; pip and uv on Python 3.10 will continue installing `2.3.0`."
- **TypeScript SDK 2.6.0** (17 December 2026), which adds experimental Events ("subscribe to server events by polling, push or webhook"), Tasks and Skills. The 1.x line is at **1.32.3** (17 December 2026).

## Security notes: minimum safe SDK versions (October 2026)

Three SDK advisories, added to the GitHub Advisory Database in October 2026, set new minimum versions. Each is a GitHub advisory from the MCP SDK maintainers. The Python advisory first appeared in the SDK repository on 30 September 2026, and there the maintainers rate it High; the severities below are the GitHub Advisory Database ratings, with the repository rating noted where it differs.

| Package | Minimum safe version | Advisory | What it fixes |
|---|---|---|---|
| `mcp` (Python), 1.x | **1.30.0** | GHSA-84m7-p3x7-pcfv / CVE-2026-59951, Medium in the GitHub Advisory Database (CVSS 4.0 6.9); High in the repository advisory (CVSS 3.1 7.5) | Streamable HTTP servers in stateful mode (the default) never reclaimed sessions, so any client that could reach the endpoint could grow server memory without bound |
| `mcp` (Python), 2.x | **2.2.0** | same | same; 2.2.0 adds `session_idle_timeout` (default 1800 s) and `max_sessions` (default 10000) |
| `@modelcontextprotocol/server` | **2.3.0** | GHSA-jm63-cq47-j5jp / CVE-2026-111770, High | A shared transport or shared `McpServer` instance could deliver one HTTP client's responses to another, because messages were matched by JSON-RPC `id` alone and "SDK clients number requests from 0, so ids collide in normal use" |
| `@modelcontextprotocol/sdk` (1.x) | **1.32.0** | GHSA-rvq5-wwqv-78pq / CVE-2026-111771, Medium | Bearer authentication could not check a token's audience, so a token issued for another service was accepted |
| `@modelcontextprotocol/server` (2.x) | **2.3.0**, with `@modelcontextprotocol/express` **2.0.2** and `@modelcontextprotocol/server-legacy` **2.3.1** | same | same |

Two of these need code changes, not just an upgrade:

- **Shared transports.** The TypeScript advisory says that "Until this release, the README examples of `@modelcontextprotocol/hono`, `express`, `fastify` and `node` showed that pattern", meaning one transport or server created once at startup. From 2.3.0 the SDK "now refuses to be shared, so an affected app fails requests after upgrading". Build a new `McpServer` and transport per request, keep one per session with `sessionIdGenerator`, or pass `createMcpHandler()` a factory. `@modelcontextprotocol/sdk` 1.26.0 and later is not affected by this one.
- **Audience check.** "Upgrading alone changes nothing." The fix adds an `expectedResource` option that is off by default. Pass `expectedResource` to `requireBearerAuth()` and return the token's audience from `verifyAccessToken()` as `AuthInfo.resource`; with only the first change, every request gets a 401. On versions you cannot upgrade, reject tokens whose `aud` does not include your server inside `verifyAccessToken()`.

For the Python session issue, servers using `stateless_http=True` (1.12.0 or later), stdio or SSE are not affected. Newer releases exist (on 31 December 2026: TypeScript SDK 1.32.3 and `@modelcontextprotocol/server` 2.6.0, both 17 December 2026, and Python `mcp` 2.4.1, released on GitHub on 21 December 2026 and uploaded to PyPI on 23 December 2026); the versions in the table are the minimums the advisories name. See [MCP security vulnerabilities in 2026](/news/mcp-security-vulnerabilities-2026/) and the [October 2026 agent security roundup](/news/ai-agent-security-roundup-october-2026/).

### The reference git server now trusts the repository (December 2026)

On 11 December 2026 the reference servers repository released v2.8.0 with `mcp-server-git` 2026.12.11. Its release notes say: "this release removes the server's hardening against hostile repositories." The server now follows Git's own security model: "The repository it operates on is trusted, the way you trust a repository when you run `git` in it yourself ... Point the server only at repositories you trust."

- **Still defended.** A tool call whose arguments reach outside `--repository`, inject an option into a Git command, or expose a credential is still refused.
- **No longer defended.** A repository's own configuration, hooks, attributes or contents making Git run a program, or reach outside the repository, is no longer blocked. An agent that points the server at a cloned pull request or a dependency can now run that repository's hooks and filters by design.
- **Why.** In issue #5839 (opened 7 December, closed 11 December 2026) the maintainers write that "each fix has exposed the next bypass" and that `server.py` "grew from 725 lines in v2.0.0 to 3,873 in v2.7.0".
- **The version number hides it.** The notes warn that the server "uses date-based versions, so this version number cannot signal it". Upgrading from 2026.12.5 to 2026.12.11 removes protections. Advisory GHSA-6hqx-gqrx-c5r2 (High, CVSS 3.1 7.8, fixed in 2026.11.11) now carries the update: "`mcp-server-git` 2026.12.11 and later no longer include this hardening." The latest release on PyPI on 31 December 2026 is 2026.12.25.

Two caveats the maintainers document themselves: "An agent that can also write inside a repository's `.git` directory with another tool (for example the `filesystem` server) can plant configuration that the git server then runs", and "The Docker image sets `safe.directory '*'`, which trusts every mounted repository." Do not pair the git server with a tool that can write `.git`, do not mount untrusted repositories into the Docker image, and work on untrusted code in an isolated sandbox.

The same release fixes `mcp-server-fetch` and completes a `server-filesystem` fix: "Upgrade `mcp-server-fetch` to 2026.12.11 and `@modelcontextprotocol/server-filesystem` to 2.4.3."

Two later releases raised those versions again:

- **v2.9.0 (18 December 2026)** fixes a Low advisory in `server-filesystem` (GHSA-rppc-7pwm-qf4p, affected through 2.4.3, fixed in 2.5.0) and a Low credential leak in `mcp-server-git` (GHSA-3vc8-qc33-7g2j, fixed in 2026.12.18).
- **v2.10.0 (25 December 2026)** fixes a High advisory in `mcp-server-git`, GHSA-wmqp-mjqx-wrvr: error messages could return "a credential in a remote's URL" to the model. It affects versions through 2026.12.18 and is fixed in 2026.12.25.

Taken together, the three release notes name these fixed versions: `mcp-server-git` 2026.12.25, `mcp-server-fetch` 2026.12.11 and `@modelcontextprotocol/server-filesystem` 2.5.0. On 31 December 2026 the latest `server-filesystem` on npm is 2.6.0 (25 December). The TypeScript servers moved from date versions to semantic versions, and the notes say package managers rank the new versions "below every 2025.x and 2026.x version", so they are not offered as an upgrade. If you are on a date version, install a semantic version explicitly, for example `npm install @modelcontextprotocol/server-filesystem@2.6.0`.

## MCP in AI Pipelines on AWS

MCP servers can expose AWS services as tools for agents. An agent hosted on Amazon Bedrock AgentCore (or built with Strands Agents) with an attached MCP server gains access to DynamoDB, S3, and custom Lambda functions through a uniform tool interface, without hardcoding API calls in the agent framework. Strands Agents supports MCP servers natively, and AgentCore Gateway can expose existing APIs and Lambda functions as MCP tools, making this a practical pattern for AWS-native agent development. The older Bedrock Agents service (now "Bedrock Agents Classic") closed to new customers on 30 July 2026, so new AWS agent builds should target AgentCore.

## Related Articles

- [Bedrock AgentCore]({{< relref "bedrock-agentcore.md" >}}) - runtime that hosts MCP-compatible agents
- [Strands Agents]({{< relref "strands-agents.md" >}}) - framework with native MCP support
- [AI Agents]({{< relref "/glossary/ai-agents.md" >}}) - agent fundamentals
- [AI agent security roundup, October 2026](/news/ai-agent-security-roundup-october-2026/) - the MCP SDK advisories in context
- [MCP Events and Skills reach the SDKs](/news/mcp-a2a-agent-frameworks-december-2026/) - the December 2026 SDK releases and the 2027-03-30 spec date

## Sources

1. Model Context Protocol specification, revision 2026-07-28 (changelog and transports). https://modelcontextprotocol.io/specification/2026-07-28/changelog
2. Anthropic. "Donating the Model Context Protocol and establishing the Agentic AI Foundation." 9 December 2025. https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation
3. MCP Python SDK README (`MCPServer` quickstart). https://github.com/modelcontextprotocol/python-sdk
4. AWS. "Amazon Bedrock Agents Classic maintenance mode." https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
5. MCP Python SDK releases (v2.3.0, 2 October 2026; v2.4.1, 21 December 2026, latest on 1 January 2027). https://github.com/modelcontextprotocol/python-sdk/releases
6. GHSA-84m7-p3x7-pcfv, "MCP Python SDK: Unbounded Session Accumulation in StreamableHTTP Transport Enables Resource Exhaustion" (repository advisory published 30 September 2026, severity High, CVSS 3.1 7.5; reviewed in the GitHub Advisory Database 15 October 2026, severity Medium, CVSS 4.0 6.9; both read 1 January 2027). https://github.com/modelcontextprotocol/python-sdk/security/advisories/GHSA-84m7-p3x7-pcfv and https://github.com/advisories/GHSA-84m7-p3x7-pcfv
7. GHSA-jm63-cq47-j5jp, "Shared transport or server instances delivered one HTTP client's messages to another" (repository advisory published 15 October 2026; GitHub Advisory Database 20 October 2026; High, CVSS 3.1 7.7, in both; read 1 January 2027). https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-jm63-cq47-j5jp
8. GHSA-rvq5-wwqv-78pq, "Server bearer authentication accepted tokens issued for another service" (repository advisory published 5 October 2026; GitHub Advisory Database 20 October 2026; Medium, CVSS 3.1 6.8, in both; read 1 January 2027). https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-rvq5-wwqv-78pq
9. MCP specification releases (latest 2026-07-28; fetched 31 December 2026). https://github.com/modelcontextprotocol/modelcontextprotocol/releases
10. MCP blog. "A More Predictable Release Cycle for MCP." 11 November 2026. https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/
11. MCP Extensions Overview (stages and official extensions; fetched 31 December 2026). https://modelcontextprotocol.io/extensions/overview
12. ext-events, "Add Events extension spec at Beta (SEP-3415)", pull request #24, merged 20 November 2026. https://github.com/modelcontextprotocol/ext-events/pull/24
13. MCP blog. "The Official Swift SDK for MCP Reaches Tier 1." 17 December 2026. https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/
14. MCP Python SDK v2.4.0 release notes (18 December 2026) and v2.4.1 (21 December 2026). https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0
15. MCP TypeScript SDK v2.6.0 release notes (17 December 2026). https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0
16. modelcontextprotocol/servers v2.8.0 release notes (11 December 2026). https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0
17. modelcontextprotocol/servers issue #5839, "git: align the threat model with git's (trusted repositories) and remove the hardening it retires" (opened 7 December 2026, closed 11 December 2026). https://github.com/modelcontextprotocol/servers/issues/5839
18. GHSA-6hqx-gqrx-c5r2, "mcp-server-git: arbitrary command execution via a repository's own Git configuration (core.fsmonitor) during read-only tools" (published 11 November 2026, updated 31 December 2026). https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-6hqx-gqrx-c5r2
19. mcp-server-git on PyPI (2026.12.11 uploaded 11 December 2026; latest 2026.12.25). https://pypi.org/project/mcp-server-git/
20. modelcontextprotocol/servers v2.9.0 release notes (18 December 2026; GHSA-rppc-7pwm-qf4p and GHSA-3vc8-qc33-7g2j). https://github.com/modelcontextprotocol/servers/releases/tag/v2.9.0
21. modelcontextprotocol/servers v2.10.0 release notes (25 December 2026; GHSA-wmqp-mjqx-wrvr, High). https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0
22. `@modelcontextprotocol/server-filesystem` on npm (latest 2.6.0, 25 December 2026; fetched 31 December 2026). https://www.npmjs.com/package/@modelcontextprotocol/server-filesystem
23. mcp on PyPI (2.4.1 uploaded 23 December 2026, 12:59 am UTC; latest on 1 January 2027). https://pypi.org/project/mcp/
