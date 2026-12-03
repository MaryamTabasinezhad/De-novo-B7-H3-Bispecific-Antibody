#!/usr/bin/env bash
#SBATCH --job-name=mab-armB-seq-qc
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:20:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
stage=05_05_arm_b_breadth_mpnn
output="$MAB_SCRATCH_ROOT/$stage/qc/$SLURM_JOB_ID"
mkdir -p "$output"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
status=0
"$MAB_SCRATCH_ROOT/third_party/RFantibody/.venv/bin/python" \
    tools/04_design_sequence/05_04_arm_a_breadth_screen.py "$1" "$1" "$output" B || status=$?
cp "$output/05_05_coverage.tsv" "$output/05_05_sequence_screen.tsv" \
    "$output/05_05_screen_rejections.tsv" "$MAB_RESULTS_DIR/$stage/"
exit "$status"
