# 04_30 — Fresh 600-backbone Arm B design

## Inputs and method

Use the 141–281 crop of the oriented canonical human 4Ig B7-H3 model
and Arm B anchors 228, 229, 232, 234, 236, 238, 240 and 241. Use the
[previous Arm B crop pilot](../04_12_design_inputs/README.md) settings,
the HLT framework, RFdiffusion_Ab.pt and deterministic seeds 1001–1600.
No docked antibody pose supplies a starting geometry. The 2026-12-03 user
decision removes N215 glycan avoidance as a constraint for this exploratory run.

## Slurm status and outputs

Submitted GPU job **28457755**, 150 array tasks with four designs each and
up to 12 concurrent tasks. One 40 GB H100 slice, four CPU cores, 32 GiB
and two hours per task. CPU geometry job **28457756** depends on successful
generation. It verifies 600 PDB/TRB pairs, superposes the crop on intact
4Ig, then records anchor contacts, Fab protein clashes and the nominal
and 10-degree tilt membrane proxies. Two 20G5 Fab templates, 9LY5 and
9LY6, estimate constant-domain geometry. No glycan gate is applied.

Submit from the project root after sourcing config/hpc/rorqual.sh:

    sbatch --parsable --array=0-149%12 --output=/scratch/ghaedi/mab/04_30_arm_b_breadth/logs/backbone_%A_%a.out --error=/scratch/ghaedi/mab/04_30_arm_b_breadth/logs/backbone_%A_%a.err tools/04_design_sequence/04_30_arm_b_backbones.sh
    sbatch --parsable --dependency=afterok:28457755 --output=/scratch/ghaedi/mab/04_30_arm_b_breadth/logs/geometry_%j.out --error=/scratch/ghaedi/mab/04_30_arm_b_breadth/logs/geometry_%j.err tools/04_design_sequence/04_30_arm_b_geometry.sh

Scratch paths are /scratch/ghaedi/mab/04_30_arm_b_breadth/B/<task-job-id>/ for backbones, /scratch/ghaedi/mab/04_30_arm_b_breadth/logs/
for Slurm logs and /scratch/ghaedi/mab/04_30_arm_b_breadth/qc/28457756/ for fit output. The verified inventory
and geometry tables are copied into this directory. The
[sequence stage](../05_05_arm_b_breadth_mpnn/README.md) uses all 600 seeds.
