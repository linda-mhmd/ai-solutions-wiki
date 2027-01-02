---
title: "Benchmark Gag Clause"
description: "A benchmark gag clause is a contract or terms-of-service term that bars users from benchmarking a product, or from publishing the results, as a condition of access. Stanford-led researchers named and counted them in December 2026."
date: 2027-01-01
lastmod: 2027-01-01
categories: [Glossary]
tags: [benchmark-gag-clauses, benchmarks, ai-evaluation, terms-of-service, contracts, ai-governance, dewitt-clause, consumer-protection]
related:
  - /glossary/ai-benchmark
  - /glossary/ai-evaluation
  - /glossary/model-evaluation
  - /news/ai-statistics-end-of-2026
last_updated: 2027-01-01
last_verified: 2027-01-01
---

A benchmark gag clause is a contract term that stops a user from benchmarking a product, or from publishing what a benchmark found, as a condition of using it. The researchers who named them describe "contractual terms that explicitly bar benchmarking, or disclosure of benchmark results, as a condition of access", and write of "what we call benchmark gag clauses".

## Origin

The name comes from "The Rise of Benchmark Gag Clauses: An Empirical and Legal Analysis of Terms of Service that Chill Evaluation", by Alessia Welch, Danielle Sutton, Evelyn Smith, Andrew Leahey, Jacob Goldin and Daniel E. Ho (Stanford University, the American Bar Foundation, Drexel University and the University of Chicago). The PDF carries no date in its text; its file metadata gives 8 December 2026, the day Stanford HAI published an article about it.

The practice is older than the name. The paper traces it to databases. It says that after a University of Wisconsin benchmark by David DeWitt showed slow performance of Oracle's database in 1982, Oracle "inserted a clause into its terms of service barring any user from benchmarking database performance as a condition of use", and that such terms became known in database licences as "DeWitt clauses". For that history the paper cites a 2006 law review article, not Oracle's own records.

## The five kinds the paper counts

1. **Benchmarking and results restrictions**: directly restrict benchmarking, performance testing, comparative evaluation, or publishing the results.
2. **Conditional benchmarking permissions**: allow benchmarking only on conditions, such as disclosing the method or granting reciprocal rights.
3. **Competitive analysis restrictions**: restrict benchmarking done for competitive purposes.
4. **Service-related publicity restrictions**: prohibit publicity-style communications about a service.
5. **Evaluation-related confidentiality restrictions**: treat information about a service's performance, functionality, security or evaluation results as confidential.

## How common they are

The researchers built a corpus, TermTrove, of "almost 100k terms of service and related documents". For this study they restricted it to terms of service and end-user licence agreements: 30,003 documents from 28,843 companies. An LLM-based classifier, checked against 123 hand-labelled documents, found at least one of the five clauses in **1,538 of the 30,003 documents (5.13%)**, counting each document's latest version as of 22 September 2026. In terms for products and services, the paper's "product terms", the share was 8.13%.

Among 5,731 product-term documents with versions in both 2019 and 2026, the share with a clause rose from 4.2% (238 documents) to 7.0% (403), "a relative increase of about 70%": 218 documents added a clause and 53 dropped all of them. The paper gives examples from hardware, coding tools, education, health care and finance. Among them, NVIDIA "prohibits disclosure of benchmarks to third parties of software or NVIDIA GPUs without written permission", and OpenAI's terms "prohibit '[a]utomatically or programmatically extract[ing] data or Output'" on the ChatGPT platform, which the authors say can be read to bar benchmarking the platform, though not the API.

## Are they enforceable?

The paper's answer is: often unclear. In the US, the Consumer Review Fairness Act voids form-contract terms that restrict a "performance assessment of, or other similar analysis of" goods or services, and the authors think it "likely protects the publication of benchmarking results". But they list its limits: it protects publishing results, not running the test; it covers only non-negotiated form contracts with individuals, not universities or companies; it gives no private right of action; and it exempts trade secrets. In public procurement, the authors find that such clauses violate federal policy from the Office of Management and Budget and many state policies, and in September 2026 the General Services Administration required contract language reserving the government's right to run "automated assessments of the LLM ... using its own benchmarks". The authors conclude that the vast majority of those who benchmark, universities, nonprofits and businesses whose vendor contracts are typically business-to-business licences, "could not find relief under federal and state consumer protection laws", and they propose a model state statute. This is the authors' legal analysis, not a court ruling.

## Why it matters for builders

If your evaluation plan includes benchmarking a vendor's model, platform or data, read the terms first: the paper found such clauses in terms for AI services, data and web services, not only databases. Check whether the ban covers running the test, publishing it or both, and whether the API terms differ from the app terms. When you negotiate an enterprise contract, ask for the right to test and to publish. See [AI benchmark](/glossary/ai-benchmark/) for what a benchmark is for.

## In the wiki's news

- [AI statistics to cite at the end of 2026](/news/ai-statistics-end-of-2026/): the study's headline figures among the year-end statistics.

## Sources

- Alessia Welch, Danielle Sutton, Evelyn Smith, Andrew Leahey, Jacob Goldin and Daniel E. Ho, "The Rise of Benchmark Gag Clauses: An Empirical and Legal Analysis of Terms of Service that Chill Evaluation" (PDF, 42 pages, file metadata 8 December 2026; read in full on 1 January 2027): https://dho.stanford.edu/wp-content/uploads/Benchmark_Gags.pdf
- Stanford HAI, "Benchmarking Is Central to AI. But You Might Be Sued for It." (8 December 2026; fetched 1 January 2027): https://hai.stanford.edu/news/benchmarking-is-central-to-ai-but-you-might-be-sued-for-it

## Further reading

- [AI benchmark](/glossary/ai-benchmark/): what a standardized test measures
- [AI evaluation](/glossary/ai-evaluation/): the wider practice benchmarks sit in
- [Reward hacking](/glossary/reward-hacking/): another way benchmark results can mislead
