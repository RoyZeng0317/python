import matplotlib as mpl, matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

mpl.rcParams['font.sans-serif'] = ['Microsoft JhengHei']

data, _ = make_blobs(
    n_samples=100, centers=3, cluster_std=50, center_box=(0, 500), random_state=10
)
initial_centers = data[[0, 1, 2]]
initial_groups = np.linalg.norm(data[:, None] - initial_centers, axis=2).argmin(axis=1)
model = KMeans(n_clusters=3, init=initial_centers, n_init=1, random_state=10).fit(data)

fig, axes = plt.subplots(1, 2, figsize=(10, 5))
for ax, groups, centers, title in (
    (axes[0], initial_groups, initial_centers, 'K-means 初始分群'),
    (axes[1], model.labels_, model.cluster_centers_, 'K-means 分群結果')
):
    for point, center in zip(data, centers[groups]):
        ax.plot([point[0], center[0]], [point[1], center[1]], color='gray', linewidth=0.7)
    ax.scatter(data[:, 0], data[:, 1], c=groups, cmap='viridis', marker='o')
    ax.scatter(centers[:, 0], centers[:, 1], marker='*', s=180, c='red')
    ax.set(xlim=(0, 500), ylim=(0, 500), title=title)

plt.tight_layout()
plt.show()
