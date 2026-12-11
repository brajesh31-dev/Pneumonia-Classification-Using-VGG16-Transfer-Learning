# Workflows

| Workflow | Trigger | Purpose |
| --- | --- | --- |
| Research checks | Push to main, PR, manual | Python compilation, five helper tests, notebook/history structure, JavaScript syntax |
| GitHub Pages research showcase | Push to main, manual | Prepare a static artifact, deploy and verify the live site in desktop and mobile Chromium |
| CodeQL research source analysis | Push to main, PR, manual | Python and JavaScript static analysis |
| Research dependency compatibility | Requirements/training/workflow changes on main or PR, manual | Install requirements, pip check, synthetic image loading and random-weight VGG16 forward pass |
| Dependabot | Weekly | Propose pip and Actions updates |

The browser verification runner uses Ubuntu 24.04 and installs Chromium without a system package upgrade to avoid the third-party apt repository failure observed in run 48837625975.

Use the run associated with the exact reviewed commit. The dependency workflow checks only a synthetic experiment on Python 3.11, not real-data training or clinical validity. Review update PR compatibility, native security alerts and release permissions separately. A green workflow is not a guarantee of zero security findings.

The Pages site does not accept medical images or perform inference. No workflow downloads the chest X-ray dataset.
