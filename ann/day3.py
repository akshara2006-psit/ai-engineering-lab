
import numpy as np
X = np.array([[2, 3]])

W1 = np.array([
    [0.5, 0.2],
    [0.3, 0.7],
    [0.8, 0.4]
])

b1 = np.array([[1, 0.5, 0.2]])

# Output layer: 1 neuron
W2 = np.array([
    [0.6, 0.9, 0.3]
])

b2 = np.array([[0.5]])
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

Z1 = np.dot(X, W1.T) + b1
A1 = sigmoid(Z1)

Z2 = np.dot(A1, W2.T) + b2
A2 = sigmoid(Z2)

print("Hidden layer output:", A1)
print("Final prediction:", A2)
