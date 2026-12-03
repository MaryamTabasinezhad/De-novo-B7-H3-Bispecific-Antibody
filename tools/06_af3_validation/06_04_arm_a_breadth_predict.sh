#!/usr/bin/env bash
#SBATCH --job-name=mab-A1492-af3
set -euo pipefail
source "$SLURM_SUBMIT_DIR/config/hpc/rorqual.sh"
cd "$MAB_PROJECT_ROOT"
stage=06_04_arm_a_breadth_af3
run="$MAB_SCRATCH_ROOT/$stage"
archive="$MAB_MODELS_DIR/$stage"
mkdir -p "$run/inputs" "$run/processed" "$run/inference_inputs" "$run/models" "$archive"
phase=$1
export AF3_COMPARISON_PHASE="$phase"
builder=tools/06_af3_validation/06_04_arm_a_breadth_af3.py
worker=tools/07_fab_categories/alphafold3_fab_category_job.sh
names=$(python3 "$builder" inputs "$SLURM_ARRAY_TASK_ID")
status=0
while IFS= read -r name; do
    processed="$run/processed/$name/${name}_data.json"
    if [[ "$phase" == pipeline ]]; then
        if [[ -s "$processed" ]]; then continue; fi
        export AF3_COMPARISON_INPUT="$run/inputs/$name.json"
        export AF3_COMPARISON_OUTPUT="$run/processed"
        bash "$worker" && test -s "$processed" || status=1
        continue
    fi

    if [[ ! -s "$processed" ]]; then
        echo "Missing processed input: $processed" >&2
        status=1
        continue
    fi
    ln -sfn "$processed" "$run/inference_inputs/$name.json"
    export AF3_COMPARISON_INPUT="$run/inference_inputs/$name.json"
    export AF3_COMPARISON_OUTPUT="$run/models"
    candidate="$run/models/$name"
    shopt -s nullglob
    samples=("$candidate"/seed-*_sample-*/*_model.cif)
    if (("${#samples[@]}" != 4)); then
        if [[ -d "$candidate" ]]; then
            mv "$candidate" "$candidate.incomplete.$SLURM_JOB_ID"
        fi
        bash "$worker" || { status=1; continue; }
        samples=("$candidate"/seed-*_sample-*/*_model.cif)
    fi
    if (("${#samples[@]}" != 4)); then status=1; continue; fi
    for model in "${samples[@]}"; do
        model_dir=$(dirname "$model")
        saved="$archive/$name/$(basename "$model_dir")"
        mkdir -p "$saved"
        compressed="$saved/$(basename "$model").gz"
        gzip -c "$model" > "$compressed.tmp"
        gzip -t "$compressed.tmp"
        mv "$compressed.tmp" "$compressed"
        cp "$model_dir"/*_summary_confidences.json "$saved/"
    done
done <<< "$names"
exit "$status"
