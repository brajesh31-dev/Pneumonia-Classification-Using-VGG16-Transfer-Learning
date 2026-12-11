# Workflows

| Workflow | Trigger | Purpose |
| --- | --- | --- |
| Research checks | Push to main, PR, manual | Python compilation, five helper tests, notebook and history structure, JavaScript syntax |
| GitHub Pages research showcase | Site/history changes on main, manual | Prepare a static artifact and deploy through the Pages environment |
| CodeQL research source analysis | Push to main, PR, manual | Python and JavaScript static analysis |
| Dependabot | Weekly | Propose pip and Actions dependency updates |

Use the run associated with the exact reviewed commit. Review update PR compatibility, security alerts and release permissions separately. A green workflow does not prove medical model validity. No workflow downloads the dataset or performs real-image model training.
