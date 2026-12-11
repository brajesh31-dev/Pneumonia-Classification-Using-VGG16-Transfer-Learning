# Mandatory final release gate

A release is permitted only after the applicable checks below are verified on the exact final main commit. Record evidence and explicitly identify unavailable checks rather than marking them passed.

## Source and documentation

- [ ] Source and output redistribution rights cleared; required notices retained.
- [ ] MIT licensing scope accurate; no dataset or pretrained-weight relicensing.
- [ ] README and detailed technical documentation match implemented functionality.
- [ ] No secrets, personal images, generated model artifacts or unnecessary files published.

## Engineering and deployment

- [ ] Required unit, integration, lint and build checks passing.
- [ ] Model training and evaluation claims supported by actual evidence or clearly labeled historical logs.
- [ ] Pages build and deployment successful on final commit.
- [ ] Desktop and mobile browser verification completed.
- [ ] No unsupported medical or live inference claims.

## GitHub hygiene

- [ ] Inspect every open pull request against its latest head; merge only compatible and verified changes.
- [ ] Close superseded or incompatible automated PRs with documented reasons.
- [ ] Review CodeQL, dependency and secret-scanning findings; remediate or document justified exceptions.
- [ ] Inspect all branches for unique work; preserve or integrate unique commits before deletion.
- [ ] Retain only main after safe cleanup.
- [ ] Recheck workflow results and live Pages on the final SHA.
- [ ] Verify About, topics and homepage.
- [ ] Create release notes and publish an appropriate tag only after all release blockers are cleared.

Initial repository inspection found main as the sole branch and zero open PRs. Security and final workflow checks have not yet been verified. Repeat the inspection immediately before release.
