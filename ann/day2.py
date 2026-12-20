import numpy as np
X = np.array([[2, 3]])

W = np.array([
    [0.5, 0.2],
    [0.3, 0.7],
    [0.8, 0.4]
])
b = np.array([[1, 0.5, 0.2]])

Z = np.dot(X, W.T) + b

A = 1 / (1 + np.exp(-Z))

print("Z:", Z)
print("A:", A)