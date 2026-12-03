# 99_01 — Slurm resource-failure recovery

## Scope and inputs

The [registry](../config/hpc/99_01_active_recovery.json) covers the active
Path C Arm A 200-pair and 1,492-pair campaigns and Arm B 600-backbone
campaign, including their queued analysis stages. Confirm future additions
against the run record and scheduler submission options before registering
them. Path B model access failures and the expressly deferred 122 Arm A
seeds fall outside resource-failure recovery.

## Operation

Rorqual reports Slurm cron disabled and disallows user crontab. A short
CPU controller job checks the registered stages and submits the next
check with a 15-minute eligibility delay while registered work is active.
The first controller job was **28466288**, submitted on 2026-12-03 UTC.
The scheduler controls the actual start.

    sbatch --parsable --output="$PWD/work/99_01_slurm_recovery/monitor_%j.log" --error="$PWD/work/99_01_slurm_recovery/monitor_%j.log" tools/99_runtime_support/99_01_slurm_recovery.sh

While an array wave is active, the controller leaves its running and
eligible pending tasks in place. When a wave ends, it can submit only
the tasks with time, node or preemption failures, with at most two
replacements per task and documented resource settings. Recovery skips
completed candidate outputs. Downstream replacements require successful
upstream accounting and evidence of scheduler dependency cancellation,
or an after-any report that needs refreshing after an upstream retry.
Explicit user cancellation and nonresource failures require review.

The current checker reads sacct and squeue. Its dry run
(`python3 tools/99_runtime_support/99_01_slurm_recovery.py` from the
project root after sourcing config/hpc/rorqual.sh) makes no scheduler
changes. A dry run against a mocked timeout, successful task and
explicit cancellation selected only the timeout. The live dry run
identified all nine registered stages as active.

## Logs and stopping

The controller and replacement-job logs, original/replacement job IDs,
affected array tasks and retry commands are recorded under the project
path `work/99_01_slurm_recovery/`. The lock allows one active controller
at a time. To stop future automatic recovery, create
`work/99_01_slurm_recovery/STOP`. This leaves scientific jobs in their
current scheduler states. There is no pending-job start or successful
completion guarantee. Nonresource errors, missing inputs and scratch
purge impacts require separate handling.
