import numpy as np
from sklearn import preprocessing

x = np.array([[3.0, -2.0, 49.0],
              [3.0, 0.5, 520.0],
              [1.0, 2.0, -443.0]])
x_scaled = preprocessing.scale(x)
print(x_scaled)