
# Hindi Named Entity Recognition using Qwen2.5-0.5B

## 1. Project Objective

The objective of this project is to fine-tune a small
language model for Hindi Named Entity Recognition (NER).

The model identifies three entity categories:
- PER: Person
- ORG: Organization
- LOC: Location

The output format is structured JSON.

## 2. Dataset

Dataset: AI4Bharat Naamapadam Hindi

Original dataset:
- Training: 985,787 sentences
- Validation: 13,460 sentences
- Test: 867 sentences

Experiment subset:
- Selected training sentences: 5,000
- Selected validation sentences: 300
- Prepared training examples: 4,916
- Prepared validation examples: 290
- Test examples: 867

Long examples exceeding 512 tokens were skipped.
Duplicate sentences were excluded across the selected splits.

## 3. Base Model

Model: Qwen/Qwen2.5-0.5B-Instruct

Fine-tuning method: LoRA
Task: Causal Language Modeling
Output: JSON entity extraction

## 4. Training Configuration

Common settings:
- Epochs: 1
- Batch size: 2
- Gradient accumulation: 8
- Learning rate: 0.0002
- FP16: Enabled
- Optimizer weight decay: 0.01
- LoRA dropout: 0.05

### Rank 8
- LoRA rank: 8
- Alpha: 16
- Trainable parameters: 4,399,104
- Training loss: 0.116319
- Best validation loss: 0.102063

### Rank 4
- LoRA rank: 4
- Alpha: 8
- Trainable parameters: 2,199,552
- Training loss: 0.121895
- Best validation loss: 0.108711

## 5. Evaluation Results

All models were evaluated on the same 867 test sentences.

| Metric | Baseline | Rank 4 | Rank 8 |
|---|---:|---:|---:|
| Precision | 0.0913 | 0.5122 | 0.5353 |
| Recall | 0.0892 | 0.4581 | 0.5032 |
| F1-score | 0.0902 | 0.4836 | 0.5187 |
| Valid JSON | 92.96% | 99.31% | 99.31% |

### Entity-wise F1

| Entity | Baseline | Rank 4 | Rank 8 |
|---|---:|---:|---:|
| PER | 0.0629 | 0.4841 | 0.5268 |
| ORG | 0.1106 | 0.4112 | 0.4332 |
| LOC | 0.1117 | 0.5455 | 0.5813 |

## 6. Error Analysis

Rank 8 evaluation:
- Sentences with errors: 637
- Error-free sentences: 230
- Missed PER entities: 357
- Missed ORG entities: 273
- Missed LOC entities: 230
- Extra PER predictions: 303
- Extra ORG predictions: 250
- Extra LOC predictions: 194
- Wrong entity type cases: 76

## 7. Conclusion

Both LoRA configurations substantially improved performance
over the original baseline.

Rank 8 achieved the best overall F1-score of 0.5187.
Rank 4 achieved an F1-score of 0.4836 with approximately
50% fewer trainable parameters.

Based on these experiments, Rank 8 is the best-performing
configuration.

## 8. Limitations

- Training used a subset of the available training data.
- Only one training epoch was used.
- The test set contains 867 sentences.
- Exact entity text and type matching was used for evaluation.
- Performance is not yet sufficient for production use.
- Further experiments are needed to improve entity recall
  and reduce false positive predictions.

## 9. Future Improvements

- Experiment with more training data.
- Test additional epochs.
- Improve entity boundary detection.
- Perform detailed category-wise error analysis.
- Compare additional LoRA configurations.
- Evaluate on a larger and more diverse Hindi dataset.
