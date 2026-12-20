import numpy as np


X = np.array([2, 3])


W = np.array([0.5, 0.2])


b = 1


z = np.dot(X, W) + b


a = 1 / (1 + np.exp(-z))

print("Weighted sum:", z)
print("Neuron output:", a)