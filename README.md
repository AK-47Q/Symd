## Symd

A command-line symbolic mathematics utility powered by SymPy.

# Features

- Symbolic differentiation
- Partial derivatives
- Higher-order derivatives
- Symbolic integration
- Expression simplification
- Expression expansion
- Polynomial factorization
- Numerical evaluation
- LaTeX generation
- Variable substitution
- Multiple variable support

# Requirements

- Python 3
- SymPy >= 1.14

# Installation
```
git clone https://github.com/AK-47Q/symd.git
cd symd
chmod +x install.sh
./install.sh
```

The installer places the "symd" executable in "~/.local/bin".

Ensure that "~/.local/bin" is included in your "PATH".

# Usage

```
symd <operation> <expression> [options]
```
# Operations

```
symd diff "x**3 + sin(x)" -v x
symd integrate "x**2" -v x
symd simplify "(x**2 - 1)/(x - 1)"
symd expand "(x + y)**3"
symd factor "x**4 - 1"
symd eval "x**2 + y" -s x=2 -s y=3
symd latex "sin(x)**2"
```

# Options

Option| Description
"-v", "--var"| Variable
"-n", "--order"| Derivative order
"-s", "--subs"| Variable substitution
"-p", "--precision"| Numerical precision

# Uninstallation

```
./uninstall.sh
```

# License

MIT
