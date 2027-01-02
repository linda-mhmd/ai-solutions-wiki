---
title: "Microsoft 365 Outage Takes Down Copilot and the ChatGPT and Claude Connectors"
description: "From 12 November 2026 a Microsoft 365 outage cut off Exchange Online and Outlook worldwide for almost 24 hours, with the Teams and Copilot features that rely on Exchange. Microsoft traces it to a latent defect in a July gateway fix, spread by its own traffic redirection. ChatGPT and Claude connectors lost their data."
date: 2026-11-12
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-11-13
categories: [News]
tags: [outage, reliability, microsoft, microsoft-365, copilot, connectors, incident-response, resilience]
related:
  - news/openai-anthropic-google-outages-sept-2026
  - news/ai-platform-outages-reliability-2026
  - news/ai-platform-outages-november-december-2026
  - patterns/multi-provider-llm-failover
  - guides/incident-management-ai
  - tools/mcp-protocol
---

<figure class="bz-figure">
  <img src="/img/enterprise-dark/server-room-corridor-notext.png" alt="A long, dim server-room corridor, suggesting the shared infrastructure many services sit on." loading="lazy">
  <figcaption>The AI assistants were not what failed. What failed was the mailbox underneath them, and with it everything they were connected to.</figcaption>
</figure>

> **Written on 13 November 2026.** Microsoft had not published a root cause or a post-incident report when this entry was first written, and recovery was still in progress. The reporting from that day is kept below, with Microsoft's later account in dated notes.
>
> **Update, 31 December 2026:** Microsoft's preliminary post-incident report, dated 15 November 2026, names the cause: a latent defect in a Windows fix built for its Microsoft 365 networking gateway servers, which a Teams failover and lost capacity brought out. It puts customer impact at 4:20 pm UTC on 12 November to 4:10 pm UTC on 13 November. The summary is in [What Microsoft's report says](#what-microsofts-report-says) below.

On Thursday 12 November 2026, Microsoft 365 began failing for users around the world. Exchange Online mailboxes became unreachable, and with them Outlook. Microsoft's wider incident also listed Teams, SharePoint Online, **Microsoft 365 Copilot** and Microsoft Defender XDR as affected. The disruption ran into a second day. For AI builders the interesting part is not that email went down. It is that the AI assistants on top of it, Microsoft's own and its competitors', kept running and simply lost the data they were connected to.

**Update, 1 January 2027:** We reworded the paragraph above. It first said Teams, SharePoint Online, Microsoft 365 Copilot and Defender XDR went down with Exchange. Microsoft's report says most of those services "largely remained online and accessible", and that the impact was on the parts of them "that interact with Exchange Online". Teams, OneDrive, SharePoint and Office apps could fail out of the faulty gateway and were partly restored sooner, and Teams chats and meetings worked "without issue for most of the outage".

## What happened

The times in this list are as the press reported them on 12 and 13 November. Microsoft's own incident records (EX1550543 for Exchange Online, MO1550821 for the wider Microsoft 365 incident) sit in the admin centre and on Microsoft 365 Status, which we could not read directly when this entry was written. Microsoft's own times, from its later report, are in the note after the list.

- **Earlier on 12 November**, Microsoft was dealing with a separate Teams incident affecting users in North and South America, according to the reports. At the time Microsoft had not said whether that incident was related.
- **Around 4:17 pm UTC (11:17 am ET)**, Microsoft opened EX1550543: users may be unable to connect to their mailboxes in Exchange Online through multiple connection methods.
- **At 1:26 pm ET (6:26 pm UTC)**, the wider incident MO1550821 opened, covering Exchange Online, Teams, SharePoint Online, Microsoft 365 Copilot and Defender XDR.
- **Through the evening**, Microsoft reportedly paused deployments, brought some servers back with a workaround and saw partial recovery in some regions that did not hold. Downdetector counts reported by Reuters reached more than 97,000 Outlook reports at 2:07 pm ET; another count put the Outlook peak near 128,000.
- **On 13 November**, more than 12 hours in, Microsoft described "marginal success" with users in 74 countries still affected, according to Al Jazeera, then phased recovery across North America, Europe and Asia Pacific, with delayed mail being delivered and a backlog still to clear. Microsoft had not confirmed full restoration at the time of writing.

**Update, 31 December 2026:** Microsoft's report gives its own times, and two of them differ from the reported ones above. Automation began redirecting traffic at 4:17 pm UTC, and the high-priority alert that opened EX1550543 came at 4:20 pm UTC, which Microsoft counts as the start of the incident. Microsoft published MO1550821 at 6:27 pm UTC, not 6:26 pm UTC. It confirmed at 4:10 pm UTC on 13 November that customers no longer had active impact, and it issued its final customer updates on both incidents at 4:15 am UTC on 14 November. By our arithmetic the impact window is 23 hours 50 minutes.

**Update, 1 January 2027:** Microsoft's report names a Teams failover at 1:07 am UTC on 12 November, about fifteen hours before the outage, as one of the three factors behind it: the automated failover system moved Teams traffic onto the gateway servers shared with Exchange Online. The report does not mention the Teams incident in the Americas described in the first item above, and it does not say whether that incident and the failover are connected.

## What Microsoft said about the cause during the outage

During the outage Microsoft gave no final cause, and its explanation shifted during the day:

- Servers were experiencing **elevated load**, then **a number of servers were unexpectedly unavailable after failing automated health checks**, putting strain on the remaining infrastructure.
- Overnight Microsoft reportedly **began reverting a recent network configuration change** that lined up with the start, and later said it had **not identified a correlated change**. A report attributed to The Verge's Tom Warren linked the incident to Azure virtual-network configuration changes; Microsoft did not confirm that.
- Microsoft said it saw **no indication of a cyberattack** or malicious activity.

These were working explanations, not a root cause. Several administrators' blogs report that Microsoft promised a preliminary post-incident review within two business days and a final one within five; we could not confirm that against Microsoft's own pages.

**Update, 31 December 2026:** Microsoft's preliminary report replaces these working explanations. It does not mention a network configuration change or an Azure virtual-network change. The change it reverted was in Windows code. On timing, the report is dated 15 November 2026 and says a final report "will be provided within five (5) business days from full event resolution". It dates the full list of repair items 20 November 2026.

## What Microsoft's report says

*Added 31 December 2026, extended 1 January 2027.* Microsoft publishes post-incident reports in the Microsoft 365 admin centre, which needs a sign-in. We read the preliminary report for EX1550543/MO1550821 as the French outlet Next republished it. The document carries Microsoft's title, report date and copyright. We have not seen the final report that was due by 20 November.

Microsoft names three factors that together took down "the networking gateway that fronts many Microsoft 365 services":

1. **A latent Windows defect.** Lock contention inside an internal Windows process exhausted CPU and memory under some load conditions. The defect came from "a fix that was prepared specifically for Microsoft 365 networking gateway servers", and Microsoft says neither the defect nor the fix applies to wider Windows deployments. The change began deploying in July and ran worldwide for more than three months without impact. Microsoft says its load tests missed it because of the traffic mix and hardware used in its labs: the tests tended to run on weaker hardware with fewer cores, and the contention is worse on newer machines with more cores.
2. **Extra load from a routine failover.** At 1:07 am UTC on 12 November, about fifteen hours before the outage, Teams failed over from the alternative gateway to the primary gateway that also serves Exchange Online. Microsoft calls this kind of failover "part of normal operations".
3. **Reduced capacity.** At the same time, "nearly 14% of server capacity for the networking gateway was out of service due to an unrelated issue from the previous day." Microsoft says this alone had no impact, because the service had capacity headroom.

The self-healing made it worse. Traffic management moved users off failing servers onto healthy ones, which loaded those servers into the same failure. In less than two hours the defect spread across the fleet: "At its lowest, more than 80% of servers were unresponsive." Because of "a separate issue", which the preliminary report does not explain, the bulkheads between the gateway's partitions did not stop the cascade, so it spread globally. Teams, OneDrive, SharePoint and Office apps could fail out of the faulty gateway, so they were partly restored sooner; Microsoft says Teams chats and meetings worked for most of the outage. Exchange Online could not fail out, for scale reasons.

Recovery was slow. Servers that came back were overwhelmed again by waiting traffic, and Microsoft's automated recovery was not designed for a fleet this broadly unresponsive. And because the defect had shipped months earlier, "our normal rollback, flighting, and feature flags were unable to quickly revert the change." Engineers built an update that returned the code path to the previous good state, first applied it to a portion of the capacity at 7:20 am UTC on 13 November, and then applied it to groups of servers at a time.

On scope, the report lists "Microsoft 365 services, including Exchange, Copilot, Teams, SharePoint, OneDrive, Defender, Purview, Fabric, Intune, Planner, Power Apps, To Do, Power BI, and Universal Print." It calls the impact outside Exchange Online secondary: elements of Copilot, Teams, SharePoint, OneDrive, Defender and Purview "that interact with Exchange Online", while most of these services "largely remained online and accessible".

For builders, the report sharpens two points from the section below. Automatic failover and traffic redirection were what spread the failure, so an agent platform with automatic retries and rerouting needs limits on how much load it moves at once. And a change that has been safe for months can still be the cause, so keep a way to revert old changes, not only the latest deployment.

## What it did to the AI tools

- **Microsoft 365 Copilot** was listed as affected. As BleepingComputer put it, Copilot and other assistants could not reach inboxes because the Exchange services underneath them were down: the assistant answered, but had nothing to work with.
- **ChatGPT**: OpenAI opened an incident on 12 November, "Elevated errors affecting the Microsoft 365 connector", with Connectors and Apps marked degraded.
- **Claude**: Anthropic's status page carried an incident with the same title, saying an issue with an upstream provider was affecting the Microsoft 365 connector. Claude for Outlook was affected too: mail and calendar actions could fail and some users could not open the add-in. Anthropic pointed users to Microsoft's status page. The Claude API and Claude Code were reported operational.
- **A separate Claude login problem on 13 November** was widely reported, with users logged out of Claude Code and OAuth errors at sign-in. Anthropic did not tie it to Microsoft's outage, and we treat it as a separate incident.

**Update, 1 January 2027:** We have now read both status pages directly; the items above relied on press quotes. OpenAI's incident was posted at 6:29 pm UTC on 12 November ("new connections may be broken and tools are not working as expected"), marked one ChatGPT component as degraded (the page now names it Plugins) and was resolved at 12:18 am UTC on 14 November. Anthropic's incident was opened at 5:52 pm UTC on 12 November and lists claude.ai and Claude Cowork as affected, not the Claude API or Claude Code. Its closing update says mail, calendar and search tools in the connector, and Claude for Outlook, "returned errors for many requests" from 4:03 pm UTC on 12 November to 4:40 pm UTC on 13 November "because of a Microsoft 365 service incident". Anthropic's 13 November sign-in incident ("an issue with users authenticating to Claude.ai and Claude Code") was posted at 9:58 am UTC and resolved at 11:58 am UTC. A second incident that day, with elevated errors on claude.ai, the Claude API and Claude Code, was posted at 1:09 pm UTC and resolved at 3:38 pm UTC. Anthropic gives no impact window for either 13 November incident, and neither names Microsoft.

**Correction, 1 January 2027:** The caption at the top of this entry said the AI assistants "stayed up", and the next section said the models behind Copilot, ChatGPT and Claude "were all fine". The Claude API had elevated errors in the second 13 November incident, so we reworded both: the models were not what failed in this outage.

## Why it matters for builders

**Your agent is only as available as its least available connector.** This was not a model outage. The models behind Copilot, ChatGPT and Claude were not what failed. What failed was the system of record they read from and write to. As assistants move from answering questions to doing work inside email, calendars and documents, an outage in that layer turns a working agent into one that fails every task. In the [September outages](/news/openai-anthropic-google-outages-sept-2026/) the models went down; this time the data did.

**Design for a dead connector.** Concretely:

- **Fail visibly.** An agent that cannot reach a mailbox should say so, not hallucinate an empty inbox or retry a send until it double-sends when service returns. Make tool errors explicit in your [MCP](/tools/mcp-protocol/) servers and connectors and teach the agent to stop.
- **Make writes idempotent.** Delayed mail was delivered as Exchange recovered. Any agent action queued during an outage, a reply, an invite, a file write, should carry an idempotency key so recovery does not run it twice.
- **Check the dependency, not just the model.** Health checks and status alerts for an AI feature should cover the services it acts on: Microsoft 365 Status, Google Workspace status, your CRM. Model-provider status pages would have shown this as a connector incident at best.
- **Do not count on failover.** [Multi-provider failover](/patterns/multi-provider-llm-failover/) protects you from a model outage. It did nothing here, because every provider's connector hit the same Exchange backend. If the mailbox is the single point of failure, the fallback is a human process, not another model.

**Concentration, again.** The same week brought a leadership crisis at [NVIDIA](/news/nvidia-ceo-jensen-huang-resigns/). Different layer, same lesson: a great deal of AI work now rests on a small number of vendors, and resilience planning has to name them.

## Sources

Primary source (added 31 December 2026):

- Microsoft, "Preliminary Post Incident Report for Microsoft 365", incidents EX1550543/MO1550821 (report date 15 November 2026). Microsoft's document as republished by Next, fetched 31 December 2026 and again 1 January 2027: https://next.ink/wp-content/uploads/2026/11/PostIncidentReport.pdf

Status pages (added 1 January 2027, fetched that day):

- OpenAI status, "Elevated errors affecting the Microsoft 365 connector" (12 to 14 November 2026): https://status.openai.com/incidents/01M78GAT3AK9P9W8Z230KHFVE8
- Anthropic, Claude status, "Elevated errors affecting the Microsoft 365 connector" (12 to 13 November 2026): https://status.claude.com/incidents/sqn3fg1l96dl
- Anthropic, Claude status, "Elevated errors on claude.ai, Claude Code, and platform.claude.com" (the sign-in incident, 13 November 2026): https://status.claude.com/incidents/nn11wk485zfn
- Anthropic, Claude status, "Elevated errors on claude.ai, the Claude API, and Claude Code" (13 November 2026): https://status.claude.com/incidents/34wq7gxnxvvm

Reporting (when this entry was written we could not reach Microsoft 365 Status, the OpenAI status page or the Anthropic status page directly from our research environment, so the status-page wording in the first version came from the outlets below):

- BleepingComputer, "Massive Microsoft 365 outage disrupts Outlook, Teams, Copilot worldwide" (12 November 2026): https://www.bleepingcomputer.com/news/microsoft/massive-microsoft-365-outage-disrupts-outlook-teams-copilot-worldwide/
- Al Jazeera, "Microsoft hit by global outages: What happened and why?" (13 November 2026): https://www.aljazeera.com/news/2026/11/13/microsoft-hit-by-global-outages-what-happened-and-why
- CNN, Microsoft outage live updates (12 to 13 November 2026): https://www.cnn.com/2026/11/12/business/live-news/microsoft-global-outage-intl-hnk
- ABC News, "Microsoft Outlook outage updates: 'Progress toward recovery' as email disruption now on 2nd day" (13 November 2026): https://abcnews.com/US/outlook-down-microsoft-outage-reported-mail/story?id=138088203
- The Hill, "Microsoft 'seeing encouraging recovery progress' in global Outlook, Teams outage" (13 November 2026): https://thehill.com/policy/technology/6218199-microsoft-outage-recovery-process/
- XDA Developers, on the reported Azure VNET link and partial recovery: https://www.xda-developers.com/microsoft-massive-outage-easing-up-outlook-teams-onedrive-other-services-remain-disrupted/
- Cybersecurity News, on MO1550821 and the affected services: https://cybersecuritynews.com/massive-microsoft-365-outage/
- Azure Blog UK, timeline, the reverted configuration change and the reported post-incident review schedule (third-party): https://azureblog.co.uk/posts/microsoft-365-outage-12-november-2026/
- Microsoft 365 Status on X, recovery update (13 November 2026): https://x.com/MSFT365Status/status/2121234739562450970
- The Next Web, on the outage passing 12 hours and its effect on AI services: https://thenextweb.com/news/microsoft-outage-outlook-teams-12-hours-global
- Indian Startup News, on the ChatGPT and Claude connectors: https://indianstartupnews.com/news/microsofts-massive-outage-enters-day-two-takes-chatgpt-and-claude-connectors-down-with-it-12806735
- Men's Journal, on the separate Claude login problem (13 November 2026): https://www.mensjournal.com/news/claude-suffers-major-outage-as-microsoft-struggles-to-restore-outlook

## Further reading

- [ChatGPT, Claude and Gemini go down the same morning](/news/openai-anthropic-google-outages-sept-2026/): September's model-layer outages, for contrast.
- [AI platform outages and reliability in 2026](/news/ai-platform-outages-reliability-2026/): the year's pattern.
- [Outage reports, November to December 2026](/news/ai-platform-outages-november-december-2026/): a summary of this incident's report next to the December Azure Storage and Azure DNS reports, and the Claude incidents to the end of December.
- [Multi-provider LLM failover](/patterns/multi-provider-llm-failover/): what it protects against, and what it does not.
- [Incident management for AI systems](/guides/incident-management-ai/): running an incident when the failing part is not yours.
