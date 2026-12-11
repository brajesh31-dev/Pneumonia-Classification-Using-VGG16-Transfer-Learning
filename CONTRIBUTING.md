# Contributing

This repository is a research project, not a diagnostic tool. Contributions should preserve the historical VGG16 baseline and keep new experiments distinguishable.

## Development

1. Read docs/ARCHITECTURE.md, docs/TRAINING.md and LICENSE_SCOPE.md.
2. Use a clean Python environment. Run PYTHONPATH=scripts python -m unittest discover -s tests -v (PowerShell: set $env:PYTHONPATH to scripts first).
3. Run python -m compileall -q scripts tests and node --check site/app.js.
4. For website changes, follow docs/DEPLOYMENT.md to serve the static site locally.

## Change requirements

Keep commits focused and explain why a change is needed. Include synthetic regression fixtures for new utilities. Do not commit dataset files, credentials, weights, image outputs or patient data. Do not overwrite historical metrics with another run. New model results require a documented dataset split, preprocessing, seed, checkpoint selection and held-out evaluation. Explain validation limitations rather than claiming clinical performance.

Submit a pull request with a summary, checks performed, limitations and relevant licensing information. Changes should pass CI before merging. For dependency updates, verify compatibility; do not merge solely because a bot opened the request. Ensure all contributions are authorized for the applicable license.
