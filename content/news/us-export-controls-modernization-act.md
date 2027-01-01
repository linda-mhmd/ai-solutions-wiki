---
title: "US chip export bill reported to become law: cloud licences, location checks, distillation list"
description: "The Export Controls Modernization Act of 2026 (S. 6088) is reported to become law on 1 January 2027 without the President's signature. It codifies AI chip licences for China, orders a remote and cloud access rule within 60 days, and creates a public AI Model Extraction Attackers List."
date: 2027-01-01
lastmod: 2027-01-01
last_updated: 2027-01-01
last_verified: 2027-01-01
categories: [News]
tags: [export-controls, ai-chips, nvidia, china, distillation, model-extraction, cloud, gpu, remote-access, us-congress, ai-regulation, open-weight-models]
related:
  - news/openai-moonshot-distillation-campaign
  - news/anthropic-alibaba-distillation-claim
  - news/nvidia-ceo-reinstated
  - news/fable-5-export-controls-lifted
  - guides/preparing-for-ai-provider-restrictions
  - glossary/knowledge-distillation
  - tools/nvidia-ai
---

The **Export Controls Modernization Act of 2026** (S. 6088), passed by Congress in December 2026, would turn US licensing of advanced AI chips for China into statute, extend it to remote and cloud access, order location checks for exported chips, and set up a published list of people and AI models tied to "model extraction attacks", the industrial-scale distillation of US closed models.

The Senate passed the bill by unanimous consent, as recorded in the Congressional Record of 19 December 2026. A law-firm alert dates Senate passage to 20 December; we follow the Congressional Record. The House took it up under suspension of the rules on 21 December. A law-firm alert reports the House vote as 331 to 0. On 27 December President Trump said in a post on Truth Social that he would not sign it, calling it "not necessary" and saying it "does serious damage to our relationship with China", but that he would let it become law without his signature, as CNBC and CBS report. CBS reports that it becomes law on **1 January 2027**, and the same law-firm alert says it "is expected to become law on January 1, 2027."

We could not confirm enactment in an official record today. Congress.gov refused our fetch, and GovInfo carries the enrolled bill, dated 22 December, but no public law yet. The deadlines below therefore run from enactment, and the calendar dates are our arithmetic on the assumption that enactment is 1 January 2027.

## What is actually different

### Section 2: chip licences written into statute, and a licence for cloud access

Section 2 adds a new section 1758A to the Export Controls Act of 2018 (50 U.S.C. 4811 and following).

- **A licence for every export to a country of concern.** From enactment, the Commerce Department must require a licence to export, reexport or transfer "covered" or "restricted" integrated circuits to entities located or headquartered in a country of concern, or whose ultimate parent is. General licences are barred. Countries of concern are the Country Group D:5 countries, countries under a comprehensive arms embargo, and Hong Kong and Macau.
- **Two chip tiers, defined by performance.** A covered chip is in ECCN 3A090 or 4A090, or meets thresholds such as total processing performance of 4,800 or more, or memory and interconnect bandwidth limits. A restricted chip is a covered chip with total processing performance of 21,000 or more, or DRAM bandwidth of 6,500 GB/s or more. Products not designed for data centres, and CPUs that are not GPUs or similar, are excluded. Commerce may update the thresholds after 18 months.
- **Denial by default.** Licences for restricted chips must be denied to entities in countries of concern, and to entities anywhere that are, or whose parent is, identified as Chinese military companies under section 1260H of the National Defense Authorization Act for Fiscal Year 2021. Subsection (e) sets a presumption of denial for covered and restricted chips going to entities headquartered in a country of concern but located outside it.
- **Congress sees licences first.** At least 15 days before approving a licence, Commerce must send the application and proposed licence to the congressional committees with certifications, including that shipments to China and Macau do not exceed 50 percent of the covered chips shipped for US end use.
- **Remote access.** Within 60 days (2 March 2027), Commerce must publish final regulations that require a licence for persons in a country of concern to access covered or restricted chips subject to US jurisdiction, above an aggregate compute threshold Commerce sets. Access over a network, including "the internet or a cloud computing service", counts. The law firm Hogan Lovells Cadwalader writes that this would appear to cover US-based data centres as well as foreign ones, because the test is access rather than export.
- **A strategy report** on AI competition with China is due within 180 days (30 June 2027).

The text names no chip. CNBC reports that the bill bans sales of NVIDIA's more advanced Blackwell chips to China. CBS reports that less advanced chips, such as the H200, remain eligible for sale.

### Section 4: location verification, without kill switches

Section 4 requires "chip security mechanisms" that can verify "with significant confidence" that an exported chip has not been diverted. The examples it gives are on-site audits, attestations and "ping-based location verification through a trusted landmark server". It applies to items in ECCN 3A090, 4A090 and 5A002.z, excluding network switch chips.

The Act says what it does not require: no kill switches, no geofencing, no mechanism that hinders functionality or undermines cybersecurity, no hardware changes for location verification, and nothing for products used in the United States. Commerce reports to Congress within 210 days (30 July 2027), proposes regulations within 270 days (28 September 2027), and issues an interim final rule within one year. That rule must require reports when a mechanism fails to verify a chip, including tampering attempts.

### Section 5: higher penalties and a longer reach

The maximum civil penalty rises from $300,000 to $1,200,000 per violation, and the transaction-value multiplier from two times to four times. The statute of limitations becomes 10 years for civil and criminal cases. Commerce "should" decide licence applications within 90 days, and at least 30 export control officers are posted abroad for end-use checks.

### Section 6: a public list of distillers and the models they built

Section 6 is headed "Blocking large-scale adversarial distillation efforts". Its sense of Congress treats unauthorised model extraction, including theft of weights and architectures, as a threat, and treats training that complies with a provider's contract as legitimate.

- **Identify them.** Within 90 days (1 April 2027) the President must identify "persons of concern" conducting model extraction attacks against closed-source models owned by US persons, the "fraudulent account network providers" that help them, and the AI models derived from such attacks. A report is due within 210 days, with annual updates for three years.
- **Publish a list.** Commerce must maintain and publish an "AI Model Extraction Attackers List" of the persons of concern and the AI models derived from extraction attacks. A person must get notice and a chance to respond before listing. Owners' confidential information stays protected.
- **Entity List and sanctions.** Within 210 days the End-User Review Committee decides, by majority vote, whether each identified person or provider goes on the Entity List. The President may block the property of fraudulent account network providers under IEEPA.
- **Share information.** Commerce runs a mechanism for owners of closed-source models to share information, and the President publishes a best-practices report within 210 days.
- **Definitions.** A closed-source model has proprietary technical information such as weights, access governed by the owner's terms, and access through an interface the owner controls. A model extraction attack is unauthorised and "industrial-scale", with exclusions for compliant training and for some research and testing. The identification, list and guidance provisions (subsection (b)) and the sanctions (subsection (d)) end five years after enactment.

Section 3 separately orders allied alignment of controls on chipmaking equipment, such as immersion DUV lithography, within 90 to 150 days. Section 7 extends the Fentanyl Sanctions Act to 31 December 2033.

## Why it matters for builders

**GPU clouds and inference platforms get a customer rule within about two months.** The remote access regulations are due 60 days after enactment. Until Commerce publishes them, the compute threshold and the know-your-customer duties are unknown. If you resell US-jurisdiction GPU capacity, plan for licensing questions about customers located in, or owned from, a country of concern.

**Teams that use Chinese open-weight models should watch the list.** Section 6 requires a published list of AI models derived from extraction attacks. In the text we read, the consequences fall on the listed persons and providers: Entity List decisions and sanctions. The Act places no duty on users of a listed model. Record which model and checkpoint you run and where it came from, so you can answer quickly if a model you use is listed.

**Closed-model providers gain a reporting channel.** The Act gives owners of US closed models a Commerce information-sharing mechanism, and the public consultation is voluntary. The wiki has covered two provider accounts of distillation campaigns: [OpenAI's on a campaign it attributes to people associated with Moonshot AI](/news/openai-moonshot-distillation-campaign/), and [Anthropic's on operators it links to Alibaba's Qwen lab](/news/anthropic-alibaba-distillation-claim/).

**Hardware buyers abroad should expect verification.** The interim final rule is due within a year of enactment. The Act names on-site audits, attestations and ping-based location verification as examples, and rules out kill switches, geofencing and any required location check that needs physical changes to hardware.

## What is not known yet

- Whether, and on which day, the bill became law. We found no public law number on 1 January 2027. The date of presentment to the President is not in the sources we read.
- The compute threshold for the remote access rule, and how Commerce will apply it to cloud customers.
- Which persons and models the first assessment and list will name.
- How China responds. CNBC reports that China's Commerce Ministry threatened retaliation the week before and that Beijing was considering wider rare-earth export restrictions.

## Sources

1. U.S. Government Publishing Office, GovInfo, "S. 6088 (ENR), Export Controls Modernization Act of 2026", enrolled bill text (dated 22 December 2026; read 2027-01-01): [https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)
2. GovInfo, details page for S. 6088 (ENR) (last action 22 December 2026; read 2027-01-01): [https://www.govinfo.gov/app/details/BILLS-119s6088enr](https://www.govinfo.gov/app/details/BILLS-119s6088enr)
3. Congressional Record, Senate, Vol. 172, No. 195, S6844 (19 December 2026; read 2027-01-01): [https://www.govinfo.gov/content/pkg/CREC-2026-12-19/html/CREC-2026-12-19-pt1-PgS6844.htm](https://www.govinfo.gov/content/pkg/CREC-2026-12-19/html/CREC-2026-12-19-pt1-PgS6844.htm)
4. Congressional Record, House, Vol. 172, No. 196, H8119, "Export Controls Modernization Act of 2026" (21 December 2026; read 2027-01-01; the part we could read ends before the vote tally): [https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm)
5. Hogan Lovells Cadwalader, "U.S. Congress passes the Export Controls Modernization Act of 2026" (law-firm client alert, 28 December 2026; read 2027-01-01): [https://www.hlc.com/en/publications/us-congress-passes-the-export-controls-modernization-act-of-2026](https://www.hlc.com/en/publications/us-congress-passes-the-export-controls-modernization-act-of-2026)
6. CNBC, "Trump says he will let export control bill become law without his signature" (27 December 2026, updated 28 December; press, corroboration of the President's post): [https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html](https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html)
7. CBS News, "What's in the chip bill that Trump says he won't sign?" (updated 31 December 2026; press, corroboration): [https://www.cbsnews.com/news/trump-chip-law-export-controls-modernization-act/](https://www.cbsnews.com/news/trump-chip-law-export-controls-modernization-act/)

## Further reading

- [OpenAI's account of a Moonshot-linked distillation campaign](/news/openai-moonshot-distillation-campaign/): what an extraction campaign looked like from the provider's side
- [Anthropic's Alibaba distillation claim](/news/anthropic-alibaba-distillation-claim/): about 25,000 fake accounts, in Anthropic's account
- [NVIDIA's CEO reinstated](/news/nvidia-ceo-reinstated/): the export control committee and compliance programme that preceded the bill
- [Fable 5 export controls lifted](/news/fable-5-export-controls-lifted/): an earlier US restriction that reached model access directly
- [Preparing for AI provider restrictions](/guides/preparing-for-ai-provider-restrictions/): how to keep a fallback when access rules change
- [Knowledge distillation](/glossary/knowledge-distillation/): the technique, and where it turns into extraction
- [NVIDIA AI](/tools/nvidia-ai/): the company whose chips the thresholds were written around
