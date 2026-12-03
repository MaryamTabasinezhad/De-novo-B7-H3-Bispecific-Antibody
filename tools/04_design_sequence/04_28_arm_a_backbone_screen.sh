#!/usr/bin/env bash
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:30:00
#SBATCH --job-name=mab-A-500-qc
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"

stage=04_28_arm_a_breadth_expansion
results="$MAB_RESULTS_DIR/$stage"
scratch="$MAB_SCRATCH_ROOT/$stage/qc/$SLURM_JOB_ID"
mkdir -p "$scratch"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$MAB_PROJECT_ROOT/tools/07_fab_categories"
python="$MAB_SCRATCH_ROOT/third_party/RFantibody/.venv/bin/python"
screen=tools/04_design_sequence/04_18_arm_a_backbone_qc.py

specs=()
while IFS=$'\t' read -r seed pdb trb; do
    IFS=/ read -r run_stage arm job name <<< "$pdb"
    test "$arm" = A
    test "$name" = "ab_$seed.pdb"
    test -s "$MAB_SCRATCH_ROOT/$pdb"
    test -s "$MAB_SCRATCH_ROOT/$trb"
    # A dash uses the unconditioned run's own target crop.
    specs+=("$seed:$job:$run_stage:-")
done < <(tail -n +2 "$results/04_28_backbones.tsv")
test "${#specs[@]}" -eq 500

"$python" "$screen" "${specs[0]}" "${specs[12]}" \
    > "$scratch/04_28_screen_pilot.tsv" 2> "$scratch/04_28_screen_pilot_angles.tsv"
test "$(wc -l < "$scratch/04_28_screen_pilot.tsv")" -eq 4

"$python" "$screen" "${specs[@]}" \
    > "$scratch/04_28_backbone_geometry.tsv" 2> "$scratch/04_28_backbone_angles.tsv"
diff <(printf 'A0\n'; seq 501 1000) <(tail -n +2 "$scratch/04_28_backbone_geometry.tsv" | cut -f1)
cp "$scratch/04_28_backbone_geometry.tsv" "$results/.04_28_backbone_geometry.$SLURM_JOB_ID.tsv"
mv "$results/.04_28_backbone_geometry.$SLURM_JOB_ID.tsv" "$results/04_28_backbone_geometry.tsv"
