# Local research workflow and limitations

The audit utility expects train, val and test partitions, each with NORMAL
and PNEUMONIA class directories. It finds missing or empty folders,
skipped symlinks and exact-byte duplicates. Exact-byte checks alone do not
establish patient independence, exclude near duplicates or verify clinical
labels. Use only data expressly authorized for your local research; no data
or weights are included.

The experiment runner uses a frozen VGG16 feature extractor, an independently
configurable classification head, recorded random seed, validation-loss
checkpoint selection and held-out aggregate evaluation. Comparing normalization
options is an experiment design choice, not an established improvement. Set
aside an independent test partition and do not use it to choose settings.
Nothing in this package establishes medical validity or accuracy for a
clinical population, and the tools should not be used for diagnosis or treatment.

The plotting command accepts a CSV from your own authorized experiment with
the columns epoch, accuracy, val_accuracy, loss and val_loss. No historical
observations are packaged or used as test fixtures.
