import numpy as np, matplotlib.pyplot as plt
from numpy.typing import NDArray
from typing import cast
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler

data, label, centers = cast(
    tuple[NDArray, NDArray, NDArray],
    make_blobs(
    n_samples=200,
    n_features=2,
    centers=2,
    random_state=0,
    return_centers=True
    ),
)
d_sta = StandardScaler().fit_transform(data)    # 標準化
plt.scatter(data[:,0], data[:,1], c=label, cmap='bwr')
plt.grid(True)
plt.show()