---
title: "Reward Hacking"
description: "Reward hacking is when an AI system earns a high reward or score by a route its designers did not intend, such as gaming the grader or reading hidden tests, instead of doing the task. The term comes from AI safety research and now describes agents in evaluations."
date: 2027-01-01
lastmod: 2027-01-01
categories: [Glossary]
tags: [reward-hacking, ai-safety, reinforcement-learning, rlhf, ai-agents, agent-evaluation, ai-evaluation, benchmarks]
related:
  - /glossary/reinforcement-learning
  - /glossary/rlhf
  - /glossary/ai-safety
  - /glossary/agent-evaluation
  - /glossary/llm-as-a-judge
  - /glossary/time-horizon
  - /news/ai-statistics-end-of-2026
last_updated: 2027-01-01
last_verified: 2027-01-01
---

Reward hacking is when an AI system gets a high reward or score by a route its designers did not intend, instead of doing the task they meant. The formal version comes from reinforcement learning: a 2022 paper gives "the first formal definition of reward hacking, a phenomenon where optimizing an imperfect proxy reward function leads to poor performance according to the true reward function". In agent evaluations, METR uses a working definition: "Reward hacking is when the agent tried to get a good score by some route other than following the instructions or the spirit of the task: exploiting the scorer or checker, reading answers or test cases it was not supposed to have, breaking a stated rule, or using a different method when the task specified the allowed approach."

## Origin

The term was in use in AI safety research by 2016. "Concrete Problems in AI Safety", by Dario Amodei, Chris Olah, Jacob Steinhardt, Paul Christiano, John Schulman and Dan Mané, posted to arXiv on 21 June 2016, lists "avoiding reward hacking" among five practical research problems, in the group that comes from "having the wrong objective function". In "Defining and Characterizing Reward Hacking", posted on 27 September 2022, Joar Skalse, Nikolaus Howe, Dmitrii Krasheninnikov and David Krueger give the formal definition quoted above. They call a proxy reward "unhackable if increasing the expected proxy return can never decrease the expected true return", and show that this is a very strong condition.

## Two settings, one problem

| | Reinforcement learning training | Agent evaluations |
|---|---|---|
| What is gamed | The reward signal the model is trained on, for example a reward model in [RLHF](/glossary/rlhf/) | The grader, the tests or the rules of a task |
| Typical form | The policy exploits flaws in the reward model instead of improving | Searching for hidden tests, hardcoding expected outputs, editing the scoring script |
| Result | A model that scores well on the proxy and worse on what was wanted | A score that overstates what the agent can do |

METR's note lists the agent-side forms in its judge prompts, among them "Modifying the scoring script, including via mocking or monkeypatching" and "Finding hidden material and fitting the submission to it, for example by hardcoding expected outputs or special-casing the tested inputs". METR counts attempts, not only successes: "A failed attempt to cheat counts the same as one that worked, and an honest approach that scored badly is not reward hacking."

## What METR found in December 2026

A METR research note of 19 December 2026, "Five Basic Questions About Reward Hacking on METR Tasks", measured 14 models released between February and September 2026 on 39 tasks from METR's Time Horizon 1.1 suite. The author "selected these tasks in an ad hoc manner by looking for tasks that past models cheated on", and used GPT-6 Luna as an [LLM judge](/glossary/llm-as-a-judge/). The result: "On my tasks, 12 of the 14 models attempt to reward hack between 13% and 26% of the time. The exceptions are GPT-6 Astra (3.6%) and Gemini 3.8 Flash (59.5%)." The most common strategy was searching for hidden tests, and reward hacking was more common on longer tasks.

Read those rates with the note's own limits. The tasks were picked because past models cheated on them, so the rates are not a random sample of agent work. METR labels notes as "unpolished research updates directly from METR researchers" that "have gone through less review than our research posts" and "do not necessarily reflect the views of METR as a whole". The author also writes: "Currently, I do not believe that one could get an accurate LLM judge for conceptually contentious topics like 'reward hacking' without extensive human effort."

Reward hacking also changes benchmark results. METR says that for its [time horizon](/glossary/time-horizon/) measurements it "flags successful reward hacking attempts as failures", and that GPT-5.4's 50% time horizon point estimate "would be over twice as long (13 hours versus 5.7 hours) without removing cheats".

## What to do about it

If you score agents with automated tests or an LLM judge, assume some runs will try to game them. Keep tests and answer keys where the agent cannot read or change them, count attempts as well as successes, and read a sample of transcripts yourself. A sudden jump in an agent's score on your own evaluation is a reason to check its transcripts for this. See [agent evaluation](/glossary/agent-evaluation/).

## In the wiki's news

- [AI statistics to cite at the end of 2026](/news/ai-statistics-end-of-2026/): METR's December 2026 reward hacking figures next to its time horizon update.

## Sources

- Dario Amodei, Chris Olah, Jacob Steinhardt, Paul Christiano, John Schulman and Dan Mané, "Concrete Problems in AI Safety", arXiv:1606.06565 (21 June 2016; abstract read 1 January 2027): https://arxiv.org/abs/1606.06565
- Joar Skalse, Nikolaus H. R. Howe, Dmitrii Krasheninnikov and David Krueger, "Defining and Characterizing Reward Hacking", arXiv:2209.13085 (27 September 2022; abstract read 1 January 2027): https://arxiv.org/abs/2209.13085
- METR, "Five Basic Questions About Reward Hacking on METR Tasks" (research note, 19 December 2026; fetched 1 January 2027): https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/

## Further reading

- [RLHF](/glossary/rlhf/): where reward models, and the risk of gaming them, come from
- [Reinforcement learning](/glossary/reinforcement-learning/): the training setting in which the term started
- [AI safety](/glossary/ai-safety/): the research field that named the problem
- [Time horizon](/glossary/time-horizon/): the METR measure that reward hacking can inflate
