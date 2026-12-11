import tempfile
import unittest
from pathlib import Path
from plot_history import load_history


class HistoryTests(unittest.TestCase):
    def test_recorded_history(self):
        root = Path(__file__).resolve().parents[1]
        data = load_history(root / 'results/baseline_history.csv')
        self.assertEqual(len(data['epoch']), 30)
        self.assertAlmostEqual(data['accuracy'][-1], 0.9739)
        self.assertAlmostEqual(max(data['val_accuracy']), 0.9375)

    def test_reject_missing_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'bad.csv'
            path.write_text('epoch,accuracy\n1,0.9\n')
            with self.assertRaises(ValueError):
                load_history(path)
