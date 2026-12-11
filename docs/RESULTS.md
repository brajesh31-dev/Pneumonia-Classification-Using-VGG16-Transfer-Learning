# Recorded baseline results

The [epoch history](../results/baseline_history.csv) contains all 30 epoch summaries transcribed from the supplied notebook's saved training log (cell 6, zero-based). These are historical progress-log values, not an independently reproduced training run.

| Metric | Epoch 1 | Epoch 30 |
| --- | ---: | ---: |
| Training accuracy | 0.8972 | 0.9739 |
| Training loss | 0.2476 | 0.0641 |
| Validation accuracy | 0.7500 | 0.8125 |
| Validation loss | 0.5619 | 0.2609 |

The highest logged training accuracy is 0.9770 at epoch 27. The highest validation accuracy is 0.9375 at epochs 19 and 22. The lowest validation loss is 0.1882 at epoch 19. These extrema are descriptive, not evidence of a saved best checkpoint. With only 16 validation images, one changed classification shifts accuracy by 6.25 percentage points. Validation fluctuations should therefore not be overinterpreted.

The test evaluation progress log reports accuracy 0.9231 and loss 0.2509; the notebook prints test accuracy rounded to 0.92. The separate classification report rounds overall accuracy to 0.92 as well. Raw predictions are not supplied, so exact confusion-matrix counts and additional metrics should not be inferred from rounded report values.

## Reuse

The CSV contains aggregate statistics only, with no image pixels, patient identifiers or model weights. It can be plotted using any CSV-compatible charting tool. A new experiment should save full-precision history, environment details and held-out predictions locally, with dataset and checkpoint identifiers. Do not replace this historical record with results from another run.

## Limitations

No patient-level split verification, external evaluation, calibration or clinical validation has been performed. The data itself is not available in the archive. No model has been retrained as part of this documentation phase.
