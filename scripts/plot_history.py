"""Plot historical or new Keras training history without training a model."""
import argparse
import csv
from pathlib import Path


def load_history(path):
    with Path(path).open(newline='', encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle))
    keys = ('epoch', 'accuracy', 'val_accuracy', 'loss', 'val_loss')
    if not rows or any(k not in rows[0] for k in keys):
        raise ValueError('Missing training history columns')
    data = {k: [float(row[k]) for row in rows] for k in keys}
    if any(b <= a for a, b in zip(data['epoch'], data['epoch'][1:])):
        raise ValueError('Epochs must be strictly increasing')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('history', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    data = load_history(args.history)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4), layout='constrained')
    for ax, metric in zip(axes, ('accuracy', 'loss')):
        ax.plot(data['epoch'], data[metric], label='Training')
        ax.plot(data['epoch'], data['val_' + metric], label='Validation')
        ax.set(xlabel='Logged epoch', ylabel=metric.title(), title=metric.title())
        ax.legend()
        ax.grid(alpha=0.2)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=160)
    plt.close(fig)


if __name__ == '__main__':
    main()
