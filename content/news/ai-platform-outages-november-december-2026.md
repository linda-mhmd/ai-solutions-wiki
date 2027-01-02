---
title: "Outage reports, November to December 2026: Microsoft 365, Azure Storage, Azure DNS and Claude"
description: "Microsoft traces the 12 to 13 November Microsoft 365 outage to a latent defect in a July gateway fix, spread by its own traffic redirection to over 80% of servers. A security scan hit a latent Azure Storage bug in 57 regions on 13 December. Claude's 7 December incident had 53 minutes of stated impact."
date: 2026-12-13
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [outage, reliability, microsoft, microsoft-365, azure, azure-storage, dns, anthropic, claude, post-incident-review, incident-response, resilience]
related:
  - news/microsoft-365-outage-november-2026
  - news/ai-platform-outages-reliability-2026
  - news/openai-anthropic-google-outages-sept-2026
  - patterns/multi-provider-llm-failover
  - patterns/retry-and-backoff
  - patterns/circuit-breaker-ai
  - patterns/progressive-delivery-ai
  - guides/incident-management-ai
  - glossary/idempotency
---

Between 12 November and 27 December 2026, three Microsoft incidents and a run of Claude incidents hit the services that AI products are built on. Microsoft has now published a report for each of its three: the Microsoft 365 outage of 12 to 13 November (EX1550543 and MO1550821), the Azure Storage failure of 13 to 14 December (YG6T-SK8) and the Azure DNS failure in West Europe on 14 December (JR7S-M18). Anthropic's status page gives impact windows for most of its incidents. Beyond pointing to Microsoft or an unnamed upstream provider in a few, it gives no causes.

The Microsoft reports are worth reading in full. Two of the three incidents started from latent defects: one in production since July, the other since the component was first built. In two of the three, the automation built to route around failure helped spread it. This entry sets out what each report says, then what to design for.

## What is actually different

### Microsoft 365, 12 to 13 November

Microsoft's preliminary post-incident report (PIR), dated 15 November 2026, replaces the working explanations that circulated during the outage, including the ones in [our first report](/news/microsoft-365-outage-november-2026/). Microsoft publishes PIRs in the Microsoft 365 admin centre, which needs a sign-in. We read the copy published by the French outlet Next, which carries Microsoft's title, report date and copyright notice. Expert Insights, used here only for corroboration, reports the same three causes and the same figures.

In short, the PIR puts impact from 4:20 pm UTC on 12 November to 4:10 pm UTC on 13 November (23 hours 50 minutes, our arithmetic). Three factors together took down the networking gateway in front of many Microsoft 365 services: a latent defect in a Windows fix built for those gateway servers, deployed since July; extra load after Teams failed over at 1:07 am UTC to the gateway that also serves Exchange Online; and nearly 14% of gateway capacity already out of service. Automatic traffic redirection carried the failure from server to server until "more than 80% of servers were unresponsive." Servers fell over again as they came back, and because the defect was months old, Microsoft says its normal rollback, flighting and feature flags could not quickly revert it. Microsoft's own times, the full list of affected services and the fix are on our dedicated entry, under [What Microsoft's report says](/news/microsoft-365-outage-november-2026/#what-microsofts-report-says).

Anthropic's status page shows the same outage from the other side. Its incident "Elevated errors affecting the Microsoft 365 connector" says mail, calendar and search tools in the connector, and Claude for Outlook, "returned errors for many requests" from 4:03 pm UTC on 12 November to 4:40 pm UTC on 13 November "because of a Microsoft 365 service incident". Microsoft's own timeline has its anomaly detection monitor identifying "an increase in end-user connectivity issues" at 4:03 pm UTC.

### Azure Storage, 13 to 14 December (YG6T-SK8)

| Item | What Microsoft's PIR says |
|---|---|
| Impact window | 5:20 pm UTC on 13 December to 11:55 am UTC on 14 December (18 hours 35 minutes, our arithmetic). "By 04:30 UTC on 14 December, more than 99.9% of affected data access was restored." |
| Scope | "Although 57 public Azure regions experienced some impact, no more than 10% of Storage nodes in any one region were affected during the incident." |
| Cause | A latent defect in the Host Agent, "a component that runs on each server and manages its health", present "since it was first created". When the agent stops, the platform takes the server offline to protect data. |
| Trigger | Microsoft says the defect "was triggered by one of our internal, authorized security scans". The scan "was treated as an operational security assessment, not a software deployment", so it was "not subject to the same 'safe deployment practices'". The scan ended at about 6:25 pm UTC. Microsoft "found no evidence of malicious activity or unauthorized access". |
| Recovery | The recovery procedure "was new". Manual recovery started at 10:13 pm UTC "while challenges with recovery tooling and permissions delayed automating it". About one third of nodes were back by 11:46 pm UTC, about 97.8% by 2:28 am UTC, and 100% of storage by 11:55 am UTC. |
| Data | "Customer data durability was not at risk." |
| Repairs | The scan is stopped and future scans roll out progressively (completed). Configuration changes for resilience, estimated January 2027. A permanent Host Agent fix, estimated April 2027. |

The PIR lists the dependent services one by one, with their own windows. The ones closest to AI workloads:

| Service | Window (UTC) per the PIR | What failed |
|---|---|---|
| Azure AI Search | about 6 pm on 13 Dec to 5 am on 14 Dec | Data plane and/or control plane failures, in 24 regions (our count from the PIR's list) |
| Key Vault | 5:22 pm on 13 Dec to 4:29 am on 14 Dec | Failed requests, varying "between vaults or between objects within a vault" |
| Cosmos DB | 6 pm on 13 Dec to 1:25 am on 14 Dec | Higher read latency or timeouts in Central US |
| SQL Database and SQL Managed Instance | 5:20 pm on 13 Dec to 11:55 am on 14 Dec | Data plane disruption |
| Application Insights and Log Analytics | 6:16 pm on 13 Dec to 7:44 pm on 14 Dec | Data latency "which may have resulted in missed or delayed alerts" |

Databricks, Event Hubs and Service Bus, App Service, Virtual Machines, AKS, Logic Apps, Backup, Container Registry and PostgreSQL flexible server are also listed. Azure OpenAI, Foundry Models and Foundry Agent Service are not in the list. Whether they were affected is not published.

One detail does not add up. Microsoft counts 57 regions, but the Storage region list in the same PIR names 58 by our count, including both Jio India regions. We quote Microsoft's figure.

### Azure DNS in West Europe, 14 December (JR7S-M18)

| Item | What Microsoft's PIR says |
|---|---|
| Impact window | 10:55 am to 4 pm UTC on 14 December (5 hours 5 minutes, our arithmetic). Resolver health was normal at 4:30 pm UTC. |
| Cause | "A regression in a recent software release of one stack caused incorrect cache management." The resolver kept querying upstream servers for answers it should have served from cache. |
| How it spread | Load balancer health probes moved traffic to the second, healthy stack "while DNS clients retrying earlier failures drove a surge". Every region absorbed the surge except West Europe. |
| Why tests missed it | It "occurred only when a specific internal flag was present and the resolver was under load", a condition "not part of our regression testing". |
| Services | App Service, Azure AD B2C, Backup, Container Registry, Databricks, Data Factory, DevOps, Front Door, AKS, Resource Manager, Storage, Virtual Machines, managed identities, Microsoft Entra ID and Microsoft Graph, among others. Private DNS customers with "fallback to internet" enabled could also see failures. |
| Not affected | "This was not an outage for Azure DNS public zones, or for Azure Private DNS zones without fallback to internet enabled." |
| Customers | "There was nothing that impacted customers could have done to avoid or minimize impact from this specific service incident." |
| Repairs | Alerting re-enabled (completed). Rollback to the previous good build, estimated December 2026. Wider test suite, estimated January 2027. More capacity on both stacks, estimated April 2027. |

The DNS incident began at 10:55 am UTC, an hour before the Storage incident ended at 11:55 am UTC (our arithmetic). West Europe is on the affected lists of both.

### Claude, 12 November to 31 December

Anthropic's status page records a 7 December incident, "Elevated errors for multiple models", across claude.ai, the Claude API, Claude Code and Claude Cowork. The resolution update reads: "Impact occurred from 23:16 PT on December 6 / 07:16 UTC on December 7 to 00:09 PT / 08:09 UTC on December 7." That is 53 minutes (our arithmetic). The incident feed behind the page labels it "critical", the only incident between 12 November and 31 December with that label, by our count. The page does not name the models. It says the cause was identified but does not describe it, and no postmortem is attached.

The other model and platform-wide incidents in the same feed from 12 November to 31 December, with Anthropic's stated impact windows (durations are our arithmetic). Incidents limited to purchases, Sign in with Apple or a single feature are left out.

| Date (UTC) | What the status page names | Stated impact (UTC) |
|---|---|---|
| 13 Nov | Sign-in problems on claude.ai and Claude Code | Not stated; posted 9:58 am, resolved 11:58 am |
| 13 Nov | claude.ai, the API and Claude Code, then connectors, Managed Agents, Claude Security and Claude in Meetings | Not stated; posted 1:09 pm, resolved 3:38 pm |
| 16 Nov | Sonnet 5.5 and Fable 5.2 | 7:32 am to 8:45 am (73 min) |
| 19 Nov | Mythos 5.2 and Fable 5.2 | 8:56 am to 9:11 am (15 min) |
| 23 Nov | Mythos 5.2, Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 "and other Claude models" | 9:39 am to 9:56 am (17 min) |
| 24 Nov | Haiku 5.5 | 5:09 pm to 5:27 pm (18 min) |
| 25 Nov | Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5, posted after it ended | 4:52 am to 5:16 am (24 min) |
| 27 Nov | Fable 5.2 | 10:20 am to 10:40 am (20 min) |
| 7 Dec | "multiple Claude models", not named | 7:16 am to 8:09 am (53 min) |
| 11 Dec | Fable 5.2, Mythos 5.2 and Opus 5.5 in fast mode | 12:26 am to 12:48 am (22 min) |
| 18 Dec | Mythos 5.2 and Fable 5.2 | 3:08 pm to 3:27 pm (19 min) |

Fable 5.2 is named in seven of these incidents and Mythos 5.2 in five (our count). None has a published cause. Other upstream dependencies show in the feed. The Claude add-in disappeared from Excel, Word and PowerPoint on Mac for users with a personal Microsoft account from 11 am UTC on 19 November to 7 am UTC on 26 November, and Anthropic says "Our upstream provider deployed a fix." On 27 December an "upstream cloud provider issue" made some Claude Code on the web and Claude Cowork sessions unresponsive. Anthropic says files in sessions used between 10:40 am and 11:30 am UTC that day "may be missing or damaged", and does not name the provider. An iOS purchases incident on 9 December also points to an upstream provider. Anthropic did not link either 13 November incident to the Microsoft 365 outage running the same day, and neither do we.

The second 13 November incident shows how recovery can lag behind the headline. When errors on claude.ai, the API and Claude Code were back to normal at 3:33 pm UTC, Anthropic wrote that "Scheduled tasks and routines can run more than two hours late and some runs have been skipped", that adding a new connector was "temporarily unavailable", and that "Claude Security scans, reviews and project setup remain delayed". The incident was marked resolved five minutes later.

## Why it matters for builders

**Your failover can be the outage.** In the Microsoft 365 report, traffic redirection carried the defect from server to server. In the DNS report, health probes shifted traffic to the second stack while client retries drove a surge, and in West Europe that stack "too became degraded". Count the layers that retry in your own stack: the SDK, the orchestrator, the AI agent's own tool calls. Each one multiplies the load on a dependency that is already failing. Cap retries with [backoff and jitter](/patterns/retry-and-backoff/), give each request path a retry budget, and put a [circuit breaker](/patterns/circuit-breaker-ai/) in front of every dependency so that a failing service gets less traffic, not more. Size your headroom for a second failure while part of the fleet is already out: in Microsoft's case, nearly 14% of gateway capacity was out of service before the outage began.

**Plan recovery as its own scenario.** Microsoft's servers fell over again as soon as they came back, under the waiting traffic. Azure's storage recovery was a new procedure, slowed by tooling and permissions. Decide in advance how you bring traffic back: queue drain rates, gradual ramp-up, and who holds the permissions out of hours. Rehearse it with [chaos testing](/guides/chaos-testing-ai/), not only the failure itself.

**Put every change channel through staged rollout.** The Azure Storage trigger was a security scan that did not count as a deployment. Make a list of what can change your production fleet besides code: scans, configuration pushes, feature flags, model or prompt updates, certificate rotation. Each one needs the [progressive delivery](/patterns/progressive-delivery-ai/) gates your code deploys have.

**Rollback only covers recent changes.** Microsoft says a defect from July could not be quickly reverted with rollback or feature flags in November. Keep the ability to ship a forward fix fast, and load-test on the hardware you actually run, not on older machines.

**A healthy model does not mean a working product.** The Azure Storage incident caused failures in parts of [Azure AI Search](/tools/azure-search/), Key Vault, [Cosmos DB](/tools/azure-cosmos-db/) and SQL Database. That is retrieval, secrets and conversation state for a typical RAG or agent stack on Azure. Map which of these sit in your request path, and decide per feature whether to [degrade](/patterns/graceful-degradation-ai/) (answer without retrieval and say so) or stop with a clear error.

**Your monitoring can sit inside the blast radius.** Application Insights and Log Analytics data was delayed, which Microsoft says "may have resulted in missed or delayed alerts". Run at least one synthetic check from outside the provider you are watching. Microsoft's DNS report also recommends Azure Service Health alerts.

**A second region is not a guarantee.** Microsoft counts 57 regions with some impact from the Storage defect. It says no more than 10% of Storage nodes in any one region were affected, so the impact depended on which servers held your data. West Europe is on the affected lists of both the Storage and the DNS incidents, which overlapped by an hour.

**Fall back across models, and across providers.** Several Claude incidents named only one or two models. For those, a [fallback chain](/patterns/fallback-chain/) to another Claude model is the first line. The 23 November, 25 November and 7 December incidents hit several models at once. For those you need [a second provider](/patterns/multi-provider-llm-failover/). Test the fallback path under load before you need it.

**Make scheduled AI agent work idempotent and audit it.** Anthropic's 13 November update says some scheduled runs were skipped and others ran more than two hours late. Give every scheduled job an [idempotency](/glossary/idempotency/) key, record each expected run, and alert on runs that did not happen.

**Ask for post-incident reports.** Microsoft published a cause and a timeline for each of its three incidents. Anthropic's status page gives no cause for any incident in the Claude table above, and no impact window for the two on 13 November. If you depend on a provider for production, put PIRs and their timing into your vendor review and your [SLA](/glossary/sla-slo-sli/) conversation.

## What is not known yet

- **Microsoft 365 final report.** Microsoft scheduled it for 20 November 2026. It sits in the admin centre, behind a sign-in, and we have not read it. The preliminary report says its content is "preliminary and subject to change", and does not explain the "separate issue" that let the failure cross regional bulkheads.
- **Azure AI inference.** Neither Azure PIR names Azure OpenAI, Foundry Models or Microsoft 365 Copilot. Whether they were affected on 13 to 14 December is not published.
- **Status of the Azure reports.** Neither Azure PIR is labelled preliminary or final, and repair items run to April 2027.
- **Claude causes.** Anthropic has not published a postmortem for any incident listed here, or a cause for any incident in the table. For the connector, add-in, 9 December and 27 December incidents it points only to Microsoft or an unnamed upstream provider. "Critical" is the status page's own label.
- **Other clouds.** This entry does not cover AWS or Google Cloud.

## Sources

1. Microsoft (document republished by Next), "Preliminary Post Incident Report For Microsoft 365" (EX1550543/MO1550821, 15 November 2026): [https://next.ink/wp-content/uploads/2026/11/PostIncidentReport.pdf](https://next.ink/wp-content/uploads/2026/11/PostIncidentReport.pdf)
2. Microsoft Azure status history, "Post Incident Review (PIR): Azure Storage and dependent services: Failures and unavailability in multiple regions" (YG6T-SK8, listed 13 December 2026; fetched 2026-12-31): [https://azure.status.microsoft/en-us/status/history/](https://azure.status.microsoft/en-us/status/history/)
3. Microsoft Azure status history, "Post Incident Review (PIR): Azure DNS: Resolution failures and timeouts for multiple services in West Europe" (JR7S-M18, listed 14 December 2026; fetched 2026-12-31): [https://azure.status.microsoft/en-us/status/history/](https://azure.status.microsoft/en-us/status/history/)
4. Anthropic, Claude status, "Elevated errors for multiple models" (7 December 2026; fetched 2026-12-31): [https://status.claude.com/incidents/ghh37vs48662](https://status.claude.com/incidents/ghh37vs48662)
5. Anthropic, Claude status, "Elevated errors on claude.ai, the Claude API, and Claude Code" (13 November 2026; fetched 2026-12-31): [https://status.claude.com/incidents/34wq7gxnxvvm](https://status.claude.com/incidents/34wq7gxnxvvm)
6. Anthropic, Claude status, "Elevated errors for multiple models" (23 November 2026; fetched 2026-12-31): [https://status.claude.com/incidents/yzs0s90d8fm8](https://status.claude.com/incidents/yzs0s90d8fm8)
7. Anthropic, Claude status, "Elevated errors affecting the Microsoft 365 connector" (12 November 2026; fetched 2026-12-31): [https://status.claude.com/incidents/sqn3fg1l96dl](https://status.claude.com/incidents/sqn3fg1l96dl)
8. Anthropic, "Claude status incidents feed", JSON, source for the other incidents in the table, the add-in, 9 December and 27 December incidents, and the impact labels (fetched 2026-12-31): [https://status.claude.com/api/v2/incidents.json](https://status.claude.com/api/v2/incidents.json)
9. Expert Insights (press, for corroboration only), "Microsoft Traces Global 365 Outage to a July Fix That Its Own Failover Spread" (16 November 2026): [https://expertinsights.com/news/microsoft-365-outage-post-incident-report](https://expertinsights.com/news/microsoft-365-outage-post-incident-report)

## Further reading

- [Microsoft 365 outage takes down Copilot and the ChatGPT and Claude connectors](/news/microsoft-365-outage-november-2026/): our report from the day, written before Microsoft's PIR.
- [AI platform outages surge as enterprise adoption grows](/news/ai-platform-outages-reliability-2026/): the reliability pattern earlier in 2026.
- [ChatGPT, Claude and Gemini go down the same morning](/news/openai-anthropic-google-outages-sept-2026/): the September model-layer outages.
- [Claude Fable 5.2 and Mythos 5.2](/news/claude-fable-5-2-mythos-5-2/): the models named most often in the Claude incidents.
- [Multi-provider LLM failover](/patterns/multi-provider-llm-failover/): what it protects against, and what it does not.
- [Retry and backoff patterns for AI services](/patterns/retry-and-backoff/): retries that do not turn into a surge.
- [Progressive delivery for AI deployments](/patterns/progressive-delivery-ai/): staged rollout for every kind of change.
- [Incident management for AI systems](/guides/incident-management-ai/): running an incident when the failing part is not yours.
