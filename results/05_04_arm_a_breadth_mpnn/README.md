# 05_04 — ProteinMPNN sequence design for 500 Arm A backbones

## Inputs and settings

Generate four cognate VH/VL designs per seed from the
[500-backbone inventory](../04_28_arm_a_breadth_expansion/04_28_backbones.tsv).
Retain every seed in the sequence-design cohort. Use the existing RFantibody
ProteinMPNN CPU worker, checkout 8fe311415754e0276d1a39c87c57e69c88927a2d,
checkpoint ProteinMPNN_v48_noise_0.2.pt, temperature 0.1, deterministic
sampling (wrapper seed 42), and the H1, H2, H3, L1, L2 and L3 design mask.
Maximum output is 2,000 designs before deduplication.

## Slurm submission

From the project root after sourcing config/hpc/rorqual.sh, submitted:

    sbatch --parsable --output=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/pilot_%j.out --error=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/pilot_%j.err tools/04_design_sequence/05_04_arm_a_breadth_mpnn.sh
    sbatch --parsable --dependency=afterok:28457486 --array=0-49%20 --output=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/mpnn_%A_%a.out --error=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/mpnn_%A_%a.err tools/04_design_sequence/05_04_arm_a_breadth_mpnn.sh
    sbatch --parsable --dependency=afterany:28457486:28457487 --output=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/screen_%j.out --error=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/screen_%j.err tools/04_design_sequence/05_04_arm_a_breadth_screen.sh 28457486 28457487

Pilot **28457486** generates four designs for seed 501. Array **28457487**
covers 502–1000 in sets of up to 10 after the pilot succeeds. Each task
uses one CPU, 16 GiB and up to 25 minutes. Screen job **28457488** waits for
both generation jobs and uses one CPU, 4 GiB and up to 20 minutes.
If the pilot fails, inspect it and cancel or rebind the dependent jobs
before retrying. Scratch inputs, structures, and logs are under /scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn.
The pilot and array output roots are identified by their job IDs.

## Screening and next decision

The screen writes a coverage table and a per-design table here. It checks
framework and CDR length preservation, reports exact pair duplicates,
flags CDR cysteine, new N-linked sequons and four-residue repeats, and
joins the existing parent backbone geometry metrics. Flags inform
review. The installed wrapper invocation did not request separate
per-position probabilities or scores. The parent geometry metrics
describe the original backbone placement. Confidence and contacts for
each new sequence still require an independent structure model.

Status: submitted 2026-12-03 UTC. Review coverage and deduplicate before
selecting a geometry- and sequence-diverse shortlist for AlphaFold 3.
No AlphaFold submission is attached to this batch.

## Screen of the existing 1,512 designs

On 2026-12-03 the user directed the screen to use the existing design
outputs. The 122 seeds without designs remain recorded in the coverage
table. No additional ProteinMPNN job was submitted.

CPU job 28463916 completed in 14 seconds. From the project root after
sourcing config/hpc/rorqual.sh, the submission was:

    sbatch --parsable --export=ALL,MAB_EXPECTED_MPNN_DESIGNS=1512 --output=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/screen_%j.out --error=/scratch/ghaedi/mab/05_04_arm_a_breadth_mpnn/logs/screen_%j.err tools/04_design_sequence/05_04_arm_a_breadth_screen.sh 28457486 28457487

- [Coverage](05_04_coverage.tsv) records 1,512 structures from 378 seeds.
- [Sequence screen](05_04_sequence_screen.tsv) records 1,492 distinct
  intact-framework, length-preserving VH/VL pairs from 373 seeds.
  Of those, 851 carry at least one sequence liability flag.
- [Sequence rejections](05_04_screen_rejections.tsv) records 20 designs
  with fixed-framework changes.

No retained sequence descends from a parent with zero sub-2 Å protein
pairs, both glycan-proxy distances at least 2 Å, and positive worst
nominal membrane clearance. The geometry is inherited from the parent
backbone. It is not a prediction of the individual sequence. Seed 583
has no ProteinMPNN designs in this batch. Review geometry near-misses
before deciding whether to use a small AlphaFold diagnostic panel.
No AlphaFold jobs were submitted for this library.
