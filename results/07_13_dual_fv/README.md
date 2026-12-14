# 07_13 · Arm A + Arm B on one human B7-H3 ectodomain

**Pairing correction** — The A275/B20 dual hit has crossed heavy/light partners despite passing the overlap screen. A205/B251 has intended pairing and two B–target overlaps. See the [chain audit](../07_14_fv_views/#pairing-check).

[One row per combination](07_13_pairs.csv) · [All sample measurements](07_13_samples.csv) · [Parent sequences](../07_11_design_inventory/README.md)

The AF3 campaign labeled “dual-Fab” co-modeled two Fvs with B7-H3. HA/LA and HB/LB are the four variable chains. T is CD276 residues 29–466 (UniProt Q5ZPR3). These structures contain no CH1/CL, hinge or Fc. They cannot establish whole-IgG reach, simultaneous binding or affinity.

## Reading the tables

- Index is the original zero-based input index from the 40 × 29 shortlist. Models counts predictions found. Blank metrics on unmodeled rows mean no data. Use Arm_A and Arm_B to join the sequence inventories.
- A_hits and B_hits count samples contacting at least two distinct intended residues via any heavy atoms within 4.5 Å. Arm A uses canonical 126–129 and B uses 228, 229, 232, 234, 236, 238, 240, 241. Dual_hits requires both conditions in the **same** sample. Dual_seeds counts seeds with a dual hit.
- No_close_pairs requires zero AF3 clash flag and zero heavy-atom pairs below 2 Å between the two Fvs or either Fv and T. Clean_dual_hits adds this check to Dual_hits. It does not screen glycan, membrane or missing constant-domain geometry.
- One sample supplies all representative metrics. Prefer dual hits, more arms meeting the contact rule, absence of close pairs, more hotspots on the less covered arm, more total hotspots, then native AF3 score. Resolve ties by earliest seed/sample. Order pairs by dual-hit count, clean dual-hit count, summed single-arm hits, then the sample rule. This exploratory order rewards site recovery and is not an affinity ranking.
- Global_ipTM, pTM, AF3_score and AF3_clash come from native summary JSON. H_target_ipTM and L_target_ipTM refer to the corresponding antibody chain versus T. Fv_pLDDT and Contact_pLDDT average Cα confidence over all or contacting Fv residues. Contact_pairs counts distinct Fv–T residue pairs within 4.5 Å anywhere on T. Contact_PAE_A averages both PAE directions across those pairs. No contacts leaves contact confidence blank.

## Cross-seed comparisons

Each sample uses the closest of two predictions from the other seed (101 versus 202), minimizing combined Fv Cα RMSD after rigidly fitting all 438 antigen Cα atoms. Other_seed_sample identifies the comparison sample. Pair_LRMSD_A and each arm's LRMSD_A use this same fit and partner. Target flexibility may contribute. Individual arm values need not be their independent minima.

For iRMSD8_A and iRMSD10_A, define an interface separately for each arm in the row's sample. Include residues on both partners with an interpartner heavy-atom distance ≤8 or ≤10 Å. Fit the corresponding interface Cα atoms jointly and report their RMSD in Å, leaving fewer than three residues blank. The residue counts include both sides. These directional model-to-model comparisons use no experimental reference. A low local RMSD alone does not show that contacts recur. RMSDs are descriptive and do not enter the sort.

## Reproduction

Read-only reanalysis of existing AF3 outputs, seeds 101 and 202, two samples each. Original arrays 22030421, 22030424, 22030425 and 23455046 are recorded in the [campaign history](../07_03_fab_AB_pairs/README.md). Paths are /scratch/ghaedi/mab/fab_category_inputs/fab_AB_pairs/index_<i>.json and /scratch/ghaedi/mab/fab_category_outputs/fab_AB_pairs/index_<i>/fabAB_<A>_<B>/seed-<seed>_sample-<sample>/. Uses tracked 05_03 shortlist order and 07_11 parent sequences. Adapted 07_10_selection.py and prepare_fab_category_input.py for five chains. Run from project root.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_13_dual_fv.py

## Results and checks · 2026-12-14 UTC

Verified 1,160 unique pairs, 282 with four predictions and 878 without predictions. All 1,128 unique samples matched the five expected sequences and all parent chains matched 07_11. The current file audit covers two more pairs than the 280 in report 07_08. Both simultaneous hits match that report. Independent contact enumeration and full JSON decoding reproduced the four contact PAE means for those hits.

| Pair | Index | Seed/sample | Hits | A / B contact PAE (Å) | A / B iRMSD10 (Å) | Close pairs below 2 Å |
|---|---:|---|---:|---|---|---|
| A275/B20 | 154 | 202/0 | 1/4 | 22.42 / 26.28 | 30.29 / 29.37 | 0 |
| A205/B251 | 246 | 101/0 | 1/4 | 26.20 / 27.81 | 34.71 / 17.47 | 2 between B and target |

Neither pose reproduced simultaneous contacts across seeds. Review the uncertain interfaces and close contacts before any full-format assessment. No new inference was run.
