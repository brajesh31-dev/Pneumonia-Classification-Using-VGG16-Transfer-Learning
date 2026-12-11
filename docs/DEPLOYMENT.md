# GitHub Pages deployment

The repository includes a static research showcase in site/. It presents recorded aggregate results, interactive training curves, the VGG16 architecture and limitations. It does not accept images or provide predictions. The original dataset and model are not required for the site.

## Local preview

Copy results/baseline_history.csv into site/baseline_history.csv for local preview, then run python -m http.server 8000 --directory site and visit http://localhost:8000. Delete the copied file afterward. Do not commit personal images or model artifacts.

## GitHub Pages

In repository Settings → Pages choose GitHub Actions as the source. Run the GitHub Pages research showcase workflow. The build copies the historical CSV into the static artifact and deploys it using the Pages environment. Verify the deployment on desktop and mobile, the chart metric buttons, keyboard focus, accessible data table and browser console. The workflow configuration is not evidence of a successful deployment.

Expected project URL: https://brajesh31-dev.github.io/Pneumonia-Classification-Using-VGG16-Transfer-Learning/ . Confirm availability before advertising it as live.
