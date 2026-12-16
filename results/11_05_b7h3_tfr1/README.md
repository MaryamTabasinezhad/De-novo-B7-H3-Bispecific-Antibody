# 11_05 · B7-H3 and TfR1 in one model

[Complex PDB](11_05_b7h3_tfr1.pdb) · [Labeled figure](11_05_b7h3_tfr1_labeled.png) · [Transparent artwork](11_05_transparent.png) · [Coordinate checks](11_05_geometry.txt)

![B7-H3 and TfR1 composite](11_05_preview.png)

## Figure legend

Illustrative composite of one human 4Ig B7-H3 ectodomain (amber) contacted by Fab A (412-MPNN025, blue) and Fab B (B152, teal). The reference Fc (slate) carries a single scFv (ab_242_dldesign_3_HL, purple) with a modeled GGGGS peptide junction to the Arm B side. The scFv contacts a predicted human TfR1 fragment (rose). Dashed lines represent the two unmodeled Fab–Fc hinges. The B7-H3 contacts were imposed and the TfR1 interface was transferred from a separate prediction. The model provides no independent evidence of simultaneous binding, stability or transport.

## Coordinates and limits

| PDB chain | Component | Measurement |
|---|---|---|
| T | CD276 29–466 | One ectodomain |
| A/L | Arm A | CD276 127, 128, 129 |
| B/M | Arm B | CD276 228, 229, 232 |
| K/H | 1HZH reference Fc | H ends its Fc segment at Lys478 |
| H 479–483 | GGGGS | Six junction C–N distances 1.313–1.331 Å |
| H 484–719 | TfR1 scFv | TFRC 208, 210, 211, 212, 215 |
| R | TFRC 150–400 | Fragment only, without dimer context |

Contacts in the table count intended residues within 4.5 Å of a protein heavy atom. The geometry log uses J and S as internal aliases for the linker and scFv on H. No nonadjacent atom pair below 2 Å was found between the listed components. The shortest scFv–TfR1 separation (2.46 Å) warrants inspection. Junction closure and coarse overlap checks do not establish good stereochemistry. No full-complex relaxation, membrane, glycan, transferrin or whole-receptor assessment was performed.

## Inputs and method

Used [11_03](../11_03_complex/) and the [11_04 rendering workflow](../11_04_cartoon/) at c051ab3. Reused the original scFv–TfR1 AF3 sample from job 28922894, seed 101 sample 0, and [TfR1 6WRV residue mapping](https://github.com/MaryamTabasinezhad/TFR1_SCFV/tree/097080d/02_01_target_and_epitope). The script requires the local tfr1_mab checkout and its existing model files. No new inference.

Superposed 236 scFv Cα positions using a proper rigid rotation. Preserved the paired scFv and receptor together during the junction fit. The project had no existing Fc linker closure script. Copied one GGGGS repeat from the existing internal linker, removed the terminal Fc OXT and updated the terminal carbonyl oxygen. Among three repeat templates and a 30° terminal torsion grid, chose the sterically screened placement with least mean scFv Cα displacement from the illustrative starting position (24.90 Å). The selected repeat starts at scFv residue 125 with rotation offsets 30°, 240° and 330° in script order. This is one possible placement. The relative orientation of the two targets is uncertain.

## Reproduction

    source config/hpc/rorqual.sh
    d=results/11_05_b7h3_tfr1
    w=work/11_05_b7h3_tfr1
    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
    module load scipy-stack/2026a
    python3 "$d/11_05_assemble.py"
    python3 "$d/11_05_check.py" > "$d/11_05_geometry.txt"
    module unload scipy-stack/2026a
    module load gromacs/2024.6
    python3 "$d/11_05_dssp.py"
    module unload gromacs/2024.6
    sbatch --account=def-ghaedi_cpu --partition=cpubase_bycore_b2 --time=00:10:00 --mem=10G --cpus-per-task=8 -o "$w/11_05_%j.log" "$d/11_05_job.sh"
    # After successful rendering
    module load scipy-stack/2026a
    python3 "$d/11_05_panel.py"

Blender 4.2.8 Cycles job 29512616 completed in 47 seconds with exit 0. Log at work/11_05_b7h3_tfr1/11_05_29512616.log. Verified the five sequence inputs, junction sequence, target ranges, site distances, DSSP lengths, final label placement and both 600 dpi exports. Complete for visualization. Hinge closure and independent intact-complex assessment remain open.
