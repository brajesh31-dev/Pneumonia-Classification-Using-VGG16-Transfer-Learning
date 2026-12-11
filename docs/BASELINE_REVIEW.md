# Baseline experiment review

## Archive inventory

The supplied ZIP contains one Jupyter notebook with 16 code cells (including one empty cell). It does not include the dataset, model checkpoint, dependency lockfile or source license. The notebook code is published at [notebooks/Pneumonia_Classification.ipynb](../notebooks/Pneumonia_Classification.ipynb) at the repository maintainer's direction, with stored outputs cleared.

## Recorded pipeline

| Stage | Notebook cells (zero-based) | Evidence |
| --- | --- | --- |
| Imports and paths | 0–1 | TensorFlow, NumPy, Matplotlib, seaborn, scikit-learn |
| Dataset setup | 2–3 | Kaggle download and extraction commands |
| Data generators | 4 | 224 × 224 RGB, batch size 32, binary labels |
| Visualization | 5 | Nine augmented training images |
| Model and fit | 6 | Frozen VGG16, Flatten, Dense 512, Dropout 0.5, sigmoid |
| Learning curves | 7–8 | Training and validation loss and accuracy |
| Test evaluation | 9–10 | Evaluation and thresholded predictions |
| Confusion matrix | 11–13 | Ordered test labels and heatmap |
| Classification report | 14 | Precision, recall, F1 and support |

## Observations

The final epoch logs training accuracy 0.9739 and validation accuracy 0.8125. Test evaluation logs accuracy 0.9231 and loss 0.2509. The recorded test report contains 234 normal and 390 pneumonia examples. Reported numbers are not newly measured results.

## Reproduction requirements

- Acquire the dataset from its authorized distributor; do not commit images or credentials.
- Record Python, TensorFlow and package versions, random seeds and hardware.
- Verify label-to-index mapping and sample counts before evaluation.
- Preserve the rescaling baseline; evaluate VGG16-specific preprocessing separately.
- Check duplicate images and patient-level partition integrity where identifiers permit.
- Retain the held-out test set for final evaluation; choose settings using validation data.
- Save training history, model configuration and evaluation artifacts with run identifiers.
- Test report generation using synthetic fixtures before running with the real dataset.

## Verification status

Notebook code and recorded text outputs were inspected. No dataset download, model training, image inference, performance benchmark or clinical evaluation was performed. No new accuracy claim is made.
