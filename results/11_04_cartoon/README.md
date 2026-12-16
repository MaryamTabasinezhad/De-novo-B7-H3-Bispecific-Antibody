# 11_04 · B7-H3 complex cartoon

[Annotated PNG](11_04_labeled.png) · [Transparent artwork](11_04_transparent.png) · [Source coordinates](../11_03_complex/11_03_complex.pdb) · [ChimeraX commands](11_04_chimerax.cxc)

![Complex cartoon](11_04_preview.png)

## Suggested figure legend

Epitope-restrained model of two anti-B7-H3 Fabs positioned on one human 4Ig B7-H3 ectodomain (orange). Arm A (412-MPNN025, blue) and Arm B (B152, teal) were fitted with restraints on residues 127 and 129, and 228 and 229, respectively. The reference IgG1 Fc (slate) and TfR1 scFv (ab_242_dldesign_3_HL, purple) illustrate the proposed architecture. Dashed lines indicate unmodeled hinge and Fc–scFv junctions. The placement does not establish simultaneous binding or covalent feasibility.

## Rendering

Both PNGs use the same orthographic view of the [11_03 model](../11_03_complex/). All eight chains retain their coordinates. DSSP strand arrows and rounded loops use 07_14, 07_17 and 07_25 code at 3105e53. GROMACS 2024.6 assigned secondary structure using DSSP pseudo-hydrogens. Blender 4.2.8 Cycles rendered the cartoons. The standalone transparent artwork omits labels and dashed lines.

Chimera and ChimeraX were unavailable on Rorqual. The untested ChimeraX alternative assumes a fresh session with the checkout root as the working directory. It produces a separate unlabeled image using the same chain colors. Native secondary structure, lighting and framing can differ.

    source config/hpc/rorqual.sh
    d=results/11_04_cartoon
    w=work/11_04_cartoon
    module load gromacs/2024.6
    OMP_NUM_THREADS=1 python3 "$d/11_04_dssp.py"
    module unload gromacs/2024.6
    sbatch --account=def-ghaedi_cpu --partition=cpubase_bycore_b2 --time=00:10:00 --mem=5G --cpus-per-task=8 -o "$w/11_04_%j.log" "$d/11_04_job.sh"
    # After the render completes
    module load scipy-stack/2026a
    python3 "$d/11_04_panel.py"

SLURM 29512111 completed in 53 seconds with exit 0. Log at work/11_04_cartoon/11_04_29512111.log. All secondary structure lengths matched the input chains. Preview and PNG metadata checked. Ready for figure review with the above caveats. No new predictions.
