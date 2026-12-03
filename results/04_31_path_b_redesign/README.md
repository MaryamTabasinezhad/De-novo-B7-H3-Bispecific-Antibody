# 04_31 — Slurm redesign of the 29 existing Arm B parents

## Inputs and scope

The existing Path B worker uses the [Arm B parent inventory](../04_09_path_launch/04_09_arm_b_parent_lengths.tsv),
the experimental reference summary, verified parent sequence and loop labels,
and four intact-4Ig parent model samples per lineage. It requests one
conservative loop hypothesis with evidence and uncertainty, preserving
framework and chain length. A review-required outcome remains available
when a sequence change is unsupported. This stage does not run AlphaFold 3.

## Slurm submission and outcome

Submitted CPU job **28465715** with one CPU, 4 GiB RAM and a three-hour
limit. From the project root after sourcing config/hpc/rorqual.sh:

    sbatch --parsable --output="$MAB_PROJECT_ROOT/work/04_13_gpt6_redesign/04_31_B_%j.out" --error="$MAB_PROJECT_ROOT/work/04_13_gpt6_redesign/04_31_B_%j.err" tools/04_design_sequence/04_31_path_b_redesign.sh

The job prepared all **29** prompts and parent input records under
`work/04_13_gpt6_redesign/B_04_31_28465715/`. The authenticated
gpt-6.2-sol preflight used a connectivity prompt without project data.
It logged repeated model metadata refresh timeouts. Slurm recorded
FAILED, exit 1:0, after 48 seconds. The preflight stopped the job before
any parent redesign request was sent. There were **zero new redesigns**.
This reproduces the earlier compute-node model access failure documented
in [04_13](../04_13_gpt6_redesign/README.md).

The next stage is blocked on an approved Slurm-to-model access route.
Preserve the 29 verified inputs for a retry once access works. The
previously proposed B282 S31T remains a separate, unmodeled variant.
