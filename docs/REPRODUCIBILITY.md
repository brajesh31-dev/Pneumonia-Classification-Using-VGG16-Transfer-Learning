# Reproducibility and dataset integrity

The source notebook is a VGG16 transfer-learning experiment. Its recorded configuration is transcribed into [baseline.json](../configs/baseline.json) for reference; this file is not a runnable training configuration. No random seed or complete dependency lock was recorded.

## Local dataset preparation

Obtain the dataset through its authorized distributor. Never commit the downloaded archive, images, credentials or trained weights. Arrange the three partitions as train, val and test, each containing NORMAL and PNEUMONIA directories.

Run the newly written dataset audit using Python 3.11 or newer:

```sh
python scripts/dataset_audit.py /path/to/chest_xray
```

The command reports counts, missing directories, empty classes, exact-byte duplicate groups crossing partitions, conflicting labels for duplicate files and skipped symlinks. It returns nonzero if any of those checks fail. It scans only immediate image-extension files within expected class directories. It does not decode images, detect near-duplicates, establish patient independence or verify diagnostic labels. It prints aggregate counts, not image names or hashes, and uses no network.

## Tests

On a POSIX shell:

```sh
PYTHONPATH=scripts python -m unittest discover -s tests -v
```

On PowerShell:

```powershell
$env:PYTHONPATH = "scripts"
python -m unittest discover -s tests -v
```

Three unit tests passed locally on synthetic byte fixtures: missing layout, duplicate counts and conflicting labels, and symlink skipping. These tests do not train or evaluate a neural network.

## Experiment comparison plan

Preserve the recorded rescaling baseline and compare a separately configured VGG16 preprocessing experiment. Record dependency versions, random seed, split manifest, checkpoint selection and evaluation outputs. A 16-image validation set is too limited for strong model-selection claims. Check patient grouping and duplicate images before constructing any replacement validation split; do not use the test set for tuning.

The baseline notebook code is published with stored outputs cleared; original image outputs remain unpublished. No dataset, weights or live inference are available here.
