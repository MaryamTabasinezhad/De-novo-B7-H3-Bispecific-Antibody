# 07_34 Arm A discovery funnel

[Pitch deck PNG](../../reports/pitchdeck/arma_funnel.png) · 3840 × 2160. Ready for presentation.

The [inventory](../07_11_design_inventory/07_11_arm_A.csv) contains 2,892 distinct VH/VL pairs including rejected designs. The [intact-target review](../07_30_arm_a_rank/07_30_models.csv) covers 60 candidates with four predictions each. Widths are schematic. The 117 local confidence passes and 13 site hits are overlapping counts among 240 models. Eight met both criteria. Hits include poses with clashes. The [thresholds](../../config/filters.yaml) are exploratory.

    source config/hpc/rorqual.sh
    python3 tools/07_fab_categories/07_34_arm_a_funnel.py

Checked counts, dimensions and rendered layout. No new predictions.

The first tier counts sequence pairs derived from RFdiffusion backbone work. The 60 evaluated candidates include ProteinMPNN designs and variants. The method labels do not count unique backbones or imply that only 60 sequences were generated.
