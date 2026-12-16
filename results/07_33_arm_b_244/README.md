# 07_33 Arm B predictions

[Plot](../../reports/pitchdeck/armb..png) and [contacts](07_33_contacts.csv) complete. Uses 07_32 scores and AF3 CIFs under /scratch/ghaedi/mab/ at the Source paths in 07_32_models.csv. Follows 07_31 with expanded y ranges. Applied the same exploratory Fv and contact pLDDT thresholds (85 and 70) for comparison. 165/244 pass. 91 contact at least two intended Arm B residues within 4.5 Å, including clashes. 62 meet both criteria. These include 120 cropped and 124 intact predictions in the overall denominator. Review intact hits separately next.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_33_arm_b_244.py

Local CPU only. Checked 244 points per panel, all 116 shortlist counts against 06_02 and 21 intact Fv hits against 07_10. Inspected PNG layout.
