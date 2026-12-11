# VGG16 model card

## Identity and intended use
Historical binary chest radiograph classification experiment using a frozen ImageNet VGG16 base, Flatten, Dense 512 ReLU, dropout 0.5 and sigmoid output. Intended for educational reproducibility and computer-vision research only.

## Training and evaluation
The original log records 5,216 training images, 16 validation images and 624 test images over 30 epochs. Historical test accuracy is 0.9231 in the progress log; the classification report rounds accuracy to 0.92. No independently trained checkpoint is included. The enhanced script's metrics are not yet measured.

## Limitations and risks
The validation sample is small. Patient independence, near-duplicate leakage, label reliability, external validation, calibration, demographic performance and performance under distribution shift have not been established. Scores are not calibrated probabilities of disease. Grad-CAM is not implemented or validated. Do not use this model for diagnosis, treatment or patient triage.

## Availability
No downloadable trained model or live inference is supplied. The Pages showcase presents historical aggregate results only. The dataset and pretrained weights require separate authorized access.
