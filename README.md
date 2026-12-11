# Pneumonia Classification Using VGG16 Transfer Learning

A computer-vision research project exploring binary classification of chest X-ray images using a pretrained VGG16 convolutional network and a custom classification head.

> **Status:** Baseline notebook is available at [notebooks/Pneumonia_Classification.ipynb](notebooks/Pneumonia_Classification.ipynb), with saved outputs cleared. No independently trained model or live inference service is available.

> **Research use only:** This project is not a medical device or diagnostic service. It must not be used for clinical decisions.

## Contents

- [Project overview](#project-overview)
- [Dataset](#dataset)
- [Model architecture](#model-architecture)
- [Recorded baseline](#recorded-baseline)
- [Reproducibility](#reproducibility)
- [Limitations](#limitations)
- [Repository roadmap](#repository-roadmap)
- [Licensing](#licensing)

## Project overview

The supplied experiment investigates whether a frozen ImageNet-pretrained VGG16 feature extractor can support a binary classification task on chest radiographs. The recorded experiment includes dataset loading, image augmentation, sample visualization, model training, learning curves, confusion-matrix visualization and a per-class classification report.

## Dataset

The notebook references the [Chest X-Ray Images (Pneumonia) dataset](https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia). Dataset access and reuse are subject to its own terms. No images are hosted in this repository.

| Partition | Images recorded |
| --- | ---: |
| Training | 5,216 |
| Validation | 16 |
| Testing | 624 |
| Total | 5,856 |

## Model architecture

```mermaid
flowchart TD
  A[224 x 224 RGB input] --> B[Pixel rescaling]
  B --> C[Frozen VGG16 convolutional base]
  C --> D[Flatten]
  D --> E[Dense 512 ReLU]
  E --> F[Dropout 0.5]
  F --> G[Dense 1 sigmoid]
  G --> H[Binary class at threshold 0.5]
```

The recorded configuration uses ImageNet weights, Adam with learning rate 0.0001, binary cross-entropy, batches of 32 and 30 epochs. Training augmentation includes rotation, zoom and horizontal flipping. Validation and test generators apply rescaling only; test shuffling is disabled.

## Recorded baseline

These values are transcribed from the supplied notebook outputs, not independently reproduced measurements.

| Metric | Recorded value |
| --- | ---: |
| Final logged training accuracy | 0.9739 |
| Final logged validation accuracy | 0.8125 |
| Logged test accuracy | 0.9231 |
| Logged test loss | 0.2509 |

| Class | Precision | Recall | F1 | Support |
| --- | ---: | ---: | ---: | ---: |
| Normal | 0.91 | 0.88 | 0.90 | 234 |
| Pneumonia | 0.93 | 0.95 | 0.94 | 390 |
| Macro average | 0.92 | 0.91 | 0.92 | 624 |
| Weighted average | 0.92 | 0.92 | 0.92 | 624 |

See [baseline review](docs/BASELINE_REVIEW.md) for the recorded experiment and outstanding checks.

## Reproducibility

The archive contains a notebook but no dataset, locked dependency environment or trained model artifact. A reproducible run requires authorized dataset access, a compatible Python/TensorFlow environment, a recorded seed and a clearly defined split. Installation and training instructions will be finalized against tested code, rather than advertised before implementation.

## Limitations

- The validation partition contains only 16 images.
- Patient-level independence, duplicate-image checks and external generalization are not established.
- Pixel rescaling differs from the standard VGG16 preprocessing convention; a controlled comparison is needed.
- Model probabilities are not calibrated clinical risk estimates.
- The recorded experiment is a retrospective binary classification exercise, not a clinical validation study.

## Repository roadmap

1. Clear source redistribution and licensing rights; preserve the notebook baseline.
2. Provide a reproducible VGG16 experiment with explicit configuration and test coverage.
3. Improve evaluation, visualizations and documentation using measured results.
4. Publish a GitHub Pages research showcase after verification; do not represent a static page as live inference.
5. Review CI, dependencies, security and release evidence.

## Licensing

Repository maintained by Brajesh Kumar. The supplied archive has no explicit source license. Original eligible contributions may be licensed under MIT once their scope is established; the notebook, dataset, weights and third-party dependencies must retain their respective rights and notices. See [source and release requirements](docs/SOURCE_AND_RELEASE.md).
