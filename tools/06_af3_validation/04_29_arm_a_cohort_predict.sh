#!/usr/bin/env bash
#SBATCH --job-name=mab-armA-cohort
#SBATCH --account=def-ghaedi_gpu
#SBATCH --gres=gpu:h100:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=02:00:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
stage="$MAB_SCRATCH_ROOT/04_29_arm_a_af3_cohort"
mkdir -p "$stage/inputs" "$stage/models"
export AF3_COMPARISON_OUTPUT="$stage/models"
AF3_COMPARISON_INPUT=$(python3 tools/06_af3_validation/04_29_arm_a_cohort.py \
    "$SLURM_ARRAY_TASK_ID" "$stage/inputs")
export AF3_COMPARISON_INPUT
candidate="$stage/models/$(basename "$AF3_COMPARISON_INPUT" .json)"
shopt -s nullglob
samples=("$candidate"/seed-*_sample-*/*_model.cif)
if (("${#samples[@]}" == 4)); then exit 0; fi
if [[ -d "$candidate" ]]; then
    mv "$candidate" "$candidate.incomplete.$SLURM_JOB_ID"
fi
exec bash tools/07_fab_categories/alphafold3_fab_category_job.sh
