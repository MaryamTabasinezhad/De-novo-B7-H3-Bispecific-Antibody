# B7-H3 project result stream

Results are grouped by the workflow stage that produced them. Read directories in numeric order; directory names use `step_substep_description_date`.

| Order | Stage | Directory |
|---|---|---|
| `05_01` | RF2 structural QC | `05_01_rf2_qc_20260927/` |
| `05_02` | RF2 interface screen | `05_02_interface_screen_20260927/` |
| `05_03` | RF2 control-gate shortlist | `05_03_control_shortlist_20260927/` |
| `06_01` | AlphaFold 3 independent validation pilot | `06_01_af3_validation_pilot/` |
| `06_02` | AlphaFold 3 full RF2-shortlist validation | `06_02_af3_validation_shortlist/` |
| `06_03` | AlphaFold 3 validation visualization plan | `06_03_af3_validation_visualization_plan.md` |

Raw model weights, full databases, Slurm scratch outputs, and caches remain outside Git in documented scratch paths. Tracked result directories contain the reviewable derived artifacts and provenance needed to interpret them.

The AF3 directory contains a representative pilot, not a full-shortlist
campaign. RF2 had 42 Arm A and 30 Arm B geometry-gate models before
task-level deduplication, but AF3 evaluated only RF2 task 265 (Arm A) and task
131 (Arm B). Two seeds and two diffusion samples produced four complexes per
arm. The purpose and limitations of that sampling are documented in
`reports/06_01_alphafold3_validation_results.md`.

The `06_02` campaign is the current decision-stage validation: 40 Arm A plus
29 Arm B RF2-shortlist inputs, two seeds, and two diffusion samples per input.
It will produce up to 276 predicted complexes. Outputs are promoted into this
directory only after the Slurm run and derived contact/QC summaries have been
inspected.

| `06_04` | AlphaFold3 Validation 1 publication figures | `Alphafold3_Validation1_figures/` |

The publication figures are derived from the tracked AF3 shortlist tables and
retain RF2 task identifiers for traceability. They are computational structural
predictions; no experimental binding or biological activity is inferred.

| `07_01` | Arm A-only Fab generation | `07_01_fab_A_only/` |
| `07_02` | Arm B-only Fab generation | `07_02_fab_B_only/` |
| `07_03` | Arm A + Arm B dual-Fab generation | `07_03_fab_AB_pairs/` |
| `07_10` | Single-arm scoring and metric definitions | [Selection tables](07_10_arm_selection/) |
| `07_11` | Previous and new Arm A and B designs | [Source CSVs](07_11_design_inventory/) |
| `07_12` | Seminar slides and five PNG figures | [Seminar materials](07_12_seminar/) |
| `07_13` | Two Fvs on intact 4Ig B7-H3 | [Combination and prediction tables](07_13_dual_fv/) |
| `07_14` | Fv cartoons and chain pairing audit | [3D models and views](07_14_fv_views/) |
| `07_15` | Four dual-Fv predictions | [Paired views](07_15_paired_views/) |
| `07_16` | Shared B7-H3 reference and aligned surfaces | [Comparison figures and chain scores](07_16_aligned_views/) |
| `07_17` | Higher contrast patches and DSSP strand arrows | [Polished figures](07_17_polished_views/) |
| `07_18` | Seminar screening counts and paired-model audit | [Figures, slides and retained IDs](07_18_screening_figures/) |
| `07_19` | X–Y gate plots | [Scatter plots, PDF and counts](07_19_gate_plots/) |
| `07_20` | Epitope selection to paired Fvs and proposed full Fabs | [Workflow, seminar and speaker notes](07_20_workflow/) |
| `07_21` | Schematic workflow | [Graphical abstract and revised seminar](07_21_schematic/) |
| `07_22` | B7-H3 reference contacts and design patches | [Epitope selection schematic](07_22_epitopes/) |
| `07_23` | Four-domain B7-H3 ribbon views | [Epitope selection and membrane orientation](07_23_cartoon/) |
| `07_24` | Why we chose the two B7-H3 epitopes | [PowerPoint](07_24_epitope_rationale/07_24_epitope_rationale.pptx) · [Slides and notes](07_24_epitope_rationale/) |
| `07_25` | B7-H3 Fab process and proposed IgG | [PNG and PowerPoint](07_25_fab_process/) |
| `07_26` | Postdoctoral interview seminar | [Antibody engineering for CAR T cells](07_26_car_t_seminar/) |

`07_05_top_15_cif_models/` is the CIF-only collection of the same five
confidence-ranked models per category exported in `07_04_top_five_20261018/`.
Its inputs and provenance remain in the category directories; status is copied
and byte-verified, with scientific interface QC still pending. Next: interface,
epitope, and same-antigen pair assessment.

Download all 15 CIFs together from `07_05_top_15_cif_models.zip`. The archive
contains only the 15 CIFs in their named folder; extraction contents were
compared byte-for-byte with the tracked originals.
