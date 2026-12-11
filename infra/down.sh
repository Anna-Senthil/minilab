# stop at the first error, unset variable or failed pipe
set -euo pipefail
# move to the repo root, wherever the script is called from
cd "$(dirname "$0")/.."
# run one command on the existing machine: upload everything in runs/ to the bucket
sky exec smoke --secret-file .env 'export PATH="$HOME/.local/bin:$PATH"; uv run python -m infra.push_runs'
# terminate the machine and delete its disk, without asking
sky down -y smoke
# ask the provider for the true state, to confirm nothing is left
sky status --refresh
