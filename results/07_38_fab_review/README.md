# 07_38 · Full-Fab comparison on intact B7-H3

Reviewed 18 Arm A and two Arm B candidates with four existing AF3 predictions each. Prioritized repeated contacts with at least two intended residues within 4.5 Å, then checked clashes, membrane clearance and target confidence. Neither arm qualifies for assembly. This comparison excludes Fv-only models.

| Arm | Best available site recovery | Finding |
|---|---|---|
| A | arma_412_mpnn025_fullfab | Only qualifying site hit in 72 models. Seed 101 sample 1 touched 127 and 129. Minimum protein distance 1.656 Å, nominal clearance −23.77 Å and both target chain ipTM values 0.10. Reject this pose. |
| B | B152 | Two of four models touched 228 with 232 or 229, both in seed 101. Neither repeated in seed 202. Both hits had H/T and L/T ipTM 0.10. All four failed the original geometry screen. B248 never contacted two intended residues. |

[Arm A geometry](07_38_geometry.tsv) · [Coverage and exact paths](07_38_coverage.tsv) · [Arm B geometry](../04_23_arm_b_bound_pose/04_23_per_sample.tsv) · [Arm B contacts](../07_33_arm_b_244/07_33_contacts.csv)

Adapted tools/06_af3_validation/04_29_arm_a_cohort.py at bd53789 to the actual nested model paths and numbered outputs. Initial direct lookup found zero. Reused jobs 27789933, 27790229 and 28455812 plus the existing Arm B 04_23 results. No new inference. On Rorqual run from the project root

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    export OPENBLAS_NUM_THREADS=1 PYTHONPATH="$PWD/tools/06_af3_validation:$PWD/tools/04_design_sequence:$PWD/tools/07_fab_categories"
    python3 -B results/07_38_fab_review/07_38_review.py screen results/07_38_fab_review

The original coverage check exits 1 after writing both tables because only 72 of 800 planned models exist following cancellation. All eight pilot rows matched 04_26 exactly. No 06_04 sample models found under /scratch/ghaedi/mab/06_04_arm_a_breadth_af3/models. Review remains limited to available predictions. Require repeatable, physically plausible full-Fab poses before pairing.
