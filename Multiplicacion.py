import numpy as np

print("=== MULTIPLICACIÓN DE MATRICES ===")

# 🔹 EJERCICIO 1
A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])

print("\n=== EJERCICIO 1 ===")
print("Matriz A:\n", A)
print("Matriz B:\n", B)

print("\nProcedimiento:")
print("Fila 1 · Columna 1: (1*2) + (2*1) =", 1*2 + 2*1)
print("Fila 1 · Columna 2: (1*0) + (2*2) =", 1*0 + 2*2)
print("Fila 2 · Columna 1: (3*2) + (4*1) =", 3*2 + 4*1)
print("Fila 2 · Columna 2: (3*0) + (4*2) =", 3*0 + 4*2)

print("\nResultado:")
print(np.dot(A, B))


# 🔹 EJERCICIO 2
C = np.array([[0, 1], [2, 3]])
D = np.array([[1, 2], [3, 4]])

print("\n=== EJERCICIO 2 ===")
print("Matriz C:\n", C)
print("Matriz D:\n", D)

print("\nProcedimiento:")
print("Fila 1 · Columna 1: (0*1) + (1*3) =", 0*1 + 1*3)
print("Fila 1 · Columna 2: (0*2) + (1*4) =", 0*2 + 1*4)
print("Fila 2 · Columna 1: (2*1) + (3*3) =", 2*1 + 3*3)
print("Fila 2 · Columna 2: (2*2) + (3*4) =", 2*2 + 3*4)

print("\nResultado:")
print(np.dot(C, D))


# 🔹 EJERCICIO 3
E = np.array([[1, 0], [0, 1]])
F = np.array([[5, 6], [7, 8]])

print("\n=== EJERCICIO 3 ===")
print("Matriz E:\n", E)
print("Matriz F:\n", F)

print("\nProcedimiento:")
print("Fila 1 · Columna 1: (1*5) + (0*7) =", 1*5 + 0*7)
print("Fila 1 · Columna 2: (1*6) + (0*8) =", 1*6 + 0*8)
print("Fila 2 · Columna 1: (0*5) + (1*7) =", 0*5 + 1*7)
print("Fila 2 · Columna 2: (0*6) + (1*8) =", 0*6 + 1*8)

print("\nResultado:")
print(np.dot(E, F))
