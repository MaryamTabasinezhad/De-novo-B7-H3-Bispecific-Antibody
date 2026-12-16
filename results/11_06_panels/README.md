# 11_06 · Two views of B7-H3 recognition

[Three-panel PNG](11_06_three_panels.png) · [A](11_06_panel_A.png) · [B](11_06_panel_B.png) · [C](11_06_panel_C.png)

![Full model and separate views of each Fab with B7-H3](11_06_preview.png)

**A** reproduces the [11_05 illustrative composite](../11_05_b7h3_tfr1/) unchanged in the standalone PNG. The overview enlarges A by 1.5× for layout. **B** isolates Fab A (412-MPNN025) and **C** isolates Fab B (B152). The amber surface represents the same human CD276 ectodomain (29–466) in both views. The circular insets look toward the highlighted residues from different directions with the Fab hidden.

Blue marks CD276 127, 128 and 129. Teal marks 228, 229 and 232. These are the intended contacts reported in 11_05 within 4.5 Å. The labels “Epitope A” and “Epitope B” refer to illustrative patches. The poses were imposed. Neither complete experimental epitope boundaries nor simultaneous binding have been established.

## Rendering record

Inputs are the 11_05 PDB, DSSP assignments, original labeled PNG and the 07_14 ribbon renderer. The Blender script adapts 11_05 lighting, camera rotation, materials and Cycles settings. It smooths a 0.34 Å voxel mesh of atomic spheres expanded by 0.65 Å and colors faces by nearest atom. This is a visualization surface. No coordinates or contact definitions were changed.

Rorqual CPU allocation 29533065 used 12 cores and 12 GiB. From the project root in the allocation, use the following commands. Use HEIGHT=900 for a preview and 4800 for final exports.

```bash
source config/hpc/rorqual.sh
module load blender/4.2.8 scipy-stack/2026a
mkdir -p work/11_06_panels
HEIGHT=4800 bash results/11_06_panels/11_06_job.sh
python results/11_06_panels/11_06_layout.py 4800
```

Intermediate images and logs are under work/11_06_panels. Standalone panels are 3840 × 4800 pixels at 600 dpi. The combined PNG is 9600 × 9600 pixels at 600 dpi. Ready for visual review. The next scientific step remains independent assessment of dual engagement.
