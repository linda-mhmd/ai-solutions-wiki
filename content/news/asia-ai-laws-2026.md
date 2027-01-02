---
title: "Beyond the EU: South Korea and Japan's AI Laws Take Effect"
description: "In 2026 the EU is no longer the only jurisdiction with a comprehensive AI law. South Korea's AI Basic Act took full effect, while Japan chose a promotion-first law with no penalties, marking two opposite regulatory models."
date: 2026-01-22
lastmod: 2027-01-01
last_updated: 2027-01-01
categories: [News]
tags: [ai-regulation, south-korea, japan, ai-governance, global-policy]
related:
  - news/eu-ai-act-august-2026-obligations
  - news/us-ai-policy-preemption-2026
  - guides/ai-regulatory-compliance-checklist
---

The EU AI Act is no longer the only comprehensive national AI law. On 22 January 2026 South Korea's AI Basic Act took full effect, becoming the first such law anywhere to be operational. Japan took the opposite path: its AI Promotion Act, fully in force since September 2025, is deliberately promotion-first with no penalties, and its first national AI Basic Plan was adopted by Cabinet in December 2025. Together they mark the two poles that every other country's AI policy now sits between.

## What happened

**South Korea.** The Framework Act on the Development of AI and Establishment of Trust, known as the AI Basic Act, entered into force on 22 January 2026, with its enforcement decree approved by Cabinet two days earlier. It resembles the EU model: heavier obligations attach to "high-impact" and high-compute systems (with a threshold set around cumulative training compute of 10^26 floating-point operations), generative-AI outputs must carry a visible label or watermark, and the law applies extraterritorially to providers serving Korean users. A grace period of at least a year defers administrative fines except for serious harm. (**Update, 1 January 2027:** the ministry's English page, read on 1 January 2027, says it "will implement a grace period of at least one year before administrative fines are imposed" and gives no end date. According to a press report in Digital Today on 18 December 2026, as startups and business groups asked for an extension, the director of the ministry's AI Safety and Trust Policy Division said the ministry "has not yet decided" whether to extend the grace period or when it ends, and would "conclude its internal review promptly". That is the paper's account; the ministry's English page does not mention an extension.)

**Japan.** The AI Promotion Act (Act No. 53 of 2025) reached full enforcement on 1 September 2025 and is innovation-first: it sets up an AI Strategy Headquarters chaired by the Prime Minister but imposes no monetary penalties, relying on existing sectoral law and soft guidance. Japan's first AI Basic Plan was decided by Cabinet on 23 December 2025. (**Update, 1 January 2027:** the Cabinet Office has since published a provisional English translation of "Japan's Second Artificial Intelligence Basic Plan", dated "As of July 14, 2026". The plan calls Act No. 53 of 2025 the "AI Act", says the government will "proactively and continuously review systems and related measures, including the AI Act", and says it will revise the plan "as needed, in principle annually". It sets no 2027 dates.) Australia moved in the same light-touch direction, launching a National AI Plan in December 2025 and declining, for now, to proceed with the EU-style mandatory guardrails it had earlier consulted on.

## Why it matters for builders

If you ship AI internationally, "comply with the EU AI Act" is no longer enough. South Korea now imposes its own transparency and high-impact obligations, extraterritorially, on a similar shape to the EU but with different thresholds and timing. Japan and Australia, by contrast, impose little binding obligation, betting on adoption over restriction.

The practical consequence is that your obligations depend heavily on which markets you serve. A generative feature shipped to Korean users needs a compliant label; the same feature in Japan faces mainly existing sectoral law. Map your target markets to their regimes early, and build to the strictest one you touch. This wiki's [regulatory compliance checklist](/guides/ai-regulatory-compliance-checklist/) is a starting point, and the [EU AI Act coverage](/news/eu-ai-act-august-2026-obligations/) and the [US preemption fight](/news/us-ai-policy-preemption-2026/) complete the picture of a fragmenting global landscape.

## Sources

- Korea Ministry of Science and ICT (MSIT), AI Basic Act enforcement (English): https://www.msit.go.kr/eng/bbs/view.do?sCode=eng&mPid=2&mId=4&bbsSeqNo=42&nttSeqNo=1191
- Korea.kr policy briefing on the AI Basic Act (page dated 21 January 2026): https://www.korea.kr/news/policyNewsView.do?newsId=148958380
- Japan Cabinet Office, AI Promotion Act outline: https://www8.cao.go.jp/cstp/ai/ai_hou_gaiyou_en.pdf
- Japan Cabinet Office, AI Basic Plan (Cabinet decision 23 December 2025): https://www8.cao.go.jp/cstp/stmain/20260619ai/aiplan_2601_draft_en.pdf
- Digital Today, "Startups join business lobby in calling for extension of AI Basic Act fine grace period" (18 December 2026; press; fetched 2027-01-01): https://www.digitaltoday.co.kr/en/view/141433/startups-join-business-lobby-in-calling-for-extension-of-ai-basic-act-fine-grace-period
- Japan Cabinet Office, "Japan's Second Artificial Intelligence Basic Plan" (provisional translation, as of 14 July 2026, PDF; fetched 2027-01-01): https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_eng_20260714.pdf

## Further reading

- [EU AI Act: what takes effect on 2 August 2026](/news/eu-ai-act-august-2026-obligations/): the comprehensive model Korea most resembles.
- [The US moves to preempt state AI laws](/news/us-ai-policy-preemption-2026/): a third, litigation-driven approach.
- [AI regulatory compliance checklist](/guides/ai-regulatory-compliance-checklist/): how to map obligations across markets.
- [Global AI regulatory landscape](/frameworks/ai-regulatory-landscape/): the wider map, including Canada and Brazil.
- [AI in 2027: the dates set so far](/news/ai-2027-dates-set-so-far/): the dated and undated items for 2027, Korea and Japan included.
