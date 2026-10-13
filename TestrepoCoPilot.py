"""
Copilot Features Testing Repository

A comprehensive repository for exploring and testing various Copilot functionalities.
"""

import numpy as np
import subprocess

# Clear terminal
subprocess.run('clear', shell=True)

# Vector v1 - 1D array
v1 = np.arange(100, 700, 100)

# Voeg dimensie toe aan v1 - reshape naar 2D
v1_2d = v1[np.newaxis, :]  # of v1.reshape(1, -1)

# Matrix m2 - via np.vstack() (vertical stack)
# vstack stapelt arrays verticaal (onder elkaar)
# wat de code hieronder betreft, ik wil deze aanpassen zodat ik 1000 rijen heb waar ik telkens 1 bijtel
m2 = np.vstack([
    v1_2d + i for i in range(0, 1001)
])
print (locals() is globals())
# Prints
print("v1 (origineel):")
print("  shape:", v1.shape)
print("  dimensie:", v1.ndim)
print(v1)

print("\nv1 na dimensie-uitbreiding:")
print("  shape:", v1_2d.shape)
print("  dimensie:", v1_2d.ndim)
print(v1_2d)

print("\nm2:")
print("  shape:", m2.shape)
print("  dimensie:", m2.ndim)
print(m2)

# 3D Tensor via Broadcasting - maak drie arrays met shapes (1001,1,1), (1,1001,1), (1,1,1001)
# Deze arrays kunnen via broadcasting als een (1001,1001,1001) tensor samenwerken zonder al het geheugen
x = np.arange(0, 1001).reshape(1001, 1, 1)
y = np.arange(10000, 11001).reshape(1, 1001, 1)
z = np.arange(100000, 101001).reshape(1, 1, 1001)

# Prints voor x, y, z
print("\nx:")
print("  shape:", x.shape)
print("  dimensie:", x.ndim)
print(x)

print("\ny:")
print("  shape:", y.shape)
print("  dimensie:", y.ndim)
print(y)

print("\nz:")
print("  shape:", z.shape)
print("  dimensie:", z.ndim)
print(z)

# Broadcasting voorbeeld: optellen van x + y + z
# NumPy breidt automatisch uit naar (1001,1001,1001) zonder alles in geheugen op te slaan
t3_broadcast = x + y + z

print("\nBroadcasting voorbeeld: x + y + z")
print("  resultaat shape:", t3_broadcast.shape)
print("  resultaat dimensie:", t3_broadcast.ndim)
print("  geheugen bespaard: 3 kleine arrays in plaats van 1 miljard getallen!")
print(t3_broadcast)
