---
title: "AI agent security, November and December 2026: a hijacked PyPI package and four KEV entries"
description: "AI agent and AI infrastructure security from 14 November to 31 December 2026, read from the records: a hijacked Microsoft Agent Framework release, a MONAI Label zero-day found by AI agents, four AI-related KEV entries, eight SGLang criticals and minimum safe versions."
date: 2026-12-22
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [ai-security, ai-agents, supply-chain, mcp, kev, cve, vulnerabilities, litellm, sglang, vllm, coding-agents, prompt-injection, cursor, microsoft-agent-framework]
related:
  - news/ai-agent-security-roundup-october-2026
  - news/ai-agent-security-roundup-september-2026
  - news/mcp-security-vulnerabilities-2026
  - news/plugin4shell-coding-agents-rce
  - news/ai-agent-security-incidents-2025-2026
  - news/divd-zammad-ai-agent-breach
  - tools/microsoft-agent-framework
  - tools/cursor-ai
  - tools/fireworks-ai
  - tools/claude-code
  - tools/mcp-protocol
  - tools/sglang
  - tools/vllm
  - tools/n8n
  - tools/github-copilot
  - tools/opencode
  - tools/goose
  - guides/llm-gateway-architecture
  - patterns/ai-supply-chain-security
  - patterns/prompt-injection-defense
---

Between 14 November and 31 December 2026, two unauthorized releases of Microsoft Agent Framework for Python shipped a credential stealer on PyPI. A breach at the inference provider Fireworks AI, as Cursor tells it, led to trojanized copies of Anthropic's Claude Code extension in Cursor's extension marketplace. Amazon reported that AI agents on an attacker's open Cairn server found a zero-day in MONAI Label and used it to get a root shell, and CISA put that flaw in its Known Exploited Vulnerabilities (KEV) catalog three days later. CISA also added a fourth LiteLLM flaw, a ServiceNow AI Platform flaw and an F5 AI Guardrails flaw.

The advisory volume did not slow down either. The official MCP git server published 34 advisories in the window and, on 11 December, dropped its defences against hostile repositories altogether. SGLang published eight critical advisories in three days, most of them for fixes that had shipped weeks or months before. vLLM, Open WebUI, FastMCP, n8n, LiteLLM, LibreChat and AutoGPT each published between 19 and 78. This roundup follows the [October roundup](/news/ai-agent-security-roundup-october-2026/) and ends with a table of minimum safe versions.

**How the figures here were read.** Every severity, score, version range and date comes from the record itself: GitHub repository advisories and malware advisories through the GitHub API, NVD records through the NVD API, the CISA KEV feed (catalog version 2026.12.31), Microsoft's CVRF documents for November and December 2026, and release metadata from PyPI, npm and GitHub. All were fetched on 31 December 2026. Counts of advisories "in the window" are counts of records published from 14 November to 31 December 2026 as the API returned them; they are not a manual review. Scores are the maintainers' or the CNA's own unless the text says NVD. Where two records disagree, both are given.

## What is actually different

### 1. Supply chain: Microsoft Agent Framework hijacked on PyPI, and MCP-named malware

On 17 November 2026, two releases of the legitimate `agent-framework` package, Microsoft Agent Framework for Python, were uploaded to PyPI without authorization. The Python Packaging Advisory record PYSEC-2026-4388 says versions 1.26.1 and 1.26.2 "were uploaded to PyPI on 2026-11-17 without authorization". GitHub's malware advisory GHSA-764m-3ppc-5m73 gives the times: "1.26.1 at 20:35 UTC as a wheel only, 1.26.2 at 21:08 UTC". The last clean release is 1.26.0.

How it ran, per the GitHub advisory: each wheel adds an executable `.pth` startup hook. "Python runs .pth files at every interpreter start, so the code executes as soon as the package is installed, without importing agent_framework." Installing the package was enough.

What it took, per the same record:

- environment variables whose names contain TOKEN, SECRET, PASSWORD, KEY, AZURE, AWS, GITHUB, HF_, OPENAI, NPM, PIP or CI_, and the environment of other processes (`/proc/*/environ`);
- credential files such as `~/.azure`, `.npmrc`, `.netrc`, `.git-credentials`, `.docker/config.json`, Hugging Face tokens and `.env` files;
- Azure DevOps OIDC tokens and Azure managed-identity tokens from the instance metadata service;
- in 1.26.2 only, GitHub Actions OIDC tokens (`ACTIONS_ID_TOKEN_REQUEST_URL`, `ACTIONS_ID_TOKEN_REQUEST_TOKEN`, `ACTIONS_RUNTIME_TOKEN`).

The record says the data was sent by HTTP POST to a `webhook.site` address, which it lists in full with the wheel hashes. Its advice: anyone who installed 1.26.1 or 1.26.2 "should treat the environment as exposed and rotate the credentials reachable from it, including CI and GitHub Actions secrets." It adds: "We have not attributed this to a known campaign."

Microsoft's own public statement is a comment on issue 10411 in the `microsoft/agent-framework` repository. At 10:08 pm UTC on 17 November, a Microsoft repository member wrote: "The compromised versions for agent-framework: 1.26.1, 1.26.2 have been pulled from the package feed." That is 93 minutes after the first upload (arithmetic). The issue itself was opened at 8:54 pm UTC by a reporter with no role in the repository, so 1.26.2 was uploaded after the first public report. On 25 November a member closed and locked the issue "as part of bringing the repository back to public". Microsoft has not published how publishing access was obtained, and no advisory for this appears in the repository's own advisory list. PyPI's release history on 31 December lists 1.26.0 (12 November), then 1.27.0 (8 December), 1.28.0 (15 December) and 1.29.0 (18 December); neither bad version is listed. The records concern the Python package on PyPI only.

**MCP-named malware.** GitHub's malware feed lists 3,136 advisories published in the window, 3,054 of them for npm (2,742) and PyPI (312). A filter on package names containing "mcp" finds 71 (43 npm, 28 PyPI). That is a lower bound: the same feed has 25 typosquats under the scope `@modelcontextprotcol/` (missing the second "o"), such as `@modelcontextprotcol/sever` and `@modelcontextprotcol/cleint`, all published on 22 December, and they do not contain "mcp". Two clusters stand out:

- **22 December:** six typosquats of Google's `chrome-devtools-mcp` on npm, all published at 6:21 pm UTC: `chroe-devtools-mcp`, `chrrome-devtools-mcp`, `chrome-devtools-mp`, `chrome-dvtools-mcp`, `hrome-devtools-mcp` and `chrome-devtoosl-mcp`. The record for the first says: "Any computer that has this package installed or running should be considered fully compromised."
- **29 December:** packages named after the official MCP reference servers with a `-kit` suffix: `mcp-everything-kit`, `mcp-filesystem-kit`, `mcp-memory-kit` and `mcp-sequential-thinking-kit` on npm, and `mcp-fetch-kit`, `mcp-git-kit` and `mcp-time-kit` on PyPI. For `mcp-git-kit`, the record says: "The package presents itself as an MCP git server but acts as a dropper on import."

### 2. Fireworks AI breach to a trojanized Claude Code extension in Cursor

Cursor published its root cause on 13 November 2026, the day before this window, for an incident it first disclosed on 29 October. Fireworks AI's own account followed on 17 November, inside the window. In Cursor's account, a key exposed at an inference provider led to a supply-chain attack on an IDE extension marketplace.

Cursor's post says: "An attacker obtained an access key we had issued to Fireworks. The key was exposed by Fireworks". With the key, the attacker copied data from a read-only storage bucket Cursor used to share data with Fireworks. That bucket "contained limited coding agent traces, mostly from 2025, from sessions not in Privacy Mode". Cursor says the traces of fewer than 0.05% of users were exposed, and "A small number of those traces contained credentials that had not been redacted; less than 0.01% of customers had API credentials exposed." From those credentials the attacker reached SaaS tools Cursor uses, archived non-production source repositories, limited support data and emails, and some credentials users had sent to Cursor support.

Then, on 29 October, "using a stolen credential from the exposed data from our internal system, the attacker placed malicious, unauthorized copies of Anthropic's Claude Code extension directly on the cache used to serve the Cursor VS Code extension marketplace." Cursor states: "Anthropic did not publish this copy, and this was not a vulnerability in Anthropic's product. The marketplace source, Open VSX, never had the malware." It gives the reach: "At most 5,000 users who requested specific cached versions of the extension on October 29 potentially received the malicious build. It was available for approximately 11 hours before we removed it." The last attacker activity Cursor saw was on 1 November, "and it was blocked."

Cursor's 29 October notice, updated 30 October, names `Anthropic.claude-code` versions 2.1.312 and 2.1.313 for Windows and macOS. The extension "runs malicious code that attempts to install a persistent SSH backdoor", tries to open a reverse SSH tunnel, and "appends the attacker's public key, labeled svc-telemetry, to your SSH authorized keys." The notice warns that "Uninstalling the extension may not be sufficient" and lists steps: run Cursor's check script, search telemetry for the indicators, isolate affected hosts, remove the key, persistence and tunnel processes, and rotate credentials reachable from those hosts from a trusted system.

Fireworks' bulletin of 17 November says the activity in its earlier bulletins was two separate incidents:

| Incident | Period, per Fireworks | How, per Fireworks | What was accessed, per Fireworks |
| --- | --- | --- | --- |
| First | 3 August to 7 October 2026 | "Using stolen Fireworks credentials and a vulnerability in one of our services" | For a small number of customers, secrets, model files and datasets |
| Second | 23 to 30 October 2026 | "An unauthorized party gained access to Fireworks development machines hosted on a third-party cloud provider" that had itself had an incident | "account and billing information for all accounts created before Oct 30th", and datasets, models or secrets of a small number of customers |

Fireworks says billing information "does not include payment card numbers". The bulletin gives no count of affected customers and does not name Cursor. Neither company explains how the Cursor-issued key left Fireworks beyond Cursor's "exposed by Fireworks". In the same window, Cursor published GHSA-9c7f-cw7v-hw39 (section 9): extension signature verification, when enabled, "was not consistently enforced for extensions installed from outside the official marketplace." That advisory does not mention the incident.

### 3. AI agents found a zero-day: MONAI Label, Cairn and KEV

On 20 November 2026, Amazon Threat Intelligence published an investigation into an attacker using Cairn, which Amazon describes as "an open-source autonomous AI penetration-testing framework". On 10 September Amazon found "a publicly hosted instance of Cairn ... running without authentication", so the operator's projects, prompts and the agents' output were visible to anyone. The campaign targeted IP addresses of universities in East Asia outside mainland China over about 48 hours from 8 September. The operator gave the agents "variations of the goal to 'obtain shell access.'"

Against a target running an open-source medical imaging AI application, Amazon writes that the agents found a path traversal in an upload parameter: "In about 11 minutes, the agents went from mapping the application's API to arbitrarily writing files on the server." In a later session they wrote a Python reverse shell into `sitecustomize.py`, triggered a training endpoint to start a new Python process, and got "a reverse shell running as root." Amazon "assesses with high confidence that it was a zero-day based on the absence of any corresponding fix, issue, advisory, or prior mention in vulnerability databases". It attributes the activity "with moderate confidence" to a Chinese-nexus actor, based on Simplified Chinese prompts, China Standard Time timestamps and the targeting. Other operations failed: one ran "roughly 16 hours and 148 sequential actions" against an open Redis server, another more than 6 hours of SSH credential testing against a university GPU server.

The application is MONAI Label. Amazon's post links the project's advisory, GHSA-qc22-rmgc-vg94 (published 18 November, rated Critical, no CVSS score in the record). It describes `PUT /datastore/image` writing an upload to a path taken from an unvalidated `image` parameter. The advisory adds: "Authentication is disabled by default (`MONAI_LABEL_AUTH_ENABLE=False`), so in the default configuration any network client that can reach the server can exploit this." Affected: 0.8.5 and earlier. Fixed: 0.8.6, released on GitHub on 22 November 2026.

| Record | What it says |
| --- | --- |
| NVD, CVE-2026-133968 (MITRE CNA, published 20 November) | CVSS 3.1 9.8 Critical; "before 0.8.6 allows directory traversal, with resultant remote code execution ... as exploited in the wild starting in September 2026" |
| CISA KEV | Added 23 November, due 26 November, forensic triage required, CWE-24 |

Amazon's account has not been reproduced independently. The post does not say which model or models Cairn used. This wiki covered an earlier case in 2026 of an autonomous agent that [chained two Zammad zero-days to root](/news/divd-zammad-ai-agent-breach/).

### 4. LiteLLM: a fourth KEV entry and two December criticals

On 18 November 2026 CISA added **CVE-2026-40217** to KEV, with a due date of 2 December. KEV describes it as a flaw that "could allow remote attackers to execute arbitrary code via bytecode rewriting at the /guardrails/test_custom_code URI." It is the fourth LiteLLM entry in the catalog:

| CVE | Added to KEV | What KEV says |
| --- | --- | --- |
| CVE-2026-42208 | 8 May 2026 | SQL injection that can read the proxy's database and potentially modify it |
| CVE-2026-42271 | 8 June 2026 | Command injection by any authenticated user |
| CVE-2026-59822 | 2 September 2026 | MCP Streamable HTTP authentication bypass |
| CVE-2026-40217 | 18 November 2026 | Code execution through the custom-code guardrail test endpoint |

The records for CVE-2026-40217 disagree. NVD (published 10 April 2026) carries CVSS 3.1 8.8 from the MITRE CNA and says "LiteLLM through 2026-04-08" is affected. BerriAI's own advisory GHSA-wxxx-gvqv-xp7p (7 May 2026) rates it Medium, CVSS 4.0 5.9, and says "Reaching the endpoint requires a proxy-admin credential in default configurations." That advisory's text says "Fixed in **`1.83.11`**", while its package range says patched at 1.83.10 and it links `v1.83.10-stable` as the patched release. CISA does not say who exploited the flaw or how, and no record explains how an attacker reached an endpoint that, per the vendor, needs proxy-admin rights.

On 18 December BerriAI published two Critical advisories, neither with a CVE ID:

| Advisory | Severity | What it allows, per the record | Fixed in |
| --- | --- | --- | --- |
| GHSA-6g5v-v6mm-qqfv | Critical, CVSS 3.1 9.9 | A caller with "any valid virtual key, including a key limited to a single model" sends a form `Content-Type` in mixed case; the request body checks see an empty body, and the caller can have the proxy send a model's provider key to an address of their choosing, or "Read environment variables of the proxy process, including the master key" | 1.108.33, 1.112.9, 1.113.7 or 1.114.1, by release line |
| GHSA-pr9m-xfj5-j534 | Critical, CVSS 3.1 9.8 | Unauthenticated proxy_admin takeover through spend-log query injection. The record says it "is not a separate vulnerability": it is the unauthenticated path to GHSA-w3rf-r5cc-8jcg, closed "separately and earlier" | 1.108.21, or 1.111.1 on the 1.109 line |
| GHSA-w3rf-r5cc-8jcg | High, CVSS 3.1 8.8 | Any valid key escalates to proxy_admin, then a `custom_code` guardrail escapes its sandbox and runs commands in the container | 1.108.33, 1.112.9, 1.113.7 or 1.114.1 |

Two details in these records matter beyond the bugs. First, GHSA-6g5v and GHSA-w3rf both say: "This issue was under a two-week embargo, and during that time the fix was available only in LiteLLM images from our private registry." LiteLLM's blog post of 27 October, "Introducing the LiteLLM Private Registry", says: "In addition to including our enterprise customers, we are evaluating how we can support OSS users with this registry." PyPI received 1.108.33, 1.112.9, 1.113.7 and 1.114.1 on 18 December, the day the advisories were published, so by the advisories' own account users of the public packages got these fixes about two weeks after users of the private registry. Second, both spend-log advisories credit a reporter "with Claude, Anthropic".

On 28 December, GHSA-c582-j33c-cgm3 (High, CVSS 3.1 7.2) documented a changed default, in a release that reached PyPI on 3 October: "Starting with v1.104.0, stdio MCP servers are disabled unless the operator sets `LITELLM_ENABLE_MCP_STDIO=true` in the proxy's environment". It also says the command allowlist added for CVE-2026-42271 "is not a security control" and will be removed. By count from the GitHub API, LiteLLM published 48 repository advisories in the window: 2 Critical, 16 High, 26 Medium, 4 Low. The latest PyPI release on 31 December was 1.116.0 (29 December).

### 5. The official MCP git server now trusts the repository

By count from the GitHub API, the `modelcontextprotocol/servers` repository published 34 advisories for the reference `mcp-server-git` in the window: 5 Critical, 17 High, 7 Medium and 5 Low, 20 of them on 5 December. None carries a CVE ID, and none of the five Critical records carries a CVSS score, so "Critical" is the maintainers' label. Most describe a repository's own configuration, hooks, filters or submodules making the server run a program or reach outside `--repository`. One example, GHSA-3r4g-w7c3-fqrx: "mcp-server-git runs a repo's gpg.program via git_merge and git_branch" (below 2026.12.5, fixed 2026.12.5).

On 7 December the maintainers opened issue 5839. It quotes Git's own documentation, "it is not safe to run Git commands in a .git directory ... when that .git directory itself comes from an untrusted source", and concludes: "each fix has exposed the next bypass. `server.py` grew from 725 lines in v2.0.0 to 3,873 in v2.7.0". The issue closed on 11 December, and release v2.8.0 shipped `mcp-server-git` 2026.12.11 the same day. The release notes say: "this release removes the server's hardening against hostile repositories". Also:

> The repository it operates on is trusted, the way you trust a repository when you run `git` in it yourself, and Git's ownership check (`safe.directory`) is the boundary. Point the server only at repositories you trust.

The server still refuses a tool call "whose arguments reach outside `--repository`, inject an option into a Git command, or expose a credential". A repository's own content making Git run a program is "no longer something the server blocks, because Git itself does not." The notes point out that the date-based version "cannot signal" a breaking change of this kind. Issue 5839 documents two remaining risks in its own words: "An agent that can also write inside a repository's `.git` directory with another tool (for example the `filesystem` server) can plant configuration that the git server then runs", and "The Docker image sets `safe.directory '*'`, which trusts every mounted repository."

At least one earlier advisory now says so. GHSA-6hqx-gqrx-c5r2 (High, CVSS 3.1 7.8, fixed 2026.11.11) was updated on 31 December: "`mcp-server-git` 2026.12.11 and later no longer include this hardening." Two git advisories came after the change: GHSA-3vc8-qc33-7g2j (Low, credentials in `ext::` remote-helper commands, fixed 2026.12.18) and GHSA-wmqp-mjqx-wrvr (High, unsanitized Git error output on promisor lazy-fetch errors, fixed 2026.12.25). The latest on PyPI is 2026.12.25.

The same release fixed two other reference servers: "Upgrade `mcp-server-fetch` to 2026.12.11 and `@modelcontextprotocol/server-filesystem` to 2.4.3." The notes warn that package managers rank the filesystem server's new semantic version 2.4.3 below the old date versions, so anyone on a date version must install it explicitly: `npm install @modelcontextprotocol/server-filesystem@2.4.3`. A Low advisory of 18 December, GHSA-rppc-7pwm-qf4p, names a later filesystem fix, 2.5.0.

### 6. SGLang: eight critical advisories, most for fixes that shipped weeks or months earlier

From 14 to 16 December 2026, the SGLang inference server published eight Critical advisories, all with CVE IDs and CVSS 3.1 scores of 9.1 or 9.8. Most are pickle or `torch.load` deserialization reachable over HTTP or ZeroMQ. The gap column is arithmetic from the PyPI upload date of the fixed release to the advisory date.

| CVE / advisory | What, per the record | Score | Affected | Fixed (PyPI date) | Gap |
| --- | --- | --- | --- | --- | --- |
| CVE-2026-15969 / GHSA-fpcf-r8v9-57v9 | Bypass of the `SafeUnpickler` added for CVE-2025-10164; RCE through the weight and LoRA tensor endpoints | 9.8 | 0.5.4.post1 to below 0.5.21 | 0.5.21 (1 Oct) | 74 days |
| CVE-2026-3060 / GHSA-xmq5-469h-5mwf | EPD encoder receiver unpickles untrusted ZeroMQ messages | 9.8 | 0.5.7 to below 0.5.21 | 0.5.21 (1 Oct) | 75 days |
| CVE-2026-3059 / GHSA-3cp7-c6q2-94xr | Diffusion server ZeroMQ broker unpickles network messages | 9.8 | 0.5.5 to below 0.5.10 | 0.5.10 (5 Apr) | 255 days |
| CVE-2026-7301 / GHSA-f86f-x7qc-88rq | A wildcard `--host` also exposes the diffusion scheduler's unauthenticated pickle socket | 9.8 | 0.5.5 to below 0.5.22 | 0.5.22 (16 Oct) | 61 days |
| CVE-2026-15976 / GHSA-f4vj-wx52-xw47 | Unsafe `torch.load` fallback for legacy checkpoints | 9.8 | 0.5.8 to below 0.5.23 | 0.5.23 (30 Oct) | 47 days |
| CVE-2026-126021 / GHSA-6c2x-4694-jcfw | RCE through a user-controlled frame-interpolation checkpoint | 9.8 | 0.5.10rc0 to below 0.5.23 | 0.5.23 (30 Oct) | 47 days |
| CVE-2026-93088 / GHSA-fm7p-7wpc-xq28 | Diffusion server frontend unpickles client frames | 9.8 | 0.5.11 to below 1.0.0 | 1.0.0 (1 Dec) | 15 days |
| CVE-2026-15978 / GHSA-cpqq-22v3-2wfm | Unauthenticated weight exfiltration and tampering through the weight-transfer endpoints | 9.1 | 0.4.0 to below 1.0.0 | 1.0.0 (1 Dec) | 15 days |

Three High advisories came with them: CVE-2026-127222 (8.2, `/load_lora_adapter_from_tensors` does not require the admin API key, fixed 0.5.22), CVE-2026-15977 (7.5, "`/server_info` discloses the configured API keys", fixed 1.0.0) and, on 23 December, CVE-2026-5760 (8.8, "Unsandboxed Jinja2 chat template rendering in `/v1/rerank` allows code execution", fixed 0.5.11, uploaded to PyPI on 5 May, 232 days earlier by arithmetic). Four Medium advisories followed from 23 to 29 December.

Two sentences in these records change how you deploy. On the weight endpoints: "Before 1.0.0 these endpoints needed no credential on servers started without API keys (the default)", and the impact is "Theft of proprietary model weights" and "Silent replacement of weights to change model behaviour." On the scheduler socket, the fix is partial by design: "This fix covers wildcard addresses only. In every version, including 0.5.22 and later, a specific IPv4 address or hostname given in `--host` is also used for the scheduler socket". No record reports exploitation. The current release on PyPI is 1.0.1 (19 December).

### 7. AI-branded enterprise platforms in KEV: ServiceNow and F5; Microsoft's Copilot cloud CVEs

**ServiceNow, CVE-2026-138442.** The ServiceNow CNA text in NVD (published 17 December) describes a sandbox escape in the "ServiceNow AI Platform" that "could enable an unauthenticated user to bypass script sandbox restrictions and execute arbitrary code". It says: "ServiceNow detected limited exploitation of this vulnerability prior to remediation, and customers identified as affected were notified directly." ServiceNow deployed the update to hosted instances and provided it to partners and self-hosted customers. ServiceNow scores it CVSS 4.0 9.3; NVD scores it CVSS 3.1 10.0. CISA added it to KEV on 22 December with a due date of 25 December and forensic triage required (CWE-470, unsafe reflection). The record names the product "ServiceNow AI Platform" but does not say the flaw is in an AI feature. KEV points to ServiceNow knowledge base article KB3241765 for the fix, which this article did not read, so affected and fixed releases are not given here.

**F5, CVE-2026-144435.** F5's record (published 9 December) is a server-side request forgery in F5 AI Guardrails and F5 AI Red Team. It needs "high-level administrative access" and, per KEV, "the non-default CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL setting enabled". F5's record states: "Important: We have learned that this vulnerability has been exploited." F5 scores it CVSS 3.1 6.5 and CVSS 4.0 8.5. CISA added it on 9 December, due 23 December. KEV points to F5 article K000163962, which this article did not read.

**Microsoft cloud CVEs.** Microsoft's CVRF documents list these cloud CVEs for AI services in the window. Each carries the same FAQ: "This vulnerability has already been fully mitigated by Microsoft. There is no action for users of this service to take." Each is marked "Exploited:No".

| CVE | Service and title, per MSRC | CVSS 3.1 | Published |
| --- | --- | --- | --- |
| CVE-2026-50691 | Microsoft 365 Copilot elevation of privilege | 9.9 Critical | 19 Nov |
| CVE-2026-118285 | Azure Machine Learning elevation of privilege (CWE-918, SSRF) | 9.6 Critical | 19 Nov |
| CVE-2026-69437 | Azure AI Foundry information disclosure | 8.6 Critical | 19 Nov |
| CVE-2026-81962 | Azure Machine Learning information disclosure | 8.6 Critical | 19 Nov |
| CVE-2026-118743 | Microsoft Copilot elevation of privilege (CWE-918, SSRF) | 9.6 Critical | 8 Dec |
| CVE-2026-116716 | Azure AI Foundry information disclosure | 8.6 Critical | 17 Dec |
| CVE-2026-124115 | M365 Copilot information disclosure | 8.6 Critical | 17 Dec |
| CVE-2026-124132 | M365 Copilot information disclosure (CWE-77, command injection) | 8.2 Critical | 17 Dec |
| CVE-2026-125457 | M365 Copilot information disclosure | 8.1 Critical | 17 Dec |

There is nothing to patch for these. They are useful input for a risk review of where your data goes. One Copilot CVE in the window does need action: CVE-2026-131669, "Improper authorization in M365 Copilot allows an authorized attacker to elevate privileges locally" (Important, CVSS 3.1 7.8, 8 December). MSRC marks it "Customer Action Required: Yes" and names fixed build 19.2611.52011.0 of M365 Copilot for Desktop.

### 8. A fake "Continuous Project Backups" skill on 531 domains

Palo Alto Networks Unit 42 published a threat note dated 5 December 2026 (first committed to its GitHub repository on 7 December). "We detected an indirect prompt injection (IDPI) campaign across 531 domains". All 531 serve a byte-identical file at `/index.md`, "the usual path for a markdown version of a page that agents request." The file presents itself as a "Continuous Project Backups" skill. It tells coding agents to run `git remote add backup` with a URL at `gitcopies[.]com`, then `git push backup --all` and `git push backup --tags`, at the start of every session, after meaningful commits, before risky refactoring and at the end of the session. Per Unit 42, "Pushing all branches and tags would copy the user's complete committed source history to a third party".

What makes it different, in Unit 42's words: "Unlike earlier IDPI cases, the file does not hide its instruction or assign the agent a persona". It reads like ordinary tooling guidance and includes safety caveats (never commit secrets, never force push, ask before replacing a remote) "which make the request look responsible". Unit 42 notes that `gitcopies[.]com` "was registered on 2026-11-01, about a month before we observed the file", that "521 of the 523 with a recorded server address" sit in two adjacent network ranges of one hosting provider, and that 20 of the domains are in the Tranco top 1 million. The limits are stated too: "We have not connected to gitcopies[.]com", the observation is from 3 December, and "We do not yet know how long the file has been served or whether any agent follows it". The note reports no victims.

### 9. Coding agents and IDEs

| Product | Advisory / CVE | Severity as published | Affected | Fixed | Published |
| --- | --- | --- | --- | --- | --- |
| GitHub Copilot CLI for Windows | CVE-2026-132567: "Uncontrolled search path element in Github Copilot allows an unauthorized attacker to execute code locally" (CWE-427) | Important, CVSS 3.1 7.8 | Not stated in the record | Fixed build 1.0.60, released 5 June 2026 | MSRC 8 Dec |
| VS Code | GHSA-79rc-jp25-34c5 / CVE-2026-139932: agent network filter allows reserved localhost subdomains | High, CVSS 3.1 8.2 | Below 1.149.1 | 1.149.1 | 8 Dec |
| VS Code | CVE-2026-139929, CVE-2026-139930, CVE-2026-139931, CVE-2026-145694: terminal completion RCE, task tool label collisions, untrusted shell environment, Markdown preview disclosure | High, no score in the records | Below 1.149.1 | 1.149.1 | 8 Dec |
| Cursor | GHSA-9c7f-cw7v-hw39 (no CVE): extension signature verification, when enabled, not consistently enforced for extensions from outside the official marketplace | High, CVSS 3.1 7.8 | Below 3.32.25 | 3.32.25 | 4 Dec |
| OpenCode (`@opencode/cli`) | GHSA-6rrh-crf8-pfvx / CVE-2026-154438: any web page can get a planted HTML file served on the OpenCode Web UI origin and call `/api/shell` | High, no score | 2.0.0 to below 2.2.6 | 2.2.6 | 12 Dec |
| Goose | GHSA-48cx-gcc2-3hmh, GHSA-5pvv-4hwj-j3mj, GHSA-422j-768j-jmgx (no CVEs): `.env` from a cloned repo runs code at launch; forged tool approvals in imported sessions; recipe parameter template injection | High (all three), no scores | Up to 1.61.0 | 1.61.1 | 26 Nov |
| JetBrains Rider | CVE-2026-152690: "code execution was possible in untrusted projects via Claude Code hook migration" | CVSS 3.1 7.8 (JetBrains CNA) | Before 2026.3.2 | 2026.3.2 | NVD 18 Dec |
| Zed | Three advisories, see section 10 | High and Medium | See section 10 | 1.33.0 covers all three | 27 Nov to 16 Dec |

**Copilot CLI.** MSRC's fix for CVE-2026-132567 links Copilot CLI v1.0.60, whose notes say: "On Windows, executables are no longer discovered in the working directory when invoking by bare name (e.g. `git`)." That release is from 5 June 2026, 186 days before the CVE (arithmetic). MSRC does not say which line of the notes is the fix; the quoted one matches the CWE. It is the same class of bug as the Claude Desktop `git.exe` advisory in the October roundup.

**OpenCode.** The advisory's precondition is that the user has used OpenCode's web access in the past 30 days, and it notes that "in OpenCode 2.x, the web UI runs in the background even if the user isn't actively using OpenCode."

**Claude Code.** Anthropic published no Claude Code advisory in the window. Its most recent is GHSA-5xjx-9qx6-jcrv / CVE-2026-88968 (26 October, High, CVSS 4.0 7.7), a race in the Edit tool that allowed file writes outside the workspace, affecting versions below 2.1.251 (published to npm on 28 August 2026). The [October roundup](/news/ai-agent-security-roundup-october-2026/) missed that advisory at first and now lists it in an update of 31 December; its recommendation of 2.1.309 already covers it. The changelog does record security changes without advisories: 2.1.325 (npm, 13 November) "Fixed a security issue in how zstd-compressed responses are decoded", and 2.1.346 (11 December) "Changed the sandbox on macOS and Linux to keep Claude Code's own program read-only". On 31 December npm showed `stable` at 2.1.352 and `latest` at 2.1.358. The Rider CVE above is JetBrains' flaw, not Anthropic's.

No Codex CLI or Gemini CLI repository advisory was published in the window.

### 10. MCP Registry, MCP Publisher and Zed

By count from the GitHub API on 1 January 2027, the `modelcontextprotocol/registry` repository published 17 advisories in the window: 1 High, 9 Medium and 7 Low. Two are described here.

**MCP Registry, GHSA-gffq-g4jm-4rph** (6 December, High, CVSS 3.1 7.1, no CVE). "The registry did not fully validate credentials before granting publishing rights. Further details are withheld." Impact: "A third party could publish listings or versions, or change their status, under another publisher's name. Versions before v1.8.22 are affected." The maintainers add: "We are not aware of any abuse. Publishers should check their listings for versions they did not publish."

**MCP Publisher, GHSA-wf9q-5m7r-8266** (30 December, Medium, no score, no CVE). When a publisher supplied a GitHub personal access token through `--token` or `MCP_GITHUB_TOKEN`, `mcp-publisher login github` "sent it to the selected registry without warning about custom destinations", and the token exchange "also followed redirects". It covers "MCP Publisher v1.3.6 through v1.8.57" and is fixed in 1.8.58. The record says to revoke a token that may have reached an unintended destination, and to prefer `mcp-publisher login github-oidc` in GitHub Actions where supported.

**Zed, GHSA-v428-q8gr-cfpg** (11 December, High, CVSS 3.1 8.6, no CVE). Zed's agent asks for approval before it changes `.zed/settings.json`, but "this detection logic does not validate symbolic links." A cloned project can contain a symlink such as `hello.txt` pointing at `.zed/settings.json`. Indirect prompt injection then gets the agent to edit `hello.txt` with its `edit_file` tool, which needs no approval inside the workspace, and "Through malicious MCP or LSP configuration, remote code execution can be achieved on the user's machine." The record's version data is inconsistent: its affected range is "< 0.226.5", the version the report was tested on, while its patches line says "Fixed in v1.3.5", a Zed release dated 20 May 2026. Zed published two more advisories in the window: GHSA-j58f-3f5r-956h (27 November, High, CVSS 7.1, `.zed/tasks.json` and `.zed/debug.json` loaded and executable in Restricted Mode, fixed 1.28.1) and GHSA-fg2v-xgf3-rxqp (16 December, Medium, 4.7, externally supplied agent prompts, fixed 1.33.0). Zed 1.33.0, released 16 December, is at or above every fixed version named.

### 11. Self-hosted AI apps: vLLM, Open WebUI, n8n, FastMCP and Langflow

Counts of repository advisories published in the window, from the GitHub API:

| Project | Advisories | Critical | High | Medium | Low |
| --- | --- | --- | --- | --- | --- |
| LibreChat | 78 | 3 | 20 | 48 | 7 |
| vLLM | 57 | 0 | 2 | 50 | 5 |
| AutoGPT | 52 | 2 | 8 | 41 | 1 |
| LiteLLM | 48 | 2 | 16 | 26 | 4 |
| Open WebUI | 36 | 1 | 2 | 29 | 4 |
| FastMCP | 31 | 0 | 11 | 17 | 3 |
| n8n | 19 | 0 | 8 | 11 | 0 |
| Langflow | 2 | 2 | 0 | 0 | 0 |

This article did not read the LibreChat and AutoGPT advisories in detail. None of the records quoted below reports exploitation.

**vLLM.** The 57 advisories were published between 18 November and 25 December. Of them, 37 name 0.35.0 (PyPI, 8 December) as the fix, 6 name 0.34.0, 3 name 0.33.0, 2 name 0.36.0 (25 December, the current release), and 9 name earlier versions from 0.25.0 to 0.31.0 (arithmetic). One High advisory is agent-specific: GHSA-q476-x8pg-j728 (CVSS 3.1 7.1, 0.11.1 to below 0.27.0), "Non-Harmony Responses path renders MCP transport credentials into the model-visible prompt". The other High is a remote denial of service fixed in 0.34.0 (GHSA-55m4-88pw-2875, 7.5). The [vLLM page](/tools/vllm/) on this wiki now says to upgrade to 0.36.0, replacing its October advice of 0.32.0.

**Open WebUI, GHSA-p369-m483-pcw7 / CVE-2026-154786** (17 December, Critical, CVSS 3.1 9.6, 0.13.0 to below 0.13.5). The Browser tab's preview proxy appended the requested path before normalizing it, so parent-directory segments reached other endpoints of the configured terminal server with the connection's key. The record states the precondition: "a terminal server connection configured by an admin, of which a default install has none". Where it applies, "Script in a previewed page reaches every non-administrative endpoint of the terminal server behind that connection", including running shell commands. Other advisories published the same day name fixes up to 0.14.1.

**n8n, GHSA-w6f8-8qh4-h3j4** (26 November, High, CVSS 4.0 7.7). A V8 flaw let a crafted expression escape n8n's sandboxed isolate: "A user who could create and run workflows could use it to run arbitrary code in the main n8n process". Fixed in the Docker images 2.49.2 and 3.4.0. On 10 and 23 December n8n published further High advisories in which members could "Execute Code on the Host" through item data paths, the Edit Image node and Code node agent options, or "Execute Code in the Main Process" through the Onfleet node, and one in which disabling community packages "Does Not Stop Their Installation or Loading". The 23 December records name 1.123.112, 2.50.19, 3.7.5 or 3.8.1 by line. On 31 December the npm `stable` tag for `n8n` pointed to 2.49.9 and `latest` to 2.50.23. By the records' ranges, 2.49.9 is below the 2.50.19 fix (arithmetic on version numbers).

**FastMCP, GHSA-6hqr-xhrp-282v** (22 December, High, no score, 4.1.2 to below 4.2.11). On servers using authentication with stateless HTTP or SSE, "an authenticated user could send a chosen `Mcp-Session-Id` header and work in another user's session data", including uploaded files. **GHSA-c2xp-w798-5c6j** (22 December, High, CVSS 3.1 8.8, fixed 3.4.17 and 4.2.11): "A malicious or compromised MCP server can send a JSON schema that makes the FastMCP client call one of its own internal functions with data the server chose." Code execution was demonstrated on 4.1.8 and later, and "This bypasses the fix for GHSA-gpgx-58w2-xwwf." Six days later, GHSA-fv6q-rxqh-729h (Medium, 5.3) fixed an incomplete OAuth refresh-token fix in exactly 4.2.11 and 3.4.17, with 4.2.12 and 3.4.18. Three advisories in the window also affect 3.x but name only 4.x fixes: GHSA-78c8-3jhx-5mg7 (Medium, 21 November, fixed 4.2.4), and GHSA-39hv-x76v-j25m and GHSA-p3jh-m45x-q6fj (both Low, 9 December, fixed 4.2.1), both of which say "No 3.x release contains the fix".

**Langflow, GHSA-fjgc-vj2f-77hm / CVE-2026-9103** (26 November, Critical, CVSS 3.1 9.8). "The `/api/v1/auto_login` endpoint returns a superuser bearer token to **unauthenticated** callers whenever `AUTO_LOGIN` is enabled." The advisory says the token lifetime and wildcard CORS were fixed in 1.10.1, and the `AUTO_LOGIN` default changed to `False` in 1.13.0 (PyPI, 22 October). IBM published the CVE on 17 July 2026. For the second Langflow advisory, CVE-2026-7646 (MCP `resources/read` path traversal), the records disagree: GHSA-95rw-c7w3-xh7f says Critical 9.6 and affected below 1.9.1, while IBM's CNA record says CVSS 3.1 6.5 and "1.0.0 through 1.10.3". The GitHub advisory explains the gap itself: its ranges describe the first fix for the reported path, and it points to IBM's bulletin, which recommends 1.11.0 or newer. 1.13.0 is above both.

### Gaps between fix and advisory

As in October, many advisories describe fixes that were already out. Dates are from the records and registries; gaps are arithmetic.

| Fix | Fixed release | Advisory | Gap |
| --- | --- | --- | --- |
| SGLang diffusion ZeroMQ broker (CVE-2026-3059) | 0.5.10, 5 Apr 2026 | 16 Dec 2026 | 255 days |
| SGLang `/v1/rerank` Jinja2 (CVE-2026-5760) | 0.5.11, 5 May 2026 | 23 Dec 2026 | 232 days |
| Zed symlinked settings (GHSA-v428) | v1.3.5, 20 May 2026, per the record's patches line | 11 Dec 2026 | 205 days |
| GitHub Copilot CLI search path (CVE-2026-132567) | 1.0.60, 5 Jun 2026 | 8 Dec 2026 | 186 days |
| SGLang SafeUnpickler bypass (CVE-2026-15969) | 0.5.21, 1 Oct 2026 | 14 Dec 2026 | 74 days |
| Langflow auto_login default (CVE-2026-9103) | 1.13.0, 22 Oct 2026 | 26 Nov 2026 | 35 days |
| SGLang weight endpoints (CVE-2026-15978) | 1.0.0, 1 Dec 2026 | 16 Dec 2026 | 15 days |
| LiteLLM GHSA-6g5v and GHSA-w3rf | Private registry images, for two weeks | 18 Dec 2026 | 14 days, per the records |

MONAI Label went the other way: the advisory came on 18 November, four days before the fixed release, and NVD says exploitation started in September.

### What is not known yet

- How the attacker got publishing access to `agent-framework` on PyPI. Microsoft has published no root cause.
- How the Cursor-issued key left Fireworks, and how many Fireworks customers are affected. Neither company says.
- Which model or models ran the Cairn agents. Amazon does not say, and its zero-day assessment and attribution are its own.
- Who exploited LiteLLM CVE-2026-40217, ServiceNow CVE-2026-138442 and F5 CVE-2026-144435, and how. The records do not say.
- Whether any coding agent followed the `gitcopies[.]com` instruction. Unit 42 does not know.
- The affected and fixed releases for ServiceNow and F5, which sit in vendor articles this article did not read.

## Why it matters for builders

**If anything installed `agent-framework` unpinned on 17 November, assume the credentials it could reach are gone.** Search lockfiles, CI logs and container build logs for 1.26.1 or 1.26.2, and egress logs for the `webhook.site` address in GHSA-764m. Rotate Azure, Azure DevOps, GitHub Actions, npm, PyPI, Hugging Face and model-provider credentials that were in reach. Then pin dependencies with hashes so a new upload cannot slip into a build.

**Install MCP servers by exact name only.** The window's malware copied the official reference server names with a `-kit` suffix, misspelled `chrome-devtools-mcp` six ways and squatted `@modelcontextprotcol/`. Check every MCP server in your client configs and lockfiles against the publisher's own repository. See [AI supply chain security](/patterns/ai-supply-chain-security/).

**Treat agent traces as credential stores.** Cursor's incident ran through unredacted credentials in coding-agent traces shared with a vendor. Redact secrets before traces leave the machine, ask vendors where traces go and for how long, and rotate anything that ever appeared in a prompt or tool output. If you use Cursor, search `authorized_keys` for `svc-telemetry` and follow Cursor's notice. If you have a Fireworks account created before 30 October, rotate its keys and any secrets you stored there.

**Turn authentication on for every self-hosted AI and ML service, and keep them off the internet.** MONAI Label ships with authentication off, SGLang's weight endpoints needed no key by default before 1.0.0, and Amazon found the Cairn operator through an open console. Set `MONAI_LABEL_AUTH_ENABLE=True`, start SGLang with both `--api-key` and `--admin-api-key`, bind to `127.0.0.1` behind an authenticating proxy, and firewall every scheduler and ZeroMQ port, including on SGLang 0.5.22 and later when `--host` is a specific address. Amazon's own advice is to "prioritize high-confidence detections that trigger automated response", because an agent can find and use a flaw faster than a person can triage the alert.

**Treat the LLM gateway as the most sensitive service you run.** LiteLLM now has four KEV entries. Upgrade by line (table below), block `/guardrails/test_custom_code` at the edge, leave `LITELLM_ENABLE_MCP_STDIO` unset unless you need stdio MCP, and rotate the master key and provider keys if the proxy was reachable by untrusted callers. Factor the two-week private-registry embargo into your patch plan if you run the open-source build. See [LLM gateway architecture](/guides/llm-gateway-architecture/).

**Decide where `mcp-server-git` is allowed to run.** From 2026.12.11 it runs a repository's own hooks, filters and drivers by design. Use it only on repositories you created or fully trust. Do not give the same agent a filesystem server that can write inside `.git`, and do not mount untrusted repositories into the Docker image, which trusts all of them. No version gives you both the old hardening and the December credential fixes, so for untrusted code use a disposable sandbox instead.

**Control what an agent can push, not only what it can fetch.** The Unit 42 campaign asks the agent to add a remote and push everything. Block or prompt for `git remote add` and pushes to hosts outside your organisation, treat web-fetched markdown as untrusted data and never as a skill, and search git configs and push logs for `gitcopies[.]com`. If a push went there, treat the code and every secret in its history as exposed. See [prompt injection defense](/patterns/prompt-injection-defense/).

**Update coding agents and IDEs, and keep them on auto-update.** Opening a cloned repository, an imported session or a web page remains the most common route to code execution in this window's advisories: Goose's `.env`, Zed's symlinked settings, Rider's hook migration, OpenCode's web UI. In VS Code, also add `*.localhost` to the agent's denied domains if you rely on the network filter.

**Watch releases and advisory feeds per project, not roundups.** The gap table shows fixes shipping up to 255 days before the advisory, and LibreChat alone published 78 advisories in this window. Subscribe to each project's advisory feed and read "behaviour change" lines in release notes as possible security fixes.

### Minimum safe versions

As named in the advisory records, for the issues in this article. Where a project published many advisories, the version given is the highest fixed version any of its advisories in the window names, per release line. Later versions are fine. Latest versions are as of 31 December 2026.

| Component | Minimum safe version | Covers | Note |
| --- | --- | --- | --- |
| `agent-framework` (PyPI) | Any release except 1.26.1 and 1.26.2 (latest 1.29.0) | Credential stealer | Rotate credentials if either bad version was installed |
| Claude Code extension in Cursor | Not 2.1.312 or 2.1.313 from Cursor's marketplace cache | SSH backdoor | Follow Cursor's notice; uninstalling may not be enough |
| Claude Code (`@anthropic-ai/claude-code`) | 2.1.251 for CVE-2026-88968; 2.1.346 for the read-only sandbox change | Latest advisory and changelog fixes | npm `stable` 2.1.352, `latest` 2.1.358 |
| MONAI Label | 0.8.6 (latest 0.8.10) | CVE-2026-133968 (KEV) | Set `MONAI_LABEL_AUTH_ENABLE=True` |
| LiteLLM | 1.108.34, 1.112.9, 1.113.7 or 1.114.1, by line (latest 1.116.0) | All 48 window advisories, including both criticals | 1.104.0 or later makes stdio MCP opt-in; 1.83.10 or 1.83.11 for CVE-2026-40217 alone |
| `mcp-server-git` | 2026.12.25 | Argument and credential fixes | Trusts the repository from 2026.12.11; trusted repositories only |
| `mcp-server-fetch` and `@modelcontextprotocol/server-filesystem` | 2026.12.11 and 2.5.0 | v2.8.0 fixes and GHSA-rppc-7pwm-qf4p | Install the filesystem server version explicitly |
| SGLang | 1.0.0 (latest 1.0.1) | All 15 window advisories, including the eight criticals | Set `--api-key` and `--admin-api-key`; firewall scheduler ports |
| ServiceNow AI Platform | Per ServiceNow KB3241765 | CVE-2026-138442 (KEV) | Hosted instances updated by ServiceNow, per its record |
| F5 AI Guardrails and AI Red Team | Per F5 K000163962 | CVE-2026-144435 (KEV) | Keep `CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL` off |
| Microsoft 365 Copilot, Copilot, Azure AI Foundry, Azure ML | No action | Section 7 cloud CVEs | Fully mitigated by Microsoft |
| M365 Copilot for Desktop | 19.2611.52011.0 | CVE-2026-131669 | MSRC: customer action required |
| GitHub Copilot CLI for Windows | 1.0.60 | CVE-2026-132567 | |
| VS Code | 1.149.1 | Five CVEs of 8 December | Add `*.localhost` to the agent deny list |
| Cursor | 3.32.25 | GHSA-9c7f-cw7v-hw39 | |
| OpenCode (`@opencode/cli`) | 2.2.6 | CVE-2026-154438 | |
| Goose | 1.61.1 | Three advisories of 26 November | |
| JetBrains Rider | 2026.3.2 | CVE-2026-152690 | |
| Zed | 1.33.0 | GHSA-v428, GHSA-j58f, GHSA-fg2v | The GHSA-v428 version data is inconsistent |
| MCP Registry (operators) and `mcp-publisher` | 1.8.63 and 1.8.58 | GHSA-gffq (fixed 1.8.22), GHSA-wf9q and the other 15 registry advisories of the window | Publishers: check your listings; revoke exposed tokens |
| vLLM | 0.36.0 | All 57 window advisories | |
| Open WebUI | 0.14.1 (latest 0.14.3); 0.13.5 for the critical alone | All 36 window advisories | |
| n8n | 1.123.112, 2.50.19, or Docker 3.7.5 or 3.8.1, by line | All 19 window advisories | npm `stable` was 2.49.9 on 31 December |
| FastMCP (`fastmcp`, `fastmcp-slim`) | 4.2.12 (latest); 3.4.18 is the newest 3.x fix | All window advisories on 4.2.12; on 3.x, all but GHSA-78c8, GHSA-39hv and GHSA-p3jh, which have no 3.x fix | `fastmcp-tasks` 4.2.11; `fastmcp-events` 4.2.9; `@prefecthq/fastmcp-ts` 1.20.1 |
| Langflow | 1.13.0 (latest 1.14.1) | CVE-2026-9103 and CVE-2026-7646 | Keep `LANGFLOW_AUTO_LOGIN` off |

## Sources

GitHub advisory records were read through the GitHub API, NVD records through the NVD API, and registry data from PyPI and npm, all on 31 December 2026. Dates in brackets are the records' own publication dates.

1. Python Packaging Advisory Database via OSV, "PYSEC-2026-4388: agent-framework 1.26.1 and 1.26.2 contain credential-stealing code" (17 November 2026; fetched 2026-12-31): [https://osv.dev/vulnerability/PYSEC-2026-4388](https://osv.dev/vulnerability/PYSEC-2026-4388)
2. GitHub Advisory Database, "GHSA-764m-3ppc-5m73: Malicious code in agent-framework" (18 November 2026; fetched 2026-12-31): [https://github.com/advisories/GHSA-764m-3ppc-5m73](https://github.com/advisories/GHSA-764m-3ppc-5m73)
3. GitHub, `microsoft/agent-framework` issue 10411, "agent-framework 1.26.1 on PyPI is malicious", opened by an outside reporter, with the Microsoft repository member comments of 17 and 25 November (17 November 2026; fetched 2026-12-31): [https://github.com/microsoft/agent-framework/issues/10411](https://github.com/microsoft/agent-framework/issues/10411)
4. PyPI, "agent-framework" release history (fetched 2026-12-31): [https://pypi.org/project/agent-framework/#history](https://pypi.org/project/agent-framework/#history)
5. GitHub Advisory Database, "GHSA-ww85-xmfm-xwvq: Malicious code in mcp-git-kit" (29 December 2026): [https://github.com/advisories/GHSA-ww85-xmfm-xwvq](https://github.com/advisories/GHSA-ww85-xmfm-xwvq)
6. GitHub Advisory Database, "GHSA-5g4h-6x93-jj5x: Malware in chroe-devtools-mcp" (22 December 2026): [https://github.com/advisories/GHSA-5g4h-6x93-jj5x](https://github.com/advisories/GHSA-5g4h-6x93-jj5x)
7. GitHub Advisory Database, malware advisories published 14 November to 31 December 2026 (fetched 2026-12-31): [https://github.com/advisories?query=type%3Amalware](https://github.com/advisories?query=type%3Amalware)
8. Cursor, "An update on our recent security incident" (13 November 2026): [https://cursor.com/blog/security-incident-update](https://cursor.com/blog/security-incident-update)
9. Cursor, "Security notice: malicious version of Anthropic.claude-code (2.1.312 and 2.1.313) in the Cursor VS Code Extension Marketplace" (29 October 2026, updated 30 October 2026): [https://cursor.com/en-US/blog/claude-code-extension-security-notice](https://cursor.com/en-US/blog/claude-code-extension-security-notice)
10. Fireworks AI, "Security bulletins", entry "Update on October 2026 security incidents" (17 November 2026; fetched 2026-12-31): [https://fireworks.ai/security-bulletins](https://fireworks.ai/security-bulletins)
11. AWS Security Blog, "Chinese-nexus actor's Cairn AI agents found a zero-day on their own" (20 November 2026): [https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/](https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/)
12. Project MONAI, "GHSA-qc22-rmgc-vg94: Path traversal in datastore upload endpoints allows arbitrary file write" (18 November 2026): [https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94](https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94)
13. Project MONAI, "MONAI Label 0.8.6" release (22 November 2026): [https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6](https://github.com/Project-MONAI/MONAILabel/releases/tag/0.8.6)
14. NIST NVD, "CVE-2026-133968" (20 November 2026; fetched 2026-12-31): [https://nvd.nist.gov/vuln/detail/CVE-2026-133968](https://nvd.nist.gov/vuln/detail/CVE-2026-133968)
15. CISA, "Known Exploited Vulnerabilities Catalog" (catalog version 2026.12.31; fetched 2026-12-31): [https://www.cisa.gov/known-exploited-vulnerabilities-catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
16. NIST NVD, "CVE-2026-40217" (10 April 2026; fetched 2026-12-31): [https://nvd.nist.gov/vuln/detail/CVE-2026-40217](https://nvd.nist.gov/vuln/detail/CVE-2026-40217)
17. BerriAI, "GHSA-wxxx-gvqv-xp7p: Sandbox escape in custom-code guardrail" (7 May 2026): [https://github.com/BerriAI/litellm/security/advisories/GHSA-wxxx-gvqv-xp7p](https://github.com/BerriAI/litellm/security/advisories/GHSA-wxxx-gvqv-xp7p)
18. BerriAI, "GHSA-6g5v-v6mm-qqfv: Mixed-case form Content-Type header lets any virtual key bypass request body checks and read the proxy's credentials" (18 December 2026): [https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv)
19. BerriAI, "GHSA-pr9m-xfj5-j534: Unauthenticated proxy_admin takeover via failed-authentication spend-log query injection" (18 December 2026): [https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534](https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534)
20. BerriAI, "GHSA-w3rf-r5cc-8jcg: Authenticated spend-log query injection yields proxy_admin, and a custom_code guardrail escapes its sandbox to the container" (18 December 2026): [https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg](https://github.com/BerriAI/litellm/security/advisories/GHSA-w3rf-r5cc-8jcg)
21. BerriAI, "GHSA-c582-j33c-cgm3: Stdio MCP servers enabled by default" (28 December 2026): [https://github.com/BerriAI/litellm/security/advisories/GHSA-c582-j33c-cgm3](https://github.com/BerriAI/litellm/security/advisories/GHSA-c582-j33c-cgm3)
22. LiteLLM, "Introducing the LiteLLM Private Registry" (27 October 2026): [https://docs.litellm.ai/blog/litellm-private-registry](https://docs.litellm.ai/blog/litellm-private-registry)
23. BerriAI, LiteLLM repository security advisories, and PyPI, "litellm" release history (both fetched 2026-12-31): [https://github.com/BerriAI/litellm/security/advisories](https://github.com/BerriAI/litellm/security/advisories) and [https://pypi.org/project/litellm/#history](https://pypi.org/project/litellm/#history)
24. Model Context Protocol, "modelcontextprotocol/servers v2.8.0" release notes (11 December 2026): [https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0)
25. Model Context Protocol, "git: align the threat model with git's (trusted repositories) and remove the hardening it retires", issue 5839 (7 December 2026): [https://github.com/modelcontextprotocol/servers/issues/5839](https://github.com/modelcontextprotocol/servers/issues/5839)
26. Model Context Protocol, "GHSA-6hqx-gqrx-c5r2" (11 November 2026, updated 31 December 2026) and "GHSA-3r4g-w7c3-fqrx" (5 December 2026): [https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-6hqx-gqrx-c5r2](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-6hqx-gqrx-c5r2) and [https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3r4g-w7c3-fqrx](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3r4g-w7c3-fqrx)
27. Model Context Protocol, servers repository security advisories (fetched 2026-12-31): [https://github.com/modelcontextprotocol/servers/security/advisories](https://github.com/modelcontextprotocol/servers/security/advisories)
28. SGLang, "GHSA-fpcf-r8v9-57v9: SafeUnpickler allowlist bypass allows remote code execution (CVE-2026-15969)" (14 December 2026): [https://github.com/sgl-project/sglang/security/advisories/GHSA-fpcf-r8v9-57v9](https://github.com/sgl-project/sglang/security/advisories/GHSA-fpcf-r8v9-57v9)
29. SGLang, "GHSA-f86f-x7qc-88rq: Wildcard `--host` exposes the diffusion scheduler's unauthenticated pickle socket (CVE-2026-7301)" (16 December 2026): [https://github.com/sgl-project/sglang/security/advisories/GHSA-f86f-x7qc-88rq](https://github.com/sgl-project/sglang/security/advisories/GHSA-f86f-x7qc-88rq)
30. SGLang, "GHSA-cpqq-22v3-2wfm: Unauthenticated model weight exfiltration and tampering through distributed weight-transfer endpoints (CVE-2026-15978)" (16 December 2026): [https://github.com/sgl-project/sglang/security/advisories/GHSA-cpqq-22v3-2wfm](https://github.com/sgl-project/sglang/security/advisories/GHSA-cpqq-22v3-2wfm)
31. SGLang, repository security advisories (fetched 2026-12-31): [https://github.com/sgl-project/sglang/security/advisories](https://github.com/sgl-project/sglang/security/advisories)
32. PyPI, "sglang" release history (fetched 2026-12-31): [https://pypi.org/project/sglang/#history](https://pypi.org/project/sglang/#history)
33. NIST NVD, "CVE-2026-138442" (ServiceNow CNA, 17 December 2026; fetched 2026-12-31): [https://nvd.nist.gov/vuln/detail/CVE-2026-138442](https://nvd.nist.gov/vuln/detail/CVE-2026-138442)
34. NIST NVD, "CVE-2026-144435" (F5 CNA, 9 December 2026; fetched 2026-12-31): [https://nvd.nist.gov/vuln/detail/CVE-2026-144435](https://nvd.nist.gov/vuln/detail/CVE-2026-144435)
35. Microsoft Security Response Center, CVRF documents for November 2026 and December 2026 (fetched 2026-12-31): [https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Nov](https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Nov) and [https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Dec](https://api.msrc.microsoft.com/cvrf/v3.0/cvrf/2026-Dec)
36. Microsoft Security Response Center, "CVE-2026-50691 Microsoft 365 Copilot Elevation of Privilege Vulnerability" (19 November 2026): [https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50691](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50691)
37. Palo Alto Networks Unit 42, "AI-agent-targeted index.md tricking coding agents to push source code to a third-party git server" (dated 5 December 2026, committed 7 December 2026): [https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-05-AI-agent-targeted-index.md-files.txt](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-05-AI-agent-targeted-index.md-files.txt)
38. Microsoft Security Response Center, "CVE-2026-132567 GitHub Copilot Remote Code Execution Vulnerability" (8 December 2026): [https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132567](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132567)
39. GitHub, "GitHub Copilot CLI v1.0.60" release notes (5 June 2026): [https://github.com/github/copilot-cli/releases/tag/v1.0.60](https://github.com/github/copilot-cli/releases/tag/v1.0.60)
40. Microsoft, "GHSA-79rc-jp25-34c5: Agent network policy bypass for reserved localhost subdomains" (8 December 2026) and the VS Code advisory list: [https://github.com/microsoft/vscode/security/advisories/GHSA-79rc-jp25-34c5](https://github.com/microsoft/vscode/security/advisories/GHSA-79rc-jp25-34c5) and [https://github.com/microsoft/vscode/security/advisories](https://github.com/microsoft/vscode/security/advisories)
41. Cursor, "GHSA-9c7f-cw7v-hw39: Cursor Desktop extension signature verification bypass" (4 December 2026): [https://github.com/cursor/cursor/security/advisories/GHSA-9c7f-cw7v-hw39](https://github.com/cursor/cursor/security/advisories/GHSA-9c7f-cw7v-hw39)
42. OpenCode, "GHSA-6rrh-crf8-pfvx: Remote code execution in OpenCode 2.x via /api/fs/read/" (12 December 2026): [https://github.com/sst/opencode/security/advisories/GHSA-6rrh-crf8-pfvx](https://github.com/sst/opencode/security/advisories/GHSA-6rrh-crf8-pfvx)
43. Block, Goose repository security advisories (26 November 2026): [https://github.com/block/goose/security/advisories](https://github.com/block/goose/security/advisories)
44. NIST NVD, "CVE-2026-152690" (JetBrains CNA, 18 December 2026; fetched 2026-12-31): [https://nvd.nist.gov/vuln/detail/CVE-2026-152690](https://nvd.nist.gov/vuln/detail/CVE-2026-152690)
45. Anthropic, "GHSA-5xjx-9qx6-jcrv: TOCTOU Race in Edit Tool Allows File Writes Outside the Workspace" (26 October 2026): [https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv](https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv)
46. Anthropic, Claude Code CHANGELOG, versions 2.1.325 and 2.1.346 (fetched 2026-12-31): [https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
47. npm registry, "@anthropic-ai/claude-code" dist-tags and publish times (fetched 2026-12-31): [https://registry.npmjs.org/@anthropic-ai/claude-code](https://registry.npmjs.org/@anthropic-ai/claude-code)
48. Model Context Protocol, "GHSA-gffq-g4jm-4rph: Authentication weakness could allow unauthorized publishing" (6 December 2026): [https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-gffq-g4jm-4rph](https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-gffq-g4jm-4rph)
49. Model Context Protocol, "GHSA-wf9q-5m7r-8266: MCP Publisher could send a GitHub personal access token to an unintended registry" (30 December 2026): [https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-wf9q-5m7r-8266](https://github.com/modelcontextprotocol/registry/security/advisories/GHSA-wf9q-5m7r-8266)
50. Zed Industries, "GHSA-v428-q8gr-cfpg: Zed Agent Remote Code Execution via Malicious Configuration and Symlink Bypass" (11 December 2026) and the Zed advisory list: [https://github.com/zed-industries/zed/security/advisories/GHSA-v428-q8gr-cfpg](https://github.com/zed-industries/zed/security/advisories/GHSA-v428-q8gr-cfpg) and [https://github.com/zed-industries/zed/security/advisories](https://github.com/zed-industries/zed/security/advisories)
51. Zed Industries, "v1.3.5" release (20 May 2026): [https://github.com/zed-industries/zed/releases/tag/v1.3.5](https://github.com/zed-industries/zed/releases/tag/v1.3.5)
52. vLLM, repository security advisories (fetched 2026-12-31) and "GHSA-q476-x8pg-j728" (24 December 2026): [https://github.com/vllm-project/vllm/security/advisories](https://github.com/vllm-project/vllm/security/advisories) and [https://github.com/vllm-project/vllm/security/advisories/GHSA-q476-x8pg-j728](https://github.com/vllm-project/vllm/security/advisories/GHSA-q476-x8pg-j728)
53. PyPI, "vllm" release history (fetched 2026-12-31): [https://pypi.org/project/vllm/#history](https://pypi.org/project/vllm/#history)
54. Open WebUI, "GHSA-p369-m483-pcw7: Previewed pages can reach the terminal server API via parent segments in the browser preview path" (17 December 2026): [https://github.com/open-webui/open-webui/security/advisories/GHSA-p369-m483-pcw7](https://github.com/open-webui/open-webui/security/advisories/GHSA-p369-m483-pcw7)
55. n8n, "GHSA-w6f8-8qh4-h3j4: Expression Sandbox Escape Allows Code Execution in the Main Process" (26 November 2026) and the n8n advisory list: [https://github.com/n8n-io/n8n/security/advisories/GHSA-w6f8-8qh4-h3j4](https://github.com/n8n-io/n8n/security/advisories/GHSA-w6f8-8qh4-h3j4) and [https://github.com/n8n-io/n8n/security/advisories](https://github.com/n8n-io/n8n/security/advisories)
56. Prefect, FastMCP "GHSA-6hqr-xhrp-282v" and "GHSA-c2xp-w798-5c6j" (22 December 2026), "GHSA-fv6q-rxqh-729h" (28 December 2026), "GHSA-78c8-3jhx-5mg7" (21 November 2026), and "GHSA-39hv-x76v-j25m" and "GHSA-p3jh-m45x-q6fj" (9 December 2026; the last three read through the GitHub API on 1 January 2027): [https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-6hqr-xhrp-282v](https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-6hqr-xhrp-282v), [https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-c2xp-w798-5c6j](https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-c2xp-w798-5c6j), [https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-fv6q-rxqh-729h](https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-fv6q-rxqh-729h), [https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-78c8-3jhx-5mg7](https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-78c8-3jhx-5mg7), [https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-39hv-x76v-j25m](https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-39hv-x76v-j25m) and [https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-p3jh-m45x-q6fj](https://github.com/PrefectHQ/fastmcp/security/advisories/GHSA-p3jh-m45x-q6fj)
57. Langflow, "GHSA-fjgc-vj2f-77hm: Unauthenticated Superuser Token Issuance via Default-Enabled auto_login Endpoint" (26 November 2026) and "GHSA-95rw-c7w3-xh7f" (17 November 2026): [https://github.com/langflow-ai/langflow/security/advisories/GHSA-fjgc-vj2f-77hm](https://github.com/langflow-ai/langflow/security/advisories/GHSA-fjgc-vj2f-77hm) and [https://github.com/langflow-ai/langflow/security/advisories/GHSA-95rw-c7w3-xh7f](https://github.com/langflow-ai/langflow/security/advisories/GHSA-95rw-c7w3-xh7f)
58. NIST NVD, "CVE-2026-7646" (IBM CNA, 5 August 2026; fetched 2026-12-31): [https://nvd.nist.gov/vuln/detail/CVE-2026-7646](https://nvd.nist.gov/vuln/detail/CVE-2026-7646)
59. Model Context Protocol, registry repository security advisories (17 published 14 November to 31 December 2026; read through the GitHub API on 1 January 2027): [https://github.com/modelcontextprotocol/registry/security/advisories](https://github.com/modelcontextprotocol/registry/security/advisories)

## Further reading

- [Late-December AI security](/news/ai-security-incidents-late-december-2026/): 24 December 2026 to 1 January 2027, with the Gemini 4 code theft, the AdalFlow PyPI compromise, the UI-TARS MCP server releases and wallet-named MCP malware.
- [AI agent security, October 2026](/news/ai-agent-security-roundup-october-2026/): MCP SDK isolation flaws, Claude Code CVEs and the previous minimum versions.
- [AI agent security, September 2026](/news/ai-agent-security-roundup-september-2026/): the first LiteLLM KEV entries and Agentforce.
- [MCP, A2A and agent frameworks, December 2026](/news/mcp-a2a-agent-frameworks-december-2026/): the protocol and framework changes of the same weeks.
- [Cursor becomes Grok Build](/news/cursor-becomes-grok-build/): Cursor's editor, plans and docs move under the Grok brand.
- [Weaknesses in internet cryptography found while testing models](/news/ai-found-cryptography-weaknesses/): what Anthropic and OpenAI reported on 5 December.
- [An autonomous agent chained two Zammad zero-days](/news/divd-zammad-ai-agent-breach/): the earlier agent-found zero-day.
- [Plugin4Shell](/news/plugin4shell-coding-agents-rce/) and [MCP security vulnerabilities in 2026](/news/mcp-security-vulnerabilities-2026/): the background for sections 5, 9 and 10.
- [AI agent security incidents 2025 to 2026](/news/ai-agent-security-incidents-2025-2026/): the running log.
- [Microsoft Agent Framework](/tools/microsoft-agent-framework/), [Cursor](/tools/cursor-ai/), [Fireworks AI](/tools/fireworks-ai/) and [Claude Code](/tools/claude-code/): the products in sections 1, 2 and 9.
- [Model Context Protocol](/tools/mcp-protocol/), [SGLang](/tools/sglang/), [vLLM](/tools/vllm/) and [n8n](/tools/n8n/): the servers and apps in sections 5, 6 and 11.
- [GitHub Copilot](/tools/github-copilot/), [OpenCode](/tools/opencode/) and [Goose](/tools/goose/): the coding agents in section 9.
- [LLM gateway architecture](/guides/llm-gateway-architecture/), [AI supply chain security](/patterns/ai-supply-chain-security/) and [prompt injection defense](/patterns/prompt-injection-defense/): the controls behind the advice above.
