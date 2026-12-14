# 07_19 · X–Y screening plots

[Six-page seminar PDF](07_19_gate_plots.pdf) · [Counts and denominators](07_19_counts.csv) · [Original screening tables](../07_18_screening_figures/)

Dashed lines separate criteria. The shaded quadrant satisfies both conditions on that slide. These are retrospective comparisons, with different populations and units. They cannot be multiplied into a cumulative pass rate or used to infer binding.

| PNG | One point | Inside the shaded region |
|---|---|---|
| [01 · Geometry and contact](07_19_01_geometry.png) | One cropped RF2 model | A 162/1,176 and B 148/1,188. Adds a contact requirement to the 05_01 geometry result. |
| [02 · Antigen context](07_19_02_context.png) | One matched parent | A 0/40 and B 4/29 had ≥2 hits in each context. |
| [03 · Single-arm repeatability](07_19_03_single.png) | One design evaluated on intact B7-H3 | A232, B282, B50 and B114 hit in both seeds and had ≥2 clean hits overall. |
| [04 · Arm-specific geometry](07_19_04_contacts.png) | One dual-Fv prediction per arm panel | A 15/1,128 and B 88/1,128 reached their own patch without an arm–target pair below 2 Å. |
| [05 · Simultaneous contacts](07_19_05_dual.png) | One dual-Fv prediction | Two of 1,128. See the [chain pairing audit](../07_14_fv_views/) for the limitations. |
| [06 · Interface confidence](07_19_06_confidence.png) | One dual-Fv prediction per arm panel | Zero passed the exploratory >0.70 ipTM and <10 Å contact PAE comparison on either arm. |

## Reading the axes

[05_01](../05_01_rf2_qc_20260927/) supplies geometry status and atom counts. Slide 01 differs from the [historical control shortlist](../../reports/05_03_control_shortlist.md). [07_11](../07_11_design_inventory/) supplies matched parents and evaluated designs. Slide 03 adds 20 A designs beyond the parent set. [07_13](../07_13_dual_fv/) supplies 282 combinations with four predictions each, excluding 878 unevaluated combinations. Seeds 101 and 202 each produced two samples. Repeated predictions are not independent experiments.

A hit requires contacts within 4.5 Å to at least two distinct intended residues. Patch A contains four residues and B contains eight. A single-arm clean hit also excludes the AF3 clash flag and any Fv–target atom pair below 2 Å. Slide 04 checks only the displayed arm against the antigen. Slide 06 uses the higher of the two chain-to-target ipTM scores and bidirectional mean contact PAE. Neither chain score is a combined Fv score.

Integer offsets on slides 02–05 separate coincident points. Boundaries fall between integers. All checks use the original values. Seed 19 controls display jitter only. Some points overlap. The two simultaneous hits share exact coordinates (3, 2). The 05_01 and 07_13 source counts were retained without new inference.

## Reproduction

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_19_gate_plots.py

Matplotlib 3.10.8. Checked six 3200 × 1800 images and six PDF pages. Use slides 03 and 05 alongside the existing structure figures to discuss why contacts alone do not demonstrate binding.
