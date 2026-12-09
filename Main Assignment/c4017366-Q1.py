import numpy as np
import sympy as sp


def load_data():
    """Load numbers from input.csv using NumPy with basic error handling"""
    try:
        data = np.loadtxt("input.csv", delimiter=",")
    except OSError:
        print("Error loading input.csv Make sure the file is in the same folder")
        return None
    except ValueError:
        print("input.csv should only contain numbers")
        return None
    return data


def build_f_from_col(col):
    """Use values in the first column to make the SymPy function f x"""
    if len(col) < 5:
        print("Column A must have at least 5 values")
        return None, None

    a1 = col[0]
    a2 = col[1]
    a3 = col[2]
    a4 = col[3]
    a5 = col[4]

    x = sp.symbols("x")
    fx = a1 * sp.cos(a2 * x + a3) + a4 * sp.exp(-a5 * x)
    return x, fx


def get_matrix_A(data):
    """Take columns B to F from the data and return a 5x5 matrix"""
    A = data[:, 1:6]
    return A


def main():
    """Run the parts of Question 1 and print the results"""

    data = load_data()
    if data is None:
        return

    if data.shape != (5, 6):
        print("input.csv must be 5 rows and 6 columns")
        return

    # Part A
    print("Part A\n")

    colA = data[:, 0]
    x, fx = build_f_from_col(colA)
    if fx is None:
        return

    # (i)
    print("(i)")
    f7 = fx.subs(x, 7)
    print(f7)

    # (ii)
    print("\n(ii)")
    f2 = sp.diff(fx, x, 2)
    print(f2)

    # (iii)
    print("\n(iii)")
    int_ans =  sp.integrate(fx, (x, sp.pi, 2 * sp.sqrt(10)))
    print(int_ans)

    # Part B
    print("\nPart B\n")

    A = get_matrix_A(data)
    print(A)

    # (i)
    print("\n(i)")
    A4 = np.linalg.matrix_power(A, 4)
    print(A4)

    # (ii)
    print("\n(ii)")
    detA = np.linalg.det(A)
    print(detA)

    # (iii)
    print("\n(iii)")
    try:
        invA = np.linalg.inv(A)
        print(invA)
    except np.linalg.LinAlgError:
        print("Matrix is singular")

    # (iv)
    print("\n(iv)")
    eigenvalues, eigenvectors = np.linalg.eig(A)
    print(eigenvalues)

    # (v)
    print("\n(v)")
    print(eigenvectors)


main()
