import numpy as np

matrix1 = np.array([[1, 2],
                    [3, 4]])

matrix2 = np.array([[5, 6],
                    [7, 8]])

while True:

    print("\n------Matrix Operaions-------")
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print(matrix1 + matrix2)

    elif choice == 2:
        print(matrix1 - matrix2)

    elif choice == 3:
        print(np.dot(matrix1, matrix2))

    elif choice == 4:
        print(matrix1.T)

    elif choice == 5:
        print(np.linalg.det(matrix1))

    elif choice == 6:
        print("Thank You")
        break

    else:
        print("Invalid Choice")