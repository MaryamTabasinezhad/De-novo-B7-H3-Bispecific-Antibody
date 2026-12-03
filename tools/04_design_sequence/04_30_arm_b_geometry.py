"""Index fresh Arm B backbones and replay each on intact 4Ig B7-H3."""
import csv
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
from scipy.spatial.distance import cdist

fab = import_module("04_17_arm_a_fab_clearance")
qc = fab.qc
stage = "04_30_arm_b_breadth"
destination = Path(sys.argv[1])
full = list(qc.atoms(qc.FULL, "A"))
lookup = {(r, n): xyz for _, r, n, xyz in full}
ecto = [xyz for _, r, _, xyz in full if 29 <= r <= 466]
ecto_res = np.array([r for _, r, _, _ in full if 29 <= r <= 466])
tm = np.array([lookup[r, "CA"] for r in range(467, 488)])
origin = tm.mean(axis=0)
top = (tm - origin)[:, 2].max()
tilt = np.deg2rad(10)
anchors = qc.ARMS["B"][2]
scaffold, *_ = fab.format_a.domain_blocks(
    qc.SCRATCH / "rfantibody_inputs_corrected3/framework_HLT.pdb"
)
paths = {}
for path in (qc.SCRATCH / stage / "B").glob("*/ab_*.pdb"):
    seed = int(path.stem.removeprefix("ab_"))
    trb = path.with_suffix(".trb")
    if path.stat().st_size and trb.is_file() and trb.stat().st_size:
        if seed in paths:
            raise ValueError(f"Duplicate seed {seed}: {paths[seed]} and {path}")
        paths[seed] = path
expected = set(range(1001, 1601))
if set(paths) != expected:
    raise SystemExit(f"Missing seeds {sorted(expected - paths.keys())}; "
                     f"unexpected seeds {sorted(paths.keys() - expected)}")

with (destination / "04_30_backbones.tsv").open("w") as manifest, \
     (destination / "04_30_geometry.tsv").open("w") as table:
    index = csv.writer(manifest, delimiter="\t", lineterminator="\n")
    index.writerow(("seed", "scratch_relative_pdb", "scratch_relative_trb"))
    writer = csv.writer(table, delimiter="\t", lineterminator="\n")
    writer.writerow(("pose", "fixed_blocks_match", "anchors_le4p5", "fv_pairs_lt2",
                     "outside_crop_pairs_lt2", "max_constant_pairs_lt2",
                     "worst_fab_clearance_A", "worst_fab_clearance_10deg_A"))
    for seed, path in sorted(paths.items()):
        relative_pdb = path.relative_to(qc.SCRATCH)
        index.writerow((seed, relative_pdb, relative_pdb.with_suffix(".trb")))
        blocks, _, _, chains = fab.format_a.domain_blocks(path)
        atoms, fv = qc.place_pilot_model("B", seed, lookup, path.parent)
        fv_ca = {(c, r): xyz for (c, r, n, _), xyz in zip(atoms, fv) if n == "CA"}
        d = cdist(fv, ecto)
        close = d < 2
        contacts = set(ecto_res[(d <= 4.5).any(axis=0)]) & anchors
        outside = (ecto_res < 141) | (ecto_res > 281)
        clashes, nominal, tilted = [], [], []
        for _, _, _, constant in fab.place_constants(blocks, chains, fv_ca):
            clashes.append(int((cdist(constant, ecto) < 2).sum()))
            relative = np.vstack((fv, constant)) - origin
            nominal.append(relative[:, 2].min() - top)
            heights = (relative[:, 2] * np.cos(tilt)
                       - np.linalg.norm(relative[:, :2], axis=1) * np.sin(tilt))
            tilted.append(heights.min() - top)
        writer.writerow((seed, blocks == scaffold, qc.residue_list(contacts),
                         int(close.sum()), int(close[:, outside].sum()), max(clashes),
                         f"{min(nominal):.3f}", f"{min(tilted):.3f}"))
