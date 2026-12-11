import tempfile
import unittest
from pathlib import Path
from plot_history import load_history


class HistoryTests(unittest.TestCase):
    def test_fictional_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fictional.csv"
            path.write_text("epoch,accuracy,val_accuracy,loss,val_loss\n"
                            "1,0.2,0.3,1.4,1.5\n"
                            "2,0.4,0.5,1.1,1.2\n")
            result = load_history(path)
            self.assertEqual(result["epoch"], [1.0, 2.0])
            self.assertEqual(result["val_loss"], [1.5, 1.2])

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "invalid.csv"
            path.write_text("epoch,accuracy\n1,0.2\n")
            with self.assertRaises(ValueError):
                load_history(path)
