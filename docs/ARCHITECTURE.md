# Architecture and repository design

The project retains the supplied VGG16 notebook as a historical experiment. New scripts provide an independent configurable workflow rather than silently rewriting the archived evidence.

```mermaid
flowchart TD
  A[Local dataset] --> B[Integrity audit]
  B --> C[Train and validation generators]
  C --> D[Frozen VGG16]
  D --> E[Flatten, Dense, Dropout, sigmoid]
  E --> F[Validation loss checkpoint]
  F --> G[Held-out test evaluation]
  G --> H[Local aggregate metrics]
  I[Historical notebook logs] --> J[CSV]
  J --> K[Static research showcase]
```

The dataset remains local. Training is an explicit CLI operation and may download ImageNet weights only when requested. Evaluation uses the saved checkpoint and ordered labels. The Pages site is a separate static visual presentation of historical aggregate results, not a hosted model. No backend, personal-image submission or clinical integration is necessary.

## Boundaries

- configs/baseline.json describes the historical experiment.
- notebooks/ preserves the supplied baseline code with outputs cleared.
- scripts/ contains the local audit, training and history visualization utilities.
- results/ contains historical aggregate metrics.
- tests/ verifies helper functions without medical images.
- site/ is a static, research-only presentation.
- docs/ describes operation, limitations and release requirements.

Future explanation work may investigate Grad-CAM using a verified trained checkpoint; no heatmap or diagnostic explanation is fabricated here.
