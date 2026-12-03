#!/usr/bin/env bash
#SBATCH --job-name=mab-armB-600
#SBATCH --account=def-ghaedi_gpu
#SBATCH --partition=gpubase_bygpu_b1
#SBATCH --gres=gpu:nvidia_h100_80gb_hbm3_3g.40gb:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=02:00:00
set -euo pipefail
cd "$SLURM_SUBMIT_DIR"
first=$((1001 + 4 * SLURM_ARRAY_TASK_ID))
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
stage=04_30_arm_b_breadth
loops='L1:8-13,L2:7,L3:9-11,H1:7,H2:6,H3:5-13'
if [[ "${MAB_RECOVERY_ATTEMPT:-0}" == 0 ]]; then
    exec bash tools/04_design_sequence/04_12_context_pilot_job.sh B 4 "$loops" "$first" "$stage"
fi
for seed in $(seq "$first" "$((first + 3))"); do
    ready=false
    for pdb in "$MAB_SCRATCH_ROOT/$stage/B"/*/"ab_$seed.pdb"; do
        if [[ -s "$pdb" && -s "${pdb%.pdb}.trb" ]]; then ready=true; break; fi
        # Preserve interrupted pairs outside the geometry collector's glob.
        if [[ -e "$pdb" ]]; then mv "$pdb" "$pdb.incomplete.$SLURM_JOB_ID"; fi
        if [[ -e "${pdb%.pdb}.trb" ]]; then
            mv "${pdb%.pdb}.trb" "${pdb%.pdb}.trb.incomplete.$SLURM_JOB_ID"
        fi
    done
    if ! "$ready"; then
        bash tools/04_design_sequence/04_12_context_pilot_job.sh B 1 "$loops" "$seed" "$stage"
    fi
done
