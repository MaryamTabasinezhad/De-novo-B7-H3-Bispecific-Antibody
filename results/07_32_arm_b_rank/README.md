# 07_32 Arm B model ranking

[244 ranked samples](07_32_models.csv) complete across 30 distinct VH/VL pairs. Source paths are relative to /scratch/ghaedi/mab/. Pilot (4) and Crop (116) use a 94-residue target. Intact (116 Fv) and Fab (8 full Fab) use the 438-residue ectodomain. Four samples per input. Fab variable regions end before ASTK and RTVA. Glycan tokens are excluded from protein contacts.

Following 07_30, sort by equal mean of five pooled ranks, averaging ties. Higher Fv mean Cα pLDDT, complex pTM and maximum H/T or L/T ipTM are preferred. Global ipTM is supplemental. Lower bidirectional PAE over unique Fv–target residue pairs within 4.5 Å and lower minimum Fv Cα RMSD after fitting target Cα against either opposite-seed sample of the same input are preferred. Both distances are in Å. Break ties by higher target ipTM then candidate ID. No site or clash filter.

All 20 leaders use crops. B20 leads with one atom pair below 2 Å. B124 leads intact predictions at 48. Target size and format affect pooled scores. Review intact contacts and clashes separately before selection. These scores cannot establish binding.

Reproduce from project root with existing AF3 outputs, seeds 101 and 202, samples 0 and 1

    source config/hpc/rorqual.sh
    module load scipy-stack/2026a
    OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_32_arm_b_rank.py

Local CPU postprocessing only. Verified complete metrics and matched pLDDT, pTM, global ipTM, contact PAE and RMSD for all 29 intact Fv representatives to 07_10.
