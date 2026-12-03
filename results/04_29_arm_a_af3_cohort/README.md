# 04_29 — Full-Fab prediction and screening of 200 Arm A sequence pairs

## Inputs and method

The [sequence inventory](../04_28_arm_a_breadth_expansion/04_28_sequences.tsv)
defines 100 cognate VH/VL pairs on each of backbones 412 and 421. The
prediction builder reuses both [pilot inputs](../04_26_arm_a_sequence_pilot/README.md)
with 9LY5 CH1 and CL suffixes and the 438-residue intact human 4Ig target.
Each candidate has seeds 101 and 202, two diffusion samples per seed, and
three recycles. Same AlphaFold 3 source commit
`a66cc5226d5fbcf7b08af4495af6fd7262178e38` and existing AF3 parameters
and database paths as the pilot. There is no assigned docking pose.
Glycans are assessed through geometry proxies in postprocessing.

The two sample-0 sequences exactly match completed pilot jobs 27789933
and 27790229. The existing four samples from each are included. The
other 198 candidates generate 792 additional structures, for 800 total.

## Slurm execution

GPU array **28455812** uses one H100, 16 CPUs, 64 GiB and two hours per task,
with at most 12 concurrent tasks. CPU geometry job **28455813** waits for
the array to finish, including failed tasks, and declares incomplete
coverage unless all 800 model samples are screened.

From the project root after sourcing `config/hpc/rorqual.sh`:

    sbatch --parsable --array=1-99,101-199%12 --output="/scratch/ghaedi/mab/04_29_arm_a_af3_cohort/logs/af3_%A_%a.out" --error="/scratch/ghaedi/mab/04_29_arm_a_af3_cohort/logs/af3_%A_%a.err" tools/06_af3_validation/04_29_arm_a_cohort_predict.sh
    sbatch --parsable --dependency=afterany:28455812 --output="/scratch/ghaedi/mab/04_29_arm_a_af3_cohort/logs/qc_%j.out" --error="/scratch/ghaedi/mab/04_29_arm_a_af3_cohort/logs/qc_%j.err" tools/06_af3_validation/04_29_arm_a_cohort_screen.sh

Scratch inputs, models and logs go under
`/scratch/ghaedi/mab/04_29_arm_a_af3_cohort`. The coverage table
will trace each sequence to its model directory. The geometry table
records per-sample intended contacts, orientation, chain-pair ipTM,
clashes, N104 and other glycan proximity, and nominal and 10° tilt
clearance. The legacy evaluator reproduced the original eight pilot
rows after refactoring, and all 200 input configurations were checked.

## Status and next decision

Submitted on 2026-12-03. Review repeated intended-site contacts,
confidence and clearance across the four samples per sequence, then
compare the outcomes for 412 and 421 before selecting candidates.
Raw model files live in scratch. The current AF3 dependencies include
paths flagged by the December 15 purge notice.
