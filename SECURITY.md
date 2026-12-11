# Security policy

## Scope

This repository contains local research scripts, a historical notebook and a static Pages showcase. It does not host medical-image processing or patient accounts. No clinical use is supported.

## Reporting

Use GitHub's private vulnerability reporting if enabled. If unavailable, contact the repository maintainer through a private channel. Include the affected version or commit, impact, a minimal synthetic reproduction, and mitigation suggestions. Do not put secrets, medical images or identifying data in public issues.

## Handling and prevention

Keep Kaggle tokens and environment files local. Do not run untrusted notebooks or load arbitrary checkpoints. Review dependency updates and workflow permissions, and verify security fixes using non-sensitive fixtures. If a credential is exposed, revoke it rather than merely deleting the file. Do not silently suppress findings. Review dependency, code and secret scanning before release; configuration alone is not proof of a clean scan.

No service uptime, response deadline, medical safety certification or vulnerability-free guarantee is implied.
