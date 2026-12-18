import numpy as np
from numpy.typing import NDArray
from typing import cast
from sklearn.datasets import make_blobs

data, label, centers = cast(
    tuple[NDArray, NDArray, NDArray],
    make_blobs(
    n_samples=5,
    n_features=2,
    centers=2,
    random_state=0,
    return_centers=True
    ),
)

print(data)
print(f" tpyes: {label}")