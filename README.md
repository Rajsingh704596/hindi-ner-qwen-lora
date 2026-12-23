---
language:
  - hi
library_name: peft
pipeline_tag: text-generation
tags:
  - hindi
  - ner
  - named-entity-recognition
  - qwen
  - lora
  - ai4bharat
---

# Hindi NER - Qwen2.5-0.5B-Instruct (LoRA)

## Model Description

This project fine-tunes Qwen2.5-0.5B-Instruct for Hindi Named Entity Recognition.

Entity types:
- PER: Person
- ORG: Organization
- LOC: Location

The model generates entities in structured JSON format.

## Base Model

Qwen/Qwen2.5-0.5B-Instruct

## Dataset

AI4Bharat Naamapadam Hindi.

- Training subset: 5,000 sentences before preprocessing
- Prepared training examples: 4,916
- Validation subset: 300 sentences before preprocessing
- Prepared validation examples: 290
- Test set: 867 sentences
- Maximum sequence length: 512 tokens

## Fine-tuning

Method: LoRA

| Parameter | Rank 4 | Rank 8 |
|---|---:|---:|
| Rank | 4 | 8 |
| Alpha | 8 | 16 |
| Dropout | 0.05 | 0.05 |
| Trainable parameters | 2.20M | 4.40M |
| Epochs | 1 | 1 |

## Evaluation Results

Evaluation on 867 Hindi test sentences. Metrics use exact entity text and entity type matching.

| Metric | Baseline | Rank 4 | Rank 8 |
|---|---:|---:|---:|
| Precision | 0.0913 | 0.5122 | 0.5353 |
| Recall | 0.0892 | 0.4581 | 0.5032 |
| F1 | 0.0902 | 0.4836 | 0.5187 |
| Valid JSON | 92.96% | 99.31% | 99.31% |

Rank 8 achieved the best overall F1-score in these experiments.

## Entity-wise F1

| Entity | Rank 4 | Rank 8 |
|---|---:|---:|
| PER | 0.4841 | 0.5268 |
| ORG | 0.4112 | 0.4332 |
| LOC | 0.5455 | 0.5813 |

## Output Format

Example:

{
  "entities": [
    {"text": "नरेंद्र मोदी", "type": "PER"},
    {"text": "भारत", "type": "LOC"}
  ]
}

## Limitations

- The model was trained on a subset of the dataset.
- Only one training epoch was used.
- Evaluation used 867 test sentences.
- Exact entity text and type matching was used.
- The model may miss entities or produce false positives.
- Valid JSON does not guarantee correct entity predictions.
- Further evaluation is required before production use.

## Intended Use

Research, experimentation, and educational purposes.

## Important Notes

This project contains LoRA adapters, not standalone full models.
The base model must be loaded before loading an adapter.

Check the upstream base model and dataset licenses before redistribution.
