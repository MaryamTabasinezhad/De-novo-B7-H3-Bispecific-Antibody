# 07_18 · Structural screening for the B7-H3 seminar

[Four-slide PDF](07_18_screening.pdf) · [Counts and retained design IDs](07_18_single_arm_counts.csv)

| Figure | Interpretation |
|---|---|
| [Single-arm retention](07_18_01_retention.png) | Denominators are 60 A and 29 B designs with four intact-target predictions. Each screen adds a requirement. |
| [Six repeated hits](07_18_02_designs.png) | A232, B282, B50 and B114 had a hit in both seeds and at least two clean hits in total. The two clean hits need not span both seeds. Contact PAE and pose RMSD bars start at zero and end at 32 and 85 Å respectively. |
| [Joint contact heatmap](07_18_03_joint_contacts.png) | Each cell counts samples, including repeat predictions of the same pair. Only two samples reached both patches. |
| [Pair audit](07_18_04_pair_audit.png) | A275/B20 showed crossed H/L pairing. A205/B251 paired correctly but had two Arm B–target atom pairs below 2 Å. |

These are retrospective descriptive screens. They do not change advancement policy or establish binding. The paired study used the historical 40 × 29 parent library and is separate from the single-arm retention analysis. Neither unevaluated designs nor unmodeled combinations count as failures. Samples are repeated predictions, not independent experimental replicates.

## Inputs and methods

The [07_11 inventories](../07_11_design_inventory/) supply the [07_10 single-arm metrics](../07_10_arm_selection/). The hit rule uses heavy-atom distances ≤4.5 Å to at least two distinct intended residues on CD276. A uses 126–129 and B uses 228, 229, 232, 234, 236, 238, 240 and 241. A clean hit excludes the AF3 clash flag and Fv–target distances below 2 Å. Each design has seeds 101 and 202 with two samples each. Representative pose metrics follow 07_10. Whole-ectodomain alignment can incorporate domain motion.

The [07_13 per-sample table](../07_13_dual_fv/) supplies 1,128 five-chain predictions over 282 pairs. Compared both dual-hit rows with the [07_14 H/L audit](../07_14_fv_views/#pairing-check). Recounted HA–LA, HB–LB, HA–LB and HB–LA using scipy.spatial.cKDTree.count_neighbors at 4.5 Å from /scratch/ghaedi/mab/fab_category_outputs/fab_AB_pairs/index_154/fabAB_A275_B20/seed-202_sample-0/ and /scratch/ghaedi/mab/fab_category_outputs/fab_AB_pairs/index_246/fabAB_A205_B251/seed-101_sample-0/ (array 22030421). Counts matched 0/0/242/243 and 200/223/0/0 respectively. The plotting script uses the durable audit. No new predictions were run.

## Reproduction

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_18_screening.py

Matplotlib 3.10.8. Verified the four 3200 × 1800 PNGs, PDF page count and unique sample keys. Next, use the [paired structures](../07_17_polished_views/) to discuss geometry and uncertainty.
