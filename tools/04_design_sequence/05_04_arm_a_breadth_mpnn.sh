#!/usr/bin/env bash
#SBATCH --job-name=mab-Arma-4mpnn
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --time=00:25:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"

export MAB_MPNN_STAGE=05_04_arm_a_breadth_mpnn MAB_MPNN_SAMPLES=4
export MAB_MPNN_BACKBONE_TSV="$MAB_RESULTS_DIR/04_28_arm_a_breadth_expansion/04_28_backbones.tsv"
if [[ -z "${SLURM_ARRAY_TASK_ID:-}" ]]; then
    exec bash tools/04_design_sequence/04_26_arm_a_mpnn_job.sh 501
fi

export MAB_MPNN_RUN_ID="$SLURM_ARRAY_JOB_ID"
first=$((502 + 10 * SLURM_ARRAY_TASK_ID))
last=$((first + 9))
if ((last > 1000)); then last=1000; fi
mapfile -t seeds < <(seq "$first" "$last")
exec bash tools/04_design_sequence/04_26_arm_a_mpnn_job.sh "${seeds[@]}"
