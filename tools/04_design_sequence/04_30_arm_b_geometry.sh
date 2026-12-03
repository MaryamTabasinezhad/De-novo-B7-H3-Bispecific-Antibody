#!/usr/bin/env bash
#SBATCH --job-name=mab-armB-4Ig
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:20:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
stage=04_30_arm_b_breadth
output="$MAB_SCRATCH_ROOT/$stage/qc/$SLURM_JOB_ID"
mkdir -p "$output"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
"$MAB_SCRATCH_ROOT/third_party/RFantibody/.venv/bin/python" \
    tools/04_design_sequence/04_30_arm_b_geometry.py "$output"
cp "$output/04_30_backbones.tsv" "$output/04_30_geometry.tsv" "$MAB_RESULTS_DIR/$stage/"
