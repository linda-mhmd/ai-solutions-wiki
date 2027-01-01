---
title: "vLLM - High-Performance LLM Serving Engine"
description: "vLLM is an open-source library for high-throughput, low-latency serving of large language models using PagedAttention memory management."
date: 2026-03-28
categories: [Tools]
tags: [open-source, llm, model-serving, inference, gpu, high-performance]
related:
  - tools/amazon-bedrock
  - tools/ollama
  - tools/huggingface-transformers
  - tools/ray
  - tools/kubeflow
alternatives:
  open_source:
    - tools/ollama
  aws: tools/amazon-bedrock
  azure: tools/azure-openai
  gcp: tools/google-vertex-ai
last_updated: 2027-01-01
lastmod: 2027-01-01
last_verified: 2026-09-25
---

vLLM is a high-throughput, memory-efficient inference and serving engine for large language models. Its core innovation is PagedAttention, a novel attention algorithm inspired by virtual memory paging in operating systems, which manages the KV (key-value) cache in non-contiguous memory blocks. This approach eliminates the memory waste caused by fragmentation and reservation in traditional LLM serving systems, achieving near-zero waste of KV cache memory. The PagedAttention paper reports 2 to 4 times the throughput of the state-of-the-art systems it was compared with, such as FasterTransformer and Orca, at the same level of latency [4].

vLLM provides an OpenAI-compatible API server out of the box, making it a drop-in replacement for production deployments. It supports continuous batching (dynamically adding and removing requests from running batches), tensor parallelism for distributing models across multiple GPUs, pipeline parallelism for multi-node serving, speculative decoding for faster generation, prefix caching for shared prompt optimization, and quantization methods including AWQ, GPTQ, and FP8. The engine supports a wide range of model architectures from the Hugging Face ecosystem, including Llama, Mistral, Qwen, DeepSeek, Gemma, and many others.

The project's README describes vLLM as built and maintained by "many dozens of academic institutions and companies" with "over 2000 contributors" [1]. Ray is its default runtime for multi-node inference, and its documentation covers deployment on Kubernetes, directly or through tools such as KServe, KubeRay and the project's own production-stack [11][12].

## Key Capabilities

- **PagedAttention** - Virtual-memory-inspired KV cache management that eliminates memory fragmentation and enables near-optimal GPU memory utilization
- **Continuous Batching** - Dynamic batching that adds new requests to running batches without waiting, maximizing GPU throughput
- **Tensor Parallelism** - Distribute model layers across multiple GPUs for serving models larger than single-GPU memory
- **OpenAI-Compatible API** - Production-ready HTTP server with streaming, function calling, and tool use support matching the OpenAI API format

## Security note: upgrade to 0.36.0 (December 2026)

vLLM published 57 repository advisories between 18 November and 25 December 2026, counted from the GitHub API on 31 December: 2 High, 50 Medium and 5 Low. By their titles, most are denial-of-service bugs reachable from a request. By patched version, 37 name **0.35.0** (published to PyPI on 8 December 2026), 6 name 0.34.0, 3 name 0.33.0 and 2 name **0.36.0** (published to PyPI on 25 December 2026, the current release on 31 December). The other 9 name versions from 0.25.0 to 0.31.0. Three of the 57 carry a CVE ID. Earlier, between 27 October and 9 November 2026, vLLM published 12 more (2 High), naming fixes from 0.21.0 to 0.33.0. Version 0.36.0 or later covers all of them, so the 0.32.0 advice below is out of date.

The two High advisories among the 57:

- **GHSA-q476-x8pg-j728** (High, CVSS 3.1 7.1, 24 December 2026): on the non-Harmony Responses path (`POST /v1/responses`), vLLM passed the whole MCP tool object to the chat template, which "could expose transport credentials from `headers` or `authorization` to the model". Affected: 0.11.1 up to below 0.27.0. Fixed: 0.27.0.
- **GHSA-55m4-88pw-2875** (High, CVSS 3.1 7.5, 29 November 2026): remote denial of service through speculative-token padding when Model Runner V1 is used. Affected: 0.17.1 up to below 0.34.0. Fixed: 0.34.0, which removed Model Runner V1.

The scores are vLLM's own, and none of these records reports exploitation.

### October 2026: 0.32.0

Two vLLM advisories published on 20 October 2026 both name **0.32.0** as the patched version; neither had a CVE ID on 25 October. By 31 December the GitHub records listed CVE-2026-115915 for GHSA-h3rc-j82p-2c3h and CVE-2026-115912 for GHSA-6757-hggm-hp2w.

- **GHSA-h3rc-j82p-2c3h** (High, CVSS 3.1 8.1): in 0.30.0, `ImageMediaIO` passed attacker-controlled image bytes to Pillow's format autodetection, so "An EPS payload labeled `image/png` reached the host's Ghostscript executable". On a host whose Ghostscript is vulnerable to CVE-2024-29510 that becomes command execution with vLLM's privileges. The reporter reproduced it at the loader level; the HTTP path "is source-traced but was not exercised end to end". It needs an image-capable endpoint the attacker can reach and a vulnerable Ghostscript on the host.
- **GHSA-6757-hggm-hp2w** (High): with `--mm-processor-cache-type shm` enabled, an authenticated caller could forge a multimodal shared-memory handle that reaches `pickle.loads()` in the worker, "with insecure serialization disabled", through ordinary public HTTP routes. The confirmed affected version is 0.25.1 and earlier. Note the score: the advisory's metadata gives CVSS 3.1 7.5 (`AC:H`), while the report text inside it gives 8.8 (`AC:L`); the advisory does not explain the difference.

The preconditions the advisories list are a vulnerable Ghostscript build on the host for the first and the SHM multimodal cache being enabled for the second; the fix in both cases is 0.32.0. See the [AI agent security roundup, October 2026](/news/ai-agent-security-roundup-october-2026/).

## Cloud Equivalents

vLLM is the open-source alternative to the inference backends powering AWS Bedrock, Azure OpenAI Service, and Google Vertex AI model endpoints (Vertex AI was rebranded Gemini Enterprise Agent Platform in April 2026 - see [Google Vertex AI](/tools/google-vertex-ai/) for the full story). Cloud services abstract away serving infrastructure entirely, while vLLM gives organizations full control over serving optimization, GPU utilization, and cost per token at the expense of managing infrastructure.

## Origins and History

vLLM was created by Woosuk Kwon, Zhuohan Li, and other researchers at UC Berkeley's Sky Computing Lab, with the PagedAttention paper published at SOSP 2023. The project was open-sourced in June 2023 under the Apache License 2.0. It rapidly grew to become the most popular open-source LLM serving framework, passing 90,000 GitHub stars by September 2026. vLLM is a hosted project of the PyTorch Foundation (Linux Foundation), alongside PyTorch and Ray, with contributors from UC Berkeley, Anyscale, Red Hat, and many other companies; releases ship roughly every few weeks (v0.30.0 on 22 September 2026; v0.36.0, the current release, on 25 December 2026).

## Sources

1. vLLM, GitHub repository and README (read 1 January 2027): https://github.com/vllm-project/vllm
2. PyTorch Foundation, hosted projects (vLLM, Ray, DeepSpeed): https://pytorch.org/foundation/
3. vLLM releases (v0.30.0, 22 September 2026): https://github.com/vllm-project/vllm/releases
4. Kwon, W. et al. "Efficient Memory Management for Large Language Model Serving with PagedAttention." SOSP, 2023 (abstract read on arXiv, 1 January 2027): https://arxiv.org/abs/2309.06180
5. vLLM, GitHub security advisory GHSA-h3rc-j82p-2c3h, "Untrusted EPS inputs can trigger denial of service or Ghostscript RCE in vLLM" (20 October 2026; CVE ID read through the GitHub API on 31 December 2026): https://github.com/vllm-project/vllm/security/advisories/GHSA-h3rc-j82p-2c3h
6. vLLM, GitHub security advisory GHSA-6757-hggm-hp2w, "Public multimodal SHM handle forgery reaches worker-side `pickle.loads()` with insecure serialization disabled" (20 October 2026; CVE ID read through the GitHub API on 31 December 2026): https://github.com/vllm-project/vllm/security/advisories/GHSA-6757-hggm-hp2w
7. vLLM, repository security advisories, 57 published 18 November to 25 December 2026 and 12 published 27 October to 9 November 2026 (read through the GitHub API, fetched 31 December 2026): https://github.com/vllm-project/vllm/security/advisories
8. vLLM, GitHub security advisory GHSA-q476-x8pg-j728, "Non-Harmony Responses path renders MCP transport credentials into the model-visible prompt" (title shortened; 24 December 2026; fetched 31 December 2026): https://github.com/vllm-project/vllm/security/advisories/GHSA-q476-x8pg-j728
9. vLLM, GitHub security advisory GHSA-55m4-88pw-2875, "Remote DoS in vLLM via speculative-token padding to -1" (29 November 2026; fetched 31 December 2026): https://github.com/vllm-project/vllm/security/advisories/GHSA-55m4-88pw-2875
10. PyPI, vllm release history (0.35.0 on 8 December 2026, 0.36.0 on 25 December 2026; fetched 31 December 2026): https://pypi.org/project/vllm/#history
11. vLLM documentation, "Parallelism and Scaling" (read 1 January 2027): https://docs.vllm.ai/en/latest/serving/parallelism_scaling/
12. vLLM documentation, "Using Kubernetes" (read 1 January 2027): https://docs.vllm.ai/en/latest/deployment/k8s/
