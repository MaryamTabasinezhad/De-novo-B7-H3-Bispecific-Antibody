# 07_14 · Predicted Fv complexes with human 4Ig B7-H3

[![Comparison of three low-confidence poses](07_14_preview.jpg)](07_14_comparison.png)

Open the original mmCIF in ChimeraX for atomic inspection. Download the GLB for a rotatable color cartoon. PNGs have transparent backgrounds. Gray represents T (CD276 residues 29–466), blue represents A and orange represents B. The heavy chains are darker.

| Model | Seed / sample | Coordinates | Cartoon | Figure |
|---|---|---|---|---|
| A232 | 202 / 1 | [mmCIF](07_14_A232.cif) | [GLB](07_14_A232.glb) | [PNG](07_14_A232.png) |
| B282 | 101 / 1 | [mmCIF](07_14_B282.cif) | [GLB](07_14_B282.glb) | [PNG](07_14_B282.png) |
| A205 + B251 | 101 / 0 | [mmCIF](07_14_A205_B251.cif) | [GLB](07_14_A205_B251.glb) | [PNG](07_14_A205_B251.png) |

The first two rows use the [single-arm review](../07_10_arm_selection/) leaders by contact repeatability. B282 has one Fv–target atom pair below 2 Å. The [paired model](../07_13_dual_fv/) is an independent prediction with two B–target atom pairs below 2 Å. No Fc, hinge or constant domains are present. The poses have low interface confidence and do not establish binding.

## Pairing check

Counted interchain heavy-atom pairs within 4.5 Å using scipy.spatial.cKDTree.count_neighbors on mmCIF ATOM coordinates. A232 and B282 have 375 and 288 intended H/L contacts. The two simultaneous-contact samples differ in pairing.

| Model | HA–LA | HB–LB | HA–LB | HB–LA |
|---|---:|---:|---:|---:|
| A205/B251, index 246, 101/0 | 200 | 223 | 0 | 0 |
| A275/B20, index 154, 202/0 | 0 | 0 | 242 | 243 |

A275/B20 exhibits crossed pairing and was excluded from the comparison. The earlier 07_13 overlap flag did not test chain identity. Neither simultaneous-contact sample satisfies both intended H/L pairing and the earlier close-contact check. Review chain pairing before interpreting dual poses.

## Sources and reproduction

Original AF3 files under /scratch/ghaedi/mab/fab_category_outputs/ were copied without coordinate changes. Each folder below contains one sample file ending in _model.cif.

- fab_A_only/index_17/fabA_rf2_task232/seed-202_sample-1/ (22030417)
- fab_B_only/index_24/fabB_rf2_task282/seed-101_sample-1/ (22030418)
- fab_AB_pairs/index_246/fabAB_A205_B251/seed-101_sample-0/ (22030421)
- Pairing check only, fab_AB_pairs/index_154/fabAB_A275_B20/seed-202_sample-0/ (22030421)

Blender 4.2.8 Cycles renders smoothed Cα paths. Strand arrows approximate extended backbone geometry and nonlocal O–N proximity. These illustrations are unsuitable for distance measurements. Use the mmCIF for those. Checked the chain meshes and visually reviewed each projection. No new inference.

    source config/hpc/rorqual.sh
    module load blender/4.2.8
    EXPORT=1 blender -b -t 2 --python-exit-code 1 -P tools/07_fab_categories/07_14_render.py
    module load scipy-stack/2026a
    python3 tools/07_fab_categories/07_14_panel.py
