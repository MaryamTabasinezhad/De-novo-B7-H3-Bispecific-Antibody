# 07_16 · Comparing four dual-Fv poses

[Fixed-reference comparison](07_16_improved.png) · [Each model's own aligned surface](07_16_aligned_surfaces.png) · [16-sample selection and chain scores](07_16_selection.csv) · [Original figure](../07_15_paired_views/07_15_comparison.png)

Use the fixed reference to compare placements. Use the second figure to inspect differences in antigen conformation. Both use the same orthographic camera, center, scale and orientation. Interpreting apparent intersections of an Fv with a substituted reference as physical clashes would be misleading. All contact counts and confidence scores come from the original predictions.

## Pose selection and interpretation

Four AF3 samples per design came from seeds 101 and 202 with two samples each. For each design, require that the smaller intended H/L contact count exceed both crossed counts. AA, AB, BA and BB count heavy-atom pairs within 4.5 Å, with heavy-chain arm first. This is a descriptive pairing screen. Prefer a simultaneous patch hit, then the highest full-precision AF3 ranking score among eligible samples. The raw top scorers for indices 246 and 210 have crossed chains. The retained dual hit at 246 outranks a slightly higher scoring paired miss under the contact-first rule.

| Pair | Seed/sample | Antigen fit RMSD (Å) | VH / VL vs T, A | VH / VL vs T, B | Patch A / B residues contacted |
|---|---|---:|---|---|---|
| A205 + B251 | 101/0 | 0.0 | 0.16 / 0.13 | 0.09 / 0.12 | 3 / 2 |
| A229 + B101 | 202/1 | 20.2 | 0.10 / 0.12 | 0.10 / 0.11 | 0 / 5 |
| A86 + B127 | 101/1 | 9.6 | 0.10 / 0.13 | 0.14 / 0.12 | 0 / 3 |
| A135 + B272 | 101/1 | 17.9 | 0.09 / 0.09 | 0.17 / 0.23 | 0 / 2 |

HA, LA, HB and LB are the four chain-to-T entries of chain_pair_iptm, indexed using the summary JSON chain order. No combined Fv ipTM was inferred. A135/B272 changes from 202/1 in 07_15 to [101/1](07_16_A135_B272.cif) here. Its new pose has three A–target atom pairs below 2 Å. A205/B251 has two B–target pairs below 2 Å. It is the only pair with a dual hit, in one sample. These low-confidence Fv placements do not establish biparatopic binding or intact IgG geometry.

## Geometry and rendering

A proper rigid least-squares transform fits 438 matched T Cα atoms (CD276 29–466) to A205/B251 seed 101 sample 0. Both Fvs move with their own target. RMSD measures the residual antigen mismatch, not ligand RMSD. The fixed version displays the reference antigen in all four panels. The second retains each transformed antigen. Blue and green cartoons show Arm A and Arm B.

The #D9D9D9 matte surface approximates the solvent-excluded envelope using a 0.65 Å grid, heavy-atom radii C 1.70, N 1.55, O 1.52 and S 1.80 Å, probe expansion and erosion by 1.4 Å, cavity filling and smoothing. Each face uses its nearest target atom to color canonical patch A (126–129) pale blue and B (228, 229, 232, 234, 236, 238, 240, 241) pale green. Occlusion may hide patch areas. The [07_13 sample measurements](../07_13_dual_fv/07_13_samples.csv) define hits using two or more intended residues per arm within 4.5 Å in the same model. Dual-hit counts cover all four original samples. Chain scores and residue counts describe the displayed sample.

## Reproduction

Read the three unchanged [07_15 CIFs](../07_15_paired_views/) and the new CIF here. The initial selection used 07_16_align.py --select with ranking CSVs, summary confidence JSONs and model CIFs under /scratch/ghaedi/mab/fab_category_outputs/fab_AB_pairs/index_{246,210,69,187}/fabAB_<A>_<B>/ (AF3 array 22030421). The selection CSV preserves those scores for offline rendering. Blender 4.2.8 reuses the 07_14 ribbon code. Temporary geometry and renders live under work/07_16_aligned_views/. No inference was run.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_16_align.py
    module load blender/4.2.8
    OMP_NUM_THREADS=1 blender -b -t 2 --python-exit-code 1 -P tools/07_fab_categories/07_16_render.py
    python3 tools/07_fab_categories/07_16_panel.py

Next, inspect the original interfaces and antigen domain motion before interpreting differences in pose.
