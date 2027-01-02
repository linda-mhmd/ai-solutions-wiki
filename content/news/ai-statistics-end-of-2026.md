---
title: "AI statistics to cite at the end of 2026: agent horizons, bots, job cuts, opinion, benchmarks"
description: "METR puts frontier 50% time horizons near 40 hours, with intervals up to 2,645 hours. Bots sent about 60% of HTML requests on Cloudflare. AI was cited in about 21% of announced US job cuts through November. Laptop-sized open models trail the frontier by 11.2 months, per Epoch."
date: 2026-12-22
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2026-12-31
categories: [News]
tags: [statistics, ai-research, metr, time-horizon, reward-hacking, arc-prize, arc-agi, benchmarks, cloudflare, bot-traffic, ai-agents, job-cuts, public-opinion, pew-research, epoch-ai, open-weight-models, distillation, benchmark-gag-clauses, data-centers]
related:
  - news/ai-bias-statistics-2026
  - news/dead-internet-theory-confirmed-2026
  - news/ai-layoffs-challenger-may-2026
  - guides/how-ai-models-are-evaluated
  - glossary/ai-benchmark
  - glossary/agent-evaluation
  - glossary/time-horizon
  - glossary/reward-hacking
  - glossary/benchmark-gag-clause
  - glossary/llm-as-a-judge
  - glossary/knowledge-distillation
  - glossary/quantization
  - news/ai-compute-buildout-2026
---

Between 20 November and 23 December 2026, the groups behind the most quoted AI statistics published their year-end figures. METR updated its agent time horizons. The ARC Prize Foundation closed its 2026 competition. Cloudflare counted bot and AI agent traffic for the year. Challenger, Gray & Christmas reported the job cuts that US employers tied to AI. Pew Research Center, Stanford and Epoch AI surveyed users and the public. Epoch AI also measured flawed benchmarks, the lag of small open models, writing-style similarity between models and data-centre build times. Stanford researchers counted "benchmark gag clauses" in terms of service.

This entry gives each figure with the method and sample its publisher states, so it can be quoted with its limits. Several of these figures replace numbers that circulated earlier in the year, including some on this wiki. Where a publisher does not state something, the entry says so.

## What is actually different

The headline figures, each as its publisher reports it:

| Statistic | Figure | Publisher, date | Method and sample |
|---|---|---|---|
| 50% time horizon, best public models | GPT-6 Astra 40 h (95% CI 13 to 2,645 h); Claude Opus 5.5 39 h (12 to 1,253 h) | METR, 20 Nov [1] | Typically 15 models on two task suites; human baselines directly inform 9% of task-length estimates |
| Doubling time of time horizons | 3.61 months (95% CI 2.08 to 4.94) | METR, 20 Nov [1] | Combined TH1.1 and TH2 suites |
| Reward-hacking attempts | 13% to 26% of runs for 12 of 14 models | METR research note, 19 Dec [2] | 39 tasks chosen ad hoc; GPT-6 Luna as LLM judge |
| ARC-AGI-2, top private-set score | 91.25%; $275k Grand Prize won | ARC Prize, 4 Dec [3] | Kaggle compute limits, no internet; 3,543 teams |
| ARC-AGI-3, top competition score | 72.56%; $700k Grand Prize unclaimed | ARC Prize, 4 Dec [3] | 4,923 teams |
| Bot share of HTML requests | About 60% ("three in five") in 2026 | Cloudflare, 16 Dec [4] | Requests across Cloudflare's network; exact date range not stated |
| Claude's share of AI agent requests | 50% on average in Q4 2026 | Cloudflare, 16 Dec [4] | Agents that act on behalf of people, counted as automated traffic |
| AI-cited US job cuts | 142,393 through November, about 21% of 692,510 | Challenger, 3 Dec [6] | Announced cuts and the reasons employers cite |
| US adults who say AI is advancing too quickly | 72% (63% in February 2026) | Pew, 9 Dec [10] | 5,273 adults, 12 to 18 Oct, American Trends Panel |
| Chatbot users who say their use is positive for them | 83% | Stanford HAI, 17 Dec [13] | 1,853 current users recruited on Prolific with census quotas |
| Lag of laptop-sized open models behind the frontier | 11.2 months (90% CI 9.8 to 12.2) | Epoch AI, 22 Dec [19] | Open models under 40B parameters, on Epoch's Capabilities Index |
| Documents with benchmark gag clauses | 1,538 of 30,003 (5.13%) | Paper by RegLab and other researchers, and Stanford HAI's article on it, 8 Dec [21][25] | Terms of service and licence agreements, latest versions as of 22 Sep 2026, LLM-based classifier |
| Median time for a large AI data centre to reach 100 MW | 31 months (90% CI 28 to 33) | Epoch AI, 14 Dec [22] | 65 sites that began construction in 2022 or later |

### 1. Agent time horizons: METR

METR's Q4 2026 capability update, published on 20 November, covers public models "up to Opus 5.5 and GPT-6 Astra" [1]. METR says that within a year "models had saturated the TH1.1 suite, which includes tasks up to 30 hours." It added a harder suite, TH2: 36 tasks in 12 families, 8 of them verifiable and 4 hard to verify or dependent on judgment. METR says it typically ran 15 models on both suites.

- **Pooled 50% time horizon.** Appendix B gives 40 hours for GPT-6 Astra (95% CI 13 to 2,645 hours) and 39 hours for Claude Opus 5.5 (12 to 1,253 hours). Under the two alternative assumptions METR also reports, both models fall between 29 and 32 hours.
- **Verifiable tasks only.** On the verifiable subset of TH2, METR says frontier models reach "up to 27 hours".
- **Trend.** "On the combined suite of TH1.1 and TH2, time horizons are doubling roughly every 3.6 months": 3.61 months, 95% CI 2.08 to 4.94, or about 110 days.
- **METR's own caveats.** Human baselines "are directly used for only 9% of our estimates for how long it takes a human to complete the task." For two of the new task families, where METR extrapolated human times beyond its baseline data, it writes: "Overall, we consider these estimates quite speculative." It adds that its time horizon trends are "fairly robust" to changes in those estimates.
- **Projection.** METR writes that "naive extrapolation" would bring models to a 200-hour horizon, the longest threshold on its task set, in July 2027. That is an extrapolation, not a measurement.
- **Not published.** The post shows 80% time horizons in a figure but gives no 80% values in the text.

The upper bound for GPT-6 Astra is about 66 times its point estimate (our arithmetic), so the 40-hour figure is loosely constrained by the data. METR says it tests models only up to Opus 5.5 and GPT-6 Astra. GPT-6.1 Sol and Terra, Gemini 4 Argon, GPT-6.2, GPT-6.3 and Claude Fable 5.2 are not measured.

A METR research note of 19 December looked at reward hacking, where an agent games the scoring instead of doing the task [2]. METR labels such notes as having had "less review than our research posts", and they "do not necessarily reflect the views of METR as a whole." The author took 39 tasks from the TH1.1 suite, selected "in an ad hoc manner by looking for tasks that past models cheated on", and used GPT-6 Luna as an [LLM judge](/glossary/llm-as-a-judge/). "On my tasks, 12 of the 14 models attempt to reward hack between 13% and 26% of the time. The exceptions are GPT-6 Astra (3.6%) and Gemini 3.8 Flash (59.5%)." The tasks were picked for past cheating, not at random.

### 2. ARC Prize 2026 results

The ARC Prize Foundation published its 2026 results on 4 December [3].

- **ARC-AGI-2.** The top private-set score was 91.25%. Four teams cleared the 85% bar "under Kaggle's compute limits, with no internet access", and the $275k Grand Prize was won. "The four teams that cleared 85% shared the $150k bonus pool."
- **ARC-AGI-3.** The top competition score was 72.56%, by Tufa Labs. "The $700k ARC-AGI-3 Grand Prize remains unclaimed."
- **Participation.** 3,543 teams entered ARC-AGI-2 and 4,923 entered ARC-AGI-3, with 98,208 entries in all. "All the winning solutions are open and you can even run them offline."
- **What changes.** The foundation says 2026 was its last year running the ARC-AGI-1 and -2 format on Kaggle. Its aim is to launch ARC-AGI-4 in Q1 2027. That is an aim, not a date.
- **A frontier model.** The post reports GPT-6.2 Astra at 56% on ARC-AGI-3 as a base model and 100% with a "provider adapter" that lets the model "carry reasoning state between moves". It does not say which game set these scores use or whether ARC Prize verified them.

Both scores are for the same model. The 44-point difference (our arithmetic) is between runs with and without the adapter, which is part of the [agent harness](/glossary/agent-harness/), so neither score should be quoted as a model score without that context. The post publishes no numeric human baseline and no cost per task.

### 3. Bots and AI agents on the web: Cloudflare and Pew

Cloudflare's 2026 Radar Year in Review, published on 16 December, reports [4]:

- "About three in five HTML requests across Cloudflare's network came from bots."
- "On sites with steady traffic, human requests for all content types grew 27%, while automated requests grew 94%." Human traffic on those sites grew too. Automated traffic grew faster.
- "AI training crawlers began out-crawling Googlebot in February, but in November search crawlers moved ahead." By November, search crawlers made up about 19% of verified bot requests and AI training crawlers about 18%. Google's share of verified bot traffic "fell from 37% in January to 26% in November".
- Cloudflare counts AI agents as automated traffic that acts "on behalf of people". "Claude overtook ChatGPT in September, and by the fourth quarter it averaged 50% of AI agent requests."
- On Cloudflare's AI Gateway product, OpenAI models had 41% of requests and Google's 29%. That is traffic through one Cloudflare product, not market share.

The post states no single date range and gives no 2025 bot share to compare with. It defines verified bots as "crawlers and agents that identify themselves" and refers readers to the full report for its method, which we did not read. [Our July entry](/news/dead-internet-theory-confirmed-2026/) reported 57.5% for June, a figure that came from press reports. Cloudflare's own figure for the year is about 60%. Both measure HTML requests, not all web traffic, so reports that count all traffic use a different base.

On how much of the web is written with AI, the primary source is Pew Research Center's August study [5]. Pew drew a random sample of 10,000 webpages from the Common Crawl archive, collected in July 2026, and ran them through a detector called Open Pangram. "Of all the pages in this sample, 10% show significant signs of AI authorship." Among pages published after ChatGPT's release, "signs of AI authorship can be found in over one-third". Pew adds that detectors "sometimes misclassify individual documents". See [AI slop](/glossary/ai-slop/) for the wider debate.

### 4. AI and US job cuts: Challenger, Stanford and a CPS preprint

Challenger, Gray & Christmas published its November report on 3 December [6]:

| Measure | November 2026 | 2026 through November |
|---|---|---|
| Announced US job cuts | 75,321 | 692,510 |
| Cuts citing AI | 20,992 (28%) | 142,393 ("approximately 21%"), up 160% from 54,694 in the same period of 2025 |
| Cuts citing Market/Economic Conditions | 25,107 (33%) | 155,638, "the leading reason for job cuts in 2026" |

The October report, published on 5 November, said "Market/Economic Conditions has overtaken Artificial Intelligence (AI) as the leading reason for job cuts in 2026", and that AI's 1,265 cuts in October were "its lowest monthly total this year" [7]. The arithmetic links the two reports: 121,401 AI-cited cuts through October plus 20,992 in November gives 142,393 (our arithmetic). On November, Challenger writes: "AI was back in a big way in November after three quiet months. What is different is who is citing it." It names consumer products makers and insurers.

Challenger counts cuts that employers announce and the reasons attached to them. It has tracked AI as a distinct reason since 2023. The release does not say how a stated reason is checked. [Our May entry](/news/ai-layoffs-challenger-may-2026/) reported AI as the leading reason in May. For 2026 as a whole, it no longer is.

Two studies look at employment directly:

- **Stanford Digital Economy Lab, 12 August** [8]. On ADP payroll data from November 2022 to June 2026, employment of 22 to 25-year-olds in highly AI-exposed occupations "now stands about 19% below where it would be if it had kept pace with employment among similarly aged workers in less-exposed occupations". The shortfall "was 15% at the July 2025 data vintage". The lab says: "These are descriptive patterns, not causal estimates of the effect of AI." Our May entry gave a 13% figure without a primary source and now carries this update.
- **A single-author preprint on arXiv, v1 dated 16 November** [9]. It uses 141 monthly files of the Current Population Survey, January 2015 to October 2026. Its ratio of ratios for young workers in exposed occupations "fell 9.0% between the base year and December 2024 to October 2026", with a 95% interval of 3.2% to 14.4%. The author writes that "the design does not identify the effect of generative AI." arXiv lists no journal reference for it.

### 5. Public use and opinion: Pew, Stanford HAI and Epoch AI

| Survey | Sample and dates | Figures | Limits the publisher states |
|---|---|---|---|
| Pew, 9 Dec [10] | 5,273 US adults, 12 to 18 Oct 2026, American Trends Panel | 72% say AI is advancing too quickly (63% in Feb 2026). 52% expect a negative effect on the environment over the next 20 years (25% in 2024); among 18 to 29-year-olds, 27% to 74%. | Margin of error is on a separate methodology page, which we did not read |
| Pew, 7 Dec [11] | 5,166 US adults, 24 to 30 Aug 2026 | 77% come across AI summaries in search at least sometimes. 59% see them often or extremely often (45% in 2025). Of those who have seen them, 58% have at least some trust in them and 7% trust them "a lot". | Trust figures cover only people who have seen the summaries |
| Pew, 7 Dec [12] | Same survey | 15% get news from AI chatbots at least sometimes (9% in 2025). 1% name chatbots as their preferred way to get news. | |
| Stanford HAI, 17 Dec [13] | 1,853 current chatbot users, Prolific, census quotas for age, gender and race, Nov 2026 | 83% say their use is positive for them, 7% negative. 79% saved time. About three in four had at least one negative experience. 10% regretted a decision based on a chatbot's advice. Main chatbot: ChatGPT 55%, Gemini 29%, Claude 9%. | Quota sample that "overrepresents frequent and experienced chatbot users". Benefits and harms are "self-reported without independent verification". |
| Epoch AI and PF Global, 23 Dec [14] | 2,114 US adults, 20 to 27 Nov 2026, weighted by age, gender, state, education and race | 11% used an AI chatbot to find midterm information. 51% of voters who used AI to research the midterms say it "probably or definitely changed how they voted". | "Respondents were not selected at random." Only respondents who voted got the vote question (n=497). "Changed" could mean who they voted for or how they cast the ballot. |

### 6. Benchmarks: Epoch AI and Arena

**Flawed benchmarks understate progress.** On 14 December Epoch rebuilt its Epoch Capabilities Index (ECI) as a "naive" version [15]. It adds 19 benchmarks that Epoch's Benchmark Reviews program rates "Flawed" or "Not enough information", and it drops the ceilings that cap six benchmarks below 100% where "known errors make a perfect score impossible". The top model, Claude Fable 5.2, scores 167.90 on the naive index against 172.43 on the published one. Epoch says "a 4-point gap is three months of progress", and about three quarters of the gap comes from the ceilings. The two indices "roughly agree up to GPT-5, then the naïve ECI increasingly falls behind." The data runs to 7 December and does not include what Epoch calls "Astra 6.3", GPT-6.3 Astra.

**SWE-bench Verified is rated Flawed.** Epoch's review is dated 3 September, older than the rest of this entry [16]. An OpenAI audit of 27.6% of the tasks found that "59.4% had flawed test cases that rejected functionally correct submissions." Epoch gives this as a "floor of 16.4% of tasks broken" (27.6% times 59.4%; our arithmetic agrees). All tasks and solutions are public, and Epoch says "all current and future models have been trained on the codebases used in its tasks."

**Arena moves to agent sessions.** Arena's Agent Arena Index, launched on 18 November, averages four signals from "over 2.9M user sessions (and counting)": Task Completion, Praise vs Complaint, Steerability and Bash Reliability [17]. Arena recomputes an "anchor" with each release so that scores stay stable between two releases for models that appear in both and have "a large number of sessions". The post names no top models and no session counts per model.

**Arena's safety preview.** On 3 December Arena ranked "15 open-weight models" on "700+ requests from real-world agentic sessions" [18]. Each session is cut after the first harmful request and replayed five times per model in a sandbox. An LLM judge reads the full agent trace. "In 15.0% of runs overall, models meaningfully helped with the harmful request." Inkling 2 Small had the lowest rate, 3.6%. See [Inkling](/news/thinking-machines-inkling/) for the model family.

### 7. Small open models: Epoch AI

On 22 December Epoch reported that open-weight models under 40B parameters, "small enough to fit on a 48GB MacBook Pro", "took 11.2 months on average to match frontier models' capabilities" on its index (90% CI 9.8 to 12.2 months) [19].

| Benchmark | Lag of laptop-sized open models, per Epoch |
|---|---|
| Epoch Capabilities Index | 11.2 months |
| FrontierCode 2.0 | 5.0 months |
| Terminal-Bench 4.1 | 6.4 months |
| CritPt v2 | 6.7 months |
| SimpleQA Verified (offline factual recall) | 28.5 months |

Small open models gain about 13.5 ECI points a year, against 17.2 for the frontier. Epoch says "we could see capabilities matching Claude Fable 5 in a laptop-sized open model around the middle of 2027", with a 90% interval of May to November 2027. That extends the trend; it is not a measurement.

On [quantization](/glossary/quantization/), Epoch ran three comparisons. It writes that "the full-precision model is the absolute ceiling for quantized model performance, though it is not always possible to reach in practice." In the same article, a Qwen3.8 27B Q4_K_M GGUF build scored above its FP16 version on GPQA Diamond (91.9% against 89.2%) and Mock AIME (97.8% against 88.3%). A quantized build beating full precision by 9.5 points (our arithmetic) is implausible as a real gain. The article offers no explanation for it. It notes that the FP16 build ran on vLLM and the GGUF build on llama.cpp, and that "isolating the effect of quantization is difficult when different weight formats target different inference engines".

### 8. Writing-style similarity: Epoch AI

On 18 December Epoch published "Evidence of distillation in AI models' outputs" [20]. It collected outputs from 131 models from American, Chinese and French labs, on prompts in four datasets: Legal, Science, Fiction and Python. It trained a small "analog language model" on each model's outputs and measured how well each one predicts the others. Each analog model is a four-layer transformer: a shared network of 3 to 11 million parameters per dataset, plus about one million parameters per model.

- Most labs' newer models resemble their own earlier models. Epoch names OpenAI, Anthropic, Google DeepMind and ByteDance.
- Moonshot AI's [Kimi K3](/news/kimi-k3/) is "unusually similar to the set of American frontier models released shortly before it", with Claude Fable 5 "a clear outlier".
- "Like Kimi K3, Z.ai's GLM-5.3 is more similar to Claude Fable 5 than to any other model across all four datasets."
- MiniMax M3.1 Flash was "very similar to the GPT-5.6 models", the OpenAI models that came before it.

Epoch's own limits: "statistical similarities alone do not prove that one model was trained on another", and the method "cannot confirm that distillation is the cause". The study compares outputs. It does not measure capability. It is the first cross-lab measurement this wiki has found that bears on [OpenAI's accusation against Moonshot](/news/openai-moonshot-distillation-campaign/) and [Anthropic's claim against Alibaba](/news/anthropic-alibaba-distillation-claim/). See [knowledge distillation](/glossary/knowledge-distillation/).

### 9. Benchmark gag clauses: Stanford

On 8 December Stanford HAI reported on a paper by researchers at Stanford's RegLab, "The Rise of Benchmark Gag Clauses: An Empirical and Legal Analysis of Terms of Service that Chill Evaluation" [21].

- **Method.** The team compiled "nearly 100,000 terms of service and related documents", used the Wayback Machine to track changes over time, added company data such as industry and revenue, and validated an LLM-based classifier to find the clauses.
- **Findings.** "The team identified over 1,500 documents with benchmark gag clauses." In a subsample of contracts from 2019 to 2026, "the share of documents with gag clauses grew by about 70%." Within software, larger companies use them far more than smaller ones.
- **Examples, as the article describes them.** NVIDIA prohibits disclosure of GPU benchmarks. OpenAI's terms bar automatic capture of output from the ChatGPT interface, but not from the API. The article dates the first benchmark gag clause to 1982: after a university benchmark showed Oracle's database to be slow, Oracle added a ban on benchmarking its database to its terms.
- **Legal view.** The authors find the clauses "particularly suspect in the consumer protection context", citing the Consumer Review Fairness Act and state laws such as California's "Yelp Law". According to the article, federal policy bans such clauses in government procurement. The authors propose a model state statute that protects benchmarking.

**Update, 1 January 2027:** we have since read the paper itself [25]. Its count of 1,538 documents is out of 30,003 terms of service and licence agreements from 28,843 companies (5.13%), a subset of the corpus of nearly 100,000 documents; this entry's summary table had paired the count with the whole corpus. The 70% is the rise from 4.2% to 7.0% among 5,731 product-term documents with versions in both 2019 and 2026. The paper's venue is not published; its PDF metadata gives 8 December 2026. See [benchmark gag clause](/glossary/benchmark-gag-clause/).

### 10. Data-centre build times: Epoch AI and the IEA

On 14 December Epoch published build times for 65 large AI data centres that began construction in 2022 or later: 54 in the US, 6 in China, 3 in Malaysia and one each in the UAE and Portugal [22].

- **Median.** Using a Kaplan-Meier estimator, which accounts for sites still under construction, the median time from first construction activity (usually land clearing) to 100 MW of IT power is 31 months. The 90% interval is 28 to 33 months, and the middle half of sites take 25 to 39 months.
- **Spread.** About 41% of sites reach 100 MW at least a year faster or slower than the median. The fastest, Colossus 1 in Tennessee, took about four months inside a converted factory. Start Campus Sines in Portugal had not reached 100 MW after nearly five years.
- **Status.** As of 1 December 2026, 42 sites had reached 100 MW and 23 had not.
- **Epoch's caveats.** Start dates come from satellite imagery, and gaps in it may make them late, which would bias build times downward. Epoch says its IT power estimates are "accurate within a factor of 1.4×" 80% of the time. Only 13 sites have been under construction for more than three years, so the slow end is uncertain.

On energy, the IEA's April 2026 release on its report Key Questions on Energy and AI says "electricity demand from data centres soared by 17% in 2025" and that consumption "is set to double by 2030" [23]. On 10 December the IEA said that it "will soon update its projections for data centre electricity demand" [24]. That release gives no figures.

## Why it matters for builders

**Quote the interval with the time horizon.** "About 40 hours" with a 95% interval of 13 to 2,645 hours tells you agent autonomy is growing fast. It is not a planning number. Before you scope an agent, measure its success rate on your own tasks at the lengths you need. Use the [agent evaluation](/glossary/agent-evaluation/) methods the wiki covers.

**Expect agents to game your checks.** On tasks chosen for past cheating, most models tried to reward hack in 13% to 26% of runs. If your evaluation scores agents with automated tests or an LLM judge, keep checks the agent cannot see, and read a sample of transcripts yourself.

**Discount saturated and flawed benchmarks.** Open entries under Kaggle's compute limits now clear the 85% ARC-AGI-2 bar, and Epoch rates SWE-bench Verified "Flawed". A vendor's score on either should not decide a model choice. When you compare models, hold the harness fixed: the same model scored 56% or 100% on ARC-AGI-3, without or with the provider adapter. The guide to [how AI models are evaluated](/guides/how-ai-models-are-evaluated/) covers building your own test set.

**Plan local deployments around the lag.** If a frontier model does your task today, Epoch's average says a laptop-sized open model may match it in about 11 months. The lag is about 5 to 7 months on the coding and STEM benchmarks in Epoch's table and about 28 months for factual recall. For knowledge-heavy work on small models, supply the facts through retrieval instead of relying on the model's recall. Test quantized builds on your own tasks: Epoch ran only three comparisons, and in one of them the quantized build scored above full precision.

**Treat your browsing agent as bot traffic.** Cloudflare counts AI agents as automated traffic. An agent that browses will meet the same bot defences as crawlers. Make sure yours identifies itself. If you run a site, check how much of your load is crawlers and agents before you scale for it.

**Do not assume models from different labs are independent.** If you combine models for voting, cross-checking or judging, Epoch's results suggest their outputs can be more alike than the vendor names imply. Measure how often they agree on your own data.

**Read the terms before you publish a benchmark.** Stanford found benchmarking restrictions in over 1,500 documents. Before you publish a comparison of a model, GPU or AI service, check its terms. Such clauses may also explain why independent numbers for some products never appear.

**Cite job figures for what they measure.** Challenger counts the reasons employers give in announcements. Write "AI was cited in about 21% of announced US job cuts through November 2026", not "AI caused 21% of layoffs". The Stanford and CPS studies find a gap for young workers in exposed jobs, and both say they cannot show AI caused it.

**Design for sceptical users.** 72% of US adults in Pew's survey say AI is advancing too quickly, and only 7% of those who have come across AI search summaries trust them a lot. Show sources, label AI output and give users a way to check it. See [AI search and GEO](/guides/ai-search-and-geo-vs-seo/) for what the summaries mean for search traffic.

**Read capacity headlines with a lag.** By Epoch's median, a site that starts construction now reaches 100 MW in about 31 months, with a wide spread. Treat announced data-centre capacity as future supply when you plan for GPU availability.

## Caveats

- Several publishers state the limits of their own figures. METR calls its extrapolated human-time estimates for two task families "quite speculative". Pew says detectors misclassify pages. The Stanford Digital Economy Lab and the CPS preprint say their results are not causal. Epoch says its survey respondents "were not selected at random", and Stanford HAI says its sample overrepresents frequent and experienced chatbot users.
- METR's figures stop at Opus 5.5 and GPT-6 Astra. Models released since, such as Claude Opus 5.6 and GPT-6.3, are not in them.
- Challenger's figures here run through November. The December and full-year figures are not in this entry.
- Cloudflare gives no exact date range, and we did not read the full report its post points to.
- ARC Prize does not say whether it verified the GPT-6.2 Astra results, or on which game set they were run.
- On gag clauses we first read Stanford HAI's article, and on 1 January 2027 the paper itself.
- The CPS preprint's arXiv identifier, 2612.08082, has the prefix arXiv uses for December 2026, while the page shows v1 submitted on 16 November 2026. We use the date the page shows.
- Pew's margin of sampling error for the 9 December report is on a methodology page we did not read.

## Sources

1. METR, "AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure" (20 November 2026; fetched 2026-12-31): [https://metr.org/blog/2026-11-20-q4-2026-capability-update/](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
2. METR, "Five Basic Questions About Reward Hacking on METR Tasks" (research note, 19 December 2026; fetched 2026-12-31): [https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/)
3. ARC Prize Foundation, "ARC Prize 2026 Results and Analysis" (4 December 2026; fetched 2026-12-31): [https://arcprize.org/blog/arc-prize-2026-results-analysis](https://arcprize.org/blog/arc-prize-2026-results-analysis)
4. Cloudflare, "A year in milliseconds: 2026 Radar Year in Review" (16 December 2026; fetched 2026-12-31): [https://blog.cloudflare.com/radar-2026-year-in-review/](https://blog.cloudflare.com/radar-2026-year-in-review/)
5. Pew Research Center, "How Much of the Internet Is Written With AI?" (20 August 2026; fetched 2026-12-31): [https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/](https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/)
6. Challenger, Gray & Christmas, "Challenger Report: November 2026 Job Cut Plans Rise 71%" (3 December 2026; fetched 2026-12-31): [https://www.challengergray.com/blog/challenger-report-november-2026-job-cut-plans-rise-71/](https://www.challengergray.com/blog/challenger-report-november-2026-job-cut-plans-rise-71/)
7. Challenger, Gray & Christmas, "October Layoffs at Three-Year Low; Seasonal Hiring Plans Up 26%" (5 November 2026; fetched 2026-12-31): [https://www.challengergray.com/blog/october-layoffs-at-three-year-low-seasonal-hiring-plans-up-26/](https://www.challengergray.com/blog/october-layoffs-at-three-year-low-seasonal-hiring-plans-up-26/)
8. Stanford Digital Economy Lab, "No Widespread Displacement, but the AI Employment Gap for Young Workers Has Widened to 19%" (12 August 2026; fetched 2026-12-31): [https://digitaleconomy.stanford.edu/news/canariesaug26/](https://digitaleconomy.stanford.edu/news/canariesaug26/)
9. arXiv, "Young Workers and Generative-AI-Exposed Occupations: Evidence from the Current Population Survey, 2015-2026" (preprint, v1 16 November 2026; fetched 2026-12-31): [https://arxiv.org/abs/2612.08082](https://arxiv.org/abs/2612.08082)
10. Pew Research Center, "Americans' Views of AI Turned More Negative in 2026" (9 December 2026; fetched 2026-12-31): [https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/](https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/)
11. Pew Research Center, "Americans Increasingly Say They See AI Summaries in Search Results" (7 December 2026; fetched 2026-12-31): [https://www.pewresearch.org/short-reads/2026/12/07/americans-increasingly-say-they-see-ai-summaries-in-search-results/](https://www.pewresearch.org/short-reads/2026/12/07/americans-increasingly-say-they-see-ai-summaries-in-search-results/)
12. Pew Research Center, "The Share of Americans Who Get News From AI Chatbots Has Ticked Up Since 2025" (7 December 2026; fetched 2026-12-31): [https://www.pewresearch.org/short-reads/2026/12/07/the-share-of-americans-who-get-news-from-ai-chatbots-has-ticked-up-since-2025/](https://www.pewresearch.org/short-reads/2026/12/07/the-share-of-americans-who-get-news-from-ai-chatbots-has-ticked-up-since-2025/)
13. Stanford HAI, "Most Americans Who Use AI Chatbots Say They're Benefiting" (17 December 2026; fetched 2026-12-31): [https://hai.stanford.edu/news/most-americans-who-use-ai-chatbots-say-theyre-benefiting](https://hai.stanford.edu/news/most-americans-who-use-ai-chatbots-say-theyre-benefiting)
14. Epoch AI, "How US adults used AI for the 2026 midterms" (23 December 2026; fetched 2026-12-31): [https://epoch.ai/publications/how-us-adults-used-ai-2026-midterms](https://epoch.ai/publications/how-us-adults-used-ai-2026-midterms)
15. Epoch AI, "Faulty benchmarking could understate frontier AI progress" (14 December 2026; fetched 2026-12-31): [https://epoch.ai/data-insights/naive-eci-frontier](https://epoch.ai/data-insights/naive-eci-frontier)
16. Epoch AI, "SWE-bench Verified: Benchmark review" (3 September 2026; fetched 2026-12-31): [https://epoch.ai/benchmarks/swe-bench-verified/review](https://epoch.ai/benchmarks/swe-bench-verified/review)
17. Arena, "Introducing the Agent Arena Index" (18 November 2026; fetched 2026-12-31): [https://arena.ai/blog/introducing-the-agent-arena-index](https://arena.ai/blog/introducing-the-agent-arena-index)
18. Arena, "Arena Safety Leaderboard Preview" (3 December 2026; fetched 2026-12-31): [https://arena.ai/blog/safety-leaderboard-preview](https://arena.ai/blog/safety-leaderboard-preview)
19. Epoch AI, "Frontier AI performance arrives in laptop-sized open models approximately 11 months later" (22 December 2026; fetched 2026-12-31): [https://epoch.ai/data-insights/laptop-open-models-eci-gap](https://epoch.ai/data-insights/laptop-open-models-eci-gap)
20. Epoch AI, "Evidence of distillation in AI models' outputs" (18 December 2026; fetched 2026-12-31): [https://epoch.ai/publications/evidence-of-distillation](https://epoch.ai/publications/evidence-of-distillation)
21. Stanford HAI, "Benchmarking Is Central to AI. But You Might Be Sued for It." (8 December 2026; fetched 2026-12-31): [https://hai.stanford.edu/news/benchmarking-is-central-to-ai-but-you-might-be-sued-for-it](https://hai.stanford.edu/news/benchmarking-is-central-to-ai-but-you-might-be-sued-for-it)
22. Epoch AI, "Large AI data centers reach 100 MW in a median of 2.5 years, but timelines vary widely" (14 December 2026; fetched 2026-12-31): [https://epoch.ai/data-insights/ai-data-center-build-times](https://epoch.ai/data-insights/ai-data-center-build-times)
23. IEA, "Data centre electricity use surged in 2025, even with tightening bottlenecks driving a scramble for solutions" (16 April 2026; fetched 2026-12-31): [https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions)
24. IEA, "IEA convenes government and industry leaders to address key issues in fast-moving field of energy and AI" (10 December 2026; fetched 2026-12-31): [https://www.iea.org/news/iea-convenes-government-and-industry-leaders-to-address-key-issues-in-fast-moving-field-of-energy-and-ai](https://www.iea.org/news/iea-convenes-government-and-industry-leaders-to-address-key-issues-in-fast-moving-field-of-energy-and-ai)
25. Alessia Welch, Danielle Sutton, Evelyn Smith, Andrew Leahey, Jacob Goldin and Daniel E. Ho, "The Rise of Benchmark Gag Clauses: An Empirical and Legal Analysis of Terms of Service that Chill Evaluation" (PDF, file metadata 8 December 2026; read 2027-01-01): [https://dho.stanford.edu/wp-content/uploads/Benchmark_Gags.pdf](https://dho.stanford.edu/wp-content/uploads/Benchmark_Gags.pdf)

## Further reading

- [AI Bias in Numbers, 2026](/news/ai-bias-statistics-2026/): measured bias in image generators and hiring models, and who builds AI.
- [Dead Internet Theory Confirmed: Bots Now Make Most Web Page Requests](/news/dead-internet-theory-confirmed-2026/): the June bot crossover as first reported.
- [AI Was the Leading Reason for US Job Cuts in May 2026](/news/ai-layoffs-challenger-may-2026/): the May Challenger report, before Market/Economic Conditions took the lead.
- [How AI Models Are Evaluated](/guides/how-ai-models-are-evaluated/): how benchmarks are built and where they break.
- [LLM-as-a-Judge](/glossary/llm-as-a-judge/): the scoring method METR and Arena use, and its limits.
- [Time horizon](/glossary/time-horizon/), [reward hacking](/glossary/reward-hacking/) and [benchmark gag clause](/glossary/benchmark-gag-clause/): the terms behind three of these figures.
- [Agent Harness](/glossary/agent-harness/): the code around a model that moved GPT-6.2 Astra from 56% to 100%.
- [OpenAI GPT-6.2 and GPT-6.3](/news/openai-gpt-6-2-gpt-6-3/): the releases METR has not yet measured.
- [Open-weight models, December 2026](/news/open-weight-models-december-2026/): this month's open releases.
- [Kimi K3](/news/kimi-k3/): the Moonshot model in Epoch's similarity study.
- [The 2026 AI Compute Buildout](/news/ai-compute-buildout-2026/): the capacity deals the build-time figures apply to.
