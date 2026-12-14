# De-novo-B7-H3-Bispecific-Antibody

Computational design of two binders against distinct B7-H3/CD276 epitopes and
assembly into a full IgG-like antibody with Fc, one A Fab arm and one B Fab arm
(1A + 1B), with required simultaneous engagement of one human B7-H3 molecule.
The stages and remaining implementation choices are described in the
[scientific workflow](doc/project-1-computational-first-process.md).

This is an analysis project. [AGENTS.md](AGENTS.md) defines the analysis-first
contract and milestone commit/push practice.

## Arm A and Arm B seminar results

[B7-H3 Fab process figure](results/07_25_fab_process/fab_process.png) · [Editable slide](results/07_25_fab_process/fab_process.pptx)

[Four-domain B7-H3 ribbon cartoon](results/07_23_cartoon/)

[Why these two epitopes?](results/07_22_epitopes/)

[Graphical abstract](results/07_21_schematic/) · [Seminar with schematic opening slide](results/07_21_schematic/07_21_seminar.pdf)

[Epitope-to-pair workflow and speaker notes](results/07_20_workflow/) · [Seven-slide seminar](results/07_20_workflow/07_20_seminar.pdf)

[X–Y screening plots](results/07_19_gate_plots/) · [Six-slide PDF](results/07_19_gate_plots/07_19_gate_plots.pdf)

[Structural screening slides](results/07_18_screening_figures/07_18_screening.pdf) · [Screening figures and retained design IDs](results/07_18_screening_figures/)

[Five-slide PDF](results/07_12_seminar/07_12_B7H3_seminar.pdf) · [Individual figures and speaker notes](results/07_12_seminar/) · [Plotting script](tools/07_fab_categories/07_12_seminar.py)

[Arm A CSV](results/07_11_design_inventory/07_11_arm_A.csv) · [Arm B CSV](results/07_11_design_inventory/07_11_arm_B.csv) · [Inventory guide](results/07_11_design_inventory/)

Filter `Kind` to `Sequence` for the 4,083 distinct VH/VL pairs across both
single-arm tables. Filter `Models` to 4 for the 89 designs evaluated on intact B7-H3.

[Arm A+B combinations](results/07_13_dual_fv/07_13_pairs.csv) · [All paired predictions](results/07_13_dual_fv/07_13_samples.csv) · [Dual-Fv metric guide](results/07_13_dual_fv/)

[3D Fv complexes and original coordinates](results/07_14_fv_views/) · [Seminar comparison](results/07_14_fv_views/07_14_comparison.png)

[Four paired Fv figures](results/07_15_paired_views/) · [Red, blue and green comparison](results/07_15_paired_views/07_15_comparison.png)

[Aligned Fv comparison](results/07_16_aligned_views/07_16_improved.png) · [Model-specific surfaces](results/07_16_aligned_views/07_16_aligned_surfaces.png)

## Skills and HPC setup

Before an analysis, consult [skills/INDEX.md](skills/INDEX.md) and use the matching
skill and relevant examples. All 19 imported Biomni skills are linked under
`.agents/skills/` for automatic project-local Codex discovery; the maintained
instructions live in `skills/`. No global installation is needed.

```bash
source config/hpc/rorqual.sh
```

See [the Rorqual environment notes](config/hpc/README.md) for verified accounts,
paths, modules, and missing scientific dependencies. The environment file sets
project-scoped variables without installing tools or changing global shell state.
The skills supply methods; predictor software, model weights, and datasets are
not installed merely by enabling them.

Follow [ADAPTATION.md](ADAPTATION.md) for practical use and
[CONTRIBUTING.md](CONTRIBUTING.md) for changes. Use simple scripts, proportionate
scientific checks, and concise notes. Routine hashing, pytest, and generalized
adapter frameworks are not required.

## Included skills

| Category | Skills |
|---|---|
| Drug Discovery | `knowledge-graph-target-reasoning`, `cell-surface-antigen-discovery`, `direction-of-effect-concordance`, `open-targets`, `target-tractability-druggability`, `tissue-expression-specificity` |
| General | `literature-review`, `literature-preclinical` |
| Literature | `clinicaltrials-landscape`, `literature-deep-review`, `methods-landscape-review` |
| Molecular Design | `binding-affinity-ml-model`, `generative-molecule-design`, `ligand-binding-mode-analysis`, `sgrna-design`, `targeted-degrader-design`, `antibody-developability-humanization`, `binder-antibody-design`, `protein-structure-prediction` |

## Source material and historical bundle

`references/upstream-biomni/` inside each skill and `third_party/biomni/` preserve
the imported examples and archives. Read them selectively for methods; their
platform paths and operational contracts are not local instructions.

`tools/99_runtime_support/build_portable_biomni_skills.py` can rebuild into an isolated `build/`
directory when needed. It is not part of routine analysis. The archive in `dist/`
is the historical 2026-09-14 snapshot, not the current Rorqual-adapted skills.
Use this Git checkout for current instructions. Existing source/archive hashes
serve provenance only and do not require hashing scientific inputs/outputs.

The upstream packages contain no package-level license in the recorded imports;
retain their source notices and confirm redistribution rights before any new
public redistribution.
