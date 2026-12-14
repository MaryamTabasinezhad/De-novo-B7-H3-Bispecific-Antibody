# 07_10 · Single-arm review against intact human 4Ig B7-H3

[Arm A](07_10_arm_A.csv) · [Arm B](07_10_arm_B.csv) · 356 AF3 samples across 89 modeled candidates. One row per design ID. Review order prioritizes repeat contacts and cannot establish affinity.

| Inventory | Modeled | Unscored | At least two hits in four samples |
|---|---:|---:|---:|
| A parents | 40 | 0 | 2 |
| A pilot redesigns | 2 | 0 | 0 |
| A 412/421 full Fab | 18 | 182 | 0 |
| A breadth | 0 | 1492 | — |
| A framework rejects | 0 | 20 | — |
| B parents | 29 | 0 | 4 |
| B pilot redesign | 0 | 1 | — |

A232 and B282 lead on repeat contacts. Their representative poses differ from the nearest other-seed poses by 61.69 and 36.79 Å respectively. B282 has one atom pair below 2 Å in the displayed sample. Only A412-MPNN025 among the 18 new full Fabs hit the patch, once, with one close pair. Next, review pose agreement, glycan and membrane compatibility and dual-arm evidence before advancement.

## Reading the tables

- Blank measurements mean unavailable or inapplicable. Unmodeled entries have no order. B282 VH S31T timed out. The 600 B backbones lack a verified sequence table. Historical cropped-only screens, references and dual complexes are outside this inventory.
- Hits counts samples with at least two distinct intended residues within 4.5 Å of variable-domain heavy atoms. Chain T positions 1–438 map to CD276 29–466. A uses 126–129 and B uses 228, 229, 232, 234, 236, 238, 240, 241. Hit_seeds counts seeds with hits. Clean_hits excludes hits with AF3 clash flags or any Fv–target atom pair below 2 Å.
- Other prediction fields come from one sample. Prefer a hit, then absence of an AF3 clash, more patch residues, higher maximum H/L-to-target ipTM, higher AF3 ranking score and finally earlier seed/sample. Provisional review order sorts by Hits, Hit_seeds, Clean_hits, representative hotspot count and maximum chain-to-target ipTM descending, then ID.
- Hotspots and Canonical give the count and positions for that sample. Contact_pairs counts all contacting residue pairs including off-patch contacts. Lower Contact_PAE_A is better. It averages both PAE directions over these unique pairs in Å. Higher Fv and contacting Fv mean Cα pLDDT indicate higher local confidence. Lower cross-seed RMSD is better. It is the minimum Fv Cα RMSD against either other-seed sample after fitting all target Cα atoms. Target flexibility can increase it.
- Prefer higher H_target_ipTM and L_target_ipTM for the antigen interface. Global ipTM includes heavy/light interactions. pTM and AF3_score describe the complex. Full Fab models include constant domains in native AF3 scores. Cross-format comparisons require caution.
- Parent columns describe starting backbones only. N104 first NAG distance and signed nominal and tilted membrane clearances are in Å. Negative clearance indicates plane penetration. Parent close pairs count separations below 2 Å. CDR cysteine, new sequon and four-residue repeat annotations apply to the breadth screen only. Empty annotations there indicate no corresponding flag. Sequence liabilities and final-pose glycan and membrane assessments remain incomplete.

## Reproduction

From the project root on Rorqual with original AF3 seeds 101 and 202 and two samples each

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_10_selection.py

Read-only inputs beneath /scratch/ghaedi/mab/ are fab_category_outputs/fab_A_only and fab_category_outputs/fab_B_only (22030417 and 22030418), 04_16_loop_hypotheses/{27785535,27790007}, 04_26_arm_a_sequence_pilot/{27789933,27790229} and 04_29_arm_a_af3_cohort/models (28455812). No new inference. The script uses tracked 04_22 geometry, 04_28 sequences and 05_04 screens. The 06_04 campaign had no saved models at review. Refresh breadth and timed-out entries if predictions become available. The log /scratch/ghaedi/mab/05_05_arm_b_breadth_mpnn/logs/screen_28457758.err records a missing geometry input at execution.

Adapted the 04_15 contact mapping and TfR1 04_05 cross-seed comparison (TFR1_SCFV 2d0f5c6) for separate H/L chains. Verified unique IDs, four samples per scored row, pilot comparisons and parent hit distributions against [07_08](../../reports/07_08_arm_a_contact_review.md) and [07_09](../../reports/07_09_arm_b_contact_review.md).
