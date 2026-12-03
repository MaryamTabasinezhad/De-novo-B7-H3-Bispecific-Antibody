#!/usr/bin/env bash
#SBATCH --job-name=mab-A1492-coverage
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:20:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
stage=06_04_arm_a_breadth_af3
run="$MAB_SCRATCH_ROOT/$stage"
destination="$run/06_04_coverage_$SLURM_JOB_ID.tsv"
status=0
python3 tools/06_af3_validation/06_04_arm_a_breadth_af3.py coverage "$MAB_MODELS_DIR/$stage" \
    > "$destination" || status=$?
if [[ $(wc -l < "$destination") -eq 1493 ]]; then
    cp "$destination" "$MAB_RESULTS_DIR/$stage/06_04_coverage.tsv"
else
    status=1
fi
exit "$status"
