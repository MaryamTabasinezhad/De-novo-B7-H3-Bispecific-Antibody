# 07_35 Arm B discovery funnel

[Pitch deck PNG](../../reports/pitchdeck/armb_funnel.png) ready for review. Checked layout and dimensions (3840 × 2160). Widths are schematic.

07_11 counts 1,191 distinct VH/VL pairs including rejected designs. 07_32 supplies 116 intact Fv and 8 full-Fab predictions across 30 candidates. B152 occurs in both formats. Excluded 120 cropped models. Joined 07_33 contacts by candidate, run, seed and sample. The same exploratory cutoffs as 07_34 give 81 local passes and 23 site hits including clashes. 15 meet both criteria. No new inference.

    source config/hpc/rorqual.sh
    python3 tools/07_fab_categories/07_35_arm_b_funnel.py
