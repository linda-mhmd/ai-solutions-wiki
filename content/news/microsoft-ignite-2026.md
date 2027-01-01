---
title: "Microsoft Ignite 2026: MAI Code 2 joins GitHub Copilot, new MAI models and agent cost controls"
description: "At Ignite on 17 November 2026 Microsoft put MAI Code 2 and Code 2 Flash into GitHub Copilot, made the Decision-1.1 router GA in Foundry from $0.042 per million input tokens, and previewed MAI Realtime 1 at $0.01 a minute and Agent 365 spend limits."
date: 2026-11-17
lastmod: 2026-12-31
last_updated: 2026-12-31
last_verified: 2026-12-31
categories: [News]
tags: [microsoft, ignite, mai, github-copilot, foundry, agent-365, coding-models, model-release, pricing, agent-identity]
related:
  - news/microsoft-mai-models
  - tools/github-copilot
  - tools/microsoft-phi
  - news/microsoft-copilot-autopilot
  - news/microsoft-frontier-company
  - comparisons/llm-landscape-2026
  - patterns/model-tier-routing
---

Microsoft Ignite ran from 17 to 20 November 2026 in San Francisco and online. On the first day Microsoft AI announced what it calls "seven new world-class models". For builders the headline is MAI Code 2, Microsoft's own coding model, which went straight into the GitHub Copilot model picker together with MAI Code 2 Flash, which GitHub calls a lightweight model. Microsoft also made its Decision-1.1 routing model generally available in Microsoft Foundry and put new image, voice and security models into preview.

Around the models, Microsoft added spend policies and limits for agents in Agent 365, budgets in Foundry, and identity and runtime protection for local coding agents on Windows, starting with GitHub Copilot CLI and Claude Code. This entry follows the [MAI model family](/news/microsoft-mai-models/) from its earlier releases. Every benchmark and price ratio below is Microsoft's own, and none has been reproduced independently.

## What is actually different

### The models

| Model | What it is for | Where it is available | Price, as Microsoft or GitHub publishes it | Microsoft's own claim, not reproduced |
| --- | --- | --- | --- | --- |
| MAI Code 2 | Multi-file coding, debugging, refactoring | GitHub Copilot: Pro, Pro+, Max, Business, Enterprise. Foundry: "coming soon" | Microsoft's posts: no per-token price. GitHub's Copilot pricing page: $0.50 input, $0.025 cached input and $2.50 output per million tokens, promotional until 17 May 2027; from then $1.00, $0.05 and $5.00 | 98% of GPT-6.1 Sol's performance at 40% of the cost; 96% of Claude Opus 5.5's at 5% of the cost |
| MAI Code 2 Flash | Explanations, targeted edits, routine fixes | GitHub Copilot: Free, Student, Pro, Pro+, Max, Business, Enterprise. Foundry: limited-access preview | Microsoft's posts: no per-token price. GitHub's Copilot pricing page: $0.05 input, $0.005 cached input and $0.25 output per million tokens, promotional until 17 May 2027; from then $0.10, $0.01 and $0.50. Foundry post: "about 5 cents per task on promotional pricing" | Comparable to GPT-6 Luna at 65% and Claude Haiku 5.5 at 20% of the cost |
| Microsoft-Decision-1.1 | Model routing inside applications | Generally available in Foundry, also through OpenRouter and Vercel | From $0.042 per million input tokens on Global Standard, output tokens included | "50x faster and 79x cheaper than GPT-6.1 Sol"; used by 4,000 customers |
| MAI Image 2.7 and 2.7 Flash | Image generation and editing | Public preview in Foundry; also fal, Genspark, OpenRouter, Vercel and MAI Labs | About $35 (2.7) and about $10 (2.7 Flash) per 1,000 images | No. 1 on Artificial Analysis's AA-Image-Editing v2.1 leaderboard as of 16 November; No. 4 at text-to-image, on a leaderboard Microsoft does not name |
| MAI Realtime 1 | Speech to speech | MAI Labs, and a Foundry limited-access preview by registration | $0.01 per audio minute base; reasoning billed at $1 per million input and $5 per million output tokens. Not charged until public preview | Outperforms GPT Realtime 2.1 "on quality, speed, and price across public benchmarks" (Big Bench Audio, τ-Voice) |
| MAI Cyber 2 Flash | Security scanning in MDASH | Preview, only in Codename MDASH, per the Book of News; see the conflict below | Absolute price not published; "86% lower on output tokens than MAI Cyber 1.1 Flash" | Beats GPT-6 Astra on CyberGym-E2E "at less than 2% of the cost per task" |
| Dragon Copilot Transcribe | Clinical transcription | Live in Dragon Copilot | Not published | 10 million patient encounters a month; multilingual error rates halved |

How Microsoft measured MAI Code 2. It averages four benchmarks: DeepSWE 1.1, Terminal Bench 2.1, SWE-Atlas and FrontierCode v1.1. Three of them ran on MSBench, Microsoft's internal evaluation platform, "with the GitHub Copilot CLI without subagents". FrontierCode scores and costs come from Artificial Analysis. All models ran at maximum reasoning effort. Microsoft also reports that developers preferred MAI Code 2 over GPT-6 Sol 64% of the time in a blind comparison of frontend work, annotated by 258 people.

The cost ratios rest on a discount. A footnote in Microsoft's post says "MAI Code 2 cost is shown at its 50% promotional price", and a second footnote says the same of MAI-Code-2-Flash. Arithmetic on those footnotes, assuming cost per task scales with price: at full price MAI Code 2 would cost about 80% of GPT-6.1 Sol and about 10% of Opus 5.5 on the same runs, and MAI Code 2 Flash about 130% of GPT-6 Luna and about 40% of Haiku 5.5. Microsoft's posts give no end date for the promotion. GitHub's Copilot pricing page says its promotional rates run until 17 May 2027, and the full rates it lists from that date are exactly double (arithmetic), which matches the 50% in Microsoft's footnotes. A model that holds 96% of Opus 5.5's score at a twentieth of its cost, measured on the vendor's own harness, is a large claim and needs your own test before it shapes a budget.

GitHub's changelog of 17 November labels the Copilot launch a "Release" and does not use the words GA or preview. GitHub's Copilot pricing page lists both models with the release status GA. Microsoft's Book of News says both models are "generally available in GitHub". It calls the Foundry access for Code 2 Flash a "private preview", where the Foundry blog and Microsoft AI say "limited-access preview".

Microsoft's sources do not agree on MAI Cyber 2 Flash. Microsoft AI's Ignite post presents it as "giving existing MDASH customers a stronger model at a lower price". The Book of News is not consistent with itself. Its model list says MAI-Cyber-2-Flash is "available in preview only in Codename MDASH". Its MDASH section names MAI Cyber 1.1 Flash among the supported models and says MDASH "will use MAI-Cyber-2 once evaluation testing is complete".

### GitHub Copilot

- **Surfaces.** According to GitHub, both models can be picked in Visual Studio Code, Visual Studio, Copilot CLI, the Copilot cloud agent, the GitHub Copilot app, github.com, GitHub Mobile, JetBrains, Xcode and Eclipse.
- **Billing.** GitHub says the models use usage-based billing and points to its "Models and pricing for GitHub Copilot" page. The changelog entry gives no multiplier or rate. The pricing page lists per-token rates for both models (see the table above). Usage beyond a plan's allowance is billed in GitHub AI Credits at those rates, and GitHub says 1 AI credit equals $0.01. The changelog also says "Both models are available to eligible GitHub Copilot subscribers on annual plans". The pricing page says annual Pro and Pro+ subscribers still on request-based billing have different model multipliers.
- **Default on.** For Business and Enterprise, GitHub says new models are enabled automatically unless an administrator has turned off the global default or disabled the model.
- **Retirement.** GitHub announced on 17 November that the MAI-Code-1.1-Flash cloud model would leave all Copilot experiences on 18 December 2026. The same notice says the "MAI-Code-1.1-Flash local model will still be available": Windows users with an NVIDIA GPU and enough memory can install it from the GitHub Copilot app or Copilot CLI. GitHub's deprecation notice of 18 December lists MAI-Code-1.1-Flash with MAI Code 2 Flash as the suggested alternative.
- **Agent 365 audit stream.** GitHub Enterprise Cloud customers with Enterprise Managed Users can stream Copilot agent activity into Microsoft Agent 365. GitHub says this includes user sessions with "prompts, responses, and tool calls", from Copilot CLI, the IDEs and cloud agents.
- **Other hosts.** Microsoft AI says it will release both coding models "soon" on OpenRouter, Vercel, Hermes, OpenCode and Kilo. That is a plan, not a release.

### Foundry

- **Catalogue.** Microsoft's Foundry blog says the catalogue "now has more than 11,000 models".
- **Routing.** Besides Decision-1.1, the model router gains an Auto mode in preview: set `model="auto"` without deploying a router. Microsoft says it works in all 32 model router regions and that calls incur model usage charges plus the router fee.
- **Judges.** A Decision-1 judge, in public preview, returns probabilities for fixed answers. Microsoft reports a tested cost of about $0.12 per 1,000 evaluator calls, and notes this is Decision-1, not the Decision-1.1 model that went GA. See [LLM-as-a-judge](/glossary/llm-as-a-judge/).
- **Agent Service.** The Book of News lists Foundry Agent Service among Foundry capabilities that are already generally available. New at Ignite, per the Foundry blog: voice agents are GA, external-agent registration is GA, the Foundry Dev Pack and CLI are GA, and autonomous agents are in preview.
- **Training.** Programmed Training is in public preview, with LoRA training on Qwen3.8-27B, Qwen3.6-35B-A3B, gpt-oss-120b and Muse-Glimmer-30B, billed by tokens processed.
- **Partner models.** As of the 24 November post, Meta's Muse Wonder, Muse Spark 1.3 and Muse Ember were "coming soon to Foundry".
- **MAI Licensed Weights.** Microsoft AI describes taking "a frontier MAI model", customising it with your own data and running it "in your own Azure environment", delivered with [Microsoft Frontier Company](/news/microsoft-frontier-company/). The post names no models, no price and no release status.

### Cost controls

- **Agent 365 Cost Management, preview.** According to the Book of News, admins can see what drives spend and "set spending policies, limits and alerts". Forecasting, plain-language questions and optimisation recommendations are in the Frontier program, described as available "this month". No price is published. In a separate item on management insights for Microsoft agents, the Book of News says "An Agent 365 license is still required for customers to get enterprise-grade management, security and governance."
- **FinOps in Foundry, preview.** The Foundry blog says teams can attribute spend and set budgets, with limits a builder has to plan around. Cost controls "currently cover supported GPT and o-series model tokens, not tool charges", and they "aren't a guaranteed invoice cap". A budget block returns HTTP 429. Priced cost data typically arrives after 8 to 24 hours, and up to 72 hours for pay-as-you-go.

### Identity and runtime protection for coding agents

- **Entra Agent ID for discovered local agents, preview.** It will "automatically assign an Agent ID to discovered local agents, starting with GitHub Copilot CLI and Claude Code". Microsoft's stated aim is "to separate agent from human activity and help secure their access".
- **Defender agent-native runtime protection on Windows, generally available** for Claude Code, GitHub Copilot CLI, the GitHub Copilot app, Claude Desktop (Code), and the VS Code GitHub Copilot and Claude Code extensions.
- **Defender network-based runtime protection on Windows, generally available** for "Open Claw" (Microsoft's spelling), Ollama Desktop, ChatGPT Classic and ChatGPT Desktop (Chat).

### Also announced

- Microsoft says Azure Cobalt 200 virtual machines are generally available, with "up to 50% better CPU performance than Cobalt 100". Its two sources differ on reach: the newsroom post says 23 regions by year end, the Book of News says 24.
- Copilot Code, which Microsoft says "lets anyone build dashboards, trackers and apps in natural language", is in the Frontier program on Windows, web, iOS and Android. The Book of News says it "will be generally available in December".

## Why it matters for builders

1. **Check your Copilot model policy now.** On Business and Enterprise plans new models turn on by default, and MAI Code 2 Flash reaches Free and Student users too. If your organisation approves models one by one, the default has already put two new ones in front of your developers. Any policy, script or documentation that names the MAI-Code-1.1-Flash cloud model points at a retired model. The local version of that model is still offered on Windows machines with an NVIDIA GPU.
2. **Budget at full price, not the promotional price.** Microsoft's headline ratios are computed at half price. In GitHub Copilot the promotional rates end on 17 May 2027, and the rates GitHub lists from that date are twice the current ones. Run MAI Code 2 against your current Copilot model on your own repositories and count the cost per completed task at the post-May rates. Do not reuse the vendor percentages. The [Copilot](/tools/github-copilot/) and [coding agent](/comparisons/claude-code-vs-cursor-vs-codex/) pages cover what to compare.
3. **Price the router on its own terms.** Decision-1.1 is the one model here with a per-token price and a GA label in Foundry. The "79x cheaper than GPT-6.1 Sol" claim compares a routing model with a frontier model, which is not a like-for-like comparison. The useful question is whether it routes your traffic better and more cheaply than your current approach. See [model tier routing](/patterns/model-tier-routing/) and [LLM routing](/glossary/llm-routing/).
4. **Keep your own hard spend limits.** Foundry budgets cover only GPT and o-series tokens, not tool charges, and Microsoft says they are not an invoice cap. Cost data can lag by up to three days. Handle a 429 from a budget block as a budget event, not a transient rate limit, or a retry loop will hide it.
5. **Decide who reads the Copilot audit stream.** Streaming Copilot activity into Agent 365 includes prompts, responses and tool calls. That is useful for incident review, and it is also developer activity data that falls under your logging, privacy and employee monitoring rules.
6. **Expect your security team to see Claude Code and Copilot CLI.** With Defender runtime protection GA on Windows and Entra Agent IDs in preview, local coding agents become governed identities on managed machines. Agree with your security team which agent actions should be blocked and which only logged, before a policy change breaks a developer workflow.
7. **Voice is testable, not yet priceable.** MAI Realtime 1 is compatible with the OpenAI Realtime API, so a trial can reuse existing client code. Preview users are not billed, so a real cost comparison has to wait for public preview, and the $0.01 per minute excludes reasoning tokens.
8. **A fine-tuning path on Azure.** Programmed Training offers LoRA on open-weight models in public preview. That is one option for teams moving off [OpenAI's self-serve fine-tuning](/news/openai-fine-tuning-shutdown/).

## What is not known yet

- Foundry or API per-token prices for MAI Code 2 and MAI Code 2 Flash (GitHub publishes Copilot rates only), any per-token price for MAI Cyber 2 Flash, and context windows and documented API model IDs for all three: not published in the sources above. The Foundry blog writes the names as MAI-Code-2 and MAI-Code-2-Flash.
- Whether the 17 May 2027 end of promotional pricing that GitHub lists also applies outside GitHub Copilot, for example in Foundry: not published.
- Whether MAI Code 2 has reached Foundry, whether the Meta Muse models have arrived there, and whether the coding models are on OpenRouter, Vercel or the other named hosts: not confirmed in the sources read for this entry.
- Whether MAI Cyber 2 Flash is in use in MDASH today: Microsoft's sources disagree, and the Book of News contradicts itself.
- How MAI Realtime 1 relates to "Microsoft Realtime Flash 1 (preview, Voice Live Lite pricing)", the name the Foundry blog lists for voice agents: Microsoft does not say whether they are the same model.
- Whether Copilot Code reached general availability in December as planned: not confirmed.
- The price of Agent 365 Cost Management: not published.
- Microsoft AI's year in review of 30 December 2026 restates the coding, security and image claims and adds no new prices or availability. It adds one usage figure, its own and not independently confirmed: "MAI models help 3 million developers write software in GitHub Copilot".

## Sources

1. Microsoft AI, "Seven new world-class models at scalable price-performance" (17 November 2026): [https://microsoft.ai/news/microsoft-ignite-2026/](https://microsoft.ai/news/microsoft-ignite-2026/)
2. Microsoft AI, "MAI Code 2 and Code 2 Flash: Everyday coding at scalable prices" (17 November 2026): [https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/)
3. Microsoft AI, "MAI Image 2.7: Frontier quality at a fraction of the cost" (17 November 2026): [https://microsoft.ai/news/introducing-mai-image-2-7/](https://microsoft.ai/news/introducing-mai-image-2-7/)
4. Microsoft AI, "MAI Realtime 1: Leading voice AI at $0.01 per audio minute" (17 November 2026): [https://microsoft.ai/news/introducing-mai-realtime-1/](https://microsoft.ai/news/introducing-mai-realtime-1/)
5. Microsoft Foundry Blog, "What's new in Microsoft Foundry, Ignite 2026" (24 November 2026; fetched 2026-12-31): [https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/)
6. Microsoft, "Microsoft Ignite 2026 Book of News" (event 17 to 20 November 2026, no publication date on the page; fetched 2026-12-31): [https://news.microsoft.com/events/ignite/2026/book-of-news/](https://news.microsoft.com/events/ignite/2026/book-of-news/)
7. Microsoft Source, "Microsoft Ignite 2026: Empowering human ambition, intelligence and trust" (17 November 2026): [https://news.microsoft.com/source/2026/11/17/microsoft-ignite-2026-empowering-human-ambition-intelligence-and-trust](https://news.microsoft.com/source/2026/11/17/microsoft-ignite-2026-empowering-human-ambition-intelligence-and-trust)
8. GitHub Changelog, "MAI Code 2 and MAI Code 2 Flash in GitHub Copilot" (17 November 2026): [https://blog.github.com/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/](https://blog.github.com/changelog/2026-11-17-mai-code-2-and-mai-code-2-flash-in-github-copilot/)
9. GitHub Changelog, "Upcoming deprecation of MAI-Code-1.1-Flash in December" (17 November 2026): [https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/](https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/)
10. GitHub Changelog, "GitHub Copilot models deprecated on December 18, 2026" (18 December 2026): [https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)
11. GitHub Changelog, "Monitor GitHub Copilot activity through Microsoft Agent 365" (17 November 2026): [https://blog.github.com/changelog/2026-11-17-monitor-github-copilot-activity-through-microsoft-agent-365/](https://blog.github.com/changelog/2026-11-17-monitor-github-copilot-activity-through-microsoft-agent-365/)
12. Microsoft AI, "Frontier intelligence, without the frontier price tag" (30 December 2026): [https://microsoft.ai/news/mai-2026-year-in-review/](https://microsoft.ai/news/mai-2026-year-in-review/)
13. GitHub Docs, "Models and pricing for GitHub Copilot" (no publication date on the page; fetched 2026-12-31): [https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

## Further reading

- [Microsoft builds its own MAI models](/news/microsoft-mai-models/): the MAI family from April to October 2026.
- [GitHub Copilot](/tools/github-copilot/): plans, model picker and policies.
- [Microsoft Phi](/tools/microsoft-phi/): Microsoft's small open-weight models next to MAI.
- [Copilot Home, Code and Autopilot](/news/microsoft-copilot-autopilot/): the September rebuild that Copilot Code comes from.
- [Microsoft Frontier Company](/news/microsoft-frontier-company/): the unit that delivers MAI Licensed Weights.
- [GPT-6.1 Sol](/news/openai-gpt-6-1-sol/) and [Claude Opus 5.5](/news/claude-opus-5-5/): the models Microsoft benchmarks MAI Code 2 against.
- [Model tier routing](/patterns/model-tier-routing/): where a router such as Decision-1.1 fits.
- [Model retirements, December 2026](/news/model-retirements-december-2026/): other shutdown dates this month.
- [AWS re:Invent 2026](/news/aws-reinvent-2026/): the other big cloud event of the season.
- [AI agent security, November and December 2026](/news/ai-agent-security-roundup-november-december-2026/): the threats that agent identity and runtime protection answer.
