# stop at the first error, unset variable or failed pipe
set -euo pipefail
# move to the repo root, wherever the script is called from
cd "$(dirname "$0")/.."
# rent the machine and run the task: -y skips the confirmation, 
# -c names the cluster "smoke", -i 30 --down tears it down after 30 idle minutes, 
# --secret-file .env sends the secrets
sky launch -y -c smoke -i 30 --down --secret-file .env infra/smoke.yaml
# show what is running
sky status
