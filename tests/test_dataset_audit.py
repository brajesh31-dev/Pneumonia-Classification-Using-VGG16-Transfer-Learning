import tempfile
import unittest
from pathlib import Path
from dataset_audit import audit, SPLITS, CLASSES


class DatasetAuditTests(unittest.TestCase):
    def test_missing_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = audit(tmp)
            self.assertEqual(len(result['missing_directories']), 6)
            self.assertEqual(len(result['empty_classes']), 6)

    def test_duplicate_detection_and_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for split in SPLITS:
                for label in CLASSES:
                    folder = root / split / label
                    folder.mkdir(parents=True)
                    (folder / 'sample.jpg').write_bytes(f'{split}/{label}'.encode())
                    (folder / 'notes.txt').write_text('ignored')
            result = audit(root)
            self.assertEqual(result['counts']['train']['NORMAL'], 1)
            self.assertEqual(result['cross_split_exact_duplicate_groups'], 0)
            self.assertFalse(result['empty_classes'])
            (root / 'test/PNEUMONIA/sample.jpg').write_bytes(b'train/NORMAL')
            result = audit(root)
            self.assertEqual(result['cross_split_exact_duplicate_groups'], 1)
            self.assertEqual(result['conflicting_label_exact_duplicate_groups'], 1)

    def test_symlink_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / 'train/NORMAL'
            folder.mkdir(parents=True)
            target = root / 'outside.jpg'
            target.write_bytes(b'fixture')
            (folder / 'link.jpg').symlink_to(target)
            result = audit(root)
            self.assertEqual(result['skipped_symlinks'], 1)
            self.assertEqual(result['counts']['train']['NORMAL'], 0)


if __name__ == '__main__':
    unittest.main()
