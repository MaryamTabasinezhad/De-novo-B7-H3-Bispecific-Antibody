#!/usr/bin/env bash
#SBATCH --job-name=mab-armB-4mpnn
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --time=00:25:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
export MAB_MPNN_STAGE=05_05_arm_b_breadth_mpnn MAB_MPNN_SAMPLES=4
export MAB_MPNN_RUN_ID="${1:-$SLURM_ARRAY_JOB_ID}"
export MAB_MPNN_BACKBONE_TSV="$MAB_RESULTS_DIR/04_30_arm_b_breadth/04_30_backbones.tsv"
first=$((1001 + 10 * SLURM_ARRAY_TASK_ID))
mapfile -t seeds < <(seq "$first" "$((first + 9))")
exec bash tools/04_design_sequence/04_26_arm_a_mpnn_job.sh "${seeds[@]}"
