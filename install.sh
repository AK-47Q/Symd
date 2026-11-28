
#!/usr/bin/env bash

set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="$HOME/.local/bin"

mkdir -p "$BIN_DIR"

python -m pip install --user -r "$DIR/requirements.txt"

cat > "$BIN_DIR/symd" <<EOF
#!/usr/bin/env bash
exec python "$DIR/src/symd.py" "\$@"
EOF

chmod +x "$BIN_DIR/symd"

echo "symd installed to $BIN_DIR/symd"

case ":$PATH:" in
    *":$BIN_DIR:"*) ;;
    *)
        echo "Add this to your shell configuration:"
        echo 'export PATH="$HOME/.local/bin:$PATH"'
        ;;
esac
