# 07_28 Arm A Fv confidence by repeatability

[4K PNG and editable PowerPoint](../../reports/pitchdeck/) copied unchanged from bindlix_website commit 91e440a. Input [07_10](../07_10_arm_selection/07_10_arm_A.csv) at 7d78db9. Apply [07_19 single-arm criteria](../07_19_gate_plots/README.md) across four predictions per scored candidate. The horizontal coordinate is representative Fv mean Cα pLDDT. Vertical offsets only separate dots. A232 passed, four had one clean hit, six had hits with clashes and 49 lacked a qualifying hit. Unscored designs omitted.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    mkdir -p reports/pitchdeck
    python3 tools/07_fab_categories/07_28_arm_a.py

Verified source names and values against slide shapes, candidate IDs in notes, XML relationships and PNG layout. Desktop PowerPoint unavailable. Ready for pitch use. Binding remains unverified.
