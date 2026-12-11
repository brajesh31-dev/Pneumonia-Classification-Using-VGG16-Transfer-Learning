# Testing and verification

## Automated helper tests

Run `PYTHONPATH=scripts python -m unittest discover -s tests -v`. The suite checks expected dataset directories, cross-partition duplicate detection, label conflicts, symbolic-link skipping, recorded epoch loading and malformed CSV input. The CI also compiles Python files, verifies notebook structure and checks dashboard JavaScript syntax.

## Manual and integration checks

Serve the site locally using docs/DEPLOYMENT.md. Confirm accuracy and loss toggle correctly, chart labels update, the data table contains 30 rows, mobile layout has no page-level overflow, keyboard focus is visible, and no external image uploads occur. Test failed CSV loading. Verify the actual Pages deployment separately.

Training validation requires an installed TensorFlow runtime, authorized dataset and compatible compute. Smoke-test using synthetic image directories with random weights, then run the authorized transfer-learning experiment. Record exact environment and outputs. Helper tests do not establish neural-network correctness or accuracy.

## Release evidence

Use the final commit's workflow run and browser verification record. Report failed, skipped, inaccessible or unrun checks explicitly. Do not promote historical notebook metrics as new results.
