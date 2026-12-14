# 07_25 · Designing a biparatopic antibody against B7-H3

[3200 × 1800 PNG](fab_process.png) · [PowerPoint with editable text](fab_process.pptx)

![Three stages of B7-H3 arm design with a proposed IgG illustration](fab_process.png)

The left column summarizes the [original campaign](../07_20_workflow/) and [paired Fv screen](../07_13_dual_fv/). Only two predictions contacted both patches. One had crossed chains and the other had severe overlaps. See the [chain audit](../07_14_fv_views/#pairing-check).

The right column illustrates the intended format with two **independent** full-Fab predictions from separate studies. Their positions are schematic. The gold hinge and Fc are drawn symbols. No connected IgG coordinates or verified dual engagement are implied. The examples do not represent either dual hit or an advancement decision.

## Estimated protein size

[Chain lengths and higher-precision estimates](07_25_mass.csv) come from the two illustrated Fab coordinate files. The [calculation](../../tools/07_fab_categories/07_25_mass.py) sums average amino acid residue masses and one water per chain. It excludes antigen, glycans and other modifications and makes no disulfide correction. Totals are rounded after addition.

| Component | Amino acids | Approximate kDa |
|---|---:|---:|
| Fab A (226 heavy + 218 light) | 444 | 47.7 |
| Fab B (222 heavy + 213 light) | 435 | 46.5 |
| Both Fabs | 879 | 94.1 |
| Additional hinge and Fc across two heavy chains | 450 | 50.6 |
| Illustrative whole IgG1 | 1,329 | 144.7 |

The whole-antibody estimate assumes secreted human [IGHG1, UniProt P01857](https://www.uniprot.org/uniprotkb/P01857/entry). Each modeled Fab heavy chain already includes the upper hinge through constant-region residue 105. The mass calculation adds the composition of residues 106–330 of the secreted form, including terminal lysine, twice without adding new chain termini. The final Fc, hinge and assembly choices remain open.

## Structural references

- [9LY6](https://www.rcsb.org/structure/9LY6) provided the 20G5-bound B7-H3 ectodomain for the exposure and separation comparison.
- [9LME](https://www.rcsb.org/structure/9LME) provided the T3CL11 contact reference on partial B7-H3.
- [9LY5](https://www.rcsb.org/structure/9LY5) provided the 20G5 heavy and light constant-domain sequences used in the separate Fab models. The antigen used for the design crops came from the human AlphaFold DB model Q5ZPR3 v6. See [epitope evidence](../07_22_epitopes/).

## Inputs and reproduction

The [TfR1 slide](https://github.com/MaryamTabasinezhad/TFR1_SCFV/blob/7de992f/results/seminar/scfv_process.pptx) supplied the layout. The project copy can serve as its own template. The two extracted PDB files preserve H and L coordinates from AlphaFold 3 seed 101, sample 1. The antigen and other chains are omitted.

- [Fab A](07_25_Fab_A.pdb) comes from [A412-MPNN025](../04_29_arm_a_af3_cohort/), array 28455812, at `/scratch/ghaedi/mab/04_29_arm_a_af3_cohort/models/arma_412_mpnn025_fullfab/arma_412_mpnn025_fullfab/seed-101_sample-1/arma_412_mpnn025_fullfab_seed-101_sample-1_model.cif`.
- [Fab B](07_25_Fab_B.pdb) comes from [task 152](../04_23_arm_b_bound_pose/), job 27718731, at `/scratch/ghaedi/mab/04_23_arm_b_bound_pose/27718731/task_152/arm_b_task152_n215/seed-101_sample-1/arm_b_task152_n215_seed-101_sample-1_model.cif`.

The original extraction used the following DSSP command with `extract` in place of `dssp`. These steps reuse the tracked extracts and the 07_14 ribbon renderer.

    source config/hpc/rorqual.sh
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    module load scipy-stack/2026a gromacs/2024.6
    python3 tools/07_fab_categories/07_25_render.py dssp
    module unload gromacs/2024.6
    module load blender/4.2.8
    blender -b -t 2 --python-exit-code 1 -P tools/07_fab_categories/07_25_render.py -- render
    python3 tools/07_fab_categories/07_25_mass.py
    python3 tools/07_fab_categories/07_25_fab_process.py

Figure complete. The text is editable and the antibody is one embedded illustration. Next assess paired full-Fab feasibility before interpreting hinge or Fc placement.

The PNG omits the study tag, the 9LME header reference and the schematic footer note. Use `--png-only` on the final rendering command to preserve the PowerPoint.
