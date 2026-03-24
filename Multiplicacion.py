import numpy as np

print("=== MULTIPLICACIÓN DE MATRICES ===")

A = np.array([[1,2],[3,4]])
B = np.array([[2,0],[1,2]])

print("\nEjercicio 1")
print("A:\n", A)
print("B:\n", B)
print("Procedimiento:")
print("Fila por columna")
print("Resultado:\n", np.dot(A,B))

C = np.array([[0,1],[2,3]])
D = np.array([[1,2],[3,4]])

print("\nEjercicio 2")
print(np.dot(C,D))

E = np.array([[1,0],[0,1]])
F = np.array([[5,6],[7,8]])

print("\nEjercicio 3")
print(np.dot(E,F))
