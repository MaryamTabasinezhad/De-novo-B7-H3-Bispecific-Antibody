# 07_20 · Can two antibody arms engage one B7-H3 molecule?

[Seven-slide seminar](07_20_seminar.pdf) · [Vector figure](07_20_workflow.pdf) · [Editable SVG](07_20_workflow.svg) · [4K PNG](07_20_workflow.png)

![Two arm design paths converge on a five-chain AlphaFold 3 screen](07_20_workflow.png)

**Figure legend.** Blue and green trace independent design paths for the IgV1 and IgC1 surfaces of human CD276. Counts refer in turn to backbones, recovered sequence pairs, shortlisted parents, modeled combinations and individual predictions. Amber marks the structural audit. The dashed box shows the proposed next format. The study has yet to establish simultaneous binding on one native antigen.

## Speaker notes

1. **Start with the constraint.** Can a single molecule engage two sites on one copy of B7-H3? Two independent single-arm predictions cannot answer that question. The pairing screen used the original 40 A and 29 B parents. The [broader inventory](../07_11_design_inventory/) includes rejected designs and later campaigns, with 2,892 A and 1,191 B sequence pairs.
2. **Explain the evidence asymmetry.** [Ahmed et al.](https://pubmed.ncbi.nlm.nih.gov/26487718/) implicated the FG loop in 8H9 recognition. R127 and F129 were exposed in our screen. We used the complete IRDF segment as the Arm A design input. For Arm B we chose a separate accessible patch near the edge of the 20G5 footprint. The two 20G5 copies in [9LY6](https://www.rcsb.org/structure/9LY6) do not demonstrate two distinct specificities. The projection highlights selected atoms regardless of depth. Compare the [selection record](../../reports/02_01_epitope_evidence.md) with the [geometry check](../../reports/02_02_geometry_check.md). The 62.0 Å centroid separation leaves both approach angles and hinge reach unresolved.
3. **Separate generation from screening.** [RFantibody](https://github.com/RosettaCommons/RFantibody) used antibody-specific RFdiffusion for backbone sampling and [ProteinMPNN](https://doi.org/10.1126/science.add2187) for sequence sampling across six complementarity-determining regions. See [target quality checks](../../reports/04_02_rfantibody_input_qc.md). RoseTTAFold2 screened the recovered models. The 3.167 Å minimum distance came from a [reference example](../../reports/05_04_rf2_official_control.md). Only 4 of 40 A and 11 of 29 B [shortlisted models](../../reports/05_03_control_shortlist.md) contacted at least two intended residues at this stage. Geometry alone says little about specificity.
4. **Read the matrices by parent.** Each column counts hits out of four cropped predictions and each row counts hits out of four intact predictions. Dark cells mark repeat contacts in both contexts. Two hits may come from the same seed. This is a descriptive comparison, with different patch sizes and possible target motion. See [single-arm definitions](../07_10_arm_selection/). The intact ectodomain spans residues 29–466. It does not reproduce a native cell membrane.
5. **Challenge the apparent successes.** [AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) co-modeled HA, LA, HB, LB and target T. The [paired sample table](../07_13_dual_fv/07_13_samples.csv) records 947 predictions hitting neither patch, 25 A alone, 154 B alone and 2 both. Only 282 of 1,160 pairs have predictions. The [chain audit](../07_14_fv_views/#pairing-check) explains why even an overlap-free pose failed. In the [illustrated sample](../07_15_paired_views/07_15_A205_B251.cif), heavy/light chain-to-target ipTM values were 0.16/0.13 for A and 0.09/0.12 for B. Contact PAE averages both directions over contacting residue pairs. The closest other-seed pose still differed by 63.86 Å over both Fvs after antigen alignment. This measures model disagreement, not experimental error.
6. **Identify the missing experiment and model.** The paired calculations contained only variable domains. The separate [18 Arm A Fab models](../07_10_arm_selection/) do not establish paired Fab geometry. First resolve pose repeatability, chain identity and overlaps. Two complete Fabs must then fit together with glycans and membrane constraints before assessing a connected 1A + 1B hinge and Fc. Affinity and simultaneous engagement need experimental evidence.
7. **Credit methods accurately.** The project used local analysis and Slurm jobs. The [19 Biomni-derived skills](../../skills/INDEX.md) provide guidance. Their availability does not establish that any particular tool ran. The deck links the primary sources.

## Scope of the 19 imported skills

| Role | Skill folders |
|---|---|
| Directly relevant design and prediction guidance | binder-antibody-design, protein-structure-prediction |
| Evidence review and future sequence assessment | literature-review, literature-deep-review, literature-preclinical, methods-landscape-review, antibody-developability-humanization |
| Broader target and translational context outside the pairing screen | cell-surface-antigen-discovery, clinicaltrials-landscape, direction-of-effect-concordance, knowledge-graph-target-reasoning, open-targets, target-tractability-druggability, tissue-expression-specificity |
| Small-molecule or guide-design methods outside this workflow | binding-affinity-ml-model, generative-molecule-design, ligand-binding-mode-analysis, targeted-degrader-design, sgrna-design |

## Reproduction and status

Render from the repository root using the tracked 9LY6 coordinates, 05_01 RF2 tables, 07_11 parent records, 07_13 samples and 07_15 structural rendering. The [plotting script](../../tools/07_fab_categories/07_20_workflow.py) checks cohort counts, contact matrices, RF2 totals and the 9LY6 centroid distance. Working previews go to work/07_20_workflow/.

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_20_workflow.py

Presentation complete. No new inference or changes to advancement criteria. Next review reproducibility of the proposed interfaces before paired full-Fab modeling.
