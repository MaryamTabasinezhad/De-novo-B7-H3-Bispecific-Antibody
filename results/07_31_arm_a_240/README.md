# 07_31 Arm A · 240 predictions

[New paired PNG](../../reports/pitchdeck/arma_combined_240.png) uses [07_30 per-model scores](../07_30_arm_a_rank/07_30_models.csv) and the 07_29 layout at 36f30a5. Each point represents one prediction. The 60 antibodies each contribute four models. The original 60-antibody figure is unchanged.

A applies exploratory thresholds from config/filters.yaml to each model. 117/240 meet Fv pLDDT ≥85 and contact pLDDT ≥70. B counts distinct intended residues within 4.5 Å per pose because a single model cannot have a four-prediction hit count. Vertical offsets separate points without changing classifications. Of 240 predictions, 13 contact at least two residues, including 6 clean hits. Eight satisfy both panels. These are model counts, not independent binding measurements.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_31_arm_a_240.py

Verified 240 unique candidate/seed/sample keys, hit labels, marker counts and PNG layout. Ready for review alongside 07_30 rankings. No new inference.

Both x-axes use the 70–100 pLDDT range. Smaller markers reduce overlap in the observed 85.22–91.31 range.

[Explicit 70–100 PNG](../../reports/pitchdeck/arma_240_x70_to_100.png) matches arma_combined_240.png with bold ticks and labeled x-axis limits.
