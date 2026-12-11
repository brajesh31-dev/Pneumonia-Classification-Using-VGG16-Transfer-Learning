# Pneumonia Classification Using VGG16 Transfer Learning

**Cleared research code · v1.0.0 · Maintained by Brajesh Kumar**

This distribution contains the independently authored local experiment runner,
dataset layout and duplicate checks, training-history plotting utility, and
tests. The supplied notebook, its historical results, medical images,
datasets, and trained weights are not included. This is not a diagnostic
tool or an inference service. No patient data or clinical performance claim
is part of this release.

## Quick start

Use Python 3.11 or 3.12. The dataset audit and the release's unit tests
use only the Python standard library:

```sh
python scripts/dataset_audit.py --help
python scripts/train.py --help
python scripts/plot_history.py --help
PYTHONPATH=scripts python -m unittest discover -s tests -v
```

See [research workflow and limitations](docs/RESEARCH.md) and the
[license scope](LICENSE_SCOPE.md). The separate live research showcase
and repository default branch are not part of this source distribution.
