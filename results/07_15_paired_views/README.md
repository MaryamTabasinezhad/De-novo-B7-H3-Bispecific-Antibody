# 07_15 · Four dual-Fv predictions on B7-H3

[![Comparison of four predicted complexes](07_15_preview.jpg)](07_15_comparison.png)

Red shows the 4Ig B7-H3 ectodomain, blue Arm A and green Arm B. Heavy chains use the darker shade. PNG figures have transparent backgrounds. GLB files are rotatable cartoons. Use the original mmCIF files for atomic measurements.

| Pair | Index | Seed/sample | HA–LA / HB–LB contacts | Files |
|---|---:|---|---|---|
| A205/B251 | 246 | 101/0 | 200 / 223 | [PNG](07_15_A205_B251.png) · [GLB](07_15_A205_B251.glb) · [CIF](07_15_A205_B251.cif) |
| A229/B101 | 210 | 202/1 | 230 / 160 | [PNG](07_15_A229_B101.png) · [GLB](07_15_A229_B101.glb) · [CIF](07_15_A229_B101.cif) |
| A86/B127 | 69 | 101/1 | 254 / 271 | [PNG](07_15_A86_B127.png) · [GLB](07_15_A86_B127.glb) · [CIF](07_15_A86_B127.cif) |
| A135/B272 | 187 | 202/1 | 276 / 232 | [PNG](07_15_A135_B272.png) · [GLB](07_15_A135_B272.glb) · [CIF](07_15_A135_B272.cif) |

These are rows 2–5 of the [07_13 review order](../07_13_dual_fv/07_13_pairs.csv). The first row had [crossed H/L pairing](../07_14_fv_views/#pairing-check). Grouping atoms by chain and counting interchain heavy-atom pairs within 4.5 Å with scipy.spatial.cKDTree.count_neighbors confirmed zero HA–LB and HB–LA contacts for all four displayed samples.

Only A205/B251 met the two-residue contact rule for both patches, once in four predictions. Its displayed sample has two B–target atom pairs below 2 Å. The other three pairs each had three B hits and zero A hits. No full IgG or experimentally established binding is shown. Next review pose uncertainty and steric compatibility before interpreting any candidate.

## Reproduction

Original coordinates copied byte-for-byte from /scratch/ghaedi/mab/fab_category_outputs/fab_AB_pairs/index_<index>/fabAB_<A>_<B>/seed-<seed>_sample-<sample>/*_model.cif using the table above (AF3 array 22030421). No new inference. The [07_14 renderer](../07_14_fv_views/) keeps the original coordinates and uses independent projections, approximate strand arrows and Blender 4.2.8 Cycles. The default 07_14 colors are unchanged.

    source config/hpc/rorqual.sh
    module load blender/4.2.8
    PAIRED_VIEWS=1 OMP_NUM_THREADS=1 EXPORT=1 blender -b -t 2 --python-exit-code 1 -P tools/07_fab_categories/07_14_render.py
    module load scipy-stack/2026a
    python3 tools/07_fab_categories/07_15_panel.py
