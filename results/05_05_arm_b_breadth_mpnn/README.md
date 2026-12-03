# 05_05 — Arm B ProteinMPNN and primary sequence screening

## Inputs and execution

Generate four paired VH/VL sequences for every seed in the verified
[600-backbone cohort](../04_30_arm_b_breadth/README.md). Use the existing
RFantibody ProteinMPNN worker, ProteinMPNN_v48_noise_0.2.pt, temperature
0.1, deterministic mode and the six CDR masks. Maximum 2,400 designs
before deduplication. Array **28457757** runs after geometry job 28457756,
with ten backbones per task, up to 20 concurrent tasks, one CPU,
16 GiB and 25 minutes per task. CPU primary screen **28457758** follows the
array and reports incomplete coverage if any designs are missing.

Submit from the project root after sourcing config/hpc/rorqual.sh:

    sbatch --parsable --dependency=afterok:28457756 --array=0-59%20 --output=/scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/logs/mpnn_%A_%a.out --error=/scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/logs/mpnn_%A_%a.err tools/04_design_sequence/05_05_arm_b_mpnn.sh
    sbatch --parsable --dependency=afterany:28457757 --output=/scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/logs/screen_%j.out --error=/scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/logs/screen_%j.err tools/04_design_sequence/05_05_arm_b_screen.sh 28457757

Raw inputs and outputs are under /scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/28457757/<seed>/, logs are under
/scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/logs/, and screen outputs are staged under /scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/qc/28457758/ and copied
into this result directory. The screen checks framework preservation,
CDR lengths, exact pair duplicates, CDR cysteines, new sequons and
four-residue repeats. Parent fit metrics are carried into the sequence
table. Glycan geometry fields are empty by design for this Arm B batch.

Status on 2026-12-03 UTC: queued behind backbone generation and fit.
Review validated coverage, geometry and sequence diversity before
selecting a subset for independent full-Fab AlphaFold 3 modeling.
No AlphaFold job is attached to this submission.
