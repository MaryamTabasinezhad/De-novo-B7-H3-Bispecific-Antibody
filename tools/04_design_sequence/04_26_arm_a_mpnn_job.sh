#!/usr/bin/env bash
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=16G
#SBATCH --time=00:20:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"

runtime="$MAB_SCRATCH_ROOT/third_party/RFantibody"
run="$MAB_SCRATCH_ROOT/${MAB_MPNN_STAGE:-04_26_arm_a_sequence_pilot}/${MAB_MPNN_RUN_ID:-$SLURM_JOB_ID}"
samples=${MAB_MPNN_SAMPLES:-4}
export PATH="$MAB_SCRATCH_ROOT/tools:$runtime/.venv/bin:$PATH"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
git -C "$runtime" rev-parse HEAD
seeds=("$@")
if (( ${#seeds[@]} == 0 )); then seeds=(412 421); fi
for seed in "${seeds[@]}"; do
  input="$run/$seed/input"
  output="$run/$seed/output"
  if [[ "${MAB_RECOVERY_ATTEMPT:-0}" != 0 ]]; then
    shopt -s nullglob
    completed=("$output"/ab_"${seed}"_dldesign_*.pdb)
    if (("${#completed[@]}" == samples)); then continue; fi
    if [[ -d "$output" ]]; then mv "$output" "$output.incomplete.$SLURM_JOB_ID"; fi
  fi
  mkdir -p "$input" "$output"
  if [[ -n "${MAB_MPNN_BACKBONE_TSV:-}" ]]; then
    relative=$(awk -F '\t' -v seed="$seed" '$1 == seed {print $2}' "$MAB_MPNN_BACKBONE_TSV")
    test -n "$relative"
    cp "$MAB_SCRATCH_ROOT/$relative" "$input/"
  else
    cp "$MAB_RESULTS_DIR/04_22_arm_a_conditioned/04_22_seed_$seed.pdb" "$input/"
  fi
  cd "$output"
  "$runtime/.venv/bin/proteinmpnn" -i "$input" -o "$output" \
    -l 'H1,H2,H3,L1,L2,L3' -n "$samples" -t 0.1 \
    -w "$runtime/weights/ProteinMPNN_v48_noise_0.2.pt" --deterministic
done
