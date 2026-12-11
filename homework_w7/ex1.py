import numpy as np

scores = np.array([[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]], dtype=float)

print("Exercise 1: Score array")
print("Shape:", scores.shape)
print("Dimensions:", scores.ndim)
print("Number of elements:", scores.size)
print("Git scores:", scores[:, 1])
