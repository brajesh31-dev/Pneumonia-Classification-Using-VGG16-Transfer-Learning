"""Inspect local chest X-ray split structure without loading or transmitting images."""
import argparse
import hashlib
import json
from pathlib import Path

SPLITS = ('train', 'val', 'test')
CLASSES = ('NORMAL', 'PNEUMONIA')
EXTENSIONS = {'.jpg', '.jpeg', '.png'}


def audit(root):
    root = Path(root)
    counts = {}
    missing = []
    fingerprints = {}
    skipped_symlinks = 0
    for split in SPLITS:
        counts[split] = {}
        for label in CLASSES:
            folder = root / split / label
            counts[split][label] = 0
            if folder.is_symlink() or folder.parent.is_symlink() or not folder.is_dir():
                missing.append(f'{split}/{label}')
                continue
            for path in sorted(folder.iterdir()):
                if path.is_symlink():
                    skipped_symlinks += 1
                    continue
                if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
                    continue
                counts[split][label] += 1
                with path.open('rb') as stream:
                    digest = hashlib.file_digest(stream, 'sha256').hexdigest()
                fingerprints.setdefault(digest, []).append((split, label))
    cross_split_groups = sum(len({s for s, _ in group}) > 1 for group in fingerprints.values())
    conflicting_label_groups = sum(len({label for _, label in group}) > 1 for group in fingerprints.values())
    return {'counts': counts, 'missing_directories': missing,
            'empty_classes': [f'{s}/{c}' for s in SPLITS for c in CLASSES if not counts[s][c]],
            'cross_split_exact_duplicate_groups': cross_split_groups,
            'conflicting_label_exact_duplicate_groups': conflicting_label_groups,
            'skipped_symlinks': skipped_symlinks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    result = audit(args.root)
    print(json.dumps(result, indent=2))
    return int(bool(result['missing_directories'] or result['empty_classes'] or
                    result['cross_split_exact_duplicate_groups'] or
                    result['conflicting_label_exact_duplicate_groups'] or result['skipped_symlinks']))


if __name__ == '__main__':
    raise SystemExit(main())
