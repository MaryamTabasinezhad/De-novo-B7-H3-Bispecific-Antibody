# 07_22 · Why these two B7-H3 epitopes?

[4K PNG](07_22_epitopes.png) · [PDF](07_22_epitopes.pdf) · [SVG with editable labels](07_22_epitopes.svg)

![Reference contacts and selected patches on the same B7-H3 model](07_22_epitopes.png)

**Arm A** targets the membrane-distal IgV1 FG loop. [8H9 mapping](https://pubmed.ncbi.nlm.nih.gov/26487718/) supports this region, and the project exposure screen identified R127 and F129. **Arm B** targets an exposed IgC1 surface separated from Arm A in both structures. Its proposed binding footprint remains unvalidated. The [selection rationale](../../reports/02_01_epitope_evidence.md) and [geometry record](../../reports/02_02_geometry_check.md) distinguish separation from simultaneous Fab reach.

## Reading the projections

Both panels show the same orientation and scale of human CD276 residues 29–466 from [AlphaFold DB Q5ZPR3](https://alphafold.ebi.ac.uk/entry/Q5ZPR3) v6. [9LY6](https://www.rcsb.org/structure/9LY6) chain A lacks coordinates for residues 179–185, so it would omit several 20G5 contacts. The 61.6 Å arrow represents the distance between selected heavy-atom centroids on the model. The corresponding value in 9LY6 is 62.0 Å.

The left panel projects reference contacts by canonical residue number after checking amino acid identities. A contact requires an antigen heavy atom within 4.5 Å of a binder heavy atom in the indicated PDB chain pair. Numbers apply to these specific chains and cutoff. The right panel shows the [design inputs](../../config/epitopes.yaml). Shared residues alone cannot establish competition.

| Reference | Contact residues on CD276 | Shared with selected patch |
|---|---|---|
| T3CL11, [9LME](https://www.rcsb.org/structure/9LME) antigen A and nanobody F | 64, 66, 68, 72, 73, 74, 75, 78, 81, 85, 86, 87, 88, 123, 125, 129 | F129 with A |
| 20G5, [9LY5](https://www.rcsb.org/structure/9LY5) antigen C and Fab A/B | 175, 177, 179, 180, 181, 182, 183, 184, 185, 187, 221, 223, 228, 230 | Q228 with B |

The shaded atom drawings prioritize highlighted residues over background atoms, including occluded positions. They are schematic projections. PDF and SVG embed the molecular drawings as raster layers. Antibodies, glycans and membrane are omitted.

## Reproduce

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_22_epitopes.py

Figure complete. Present before the [design schematic](../07_21_schematic/). The next scientific question is whether both Fabs can engage the same native antigen.
