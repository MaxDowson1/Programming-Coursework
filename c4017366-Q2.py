import sympy as sp

x = sp.symbols("x")


def make_fx():
    """make the SymPy function f x for this question"""
    left = sp.sin(x**2 + 3)
    right = sp.exp(x) - 5*x**3 + 6*x**2 - 4
    fx = left - right
    return fx


def newton_one_start(x0, fx, dfx, max_iter=25, tol=1e-8):
    """newton raphson from a starting value x0 with simple error checks"""
    xn = float(x0)

    for i in range(max_iter):

        try:
            f_val = float(fx.subs(x, xn))
            df_val = float(dfx.subs(x, xn))
        except Exception:
            print("problem evaluating f or f' at x =", xn)
            return None

        if df_val == 0:
            print("derivative became zero so stopping at x =", xn)
            return None

        try:
            xn_next = xn - f_val / df_val
        except Exception:
            print("could not update x value at step", i)
            return None

        if abs(xn_next - xn) < tol:
            return xn_next

        xn = xn_next

    print("did not converge from start", x0)
    return None


def main():
    """find approximate solutions for the equation using newton raphson"""

    fx = make_fx()
    dfx = sp.diff(fx, x)

    starts = [-3, -2, -1, 0, 1, 2, 3, 7, 8, 9]
    roots = []

    for s in starts:
        r = newton_one_start(s, fx, dfx)

        if r is None:
            continue

        # check if this root is new
        new_root = True
        for old in roots:
            if abs(r - old) < 1e-6:
                new_root = False
                break

        if new_root:
            roots.append(r)

    print("approx roots for sin(x^2+3) = e^x - 5*x^3 + 6*x^2 - 4")
    for r in roots:
        print(r)


main()
