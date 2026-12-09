import torch

def grad_wss(w_list, x_list):
    """Build w (requires_grad) and x from lists, compute
    loss = 0.5 * sum((w * x)**2), backward, return w.grad
    as a list of floats rounded to 4 decimals.
    """

    w = torch.tensor(w_list, dtype=torch.float32, requires_grad=True)
    x = torch.tensor(x_list, dtype=torch.float32)

    L = 0.5 * ((w * x) ** 2).sum()
    L.backward()
    return [round(float(g), 4) for g in w.grad]
    # TODO
    pass
