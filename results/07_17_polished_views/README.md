# 07_17 · Polished B7-H3 dual-Fv figures

[Fixed reference PNG](07_17_fixed_polished.png) · [Model-specific surfaces PNG](07_17_native_polished.png) · [Originals and interpretation](../07_16_aligned_views/)

Both figures use the same 07_16 coordinates, alignments, camera, scale, sample choices and measurements. Patch A is #58ABEB and patch B is #60CC89, increasing HSV saturation by 18.5% and 17.1% relative to the original colors. The legend matches the surface materials. Wider flat arrows follow runs of two or more DSSP E residues. Loops retain a rounded profile.

[Chain assignments](07_17_dssp.csv) cover the 16 Fv chains in the four selected predictions. GROMACS 2024.6 assigned each chain separately from its original backbone in a 200 Å box using DSSP pseudo-hydrogens. Initial unboxed trials failed before producing assignments. The stored assignments match each chain's residue count. The cartoons are for visual comparison. Use the original coordinates for measurements. No new prediction was run.

To reproduce from the project root, use the existing 07_16 aligned meshes or regenerate them with 07_16_align.py. Render with Blender 4.2.8. Intermediate files stay in work/07_17_polished_views/.

    source config/hpc/rorqual.sh
    module load gromacs/2024.6
    OMP_NUM_THREADS=1 python3 tools/07_fab_categories/07_17_dssp.py
    module unload gromacs/2024.6
    module load blender/4.2.8 scipy-stack/2026a
    POLISH=1 OMP_NUM_THREADS=1 blender -b -t 2 --python-exit-code 1 -P tools/07_fab_categories/07_16_render.py
    POLISH=1 python3 tools/07_fab_categories/07_16_panel.py

Use the fixed surface for placement comparisons and the aligned individual surfaces for assessing differences in target shape. The previously reported uncertainty remains.
