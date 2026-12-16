"""Build matched AF3 inputs or screen the full 412/421 sequence cohort."""
import csv
from importlib import import_module
import json
import os
from pathlib import Path
import sys

pilot = Path("results/04_26_arm_a_sequence_pilot")
stage = Path("results/04_29_arm_a_af3_cohort")
scratch = Path(os.environ["MAB_SCRATCH_ROOT"])
sequence_table = Path("results/04_28_arm_a_breadth_expansion/04_28_sequences.tsv")
with sequence_table.open() as handle:
    cohort = list(csv.DictReader(handle, delimiter="\t"))


def config_for(row):
    seed, sample = int(row["backbone"]), int(row["sample"])
    config = json.loads((pilot / f"04_26_seed_{seed}_af3.json").read_text())
    for entry, chain, size in zip(config["sequences"][:2], ("VH", "VL"), (105, 107)):
        full = entry["protein"]["sequence"]
        if sample == 0 and row[chain] != full[:-size]:
            raise ValueError(f"Pilot sequence differs for {seed}-{sample} {chain}")
        entry["protein"]["sequence"] = row[chain] + full[-size:]
    if sample:
        config["name"] = f"arma_{seed}_mpnn{sample:03d}_fullfab"
    return config


def screen():
    method = import_module("04_26_arm_a_fullfab_qc")
    results = []
    coverage = []
    pilot_jobs = {412: "27789933", 421: "27790229"}
    for row in cohort:
        config = config_for(row)
        seed, sample = int(row["backbone"]), int(row["sample"])
        if sample == 0:
            root = scratch / pilot.name / pilot_jobs[seed] / f"04_26_seed_{seed}_af3" / config["name"]
        else:
            root = scratch / stage.name / "models" / config["name"] / config["name"]
        count = len(list(root.glob("seed-*_sample-*/*_model.cif")))
        if count == 4:
            results.extend((sample, *metrics) for metrics in method.screen(seed, config, root))
        coverage.append((seed, sample, count, str(root)))
    output = Path(sys.argv[2])
    for filename, header, rows in (
        ("07_38_coverage.tsv", ("backbone", "sequence_index", "model_count", "model_dir"), coverage),
        ("07_38_geometry.tsv", ("sequence_index", *method.HEADER), results),
    ):
        with (output / filename).open("w") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(header)
            writer.writerows(rows)
    if len(coverage) != 200 or len(results) != 800:
        raise SystemExit(f"Expected 200 candidates and 800 screened models. Screened {len(results)}.")


if __name__ == "__main__":
    if sys.argv[1] == "screen":
        screen()
    else:
        config = config_for(cohort[int(sys.argv[1])])
        destination = Path(sys.argv[2]) / f"{config['name']}.json"
        destination.write_text(json.dumps(config, indent=2) + "\n")
        print(destination)
