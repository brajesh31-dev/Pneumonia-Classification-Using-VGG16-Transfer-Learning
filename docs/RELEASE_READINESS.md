# Release readiness and outstanding checks

## Verified evidence

- Research checks and CodeQL passed on ca12c4154f0a44084072af5ae2a0a84d9c07f675 (runs 48836875100 and 48836874864).
- Pages was enabled after the initial configuration error. Run 48836874964 succeeded on attempt 2. A subsequent deployment on 8589e381b49bb0c1920333e03c4e2bfeb6f145bf also succeeded (run 48837376299).
- PR #2 setup-python v7 was merged after its research check passed.
- PR #3 checkout v7 was merged after research checks and CodeQL passed on 6040fea2e8e4e38785bde7de1ab6c02ce9b638eb.
- PR #7 seaborn was closed after reviewing the single lower-bound change: the current range already admits 0.13.2. This does not dismiss security alerts.
- Original ZIP training and test progress logs were rechecked: 30 epoch summaries, test accuracy 0.9231 and loss 0.2509. These remain historical results.

## Additional verification

The new Research dependency compatibility workflow installs requirements, runs pip check and checks a random-weight VGG16 forward pass on a synthetic array. It does not train on the dataset. The Pages workflow now includes a Chromium verification job for the public research showcase at 1440x900 and 390x844. It checks HTTP success, graph toggles, accessible data table, overflow and page errors. New checks must complete successfully before being marked passed.

## Dependency review

PRs #1, #4 and #5 change Pages actions; validate actual deployment before accepting updates. PRs #6 and #8 change TensorFlow and NumPy ranges; require dependency resolution and compatibility checks on their current revisions. PR #9 raises the JupyterLab minimum to a release whose notes describe security patches: prioritize review and verify package compatibility. PR #10 changes Pillow to a new major version; verify compatibility. Do not treat the lightweight helper CI alone as sufficient evidence for dependency upgrades.

## Remaining administrative and release gates

1. Verify current main's Pages deployment and live Chromium checks.
2. Update About to accurately describe historical VGG16 results and static showcase; do not advertise Grad-CAM or live inference. Set relevant topics and homepage.
3. Review native CodeQL, dependency and secret-scanning alerts; fix or document findings.
4. Resolve remaining dependency PRs, preserving any unique work and retaining only main after safe branch cleanup.
5. Confirm source-license scope before releasing the supplied notebook. The root MIT license is scoped as described in LICENSE_SCOPE.md.
6. Publish only after the required final-commit checks and release gates are satisfied.

The connected GitHub tools do not expose settings mutation, native alert listing, branch deletion or release publication. No real-data TensorFlow training or clinical validation has been performed. The showcase presents historical aggregate results only.
