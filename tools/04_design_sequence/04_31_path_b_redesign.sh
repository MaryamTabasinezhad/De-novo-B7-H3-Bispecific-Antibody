#!/usr/bin/env bash
#SBATCH --job-name=mab-pathB-redesign
#SBATCH --account=def-ghaedi_cpu
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=03:00:00
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
run="04_31_${SLURM_JOB_ID}"
worker=tools/04_design_sequence/04_13_gpt6_redesign.py
output="$MAB_PROJECT_ROOT/work/04_13_gpt6_redesign/B_$run"
python3 "$worker" B --run-id "$run" --hypothesis --prepare-only
prompt_count=$(find "$output" -maxdepth 1 -name 'parent_*.input.json' | wc -l)
test "$prompt_count" -eq 29
echo "Prepared all $prompt_count Arm B parent inputs"
# Check the same authenticated model call that the design worker will use.
# The probe contains no sequence, credentials or project data.
if ! (cd "$output" && timeout 45 codex exec --skip-git-repo-check \
        --sandbox read-only -m gpt-6.2-sol --json -o "$output/04_31_probe.txt" \
        'Reply READY only. Do not use tools.') \
        > "$output/04_31_probe.jsonl" 2> "$output/04_31_probe.err"; then
    echo "The Slurm model-access preflight failed; no parent request was sent." >&2
    exit 1
fi
grep -Fxq READY "$output/04_31_probe.txt"
python3 "$worker" B --run-id "$run" --hypothesis
