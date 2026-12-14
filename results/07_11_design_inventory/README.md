# 07_11 · Previous and new single-arm designs

[Arm A CSV](07_11_arm_A.csv) · [Arm B CSV](07_11_arm_B.csv)

Filter Kind to Sequence for paired VH and VL sequences. Filter Models to 4 for the intact-target AF3 review. All generated sequences are retained in this inventory even when rejected. The counts below describe computational designs only.

| Source | Arm A | Arm B |
|---|---:|---:|
| September pilot, rejected | 2 | 2 |
| September library including 40 A and 29 B parents | 1,176 | 1,188 |
| Parent redesigns including the B282 timeout | 2 | 1 |
| 412/421 expansion including earlier pilots | 200 | 0 |
| Breadth, framework retained | 1,492 | 0 |
| Breadth, framework rejected | 20 | 0 |
| **Distinct sequence pairs** | **2,892** | **1,191** |
| Additional breadth backbones without verified sequences | 122 | 600 |
| **Rows** | **3,014** | **1,791** |

Scope covers the corrected September pilot, recovered production sequence libraries, redesign inputs and subsequent 04_26–05_05 campaigns. Backbone-only rows account for gaps in the two breadth campaigns. Pose trials, missing attempts, external references, A+B combinations and replicate models do not add sequences.

## Evidence and limitations

The [07_10 metric guide](../07_10_arm_selection/README.md) defines intact AF3 fields and review order. Only 60 A and 29 B designs have those measurements here. Blank scores mean unavailable or inapplicable. Models counts intact samples in that snapshot. Parent fields refer to starting geometry. For backbone-only records Parent_patch lists canonical contacts. Review order applies only to scored records.

RF2 fields describe the earlier cropped screen. Geometry PASS alone did not qualify a design for the shortlist. RF2_contacts counts atom pairs below 4.5 Å, RF2_lt2A counts severe overlaps, RF2_min_A gives minimum distance, and RF2_hotspots counts intended residues. A dash denotes no recovered patch in the interface screen. Pilot RF2 pLDDT uses 0–1. Crop fields give the four-sample AF3 cropped-target mean chain-to-antigen ipTM and number of samples with at least two intended contacts. Keep these separate from intact-target scores.

## Sources and checks

Run from the project root using the existing Python standard library and prepare_fab_category_input.pdb_sequences.

    source config/hpc/rorqual.sh
    python3 tools/07_fab_categories/07_11_inventory.py

Read-only sources under /scratch/ghaedi/mab/ were rfantibody_b7h3_mpnn_20260923/output/ (21719319), rfantibody_b7h3_proteinmpnn_20260925/output/ (21807824–25, retries 21836469–70) and shortlisted rfantibody_b7h3_rf2_20260926/ structures (21836656–57). Used report 05_01 and tracked results 04_16, 04_25–28, 04_30 (28457755–56), 05_01–04, 06_02 and 07_10. Source_ID identifies arm, RF2 task and design index. Matched all 69 parents by exact shortlisted file and verified sequence identity. Earlier 412/421 samples are contained in the 200 pairs. Each redesign differs at one position from its parent. No exact VH/VL duplicates within or across arms.

Next, resolve missing sequence coverage and review unscored entries separately from confirmed QC rejections. No new inference was run.
