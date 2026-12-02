import numpy as np


def adaboost_fit(X, y, n_clf):
    n_samples, n_features = np.shape(X)
    w = np.full(n_samples, (1 / n_samples))
    clfs = []

    for _ in range(n_clf):
        best_error = float('inf')
        best_clf = {}

        for feature_idx in range(n_features):
            X_column = X[:, feature_idx]
            thresholds = np.unique(X_column)

            for threshold in thresholds:
                polarity = 1
                predictions = np.where(X_column >= threshold, 1, -1)

                error = np.sum(w[predictions != y])

                if error > 0.5:
                    polarity = -1
                    error = 1 - error

                if error < best_error:
                    best_error = error
                    best_clf = {
                        'polarity': polarity,
                        'threshold': threshold,
                        'feature_index': feature_idx,
                    }

        eps = 1e-10
        alpha = 0.5 * np.log((1 - best_error) / (best_error + eps))
        best_clf['alpha'] = alpha

        best_col = X[:, best_clf['feature_index']]
        best_preds = best_clf['polarity'] * np.where(
            best_col >= best_clf['threshold'], 1, -1
        )

        w = w * np.exp(-alpha * y * best_preds)
        w = w / np.sum(w)
        clfs.append(best_clf)

    return clfs
