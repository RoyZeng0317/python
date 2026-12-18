import matplotlib as mpl, matplotlib.pyplot as plt
from sklearn import datasets
from sklearn import cluster
from matplotlib.font_manager import FontManager

mpl.rcParams['font.sans-serif'] = ['Microsoft JhengHei']

# create the 300 dot
data, label = datasets.make_blobs(
    n_samples=300,
    n_features=2,
    centers=3,
    random_state=10
)

e = cluster.KMeans(n_clusters=3)
e.fit(data)
print(e.labels_)
print(e.cluster_centers_)
# draw the data
plt.scatter(data[:, 0], data[:, 1], marker='o', c=e.labels_)
plt.scatter(e.cluster_centers_[:, 0], e.cluster_centers_[:, 1],marker='*', color='red')
plt.title("K-means clustering", fontsize=16)
plt.show()