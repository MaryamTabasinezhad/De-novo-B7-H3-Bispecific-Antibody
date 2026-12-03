"""Audit four ProteinMPNN designs per backbone and report triage metrics."""
import csv
from importlib import import_module
import os
from pathlib import Path
import re
import sys

format_a = import_module("04_12_arm_a_format")
qc = format_a.qc
root = qc.SCRATCH
library = Path("results/04_28_arm_a_breadth_expansion")
stage = "05_04_arm_a_breadth_mpnn"
pilot, array, destination, *arm = sys.argv[1:]
if arm:
    assert arm == ["B"]
    library = Path("results/04_30_arm_b_breadth")
    stage = "05_05_arm_b_breadth_mpnn"
    backbone_name, geometry_name = "04_30_backbones.tsv", "04_30_geometry.tsv"
    prefix, expected = "05_05", 600
else:
    backbone_name, geometry_name = "04_28_backbones.tsv", "04_28_backbone_geometry.tsv"
    prefix, expected = "05_04", 500
destination = Path(destination)
standard = set("ACDEFGHIKLMNPQRSTVWY")


def table(name):
    with (library / name).open() as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write(name, header, rows):
    with (destination / name).open("w") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def sequons(seq):
    return {m.start() for m in re.finditer(r"(?=N[^P][ST])", seq)}


geometry = {r["pose"]: r for r in table(geometry_name)}
seen = {}
coverage = []
rows = []
rejected = []
for source in table(backbone_name):
    seed = source["seed"]
    backbone = root / source["scratch_relative_pdb"]
    run = pilot if seed == "501" else array
    folder = root / stage / run / seed / "output"
    files = [folder / f"ab_{seed}_dldesign_{i}.pdb" for i in range(4)]
    available = [(i, path) for i, path in enumerate(files) if path.is_file()]
    coverage.append((seed, len(available), str(folder)))
    if not available:
        continue
    fixed, lengths, _, parent = format_a.domain_blocks(backbone)
    parent_seq = {c: "".join(a for _, a in parent[c]) for c in "HL"}
    g = geometry[seed]
    for i, path in available:
        try:
            blocks, observed, ranges, residues = format_a.domain_blocks(path)
        except (AssertionError, KeyError, ValueError):
            rejected.append((seed, i, "invalid_cdr_mapping_or_coordinates", "", "", str(path)))
            continue
        seq = {c: "".join(a for _, a in residues[c]) for c in "HL"}
        reasons = []
        if blocks != fixed:
            reasons.append("framework_changed")
        if observed != lengths:
            reasons.append("cdr_length_changed")
        if not all(set(s) <= standard for s in seq.values()):
            reasons.append("nonstandard_amino_acid")
        if reasons:
            rejected.append((seed, i, ",".join(reasons), seq["H"], seq["L"], str(path)))
            continue
        loops = {loop: "".join(seq[loop[0]][j - 1] for j in indices)
                 for loop, indices in ranges.items()}
        cysteines = [loop for loop, s in loops.items() if "C" in s]
        new_sites = [f"{c}:{j+1}" for c in "HL"
                     for j in sorted(sequons(seq[c]) - sequons(parent_seq[c]))]
        repeats = [loop for loop, s in loops.items() if re.search(r"(.)\1{3,}", s)]
        pair = (seq["H"], seq["L"])
        first = seen.setdefault(pair, f"{seed}:{i}")
        rows.append((seed, i, *pair, *(loops[k] for k in format_a.LOOPS),
                     first, ",".join(cysteines), ",".join(new_sites), ",".join(repeats),
                     *(g.get(k, "") for k in ("anchors_le4p5", "fv_pairs_lt2", "max_constant_pairs_lt2",
                                       "min_fab_ND2_A", "min_fab_N104_NAG_A",
                                       "worst_fab_clearance_A", "worst_fab_clearance_10deg_A",
                                       "angle_from_A0_deg")), str(path)))

write(f"{prefix}_coverage.tsv", ("seed", "designs_present", "scratch_dir"), coverage)
write(f"{prefix}_sequence_screen.tsv", ("seed", "sample", "VH", "VL", *format_a.LOOPS,
      "first_exact_pair", "cdrs_with_cysteine", "new_sequons_variable_index", "cdrs_with_repeat4",
      "parent_anchors_le4p5", "parent_fv_pairs_lt2", "parent_max_constant_pairs_lt2",
      "parent_min_fab_ND2_A", "parent_min_fab_N104_NAG_A", "parent_nominal_clearance_A",
      "parent_tilt_clearance_A", "parent_angle_from_A0_deg", "scratch_pdb"), rows)
write(f"{prefix}_screen_rejections.tsv", ("seed", "sample", "reason", "VH", "VL", "scratch_pdb"),
      rejected)
total = len(rows) + len(rejected)
planned = int(os.environ.get("MAB_EXPECTED_MPNN_DESIGNS", 4 * expected))
print(f"{total} designs inspected; {len(rows)} passed sequence integrity; "
      f"{len(rejected)} rejected; {len(seen)} distinct accepted pairs")
if total != planned or len(coverage) != expected:
    sys.exit(1)
