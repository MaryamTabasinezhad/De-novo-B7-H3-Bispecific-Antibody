# 07_28 Arm A pooled Fv confidence

[4K PNG and editable PowerPoint](../../reports/pitchdeck/) replace the original repeatability plot. All 60 scored 07_10 candidates share one axis ordered by increasing mean Fv pLDDT. Each position is listed in the notes. Colors use the retrospective 07_29 confidence cutoffs from config/filters.yaml. All 60 meet 85 for Fv and 34 also meet 70 for contact pLDDT. No binding inference.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    mkdir -p reports/pitchdeck
    python3 tools/07_fab_categories/07_28_arm_a.py

Verified source names and values against slide shapes, candidate IDs in notes, XML relationships and PNG layout. Desktop PowerPoint unavailable. Ready for pitch use. Binding remains unverified.
