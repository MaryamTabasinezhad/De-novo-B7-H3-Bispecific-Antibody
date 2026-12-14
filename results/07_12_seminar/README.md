# 07_12 · B7-H3 seminar figures

[Five-slide PDF](07_12_B7H3_seminar.pdf) from the [07_11 inventories](../07_11_design_inventory/README.md). Each PNG is a 1920 × 1080 slide. Use the selected-sample definitions in [07_10](../07_10_arm_selection/README.md).

1. [Coverage](07_12_01_coverage.png) distinguishes generated sequences from the 89 evaluated designs. Coverage is not a pass rate.
2. [Matched contexts](07_12_02_context.png) compares four predictions per context for each parent. Blank cells are zero. At least two hits occurred for 6/40 A and 24/29 B on cropped antigen versus 2/40 and 4/29 on intact 4Ig. These are marginal counts. Neither of the two repeated A hits on intact antigen was a repeated hit on the crop. All four repeated B hits were. The contexts differ in modeling setup and do not isolate a causal effect of antigen length.
3. [Local and interface confidence](07_12_03_confidence.png) distinguishes Fv pLDDT from contact PAE.
4. [Chain-specific ipTM](07_12_04_interfaces.png) separates both antigen interfaces from heavy–light confidence.
5. [Pose variation](07_12_05_pose.png) compares the six repeated hits. Whole-target alignment can amplify domain motion. Next, review domain motion and contact footprints before drawing conclusions about pose convergence.

The subsets differ in selection, format and intended patch size. Avoid estimating arm superiority or binding rates. The exported slides were visually reviewed. No new predictions.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    python3 tools/07_fab_categories/07_12_seminar.py

Matplotlib 3.10.8. Updated the color convention of tools/06_af3_validation/plot_af3_validation_figures.py for the 07_11 CSV schema.
