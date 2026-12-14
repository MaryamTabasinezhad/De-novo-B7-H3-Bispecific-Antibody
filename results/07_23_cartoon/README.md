# 07_23 · Selecting two epitopes on human B7-H3

[Editable PowerPoint](07_23_cartoon_editable.pptx) · Select text or lines directly. Ungroup the membrane to edit individual elements. Each ribbon is a separate embedded image. The slide uses DejaVu Sans.

[4K slide](07_23_cartoon.png) · [PDF](07_23_cartoon.pdf) · [SVG with editable labels](07_23_cartoon.svg)

![Matched ribbon cartoons show four B7-H3 domains, two reference footprints, the selected epitopes and a schematic membrane](07_23_cartoon.png)

The left cartoon maps the [07_22 reference contacts](../07_22_epitopes/) onto the same ectodomain as the right cartoon. Blue and green mark the [selected residues](../../config/epitopes.yaml). Gray ribbons alternate by domain for orientation. The membrane and dashed connections are guides. The rendering omits glycans, antibodies and transmembrane residues.

[UniProt Q5ZPR3](../../data/raw/uniprot/Q5ZPR3.txt) assigns IgV1 to 29–139, IgC1 to 145–238, IgV2 to 243–357 and IgC2 to 363–456. The Arm A FG loop is membrane-distal. The [selection record](../../reports/02_01_epitope_evidence.md) describes the 8H9 evidence and exposure screen. Arm B includes a strand in IgC1 and linker residues Q240 and R241. Its broad exposed surface offers a second site on the same molecule. These criteria support a hypothesis without establishing superiority over other patches.

The [three-dimensional centroid distances](../../metadata/epitope_pair_geometry.csv) are 61.6 Å in the predicted unbound model and 62.0 Å in the antibody complex. Neither value measures membrane clearance or hinge reach. The next step is to evaluate whether both Fabs can engage together in the native setting.

## Rendering

Both panels use the same camera, scale and AlphaFold DB Q5ZPR3 v6 coordinates for residues 29–466. The [script](../../tools/07_fab_categories/07_23_cartoon.py) adapts 07_17 DSSP to the intact ectodomain and reuses the 07_14 Blender ribbon geometry. GROMACS assigns secondary structure with pseudo-hydrogens. Flat arrows follow consecutive strand assignments. The figure embeds raster cartoons with vector text in PDF and SVG. Rendered and inspected with no new prediction jobs.

    source config/hpc/rorqual.sh
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    module load scipy-stack/2026a gromacs/2024.6
    python3 tools/07_fab_categories/07_23_cartoon.py dssp
    module unload gromacs/2024.6
    module load blender/4.2.8
    blender -b -t 2 --python-exit-code 1 -P tools/07_fab_categories/07_23_cartoon.py -- render
    python3 tools/07_fab_categories/07_23_cartoon.py figure
