---
title: "Time Horizon (METR)"
description: "METR's time horizon measures how long a task an AI agent can complete, in the time a human expert needs for it. The 50% time horizon is the human task length at which an agent is predicted to succeed half the time."
date: 2027-01-01
lastmod: 2027-01-01
categories: [Glossary]
tags: [time-horizon, metr, ai-agents, agent-evaluation, benchmarks, ai-evaluation, ai-capabilities]
related:
  - /glossary/agent-evaluation
  - /glossary/ai-benchmark
  - /glossary/reward-hacking
  - /news/ai-statistics-end-of-2026
  - /news/ai-in-2026-the-year-in-review
last_updated: 2027-01-01
last_verified: 2027-01-01
---

The time horizon is METR's measure of how long a task an AI agent can complete, stated as the time a human expert needs for that task. METR introduced the "50%-task-completion time horizon" in March 2025 and defines it as "the time humans typically take to complete tasks that AI models can complete with 50% success rate". The same method gives an 80% time horizon: the task length at which the agent is predicted to succeed four times out of five.

## Origin

METR proposed the metric in "Measuring AI Ability to Complete Long Software Tasks", by Thomas Kwa, Ben West and co-authors, posted to arXiv on 18 March 2025 and to METR's blog on 19 March 2025. arXiv lists the paper as NeurIPS 2025. The paper reported a 50% time horizon of "around 50 minutes" for Claude 3.7 Sonnet and a frontier time horizon "doubling approximately every seven months since 2019, though the trend may have accelerated in 2024". A banner on METR's blog post now says some of its text and figures, the doubling time among them, are out of date.

## How it is measured

1. **Time the tasks.** METR gives each task a length: the time a human expert needs. For most tasks it contracts people to attempt them and takes "the geometric mean of their successful completion times". For tasks without a successful human baseline, it uses "an estimation procedure informed by public records, experts, and extrapolation".
2. **Run the agent.** Each model attempts the tasks, and METR records which it completes.
3. **Fit a curve.** For each model, METR fits a logistic curve of success probability against human task length, then finds "the task duration where the fitted curve intersects with 50% (or 80%) success probability".

## What it does not measure

METR's time horizons page (last updated 8 September 2026, and marked "no longer actively updated") lists the limits itself:

- It is "a measure of the difficulty of a task, rather than the time an AI spends to complete the task". Agents are "typically several times faster than humans on tasks they complete successfully".
- It is "closer to what a low-context person (such as a new hire or a remote internet contractor) can accomplish". An 8-hour horizon "does not mean that AIs can do 8 hours of work that a (high-context) human professional can do as part of their day-to-day job". METR says its human times "likely overestimate how long a human expert takes", because its baseliners have less context than professionals doing the same work.
- The tasks are mainly software engineering, machine learning and cybersecurity, so the figure does not describe all intellectual work.
- On that page, measurements "above 16 hrs are unreliable with our current task suite". METR's later update added a harder suite for that reason (below).

## The latest figures, November 2026

METR's Q4 2026 capability update (20 November 2026) says that within a year "models had saturated the TH1.1 suite, which includes tasks up to 30 hours", so it added a harder suite, TH2, of 36 tasks in 12 families. On the two suites pooled, the 50% time horizon is 40 hours for GPT-6 Astra (95% confidence interval 13 to 2,645 hours) and 39 hours for Claude Opus 5.5 (12 to 1,253 hours), doubling "roughly every 3.61 months (95% CI 2.08-4.94)". The update covers models "up to Opus 5.5 and GPT-6 Astra".

Three cautions come from METR itself. Human baselines "are directly used for only 9% of our estimates for how long it takes a human to complete the task"; the rest are estimated. For two TH2 task families, METR extrapolated human times beyond the baseline data and calls those estimates "quite speculative", while reporting that its time horizon trends are "fairly robust" to changes in them. And METR now writes that it "historically" used the time horizon to measure software-related agentic capability, and explains what has changed since.

## How to use the number

Quote the interval with the point estimate: 40 hours with an upper bound of 2,645 hours says the trend is steep, not that an agent can be left alone for a working week. The time horizon ranks models on METR's tasks. It does not tell you how an agent performs on yours: measure its success rate on your own tasks, at the lengths you need, with the [agent evaluation](/glossary/agent-evaluation/) methods the wiki covers. Longer tasks also give an agent more room to game its checks; see [reward hacking](/glossary/reward-hacking/).

## In the wiki's news

- [AI statistics to cite at the end of 2026](/news/ai-statistics-end-of-2026/): METR's November 2026 figures, with their intervals and limits.
- [AI in 2026: the year in review](/news/ai-in-2026-the-year-in-review/): the time horizon in the year's timeline.

## Sources

- METR, "Measuring AI Ability to Complete Long Software Tasks" (blog post, 19 March 2025; fetched 1 January 2027): https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/
- Thomas Kwa, Ben West, Joel Becker and co-authors, "Measuring AI Ability to Complete Long Software Tasks", arXiv:2503.14499 (18 March 2025; abstract read 1 January 2027): https://arxiv.org/abs/2503.14499
- METR, "Task-Completion Time Horizons of Frontier AI Models" (last updated 8 September 2026; fetched 1 January 2027): https://metr.org/time-horizons/
- METR, "AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure" (20 November 2026; fetched 1 January 2027): https://metr.org/blog/2026-11-20-q4-2026-capability-update/

## Further reading

- [Agent evaluation](/glossary/agent-evaluation/): how to test an agent on your own tasks
- [AI benchmark](/glossary/ai-benchmark/): what a standardized test can and cannot tell you
- [Reward hacking](/glossary/reward-hacking/): when an agent scores well without doing the task
