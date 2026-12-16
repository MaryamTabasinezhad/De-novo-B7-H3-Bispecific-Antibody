# 11_01 · Requested fusion inputs

[Five verified components](11_01_components.fasta) for one 412-MPNN025 Fab, one B152 Fab and one ab_242_dldesign_3_HL scFv. Input audit complete. These are separate fragments. No Fc, fusion junction or assembled antibody is present.

| Parent | Input | Verified lengths |
|---|---|---|
| A | [412 sample 25](../04_28_arm_a_breadth_expansion/04_28_sequences.tsv) and [pilot constants](../04_26_arm_a_sequence_pilot/04_26_seed_412_af3.json) | H 226, L 218 |
| B | [B152 H and L](../04_23_arm_b_bound_pose/04_23_arm_b_task152_n215.json) | H 222, L 213 |
| TfR1 | [Chain S at 097080d](https://github.com/MaryamTabasinezhad/TFR1_SCFV/blob/097080d/04_01_structure_validation/04_04_production_inputs/ab_242_dldesign_3_HL.json) | VH 114, internal linker 15, VL 107 |

Read-only check after sourcing config/hpc/rorqual.sh with python3 using json.load and csv.DictReader. Compared H and L from /scratch/ghaedi/mab/04_29_arm_a_af3_cohort/inputs/arma_412_mpnn025_fullfab.json (array 28455812) with the recorded VH and VL plus the pilot terminal 105 and 107 residues respectively. Both matched. B shares those constant segments. Both H fragments end in EPKSCDK. Preserve these residues once only. Excluded target chains.

Next resolve the Fc sequence, pairing and single attachment site. Preserve both cognate pairs. The [Fab review](../07_38_fab_review/) found no acceptable paired starting geometry. Any assembly is exploratory.
