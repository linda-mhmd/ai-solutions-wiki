---
title: "OpenAI shuts down self-serve fine-tuning on 15 December 2026, three weeks early"
description: "OpenAI's self-serve fine-tuning API and dashboard tab shut down on 15 December 2026, 22 days before the original 6 January 2027 cutoff. Job endpoints return HTTP 410. Fine-tuned models still serve until their base shuts down: 14 January 2027 for the GPT-4o and GPT-4.1 bases."
date: 2026-12-15
lastmod: 2026-12-31
last_updated: 2026-12-31
last_verified: 2026-12-31
categories: [News]
tags: [openai, fine-tuning, openai-api, deprecation, model-lifecycle, migration]
related:
  - tools/openai-api
  - basics/what-is-fine-tuning
  - guides/fine-tuning-llms-guide
  - comparisons/rag-vs-fine-tuning
  - comparisons/fine-tuning-vs-prompt-engineering
  - guides/benchmarking-a-finetuned-model-against-its-lineage
  - news/gpt-6-sol-and-luna
---

OpenAI's self-serve fine-tuning API and the Fine-tuning tab in the platform dashboard shut down on 15 December 2026. OpenAI's deprecations page says this came "ahead of the original January 6, 2027 cutoff for new jobs". The page's deprecations table dates its notice for this shutdown 7 May 2026. Arithmetic: 15 December 2026 to 6 January 2027 is 22 days, so the end came about three weeks early. The API changelog entry for 15 December reads: "The self-serve fine-tuning API shut down."

Training is over. Serving is not, yet. According to the deprecations page and the changelog, existing fine-tuned models still answer inference requests until their base model shuts down. For the four base models on OpenAI's fine-tuning price list, that date is 14 January 2027.

## What is actually different

### What stopped

According to the deprecations page, these endpoints under `/v1/fine_tuning` now return HTTP 410:

| Endpoint | What it did |
| --- | --- |
| `/jobs` and its subpaths | Create jobs, look up past jobs, list events and checkpoints by job ID |
| `/checkpoints/{fine_tuned_model_checkpoint}/permissions` and its subpaths | List, grant or revoke checkpoint access across projects |
| `/alpha/graders/run` and `/alpha/graders/validate` | Standalone fine-tuning graders |
| `/model_limits` | Training limits |

The deprecations page also says: "Job history is no longer available." The changelog puts it the same way: "You can no longer create jobs or retrieve job history." The fine-tuning section of the pricing page now says: "Fine-tuning is closed to new users. Starting December 15, 2026, you can't submit new self-serve fine-tuning jobs."

The shutdown came in three steps, according to the deprecations page:

| Date | What changed |
| --- | --- |
| 7 May 2026 | "Organizations that have never run a fine-tuning job can no longer create one." |
| 2 July 2026 | "Organizations that haven't run inference on a fine-tuned model in the past 60 days can no longer create training jobs." |
| 15 December 2026 | The self-serve fine-tuning API and the dashboard tab shut down. |

The row for this shutdown in OpenAI's deprecations table names no replacement service. Its replacement column reads: "Use existing models and manage checkpoint access."

### What still works

According to the deprecations page and the changelog:

- **Listing models.** You can still list the models your project can access. The changelog says: "Use `GET /v1/models` to find fine-tuned models your project can access."
- **Inference.** You can use each fine-tuned model for inference "until its base model shuts down."
- **Files, if you kept the IDs.** "If you saved file IDs, use them to download available training, validation, and result files that you have permission to keep." Looking up past jobs by job ID now returns HTTP 410.
- **Existing checkpoint permissions.** "Existing permissions remain in place." The permissions endpoints are gone, so to revoke a project's access to a checkpoint, the deprecations page says an organization owner can contact OpenAI Support with the organization ID, the checkpoint model ID, the owning project ID and the ID of the project losing access.

### How long fine-tuned models keep serving

The deprecations page says: "Fine-tuned versions of the models listed above follow the same shutdown schedule as their underlying base models." The four base models in the fine-tuning section of the pricing page all shut down on the same day:

| Base model | Fine-tuned inference, standard tier, per 1M tokens (input / cached input / output) | Base model shuts down | OpenAI's named replacement |
| --- | --- | --- | --- |
| `gpt-4o-2024-08-06` | $3.75 / $1.875 / $15.00 | 14 January 2027 | `gpt-6-luna` |
| `gpt-4o-mini-2024-07-18` | $0.30 / $0.15 / $1.20 | 14 January 2027 | `gpt-6-luna` |
| `gpt-4.1-2025-04-14` | $3.00 / $0.75 / $12.00 | 14 January 2027 | `gpt-6-luna` |
| `gpt-4.1-mini-2025-04-14` | $0.80 / $0.20 / $3.20 | 14 January 2027 | `gpt-6-luna` |

Prices are from OpenAI's pricing page. Shutdown dates and replacements are from the deprecations page, which dates that notice 14 October 2026. Arithmetic: 14 January 2027 is 30 days after the 15 December shutdown, and 14 days after this entry was written.

The pricing page still shows a training price on each of these rows, next to its own statement that new jobs can no longer be submitted.

Fine-tunes on the bases that shut down in October 2026 are already gone. The deprecations page's historical notes say fine-tuned versions of the models removed on 23 October 2026 followed the same schedule as their bases. That sweep included `gpt-3.5-turbo`, `gpt-4.1-nano` and `o4-mini`.

The named replacement cannot be fine-tuned. The `gpt-6-luna` model page lists the `v1/fine-tuning` endpoint as "Not supported". The wiki's [GPT-6 Sol and Luna entry](/news/gpt-6-sol-and-luna/) recorded the same at launch.

## Why it matters for builders

1. **Any retraining pipeline on OpenAI is broken now.** Scheduled jobs that call `/v1/fine_tuning/jobs` get HTTP 410. Disable them, and check that the failure raises an alert instead of leaving the last model quietly in place.
2. **Make an inventory today.** Call `GET /v1/models` in every project and note each fine-tuned model it returns. Then search code, configuration, prompt templates and evaluation harnesses for those model IDs.
3. **Plan for 14 January 2027.** Fine-tunes on the GPT-4o and GPT-4.1 bases shut down with their bases. That leaves two weeks from today to have a replacement in production.
4. **Download your files by ID.** If your records hold training, validation or result file IDs, download those files now. The training data is what you will need for any replacement: as few-shot examples, as an evaluation set, or for another fine-tuning run.
5. **Test the replacement against the fine-tune while both answer.** The options are a base model such as `gpt-6-luna` with the fine-tune's behavior moved into instructions, examples or retrieval; another provider's fine-tuning service; or an open-weight model you train and host. Whichever you choose, run the old fine-tune and the candidate on the same evaluation set before 14 January. After that date there is nothing left to compare against. See [RAG vs fine-tuning](/comparisons/rag-vs-fine-tuning/), [fine-tuning vs prompt engineering](/comparisons/fine-tuning-vs-prompt-engineering/) and [benchmarking a fine-tuned model against its lineage](/guides/benchmarking-a-finetuned-model-against-its-lineage/).
6. **Check evaluation code for graders.** Code that called `/alpha/graders/run` or `/alpha/graders/validate` also gets HTTP 410.
7. **Review cross-project access.** Checkpoint grants made before the shutdown still stand. Revoking one now goes through OpenAI Support, so list what is shared before you need to remove it.
8. **Correct your own documents.** Runbooks and plans that give 6 January 2027 as the last day for training jobs are now wrong.

## What is not known yet

- **When and why the date moved.** Neither the deprecations page nor the changelog says when OpenAI brought the end forward from 6 January 2027 to 15 December 2026, or why. The changelog's only fine-tuning entry since June 2025 is the 15 December shutdown itself. Not published.
- **Customer notice.** The deprecations page's general policy says impacted customers "will always be notified by email and in our documentation". Whether and when customers were told of the earlier date for fine-tuning is not published on the pages read.
- **Files without saved IDs.** The deprecations page gives a download route only for teams that saved their file IDs. It does not say whether those files can be found another way.
- **Other offers.** The fine-tuning section of the deprecations page mentions no sales-led or custom fine-tuning offer in place of the self-serve one. Elsewhere the page says that "in some cases" developers may be able to provision dedicated capacity for continued access after a model's shutdown date, through OpenAI's sales team. It does not say whether that covers fine-tuned models.
- **Azure OpenAI.** These notices are in OpenAI's own API documentation and do not mention Azure. This entry did not check Microsoft's schedules for fine-tuning and fine-tuned deployments on Azure OpenAI. See [Azure OpenAI](/tools/azure-openai/).

## Sources

1. OpenAI, "Deprecations", section "Update to OpenAI's self-serve fine-tuning", the 14 October 2026 notice for `gpt-4o` and `gpt-4.1`, the historical notes and the notice-period policy (fine-tuning notice dated 7 May 2026, no update date given; fetched 2026-12-31): [https://developers.openai.com/api/docs/deprecations](https://developers.openai.com/api/docs/deprecations)
2. OpenAI, "Changelog", entry "The self-serve fine-tuning API shut down" (15 December 2026; fetched 2026-12-31): [https://developers.openai.com/api/docs/changelog](https://developers.openai.com/api/docs/changelog)
3. OpenAI, "Pricing", fine-tuning section (fetched 2026-12-31): [https://developers.openai.com/api/docs/pricing](https://developers.openai.com/api/docs/pricing)
4. OpenAI, "gpt-6-luna" model page, endpoints table (fetched 2026-12-31): [https://developers.openai.com/api/docs/models/gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna)

## Further reading

- [OpenAI API](/tools/openai-api/): the current lineup and the full retirement calendar.
- [Model retirements, December 2026](/news/model-retirements-december-2026/): the other shutdown dates to plan around this month.
- [GPT-6 Sol and GPT-6 Luna](/news/gpt-6-sol-and-luna/): the launch of `gpt-6-luna`, the model OpenAI names as the replacement for these four bases.
- [What is fine-tuning?](/basics/what-is-fine-tuning/): the basics, for teams deciding whether to fine-tune again elsewhere.
- [Fine-tuning LLMs, a practical guide](/guides/fine-tuning-llms-guide/): how to run a fine-tuning project on another platform.
- [Open-weight models, December 2026](/news/open-weight-models-december-2026/): candidates if you choose to train and host your own model.
