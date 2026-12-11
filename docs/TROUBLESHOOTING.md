# Troubleshooting

| Symptom | Investigation |
| --- | --- |
| Missing class folder | Verify train, val and test contain uppercase NORMAL and PNEUMONIA folders. |
| Duplicate audit fails | Investigate exact duplicates and split provenance; do not blindly delete medical data. |
| TensorFlow import fails | Use a supported Python environment and inspect resolved package versions. |
| Checkpoint absent | Check validation loss, training termination and output directory permissions. |
| Weight download fails | Use authorized trusted local VGG16 no-top weights or explicitly permit ImageNet download. |
| Chart is blank | Serve via HTTP and copy the historical CSV into site/ before preview. |
| Pages workflow fails | Confirm Settings → Pages uses GitHub Actions and inspect the failing job. |

A training or deployment failure is not a successful experiment. Record errors and rerun checks after a targeted fix.
