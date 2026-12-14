# 07_24 · Why we selected the two B7-H3 epitopes

**[Lightweight editable PowerPoint (123 KB)](07_24_B7H3_light.pptx)** · [Light slide preview](07_24_B7H3_light.png) · Pale headers, white table cells and two compressed ribbon pictures.

**[Editable one-slide PowerPoint](07_24_B7H3_EDITABLE.pptx)** · [ZIP download](07_24_B7H3_EDITABLE.zip) · 18 text boxes, two editable tables, individual lines and two separate ribbon images.

[Rebuilt one-slide PowerPoint](07_24_B7H3_fixed.pptx) · [Download as ZIP](07_24_B7H3_fixed.zip) · [PDF](07_24_epitope_one_slide.pdf)

The rebuilt file uses an embedded 2560 × 1440 RGB slide image and the same image as a background. It uses the [python-pptx blank template](https://github.com/scanny/python-pptx/blob/master/src/pptx/templates/default.pptx). For editable text, see the original presentation below.

[Image-only PowerPoint](07_24_epitope_viewable.pptx) · For editing, use the original PowerPoint below.

![B7-H3 single slide showing both arms, reference contacts and distances](07_24_epitope_one_slide.png)

[One-slide PowerPoint with speaker notes](07_24_epitope_one_slide.pptx) · [One-page PDF](07_24_epitope_one_slide.pdf) · [Preview](07_24_epitope_one_slide.png)

[Editable PowerPoint](07_24_epitope_rationale.pptx) · [PDF for presenting](07_24_epitope_rationale.pdf) · [View all slides](07_24_preview.jpg)

![Six slides on the selection of two B7-H3 sites](07_24_preview.jpg)

## Presenter notes

1. **Domain order.** The four blocks represent domains of one human B7-H3 molecule. A and B denote the two proposed Fab arms. The diagram simplifies the linker and membrane.
2. **Evidence.** [8H9 mapping](https://pubmed.ncbi.nlm.nih.gov/26487718/) supports the Arm A region. The [selection record](../../reports/02_01_epitope_evidence.md) describes the structural exposure screen behind Arm B. The residue lists are design inputs.
3. **Reference footprints.** The [07_22 comparison](../07_22_epitopes/) projects T3CL11 contacts from [9LME](https://www.rcsb.org/structure/9LME) and 20G5 contacts from [9LY5](https://www.rcsb.org/structure/9LY5) onto the same unbound model. The [07_23 ribbons](../07_23_cartoon/) are embedded pictures. Labels, diagrams and tables are editable.
4. **Alternatives.** The [decision log](../../reports/00_05_decision_log.md) documents the choice to study this pair. No comparative result establishes that other pairs are inferior. The [reference inventory](../../metadata/binder_epitope_evidence.csv) notes homologous regions.
5. **Distance.** The [coordinate table](../../metadata/epitope_pair_geometry.csv) supplies both measurements. The diagram illustrates two definitions. Actual surfaces are irregular. The bound geometry comes from [9LY6](https://www.rcsb.org/structure/9LY6), distinct from the 9LY5 contact map.
6. **Interpretation.** The [geometry report](../../reports/02_02_geometry_check.md) leaves simultaneous engagement unresolved. Next discussion concerns evidence for native same-molecule engagement.

## Reproduction and status

Complete. Six slides, three native tables and two embedded ribbon pictures. Checked the Office package and visually inspected a PDF generated from the same layout. Desktop PowerPoint was unavailable. No new predictions were run.

From the project root with Pandoc 2.18, librsvg, Poppler and ImageMagick available, run the [slide source](../../tools/07_fab_categories/07_24_epitope_rationale.py).

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    python3 tools/07_fab_categories/07_24_epitope_rationale.py
    D=results/07_24_epitope_rationale
    W=work/07_24_epitope_rationale
    pdftoppm -png -scale-to 675 "$D/07_24_epitope_rationale.pdf" "$W/07_24_preview"
    montage "$W"/07_24_preview-*.png -tile 2x3 -geometry +3+3 -background '#CBD9E2' "$D/07_24_preview.jpg"
