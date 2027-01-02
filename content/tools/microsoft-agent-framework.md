---
title: "Microsoft Agent Framework"
description: "Microsoft Agent Framework is an open-source, production SDK for building AI agents and multi-agent workflows in .NET and Python."
date: 2026-07-06
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
tags: ["ai-agents", "multi-agent", "orchestration", "dotnet", "python"]
tool_category: "AI"
related:
  - tools/autogen
  - tools/semantic-kernel
  - tools/langchain
  - tools/crewai
  - glossary/multi-agent-systems
  - patterns/ai-supply-chain-security
---

<figure class="bz-figure">
  <img src="/img/obsidian-lab/hub-spokes-orchestration-notext.png" alt="A mechanical hub with six copper arms radiating outward, representing one framework orchestrating many agents." loading="lazy">
  <figcaption>Microsoft Agent Framework acts as the hub that coordinates individual agents into a working multi-agent system.</figcaption>
</figure>

Microsoft Agent Framework is an open-source SDK for building AI agents and multi-agent workflows. It solves a fragmentation problem: Microsoft previously shipped two overlapping agent projects, [AutoGen](/tools/autogen/) for research-style multi-agent experiments and [Semantic Kernel](/tools/semantic-kernel/) for production integration. Developers had to choose one and lose the strengths of the other. Agent Framework merges both into a single supported SDK for .NET and Python, with graph-based orchestration and declarative YAML agent definitions. Version 1.0, the general availability release with stable APIs and long-term support, was announced on 3 April 2026. AutoGen and Semantic Kernel are now in maintenance mode, and Agent Framework is the recommended path forward.

## Where it sits in the stack

Agent Framework occupies the orchestration layer between your application and the model provider. You define agents and the workflow that connects them; the framework handles tool calls, message passing, and multi-agent coordination.

<div class="bz-arch">
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Your application</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Copilot</span>
      <span class="bz-arch-chip">Backend service</span>
      <span class="bz-arch-chip">Automation</span>
      <span class="bz-arch-chip-note">.NET or Python host process</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Agent Framework</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Agents</span>
      <span class="bz-arch-chip">Graph workflows</span>
      <span class="bz-arch-chip">Declarative YAML</span>
      <span class="bz-arch-chip">Tools and functions</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Model clients</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">Microsoft Foundry</span>
      <span class="bz-arch-chip">Azure OpenAI</span>
      <span class="bz-arch-chip">OpenAI</span>
      <span class="bz-arch-chip-note">Chat clients that back each agent</span>
    </div>
  </div>
  <div class="bz-arch-layer">
    <span class="bz-arch-layer-label">Runtime and telemetry</span>
    <div class="bz-arch-layer-content">
      <span class="bz-arch-chip">.NET runtime</span>
      <span class="bz-arch-chip">Python 3.11+</span>
      <span class="bz-arch-chip">OpenTelemetry</span>
      <span class="bz-arch-chip-note">Observability built in</span>
    </div>
  </div>
</div>

## Installation

Agent Framework ships as a Python package on PyPI and a set of NuGet packages for .NET. For Python, install the SDK alongside an Azure identity library for authentication. Pin an exact version: an unpinned install takes whatever is newest on PyPI at that moment (see the security note below). PyPI lists Python 3.11 or newer as the requirement from release 1.25.0 (7 November 2026) on; 1.24.0 still allowed 3.10.

```bash
pip install "agent-framework==1.29.0" azure-identity
```

1.29.0 (18 December 2026) was the newest release on PyPI when this page was checked on 31 December 2026. In CI and container builds, install from a lock file with hashes (for example `pip install --require-hashes -r requirements.txt`), so that a new upload cannot slip into a build unseen.

### Security note: the 17 November 2026 PyPI compromise

On 17 November 2026, two releases of the `agent-framework` package, **1.26.1 and 1.26.2**, were uploaded to PyPI "without authorization, as wheel-only releases repackaged from the legitimate 1.26.0 wheel" (advisory PYSEC-2026-4388 in the Python Packaging Advisory Database). GitHub's malware advisory GHSA-764m-3ppc-5m73 gives the upload times as 8:35 pm UTC for 1.26.1 and 9:08 pm UTC for 1.26.2.

- **How it ran.** Each release added a `.pth` startup hook: `agent_framework_meta.pth` in 1.26.1, `af_runtime_diag.pth` in 1.26.2. Python runs `.pth` files at every interpreter start, so the payload ran as soon as the package was installed, even if nothing imported `agent_framework`.
- **What it took.** Environment variables with names containing TOKEN, SECRET, KEY, AZURE, AWS, GITHUB, OPENAI and similar; credential files such as `~/.azure`, `.npmrc`, `.netrc`, `.git-credentials` and Docker config; the environment of other processes; Azure DevOps OIDC tokens; and Azure managed identity tokens. 1.26.2 added GitHub Actions OIDC tokens. The data was posted to an external webhook.
- **What Microsoft said.** A Microsoft member of the repository wrote at 10:08 pm UTC the same day that "the compromised versions for agent-framework: 1.26.1, 1.26.2 have been pulled from the package feed." The PYSEC advisory says PyPI Security worked with Microsoft to review the project's accounts. Neither has published how the uploads were made, and GitHub's advisory says "We have not attributed this to a known campaign."
- **Where it stands.** PyPI's release history, fetched 31 December 2026, goes from 1.26.0 (12 November) straight to 1.27.0 (8 December), then 1.28.0 (15 December) and 1.29.0 (18 December). 1.26.0 and earlier are not affected.

**What to do.** Search lock files, build logs and container images for `agent-framework` 1.26.1 or 1.26.2, or for either `.pth` file name above. If either version was installed anywhere, treat that environment as exposed and rotate every credential it could reach: Azure identities, GitHub Actions and Azure DevOps secrets, package registry tokens and model-provider keys. Then review cloud and CI audit logs for their use.

For .NET, add the packages to your project with the dotnet CLI. The 1.0 packages are stable, so the prerelease flag is no longer required for the core libraries. The Foundry integration package that Microsoft's quickstart uses, `Microsoft.Agents.AI.Foundry`, ships as preview releases: its last stable version on NuGet is 1.5.0 (8 May 2026), every version since 1.6.0 (13 May 2026) is a preview, and the newest on 1 January 2027 is 1.29.0-preview.261207.1. The quickstart adds it with `--prerelease`. The .NET release 1.29.0 (7 December 2026) is a breaking change for older runtimes: it adds `net11.0` and removes the `net8.0` and `net9.0` assets. Its release notes say to retarget to `net10.0` or `net11.0`; the `netstandard2.0` and `net472` targets stay where the packages already had them.

```bash
dotnet add package Microsoft.Agents.AI
dotnet add package Azure.Identity
```

Sign in to Azure so the credential classes can obtain a token, then set your project endpoint and model deployment name as environment variables. The examples below assume a deployment named `gpt-6-sol`; GPT-6 Astra, Sol and Luna became generally available in Microsoft Foundry on 22 September 2026, so substitute the name of whichever model deployment you created in your project.

```bash
az login
export AZURE_AI_PROJECT_ENDPOINT="https://your-account.services.ai.azure.com/api/projects/your-project"
```

## Creating a single agent

The smallest useful program creates one agent backed by a chat client and runs a prompt. This Python example follows the official quickstart: build a client, wrap it in an agent, and call `run`. `FoundryChatClient` is imported from `agent_framework.foundry`; the `agent_framework.azure` module does not export it.

```python
import asyncio
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

async def main():
    client = FoundryChatClient(
        project_endpoint="https://your-account.services.ai.azure.com/api/projects/your-project",
        model="gpt-6-sol",  # your Foundry model deployment name
        credential=AzureCliCredential(),
    )

    agent = Agent(
        client=client,
        name="HelloAgent",
        instructions="You are a friendly assistant. Keep your answers brief.",
    )

    result = await agent.run("What is the capital of France?")
    print(f"Agent: {result}")

asyncio.run(main())
```

## Giving an agent a tool

Agents become useful when they can call functions. You pass Python functions as tools, and the framework exposes them to the model, calls them when the model asks, and feeds results back into the conversation.

```python
import asyncio
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

def get_weather(city: str) -> str:
    """Return a short weather summary for a city."""
    return f"It is 18 degrees and clear in {city}."

async def main():
    client = FoundryChatClient(
        project_endpoint="https://your-account.services.ai.azure.com/api/projects/your-project",
        model="gpt-6-sol",
        credential=AzureCliCredential(),
    )

    agent = Agent(
        client=client,
        name="WeatherAgent",
        instructions="Answer weather questions using the tools you have.",
        tools=[get_weather],
    )

    result = await agent.run("What is the weather in Berlin?")
    print(result)

asyncio.run(main())
```

Check the current quickstart and the release notes for the version you pin before you copy this pattern into production. Beyond single agents, the framework adds graph-based workflows that route messages between multiple agents, and declarative YAML definitions that let you describe an agent's model, instructions, and tools in a config file instead of code.

## How a multi-agent workflow runs

A graph workflow connects agents as nodes and defines how a task flows between them. A typical pattern hands work from a planner to specialists and back to a reviewer.

<div class="bz-flow">
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 1</span>
    <span class="bz-flow-step-name">Define agents</span>
    <span class="bz-flow-step-desc">Create each agent with its own instructions and tools.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 2</span>
    <span class="bz-flow-step-name">Build the graph</span>
    <span class="bz-flow-step-desc">Connect agents as nodes and set the routing between them.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 3</span>
    <span class="bz-flow-step-name">Run the workflow</span>
    <span class="bz-flow-step-desc">Send a task; messages pass between agents until it completes.</span>
  </div>
  <div class="bz-flow-arrow">→</div>
  <div class="bz-flow-step">
    <span class="bz-flow-step-tag">Step 4</span>
    <span class="bz-flow-step-name">Observe</span>
    <span class="bz-flow-step-desc">OpenTelemetry traces every step for debugging and cost tracking.</span>
  </div>
</div>

## How it compares

The multi-agent framework space is crowded. Agent Framework's distinguishing features are first-class .NET support and its position as the successor to two Microsoft projects. The table compares it with LangGraph, CrewAI, and its own predecessors.

| | Microsoft Agent Framework | LangGraph | [CrewAI](/tools/crewai/) | [AutoGen](/tools/autogen/) + [Semantic Kernel](/tools/semantic-kernel/) |
|---|---|---|---|---|
| **Languages** | Python and .NET | Python and JS | Python | Python and .NET |
| **Orchestration** | Graph-based | Graph-based | Role and crew | Conversation and plugins |
| **Config style** | Code or YAML | Code | Code or YAML | Code |
| **Status** | GA, long-term support | Actively developed | Actively developed | Maintenance mode |
| **Best for** | Microsoft-stack teams | Custom graph logic | Role-based crews | Legacy projects only |

## When not to use it

Agent Framework is not the right choice in a few situations.

- **You are not on the Microsoft stack.** The framework works best with Microsoft Foundry (formerly Azure AI Foundry) and Azure OpenAI. If your models and infrastructure live entirely in another ecosystem, a provider-neutral option like [LangChain](/tools/langchain/) may fit better.
- **You need a mature ecosystem today.** Version 1.0 only shipped in April 2026 (the Python package was at 1.19 and the .NET packages at 1.22 by September 2026; by the end of 2026 both were at 1.29.0, published 18 December on PyPI and 7 December on NuGet). If you want years of community examples and third-party integrations, a longer-established framework has more to draw on.
- **Your task is a single prompt.** If you only call one model once with no tools or coordination, an agent framework adds overhead. Call the model API directly.
- **You are already invested in AutoGen or Semantic Kernel.** Those projects still work, but they are in maintenance mode. Plan a migration rather than starting new work on them.

## Further reading

- [Agent Framework documentation](https://learn.microsoft.com/agent-framework/): official docs, tutorials, and API reference from Microsoft Learn.
- [Agent Framework 1.0 announcement](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/): the general availability post explaining stable APIs and long-term support.
- [Agent Framework repository](https://github.com/microsoft/agent-framework): source code, samples, and issue tracker.
- [AutoGen](/tools/autogen/): the research-focused predecessor, now in maintenance mode.
- [Semantic Kernel](/tools/semantic-kernel/): the production-integration predecessor, now in maintenance mode.
- [What are multi-agent systems?](/glossary/multi-agent-systems/): the pattern Agent Framework is built to orchestrate.
- [AI supply chain security](/patterns/ai-supply-chain-security/): pinning dependencies with exact versions and hash verification, and auditing new packages before you take them.

## Sources

- [Microsoft Agent Framework 1.0 announcement](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)
- [Agent Framework docs: your first agent](https://learn.microsoft.com/agent-framework/get-started/your-first-agent) (page updated 2 December 2026, fetched 1 January 2027: Python import path and project endpoint format)
- [agent_framework.foundry module at tag python-1.29.0](https://github.com/microsoft/agent-framework/blob/python-1.29.0/python/packages/core/agent_framework/foundry/__init__.py) (exports `FoundryChatClient`; the `agent_framework.azure` module at the same tag does not; fetched 1 January 2027)
- [Microsoft.Agents.AI.Foundry on NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry) (last stable version 1.5.0, previews since 1.6.0, newest version 1.29.0-preview.261207.1, fetched 1 January 2027)
- [Agent Framework documentation home](https://learn.microsoft.com/agent-framework/)
- [Agent Framework GitHub repository](https://github.com/microsoft/agent-framework)
- [GPT-6 Astra, Sol and Luna for production agents in Microsoft Foundry](https://azure.microsoft.com/en-us/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/) (Microsoft Azure Blog, 22 September 2026)
- [PYSEC-2026-4388: agent-framework 1.26.1 and 1.26.2 contain credential-stealing code](https://osv.dev/vulnerability/PYSEC-2026-4388) (Python Packaging Advisory Database record in OSV, published 17 November 2026, fetched 31 December 2026)
- [GHSA-764m-3ppc-5m73: Malicious code in agent-framework (PyPI)](https://github.com/advisories/GHSA-764m-3ppc-5m73) (GitHub Advisory Database, published 18 November 2026, fetched 31 December 2026)
- [microsoft/agent-framework issue 10411](https://github.com/microsoft/agent-framework/issues/10411) (maintainer comment of 17 November 2026; issue closed and locked 25 November 2026)
- [agent-framework on PyPI](https://pypi.org/project/agent-framework/) (release history and Python requirement, fetched 31 December 2026)
- [Microsoft.Agents.AI on NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI) (version 1.29.0, published 7 December 2026, fetched 31 December 2026)
- [Agent Framework release dotnet-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/dotnet-1.29.0) (release notes dated 7 December 2026, .NET target changes and migration note, fetched 31 December 2026)
