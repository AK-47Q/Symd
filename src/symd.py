import argparse
import sympy as sp
import sys

def parse_expr(expr):
    return sp.sympify(expr)

def main():
    parser = argparse.ArgumentParser(
        prog="symcli",
        description="Symbolic mathematics CLI"
    )

    parser.add_argument(
        "operation",
        choices=[
            "diff", "integrate", "simplify",
            "expand", "factor", "eval", "latex"
        ]
    )

    parser.add_argument("expression")
    parser.add_argument("-v", "--var", default="x")
    parser.add_argument("-n", "--order", type=int, default=1)
    parser.add_argument("-s", "--subs", action="append", default=[])
    parser.add_argument("-p", "--precision", type=int, default=15)

    args = parser.parse_args()

    try:
        expr = parse_expr(args.expression)
        var = sp.Symbol(args.var)

        if args.operation == "diff":
            result = sp.diff(expr, var, args.order)

        elif args.operation == "integrate":
            result = sp.integrate(expr, var)

        elif args.operation == "simplify":
            result = sp.simplify(expr)

        elif args.operation == "expand":
            result = sp.expand(expr)

        elif args.operation == "factor":
            result = sp.factor(expr)

        elif args.operation == "eval":
            subs = {}
            for item in args.subs:
                key, value = item.split("=", 1)
                subs[sp.Symbol(key)] = sp.sympify(value)

            result = expr.subs(subs).evalf(args.precision)

        elif args.operation == "latex":
            result = sp.latex(expr)

        print(result)

    except (sp.SympifyError, TypeError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

