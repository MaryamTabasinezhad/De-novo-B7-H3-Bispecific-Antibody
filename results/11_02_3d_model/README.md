# 11_02 · B7-H3 × TfR1 illustrative 3D model

Download [the standalone HTML viewer](11_02_viewer.html) and open locally to rotate, zoom and hide components. [PDB coordinates](11_02_assembly.pdb) contain seven separate chains. Dashed lines appear only in the viewer and preview.

![Illustrative assembly](11_02_preview.png)

| Chains | Source |
|---|---|
| A/L | [412-MPNN025](../07_25_fab_process/07_25_Fab_A.pdb), seed 101 sample 1 |
| B/M | [B152](../07_25_fab_process/07_25_Fab_B.pdb), seed 101 sample 1 |
| K/H | [1HZH](https://www.rcsb.org/structure/1HZH) Fc, ATOM records from residue 239 onward, glycans excluded |
| S | ab_242_dldesign_3_HL, TfR1 repository 097080d, AF3 job 28922894 seed 101 sample 0 |

Each fragment retains its internal coordinates. The Y layout and single scFv near the B-side Fc terminus are illustrative choices. The Fc is a structural reference. No pairing mutations, covalent hinge or Fc–scFv linker were modeled. Targets are excluded. Distances between components have no predictive meaning. Neither simultaneous binding nor physical feasibility follows from this layout.

Reused 07_25 coordinate extraction and sequence mapping at 0a6c8a3. Reference downloaded 2026-12-16 with curl from https://files.rcsb.org/download/1HZH.pdb retaining H/K ATOM records from 220 for provenance. Requires the original local TfR1 prediction.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 python3 results/11_02_3d_model/11_02_build.py

Visualization complete. Verified five source sequences against 11_01, inspected the preview and checked separate component distances (minimum 8.37 Å). Tested viewer handlers with a simulated canvas in Node. Browser rendering remains unchecked. Next resolve the junctions and review the failed Fab geometry before interpreting any intact construct.
