"""Recover resource-failed tasks in a registered project Slurm workflow."""
import getpass
import json
import os
from pathlib import Path
import subprocess
import sys

registry = Path("config/hpc/99_01_active_recovery.json")
work = Path("work/99_01_slurm_recovery")
state_path = work / "attempts.json"
stages = json.loads(registry.read_text())["stages"]
state = json.loads(state_path.read_text()) if state_path.exists() else {}
apply = "--apply" in sys.argv
retry_limit = 2
resource_states = {"TIMEOUT", "NODE_FAIL", "PREEMPTED", "BOOT_FAIL", "REVOKED"}
dependency_reasons = {"DependencyNeverSatisfied", "JobDependency", "InvalidDependency"}


def slurm(*args):
    return subprocess.check_output(args, text=True, timeout=45).strip()


def array_ids(spec):
    result = []
    for part in spec.split(","):
        start, _, end = part.partition("-")
        result.extend(str(i) for i in range(int(start), int(end or start) + 1))
    return result


def save():
    temporary = state_path.with_suffix(".tmp")
    temporary.write_text(json.dumps(state, indent=2) + "\n")
    temporary.replace(state_path)


def retry(stage, tasks, records, refresh):
    attempts = state.setdefault(stage["name"], [])
    jobname = f"mab-retry-{stage['name']}-{len(attempts) + 1}"
    command = ["sbatch", "--parsable", "--requeue", f"--job-name={jobname}",
               f"--partition={stage['partition']}", f"--time={stage['time']}",
               f"--account={os.environ['MAB_' + stage['account'].upper() + '_ACCOUNT']}",
               "--export=ALL,MAB_RECOVERY_ATTEMPT=1",
               f"--output={work.resolve()}/{jobname}_%A_%a.out",
               f"--error={work.resolve()}/{jobname}_%A_%a.err"]
    for key, flag in (("gres", "gres"), ("cpus", "cpus-per-task"), ("mem", "mem")):
        if key in stage:
            command.append(f"--{flag}={stage[key]}")
    if "array" in stage:
        command.append(f"--array={','.join(tasks)}%{stage['throttle']}")
    command.extend([stage["script"], *stage.get("args", [])])
    print(json.dumps({"stage": stage["name"], "retry_tasks": tasks,
                      "retry_of": {task: records[task][2] for task in tasks},
                      "command": command, "refresh": refresh}), flush=True)
    if apply:
        # Recover state if a preceding monitor submitted this name before
        # exiting and had no opportunity to persist the returned job ID.
        existing = slurm("squeue", "-h", "-n", jobname, "-o", "%F").splitlines()
        ids = set(existing)
        if len(ids) > 1:
            raise RuntimeError(f"Multiple active jobs named {jobname}: {ids}")
        job = next(iter(ids)) if ids else slurm(*command).split(";", 1)[0]
        attempts.append({"job": job, "tasks": tasks, "refresh": refresh})
        save()


job_ids = {s["job"] for s in stages}
job_ids.update(a["job"] for history in state.values() for a in history)
job_list = ",".join(sorted(job_ids))
active_ids = set(slurm("squeue", "-h", "-u", getpass.getuser(), "-o", "%F").splitlines())
accounting = {}
for line in slurm("sacct", "-X", "-n", "-P", "-j", job_list,
                  "-o", "JobID,State%40,Reason%40").splitlines():
    job_task, raw_status, reason = line.split("|")[:3]
    job, _, task = job_task.partition("_")
    if task and not task.isdecimal():
        continue
    accounting[(job, task)] = (raw_status.split()[0].rstrip("+"), reason, job_task, " by " in raw_status)

progress = {}
for stage in stages:
    name = stage["name"]
    tasks = array_ids(stage["array"]) if "array" in stage else [""]
    wave = [{"job": stage["job"], "tasks": tasks, "refresh": False}, *state.get(name, [])]
    jobs = {a["job"] for a in wave}
    if jobs & active_ids:
        print(f"{name}: active", flush=True)
        progress[name] = "active"
        continue
    records = {}
    counts = dict.fromkeys(tasks, 0)
    for index, attempt in enumerate(wave):
        for task in attempt["tasks"]:
            if index:
                counts[task] += 1
            records[task] = accounting.get((attempt["job"], task))
    upstream = stage.get("upstream")
    if upstream and progress[upstream] == "active":
        print(f"{name}: waiting for {upstream} recovery", flush=True)
        progress[name] = "active"
        continue
    expected_refresh = bool(upstream and stage.get("refresh") and state.get(upstream))
    refreshed = any(a["refresh"] for a in wave)
    selected = []
    for task, record in records.items():
        if not record:
            continue
        status, reason, _, user_cancelled = record
        resource_failure = status in resource_states
        scheduler_cancelled = (status == "CANCELLED" and not user_cancelled
                               and upstream and state.get(upstream))
        dependency_failure = (status in {"CANCELLED", "FAILED"} and not user_cancelled
                              and (reason in dependency_reasons or scheduler_cancelled)
                              and upstream and progress[upstream] == "complete")
        stale_qc = (expected_refresh and not refreshed and progress[upstream] == "complete"
                    and status in {"FAILED", "COMPLETED"})
        if (counts[task] < retry_limit and (not upstream or progress[upstream] == "complete")
                and (resource_failure or dependency_failure or stale_qc)):
            selected.append(task)
    if selected:
        retry(stage, selected, records, expected_refresh)
        progress[name] = "active"
        continue
    missing = sum(record is None for record in records.values())
    incomplete = {task: record for task, record in records.items()
                  if record and record[0] != "COMPLETED"}
    if missing or incomplete:
        print(json.dumps({"stage": name, "missing_accounting": missing,
                          "manual_review": incomplete}), flush=True)
    progress[name] = "review" if missing or incomplete else "complete"

# The batch wrapper schedules another short control job while work remains.
sys.exit(3 if "active" in progress.values() else 0)
