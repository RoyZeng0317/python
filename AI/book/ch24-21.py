import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn import cluster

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