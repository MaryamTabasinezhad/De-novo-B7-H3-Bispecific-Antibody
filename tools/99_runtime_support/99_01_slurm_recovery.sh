#!/usr/bin/env bash
#SBATCH --job-name=mab-recovery
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=512M
#SBATCH --time=00:05:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
work="$MAB_PROJECT_ROOT/work/99_01_slurm_recovery"
if [[ -e "$work/STOP" ]]; then exit 0; fi
exec 9>"$work/monitor.lock"
flock -n 9 || exit 0
status=0
python3 tools/99_runtime_support/99_01_slurm_recovery.py --apply || status=$?
if [[ "$status" == 0 || -e "$work/STOP" ]]; then exit 0; fi
if [[ "$status" != 3 ]]; then exit "$status"; fi
sbatch --parsable --begin=now+15minutes --output="$work/monitor_%j.log" \
    --error="$work/monitor_%j.log" tools/99_runtime_support/99_01_slurm_recovery.sh
