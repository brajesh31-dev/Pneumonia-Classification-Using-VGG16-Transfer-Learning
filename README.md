<div align="center">

<img src="assets/banner.svg" alt="Pneumonia classification using VGG16 transfer learning" width="100%">

# Pneumonia Classification Using VGG16 Transfer Learning

**Chest X-ray image visualization, convolutional feature extraction, binary classification and reproducible evaluation**

[![Research checks](https://github.com/brajesh31-dev/Pneumonia-Classification-Using-VGG16-Transfer-Learning/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/Pneumonia-Classification-Using-VGG16-Transfer-Learning/actions/workflows/ci.yml)
[![CodeQL](https://github.com/brajesh31-dev/Pneumonia-Classification-Using-VGG16-Transfer-Learning/actions/workflows/codeql.yml/badge.svg)](https://github.com/brajesh31-dev/Pneumonia-Classification-Using-VGG16-Transfer-Learning/actions/workflows/codeql.yml)
![Python](https://img.shields.io/badge/Python-3.11%2F3.12-3776AB)
![TensorFlow](https://img.shields.io/badge/TensorFlow-VGG16-FF6F00)
[![License scope](https://img.shields.io/badge/License-MIT%20(scope)-2e8b57)](LICENSE_SCOPE.md)

[Live showcase](https://brajesh31-dev.github.io/Pneumonia-Classification-Using-VGG16-Transfer-Learning/) · [Notebook](notebooks/Pneumonia_Classification.ipynb) · [Architecture](docs/ARCHITECTURE.md) · [Results](docs/RESULTS.md) · [Training guide](docs/TRAINING.md) · [Deployment](docs/DEPLOYMENT.md)

</div>

> **Research only:** Not a medical device or diagnostic service. The recorded results have not been independently reproduced; no trained model or live inference is provided.

## Contents

- [Overview](#overview)
- [Objectives](#objectives)
- [Features](#features)
- [Dataset](#dataset)
- [Architecture](#architecture)
- [Historical results](#historical-results)
- [Installation and usage](#installation-and-usage)
- [Training configuration](#training-configuration)
- [Evaluation and artifacts](#evaluation-and-artifacts)
- [Research showcase](#research-showcase)
- [Repository structure](#repository-structure)
- [Testing and security](#testing-and-security)
- [Documentation](#documentation)
- [Limitations](#limitations)
- [Contributing and licensing](#contributing-and-licensing)

## Overview

This project explores binary classification of chest X-ray images through transfer learning using a pretrained VGG16 convolutional network. Rather than training the entire feature extractor from scratch, the historical experiment freezes its convolutional layers and learns a task-specific classification head. The repository preserves the supplied sixteen-cell notebook code with saved outputs cleared, its aggregate historical metrics, and a separately enhanced command-line experiment.

The enhanced workflow introduces explicit preprocessing selection, dataset integrity auditing, checkpoint selection using validation loss, reproducibility settings, local output management and extended held-out evaluation. It does not substitute new accuracy claims for the original evidence.

## Objectives

- Preserve the original VGG16-based classification experiment.
- Make the dataset layout, preprocessing, architecture and evaluation protocol understandable.
- Enable controlled comparison of simple rescaling and VGG16-specific preprocessing.
- Provide reproducible local training and aggregate evaluation artifacts.
- Present historical results through an accessible static research showcase.
- Maintain transparent boundaries between recorded, implemented and independently verified work.

## Features

| Area | Implementation |
| --- | --- |
| Baseline | Original notebook code, augmentation, training and evaluation |
| Data audit | Folder counts, exact duplicates across partitions, conflicting labels |
| Model | Frozen VGG16, Flatten, Dense 512, dropout, sigmoid |
| Training | Explicit seed, weight source, preprocessing and checkpoint controls |
| Evaluation | Classification report, confusion matrix, ROC-AUC, average precision, sensitivity and specificity |
| Visualization | Historical CSV, local learning-curve plotting, interactive static charts |
| Documentation | Architecture, dataset, training, reproducibility, results and model card |
| Automation | Helper tests, source checks, CodeQL, Dependabot and Pages workflow |

Model training features are implemented in source but have not yet been validated by a TensorFlow run.

## Dataset

The baseline refers to [Chest X-Ray Images (Pneumonia)](https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia). Obtain images separately under the applicable dataset terms; the repository contains no dataset images or pretrained weights.

| Partition | Historical images | Share |
| --- | ---: | ---: |
| Train | 5,216 | 89.07% |
| Validation | 16 | 0.27% |
| Test | 624 | 10.66% |
| Total | 5,856 | 100% |

Expected local layout:

```text
chest_xray/
  train/{NORMAL,PNEUMONIA}/
  val/{NORMAL,PNEUMONIA}/
  test/{NORMAL,PNEUMONIA}/
```

The historical test report contains 234 normal and 390 pneumonia examples. Patient-level independence has not been established. See [dataset review](docs/DATASET.md).

## Architecture

```mermaid
flowchart LR
  A[224 x 224 RGB] --> B[Preprocess]
  B --> C[Frozen VGG16]
  C --> D[Flatten]
  D --> E[Dense 512 ReLU]
  E --> F[Dropout 0.5]
  F --> G[Sigmoid]
  G --> H[Binary class]
```

The original model uses ImageNet initialization, excludes the VGG16 classification top and freezes the feature extractor. Training uses Adam at learning rate 0.0001 and binary cross-entropy. Rotation, zoom and horizontal flipping are applied to training images; evaluation images are not augmented. The enhanced workflow preserves the head and offers an explicit alternative preprocessing path. See [architecture](docs/ARCHITECTURE.md).

## Historical results

**These values are recorded notebook outputs, not newly measured results.**

| Metric | Value |
| --- | ---: |
| Logged test accuracy | 92.31% |
| Logged test loss | 0.2509 |
| Final training accuracy | 97.39% |
| Final validation accuracy | 81.25% |
| Highest logged validation accuracy | 93.75% |
| Logged epochs | 30 |

| Class | Precision | Recall | F1-score | Support |
| --- | ---: | ---: | ---: | ---: |
| Normal | 0.91 | 0.88 | 0.90 | 234 |
| Pneumonia | 0.93 | 0.95 | 0.94 | 390 |
| Macro average | 0.92 | 0.91 | 0.92 | 624 |
| Weighted average | 0.92 | 0.92 | 0.92 | 624 |

The separate classification report rounds accuracy to 0.92. The complete [30-epoch CSV](results/baseline_history.csv) preserves the historical learning curves. With 16 validation images, one changed classification shifts validation accuracy by 6.25 percentage points. See [results analysis](docs/RESULTS.md).

## Installation and usage

Use a clean Python 3.11 or 3.12 environment; resolved dependency versions still require verification on the target system.

```bash
git clone https://github.com/brajesh31-dev/Pneumonia-Classification-Using-VGG16-Transfer-Learning.git
cd Pneumonia-Classification-Using-VGG16-Transfer-Learning
python -m venv .venv
# Activate .venv for your operating system.
python -m pip install -r requirements.txt
python scripts/dataset_audit.py /path/to/chest_xray
python scripts/plot_history.py results/baseline_history.csv runs/history.png
```

Use the original notebook for historical inspection, or run the enhanced script after acquiring authorized data and weights:

```bash
python scripts/train.py /path/to/chest_xray runs/baseline --imagenet
python scripts/train.py /path/to/chest_xray runs/vgg16-preprocessing --imagenet --preprocessing vgg16
```

The --imagenet flag permits Keras to obtain weights. Alternatively supply trusted local no-top weights with --weights. Random weights are for smoke experiments only. Never include credentials or medical images in public issues. See [training guide](docs/TRAINING.md).

## Training configuration

| Parameter | Historical baseline / enhanced default |
| --- | --- |
| Input shape | 224 × 224 × 3 |
| Batch size | 32 |
| Requested epochs | 30 |
| Optimizer | Adam |
| Learning rate | 0.0001 |
| Loss | Binary cross-entropy |
| Rotation | 20 degrees |
| Zoom | 0.2 |
| Dropout | 0.5 |
| Seed | Historical unknown / enhanced 42 |
| Threshold | Greater than 0.5 |
| Checkpoint selection | Enhanced validation loss, patience 5 |

Run preprocessing comparisons with consistent split, seed and model configuration. Do not tune on the test partition.

## Evaluation and artifacts

Each enhanced local run writes run.json, history.csv, best.keras and metrics.json. The held-out test generator is ordered and produces fixed-threshold labels and aggregate metrics. Save environment, dataset provenance and checkpoint identity with each experiment. The script rejects missing partitions and known exact duplicates; it cannot establish patient identity or detect near duplicates.

Generated artifacts remain local. The repository does not ship trained checkpoints, test predictions or medical images.

## Research showcase

The static site in site/ presents the original experiment history, classification report, architecture and limitations. Accuracy/loss controls and an accessible data table expose the recorded values. There is no upload interface, clinical inference or backend. GitHub Pages configuration is included; consult [deployment instructions](docs/DEPLOYMENT.md) for setup and verification. The [live research showcase](https://brajesh31-dev.github.io/Pneumonia-Classification-Using-VGG16-Transfer-Learning/) has been deployed through GitHub Pages. Desktop and mobile Chromium checks passed in [run 48837418227](https://github.com/brajesh31-dev/Pneumonia-Classification-Using-VGG16-Transfer-Learning/actions/runs/48837418227); subsequent revisions require their own verification.

## Repository structure

```text
.github/         Workflows, issue and PR templates, Dependabot
assets/          Original README banner
configs/         Historical baseline settings
docs/            Technical and research documentation
notebooks/       Supplied VGG16 notebook (outputs cleared)
results/         Historical aggregate epoch metrics
scripts/         Dataset audit, training, plotting
site/            Static research showcase
tests/           Synthetic utility regression tests
README.md        Project overview and navigation
LICENSE          MIT license for original project software and documentation
LICENSE_SCOPE.md Licensing boundaries
```

## Testing and security

```bash
PYTHONPATH=scripts python -m unittest discover -s tests -v
python -m compileall -q scripts tests
node --check site/app.js
```

On PowerShell set $env:PYTHONPATH to scripts first. The helper suite uses synthetic fixtures, not actual X-rays. CI checks notebook structure, history rows and JavaScript syntax. CodeQL and Dependabot configurations support review, not a guarantee of zero vulnerabilities. Keep data, tokens and weights local. See [testing](docs/TESTING.md), [security](SECURITY.md) and [release gate](docs/RELEASE_CHECKLIST.md).

## Documentation

| Guide | Purpose |
| --- | --- |
| [Baseline review](docs/BASELINE_REVIEW.md) | Original notebook inventory |
| [Architecture](docs/ARCHITECTURE.md) | Model and system boundaries |
| [Dataset](docs/DATASET.md) | Split integrity and privacy |
| [Training](docs/TRAINING.md) | Installation, training and evaluation |
| [Results](docs/RESULTS.md) | Historical evidence and learning curves |
| [Reproducibility](docs/REPRODUCIBILITY.md) | Audit and comparison plan |
| [Model card](docs/MODEL_CARD.md) | Intended use and limitations |
| [Deployment](docs/DEPLOYMENT.md) | Static Pages setup |
| [Accessibility](docs/ACCESSIBILITY.md) | Design features and manual checks |
| [Testing](docs/TESTING.md) | Test strategy and evidence |
| [Workflows](docs/WORKFLOWS.md) | CI and automation |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common errors |
| [Release checklist](docs/RELEASE_CHECKLIST.md) | Final quality gate |
| [Source and release](docs/SOURCE_AND_RELEASE.md) | Rights and release scope |

## Limitations

The original notebook is a retrospective classification experiment, not clinical evidence. The validation partition is small; patient-level leakage, external generalization, calibration and demographic performance are unverified. Enhanced training requires an authorized dataset and TensorFlow runtime. No Grad-CAM or other explainability result is claimed without a verified checkpoint. Do not use these results for medical decisions.

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SUPPORT.md](SUPPORT.md), [ROADMAP.md](ROADMAP.md) and [CHANGELOG.md](CHANGELOG.md).

Maintained by **[Brajesh Kumar](https://github.com/brajesh31-dev)** · [Portfolio](https://brajesh31.com)

The MIT license names Brajesh Kumar and covers his original project software and documentation, including his original notebook code. The external dataset, pretrained weights, and dependencies remain under their own terms. See [LICENSE](LICENSE) and [LICENSE_SCOPE.md](LICENSE_SCOPE.md).
