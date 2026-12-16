# 07_29 Arm A seminar figures

Source [07_10](../07_10_arm_selection/07_10_arm_A.csv) at 5a1c3fd. All 60 scored candidates, four predictions each. No new inference.

- [Local confidence](../../reports/pitchdeck/arma_local_confidence.png) uses retrospective descriptive thresholds from config/filters.yaml, chosen after reviewing scores. The 85 Fv cutoff retains all candidates. A contact mean of at least 70 retains 34 of 60 pooled candidates. Contacting Fv residues can lie outside the intended interface. This screen does not change advancement criteria.
- [Site contacts](../../reports/pitchdeck/arma_site_contacts.png) uses the original 07_10 definitions. Eleven had hits and five had clean hits. Deterministic vertical offsets separate nearby points for display only. Each plot combines all 60 candidates. A232 alone met the separate repeatability criterion. The two figures are independent comparisons.

Adapted 07_19_gate_plots.py. Reproduce from the repository root with JSON-compatible YAML settings.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_29_arm_a_gates.py

Verified counts and reviewed both 3840 × 2160 plots. Ready for presentation. Binding remains unverified.

[Paired PNG](../../reports/pitchdeck/arma_side_by_side.png) and [vector PDF](../../reports/pitchdeck/arma_side_by_side.pdf) use a single 16∶9 layout. The [combined filename](../../reports/pitchdeck/arma_combined.png) uses larger green and gray circles and stronger green shading in both panels. Confidence is on the left and site hits on the right. Both panels use green circles for candidates meeting the shaded criterion and gray circles for the rest. B includes all site hits, including those with clashes. Only panel B uses vertical offsets. Verified 60 markers per panel, PNG dimensions and embedded PDF fonts.

Paired PNG dimensions match 07_19_06_confidence.png at 3200 × 1800, with two 1184 × 729 plotting areas at the reference positions. The vector PDF shares the same layout.

[Green and gray PNG](../../reports/pitchdeck/arma_green_gray.png) matches the side-by-side PNG. The standalone plots use the same marker colors.
