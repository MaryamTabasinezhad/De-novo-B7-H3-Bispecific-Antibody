#!/usr/bin/env bash
set -euo pipefail
source config/hpc/rorqual.sh
module load blender/4.2.8 scipy-stack/2026a
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
blender -b -t "$SLURM_CPUS_PER_TASK" --python-exit-code 1 -P results/11_06_panels/11_06_render.py
