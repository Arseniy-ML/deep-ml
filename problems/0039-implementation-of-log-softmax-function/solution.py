import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    shifted_scores = scores - np.max(scores, axis=-1, keepdims=True) 

    log_sum_exp = np.log(np.sum(np.exp(shifted_scores), axis=-1, keepdims=True))

    return shifted_scores - log_sum_exp
    pass