# 06_04 — AlphaFold 3 models for 1,492 Arm A candidates

## Inputs and settings

Use every framework-preserving VH/VL pair in the
[primary screen](../05_04_arm_a_breadth_mpnn/05_04_sequence_screen.tsv),
including pairs with review flags. The campaign has no exact pair overlap
with the earlier 412/421 batch. Use the previous full-Fab setup, 9LY5
constant domains, canonical human B7-H3 residues 29–466, no imposed pose,
seeds 101 and 202, two samples per seed, three recycles, and AF3 checkout
a66cc5226d5fbcf7b08af4495af6fd7262178e38. Expect 5,968 sample structures.

The target sequence is identical to the prior pilot. Reuse its processed
target MSA and templates from 27789933 and search afresh for each Fab chain
with the same AF3 database and parameters. The input builder checks target
identity and chain feature completeness. Checked the first four JSON inputs
for candidate naming, expected chains, target length and seeds.

## Slurm submission and output paths

- CPU data pipeline **28464450** groups four candidates per task over indices
  0–372, capped at 20 tasks. Each task uses 32 CPUs, 64 GiB and up to 12 hours.
- GPU inference array **28464451** uses corresponding-task dependencies on
  the CPU array, capped at 12 tasks, one H100, eight CPUs, 64 GiB and two
  hours per task.
- CPU coverage **28464452** runs after the GPU array terminates and reports
  incomplete coverage when any sample is missing. Candidate indices are
  defined by the retained sequence table order, starting at zero.

From the project root after sourcing config/hpc/rorqual.sh:

    sbatch --parsable --job-name=mab-A1492-pipeline --account=def-ghaedi_cpu --partition=cpubase_bycore_b2 --cpus-per-task=32 --mem=64G --time=12:00:00 --array=0-372%20 --output=/scratch/ghaedi/mab/06_04_arm_a_breadth_af3/logs/pipeline_%A_%a.out --error=/scratch/ghaedi/mab/06_04_arm_a_breadth_af3/logs/pipeline_%A_%a.err tools/06_af3_validation/06_04_arm_a_breadth_predict.sh pipeline
    sbatch --parsable --account=def-ghaedi_gpu --partition=gpubase_bygpu_b1 --gres=gpu:h100:1 --cpus-per-task=8 --mem=64G --time=02:00:00 --array=0-372%12 --dependency=aftercorr:28464450 --kill-on-invalid-dep=yes --output=/scratch/ghaedi/mab/06_04_arm_a_breadth_af3/logs/inference_%A_%a.out --error=/scratch/ghaedi/mab/06_04_arm_a_breadth_af3/logs/inference_%A_%a.err tools/06_af3_validation/06_04_arm_a_breadth_predict.sh inference
    sbatch --parsable --dependency=afterany:28464451 --output=/scratch/ghaedi/mab/06_04_arm_a_breadth_af3/logs/coverage_%j.out --error=/scratch/ghaedi/mab/06_04_arm_a_breadth_af3/logs/coverage_%j.err tools/06_af3_validation/06_04_arm_a_breadth_coverage.sh

JSON inputs, raw AF3 results and Slurm logs go under /scratch/ghaedi/mab/06_04_arm_a_breadth_af3. Compressed
per-sample coordinates and native confidence summaries are written to
/lustre09/project/6089454/ghaedi/mab/models/06_04_arm_a_breadth_af3 during each GPU task. Coverage over the expected sample names
is written to 06_04_coverage.tsv. Coordinates are kept in project storage
rather than as thousands of Git blobs. Scratch AF3 dependencies include
paths flagged for the December 15 purge.

Status: submitted 2026-12-03 UTC. Confirm coverage and recover missing
predictions if required before scientific screening.
