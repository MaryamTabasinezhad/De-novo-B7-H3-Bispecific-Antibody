# 11_03 · Two Fabs on one human 4Ig B7-H3 ectodomain

[Download PDB](11_03_complex.pdb) · [Download HTML and open locally](11_03_viewer.html) · [Contact distances](11_03_contacts.csv) · [Component checks](11_03_distances.txt)

![Restrained complex](11_03_preview.png)

## Interpretation

An epitope-restrained rigid fit produced a single geometric hypothesis. The requested contacts drove the fit. It provides no independent evidence of binding, affinity or specificity. It does not rescue the [failed independent Fab screens](../07_38_fab_review/). Standalone AF3 fragment confidence values do not score this assembly.

| Component | PDB chains | Imposed B7-H3 residues | All intended residues within 4.5 Å |
|---|---|---|---|
| 412-MPNN025 | A/L | 127, 129 | 127, 128, 129 |
| B152 | B/M | 228, 229 | 228, 229, 232 |
| Reference Fc | K/H | — | — |
| ab_242_dldesign_3_HL | S | — | — |
| Human CD276 | T | — | Canonical 29–466 |

Used [11_02](../11_02_3d_model/) at 0b2e9c2 and data/processed/target_ensemble/human_4ig_afdb_v6_oriented.pdb. The existing scripts assess poses or render them. This direct fit adds simultaneous restraints. Reused the project contact definitions and 11_02 viewer. Four rigid groups comprise the two Fabs, Fc with the illustrative B-side scFv placement, and one fixed antigen. No sequence changes or new AF3 inference.

## Reproduction

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    export OPENBLAS_NUM_THREADS=1
    python3 results/11_03_complex/11_03_fit.py 0 0
    python3 results/11_03_complex/11_03_check.py

Single deterministic start, zero initial axial twists. SciPy L-BFGS-B minimized squared deviations from 3.8 Å nearest heavy-atom distances to broad variable-loop windows (weight 10) and 10 Å Fab-to-Fc terminal Cα gaps (2). Additional one-sided penalties discourage intergroup distances below 3.25 Å (3) and antibody z below 18 Å (1) in the oriented target frame. These exploratory display parameters are not advancement criteria. Increasing the 160-iteration pilot cap to 600 allowed convergence in 284 iterations.

Re-read all eight chains from the PDB. The closest intergroup distance was 3.25 Å. Nearest antibody distance to a glycosylation-site ND2 was 11.91 Å at N104. No explicit glycans, membrane, solvent, side-chain relaxation or binding-energy calculation. The two hinge gaps are about 10 Å and the Fc-to-scFv gap is 16.15 Å. These Cα distances leave covalent continuity and disulfide geometry unresolved. Dashed lines are visual aids. Preview inspected and viewer JavaScript syntax checked. Browser rendering unverified.

Next assess junction closure, glycan and membrane context, and independent pose recovery before considering advancement.
