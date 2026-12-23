# Hindi Named Entity Recognition using Qwen2.5-0.5B

A Hindi Named Entity Recognition (NER) research project using **Qwen2.5-0.5B-Instruct** with **LoRA fine-tuning**.

The model extracts three types of entities from Hindi text and returns them in structured JSON format.

## Entity Types

- **PER** – Person
- **ORG** – Organization
- **LOC** – Location

## Base Model

[Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

## Dataset

[AI4Bharat Naamapadam](https://huggingface.co/datasets/ai4bharat/naamapadam) – Hindi subset.

- Training subset: 5,000 sentences before preprocessing
- Prepared training examples: 4,916
- Validation subset: 300 sentences before preprocessing
- Prepared validation examples: 290
- Test set: 867 sentences
- Maximum sequence length: 512 tokens

## Fine-tuning Configuration

Method: LoRA

| Parameter | Rank 4 | Rank 8 |
|---|---:|---:|
| Rank | 4 | 8 |
| Alpha | 8 | 16 |
| Dropout | 0.05 | 0.05 |
| Trainable parameters | 2.20M | 4.40M |
| Epochs | 1 | 1 |

## Evaluation Results

Evaluation was performed on 867 Hindi test sentences using exact entity text and entity type matching.

| Metric | Baseline | Rank 4 | Rank 8 |
|---|---:|---:|---:|
| Precision | 0.0913 | 0.5122 | 0.5353 |
| Recall | 0.0892 | 0.4581 | 0.5032 |
| F1 Score | 0.0902 | 0.4836 | 0.5187 |
| Valid JSON | 92.96% | 99.31% | 99.31% |

**Rank 8 achieved the best overall F1 score (0.5187) in these experiments.**

## Entity-wise F1 Score

| Entity | Rank 4 | Rank 8 |
|---|---:|---:|
| PER | 0.4841 | 0.5268 |
| ORG | 0.4112 | 0.4332 |
| LOC | 0.5455 | 0.5813 |

## Output Format

Example input:

`नरेंद्र मोदी भारत के प्रधानमंत्री हैं।`

Example output:

```json
{
  "entities": [
    {
      "text": "नरेंद्र मोदी",
      "type": "PER"
    },
    {
      "text": "भारत",
      "type": "LOC"
    }
  ]
}
```

## Limitations

- The model was trained on a subset of the dataset.
- Only one training epoch was used.
- Evaluation was performed on 867 test sentences.
- Exact entity text and type matching was used.
- The model may miss entities or produce false positives.
- Valid JSON does not guarantee correct entity predictions.
- Further evaluation is required before production use.

## Intended Use

This project is intended for research, experimentation, and educational purposes. It is not a production-ready NER system.

## Model Availability

The fine-tuned LoRA adapter and inference files are available on Hugging Face:

[Hindi NER – Qwen2.5-0.5B LoRA](https://huggingface.co/rockweb/hindi-ner-qwen2.5-0.5b-lora)

**Note:** This repository contains LoRA adapters, not a standalone full model. The base model must be loaded before loading the adapter.

Check the upstream base model and dataset licenses before redistribution.

## Research Report

See [hindi_ner_research_report.md](hindi_ner_research_report.md) for the detailed research report.
