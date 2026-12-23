import torch

def dropout(x: torch.Tensor, p: float, training: bool) -> torch.Tensor:
    if p < 0 or  p > 1:
        raise ValueError

    if not training or p ==0:
        return x

    if p ==1:
        return torch.zeros_like(x)

    keep = torch.rand_like(x) > p
    mask = keep.to(x.dtype)

    return mask * x / (1 - p)
