# Contributing

Read the [research workflow](docs/RESEARCH.md) and [license scope](LICENSE_SCOPE.md).
This release is for local research, not clinical use.

Run `PYTHONPATH=scripts python -m unittest discover -s tests -v` on POSIX
(on PowerShell, set `$env:PYTHONPATH = "scripts"` first) and
`python -m compileall -q scripts tests`. Add generated test fixtures for
behavioral changes. Do not include patient data, datasets, trained weights,
credentials, the original notebook or its historical output.

When opening a pull request on the repository, describe the change,
verification performed and remaining limitations. New research results
require a documented split, preprocessing, seed, checkpoint selection and
held-out evaluation. Avoid clinical claims.
