# sourced by the other tools
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
[ -f "$ROOT/.venv/bin/activate" ] && . "$ROOT/.venv/bin/activate"
NCPU=$( (nproc || sysctl -n hw.ncpu) 2>/dev/null ); NCPU=${NCPU:-2}
