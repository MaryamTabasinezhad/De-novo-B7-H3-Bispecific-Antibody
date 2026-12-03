#!/usr/bin/env bash
#SBATCH --job-name=mab-armA-cohort-qc
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:30:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
stage=04_29_arm_a_af3_cohort
output="$MAB_SCRATCH_ROOT/$stage/qc/$SLURM_JOB_ID"
mkdir -p "$output"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$MAB_PROJECT_ROOT/tools/04_design_sequence:$MAB_PROJECT_ROOT/tools/07_fab_categories"
status=0
"$MAB_SCRATCH_ROOT/third_party/RFantibody/.venv/bin/python" \
    tools/06_af3_validation/04_29_arm_a_cohort.py screen "$output" || status=$?
cp "$output/04_29_coverage.tsv" "$output/04_29_geometry.tsv" "$MAB_RESULTS_DIR/$stage/"
exit "$status"
