# Project status

Updated 2026-10-18 03:33 UTC.

**Reporting contract:** `reports/00_06_status.md` is the single canonical project
status report. All future job submissions, completions, QC results, blockers,
and next-step updates must be recorded here and pushed to GitHub.

## Current work — Step 4–5 breadth pilot planning

Automatic PM–DEV handoffs are authorized for Step 0 only. The existing Codex
session queue delivered the coordination check to PM, which acknowledged nonce
`step0-link-20260918` and assigned `STEP0-001`. Protocol and role-owned records
are under `coordination/`.

The following paragraphs summarize the initial Step 0 coordination history;
later execution updates appear below.

DEV prepared `reports/00_01_scope.md` and `reports/00_05_decision_log.md` from existing
documents. PM accepted `STEP0-001` and returned its review through the session
queue, completing a task-and-review cycle. The Step 0 scientific scope gate remains open:
Fc/architecture details, budget/diversity, and risk
policies require user decisions. No target preparation, installation, model/data
acquisition, or scientific run was performed. No active jobs were found in the
startup scheduler check; no jobs were submitted by this work.

`STEP0-002`: recorded the user's requirements for dual-epitope binding,
internalization, Fc-mediated tumor-cell killing, stability, low aggregation, and
well-characterized, sufficiently separated epitopes. PM accepted the transcription.
The user then selected all three objectives as required, with trade-offs flagged
for their decision (`STEP0-003`). Numerical criteria and other scope choices stay open.

`STEP0-004`: user confirmed human B7-H3 binding is required and cross-species
binding is not required. Isoform/soluble policy was later resolved in STEP0-006.
PM accepted this transcription.

`STEP0-005`: literature-only isoform/soluble-antigen recommendation prepared in
`reports/00_03_isoform_review.md`; PM accepted the evidence review. No target preparation or
compute. The policy was subsequently approved in STEP0-006.

`STEP0-006`: user approved required cell-surface human 4Ig binding for both
units, characterization of optional 2Ig binding, and soluble-antigen interference
assessment without a neutralization goal or zero-binding rule. PM accepted the
transcription.

`STEP0-007`: user requires simultaneous A/B engagement of distinct epitopes on
the same human 4Ig-B7-H3 molecule. Feasibility is unverified; independent binding
or binding different molecules alone is insufficient. PM accepted the transcription.

`STEP0-008`: user clarified a full IgG-like 1A + 1B antibody with Fc, replacing
the tandem-scFv-Fc 2A + 2B assumption. Workflow Steps 11–14, controls/handoff,
README, and scope/decision records updated; PM accepted the final revision. No target
preparation or compute. Historical architecture descriptions are superseded.

Step 0 baseline and screening policy are recorded. Step 1 target preparation is
complete as a preliminary mapped ensemble, with PM acceptance after correcting
the Q5ZPR3-2 isoform interpretation and 9LME affinity-tag mapping. The user has
now confirmed the Step 2 preliminary pair: Arm A is the 8H9-like exposed IgV1
FG-loop region and Arm B is the coordinate-derived exposed IgC1 patch 2 around
Q228–R241. No antibody sequence design has started. AGENTS.md, prompts, and
permission settings remain unchanged.

## Completed milestone

Reviewed the scope, workflow, and runtime guidance of all 19 imported skills.
Adapted active instructions and converter templates to the analysis-first
contract; preserved upstream sources. Linked skills for project-local discovery,
added the task index and Rorqual environment, and reconciled key project docs.

## Scientific execution status

Step 1 target preparation ran locally with the verified `scipy-stack/2023b`
module. It produced mapped target metadata, membrane-frame PDB outputs, glycan
controls, and QC records. No antibody sequence design, SLURM job, installation,
model download, or production-scale compute run has occurred.

## Current next analysis — preliminary same-antigen geometry check

The confirmed Arm A/Arm B pair has been carried into a preliminary same-antigen
geometry check. The oriented unbound model gives approximately 61.6 Å centroid
separation and 33.5 Å minimum heavy-atom separation; the 9LY6 model gives 62.0 Å
and 34.2 Å. These are distinct-surface measurements, not Fab-reach or
simultaneous-binding evidence. Preliminary Step 3 anchor sets are recorded for
both arms, while sequence design remains gated on glycan/membrane-aware Fab-pair
geometry.

The Step 1 worker was rerun on 2026-09-21 with the verified
`scipy-stack/2023b` module. The canonical mappings, five-model manifest, and
798-row numbering map were regenerated and inspected. Remaining Step 1
ensemble tasks—representative modeled glycoforms, loop repair/relaxation,
4Ig oligomer hypotheses, and a validated membrane-tilt ensemble—remain blocked
by unverified scientific runtimes; no substitute software or installation was
used.

RFantibody provisioning is authorized and complete outside the repository. The
official RosettaCommons source, isolated uv environment, CUDA 11.8 PyTorch
stack, and official weights are installed in scratch. GPU smoke job 21526260
completed successfully. The bounded two-arm pilot then completed: RFdiffusion
21526509, ProteinMPNN 21526896, and RF2 21526897 all exited 0. The pilot
produced backbones, sequences, and RF2 structures. QC found severe sub-angstrom
heavy-atom overlaps between antibody and target chains in the output structures;
RF2 also reported no interface residues for the B-arm inputs and disabled
hotspots. These outputs are rejected for design ranking and are not evidence of
target binding. Diagnosis identified the previous pilot's non-default
`diffuser.T=50` override as a likely contributor to the large motif RMSD and
clashes. A one-design-per-arm corrected RFdiffusion pilot using the model
default diffusion horizon was submitted as SLURM job 21563096. It completed,
but the follow-up still reported approximately 24–28 Å motif RMSD and produced
sub-angstrom H/L–T overlaps for both arms. It therefore also fails geometry QC;
the diffusion-horizon override was not the sole cause. Dependent ProteinMPNN and
RF2 jobs remain unsubmitted while RFantibody target and motif handling are
diagnosed against a known-good example.

`21666857` passed the tracked input-pipeline QC after correcting two preparation
errors: the wrong source chain had been selected from the 20G5 complex, and the
spatial crop had disconnected Cα segments. Corrected contiguous AFDB-target
windows now pass chain, hotspot, continuity, and pre-existing clash checks. The
next gated task is an official runtime control, followed by one corrected
RFantibody backbone design per arm.

The tracked official runtime-control job `21666899` was submitted on 2026-09-23
to the H100 MIG partition and is pending scheduler priority. No B7-H3 design,
ProteinMPNN, or RF2 job has been submitted while this control is pending.

Runtime control `21666899` has now completed successfully (exit 0). The
official RSV example produced motif RMSD 0.13 Å, H/L/T chains, and no runtime
errors. The next gated task is one corrected B7-H3 RFantibody backbone design
per arm using the passing input-pipeline crops.

Corrected B7-H3 RFantibody pilot job `21670962` was submitted on 2026-09-23
using the passing input crops, one design per arm, default diffusion horizon,
and the approved Arm A/Arm B hotspots. Slurm terminated it at the one-hour time
limit before either arm produced an output PDB. This is an execution-time
failure, not a scientific result. ProteinMPNN and RF2 remain unsubmitted.

The retry was split into independent two-hour arm jobs: Arm A `21676743` and
Arm B `21676744`. Both completed successfully. Motif RMSD was below 0.35 Å for
both arms and hotspot sequences were IRDF (A) and QQHSTTQR (B). Arm B has a
3.047 Å minimum H/L–T distance and is a provisional backbone-QC pass. Arm A
has one 1.758 Å H/L–T atom pair and is held for a fresh backbone draw. No
ProteinMPNN or RF2 job has been submitted yet.

Fresh nondeterministic Arm A retry job `21681492` was submitted with a separate
two-hour allocation. Arm B remains at its provisional backbone-QC pass while
this retry is pending.

Arm A retry `21681492` completed successfully. It reported motif RMSD
0.21–0.25 Å, minimum H/L–T distance 2.768 Å, and no pair below 2.0 Å. Both
arms now pass the preliminary backbone QC and are eligible for a bounded
ProteinMPNN sequence pilot. No sequence-design job has started yet.

ProteinMPNN pilot job `21719319` completed successfully with two deterministic
CDR-loop sequences per accepted backbone (four candidates total). The tracked
RF2 wrapper `tools/05_rf2_qc/rfantibody_b7h3_rf2_job.sh` was committed and pushed as
`bd0dc0b`. RF2 job `21741284` completed successfully on 2026-09-24 with three
recycles per arm, official `RF2_ab.pt` weights, and seeds 101 (Arm A) and 202
(Arm B). It produced four best PDBs, but all four failed the preliminary
geometry screen: each had a minimum H/L–T heavy-atom distance below 2.0 Å.
Therefore 0/4 candidates pass RF2 QC. Results and the scratch paths are
recorded in `reports/05_01_rf2_qc.md`; no candidate advances to
independent validation or whole-IgG assembly until coordinate handling is
diagnosed.

The full pilot candidate accounting is recorded in
`reports/07_01_candidate_accounting.md`. In the corrected lineage, 2/2 input windows
passed QC, 2 arm backbones passed after the Arm A retry, ProteinMPNN produced 4
sequence candidates (2 per arm), and RF2 evaluated all 4; 0/4 passed the RF2
geometry screen. The workflow's approximately 10,000-backbone
production figure and 5–20 sequences per retained backbone are planning ranges,
not completed work or a current production run.

To distinguish a model/input problem from a B7-H3-specific result, the tracked
official RF2 H/L/T example control
(`tools/05_rf2_qc/rfantibody_rf2_official_control_job.sh`) was committed and pushed as
`5aa41c9`, then completed successfully as Slurm job `21747881`. With the same
RF2_ab weights, three recycles, cautious mode, and shared geometry checker, the
official output had pLDDT `0.903`, minimum heavy-atom H/L–T distance `3.167 Å`,
6 contacts below 4.5 Å, and zero overlaps below 2.0 Å. The shared checker was
corrected to recognize digit-prefixed hydrogen atom names, and both the
official control and B7-H3 outputs were recomputed. The control still passes
and points to a B7-H3 input/output representation issue rather than a
universal RF2 or checker failure. Details are in
`reports/05_04_rf2_official_control.md`.

## Current refresh — 2026-09-25

No project Slurm jobs are active. The official RF2 control `21747881` and the
B7-H3 RF2 pilot `21741284` both completed successfully at the scheduler level.
The official control passed the corrected heavy-atom geometry check, while the
four B7-H3 RF2 outputs remain rejected for sub-2 Å overlaps. The coordinate
audit confirms that the accepted backbones and ProteinMPNN inputs are clean and
that the problematic overlaps are introduced in the RF2 B7-H3 outputs.

The project was previously paused at this diagnostic gate: no candidate
advances to AF3, RF3, whole-IgG assembly, or production-scale generation. That
diagnostic-only next step is superseded by the user's later STEP4-001 breadth
pilot decision below. This refresh was written on 2026-09-25 so the tracked
status reflects the current scheduler and scientific state.

The user has now approved a bounded Step 4–5 breadth pilot. The scope is
100–300 RFantibody backbones per active epitope/hotspot definition and
approximately four ProteinMPNN sequences per retained backbone. The current
two-definition scope is Arm A and Arm B, for a planning range of 200–600
backbones and approximately 800–2,400 sequences before filtering. This is a
documentation and authorization milestone only; no jobs have been launched for
this breadth pilot. The complete scope and promotion gates are in
`reports/04_01_backbone_sequence_pilot.md`, and the decision is recorded as
`STEP4-001` in `reports/00_05_decision_log.md`.

The first breadth-pilot execution has now been submitted through the tracked
array wrapper `tools/04_design_sequence/rfantibody_b7h3_backbone_pilot_array.sh` (commit
`fe5da2d`). Arm A array `21799356` and Arm B array `21799357` each contain 100
one-design GPU tasks with a maximum concurrency of 20 and a two-hour task
limit. They use the corrected target crops, the fixed H/L/T framework, the
approved Arm A/Arm B hotspot sets, the RFdiffusion antibody weights, one design
per task, and independent nondeterministic tasks for pilot diversity. Outputs
are written under
`/scratch/ghaedi/mab/rfantibody_b7h3_backbone_pilot_20260925/{A,B}/task_<id>/`.
No ProteinMPNN or RF2 expansion has been submitted for this breadth pilot yet;
those stages remain gated on backbone output inspection and QC.

## Pilot execution refresh — 2026-09-25 15:22 UTC

Arm A array `21799356` has completed all 100/100 tasks successfully and has
produced 100 backbone PDBs with per-task metadata. Arm B array `21799357` has
completed 12/100 tasks, has 6 tasks running, and has 82 tasks pending scheduler
priority; 12 backbone PDBs with metadata are currently available for Arm B.
No task failures or timeouts are recorded so far. Output inspection and
backbone QC will begin only after the corresponding arm's task set is complete;
ProteinMPNN remains unsubmitted for this pilot.

The user expanded the pilot to the upper bound of **300 backbones per arm**.
Additional array `21802537` (Arm A, tasks 100–299) and array `21802538` (Arm B,
tasks 100–299) were submitted with the same tracked wrapper and resources.
Together with the original 0–99 arrays, these will produce 300 Arm A and 300
Arm B backbone tasks without duplicating completed task IDs. The additional
arrays are currently pending scheduler priority.

## Pilot execution refresh — 2026-09-25 16:03 UTC

The original Arm A array `21799356` and original Arm B array `21799357` are
complete at 100/100 tasks each. The additional Arm A array `21802537` has
159/200 tasks completed, 10 running, and 31 pending; Arm A currently has 259
backbone PDBs and metadata records available out of the 300 target. The
additional Arm B array `21802538` remains pending, so Arm B currently has 100
backbone PDBs out of the 300 target. No array task failures are recorded.

Both expanded arrays have now completed successfully: Arm A array `21802537`
and Arm B array `21802538` each completed 200/200 additional tasks, with no
array task failures recorded. The full breadth pilot therefore contains 300/300
Arm A backbone PDBs and 300/300 Arm B backbone PDBs, each with per-task
metadata. Backbone QC is the current gate. No ProteinMPNN jobs have been
submitted for the breadth pilot yet.

The next stage is a traceable ProteinMPNN array: approximately four
deterministic CDR-loop sequences per backbone, up to 1,200 Arm A and 1,200 Arm
B sequences (2,400 total) before sequence QC. RF2 remains downstream of
ProteinMPNN outputs and will not be submitted in advance.

The detailed RF2_ab scientific explanation is recorded in
`reports/05_05_rf2_ab_review.md`. It documents why RF2_ab is the antibody-specific
post-ProteinMPNN validation gate, what it can and cannot establish, and how the
earlier B7-H3 diagnostic result is interpreted. The separate RF3 note remains
in `reports/06_02_rf3_ab_review.md` for future independent-validation planning.

The ProteinMPNN wrapper `tools/04_design_sequence/rfantibody_b7h3_proteinmpnn_array.sh` was
committed and pushed as `def2020`. Arm A array `21807824` and Arm B array
`21807825` were submitted with 300 one-backbone tasks each, maximum concurrency
20, one-hour task limits, CDR loops H1/H2/H3/L1/L2/L3, temperature 0.1, four
sequences per backbone, and the official
`ProteinMPNN_v48_noise_0.2.pt` weights. The original arrays completed at the
Slurm level, but output inspection found 22 Arm A tasks and 34 Arm B tasks with
zero sequence PDBs. Their logs show a `FileNotFoundError` from the RFantibody
wrapper's shared relative `temp.pdb`; concurrent tasks on the same node could
collide even though Slurm reported exit 0. The wrapper was corrected in commit
`6b962a3` to run each task from its unique output directory.

Before retry, 278 Arm A tasks produced four sequences each (1,112 PDBs) and
266 Arm B tasks produced four each (1,064 PDBs). Retry arrays `21836469` (Arm A,
22 missing task IDs) and `21836470` (Arm B, 34 missing task IDs) were submitted
with the corrected wrapper. Outputs and metadata remain under
`/scratch/ghaedi/mab/rfantibody_b7h3_proteinmpnn_20260925/{input,output}/`.
RF2 remains gated until all 2,400 sequence outputs are present and checked.

The user authorized RF2 on the sequence models already available, without
waiting for the missing ProteinMPNN retries. The tracked wrapper
`tools/05_rf2_qc/rfantibody_b7h3_rf2_array.sh` was committed and pushed as `434773c`.
Arm A RF2 array `21836656` and Arm B RF2 array `21836657` were submitted with
300 task slots each, three recycles, `RF2_ab.pt`, task-specific seeds, and
empty-task skipping. At submission, 1,128 Arm A and 1,064 Arm B sequence PDBs
were available; the arrays process each existing task directory and record
skipped empty directories. Both RF2 arrays are currently pending scheduler
priority. RF2 outputs will be QC'd before any candidate ranking or whole-IgG
assembly.

## Setup checks

All 19 skills passed the existing skill-format checker. Codex app-server
`skills/list` with a forced reload returned all 19 project skills enabled. The
relative discovery links resolve; the environment file passed Bash syntax checking
and exported the intended project paths and CPU/GPU accounts. Converter templates
match the maintained skill instructions. Upstream source files are unchanged.
These checks establish instruction discovery and environment configuration, not
scientific execution readiness.

## 2026-09-16 plan-hardening milestone

Revised `doc/project-1-computational-first-process.md` after a full workflow
review. Added a pre-production scope gate, full-target back-mapping before
RFantibody scale-up, and an explicit developability assessment spanning sequence
and chemical liabilities, conformational stability, colloidal behavior, format
and process risk, and immunogenicity hypotheses. Integrated the risk assessment
through mutation, ensemble ranking, linker selection, and complete Fc-dimer
filtering. Added construct-level risk records and fit-for-purpose experimental
follow-up categories, while keeping computational predictions distinct from
measurements. Plan references now include antibody developability and
immunogenicity guidance.

`STEP0-009`: Fc/pairing evidence review prepared in
`reports/00_04_fc_pairing_review.md`. Recommends effector-competent human IgG1 and
preservation of cognate Fab pairs, with cFAE the leading assembly route and
CrossMab an alternative. Recommendations remain unselected; PM artifact review
requested. No scientific runs, installations, target preparation or Step 1 work.
PM accepted STEP0-009 with no material artifact correction. The independent PM
record clarifies that standard cFAE need not mutate the native IgG1 hinge.

`STEP0-010`: the user approved proceeding with the recommended provisional
baseline. The working product is a complete human IgG1-like 1A + 1B antibody
with active Fc, cognate Fab pairing, cFAE as leading assembly, and CrossMab as
fallback. Exact sequences, Fc mutations, hinge, glycoform, FcRn policy and
construct-specific performance remain unresolved. PM accepted the Step 0
baseline with no material correction.

`STEP0-011`: prepared a provisional screening and developability policy. It
keeps binding, cis geometry, internalization, Fc activity, and developability
as separate evidence tracks; preserves diversity; and keeps numerical budgets,
thresholds and assay cutoffs open. PM review requested.

`STEP1-001`: ran the existing target-preparation worker with the verified
scipy-stack module. Canonical human 4Ig inputs, mapped experimental structures,
membrane-frame outputs, glycan controls, and QC metadata were produced. The
short 2Ig form is retained as a membrane comparison using its own
isoform-specific span around residues 250–271; soluble/shed antigen remains a
separate state. Preliminary 20G5-like and T3CL11-like contact regions are
documented for Step 2; final epitope carry-forward remains a scientific
decision.

PM review found and DEV corrected an N-terminal affinity-tag alignment issue in
9LME: the regenerated map anchors model residue 29 onward to canonical residue
29 onward (resolved range 29–240). The 2Ig membrane interpretation was also
corrected; soluble/shed antigen remains separate. PM accepted the corrected
artifact with no material correction. Step 2 still requires a user decision on
which preliminary candidate regions to carry forward.

## RF2 execution update — 2026-09-27 04:03 UTC

The authorized RF2_ab arrays completed successfully at the scheduler level:
Arm A job `21836656` and Arm B job `21836657` completed all 300/300 task
slots with Slurm exit code 0. RF2 processed the currently available
ProteinMPNN outputs and wrote 1,176 Arm A `*_best.pdb` structures and 1,188
Arm B structures, 2,364 RF2 structures total. The RF2 metadata records six
Arm A and three Arm B task directories as skipped because their input sequence
directory was empty; this reflects the earlier ProteinMPNN output shortfall,
not a successful design result.

No non-empty RF2 stderr files were found for these arrays. The structures have
not yet passed the project geometry/interface QC or candidate-ranking gate.
RF2 completion therefore does not authorize AF3/RF3, whole-IgG assembly, or
experimental claims. The next computational gate is a traceable QC summary
over the 2,364 RF2 outputs, with rejected structures and reasons preserved.

The QC worker was committed as `57925db` and submitted to Slurm as CPU job
`21885138`. It loads the verified `scipy-stack/2026b` environment and writes
separate Arm A and Arm B TSV summaries under
`results/05_01_rf2_qc_20260927/`. The job was pending at submission;
its completion and scientific pass/reject counts will be recorded here before
any downstream ranking.

The first submission failed immediately because `scipy-stack/2026b` is listed
by module discovery but is not available on this cluster (`21885138`, exit
`1:0`). The worker was corrected to use the available `scipy-stack/2025a`
module; no scientific QC calculation ran in the failed attempt. A replacement
submission is required and will supersede the failed job.

Replacement QC job `21885145` was submitted with the corrected module and was
pending at the scheduler check. Its Slurm result and QC counts remain pending.

Replacement job `21885145` completed successfully in 34 seconds (Slurm exit
`0:0`). It processed 1,176 Arm A and 1,188 Arm B RF2 structures and wrote the
durable TSV summaries under `results/05_01_rf2_qc_20260927/`. Under
the current hard geometry screen (minimum heavy-atom distance at least 2.0 Å
and zero antibody–target pairs below 2.0 Å), direct inspection found 167/1,176
Arm A and 155/1,188 Arm B structures meeting that geometry criterion. The
remaining structures contain 55,880 Arm A and 70,993 Arm B sub-2.0 Å overlap
pairs. The mean minimum distances across all models were 1.047 Å and 0.975 Å,
respectively. These are computational geometry results, not claims about
measured binding. The pass subset is eligible for the next screening report;
the overlap-rejected structures remain excluded from ranking and downstream
AF3/RF3 or whole-IgG work.

The initial report incorrectly stated zero passes because its shell count did
not strip carriage returns from the TSV status field. The QC worker now writes
Unix line endings, and the job is being rerun to replace the durable summaries
and verify the corrected counts.

Corrected QC rerun `21885271` was submitted and was pending at the scheduler
check. Its output will supersede the earlier line-ending-affected summaries.

Corrected QC rerun `21885271` completed successfully in 25 seconds (Slurm exit
`0:0`). The Unix-line-ending summaries now count 167/1,176 Arm A models and
155/1,188 Arm B models as geometry passes; 1,009 Arm A and 1,033 Arm B models
remain rejected for at least one sub-2.0 Å antibody–target overlap. Among the
passes, 50 Arm A and 37 Arm B have minimum distances at least 3.0 Å, and 11
Arm A and 13 Arm B are at least 4.0 Å. The pass subset is now the valid input
for the next interface-screening stage, while the rejected structures remain
excluded.

The interface-screening worker was committed as `ab5ffc5` and submitted as
CPU Slurm job `21885408`. It uses the canonical crop mappings (Arm A target
86–169 and Arm B target 188–281) to translate RF2's renumbered target chain
back to the selected Arm A residues 126–129 and Arm B residues 228, 229, 232,
234, 236, 238, 240 and 241. It screens only the 322 geometry-passing models
and writes durable per-model TSV files under
`results/05_02_interface_screen_20260927/`. The job was pending at
submission; its completion and contact-coverage counts will be recorded here.

Interface screen job `21885408` completed successfully in four seconds (Slurm
exit `0:0`). Of the 167 Arm A geometry passes, 162 contacted some target
residue and 70 contacted at least one selected Arm A residue; 37 contacted at
least two selected residues. Of the 155 Arm B geometry passes, 148 contacted
some target residue and 129 contacted at least one selected Arm B residue; 98
contacted at least two selected residues. H/L chain contact counts were 98/167
for Arm A and 107/155 for Arm B. The detailed method and per-model records are
in `reports/05_02_interface_screen.md` and
`results/05_02_interface_screen_20260927/`. These are contact-coverage
observations, not affinity or biological validation; no final interface cutoff
has been selected.

## Current RF2 gate interpretation — 2026-09-27 04:31 UTC

There are 322 geometry-passing RF2 models in total (167 Arm A plus 155 Arm B).
“Passing” here means that the generated coordinates do not contain the defined
sub-2.0 Å antibody–target steric overlap; it does not establish affinity,
epitope engagement, internalization, Fc activity, or developability. The next
step is interface screening of these 322 models: confirm H/L/T chain integrity,
count meaningful target contacts, map contacts to the selected Arm A and Arm B
B7-H3 regions, and preserve per-model rejection reasons. That interface screen
is now complete. No Slurm jobs are active. The next gate is to define a
transparent diversity/contact shortlist from these records and run independent
structure validation on that shortlist; no affinity, internalization, Fc, or
developability claim has been made.

The workflow contract now explicitly records AlphaFold 3 as the required
independent validation method for the RF2-filtered shortlist. It must be run
with documented local availability, multiple seeds/samples, and retained
confidence/interface metrics; AlphaFold 3 predictions remain computational
hypotheses and do not establish affinity or biological activity.

The official-control-equivalent shortlist worker was committed as `01fd0cf` and
submitted as CPU Slurm job `21886323`. It applies the control's observed
minimum H/L–T distance of 3.167 Å and zero sub-2.0 Å overlaps, requires the
existing H/L/T and sequence-mapping checks, and keeps one strongest
interface-scored model per RF2 task. B7-H3 outputs have no pLDDT field matching
the control, so no pLDDT cutoff is invented. The job was running at submission;
its shortlist counts will be recorded here after completion.

Control-equivalent shortlist job `21886323` completed successfully in one
second (Slurm exit `0:0`). It found 42 Arm A and 30 Arm B models meeting the
official-control geometry gate, then retained one strongest interface-scored
representative per RF2 task: 40 Arm A and 29 Arm B models. Among those
representatives, 11 Arm A and 19 Arm B contact at least one selected epitope
residue; 4 Arm A and 11 Arm B contact at least two. The durable shortlist and
full criteria are recorded in
`reports/05_03_control_shortlist.md` and
`results/05_03_control_shortlist_20260927/`. This is a structural
shortlist only; the next independent validation gate remains AlphaFold 3.

## AlphaFold 3 runtime check — 2026-09-27

The required AF3 validation cannot be submitted on the current cluster yet.
Runtime discovery found the module `hmmer-alphafold3/3.4`, but it provides only
the `jackhmmer` executable; no AlphaFold 3 runner, model weights, or supported
AF3 command is installed or visible. No AF3 job was submitted, no software was
installed, and no alternative predictor was silently substituted. The 40 Arm A
and 29 Arm B shortlist files remain the frozen input for AF3 once an authorized
and verified runtime is available.

The user authorized AlphaFold 3 installation and required model/runtime setup
on 2026-09-27. Planned scratch locations are
`/scratch/ghaedi/mab/alphafold3_src`, `/scratch/ghaedi/mab/alphafold3_model`,
and `/scratch/ghaedi/mab/alphafold3_db`; no source, container, model weights, or
databases will be committed to Git. The installation will use a cluster-
compatible container/runtime if available, and commands, versions, paths, and
job IDs will be recorded here.

The first direct `uv sync --no-dev` attempt used the shallow source checkout and
reached CMake configuration, but the login-node build failed at Ninja process
creation with `posix_spawn: Operation not permitted`. No package install was
completed by that attempt. The tracked worker
`tools/99_runtime_support/alphafold3_install_job.sh` moves the same build and AF3 data test into a
CPU Slurm allocation with eight build CPUs; it does not download databases or
model weights.

The Slurm installation/data-test job `21934560` was submitted with the
authorized CPU account and is now running on compute node `rc32308`. Its build,
data-test result, and any infrastructure failure will be recorded before model
weights or databases are considered.

Job `21934560` failed with exit `1:0` after 6:41. The AF3 source and Python
dependency resolution started, but CMake attempted to clone `pybind11` from
GitHub on the compute node and failed after three connection timeouts. This is
a compute-node network restriction, not an AF3 model or scientific result. No
model weights or databases were downloaded. The next installation attempt must
prefetch the C++ dependencies from the login environment and build without
compute-node network access.

The five pinned C++ dependencies (`pybind11`, `abseil-cpp`, `pybind11_abseil`,
`libcifpp`, and `dssp`) were prefetched into
`/scratch/ghaedi/mab/alphafold3_deps` from the login environment at the exact
commits declared by the AF3 CMake file. The installation worker now points
CMake at those local source trees so the retry does not require compute-node
network access.

On the login environment, the AF3 runtime lock was resolved and its 69 Python
runtime packages were cached in the scratch virtual environment. The build
requirements were restored afterward, and the Slurm worker now uses
`--no-build-isolation` so it does not ask PyPI for build packages on the compute
node.

Retry installation/data-test job `21935156` was submitted with the prefetched
dependency paths and was pending at the scheduler check. Its build and AF3 data
test result will be recorded separately from failed job `21934560`.

After `21935156` failed on compute-node PyPI access, the runtime and build
requirements were cached on the login environment and the worker was changed
to `--no-build-isolation`. A new installation/data-test job `21935549` was
submitted and was pending at the scheduler check. This job is the next AF3
installation attempt; no prediction job has been submitted.

## Job-result notification contract — 2026-09-28

After every Slurm, installation, validation, or analysis job, DEV must notify
the user with the exact job ID, success/failure state, inspected evidence, and
the next plan. DEV must update this canonical status report and any relevant
report, commit and push the durable record to GitHub, and report the commit and
push status. A job remains open until its result, blocker or failure
disposition, and next plan are both recorded and communicated.

AF3 retry job `21935156` failed with exit `2:0` after 48 seconds. The local C++
dependency paths were accepted, but `uv` attempted to fetch the Python build
requirements from PyPI on the compute node and timed out. No AF3 package was
installed and no prediction ran. The next plan is to pre-cache the pinned
Python build requirements on the login environment, then rerun the Slurm build
with offline resolution and the already prefetched C++ sources.

Job `21935549` failed with exit `1:0` after two seconds. AF3 reached its build
metadata stage but raised `ModuleNotFoundError: setuptools_scm`, an undeclared
build dependency in the current AF3 `pyproject.toml`. No AF3 package, data test,
model weights, or prediction was produced. The next plan is to cache
`setuptools_scm` in the scratch environment and rerun the same offline build.

`setuptools_scm` and its supporting packages were installed into the scratch
AF3 virtual environment from the login environment. Retry installation/data-
test job `21957223` was then submitted and was pending at the scheduler check.
This retry still performs installation and the official AF3 data test only; no
model parameters, databases, or antibody predictions are involved.

Job `21957223` failed with exit `1:0` after 6:39. Although the dependency
clones were present, CMake did not consume the environment-only source hints and
again attempted a compute-node GitHub clone of `pybind11`. The worker also
needed to restore build requirements after `uv sync`. The next worker revision
passes explicit `CMAKE_ARGS` source directories, performs offline sync, restores
the build requirements offline, and then builds without isolation.

Corrected installation/data-test job `21958028` was submitted with the explicit
offline dependency configuration and was pending at the scheduler check. It is
the current AF3 installation attempt; no prediction job has been submitted.

Job `21958028` failed with exit `1:0` after 6:53. The explicit local override
worked for `pybind11`, but CMake's content-name normalization leaves the
`abseil-cpp` hyphen in its cache variable, so the incorrect underscore form was
ignored and compute-node GitHub access was attempted. The next retry corrects
that one CMake variable; no AF3 package or prediction has succeeded yet.

Retry installation/data-test job `21959184` was submitted with the corrected
`FETCHCONTENT_SOURCE_DIR_ABSEIL-CPP` setting and is pending scheduler priority.

Job `21959184` failed with exit `1:0` after 6:55. The Abseil override worked;
the next nested dependency was Eigen 3.4.0, fetched by `libcifpp` from GitLab,
and compute-node network access failed again. Eigen 3.4.0, Boost Regex 1.83.0,
and libmcfp 1.3.1 were prefetched on the login environment. The next retry
adds explicit local overrides for these nested CMake dependencies.

Retry installation/data-test job `21960071` was submitted with the nested
dependency overrides and is pending scheduler priority. No AF3 prediction job
has been submitted.

Job `21960071` started at `2026-09-28 10:26:18 UTC` and failed at
`10:28:54 UTC` with exit `1:0` after 2:36. All prefetched C++ dependencies
were accepted; configuration then failed because `libcifpp` attempted to
download the wwPDB chemical-component dictionary from a compute node. The
current protein-only AF3 validation does not require that optional CCD download,
so the next retry disables `CIFPP_DOWNLOAD_CCD` during configuration.

Retry installation/data-test job `21960360` was submitted with the CCD
download disabled. It started at `2026-09-28 10:36:18 UTC` on compute node
`rc32421` and is currently running the AF3 C++ build. No model weights,
databases, or AF3 predictions are involved in this retry.


Job `21960360` failed at `2026-09-28 10:43:16 UTC` on `rc32421` with Slurm exit `1:0` after 6:58. The CCD download was successfully disabled and the prefetched C++ dependencies were accepted. Configuration then entered the optional `libcifpp` test directory, which attempted to clone Catch2 v2.13.9 from GitHub and failed because compute nodes have no outbound GitHub access. No AF3 package, data test, model weights, databases, or predictions were produced. The next retry sets `BUILD_TESTING=OFF`; this skips optional dependency tests that are not required for the AF3 runtime/data-test installation and avoids downloading Catch2.

Retry installation/data-test job `21961067` was submitted with `BUILD_TESTING=OFF` to skip optional Catch2 tests. It is the next offline AF3 installation attempt; no model weights, databases, or AF3 predictions are involved. The preceding milestone commit is `7e3ba16`; its push was rejected because GitHub denied the configured account `hamidghaedi` access to the repository, so the commit remains preserved locally pending authentication/remote authorization.

Job `21961067` started at `2026-09-28 10:56:15 UTC` on `rc32121` and failed at `10:57:34 UTC` with exit `1:0` after 1:19. The AF3 package build completed successfully, but the official data test failed at import because `libcifpp` could not find `components.cif`. Disabling the CCD download avoided the blocked wwPDB fetch but also removed this runtime resource. Per the user instruction, no further job is to be submitted now. No model weights, databases, or antibody predictions were produced.


The official wwPDB chemical-component dictionary was downloaded on the login environment from `https://files.wwpdb.org/pub/pdb/data/monomers/components.cif` (518,315,101 bytes) and staged at `/scratch/ghaedi/mab/alphafold3_deps/cifpp/rsrc/components.cif`. The repair worker now copies this staged file into the libcifpp source tree and enables CCD installation while retaining `BUILD_TESTING=OFF`; compute nodes do not need external network access.

Repair installation/data-test job `21963372` was submitted with the staged wwPDB CCD file and offline C++ dependencies. This is the single authorized retry after failure `21961067`; no prediction job is part of it.

Repair job `21963372` started at `2026-09-28 11:26:26 UTC` on `rc32610` and failed at `11:26:42 UTC` with exit `1:0` after 16 seconds. The AF3 package rebuilt, but the official data test still raised `ImportError: Could not find the libcifpp components.cif file`; the staged CCD file was not available in the runtime data directory used by the extension. Per the user instruction, no further job will be submitted now. The next repair would need a clean build/install with an explicitly verified libcifpp data path, but it is not being run in this cycle.


The next repair explicitly exports `LIBCIFPP_DATA_DIR` to the staged CCD directory and checks that `components.cif` is non-empty inside the Slurm job before running the AF3 data test.


Targeted CCD-path repair job `21965099` was submitted. It performs the explicit `LIBCIFPP_DATA_DIR` check and the official AF3 data test; no model weights, databases, or predictions are involved.

Job `21965099` started at `2026-09-28 11:53:22 UTC` on `rc31830` and failed at `11:53:50 UTC` with exit `1:0` after 28 seconds. The explicit `LIBCIFPP_DATA_DIR` fix worked: AF3 passed the earlier CCD lookup, then failed because the generated `chemical_component_sets.pickle` intermediate was absent. AF3's `build_data.py` must be run after the CCD is available to generate `ccd.pickle` and `chemical_component_sets.pickle` before the data test. No weights, databases, or predictions were used.


The next repair worker now runs AF3 `build_data()` with the staged `LIBCIFPP_DATA_DIR` before the official data test, generating the missing `ccd.pickle` and `chemical_component_sets.pickle` files.


Intermediate-data repair job `21965591` was submitted. It runs `build_data()` offline, then the official AF3 data test; no weights, databases, or predictions are involved.

Job `21965591` started at `2026-09-28 12:07:09 UTC` on `rc31830` and failed at `12:08:14 UTC` with exit `1:0` after 1:05. `build_data()` succeeded and generated `ccd.pickle` and `chemical_component_sets.pickle`; the official data test then failed in its two featurisation tests because the `jackhmmer` executable was not found in `PATH`. The remaining issue is HMMER runtime availability/configuration, not the AF3 package or CCD data. No weights, databases, or predictions were used.


The HMMER runtime was located as module `hmmer-alphafold3/3.4`; the worker now loads it before the AF3 data test so `jackhmmer` is available.


HMMER validation retry job `21966382` was submitted with `hmmer-alphafold3/3.4` loaded. It runs intermediate-data generation and the official AF3 data test only.

Job `21966382` completed successfully on `rc32319` from `12:34:44` to `12:36:04 UTC` (1:20, exit `0:0`). The worker loaded `hmmer-alphafold3/3.4`; `build_data()` generated both CCD intermediates; Jackhmmer, Hmmbuild, and Hmmsearch ran against the official miniature test databases; and all 7 official AF3 data tests passed. Two nonfatal chemistry warnings were emitted for component `7BU`, but the tests completed `OK`. This validates the AF3 source installation and data pipeline only; no model weights, full databases, GPU inference, or antibody predictions were run.

AF3 production assets are being staged in scratch after user authorization on 2026-09-28. The official model archive `af3.bin.zst` (974 MB) was downloaded from the Google storage URL into `/scratch/ghaedi/mab/alphafold3_params/`. The official `fetch_databases.sh` process is currently downloading and unpacking the versioned PDB, UniRef90, UniProt, BFD, MGnify, RNA, and RFam databases into `/scratch/ghaedi/mab/alphafold3_databases/`; it remains active and no validation prediction has been submitted yet.

The complete AF3 production assets are staged in scratch: the 974 MB parameter archive plus 195,859 PDB mmCIF files and all eight official sequence/RNA databases. Two representative RF2 control-gate candidates (Arm A task 265 and Arm B task 131) were converted to AF3 inputs with chains H/L/T and seeds 101/202. The first GPU validation is a two-candidate pilot with two diffusion samples and three recycles per seed; it is a runtime/pose-validation pilot, not the full 69-candidate shortlist campaign.


AlphaFold 3 validation pilot job `` was submitted as a two-task H100 array for Arm A task 265 and Arm B task 131. It uses the staged model/database assets, seeds 101/202, two diffusion samples, and three recycles; no full shortlist batch has been submitted.


The initial AF3 GPU pilot submission was rejected before execution because the fixed `gpubase_interac` partition could not accept the request. The worker now omits a fixed partition and retains the verified `def-ghaedi_gpu` account plus `gpu:h100:1`, allowing scheduler placement.


AF3 GPU validation pilot retry job `21972327` was accepted by Slurm as a two-task H100 array for the Arm A and Arm B representative inputs.

AF3 pilot array `21972327` is partially complete: task 0 (Arm A representative task 265) completed successfully on H100 node `rg21704` in 36:49, including full MSA and inference. Task 1 (Arm B representative task 131) remains running on `rg31701` in its MSA stage. Arm A output is in `/scratch/ghaedi/mab/af3_validation_pilot/armA_task265/`; no scientific result interpretation is finalized until both tasks finish.

Arm A AF3 pilot outputs from job `21972327_0` have been copied from scratch into tracked `results/06_01_af3_validation_pilot/armA_task265/`, including all four seed/sample model mmCIF files, confidence JSON files, ranking scores, generated data JSON, and the AF3 terms file. Arm A completed successfully in 36:49 on H100; the four ranking scores were 0.6139, 0.6062, 0.6080, and 0.6142. The Arm B array task remains running, so no cross-arm interpretation is recorded yet.

AF3 pilot array `21972327` is complete: task 0 Arm A finished in 36:49 and task 1 Arm B finished in 1:01:22, both exit `0:0` on H100 nodes. Arm B outputs from task 1 are now copied into tracked `results/06_01_af3_validation_pilot/armB_task131/`. Arm B ranking scores were 0.60, 0.60, 0.58, and 0.60; all four models had no clashes. H/L chain-pair ipTM was high (~0.85–0.90), while H/L-to-T chain-pair ipTM was low (~0.10–0.15) with high antibody–T PAE (~11–20 Å). Together with Arm A's low antibody–T ipTM (~0.16–0.18), the pilot supports antibody folding/H-L pairing but does not support confident B7-H3 interface recovery for either arm. This is a pilot observation, not a calibrated rejection threshold or experimental conclusion.

Documentation organization milestone — 2026-09-28: reports, results, work, tools, and coordination now expose a numbered visual workflow stream. Reports use `NN_SS_description`, results use matching numbered directories, and each stream has a README index. Existing scientific content and result files were renamed or moved without changing their contents; executable tool paths were updated, including the runtime-support project-root calculation. New durable artifacts must follow the numbered naming contract recorded in `AGENTS.md` and `doc/project-1-computational-first-process.md`.

AlphaFold3 validation documentation update — 2026-09-28: the AF3 pilot report
now explicitly records its aim, model lineage, and limits. The RF2 control-gate
pool contained 42 Arm A and 30 Arm B models (40 and 29 after task-level
deduplication), but AF3 used only one representative input per arm: RF2 task
265 for Arm A and task 131 for Arm B. Each representative was evaluated with
two seeds and two diffusion samples, producing four AF3 complexes per arm and
eight total. The pilot tested antibody folding, heavy/light pairing,
repeatability, and antibody–B7-H3 interface confidence; it was not an
exhaustive shortlist validation and did not test Fc function, internalization,
affinity, cellular specificity, or same-molecule biparatopic binding. AF3
supported coherent H–L antibody units but did not provide confident
antibody–B7-H3 interface recovery for either representative. See
`reports/06_01_alphafold3_validation_results.md` and
`results/06_01_af3_validation_pilot/`.

The user replaced the representative AF3 pilot decision gate with a broader
shortlist campaign on 2026-09-28. The campaign will evaluate all 69
task-deduplicated RF2 shortlist inputs: 40 Arm A and 29 Arm B. Each input will
use seeds 101 and 202 with two diffusion samples, producing 276 predicted
complexes in total. The tracked worker is
`tools/06_af3_validation/alphafold3_shortlist_job.sh`; its specification and
reporting plan are in `reports/06_02_alphafold3_shortlist_campaign.md`.
The pilot outputs remain preserved for runtime provenance, but promotion
decisions will use the 69-model campaign. No whole-IgG assembly or downstream
biological claim is authorized by this campaign alone.

## Next steps after AF3 — three-category Fab and biparatopic modeling

User direction on 2026-09-29: do not perform an additional AF3-only reduction
because the shortlist is already bounded. Evaluate three categories and compare
them directly before final Fc-containing antibody assembly. The current pools
are 40 Arm A and 29 Arm B candidates.

### Category A — Arm A-only Fabs

Model all 40 Arm A heavy/light pairs as isolated Fab A–B7-H3 complexes. Record
folding, cognate heavy/light pairing, interface confidence, intended canonical
epitope contacts, pose reproducibility, clashes, and sequence/developability
liabilities.

### Category B — Arm B-only Fabs

Model all 29 Arm B heavy/light pairs as isolated Fab B–B7-H3 complexes using the
same fields. Keep results separate from Category A because the target epitopes
and structural contexts differ.

### Category AB — dual-Fab biparatopic constructs

Combine every Arm A candidate with every Arm B candidate while preserving
cognate heavy/light pairing within each arm. This creates **40 × 29 = 1,160**
Fab-pair combinations. Place both Fabs on one native human 4Ig B7-H3 model and
evaluate simultaneous engagement, epitope spacing, Fab reach, Fab–Fab
interference, membrane accessibility, and glycan compatibility.

### Cross-category comparison and whole-antibody continuation

Compare A-only, B-only, and AB models with common traceable metrics. A Fab that
works alone may become incompatible after the second Fab is added, so AB models
have a distinct same-antigen cis-binding gate. Record every geometry-based
rejection while preserving structural and sequence diversity.

After compatible AB pairs are identified:

1. add the provisional human IgG1-like Fc-containing 1A+1B architecture;
2. model multiple Fab, hinge, and Fc conformations;
3. check chain connectivity, pairing, clashes, bond geometry, simultaneous
   epitope access, Fc orientation, membrane clearance, glycan clashes, and
   computational aggregation/self-association risk; and
4. create a diverse complete-antibody candidate set for later developability
   analysis and experimental testing.

No Category A, B, or AB modeling job has been submitted yet. The next
execution milestone is the three-category Fab campaign, with inputs, counts,
lineage, rejection reasons, and comparison tables recorded in numbered
`work/`, `results/`, and `reports/` artifacts.

The full AF3 shortlist campaign was submitted as Slurm array job `21999799`
from the tracked worker on 2026-09-28. Array indices 0–39 map to the 40 Arm A
shortlist rows and indices 40–68 map to the 29 Arm B rows; concurrency is
limited to 10 H100 tasks. Each task uses two seeds, two diffusion samples, and
three recycles. The initial submission-state note below is historical; the
completion update records the final scheduler result.

Historical campaign update — 2026-09-28: array job `21999799` initially had
ten tasks running while the remaining tasks were pending under the array
concurrency limit. This was superseded by the completion update above.

Campaign completion update — 2026-09-29: Slurm array `21999799` completed with
exit `0:0` for all 69 tasks. The run produced 276 seed/sample complexes (160
Arm A and 116 Arm B) plus one aggregate model per input. No task failed and no
AF3 summary reported a clash flag. Derived summaries were generated with the
tracked AF3 analysis script and committed under
`results/06_02_af3_validation_shortlist/`. Preliminary aggregate observations
are 0.864/0.868 mean H–L ipTM for Arms A/B, 0.152/0.138 mean H–T ipTM, and
0.146/0.132 mean L–T ipTM. At least one selected-epitope contact occurred in
27/40 Arm A inputs and 29/29 Arm B inputs; at least two occurred in 21/40 and
28/29, respectively. These are geometric computational observations, not
binding or biological validation. The next gate is contact/pose audit followed
by Fab-pair and same-antigen geometry analysis.

Historical campaign update — 2026-09-29: fourteen shortlist inputs had
completed while ten tasks were running. This intermediate state was superseded
by the final completion update and the committed derived summaries in
`results/06_02_af3_validation_shortlist/`.

Three-category Fab generation started on 2026-09-29 using the shared human 4Ig
extracellular target (canonical residues 29–466) and the tracked worker in
`tools/07_fab_categories/`. Arm A-only generation was submitted as array job
`22030417` (40 tasks, concurrency 10) and Arm B-only generation as array job
`22030418` (29 tasks, concurrency 10). Both were accepted by Slurm and are
pending scheduler priority.

The full 1,160-task dual-Fab array was initially rejected before execution with
Slurm error `AssocMaxSubmitJobLimit`. No dual-Fab task was lost or run under a
different configuration. A bounded first dual-Fab chunk (indices 0–299,
concurrency 10) was accepted as array job `22030421` and is pending. The
remaining dual-Fab indices 300–1159 will be submitted in further bounded
chunks as scheduler accounting capacity allows. This is an infrastructure
submission limit, not a scientific result.

Additional dual-Fab chunks were accepted as array job `22030424` (indices
300–599) and array job `22030425` (indices 600–899), both with concurrency 10.
The currently queued dual-Fab coverage is therefore indices 0–899; indices
900–1159 remain unsubmitted until accounting capacity is available. All
submitted arrays are pending or running under the tracked worker, and no
category result is inferred yet.

Three-category generation progress — 2026-09-29: Arm A-only job `22030417`
has produced 10 completed input outputs so far; Arm B-only job `22030418` has
produced 8. Dual-Fab chunk `22030421` has started its first task but has no
completed output at this check. Chunks `22030424` and `22030425` remain pending
priority. No task failure is recorded in the checked accounting rows. The
remaining dual-Fab indices 900–1159 still cannot be queued without exceeding
the account submission limit and will be submitted after capacity frees.

Three-category progress refresh — 2026-09-29: Arm A-only has 10 completed
outputs with tasks 10–19 running and the remainder queued. Arm B-only has 10
completed outputs with tasks 10–14 running. Dual-Fab chunk `22030421` has
completed its first task successfully (exit `0:0`); the chunk currently has one
completed output and the remaining indices queued. No failures are present in
the checked completed accounting rows. Chunks `22030424` and `22030425` remain
pending priority, and dual-Fab indices 900–1159 remain unsubmitted because the
account limit is still active.

Three-category progress refresh — 2026-09-29: the scratch output count is now
29 completed Arm A-only inputs, 20 completed Arm B-only inputs, and 5 completed
dual-Fab inputs from chunk `22030421`. The remaining queued tasks are pending
with scheduler reason `ReqNodeNotAvail (UnavailableNodes)`, an infrastructure
availability condition. No failure state is shown in the active queue. The
three-category result gate remains open until all currently submitted tasks
finish and dual-Fab indices 900–1159 can be submitted.

Three-category progress refresh — 2026-09-30: Arm A-only generation is complete
at 40/40 inputs and Arm B-only generation is complete at 29/29. Dual-Fab
generation has produced 56 completed inputs so far. The remaining submitted
dual-Fab tasks are pending because nodes are unavailable or the array task
limit is active; no failed, cancelled, or timed-out task is shown in the
checked accounting rows. Dual-Fab indices 900–1159 remain unsubmitted until
queued-task capacity is released.

Latest scheduler check — 2026-09-30: Arm A-only and Arm B-only remain complete
at 40/40 and 29/29. Dual-Fab output count remains 56; task 29 of chunk
`22030421` is currently running, while the rest of the submitted chunks remain
pending for unavailable nodes. No failure state is recorded.

Latest scheduler check — 2026-09-30: dual-Fab output count increased to 57;
task 30 of chunk `22030421` is running. Chunks `22030421` indices 31–299 and
`22030424`/`22030425` remain pending with `ReqNodeNotAvail`. Arm A-only and
Arm B-only remain complete at 40/40 and 29/29. The Slurm accounting database
was temporarily unavailable during this check, so failure status is based on
the active queue and output files; no failure is visible there.

Latest scheduler check — 2026-09-30: dual-Fab output count increased to 59;
task 32 of chunk `22030421` is running. The remaining submitted tasks are
pending with `ReqNodeNotAvail`. Slurm accounting is responding again and shows
completed child tasks with exit `0:0`; no failure is visible. Single-Fab
categories remain complete at 40/40 and 29/29.

Latest three-category scheduler/output refresh — 2026-10-01: Arm A-only remains
complete at 40/40 and Arm B-only remains complete at 29/29. The dual-Fab output
count has increased to 70 completed A+B combinations. Slurm chunks `22030421`,
`22030424`, and `22030425` remain queued with `ReqNodeNotAvail`; no failed task
is visible in the current queue. The remaining dual-Fab combinations are not
scientifically interpreted until the submitted chunks finish and the unsubmitted
900–1159 range can be queued.

Latest three-category scheduler/output refresh — 2026-10-02: Arm A-only remains
complete at 40/40 and Arm B-only remains complete at 29/29. Dual-Fab output
count is now 72/1,160 combinations. Slurm task `22030421_45` is running on
`rg21703`; remaining submitted chunks are queued with unavailable-node reasons.
No failed task is visible in the current queue.

Latest three-category scheduler/output refresh — 2026-10-04: Arm A-only remains
complete at 40/40 and Arm B-only remains complete at 29/29. Dual-Fab output
count is now 105/1,160 combinations. Slurm task `22030421_75` is running on
`rg32403`; the remaining submitted tasks are queued with `ReqNodeNotAvail`.
No failed task is visible in the current queue. The dual-Fab structures remain
computational AF3 predictions pending campaign completion and comparison.


## Dual-Fab audit and remaining submission — 2026-10-18 UTC

The artifact audit confirms 164/1,160 combinations have all four sample models
and confidence files (656 samples); no existing output was incomplete. This
is execution completeness, not scientific acceptance. The 736 existing pending
tasks were preserved. Slurm accepted the final 260 indices (900–1159) as array
23455046, concurrency 10, initially PENDING (Priority). All 1,160 combinations
are now accounted for: 164 artifact-complete and 996 queued.

Resources and AF3 scientific settings remain unchanged. Completed tasks took
43.5–195.38 minutes; peak batch host RSS was 7.46–11.05 GiB, without GPU-memory
measurements. Existing tasks report unavailable-node reasons; the newly submitted
array awaits priority. See `07_03_dual_fab_resumption.md` and the durable audit
and accounting tables in `results/07_03_fab_AB_pairs/`. Next: monitor completion,
repeat artifact checks, and perform scientific structural/interface QC.


## Top-five structure export — 2026-10-18

Exported five distinct sequence inputs per category (A-only, B-only, AB pairs),
ranked by each input's best native AF3 ranking score. Fifteen winning-sample
CIFs plus confidence, ranking, and lineage records are now in tracked
`07_04_top_five_20261018/` directories under the three category result streams.
The snapshot considers 40 A, 29 B, and 164 AB completed inputs; AB rankings
remain provisional. Coordinate chain IDs and exact source copies were checked.
No scientific interface acceptance or new compute is claimed. Details:
`07_04_top_five_structure_export.md`. Next: interface/epitope and pair QC.


## CIF-only model collection — 2026-10-18

Copied the same 15 previously exported top-five-per-category models into
`results/07_05_top_15_cif_models/`, containing only CIF files as requested.
Filenames identify A-only, B-only, or AB pairs and preserve rank and input ID.
All copies were verified byte-for-byte against the tracked source CIFs.
Ranking, lineage, and limitations remain in the original category export
directories and `07_04_top_five_structure_export.md`; no new selection or
scientific acceptance is implied. Next: interface/epitope and pair QC.


## Downloadable CIF archive — 2026-10-18

Created `results/07_05_top_15_cif_models.zip` from the 15 tracked CIFs in
`results/07_05_top_15_cif_models/`. Verified archive integrity, 15 entries,
and exact decompressed contents against each original. No models changed.
The archive provides a single-file GitHub download. Scientific QC remains
as recorded for the original category exports.


## Slurm refresh — 2026-10-18 04:54 UTC

Read-only queue/accounting and scratch-output check: 164 dual-Fab tasks
COMPLETED; 996 pending, none running. Existing arrays 22030421 (129–299),
22030424 (325–599), and 22030425 (610–899) report ReqNodeNotAvail with
unavailable nodes rg12903/rg13403. Array 23455046 (900–1159) reports Priority.
No failed task appears in queried array accounting. Output counts remain
40 A-only, 29 B-only, and 164 AB selected CIFs, with 160, 116, and 656 sample
CIFs respectively under `/scratch/ghaedi/mab/fab_category_outputs/`.
Commands: source config/hpc/rorqual.sh; squeue -u ghaedi; sacct -X for the four
arrays; count index_*/*/*_model.cif and seed/sample model CIFs. No jobs changed.
Next: await allocation, inspect completed outputs, then scientific interface QC.


## Conceptual B7-H3 biparatopic mechanism illustration — 2026-10-21 UTC

Created `results/pic_fig/00_01_b7h3_biparatopic_mechanisms.png` from the
user-provided `bipara_lrg.jpg` using the built-in image-generation tool.
Preserved the top tumor overview and three-column/nine-panel layout, with
refreshed styling and B7-H3 labels. HER2-specific dimerization/signaling
panels were adapted to explicitly hypothetical B7-H3 mechanisms rather
than transferred as established biology. The image labels the overall
schematic as proposed and requiring experimental validation.

Original input preserved. Prompt, sources, output and scientific limits
are recorded in `results/pic_fig/README.md` and `00_01_generation_prompt.txt`.
Generation source: `/home/ghaedi/.codex/generated_images/01a159bd-02ff-76f2-8575-8e6ea8b2ede6/exec-bdbd35b4-1414-46a8-9b97-e907127667c9.png`;
final PNG copied into the tracked workspace. Visually checked layout,
B7-H3 labels and hypothesis qualifiers; verified PNG decoding. This is
conceptual artwork, not a structural result or evidence of efficacy,
internalization, signaling blockade or Fc activity for the project antibodies.
No compute jobs submitted or changed. Next: use as a conceptual illustration
and retain hypothesis labels; scientific mechanism claims require experiments.


## Biparatopic illustration arm-color correction — 2026-10-21 UTC

At the user's request, saved the separately named
`results/pic_fig/00_02_b7h3_biparatopic_consistent_arms.png`. Purple denotes
epitope-A binding and green denotes epitope-B binding; gray denotes Fc.
The clustering and internalization cartoons illustrate intermolecular
crosslinking, while ADCC/ADCP and CDC retain Fc-mediated attachment. The
prior PNG and reference JPG are preserved. Sources, prompt iterations and
validation limits are recorded in the directory README and
`00_02_generation_prompts.txt`. Used the built-in image tool, reviewed
Fab specificity/Fc attachment visually and verified PNG decoding. No
structural analysis, protein inference or experimental claims are added.
Next: use the revised conceptual diagram with its hypothesis labels retained.


## Domain-specific Fab illustration — 2026-10-21 UTC

Completed the user's requested revision of
`results/pic_fig/00_01_b7h3_biparatopic_mechanisms.png`, saved separately as
`00_03_b7h3_domain_specific_fab_binding.png` in the same directory. After
image-generation drafts failed contact consistency checks, the user explicitly
authorized precise vector editing. The final uses the original 00_01 canvas
with native SVG overlays: green Fab contacts the distal first blue domain;
purple Fab contacts the third blue domain, counting toward the membrane.
Every intact antibody has one Fab of each specificity and a gray Fc.

Reproduce with `python3 results/pic_fig/00_03_build_domain_specific_figure.py`.
Renderer: existing rsvg-convert 2.56.1. SVG, direct builder, geometry record,
method notes and directory README are saved alongside the new 2382 × 2642 PNG.
Verified 10 intact antibody symbols, 13 four-domain antigens, requested Fab
endpoint assignments and PNG decoding; visually inspected the final figure.
Original files are preserved. Domain assignments are conceptual drawing
instructions, not new residue-level epitope decisions or evidence for binding
geometry/mechanism. No protein inference, installation, or cluster job was run.
Next: use the corrected schematic with its hypothesis qualifiers retained and
validate actual structural contacts independently.


## Original-style molecular correction — 2026-10-21 UTC

Created `results/pic_fig/00_04_b7h3_original_style_corrected_binding.png`
at the user's request to combine 00_01's visual artwork with 00_03's
Fab/domain assignments. The original tumor, effector-cell, membrane,
complement, degradation/cell-cycle artwork and panel layout form the base.
Localized molecular replacements retain paired-chain antibody styling and
correct green/domain-1, purple/domain-3 and Fc-specific attachments. Prior
images remain unchanged. This uses the user's standing vector-editing
authorization rather than another generative redraw.

Command: `python3 results/pic_fig/00_04_build_style_preserved_figure.py`.
Runtime: existing Pillow 10.0.0 and rsvg-convert 2.56.1. Durable outputs
include the 2382 × 2642 PNG, mixed raster/vector SVG, direct builder,
coordinate record and directory README. Temporary reference crop paths
and commands are recorded in that README. Checked 15 corrected antibody
pairs plus the original overview antibody, 18 four-domain mappings,
Fab endpoints, local cleanup scope, SVG XML and PNG decoding; visually
inspected the composite and attachment geometry. No new residue/epitope
decisions, biological validation, installation or protein-inference jobs
are implied. Next: use the original-style revision with its existing
hypothesis and experimental-validation qualifiers retained.


## One-slide project overview — 2026-10-21 UTC

Completed `results/pic_fig/00_05_b7h3_project_overview.png` and an editable
16:9 PPTX, vector SVG/PDF, plotted CSV, summary JSON and direct builder.
The layout follows the Alzheimer's interview slide requested by the user.
Source records show 2,364 RF2-screened model records, 69 task-deduplicated
shortlisted arms, 276 cropped-target AF3 validation predictions and 1,160
full-target A+B inputs. The 18 October recorded audit has 164 artifact-complete
pair inputs; completion is not a scientific binding pass. No final accepted
bispecific count is claimed. The two plots show H–L versus H–target ipTM and
selected-epitope contact recovery across four AF3 samples, with explicit cohort
and contact definitions in the figure-directory README.

Command: `source config/hpc/rorqual.sh` followed by
`python3 results/pic_fig/00_05_build_project_overview.py`.
Used existing stdlib/rsvg-convert; no new software, inference or cluster jobs.
Checked source/audit counts, plot values, PNG decoding, PDF fonts and editable
PowerPoint XML/relationships; visually reviewed the slide. Desktop PowerPoint
rendering was unavailable. Next: present the overview; continue dual-arm
scientific QC before complete IgG-Fc assembly and experimental validation.


## Current Fab inventory and refreshed top five — 2026-10-21 UTC

Rechecked existing AF3 files at the user's request. Complete input counts:
A-only40 (160 samples), B-only29 (116), A+B170 (680); total239 inputs/956
samples. Dual audit:170 complete,0 incomplete,990 absent. This supersedes
only the current inventory interpretation of the earlier164-input snapshot;
previous reports/exports remain historical records.

Saved `reports/07_06_current_fab_inventory.md`, a new dual-output audit and
15 winning CIFs with native summaries, ranking tables and sequence lineage in
`07_04_top_five_20261021/` under each category. Existing exporter now accepts
`--snapshot`; default location and scientific ranking are preserved. A/B
single-arm winners are unchanged; dual index133 A149/B86 enters rank3.
Checked model chains, sequence-tuple deduplication and exact CIF copying.
No inference, installation or scheduler changes. This is confidence ranking,
not binding validation or complete IgG-Fc production. Next: interface/epitope
and simultaneous cis-engagement QC. Commands and scratch locations are recorded
in the inventory report; durable outputs are in the tracked workspace.


## Top-15 structure ZIP — 2026-10-21 UTC

At the user's request, saved `results/07_07_top_15_structures_20261021.zip`:
5 A-only,5 B-only and5 A+B mmCIFs from the latest07_04 exports, organized
by group, with source selections, combined index and README. Used Python
stdlib zipfile after sourcing config/hpc/rorqual.sh. Checked archive integrity,
15 structures/five per group and identical archived/source bytes. Original
coordinates and historical archive are preserved. No inference or scientific
acceptance changes. Status: delivery complete; next scientific work remains
interface/epitope and simultaneous-engagement QC.

## Arm A contact repeatability — 2026-11-25 UTC

Reviewed 40 cropped-antigen shortlist inputs, 40 single-arm 4Ig inputs, and
280 dual-arm 4Ig inputs against the existing 4.5 Å contact definition. A217
and A283 each passed the Arm A criterion in three cropped samples but in
zero single-arm 4Ig samples. A232 and A275 each passed in two single-arm
4Ig samples. Two dual-arm samples, A275/B20 and A205/B251, passed the
contact criterion for both arms once per pair. Global ipTM was 0.19 and
0.18, respectively. Simultaneous binding remains unverified. No new
inference or jobs. See [contact review](07_08_arm_a_contact_review.md) for
the method, inputs, and limitations. Next is local interface and confidence
inspection of the two dual-contact samples.

## Arm B contact repeatability

Checked 29 existing Arm B-only 4Ig inputs with four samples each. B282 met
the two-residue criterion in three samples. B131, B114, and B50 met it in
two each. None met it in all four. No new inference or scheduler changes.
See [Arm B contact review](07_09_arm_b_contact_review.md) for the comparison
with cropped-antigen results and the confidence-ranked export.

## Four-path development plan and agent instructions

Recorded GPT-6 redesign of all 40 Arm A and 29 Arm B parents, experimental
reference eligibility, prior-job reuse for de novo design and Fab pairing,
and a baseline comparison for earlier intact-4Ig screening. Updated the
agent instructions to reflect the approved 1A + 1B IgG-like format.
Next work is the parent length and coverage audit, experimental reference
mapping, and review of prior job settings. No design, inference, or Slurm jobs
were run for this update.

## Three-path Slurm preflight — 2026-11-25 UTC

Submitted CPU array 27634890 on Rorqual. All three tasks completed with exit
code 0. The results confirm 40 A and 29 B parent input records and 300 prior
RFantibody backbone task records per arm. See the
[preflight record](../results/04_09_path_launch/README.md) for commands,
exact input paths, and output tables. No redesign or generation job was
submitted. Next gates are domain coverage and format criteria, experimental
reference mapping for redesign, and setup of the intact-4Ig comparison.

## Separate readiness jobs — 2026-11-25 UTC

Submitted reference retrieval (27635091), parent coverage (27635092), and
Path C input preparation (27635093) as separate Slurm jobs. Coverage checks
found 138 exact AF3-input-to-RF2 chain sequence matches. Both historical crops
matched the corresponding intact 4Ig sequence. Compute-node network errors
affected source retrieval. The browser-verified starting evidence and local
9LY6 overlap calculation are in the [job record](../results/04_10_parallel_readiness/README.md).
The 20G5 complex did not directly contact any of the eight designated Arm B
residues at 4.5 Å. Numbered coverage, broader evidence review, and the intact
4Ig comparison remain pending. No redesign or generation was run.

## Slurm follow-up on framework ends and intact 4Ig — 2026-11-25 UTC

Four separate CPU jobs (27635634–27635637) completed with exit 0. All 138
parent chains retain matching framework terminal eight-residue segments.
The 20G5 comparison reproduced the raw 9LY6 distances and flagged the
9LY5 canonical mapping for review. In a 40-backbone historical replay,
37 designs had a heavy-atom distance below 2 Å to antigen outside their
design crop. See the [follow-up record](../results/04_11_followup/README.md)
for per-arm results, exact commands, and next checks. Four existing Fab
arrays remain pending on an unavailable node. No redesign or new
generation was run.

## Expanded-context design pilot — 2026-11-25 UTC

Four CPU jobs (27635695–27635698) completed. The durable record includes
69 parent sequence alignments, a corrected 9LY5 Arm B patch comparison and
the identities of residues responsible for the historical crop-replay
clashes. Q228 is within 3.001 Å of 20G5 in 9LY5. Submitted separate
RFantibody GPU diagnostics with expanded crops for Arm A (27635726) and
Arm B (27635727). See the [job record](../results/04_12_design_inputs/README.md)
for job states, commands and scratch paths. Next is pilot output inspection
and internal format review for GPT-6 redesign.

## Expanded-context GPU jobs completed

Jobs 27635726 (A) and 27635727 (B) completed with exit code 0 in 15m33s
each. Verified four nonempty backbone PDBs and four associated TRB files
per arm in the recorded scratch destinations. See the
[completion record](../results/04_12_design_inputs/04_12_gpu_completion.txt).
Scientific QC and comparison with the historical baseline remain pending.

## Expanded B7-H3 antibody references for Paths A and B — 2026-11-25 UTC

Saved the [named antibody reference inventory](02_03_b7h3_antibody_reference_inventory.md)
with eight Arm A and seven Arm B evidence-panel entries, additional
experimental clones, clinical asset aliases, and market-status source links.
The Arm B panel contains one partial direct reference (20G5); the broader
intended patch remains unresolved. No redesign or compute was run.

## Full-length humanized reference screen

Recorded the 15-entry screen and rationale in [02_04](02_04_b7h3_full_length_humanized_reference_screen.md). Exact chain verification and parent numbering remain open.

## GPT-6 Slurm access preflight

CPU probes 27671411 and 27671419 failed to establish compute-node GPT-6
access. The API HTTPS check timed out and the headless GPT-6 smoke test
ended without a verified model response. See the
[preflight record](../results/02_04_gpt6_preflight/README.md).
No redesign arrays were submitted or parent data transferred.

## GPT-6 redesign submissions

Cancelled superseded Fab arrays 22030421, 22030424, 22030425, and 23455046.
Submitted GPT-6 redesign jobs 27672795 (Arm A, 40 parents) and 27672796
(Arm B, 29 parents). See the [submission record](../results/04_13_gpt6_redesign/README.md)
for commands and output locations. Results are pending at submission.

GPT-6 redesign jobs 27672795 and 27672796 both failed on the first parent
request after 90 seconds. No verified redesigns were produced. Queue empty
at status check. See the [completion status](../results/04_13_gpt6_redesign/README.md#completion-status).

Network diagnostic 27673607 isolated the Slurm failure to TCP port 443
timeouts. Login-node probes confirmed a second issue: the account rejects
the literal gpt-6 model ID and accepts gpt-6.2-sol. No redesign was run
during troubleshooting.

## Direct GPT-6.2 Sol pilot

Launched A265 and B131 without Slurm. See the [run record](../results/04_14_direct_redesign/README.md).

Both direct pilot calls returned review_required with unchanged parent chains. Recorded the exact inputs and model responses. No new designs and no cohort launch.

## Parent-specific GPT-6.2 Sol pilot

Ran A265, B131, A275 and B282 without Slurm using parent-specific design
loop boundaries and four 4Ig AF3 samples per parent. All four returned
review_required with unchanged VH/VL. The [run record](../results/04_15_parent_evidence_redesign/README.md)
contains exact inputs, prompts, model thread IDs and outputs.

## Loop hypothesis pilot — 2026-11-26 UTC

GPT-6.2 Sol proposed A275 VH S104T and B282 VH S31T in a direct run.
Verified one design-loop substitution per candidate and submitted AF3
validation jobs 27674443 and 27674444. See the
[run record](../results/04_16_loop_hypotheses/README.md) for exact prompts,
variant inputs, submission details and output paths.

## Path C expanded-context geometry review — 2026-11-26 14:25 UTC

Reviewed all eight existing backbones from jobs 27635726 and 27635727 on
intact 4Ig. None had a sub-2 Å pair outside its design crop, compared with
seven of eight historical comparators. A0 contacts all four anchors and
has one close protein pair. B2 contacts seven of eight anchors and has
zero close protein pairs, with N215 glycan proximity requiring review.
The [geometry record](../results/04_12_design_inputs/README.md#intact-4ig-geometry-review--2026-11-26-utc)
documents per-model results and the membrane and glycan proxy limits.
No new compute jobs were submitted.

## Path C close-contact follow-up — 2026-11-26 14:31 UTC

Identified the A0 overlap as heavy-chain residue 101 carbonyl O against
B7-H3 Ser125 OG at 1.680 Å. B2 clashes with all first-sugar placements
tested at N215, including both AFDB-based N189 transfers with no clash
against neighboring antigen. A0 remains pending local contact review.
B2 is held at the geometry gate pending native glycan evidence.
See the [contact results](../results/04_12_design_inputs/04_12_contact_followup.tsv).
No Slurm job was submitted.

## Path C Ser125 and alternate Arm B screen — 2026-11-26 14:40 UTC

An A0 Ser125 χ1 of −60° clears the local overlap in the rigid scan while
retaining all four anchor contacts. A0 can be considered once shared
Fab format criteria are ready. B0 and B1 each clash with all eight N215
first-sugar placements, matching the earlier B2 result. Arm B models B0,
B1, and B2 remain on hold at the geometry gate. Native N215 glycan
occupancy and flexibility remain unresolved.
See the [geometry follow-up](../results/04_12_design_inputs/README.md#ser125-rotation-scan-and-alternate-arm-b-poses).
No Slurm jobs or sequence design were started.

## Path C Arm A format and approach review — 2026-11-26 14:56 UTC

All four expanded Arm A backbones and all 40 historical Arm A RF2 parents
retain the fixed HLT VH/VL blocks, have Cα coverage of recorded residues,
and fit the prior design-loop lengths. A0 remains the benchmark. A1 is a
distinct approach (63.7° from A0) and requires full-Fab and membrane review.
See the [format and approach record](../results/04_12_design_inputs/README.md#arm-a-format-and-approach-review).
No new Slurm jobs or designs were started.

## Path C Arm A Fab geometry and pilot plan — 2026-11-26 UTC

On intact 4Ig, A1 has one sub-2 Å pair, H102 carbonyl O against canonical
Arg127 carbonyl O at 1.707 Å. Rigid 20G5 constant-domain placements cross
the membrane proxy for A1 by 33.60–34.09 Å and for A0 by 10.29–10.68 Å.
Keep A0 as the benchmark and hold both poses at the geometry gate.
The [geometry record and pilot plan](../results/04_17_arm_a_geometry/README.md)
specify 12 backbones across three loop configurations and distinct seeds,
plus common advancement checks. No new Slurm jobs or sequence designs
were started.

## Path C Arm A seeded backbone pilot submission — 2026-11-26 UTC

Submitted one backbone per audited loop configuration at seeds 101, 201,
and 301. Slurm jobs 27715194–27715196 reached GPU inference. The
[submission and QC record](../results/04_18_arm_a_backbone_pilot/README.md)
lists inputs, commands and scratch outputs. The remaining nine seeds
depend on initial full-Fab geometry, and sequence design remains gated.

## Path C Arm B archive screen — 2026-11-26 UTC

Screened all 300 historical and four expanded Arm B poses on intact
human 4Ig B7-H3 with the eight existing N215 first-sugar placements.
Historical tasks 31 and 152 cleared all eight placements with no
sub-2 Å protein pairs and contacted six and four anchors, respectively.
Prioritize task 31 for full-Fab, membrane, and full-glycan review.
Expanded B3 has seven protein overlaps and joins B0–B2 on hold.
The [screen record](../results/04_12_design_inputs/README.md#arm-b-archive-screen)
links the per-pose results and reproduction command. No new Slurm job
was submitted.

## Path C Arm A seeded backbone pilot decision — 2026-11-26 UTC

Jobs 27715194–27715196 completed successfully. Seeds 201 and 301 had
zero sub-2 Å Fv–target atom pairs. Seed 201 retained all four anchors,
and seed 301 had the best membrane clearance at −5.39 Å in the best
rigid Fab placement. All three crossed the membrane proxy. Hold the
remaining nine seeds and sequence design. The
[review and outputs](../results/04_18_arm_a_backbone_pilot/README.md)
record the results and a geometry-first revision for the next pilot.

## Path C Arm A plan recorded — 2026-11-26 UTC

Linked the A0/A1 review and the three completed seeds to the
[geometry-first plan and hold](../results/04_18_arm_a_backbone_pilot/README.md#current-plan-and-authorization).
The remaining nine seeds, revised sampling, and sequence design await
the user's instruction to run. This update records the plan only.

## Path C Arm A membrane clearance criterion — 2026-11-26 UTC

Recorded positive worst-case clearance across the tested Fab placements
and membrane orientations as the provisional screen, with no validated
minimum positive margin. The [next-run record](../results/04_18_arm_a_backbone_pilot/README.md#provisional-membrane-clearance-criterion)
uses seed 301 for the placement screen and seed 201 as the interface
benchmark. No compute was submitted.

## Path C Arm B full-Fab clearance — 2026-11-26 UTC

Historical tasks 31 and 152 cleared the antigen and membrane proxy
in all four rigid Fab placements. Both clashed with the second sugar
of each of the two antigen-compatible N215 core transfers, on the
Fab light chain. Hold both poses at the geometry gate and defer
pairing and sequence optimization. The [geometry record](../results/04_19_arm_b_geometry/README.md)
links the per-placement results and describes the native glycan
uncertainties. No Slurm job was submitted.

## Path C Arm A solvent-facing placement screen — 2026-11-26 UTC

Screened 9,261 seed 301 placements against intact 4Ig with seed 201 as the
interface control. Sixty retained all four anchors, cleared the short-distance
protein and glycan proxies, and cleared the nominal membrane plane. All 60
failed the 10° tilt check. The best tilted clearance among four-anchor,
clash-screened poses was −10.99 Å. The
[screen record](../results/04_20_arm_a_pose_screen/README.md) holds the
pose-conditioned pilot, nine unused seeds, and sequence design. No new
Slurm job was submitted.

## Path C Arm B glycan-aware approach screen — 2026-11-26 UTC

All 12 archival protein-clash-free backbones overlapped both
antigen-compatible N215 glycan cores at their original placements.
A local rigid screen of tasks 31, 152 and 248 found 19 placements
(two historical backbone lineages) passing contact, protein, glycan-core
and membrane checks. Lead with task 248 at rotation (20°, 0°, 0°) and
translation (+2, 0, 0 Å), with task 152 as backup. The
[screen record](../results/04_21_arm_b_core_screen/README.md)
contains the transforms, results and remaining validation gates.
No Slurm job was submitted.

## Path C Arm A conditioned pilot submission — 2026-11-26 UTC

Selected three distinct nominally clear placements from the seed 301
grid and submitted fixed-dock loop-backbone jobs 27718318–27718320.
Each requests two independent seeds. The 10° tilt check is a risk flag
for this pilot. The [run record](../results/04_22_arm_a_conditioned/README.md)
lists inputs, seeds, commands, and scratch paths. Sequence design remains
on hold pending geometry review and the shared format gate.

The HLT parser verified the design-loop and target anchor mapping on
all three inputs. GPU jobs are queued and CPU QC job 27718507 is
scheduled after all three GPU jobs complete successfully. No conditioned
backbones or sequence designs were available at this check.

## Path C Arm B glycosylated bound-pose pilot — 2026-11-26 UTC

The four archived intact-4Ig task 152 AF3 Fv models retained zero or one
intended anchors and had Fab–target pair ipTM 0.09–0.12. Submitted AF3
array 27718731 for task 248 and task 152 full Fabs on intact 4Ig with
a linked N215 glycan core. Both inputs passed AF3 structure construction.
The array is queued for GPU priority, with a tentative November 27 start.
CPU QC job 27718920 will run after both array tasks succeed. The
[bound-pose pilot record](../results/04_23_arm_b_bound_pose/README.md)
contains inputs, job paths, and the post-run geometry checks.

## Path C Arm A conditioned pilot partial results — 2026-11-26 UTC

Jobs 27718318 and 27718320 produced four backbones. Job 27718319
timed out without outputs and QC 27718507 was cancelled. The four
finished backbones pass the short-distance protein and glycan screens,
three clear the nominal membrane, and none retains all four anchors.
Resubmitted placement 2 as 27722542 with a 25-minute limit, with
replacement QC 27722544 dependent on success. The
[partial review](../results/04_22_arm_a_conditioned/README.md#partial-results-and-retry)
records the findings and retry. Sequence design remains on hold.

## Path C Arm A conditioned pilot complete — 2026-11-26 UTC

Retry 27722542 and QC 27722544 completed. All six backbones cleared
the short-distance clash screens. Seeds 421 and 422 retain all four
anchors with +0.93 and +0.45 Å nominal membrane clearance and represent
one approach. Seed 412 offers a distinct three-anchor approach with
+10.92 Å clearance. The [complete review](../results/04_22_arm_a_conditioned/README.md#six-backbone-results)
records the tradeoffs and archived structures. No sequence design started.

## Path C Arm A targeted H3 refinement — 2026-11-27 UTC

Mapped residue 126 to H3 in both backbones. The nearest pair is 3.197 Å
for 421 and 5.508 Å for 412. Submitted two H3-only refinements of 412
(seeds 441 and 442) under GPU job 27785227, with geometry QC 27785246
dependent on success. The [run record](../results/04_24_arm_a_h3_refinement/README.md)
contains the loop table, input, and comparison criteria. Sequence
design remains on hold.

## Path A benchmark follow-up — 2026-11-27 UTC

Audited 40 Arm A parent baselines on intact 4Ig and verified the ch8H9
2Ig-Fc mutagenesis evidence and its mapping to the two canonical 4Ig IRDF
motifs. A217 and A283 show dispersed, low-confidence poses on intact 4Ig
and stay in diagnostic review. GPT-6.2 Sol proposed A232 VL T26S. Submitted
matched A232 AF3 comparison **27785535**, pending at the first check.
A275 job **27674443** remained in the data pipeline at the check.
Next inspect the matched variant predictions before expanding the redesign
review. See the [Path A benchmark record](../results/04_25_path_a_benchmark/README.md).
Prepared the matched AF3 comparison worker and verified it against the four
A232 parent samples. Variant comparison awaits complete prediction outputs.

## Path C Arm A targeted H3 refinement complete — 2026-11-27 UTC

GPU job 27785227 and QC 27785246 completed. Seeds 441 and 442 retain
three anchors and approximately +10.8 Å nominal Fab clearance, miss
I126, and introduce an Arg127 carbonyl overlap. Keep 412 and 421 as
comparators and hold both refinements. The
[completed run record](../results/04_24_arm_a_h3_refinement/README.md#completion-and-disposition)
contains both structures and QC tables. Sequence design remains on hold.

## Path A A275 retry — 2026-11-27 UTC

A275 AF3 job 27674443 timed out in database searches without models.
Resubmitted the same input as job **27790007** with an eight-hour limit.
Slurm reported it pending at submission. The A232 comparison remains under
job 27785535. See the [A275 retry record](../results/04_16_loop_hypotheses/README.md#a275-retry--2026-11-27-utc).

## Path C de novo Arm A matched sequence pilot — 2026-11-27 UTC

ProteinMPNN sampled four pairs each for backbones 412 and 421. The 412
results were verified after CPU job 27788267 was stopped during the
slow 421 invocation. Single-thread retry 27790209 completed all four
421 designs. All eight pairs are distinct and retain the fixed HLT
frameworks and loop lengths. Submitted full-Fab AF3 jobs 27789933
and 27790229 for sample 0 of each backbone, with dependent geometry
QC 27790230. The [pilot record](../results/04_26_arm_a_sequence_pilot/README.md)
contains sequences, provisional Fab format, and run details. AF3 results
are pending.

## Path C de novo Arm A parallel expansion — 2026-11-27 UTC

Submitted 27798098 for matched ProteinMPNN expansion on 412 and 421
(24 samples per backbone) and 27798099 for 12 fresh RFantibody backbones
(seeds 501–512). No wall time was requested. Slurm assigned both a
one-hour default. The [run record](../results/04_27_arm_a_parallel_expansion/README.md)
lists the separate inputs, output paths, and review criteria. The
earlier full-Fab AF3 jobs remain queued.

## Path C Arm A lead sequence expansion complete — 2026-11-27 UTC

ProteinMPNN job 27798098 completed. The [sequence audit](../results/04_27_arm_a_parallel_expansion/README.md#lead-sequence-expansion-results)
verified 48 distinct VH/VL pairs across 412 and 421, including 40 new
pairs and all eight prior pairs. All preserve the fixed frameworks and
loop lengths. Full-Fab validation of the two original representatives
remains a separate stage.

## Path C de novo Arm A breadth expansion — 2026-11-27 UTC

Submitted job 27799113 for 100 ProteinMPNN samples each on 412 and 421.
Submitted GPU array 27799114 for 488 more fresh backbones, seeds 513–1000,
to reach 500 with the original 12 from 27798099. The 122 array tasks
request four designs each with up to 20 tasks running concurrently.
Slurm applied its one-hour default to both submissions. The
[run record](../results/04_28_arm_a_breadth_expansion/README.md)
records commands, seed mapping, and output locations.

Removed the 20-task throttle from GPU array 27799114 at the user's
request. Slurm verified the same 122 tasks with scheduler-managed
concurrency. The seed mapping and resource request per task are unchanged.

## Slurm snapshot — 2026-11-27 06:00 UTC

- Arm A lead sequence job 27799113 (100 samples each for 412 and 421)
  was running. No sequence PDBs had been written at the snapshot.
  Completed job 27798098 previously yielded 48 distinct pairs.
- Arm A fresh job 27798099 was running with six of 12 nonempty
  backbone PDBs. Array 27799114 had seven running and 115 pending
  tasks, with no backbone PDBs written at the snapshot.
- Arm A full-Fab AF3 jobs 27789933 and 27790229, Arm B bound-pose
  array 27718731, and Path A jobs 27785535 (A232) and 27790007
  (A275 retry) were pending GPU priority.
- QC jobs 27790230 (Arm A full-Fab) and 27718920 (Arm B bound-pose)
  were waiting on their prediction dependencies.

Counts for running jobs are preliminary file counts. The
[Arm A breadth run record](../results/04_28_arm_a_breadth_expansion/README.md)
identifies the scratch outputs and seed provenance.

## Four-path status — 2026-11-27 06:01 UTC

- **Path A — Arm A parent redesign.** Audited all 40 parent baselines
  on intact 4Ig. A232 T26S (job 27785535) and the A275 S104T retry
  (27790007) are pending GPU priority. The original A275 prediction
  timed out without models. The redesign cohort remains open pending
  matched parent–variant comparisons.
  [Benchmark and analysis plan](../results/04_25_path_a_benchmark/README.md)
- **Path B — Arm B parent redesign.** The B282 S31T prediction
  (27674444) timed out at four hours without model CIFs. The matched
  comparison and the full 29-parent redesign review remain open.
  No B282 retry is queued.
  [B282 run record](../results/04_16_loop_hypotheses/README.md#b282-validation-status--2026-11-27-utc)
- **Path C — De novo Arm A.** Completed and audited 48 distinct VH/VL
  pairs from 412 and 421. Job 27799113 is running toward 100 samples
  per backbone, with no PDBs at this check. Fresh job 27798099 had
  written seven of 12 PDBs. Array 27799114 had seven running and
  115 pending tasks, with no output PDBs at this check. The two
  full-Fab AF3 predictions (27789933 and 27790229) are queued.
  QC 27790230 depends on both predictions.
  [Arm A breadth expansion](../results/04_28_arm_a_breadth_expansion/README.md)
- **Path C — De novo Arm B.** Historical backbones 248 and 152 were
  selected for a glycosylated full-Fab prediction pilot after geometry
  screening. AF3 array 27718731 is pending GPU priority. QC 27718920
  waits for both tasks and will check the designed contacts, approach,
  N215 glycan geometry and membrane clearance.
  [Arm B bound-pose pilot](../results/04_23_arm_b_bound_pose/README.md)
- **Path D — Dual-Fab pairing.** A275/B20 and A205/B251 remain the
  archived comparators. Each reached both intended patches in one of
  four prediction samples, with global ipTM of 0.19 and 0.18. The
  same-antigen cis-binding gate remains open. No Path D job is queued.
  [Dual-contact review](07_08_arm_a_contact_review.md)

This snapshot records scheduler state and preliminary file counts for
running jobs. No compute was submitted for this update.

## Paths A–C generation and validation audit — 2026-12-03 UTC

- Path A. Jobs 27785535 and 27790007 completed with four prediction
  samples each for A232 T26S and A275 S104T. Matched parent comparison
  remains pending. The prior intact-4Ig baseline audit covered 40 parents.
- Path B. B282 S31T job 27674444 timed out before writing a model.
  No retry was queued at the check. The 29-parent redesign remains open.
- Path C, Arm A. Verified 500 fresh backbone PDB/TRB pairs and 200
  distinct VH/VL pairs on 412 and 421. The full-Fab jobs and postprocessing
  completed, with zero of eight samples retaining the intended contacts.
  Screen the fresh backbone cohort against intact 4Ig next. See the
  [inventories and pilot findings](../results/04_28_arm_a_breadth_expansion/README.md).
- Path C, Arm B. The glycosylated full-Fab jobs and QC for 248 and 152
  completed, with zero of eight samples passing the
  [geometry screen](../results/04_23_arm_b_bound_pose/04_23_per_sample.tsv).

## Path C Arm A backbone screen — 2026-12-03 UTC

Submitted CPU job **28455270** to screen the 500 fresh Arm A backbones against
intact 4Ig. See the [submission and output record](../results/04_28_arm_a_breadth_expansion/README.md).

Job 28455270 completed successfully and all 500 seeds were scored.
No backbone met all four anchor contacts, protein and glycan checks
and positive nominal Fab clearance together. Seed 583 retained three
anchors and positive nominal clearance, with adverse 10° tilt
sensitivity. No new sequence design or AF3 job was submitted.

## Path C Arm A full-Fab sequence cohort — 2026-12-03 UTC

Submitted AlphaFold 3 array **28455812** for 198 new candidates and queued
CPU geometry screen **28455813** after it. Two exact sample-0 candidates
reuse the completed pilot predictions, for 200 candidates and 800
samples in the full screen. See the [cohort record](../results/04_29_arm_a_af3_cohort/README.md).

## Path C Arm A breadth ProteinMPNN — 2026-12-03 UTC

Submitted Slurm pilot **28457486**, generation array **28457487**, and
sequence screen **28457488** for four designs each on seeds 501–1000.
The screen records coverage, liabilities, and parent geometry. Review
the shortlist before launching AlphaFold 3. See the
[run record](../results/05_04_arm_a_breadth_mpnn/README.md).

## Path C Arm B fresh breadth cohort — 2026-12-03 UTC

Submitted backbone array **28457755**, intact-4Ig fit job **28457756**,
ProteinMPNN array **28457757**, and primary screening job **28457758**. The
requested cohort is 600 fresh seeds and 2,400 design outputs. Review the
screen before assigning the AF3 shortlist. See the
[backbone record](../results/04_30_arm_b_breadth/README.md) and
[sequence record](../results/05_05_arm_b_breadth_mpnn/README.md).

## Path C checkpoint — 2026-12-03 18:37 UTC

- Arm A 500-backbone cohort. Geometry job 28455270 completed for all 500.
  ProteinMPNN pilot 28457486 completed. Array 28457487 had 43 completed
  tasks and seven timeouts. File inventory found 1,512 designs from 378
  seeds and no design PDBs for the other 122. A completed task's log
  reports a per-seed FileNotFoundError for seed 502. Primary QC 28457488
  aborted on a framework/CDR check at seed 503, design 0, and did not
  write its tables. The 1,512 are raw output counts. Investigate input
  and output CDR mapping and logged per-seed errors before retrying or
  selecting candidates. No retries were launched during this check.
- Arm A 412/421 cohort. AF3 array 28455812 had 12 tasks running and 186
  pending. No new sample CIFs were present in the campaign model
  directory. The eight previous pilot samples remain available.
  QC 28455813 is waiting for the prediction array.
- Arm B fresh cohort. Array 28457755 had 32 completed tasks and 12
  running. Scratch contained 135 distinct nonempty PDB/TRB pairs,
  including outputs from running tasks. Fit 28457756, ProteinMPNN
  28457757, and primary QC 28457758 remain queued.

## Path C Arm A primary sequence screen — 2026-12-03 UTC

Job 28463916 completed the user-directed screen of all 1,512 existing
designs. It retained 1,492 distinct framework- and CDR-length-preserving
VH/VL pairs and rejected 20 with framework changes. No retained design
has a parent passing the existing protein, glycan and nominal membrane
checks together. The 122 missing seeds remain outside the current scope.
The [run record and result tables](../results/05_04_arm_a_breadth_mpnn/README.md)
are available for deciding whether to model a diagnostic subset.

## Path C Arm A breadth AlphaFold 3 cohort — 2026-12-03 UTC

Queued AlphaFold 3 data pipeline **28464450**, GPU inference **28464451** and
coverage **28464452** for all 1,492 distinct retained pairs (5,968 expected
samples). The inference worker preserves compressed model CIFs and confidence
summaries under project storage. The earlier 200-sequence Arm A cohort and
upstream Arm B campaign remain separate. See the
[run record](../results/06_04_arm_a_breadth_af3/README.md).

## Path B Slurm redesign access checkpoint — 2026-12-03 UTC

Job **28465715** prepared inputs for all 29 Arm B parents. The
authenticated GPT-6.2 Sol model-access preflight timed out while
refreshing model metadata. The job failed before sending any
parent request, with zero new redesigns and no AlphaFold 3 jobs.
See the [run record](../results/04_31_path_b_redesign/README.md).

## Path C Slurm resource recovery — 2026-12-03 UTC

Activated controller **28466288** for the nine active or queued stages
in the Arm A 200-pair and 1,492-pair cohorts and the Arm B 600-backbone
cohort. Live dry run left all queued and running work in place.
Recovery is bounded to two retries for confirmed resource failures.
The current Path B access failure and the deferred Arm A seeds remain
outside the registry. See the [recovery record](99_01_slurm_recovery.md).

## Path A matched pilot checkpoint — 2026-12-07 UTC

Compared all four intact-4Ig AF3 samples per variant with the corresponding
parent samples. A232 VL T26S and A275 VH S104T each passed the intended-patch
contact check in one of four samples, versus two of four for each parent.
Neither pilot variant advanced. All 40 parent baselines are audited and the
redesign review remains open. See the [comparison record](../results/04_25_path_a_benchmark/README.md#matched-pilot-results--2026-12-07-utc).

## Slurm cancellation — 2026-12-07 18:24 UTC

At the user's request, cancelled recovery controller 28755516 first,
then Arm A full-Fab cohort QC 28455813 and the pending portion of AF3
array 28455812 (165 tasks). Slurm accounting confirmed the cancellations
and the user queue was empty. The array had previously completed 16
tasks and timed out on 17. Existing model files were left in place.

## 07_10 single-arm selection tables — 2026-12-14 04:27 UTC

[Arm A and B snapshot](../results/07_10_arm_selection/README.md) covers 1,754 A records including 20 rejects and 30 B records. Reviewed 356 intact-target samples for 60 A and 29 B candidates. Parent contact distributions match 07_08 and 07_09. No new jobs. The Arm B breadth sequence screen lacks a verified output. Review cross-seed pose disagreement and full-format geometry before advancing any candidate.

## 07_11 historical and new arm tables — 2026-12-14 04:33 UTC

[Design inventory](../results/07_11_design_inventory/README.md) reconciles 2,892 A and 1,191 B distinct VH/VL pairs, including rejects. The 69 parents are counted once. Additional backbone-only records cover 122 A and 600 B seeds. Verified both B breadth source tables cover 1001–1600. No jobs launched. Sequence coverage gaps and limited intact-target scoring remain open.

## 07_12 seminar plots — 2026-12-14 04:40 UTC

[Five slides](../results/07_12_seminar/README.md) compare arm coverage, matched parent contexts, confidence and pose reproducibility. Verified 40 A and 29 B matched parents, 89 scored designs and six repeated hits. No jobs submitted. Review domain motion before interpreting cross-seed RMSD.

## Seminar navigation — 2026-12-14 04:42 UTC

Linked the verified 07_11 source tables and 07_12 slides from the project homepage and results index. No data or scoring changes.

## 07_13 dual-Fv audit — 2026-12-14 05:08 UTC

[Pair and sample tables](../results/07_13_dual_fv/README.md) cover 282 modeled combinations (1,128 predictions) and 878 unmodeled combinations. Verified variable domains only, no Fc. A275/B20 and A205/B251 each recovered both patches once. Two B–target atom pairs below 2 Å affect the A205/B251 hit. No jobs submitted. Full-IgG geometry remains unresolved pending interface review.

## 07_14 Fv views — 2026-12-14 05:16 UTC

[Coordinates and cartoons](../results/07_14_fv_views/) cover A232, B282 and A205/B251. The A275/B20 dual hit has crossed H/L pairing. The A205/B251 hit pairs correctly but has two B–target overlaps. No new inference. Check cognate pairing before dual-pose interpretation.

## 07_15 paired views — 2026-12-14 05:31 UTC

[Four dual-Fv figures](../results/07_15_paired_views/) show ranks 2–5 after excluding crossed pairing in rank 1. Verified original CIF copies, intended chain contacts and five meshes per GLB. Inspected the final comparison. No inference jobs. Only A205/B251 recovered both patches once and its close contacts remain unresolved.

## 07_16 aligned comparison — 2026-12-14 05:46 UTC

[Fixed and model-specific surfaces](../results/07_16_aligned_views/) compare the four 07_15 designs. Verified the 64 chain–target scores against 07_13, rigid distance preservation, and original patch counts. A135/B272 now uses seed 101 sample 1. Residual target RMSD reaches 20.2 Å. Use each original antigen for interpreting contacts. The first rendering process stopped with exit 143 after four frames. Resumed remaining frames with RESUME=1. No inference jobs submitted. Next review antigen motion and original interfaces.

## 07_17 polished views — 2026-12-14 05:57 UTC

[Both polished PNGs](../results/07_17_polished_views/) retain the 07_16 camera and data. Verified all 16 chain assignments and inspected both figures. Original PNGs match the prior commit byte for byte. Initial unboxed DSSP trials failed, then GROMACS 2024.6 with a 200 Å box succeeded. No inference jobs. Use the new views for seminar projection.

## 07_18 screening figures — 2026-12-14 06:33 UTC

[Four seminar figures and PDF](../results/07_18_screening_figures/) cover 89 single-arm designs and the separate 1,128-sample paired study. Verified H/L contacts directly for the two dual hits and corrected their column order before export. No new jobs or advancement decisions. Next discuss the structural limitations alongside the 07_17 views.

## 07_19 X–Y screening figures — 2026-12-14 06:41 UTC

[Six scatter plots](../results/07_19_gate_plots/) show geometry, repeatability, simultaneous contacts and interface confidence. Verified denominators and the two dual hits against the tracked sample table. Original figures preserved. No new inference or threshold changes. Present with the 07_17 structural views.

## 07_20 Biparatopic design seminar — 2026-12-14 07:10 UTC

[Workflow and seven-slide seminar](../results/07_20_workflow/) trace the original pairing cohort from epitope selection through the chain audit. Verified 9LY6 separation, RF2 counts, matched parent matrices, 1,128 paired samples and two dual hits. Neither cleared the combined checks. Inspected all slides and export sizes. No new jobs or blockers. Next resolve pose uncertainty before modeling two complete Fabs.

## 07_21 Schematic workflow — 2026-12-14 07:15 UTC

[Graphical abstract and seminar](../results/07_21_schematic/) use the 07_20 antigen projection and 07_15 paired prediction. Inspected the rendered opening slide, seven-page count and six reference links. Original files preserved. No inference jobs or blockers. Paired Fab geometry remains open.

## 07_22 Epitope schematic — 2026-12-14 08:14 UTC

[Matched projections](../results/07_22_epitopes/) show the reference contacts and selected patches on AFDB Q5ZPR3 v6. Checked canonical residue identities, F129 and Q228 overlaps and 61.6 Å separation. Reviewed the rendered PDF. No new prediction jobs. Next present the paired design workflow and unresolved Fab reach.

## 07_23 Four-domain epitope cartoon — 2026-12-14 08:28 UTC

[Matched ribbon views](../results/07_23_cartoon/) label all four domains and show schematic membrane orientation. Checked 438 DSSP assignments, UniProt boundaries, centroid distance and rendered layout. Arm B extends into the linker. No active jobs or blockers for this figure. Native dual engagement remains unverified.

## 07_23 Editable cartoon — 2026-12-14 14:22 UTC

[PowerPoint slide](../results/07_23_cartoon/07_23_cartoon_editable.pptx) built from the existing layout and two original Blender renders. Matched the text to the SVG, inspected a reconstruction of the slide elements and verified the original PNG was unchanged. Desktop PowerPoint unavailable. No new modeling.

## 07_24 Epitope selection seminar — 2026-12-14 14:49 UTC

[Six-slide PowerPoint, PDF and notes](../results/07_24_epitope_rationale/) cover both arms, alternative regions and the two distance definitions. Verified three editable tables, embedded figures and distances. Inspected the PDF preview. Desktop PowerPoint unavailable. No new compute jobs. Simultaneous native engagement remains unresolved.

## 07_24 One-slide summary — 2026-12-14 14:52 UTC

[Separate one-slide PowerPoint](../results/07_24_epitope_rationale/07_24_epitope_one_slide.pptx) combines two ribbon views, arm rationale, alternatives, residue lists and distances. Checked the notes, two native tables and single slide, inspected the PDF preview and verified the six-slide original remained byte-identical. No new modeling.

## 07_24 Slide viewing alternative — 2026-12-14 15:00 UTC

[Image-only PowerPoint and inline preview](../results/07_24_epitope_rationale/) added after a display issue. Verified the original download against the tracked file and the new full-slide image against the PNG. Viewer-specific cause unknown. Original presentations retained.

## 07_24 Compatibility rebuild — 2026-12-14 15:06 UTC

[Rebuilt single slide and ZIP](../results/07_24_epitope_rationale/) use a different template and embedded RGB image from the PDF. Checked PresentationML against the ECMA-376 transitional schema, package links and the embedded picture. No desktop PowerPoint test. Original files retained.

## 07_24 Editable compatibility rebuild — 2026-12-14 15:10 UTC

[One editable slide](../results/07_24_epitope_rationale/07_24_B7H3_EDITABLE.pptx) in a new template. Verified the text against the original, checked both native tables, embedded ribbon images, package links and PresentationML schema. Desktop PowerPoint unavailable. Previous versions retained.

## 07_24 Lightweight editable slide — 2026-12-14 15:16 UTC

[Light PowerPoint](../results/07_24_epitope_rationale/07_24_B7H3_light.pptx) reduced to 123 KB with indexed ribbon PNGs and light fills. Verified slide schema, text preservation, 18 text boxes, two tables and package links. Inspected reconstructed preview. Desktop PowerPoint unavailable. Originals preserved.

## 07_25 Fab process — 2026-12-14 16:22 UTC

[Fab process PNG and PowerPoint](../results/07_25_fab_process/) pair the original screening results with separately rendered Fab examples and a schematic hinge and Fc. Checked both chain lengths, inspected the PNG and verified the PowerPoint XML and package links. Desktop PowerPoint was unavailable. No new inference or active jobs. Paired full-Fab feasibility remains open.

## 07_25 Fab and IgG size estimates — 2026-12-14 16:28 UTC

Updated the [PNG, editable slide and mass table](../results/07_25_fab_process/) with sequence-derived sizes and a conditional 1,329-residue, 144.7 kDa IgG1 estimate. Checked chain numbering, terminal overlap, exported PNG and PowerPoint XML. Desktop PowerPoint unavailable. No active jobs. Recalculate when final sequences and glycosylation are specified.

## 07_25 PNG label revision — 2026-12-14 16:35 UTC

Removed three labels from the [PNG](../results/07_25_fab_process/fab_process.png). Verified pixel changes were confined to the three requested text regions. PowerPoint unchanged. No pending work or jobs.

## 07_26 CAR T interview seminar — 2026-12-14 17:17 UTC

[Eight-slide PowerPoint, PDF, preview and speaker notes](../results/07_26_car_t_seminar/) connect B7-H3 and TfR1 computational examples to a proposed solid-tumor research question. Checked counts, all notes, XML and rendered PDF. No desktop PowerPoint test or new scientific runs. Ready for rehearsal.

## 07_27 Arm A investor briefing — 2026-12-16 03:54 UTC

[Deck, PDF and notes](../results/07_27_arm_a/) cover 60 scored candidates and five with clean hits. A232 alone repeated clean hits across seeds. Checked counts, PDF layout, XML, relationships and notes. Desktop PowerPoint unavailable. No new jobs. Ready for rehearsal. Binding remains unverified.

## 07_27 Expanded Arm A tables — 2026-12-16 03:59 UTC

[Eight-slide briefing and CSV](../results/07_27_arm_a/) include all 60 scored candidates. Verified names in both formats, all source fields and eight notes pages. Eleven had site hits, five had clean hits. No new runs. Ready for presentation.

## 07_28 Arm A pitch figure — 2026-12-16 04:14 UTC

[Figure and provenance](../results/07_28_arm_a/) delivered to bindlix_website main 91e440a. Checked all 60 plotted IDs and scores, notes and PNG. A232 alone passed repeatability. No new jobs. Ready for presentation.

## 07_28 Pitch deck relocation — 2026-12-16 04:20 UTC

[PNG and editable slide](pitchdeck/) copied from bindlix_website 91e440a. The generator now writes here. No new modeling.

## 07_29 Arm A confidence and contact plots — 2026-12-16 04:24 UTC

[Two 4K figures](../results/07_29_arm_a_gates/) verified. Retrospective local confidence screen 34/60, intended site hits 11/60, clean hits 5/60. No new jobs or changes to advancement criteria. Ready for presentation.

## 07_29 Pooled Arm A figures — 2026-12-16 04:28 UTC

[Both PNGs](pitchdeck/) now show one panel each for all 60 candidates. Reviewed the renderings and verified 34 local confidence passes, 11 site hits and five clean hits. No new jobs.

## 07_28 Original pitch slide replacement — 2026-12-16 04:30 UTC

[PNG and PowerPoint](pitchdeck/) now display all 60 candidates in one series. Verified 60 distinct positions, IDs and notes. No new modeling.

## 07_29 Combined PNG — 2026-12-16 04:34 UTC

[Combined figure](pitchdeck/arma_combined.png) verified at 3840 × 4320 with zero pixel differences from either source panel. Ready for use. No new runs.

## 07_29 Unified plot — 2026-12-16 04:36 UTC

Replaced stacked image with [one scatterplot](pitchdeck/arma_combined.png). Checked all 60 markers on shared axes. No new modeling.

## 07_29 Side-by-side PNG — 2026-12-16 04:38 UTC

[Combined PNG](pitchdeck/arma_combined.png) now shows confidence on the left and contacts on the right. Both halves match the originals exactly. No new modeling.

## 07_29 Horizontal download — 2026-12-16 04:41 UTC

[Side-by-side PNG](pitchdeck/arma_side_by_side.png) duplicates the verified GitHub image under a distinct name. Zero pixel differences against the left confidence and right contact originals.

## 07_29 Compact side-by-side figure — 2026-12-16 04:43 UTC

[Paired figure](../results/07_29_arm_a_gates/) exported as 4K PNG and vector PDF. Inspected layout and checked 60 markers per panel. No new runs.

## 07_29 Reference dimensions — 2026-12-16 04:46 UTC

[Paired outputs](../results/07_29_arm_a_gates/) match 07_19_06 canvas and panel geometry. Compared renderings, verified both PNGs and 60 markers per panel. No new modeling.

## 07_29 Panel colors — 2026-12-16 04:50 UTC

[Paired figure](pitchdeck/arma_side_by_side.png) checked at reference dimensions with green and gray circles only. Shading covers 34 local confidence passes in A and 11 site hits in B. No new modeling.

## 07_29 Pitch deck colors — 2026-12-16 04:51 UTC

[Verified paired PNG](pitchdeck/arma_green_gray.png) and standalone figures now use green and neutral gray circles. Reviewed both shaded regions and all standalone PNGs. No new modeling.

## 07_29 Combined figure contrast — 2026-12-16 04:52 UTC

Verified [arma_combined.png](pitchdeck/arma_combined.png) with larger green and gray circles and stronger shading in both panels. B shades at least one site hit. Counts unchanged.

## 07_30 Arm A per-model rankings — 2026-12-16 05:02 UTC

[Sortable table and both CSVs](../results/07_30_arm_a_rank/) complete. CPU job 29504975 exited 0. Verified 240 structures and 60 representative results against 07_10. A30 led by metrics, A275 by clean model, A232 by repeat contacts. Binding pose remains uncertain. No active job for this review.

## 07_31 All Arm A predictions — 2026-12-16 05:05 UTC

[New PNG and method](../results/07_31_arm_a_240/) checked. Each panel has 240 predictions. 117 met local confidence criteria, 13 reached the site, 8 met both. No new jobs.

## 07_32 Arm B predictions — 2026-12-16 05:07 UTC

[Ranked all 244 samples](../results/07_32_arm_b_rank/) across 30 sequence pairs. Corrected glycan token handling and verified 29 intact representatives against 07_10. No new jobs or blockers. All top 20 use crops. Review intact-target contacts separately before selection.

## 07_31 Full pLDDT scale — 2026-12-16 05:09 UTC

[240-model figure](pitchdeck/arma_combined_240.png) rendered and verified on 0–100 x-axes. Both panels retain 240 points and unchanged counts. No new inference.

## 07_31 Axis limits — 2026-12-16 05:12 UTC

Both x-axes in [the 240-model plot](pitchdeck/arma_combined_240.png) span 55–100. Counts unchanged.

## 07_31 Axis limits — 2026-12-16 05:14 UTC

Both x-axes in [the 240-model plot](pitchdeck/arma_combined_240.png) span 70–100. Counts unchanged.

## 07_31 Visible scale — 2026-12-16 05:16 UTC

Verified both [240-model panels](pitchdeck/arma_240_x70_to_100.png) label 70–100. Counts unchanged.

## 07_31 Tick formatting — 2026-12-16 05:17 UTC

Restored the original 70–100 figure from e8aceb4 for both PNG filenames.

## 07_31 X-axis numbers — 2026-12-16 05:18 UTC

Applied DejaVu Sans ExtraLight to x-axis numbers only on both 240-model panels.

## 07_31 Matched axis numbers — 2026-12-16 05:22 UTC

Verified matching tick styles on both axes of [the requested PNG](pitchdeck/arma_240_x70_to_100.png). Pixel changes confined to the x-axis numbers.

## 07_33 Arm B plot — 2026-12-16 05:25 UTC

[Arm B figure and contacts](../results/07_33_arm_b_244/) complete. 165 of 244 meet local confidence criteria, 91 meet the site criterion and 62 meet both. Reviewed layout and prior counts. No new jobs or blockers. Separate intact hits for further review.

## 07_34 Arm A discovery funnel — 2026-12-16 05:33 UTC

[Pitch deck PNG and sources](../results/07_34_arm_a_funnel/) verified. Both outcomes use 240 models, with eight meeting both criteria. Ready for presentation. No new jobs.

## 07_34 Funnel labels — 2026-12-16 05:38 UTC

[Updated funnel](pitchdeck/arma_funnel.png) labels RFdiffusion and ProteinMPNN on lighter fills. Verified unchanged counts and layout. No new modeling.

## 07_35 Arm B discovery funnel — 2026-12-16 05:42 UTC

[Pitch deck funnel](../results/07_35_arm_b_funnel/) ready for review. Verified counts and rendered layout. Of 124 intact-target predictions, 81 met local confidence criteria, 23 contacted the site and 15 met both criteria. No jobs or blockers.

## 07_36 TfR1 scFv pitch deck funnel — 2026-12-16 05:55 UTC

[4K slide](pitchdeck/tfr1_scfv_funnel.png) ready for presentation alongside Arm A. Verified an exact copy of the [TfR1 05_03 figure and supporting analysis](https://github.com/MaryamTabasinezhad/TFR1_SCFV/tree/ee73ad1/results/05_03_funnel). Of 704 fragment predictions, 118 met both exploratory criteria. No new modeling.

## 07_37 Combined discovery funnels — 2026-12-16 06:06 UTC

[Combined slide](../results/07_37_combined_funnels/) ready for presentation. Reviewed layout and verified 3840 × 2160 output. Original slides preserved. No new jobs.

## 07_38 Full-Fab comparison — 2026-12-16 06:18 UTC

[Available-model review](../results/07_38_fab_review/) covered 72 Arm A and eight Arm B predictions. Corrected nested paths for this review. The coverage check reported 72/800 after prior cancellation. No new jobs. Arm A 412 design 025 and B152 showed the strongest site recovery within each arm, but neither supports assembly. Reassess full-Fab geometry before pairing.

## 11_01 Fusion inputs — 2026-12-16 06:25 UTC

[Five component sequences](../results/11_01_fusion_inputs/) verified. Assembly pending Fc and junction choice. No new jobs.

## 11_02 Illustrative 3D assembly — 2026-12-16 06:30 UTC

[Viewer, preview and PDB](../results/11_02_3d_model/) complete. Five sequences verified. Reference Fc and B-side placement for display only. Hinge and fusion junctions remain open. No new predictions or jobs.

## 11_03 Restrained B7-H3 complex — 2026-12-16 06:34 UTC

[Single-ectodomain fit](../results/11_03_complex/) converged after extending the iteration cap. Export checks recovered three intended residues per arm. No new prediction jobs. Junctions and independent binding validation remain open.

## 11_04 Complex cartoon — 2026-12-16 06:42 UTC

[Figure and caption](../results/11_04_cartoon/) ready for review. Blender job 29512111 exited 0. Checked both 600 dpi exports and preview. ChimeraX unavailable, so the alternative command file remains untested. Original model limitations remain.

## 11_05 Dual-target composite — 2026-12-16 06:53 UTC

[New PDB, figure and checks](../results/11_05_b7h3_tfr1/) complete. The modeled Fc–GGGGS–scFv chain carries a bound TFRC 150–400 fragment. Both Fab–Fc hinges remain open. Verified all three contact sets. Blender 29512616 exited 0. No joint prediction or experimental validation.

## 07_39 Experimental budget — 2026-12-16 07:06 UTC

[Budget PNG and editable SVG](../results/07_39_experimental_budget/) complete. Verified 10 rows and 3840 × 2160 layout. Stated total exceeds listed costs by CAD $1,000 at both endpoints. Reconciliation pending.

## 11_06 Three-panel B7-H3 figure — 2026-12-16 14:45 UTC

[Panels and rendering record](../results/11_06_panels/) complete. Pending batch 29532961 canceled for interactive review. In CPU allocation 29533065 the initial slow mesh build was stopped and replaced with batched sphere construction. Preview, final Blender render and layout succeeded. Inspected both patches and overview, compared A byte-for-byte to 11_05 and verified 600 dpi panel and overview dimensions. No active rendering jobs. Independent dual engagement assessment remains open.

## 11_06 Inset removal — 2026-12-16 14:52 UTC

Reused the saved Blender passes and ran 11_06_layout.py 4800. Removed the circles and captions in B and C. Inspected the preview and verified unchanged dimensions, resolution and pixels outside the inset areas across all four updated PNGs. A is unchanged. Complete.
