# Training and evaluation

## Environment and data

Use a clean Python 3.11 or 3.12 environment. Install the packages in requirements.txt, record resolved versions with pip freeze, and obtain the dataset separately under its applicable terms. The notebook remains the historical baseline; scripts/train.py is an enhanced experiment, not a bit-for-bit reproduction.

```sh
python -m venv .venv
# Activate your environment before installing.
python -m pip install -r requirements.txt
python scripts/dataset_audit.py /path/to/chest_xray
python scripts/train.py /path/to/chest_xray runs/baseline --imagenet --seed 42
python scripts/train.py /path/to/chest_xray runs/preprocess --imagenet --preprocessing vgg16 --seed 42
python scripts/plot_history.py results/baseline_history.csv runs/baseline-history.png
```

The --imagenet flag explicitly permits Keras to obtain pretrained weights; use --weights for trusted local VGG16 no-top weights. --random-weights is intended only for smoke experiments, not transfer learning. Each run requires a new output directory. Dataset audit checks exact duplicates and expected folders, not near-duplicates or patient identity.

## Architecture

The frozen VGG16 convolutional base receives 224 × 224 RGB images. Flatten, a 512-unit ReLU layer, dropout 0.5 and a sigmoid head retain the original architecture. The baseline rescales pixels by 1/255; the optional comparison uses the VGG16 preprocessing function. Training augmentation is applied only to training images. The test generator does not shuffle. Class order is explicitly NORMAL then PNEUMONIA.

## Evaluation protocol

Validation loss selects the checkpoint; early stopping uses patience five. The held-out test partition is evaluated once after checkpoint selection. The evaluation reports per-class precision/recall/F1, confusion matrix, ROC-AUC, average precision, sensitivity and specificity at a fixed >0.5 threshold. Do not tune thresholds or model architecture on the test set. Metrics are not medical probabilities.

## Artifacts

Each local run stores run.json, history.csv, best.keras and metrics.json. These files are excluded from public source by default. Record package versions, device, dataset identity and seed. Deterministic execution can depend on device and library support. The original 16-image validation set limits reliable model selection. Patient-level splitting and external testing are needed before making generalization claims.

## Verification status

The enhanced training script has been added but no TensorFlow run, checkpoint, new accuracy or clinical validation has been verified. Dependency ranges are proposed rather than a tested lockfile.
