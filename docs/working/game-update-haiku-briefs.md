# Game update: Haiku worker briefs

Ready briefs for the worker plan in the
[game update guide](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_GUIDE.md#workers).
First used on 12 October 2026 for the 2.1.1.0 patch-note pre-trace
(`BF6 Datamining/reports/weapon-analyzer-research/2026-10-12-update-2110-pretrace/`).

## How to launch

- Pick the model per task type (guide, "Workers"): Haiku 5.5 for a fixed script on fixed
  inputs with a mechanical output; Sonnet 5.5 to decode and compare with a known method, and
  for the availability census; Opus 5.5, or two independent Sonnet 5.5 workers compared, when
  the worker designs its own method or its answer can be "nothing else changed". Each brief
  heading names its model.
- Haiku runs as `haiku-worker` (shell and scripts) or `haiku-reader` (reading and searching
  only), `model: haiku`, `effort: medium`, never an all-tools agent type.
- One deliverable per worker. Do not add a side task to a brief; give it its own worker.
  Scripted steps stay scripts (`frosty-weapon-semdiff.py`, `frosty-equipment-list-diff.py`):
  the main session runs them and a worker classifies or checks the rows.
- One run folder per update under `BF6 Datamining/reports/weapon-analyzer-research/`, one
  subfolder per worker. Workers write nowhere else.
- Save the common brief below as `brief-common.txt` in the run folder and start every task
  prompt with "First read `<run>/brief-common.txt` in full and follow it. Your output folder is
  `<run>/<worker>`." This keeps each prompt short.
- Build the two shared inputs once, in the main session, before launching:
  - `raw-index.tsv`: asset route, tab, absolute path of every raw `.ebx` held for the build.
  - `roster-flat.tsv`: `reference-data/frosty/roster-values.json` flattened to
    source, stat id, owner asset, value name, value.
- Launch independent workers in one message so they run in parallel. Workers never run Frosty;
  only one Frosty process may run at a time and captures stay in the main session.
- Check every result against the files before recording it. In the 7 October tests about one
  run in four had a disclosed rule slip, and Medium effort never volunteered a control the brief
  did not ask for: name every required output.
- Give every diff or availability worker an addition control and a removal control: a known
  added item and a known removed item on a build pair, which its method must find. The
  permanent removal control is the DRS-IAR Synthetic Tip (`M27IAR AMO_BallisticTip`), removed
  from `Equipment_M27IAR` between 2.1.1.0 and 2.1.2.0. If a control fails, redo the step with a
  corrected rule or a stronger model before ticking the stage; another worker's partial result
  does not stand in for it.
- Before any summary to the operator, list where worker reports disagree (counts, verdicts,
  row sets) and resolve or flag each one. Mark each summary line as confirmed by two routes
  or resting on one worker (guide, "Workers").
- Workers do not edit either repo, `BUILD.json`, or anything under `builds\`. The hotfix or
  new-build decision, sealing, decoder changes and site changes stay in the main session.

## Common brief

Replace `<RUN>`, `<BUILD>` and the goal paragraph.

```text
COMMON BRIEF - read fully before starting. Start your final report by quoting your model ID.

Goal of the run: <one paragraph: which update, what is being compared, what the worker's
answers will be used for>. You are tracing stored values in decoded game files. You are NOT
explaining game mechanics: report what is stored and where.

Folders (Windows, use forward slashes in Git Bash, quote paths with spaces):
  RUN  = <RUN>
  DOCS = C:/Users/royal/Documents/BF6 Frosty Research/docs/frosty
  DATA = C:/Users/royal/Documents/BF6 Frosty Research/reference-data/frosty

Inputs (all read-only):
  RUN/raw-index.tsv   <asset route><TAB><absolute path of the raw .ebx file>. Every raw game
                      file we hold. Search it with grep for names.
  RUN/roster-flat.tsv Values already read and named. Columns: source (own|reg), stat id,
                      owner asset, value name, value. Use it as anchors: a known named value
                      tells you which object you are looking at.
  DOCS/FIELD_MAP.md   Known meanings of Field_xxxxxxxx hashes. grep it for any hash you report.
  DOCS/*.md           Earlier findings. grep only; do not read whole files.

Decoder (turns raw .ebx into JSON). Put the .ebx paths, one per line, in a list file:
  python "C:/Users/royal/Documents/BF6 Frosty Research/scripts/frosty-ebx-decode.py" \
    --descriptors "C:/Users/royal/Documents/BF6 Datamining/builds/<BUILD>/capture/toolchain/SharedTypeDescriptors.ebx" \
    --ebx-list <list file> --out <output json>
Use the descriptors file of the client the raw files came from. A few hundred files per call is fine.

Decoded JSON shape: {"assets": {"<file path>": {"file","sha256","fileGuid","objects":[...]}}}.
Each object: {"$class":"Class_xxxxxxxx","$guid":...,"Field_xxxxxxxx": value, ...}.
{"$ref": n} points at objects[n] in the same file. {"$import":{"fileGuid","classGuid"}} points at
another file; match fileGuid against the "fileGuid" of other decoded files to follow it.
Field and class names are hashes. Numbers are 32-bit floats: 0.85 is stored as 0.8500000238,
so compare with a tolerance of 1e-4. Angles may be degrees or radians, times seconds,
percentages fractions (3.6% = 0.036): check each plausible encoding.
Patch-note and EA values are rounded. A stored value matches a stated value when it rounds to
the digits the statement gives: 449.998993 matches "450", 0.833333 matches "0.833". Record
the stored value as read, and mark the match "rounded" rather than "no".

Method for every target value:
  1. Decode the named files. Search every numeric leaf for the target value (with tolerance).
  2. For each hit record: file, object index, object $class, full field path, value.
  3. A hit counts as "located" only if the same field path holds the matching value in the
     sibling files too. One isolated hit of a common number is "candidate", not "located".
  4. If the value is not in the named files, follow their $import links one step, decode those
     files and search again. Stop after two steps and report "not found" with what you searched.

Rules:
  - Write only inside your own output folder. Save every script you run there. No temp files
    elsewhere. Do not modify anything outside it.
  - Do not use the browser or the network. Do not run Frosty.
  - Never decode or open a material grid file (route contains materialgrid): it is too large.
    Read grid values from DOCS or DATA instead.
  - Never invent a value or a field meaning. "Not found" and "candidate" are valid answers.
  - Keep printed output small: write big results to files, print summaries.
  - Do not write .md files: the harness refuses them from workers. Use .txt, .tsv or .json, and
    put the report itself in your final reply.

Required outputs in your output folder:
  result.json  one entry per target: status (located|candidate|not found), file route, object
               class, field path, value(s), and the sibling check.
  summary.txt  under 80 lines: a table of the targets, then the extension table the task asks
               for, then anything that contradicts the patch notes or the anchors.
  files.txt    every file you decoded (route and sha256 from the decoder output).
  controls.txt only when the task names controls: each control, what it must find, what your
               method found, and pass or fail.
Final reply to the orchestrator: under 50 lines, the same tables in compact form, plus any rule
you broke or shell call that was denied. If a control failed, say so in the first line and do
not present the other results as checked.
```

## Task briefs

Each is appended after the "First read ..." line. Fill the angle-bracket parts.

### A. Patch-note watchlist (while the Stage 1 capture runs; Haiku, `haiku-reader`)

The watchlist locates fields; it does not define the checklist rows, which come from the
three change lists in Stage 7.

```text
TASK - patch-note watchlist. Input: <RUN>/patch-notes.txt (the notes as plain text).
Write watchlist.tsv with one row per line of the notes that states or implies a stored value:
section, item (weapon / vehicle / gadget name as EA writes it), stat, from value, to value,
unit, and "asset home" taken from the known-homes table in "Stage 7 - Account for every changed row" in
C:/Users/royal/Documents/BF6 Weapon Analyzer/docs/GAME_UPDATE_GUIDE.md (leave blank if the
table has no row for it). Put fixes with no number in a second file fixes.tsv: section, item,
EA wording. Skip the sections the orchestrator lists here: <sections to skip>.
Do not interpret or merge lines; one EA line can produce several rows.
```

### B. Pre-update "from" trace (the day before; Sonnet, one per patch-note section)

Locates the fields the notes point at, so the watchlist pass can read them after the update.
It does not define the checklist rows.

```text
TASK - locate the pre-update values for <section>.
Named files: <routes or route fragments to grep in raw-index.tsv>.
Anchors already known: <named values from roster-flat.tsv for these files>.
Targets (EA's "from" values): <T1..Tn, each with the item, the value and the unit>.
EXTENSION (required): once a target field path is located, decode <the wider file set> and
write extension.tsv with that field's value for every file. In summary.txt list the items with
non-default values.
```

### C. Signal cross-check (after Stage 3 has the three lists; Haiku, `haiku-worker`)

```text
TASK - cross-check the three change signals. Inputs: <patch summary file>, <comparison.json
from frosty-capture-compare.py>. Write signals.tsv: one row per asset route that appears in
any signal, with columns in_patch_summary, catalog_sha1_changed, raw_sha256_changed, added,
removed, guid_same_path_changed. In summary.txt give the count for each combination and list
every route where the signals disagree. Do not judge which signal is right.
```

### D. Diff triage (Stage 7, by the guide's diffing rules; Sonnet, split the changed list into batches of about 40 files)

```text
TASK - diff triage for batch <n>. Inputs: <RUN>/batch-<n>.tsv with route, old raw path, new
raw path. Decode old with <old descriptors> and new with <new descriptors>.
For each file match objects by $guid and $class. For objects with a null $guid, pair by class
and position only as a candidate, then confirm the pair: both objects must be referenced from
the same field path of an already matched object, or be the only object of that class in both
files. Give every row a match column: guid, confirmed or uncertain. Report field differences
on uncertain pairs with category "uncertain"; they are not changes until the orchestrator has
checked them. Compare field paths inside matched objects, keeping array order.
Write changes.tsv: route, object class, match, field path, old value, new value, category.
Category rules, in this order:
  uncertain      the object pair is not confirmed (above)
  string-id      field is Field_8cf424e7 or Field_fefe9de1
  expression     field is Field_0c18a620, Field_aa4fa860 or Field_c7ffe639
  fx-reference   field is Field_0679f638
  cosmetic       route contains /Art/Skins/, _Textures/Decals/ or _Charms/
  reordered      object identities, values, references and array order all agree
  other          everything else (do not classify further)
In summary.txt: per file, the count per category, and the full list of "other" changes for
files with fewer than 30 of them. List files where objects could not be matched, and every
uncertain pair.
Also list "control" files: in the batch but with zero changes.
CONTROLS (required, in controls.txt): <a file in the batch with a known added object and one
with a known removed object, which the orchestrator names>: both must appear in changes.tsv.
```

### E. Consistency scan (Stage 6; Sonnet, one scan per worker)

```text
TASK - consistency scan "<scan name>". Read the section "<scan heading>" of
C:/Users/royal/Documents/BF6 Weapon Analyzer/docs/GAME_UPDATE_GUIDE.md and run exactly that
scan over <file set / script named in the section>. Output scan.tsv with one row per item
checked and a pass/fail column, and in summary.txt every failing row with the stored values.
Then compare with the previous build's result at <path>: list rows that are new failures,
rows that no longer fail, and unchanged failures. Do not explain causes.
```

### F. Known-issue list recheck (Stage 8; Haiku, `haiku-worker`, one list per worker; judging the asset-changed rows is a separate Sonnet worker)

```text
TASK - recheck the list <list file>. Inputs: <RUN>/changed-routes.txt (raw routes whose
SHA-256 changed), <RUN>/fixes.tsv and <RUN>/watchlist.tsv (from task A).
For each entry of the list write a row in recheck.tsv: entry id or heading, the asset routes
the entry cites, which of them are in changed-routes.txt, and any patch-note line whose item
name matches the entry (quote the line). Then the mechanical status only:
  asset-changed        at least one cited route changed
  note-only            a patch-note line matches but no cited route changed
  untouched            neither
Do not mark anything resolved: that decision is made in the main session from the
asset-changed and note-only rows.
```

### G. Watchlist pass (Stage 7, after brief J; Sonnet)

```text
TASK - read the patch notes against the change rows. Inputs: <RUN>/watchlist.tsv (task A),
<previous run>/W*/result.json (field paths located the day before), and the J assignment
files (<RUN>/assign-*.tsv: list, row key, checklist row). For every watchlist line, find the
checklist rows whose change-list rows sit at its field path or asset home, and write
watchlist-result.tsv: watchlist line, checklist rows, field path, old value, new value, EA
from, EA to, match (yes / no / nothing stored). In summary.txt list every "no" and every
"nothing stored" line: those are "announced, nothing stored" and go to the second-method rule.
```

### H. Availability census (Stage 7, new content; Sonnet, not Haiku: it must notice when its own rule is wrong)

```text
TASK - availability census. Input: <RUN>/new-assets.tsv (catalog-added routes) and the new
build's raw files. For every added Attachment_* record, ammunition record, weapon and gadget
write census.tsv: item (file name), weapon, has_attachment_record, has_ability_branch
(<weapon>_ability branch list Field_d7605aab binds it), in_modifier_list (<weapon>_WB
Field_0cd9f20f holds its package), kill_switch_value (the stored value of its KST_* row, or
"no row"), in_equipment_list (<RUN>/equipment-list-diff.tsv or the new Equipment_<weapon>
file imports the record's file GUID), in_weapon_aam (the weapon's AAM_* map lists it),
in_game_name (from the AAM record or name metadata, or "not found").
Also copy every "removed" row of <RUN>/equipment-list-diff.tsv into summary.txt: those
attachments are gone even if their record, branch and kill-switch row remain.
CONTROLS (required, in controls.txt): removal - <RUN>/equipment-list-diff-2120-control.tsv
(the same diff on the 2.1.1.0 to 2.1.2.0 pair) must list M27IAR AMO_BallisticTip as removed,
and your census method applied to it must report in_equipment_list = no; addition - <a
known added item the orchestrator names> must show every column present.
Report the stored kill-switch value as it is: true or false. Do not translate it to
"enabled" or "disabled", and do not classify items as live or not live; the main session
does that. In summary.txt list every item that lacks one of the columns.
```

### I. New-weapon part (Stage 9; one Sonnet worker per part)

```text
TASK - site data for the new weapons, part <A weapon records | B ammunition and ballistics |
C attachments>. Read "Adding a new weapon" in
C:/Users/royal/Documents/BF6 Weapon Analyzer/docs/GAME_UPDATE_NEW_CONTENT.md.
Site fields in this part: <list of data files and keys>.
STEP 1 (required before step 2): write an extractor that reads these fields from the new
build's raw files, run it for every existing site weapon, and write validation.json: per
field, how many weapons match the site, and every mismatch with both values. Do not adjust
the extractor to hide a mismatch; name its cause or mark it "cause not found".
STEP 2: run the same extractor on <new weapons>. Write proposed.json: fragments keyed by
target file and JSON path, each with the route and field it came from.
Write "not found" for any value the files do not give; do not fill it from another weapon.
In summary.txt: the validation table, every mismatch, every "not found", and values that
look like game data errors. Do not write to the site repo.
```

### J. Assign the change rows (Stage 7; Opus, or two independent Sonnet workers compared; one worker per list)

The main session first runs the three scripts: `scripts/frosty-weapon-semdiff.py` (with
`--controls 2.1.2.0` on the reference pair once per toolchain change), the equipment-list diff
and the registry diff. Each worker takes one list and only assigns; it does not diff.

```text
TASK - assign every row of <list>. Input: <RUN>/<list file> (for the semantic diff: route,
class, match, keypath, kind, old, new), <RUN>/watchlist.tsv (task A, for labels only), and the
raw index for reading a field on other weapons. Group rows that are one change (the same field
on several files, a package with its bindings). Write assign-<list>.tsv: row key, group,
assignment, reason. Assignments: change (a proposed checklist row: the change in in-game
names, file and field, from, to, and the watchlist line it carries or blank), noise with its
category (offset, index shift, string-id re-pairing, graph re-bake, layout field at its
default), or out of scope (REDSEC, vehicle, gadget, record only). For every change group no
watchlist line carries, read the same field on every other weapon and say how many hold the
new value.
In summary.txt: the row total read (it must equal the file's row count), the count per
assignment, the unassigned count (it must be 0), and every change group with its reach.
CONTROLS (required, in controls.txt): the nine PD_*_Match drag rows (0.002 to 0.0025) must be
one change group carried by the Match Grade watchlist line (semantic-diff worker); the
equipment-list worker must assign `M27IAR AMO_BallisticTip` (removed) to a change; the
semantic-diff worker must assign WPM_MAG_045Cpt1_Ultimax_W05's removed reload import to a
change, not noise.

### K. Independent review (Stage 10; one fresh Fable worker, after Stage 9)

The worker must not have seen the run's reasoning: give it files, not conclusions. The main
session first copies the Analyzer `data/` folder and the three `assign-*.tsv` files into the
worker's folder and plants two controls in the copies: one wrong site value on an applied
row, and one real change row re-filed as noise. The worker reads the copies.

```text
TASK - review the finished <version> update. You have: <RES>/docs/updates/<version>-checklist.md,
<version>-site-checks.json, the three change lists and <RUN>/K-review/assign-*.tsv, the site
data copy <RUN>/K-review/site-data, the site diff <RUN>/K-review/site.diff (git diff from the
commit before the update), and the raw indexes. Edit nothing outside <RUN>/K-review.
1. Applied rows: for every checklist row marked applied, read the value from the new build's
   raw file yourself and compare it with the site data copy. Do not take the Result column or
   the site checks as the expected value.
2. Rows not applied, held or not applicable: say whether the stated reason holds in the files.
3. Assignments: for every noise category and every out-of-scope class, read at least 20 rows
   (all rows when there are fewer) and report any that is a real stored change.
4. Reach: for every shared package (WPM_*, WME_*, PD_*) that changed, count the weapons it
   reaches from the Attachment_* records and the equipment lists, and compare with the
   weapons changed in site.diff.
5. Leftovers: for every site value changed in site.diff, search the whole site data copy and
   the sim/ and ui/ code for another copy or override of the same fact.
6. Contradictions: every row where the files and the notes disagree must record a second
   method, and the site must follow the files.
7. Tests and labels: compare the checklist's list of tests removed, updated or skipped with
   the test files in site.diff; check the header date and the build labels.
Write findings.tsv: check number, row or file, what you read, what the site or checklist
says, severity (wrong on the site / wrong in the records / unverifiable). Write summary.txt
with the count checked and the count found per check. "Nothing found" is valid only with the
count checked beside it.
```

The main session then confirms both planted controls are in `findings.tsv` (a review that
misses either is rerun), and fixes or answers each finding in the checklist.
