import numpy as np

# Vectoren
v1 = np.arange(100, 700, 100)
v2 = np.arange(1000, 7000, 1000)
v3 = np.arange(10000, 70000, 10000)

# Matrix met v1 en v2
m2 = np.array([v1, v2, v3])


# 3D-tensor
t3 = np.array([
    [v1, v2, v3],
    [v1+1, v2+1, v3+1]
])

# Controle
print("v1:")
print("  shape:", v1.shape)
print("  dimensie:", v1.ndim)
print(v1)

print("\nm2:")
print("  shape:", m2.shape)
print("  dimensie:", m2.ndim)
print(m2)

print("\nt3:")
print("  shape:", t3.shape)
print("  dimensie:", t3.ndim)
print(t3)