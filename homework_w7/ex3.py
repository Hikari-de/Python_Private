import numpy as np

celsius = np.array([25, 27, 26, 30, 28, 24, 29])
fahrenheit = celsius * 9 / 5 + 32

print("Exercise 3: Temperature conversion")
print("Celsius:", celsius)
print("Average (C):", celsius.mean())
print("Minimum (C):", celsius.min())
print("Maximum (C):", celsius.max())
print("Fahrenheit:", fahrenheit)
print("Number of elements:", fahrenheit.size)
