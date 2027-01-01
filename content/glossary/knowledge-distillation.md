---
title: "Knowledge Distillation"
description: "How teacher-student training compresses large models into smaller, faster ones while preserving most of the original accuracy."
date: 2026-03-28
categories: [Glossary]
tags: [knowledge-distillation, model-compression, deep-learning, inference-optimization, teacher-student]
related:
  - glossary/quantization
  - glossary/pruning
  - glossary/fine-tuning
  - glossary/transfer-learning
  - news/us-export-controls-modernization-act
lastmod: 2027-01-01
last_updated: 2027-01-01
---

Knowledge distillation is a model compression technique where a large, high-performing model (the teacher) transfers its learned behavior to a smaller, more efficient model (the student). The student is trained not only on ground-truth labels but also on the teacher's soft probability outputs, which encode richer information about inter-class relationships than hard labels alone.

## How It Works

During standard training, a model learns from one-hot labels (e.g., "cat" = 1, everything else = 0). In distillation, the teacher's output probabilities are softened using a temperature parameter, which amplifies the signal in low-probability classes. For example, the teacher might assign 0.7 to "cat," 0.15 to "tiger," and 0.05 to "dog," revealing that cats are visually closer to tigers than to airplanes. The student learns from a weighted combination of the hard labels (cross-entropy with ground truth) and soft labels (KL divergence with the teacher's softened outputs).

This approach works because the teacher's soft predictions contain "dark knowledge" about data structure that hard labels lack. The student can learn these patterns even with significantly fewer parameters.

## Why It Matters

Distillation enables deploying powerful AI capabilities on resource-constrained platforms. DistilBERT, for example, retains 97% of BERT's accuracy with 40% fewer parameters and 60% faster inference. This technique is widely used to produce models suitable for mobile devices, edge deployments, and latency-sensitive applications where running the full teacher model is impractical or too expensive.

## Practical Considerations

Effective distillation requires a well-trained teacher and careful selection of the temperature parameter (typically 2-20). The student architecture should be chosen to match deployment constraints. Distillation can be combined with quantization and pruning for compounding compression gains. For LLM deployments, distillation is increasingly used to create task-specific smaller models from general-purpose large models, reducing per-query inference costs while maintaining acceptable quality for specific use cases.

## Distillation as an attack: the definition in S. 6088

Distillation from someone else's model through its API, without permission and at scale, would also become a legal term in the United States. The Export Controls Modernization Act of 2026 (S. 6088) passed Congress in December 2026 and is reported to become law on 1 January 2027; we could not confirm enactment in an official record on that day. The following is from the enrolled bill text, section 6(e).

- **Model extraction attack.** "The unauthorized, industrial-scale extracting of the capabilities of a closed-source artificial intelligence model" that either circumvents "technical access controls, identity verification requirements" or geographic restrictions, "is conducted through fraudulent, misrepresented, or unauthorized credentials", or "evades suspensions or revocations of access imposed by the owner". The three conditions are alternatives: the text joins them with "or".
- **Industrial-scale.** Judged on the "totality of circumstances", including the "volume, structure, pattern, coordination, or timing of the extraction activity", the "concentration of extractions on specific advanced model capabilities" and the "use of multiple accounts in a coordinated manner".
- **What is excluded.** Training "conducted in compliance with the terms, conditions, and restrictions" that govern the model, or with the owner's express authorisation. Also excluded are academic research, cybersecurity testing and capability evaluations that are not done by, for or with a person of concern to facilitate an attack, do not evade the owner's suspensions, and pose no "material risk to the national security of the United States".
- **Closed-source model.** A model whose key technical information, such as its weights, is not shared or published, whose access is governed by the owner's terms, and whose interface does not let third parties copy or host it without authorisation.

The Act would apply this to persons in countries of concern who target models owned by US persons. It would order a published "AI Model Extraction Attackers List" of those persons and of the AI models derived from such attacks. Distillation that the model's terms or its owner allow falls under the exclusions. See [the US chip export bill](/news/us-export-controls-modernization-act/) for the rest of the Act.

## Sources

- Hinton, G., Vinyals, O., & Dean, J. (2015). Distilling the knowledge in a neural network. *NeurIPS Deep Learning Workshop 2015*. (Original knowledge distillation paper; introduced soft targets and temperature scaling.)
- Sanh, V., et al. (2019). DistilBERT, a distilled version of BERT: Smaller, faster, cheaper and lighter. *NeurIPS Energy Efficient NLP Workshop 2019*. (DistilBERT; prominent LM distillation example.)
- Romero, A., et al. (2015). FitNets: Hints for thin deep nets. *ICLR 2015*. (Intermediate representation distillation beyond soft output targets.)
- U.S. Government Publishing Office, GovInfo, "S. 6088 (ENR), Export Controls Modernization Act of 2026", enrolled bill text, section 6 (dated 22 December 2026; fetched 1 January 2027): https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm
