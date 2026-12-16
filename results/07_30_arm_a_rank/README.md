# 07_30 Arm A · 240 intact B7-H3 predictions

[Offline sortable table](07_30_rankings.html) · [All models](07_30_models.csv) · [Antibody medians](07_30_antibodies.csv)

Open the downloaded HTML locally. Select structures or antibody medians, search by candidate, filter for clean hits or sort by either rank. CSV files are ordered by site rank. Smaller rank is better.

## Findings

A30 seed 101 sample 1 leads the five-metric ranking and misses the patch. A116 seed 202 sample 1 has the highest target ipTM (0.42) and lowest contact PAE (19.04 Å) but no qualifying site hit. Of 240 models, 13 hit the intended site and 6 were clean. These represent 11 and 5 distinct antibodies respectively. A275 seed 202 sample 1 leads among the clean hits but has 77.78 Å cross-seed RMSD. A232 alone had clean hits in both seeds, with 49.48 and 61.69 Å RMSD. The results support repeated regional contact for A232 while leaving the pose unresolved. No measured affinity or binding claim follows. A232 VL T26S remains a historical comparison that did not advance.

## Definitions and scope

The 60 candidates each have two seeds (101, 202) and two samples per seed (0, 1). These identifiers describe the same 240 predictions. Only the scored [07_10 Arm A set](../07_10_arm_selection/07_10_arm_A.csv) is included. All models are ranked together. Full Fab versus Fv composition can affect whole-complex scores.

- Metric rank is exploratory. For each metric rank all rows from best to worst, average ties, then take the equally weighted mean of the five ranks. Lower Mean_rank wins. Ties are ordered by higher target ipTM, ID, then original seed/sample order. Antibodies are reranked separately using the median of each metric across four predictions. Medians need not correspond to a single pose.
- Higher is better for mean Fv Cα pLDDT, whole-complex pTM and target ipTM (higher of H–T and L–T, a permissive proxy). Global ipTM is also reported. Lower is better for contact PAE (mean of both directions across unique contacting residue pairs) and cross-seed RMSD (nearest Fv Cα pose in the other seed after aligning 438 target Cα atoms). Both distances are Å. RMSD measures agreement, with sensitivity to target flexibility. No experimental reference is used.
- Site rank for structures prioritizes clean hits, any hit, absence of clashes, then metric rank. Antibody site rank prioritizes clean hit count, number of seeds with hits, total hits, clash-free model count, then metric rank. A hit contacts at least two canonical CD276 residues 126–129 within 4.5 Å. Clean excludes an AF3 clash flag or any Fv–target atom pair below 2 Å. These site ranks are distinct from the earlier representative-pose review order.
- Models were measured with the 07_10 functions at 3d4e237. All five metrics were present for all 240 models. The 60 selected model values, both chain-specific and global ipTM, and per-antibody hit and clean counts matched 07_10. The prior [input record](../07_10_arm_selection/README.md) identifies the AF3 prediction jobs. Source paths in the model CSV are relative to /scratch/ghaedi/mab. No new inference.

## Reproduction

Rorqual CPU job 29504975 completed in 33 seconds, exit 0. NumPy 2.4.2 and SciPy 1.17.0. Log work/07_30_arm_a_rank/29504975.log. From the project root with the original AF3 model and confidence files available:

    source config/hpc/rorqual.sh
    mkdir -p work/07_30_arm_a_rank results/07_30_arm_a_rank
    sbatch --parsable --account=def-ghaedi_cpu --partition=cpubase_bycore_b2 --cpus-per-task=1 --mem=4G --time=00:10:00 --output=work/07_30_arm_a_rank/%j.log --wrap='source config/hpc/rorqual.sh && module load scipy-stack/2026a && OPENBLAS_NUM_THREADS=1 python3 tools/07_fab_categories/07_30_arm_a_rank.py'

After completion run `python3 tools/07_fab_categories/07_30_view.py` in the sourced shell. Complete for review. Any decision to advance needs further evidence.
