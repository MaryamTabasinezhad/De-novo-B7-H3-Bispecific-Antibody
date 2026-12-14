# 07_21 · Biparatopic B7-H3 graphical abstract

[Seven-slide presentation](07_21_seminar.pdf) · [4K PNG](07_21_schematic.png) · [PDF](07_21_schematic.pdf) · [Editable SVG](07_21_schematic.svg)

![Two design paths from the B7-H3 patches to a paired Fv prediction and proposed IgG](07_21_schematic.png)

The left projection marks the selected residues on 9LY6 chain A. The arrow measures centroid separation. Blue and green track arms A and B. Domain loops and sequence tiles are schematic. Counts below them give backbone and recovered VH/VL sequence totals. Funnels include RF2 screening and selection of one parent per retained task.

In the [A205 + B251 prediction](../07_15_paired_views/), B7-H3 is red. This example had two close atom pairs below 2 Å. The other dual hit had crossed chain partners. The IgG beyond the dashed line shows a proposed format. Paired full-Fab geometry remains to be established.

The new deck keeps slides 2–7 from [07_20, including methods and speaker notes](../07_20_workflow/). No new predictions. The SVG and PDF embed the existing paired molecular rendering as a raster image.

## Reproduce from the project root

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    mkdir -p work/07_21_schematic
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_21_schematic.py
    pdfseparate -f 2 -l 7 results/07_20_workflow/07_20_seminar.pdf work/07_21_schematic/page-%d.pdf
    pdfunite results/07_21_schematic/07_21_schematic.pdf work/07_21_schematic/page-{2..7}.pdf results/07_21_schematic/07_21_seminar.pdf
