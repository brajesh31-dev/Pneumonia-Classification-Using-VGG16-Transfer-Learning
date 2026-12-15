# VGG16 model card

## Identity and intended use
Historical binary chest radiograph classification experiment using a frozen ImageNet VGG16 base, Flatten, Dense 512 ReLU, dropout 0.5 and sigmoid output. Intended for educational reproducibility and computer-vision research only.

## Training and evaluation
The original log records 5,216 training images, 16 validation images and 624 test images over 30 epochs. Historical test accuracy is 0.9231 in the progress log; the classification report rounds accuracy to 0.92. No independently trained checkpoint is included. The enhanced script's metrics are not yet measured.

## Limitations and risks
The validation sample is small. Patient independence, near-duplicate leakage, label reliability, external validation, calibration, demographic performance and performance under distribution shift have not been established. Scores are not calibrated probabilities of disease. Grad-CAM is not implemented or validated. Do not use this model for diagnosis, treatment or patient triage.

## Availability
No downloadable trained model or live inference is supplied. The Pages showcase presents historical aggregate results only. The dataset and pretrained weights require separate authorized access.

## Evidence boundaries

| Artifact or check | What it establishes | What it does not establish |
| --- | --- | --- |
| Historical training and test logs | The aggregate values recorded for the original run | A reproduced result, patient-level independence, or present-day performance |
| Historical epoch chart | How the logged training and validation aggregates varied over 30 epochs | Solved model selection, a particular stored checkpoint, or bounds on clinical error |
| Dependency and helper checks | Supported libraries import and small synthetic fixtures exercise the declared code paths | Training quality, inference on X-rays, calibration, or clinical utility |
| Client-only showcase | Visitors can read aggregate observations without submitting an image | A classifier, remote model endpoint, or diagnostic service |

A validation result from 16 images changes by 6.25 percentage points when a single classification changes. The reported test accuracy describes that historical test composition only, and does not say how outcomes would change across sites or patient groups. Do not reconstruct exact per-class counts from the rounded published report. See [recorded results](RESULTS.md) and [dataset and partition review](DATASET.md).

## Use and non-use decisions

- **Appropriate:** teaching what transfer learning is, reviewing reproducibility boundaries, and reading the published aggregate evidence.
- **Not appropriate:** interpreting an individual image, automating triage, comparing hospitals, or claiming that an accuracy value represents a probability of disease.
- **Required before stronger research claims:** document authorized dataset access and versioning, verify the split unit and leakage controls, report uncertainty and class-specific performance on held-out data, and clearly distinguish newly measured results from the archived table.

Keep medical images, identifying metadata, trained artifacts, and private evaluation records out of this repository and its public issue tracker. See [license scope](../LICENSE_SCOPE.md) before redistributing any content.
