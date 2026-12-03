"""Build one shard of Arm A AF3 inputs or verify the completed model coverage."""
import csv
import json
import os
from pathlib import Path
import sys

stage = "06_04_arm_a_breadth_af3"
root = Path(os.environ["MAB_SCRATCH_ROOT"])
run = root / stage
pilot = Path("results/04_26_arm_a_sequence_pilot/04_26_seed_412_af3.json")
table = Path("results/05_04_arm_a_breadth_mpnn/05_04_sequence_screen.tsv")
reference_features = root / (
    "04_26_arm_a_sequence_pilot/27789933/04_26_seed_412_af3/"
    "arma_412_mpnn0_fullfab/arma_412_mpnn0_fullfab_data.json"
)
with table.open() as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))
template = json.loads(pilot.read_text())
assert len(rows) == 1492
assert len({(r["VH"], r["VL"]) for r in rows}) == len(rows)


def name(row):
    return f"arma_seed{row['seed']}_mpnn{row['sample']}"


def build(shard, target_features):
    processed = json.loads(target_features.read_text())
    target = template["sequences"][2]["protein"]
    annotated = next(s for s in processed["sequences"] if s["protein"]["id"] == "T")
    assert annotated["protein"]["sequence"] == target["sequence"]
    assert all(annotated["protein"].get(k) is not None
               for k in ("unpairedMsa", "pairedMsa", "templates"))
    template["sequences"][2] = annotated
    for row in rows[shard * 4:(shard + 1) * 4]:
        template["name"] = name(row)
        for index, chain, size in ((0, "VH", 105), (1, "VL", 107)):
            protein = template["sequences"][index]["protein"]
            protein["sequence"] = row[chain] + protein["sequence"][-size:]
        path = run / "inputs" / f"{name(row)}.json"
        if not path.exists():
            path.write_text(json.dumps(template) + "\n")
        print(name(row))


def coverage(destination):
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("seed", "design", "candidate", "expected_samples", "samples_present",
                     "samples_archived", "model_directory"))
    expected = {f"seed-{seed}_sample-{i}" for seed in (101, 202) for i in (0, 1)}
    passing = 0
    for row in rows:
        candidate = name(row)
        path = run / "models" / candidate
        found = {p.parent.name for p in path.glob("seed-*_sample-*/*_model.cif")
                 if p.stat().st_size}
        archived = {d.name for d in (destination / candidate).glob("seed-*_sample-*")
                    if list(d.glob("*_model.cif.gz")) and list(d.glob("*_summary_confidences.json"))}
        passing += found == expected and archived == expected
        writer.writerow((row["seed"], row["sample"], candidate, 4, len(found & expected),
                         len(archived & expected), path))
    return 0 if passing == len(rows) else 1


if sys.argv[1] == "inputs":
    build(int(sys.argv[2]), reference_features)
elif sys.argv[1] == "coverage":
    sys.exit(coverage(Path(sys.argv[2])))
else:
    raise SystemExit("Use inputs or coverage.")
