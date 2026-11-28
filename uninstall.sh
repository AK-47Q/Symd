
#!/usr/bin/env bash

set -e

BIN="$HOME/.local/bin/symd"

if [[ -f "$BIN" ]]; then
    rm "$BIN"
    echo "symd uninstalled."
else
    echo "symd is not installed."
fi
