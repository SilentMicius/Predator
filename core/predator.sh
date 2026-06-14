#!/bin/bash
BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ -z "$1" ] || [ -z "$2" ]; then
    echo "Usage: $0 scan <target_ip>"
    exit 1
fi

case "$1" in
    scan)
        python3 "$BASE_DIR/modules/scanner.py" "$2"
        ;;
    *)
        echo "Unknown command: $1"
        exit 1
        ;;
esac
