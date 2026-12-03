import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    weights = initial_weights.astype(float).copy()
    bias = float(initial_bias)
    mse_values = []
    n_samples = len(features)

    for _ in range(epochs):
        z = np.dot(features, weights) + bias
        predictions = 1 / (1 + np.exp(-z))

        error = predictions - labels
        mse = np.mean(error ** 2)
        mse_values.append(round(float(mse), 4))

        d_loss_d_z = 2 * error * predictions * (1 - predictions)

        grad_weights = np.dot(features.T, d_loss_d_z) / n_samples
        grad_bias = np.mean(d_loss_d_z)

        weights -= learning_rate * grad_weights
        bias -= learning_rate * grad_bias

    updated_weights = np.round(weights, 4)
    updated_bias = np.round(bias, 4)
    # Your code here
    return updated_weights, updated_bias, mse_values