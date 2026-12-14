# 07_26 · Antibody engineering for next-generation CAR T cells

[Editable PowerPoint](07_26_antibody_engineering_for_car_t.pptx) · [PDF](07_26_antibody_engineering_for_car_t.pdf) · [Interview notes](07_26_speaker_notes.md)

![Eight-slide overview](07_26_preview.jpg)

## Presenting the research story

Allow about eight minutes. Use slides 1–2 to introduce recognition and signaling. Spend three minutes on the two computational studies in slides 3–5. The two apparent B7-H3 hits are a useful example of a decision that changed after inspecting the structures. Use slide 6 to explain the clinical motivation and slides 7–8 to invite discussion of a joint project. The speaker notes are written in the first person. Adjust individual versus team credit to match your role.

## Data and evidence

- The [B7-H3 site evidence](../../reports/02_01_epitope_evidence.md), [geometry](../../reports/02_02_geometry_check.md), [paired predictions](../07_13_dual_fv/), [pairing correction](../07_14_fv_views/) and [ribbon view](../07_24_epitope_rationale/) describe a computational antibody project. The individual experimental reference is the [8H9 mapping study](https://pubmed.ncbi.nlm.nih.gov/26487718/).
- The [TfR1 fold summary](https://github.com/MaryamTabasinezhad/TFR1_SCFV/blob/4bb5211/04_01_structure_validation/04_07_fold_rmsd.csv) and [scFv rendering](https://github.com/MaryamTabasinezhad/TFR1_SCFV/blob/4bb5211/results/05_02_polished_views/05_02_view_1.png) illustrate a separate reproducibility analysis. The proposed CAR T study concerns B7-H3.
- The [NCI overview](https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/t-cell-transfer-therapy) and [CAR architecture review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11028843/) support the biology schematic. [Majzner et al.](https://pubmed.ncbi.nlm.nih.gov/32193224/) motivate the antigen-density question.
- [Vitanza et al.](https://www.nature.com/articles/s41591-024-03451-3) report enrollment and treatment in diffuse intrinsic pontine glioma. [O’Rourke et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5762203/) report antigen changes in recurrent glioblastoma. The counts describe different outcomes. The cartoons on slide 7 are hypothetical.
- The proposed study is future work. No CAR T-cell activity, clinical benefit or safety claim is inferred from the protein models.

## Reproduction and review

The [source](../../tools/07_fab_categories/07_26_car_t_seminar.py) adapts 07_24. It uses the local TfR1 checkout when available and otherwise reuses its compressed ribbon from the committed deck. From the B7-H3 repository root with Pandoc 2.18, librsvg, Poppler and ImageMagick available, run

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    D=results/07_26_car_t_seminar
    W=work/07_26_car_t_seminar
    mkdir -p "$W"
    python3 tools/07_fab_categories/07_26_car_t_seminar.py
    pdftoppm -scale-to 595 -png "$D/07_26_antibody_engineering_for_car_t.pdf" "$W/07_26_slide"
    montage "$W"/07_26_slide-*.png -tile 2x4 -geometry +3+3 -background '#CDD9E2' "$D/07_26_preview.jpg"

Complete. Checked the project counts, eight slides and notes, package relationships and PresentationML schema. Inspected a PDF produced from the same layout. Desktop PowerPoint rendering was unavailable. Next use is interview rehearsal.
