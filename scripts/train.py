"""Train a local VGG16 research experiment; no clinical inference service."""
import argparse
import csv
import json
from pathlib import Path
from dataset_audit import audit


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('dataset', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--epochs', type=int, default=30)
    p.add_argument('--batch-size', type=int, default=32)
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--preprocessing', choices=('baseline', 'vgg16'), default='baseline')
    weights = p.add_mutually_exclusive_group(required=True)
    weights.add_argument('--imagenet', action='store_true', help='Allow Keras to obtain pretrained weights')
    weights.add_argument('--weights', type=Path, help='Trusted local VGG16 no-top weights')
    weights.add_argument('--random-weights', action='store_true', help='Smoke experiment only, not transfer learning')
    args = p.parse_args()
    if args.epochs < 1 or args.batch_size < 1:
        p.error('epochs and batch-size must be positive')
    report = audit(args.dataset)
    if any(report[k] for k in ('missing_directories', 'empty_classes', 'cross_split_exact_duplicate_groups',
                               'conflicting_label_exact_duplicate_groups', 'skipped_symlinks')):
        p.error('Dataset integrity audit failed; run dataset_audit.py for details')
    if args.output.exists():
        p.error('Output directory must not exist; preserve previous experiments')

    import tensorflow as tf
    import numpy as np
    from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, average_precision_score
    from tensorflow.keras.preprocessing.image import ImageDataGenerator

    tf.keras.utils.set_random_seed(args.seed)
    tf.config.experimental.enable_op_determinism()
    opts = ({'rescale': 1.0 / 255} if args.preprocessing == 'baseline'
            else {'preprocessing_function': tf.keras.applications.vgg16.preprocess_input})
    train_gen = ImageDataGenerator(**opts, rotation_range=20, zoom_range=0.2, horizontal_flip=True)
    eval_gen = ImageDataGenerator(**opts)
    common = dict(target_size=(224, 224), batch_size=args.batch_size, class_mode='binary',
                  classes=['NORMAL', 'PNEUMONIA'], color_mode='rgb', seed=args.seed)
    train = train_gen.flow_from_directory(args.dataset / 'train', shuffle=True, **common)
    val = eval_gen.flow_from_directory(args.dataset / 'val', shuffle=False, **common)
    test = eval_gen.flow_from_directory(args.dataset / 'test', shuffle=False, **common)
    if not all(x.samples for x in (train, val, test)):
        p.error('Empty image generator')
    base = tf.keras.applications.VGG16(include_top=False, input_shape=(224, 224, 3),
                                      weights='imagenet' if args.imagenet else None)
    if args.weights:
        base.load_weights(str(args.weights))
    base.trainable = False
    x = tf.keras.layers.Flatten()(base.output)
    x = tf.keras.layers.Dense(512, activation='relu')(x)
    x = tf.keras.layers.Dropout(0.5)(x)
    model = tf.keras.Model(base.input, tf.keras.layers.Dense(1, activation='sigmoid')(x))
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001),
                  loss='binary_crossentropy', metrics=['accuracy'])
    args.output.mkdir(parents=True)
    run = {'tensorflow': tf.__version__, 'numpy': np.__version__, 'seed': args.seed,
           'preprocessing': args.preprocessing, 'epochs_requested': args.epochs,
           'batch_size': args.batch_size, 'weight_source': 'imagenet' if args.imagenet else
           ('local' if args.weights else 'random'), 'class_indices': train.class_indices,
           'dataset_audit': report, 'threshold': 0.5, 'comparison': '>'}
    (args.output / 'run.json').write_text(json.dumps(run, indent=2))
    callbacks = [
        tf.keras.callbacks.ModelCheckpoint(str(args.output / 'best.keras'), monitor='val_loss', save_best_only=True),
        tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
        tf.keras.callbacks.CSVLogger(str(args.output / 'history.csv')),
        tf.keras.callbacks.TerminateOnNaN()
    ]
    model.fit(train, validation_data=val, epochs=args.epochs, callbacks=callbacks)
    model = tf.keras.models.load_model(str(args.output / 'best.keras'), safe_mode=True)
    test.reset()
    scores = model.predict(test, verbose=0).ravel()
    if len(scores) != len(test.classes) or not np.isfinite(scores).all():
        raise RuntimeError('Invalid prediction output')
    labels = test.classes
    predicted = (scores > 0.5).astype(int)
    matrix = confusion_matrix(labels, predicted, labels=[0, 1])
    tn, fp, fn, tp = matrix.ravel()
    metrics = {'classification_report': classification_report(labels, predicted, labels=[0, 1],
                target_names=['Normal', 'Pneumonia'], output_dict=True, zero_division=0),
               'confusion_matrix': matrix.tolist(), 'roc_auc': float(roc_auc_score(labels, scores)),
               'average_precision': float(average_precision_score(labels, scores)),
               'sensitivity': float(tp / (tp + fn)), 'specificity': float(tn / (tn + fp))}
    (args.output / 'metrics.json').write_text(json.dumps(metrics, indent=2))
    print('Research run saved locally; not a diagnostic model.')


if __name__ == '__main__':
    main()
