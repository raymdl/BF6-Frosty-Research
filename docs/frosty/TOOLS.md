# Frosty tools and exports

[Frosty docs](README.md) · [Field map](FIELD_MAP.md) · [Game update guide](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_GUIDE.md)

How to export and decode BF6 game data safely. The step order for a game update is in
the [game update guide](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_GUIDE.md); this page is the tool reference.

## Update-tool corrections (30 September 2026)

The raw collector's Windows PowerShell child can inherit PowerShell 7 module paths.
Get-FileHash then fails to load. The collector now imports its native Utility module
before Frosty starts and marks a row successful only after hashing. During the
1.4.3.5 Stage 1 check, null hashes produced an invalid all-changed comparison. The
exported bytes were retained, independently rehashed on both sides, and compared
again. The fresh guarded Stage 2 capture validated the correction. Never accept a
successful row with a null hash as raw-difference evidence.

The bounded material-grid inventory now records the supplied grid routes, resolved
file paths and actual type count. Its old hardcoded map labels and type count were
not valid for new grids. Historical observations remain labelled as historical.
Values, types, soldier pairs and grid agreement were checked unchanged after this
metadata-only correction. The [update receipt](../../reference-data/provenance/frosty-update-1.4.3.5-2026-09-30.json)
pins the verified inventory. Do not XML-export material grids or regenerate the SDK.

## Locations

### Site input audit tools

`scripts/frosty-site-input-inventory.py` writes every top-level data JSON leaf or
empty container and each nonblank simulation code line to external research
files. It pins current site hashes and exact weapon identities. Its pending rows
are review work, not proof of source coverage.

For the inventory, use `--out-dir` for large outputs and `--summary` for its compact
receipt. Existing outputs are not overwritten. It does not write production data or
access the game process.

### Retired audit scripts

The September 2026 one-off audits (`frosty-site-*-audit.py`, `frosty-site-*-review.py`,
other `frosty-site-*` traces and `frosty-audit-*.py`) are not in the working tree.
`frosty-check-all.py` in the site repo now compares the site's values with the build.
Receipts still name these scripts; read one at the last commit that had it:

```bash
git show 28a2b44:scripts/<name>.py
```

### Sym regression

`scripts/frosty-sym-regression.py` compares a local dated Sym snapshot with the
existing field JSONL and exact roster. Pass `--sym`, `--fields`, `--field-receipt`
and a new external `--out` path. It includes numeric array leaves and preserves
duplicate object candidates. The
[122-field reproduction receipt](../../reference-data/provenance/frosty-site-sym-reproduction-2026-09-23.json)
separately pins the supplied matcher, its looser tolerance and fresh-cache rerun.
Neither result assigns a semantic name from a matching number alone.

| Item | Path |
|---|---|
| Datamining root | `C:\Users\royal\Documents\BF6 Datamining` |
| Frosty tools root | `FrostyToolsuite-battlefield6` (no second nested folder). A git repository since 7 December 2026: branch `bf6-local`, remote `fork` = [raymdl/FrostyToolsuite-BF6-DataExport](https://github.com/raymdl/FrostyToolsuite-BF6-DataExport) (public), remote `origin` = HarGabt's repository |
| Runtime (FrostyCmd, cache, profiles) | `FrostyToolsuite-battlefield6\FrostyEditor\bin\Release\Final` |
| Build snapshots | `builds\<build>\` with `xml\`, `capture\`, `reports\`, `BUILD.json`, `MANIFEST.tsv`; index `builds.json` ([below](#build-snapshots)) |
| XML export root | `builds\<build>\xml` (1.4.3.0: `builds\1.4.3.0\xml\xml-overlay`; routes Frosty could not decode are in `xml-overlay-stale.txt`) |
| English strings | `builds\<build>\xml\Common\Localization\Languages\fs_us_loc.strings.tsv` |
| Raw captures, toolchain | `builds\<build>\capture\collection\`, `builds\<build>\capture\toolchain\` |
| Catalogs | `builds\<build>\capture\catalog\` (`ebx_manifest.txt`, `ebx_manifest.csv`, `ebx_directories.txt`); the watchlist pins the 1.4.2.5 `ebx_manifest.csv` |
| Layout and archive | `BF6 Datamining\README.md` (with the old-to-new path map); historical files in `BF6 Datamining\_archive\` |

From the Analyzer repository, pass `--root "../BF6 Datamining/builds/<build>/xml"` to
tools that read the XML tree. The generator scripts also read the raw capture directly
(`--raw <folder>` repeatable, `--descriptors`, `--catalog`; see
[raw mode](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/MAINTENANCE.md#raw-mode)), through
`site-scripts/frosty-raw-tree.py`, so new work needs no XML export. Older reports keep old absolute paths; the
[path map](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/DATA_SOURCES.md#local-frosty-export-location) gives the current location.

## Build snapshots

`scripts/frosty-build.py --datamining "<datamining root>" <command>`:

| Command | Use |
|---|---|
| `status` | List builds, states, file counts and sizes. |
| `guard <build> --game "<game>"` | **Run before every export.** Stops unless `<build>` is open and the installed `bf6.exe` is one of its recorded clients. |
| `record <build>` | **Run after every export.** Adds new files to `MANIFEST.tsv`; stops if an existing data file changed or disappeared (`reports\` may change). |
| `verify <build>` | Compares the build with its manifest. |
| `client-check <build> --game "<game>" --runtime "<runtime>"` | After a client update: compares the runtime `SharedTypeDescriptors.ebx` with the build's recorded descriptors (layouts with resolved type references). Identical: prints the client entry to add (hotfix). Different: a new build is needed. |
| `seal <build>` | Verifies, sets every file read-only, and marks the build sealed. Run when the game moves to a new data build, before its first export. |

- **Open build:** the installed data build. Later investigations can add new Frosty paths
  to it (export into its `xml\` or `capture\` folder, then `record`).
- **Sealed build:** read-only reference for comparisons. Derived comparison results go into
  the newer build's `reports\` folder.
- **Current state (25 October 2026):** 1.4.2.5, 1.4.3.0 and 1.4.3.5 sealed (61,366,
  159,247 and 120,200 files); 2.1.1.0 open (104,043 files, 1.78 GiB) with three clients:
  the 13 October release (Head 5382784) and the 15 and 22 October hotfixes (Heads 5383474
  and 5383516), whose type layouts equal the release's
  ([update ladder](../updates/README.md)).
- **Recorded state (16 September 2026):** 1.4.2.5 sealed (61,366 files, 2.7 GiB); 1.4.3.0
  open (63,326 files, 3.7 GiB) with two clients: the 1.4.3.0 release and the 16 September
  hotfix. The hotfix has identical type layouts, and only 2 non-gameplay assets changed
  (`builds\1.4.3.0\reports\hotfix-2026-09-16-catalog\`).
- **Client label update (23 September 2026):** Head 4892087, executable
  `95c61904…`, descriptors `99b49cfd…` is labeled **1.4.3.1** in `BUILD.json`,
  from the user-supplied EA 18 September roundup reference. Head 4892017 remains
  **1.4.3.0**. The `builds/1.4.3.0` folder and all existing paths stay unchanged.
- There is no second copy of the data by design; it is research data, not site production
  data. Sealing and the manifest protect it against accidental changes.

## FrostyCmd

Run from the runtime folder with profile `bf6` and game path
`C:\Program Files\EA Games\Battlefield 6`. Trust the local usage lines, not the online
Frosty command documentation.

| Command | Use |
|---|---|
| `FrostyCmd.exe export-ebx-list bf6 "<game>" "<list file>" "<output folder>"` | Batch XML export. Loads the cache once, writes `<route>.xml` per line and `export-status.tsv`. 693 assets took a few minutes. **No size limit:** never list a material grid. |
| `FrostyCmd.exe export-ebx bf6 "<game>" "<asset>" "<output .xml>"` | One asset. About 14 s, mostly cache load. |
| `FrostyCmd.exe export-strings bf6 "<game>" Common/Localization/Languages/fs_us_loc "<output .tsv>"` | English strings as `id<TAB>text` (about 109,000 lines). See [UI text](UI_TEXT.md). |
| `FrostyCmd.exe scan-string-usage bf6 "<game>" "<ids file>" "<output .tsv>" <prefix ...>` | Find assets that use string ids. Always give path prefixes. |
| `FrostyCmd.exe export-textures bf6 "<game>" "<list file>" "<output folder>"` | Texture pixel data: `<route>.bin` (chunk data) and `<route>.json` (header fields) per line, plus `export-status.tsv`. Reads the BF6 version-12 texture header itself, because the SDK's `Texture.Read` reads the chunk id 4 bytes early for this profile. `format` is the raw RenderFormat value (the enum is obfuscated): 63 decodes as BC5 and 66 as BC7 (checked on the reticle textures, 17 November 2026). Run it under the capture lock after `guard`. |
| `FrostyCmd.exe export-meshes bf6 "<game>" "<list file>" "<output folder>"` | **Experimental.** Writes each MeshSet resource (`.res`, `.resmeta`) and every chunk whose id appears in its header (`.chunk@<offset>.bin`). The linked MeshSetPlugin reader returns no LODs for BF6, so its OBJ step fails; decode the dumps instead. Layout found on the RMR 1P meshes (17 November 2026): bbox floats at 0x10/0x20, index and vertex buffer sizes at 0x128/0x12C (chunk = vertices, then 16-bit indices, then up to 15 bytes of padding), 368-byte section records from 0x1B0 (primitive count, start index, vertex offset, vertex count; elements at +0x44, stream strides at +0x84), position = float3 in stream 0. Checked on the RMR (R-MR 1.00x) and PO4x17 (BF-2M 2.50x) 1P meshes only. |
| `FrostyCmd.exe export-res bf6 "<game>" "<name-substrings file>" "<output folder>"` | **Experimental.** Raw dump of every resource whose name contains one of the given substrings (case-insensitive): `<name>.<resType>.res`, `.resmeta` and `export-status.tsv` (name, resType, resRid, size). A `#list` line in the substrings file writes the status rows only; 300,990 resources on 2.1.2.0. Added to read shader parameters (17 November 2026): each attachment has a `win32/dpf/dpf_<part>_<id>_bundle_1p_win32_shaderstate/shaderblockdepot_<n>` resource (type `73312045`), and each weapon-and-attachment pair a `win32/md/md_<weapon>dpf_<part>_bundle_1p_...` one. Layout as read by `builds/2.1.2.0/reports/optic-reticle-params-2026-11-17/scripts/sbd.py`: u64 0x10, a table of {u64 hash, u64 offset}, then blocks of u32 record count and records {u64 name hash, u32 type hash, u16 flags, u16 id, values}. Value records (flags 0x8000 set) hold a u32 count and values 16 bytes apart with the last unpadded; texture records hold a u8 count and two GUIDs (the second is the EBX file GUID). Parameter names are hashed and not resolved. In an optic's lens block, `d7f54c3ed369d3bc` is the reticle texture, `97fa34b5d22335f5` a reticle size value and `9f434c7fc8d3f804` the reticle colour, identified by comparing optics and four in-game screenshots, not by name. The `md_` copies hold different values for some optics (SU-123: 4.5 and `T_RET_EXPS3` against 2.75 and `T_RET_EXPS3_SDF` in `dpf_`); the screenshots fit the `dpf_` values. Checked on optic lens blocks only. |
| `FrostyCmd.exe list-bundles bf6 "<game>" "<name-substrings file>" "<output .tsv>"` | Bundle membership of every EBX asset whose name contains one of the given substrings (case-insensitive): one row per asset, `ebx<TAB>guid<TAB>bundles` (bundle names joined by `;`). With `/art/ob_wep_` it lists 2,054 weapon-art assets on 2.1.2.0 in a few minutes. Added 17 November 2026 because no EBX GUID reference leads to a 1P sight mesh: the link is the bundle. It completes this lookup chain, used by `builds/2.1.2.0/reports/iron-sights-all-2026-11-17/resolve_variants.py`: attachment EBX → `U_PRG` unlock (imported) → the `<W>_Ability` object importing that unlock, following its `$ref`s → part unlocks `U_ATT_`/`U_DPF_` → `MD_<W>` part records (`Class_0653128c`) whose `Field_7085d5e0` imports the part → 1P bundle name in `Field_5af77230` → meshes in that bundle (this command). Where a part has several records, `Field_67c7e5dd` is a condition list of clauses `[polarity, weight (u16, signed), k, n, k tags, 0..n-1]`, read as a score: polarity 1 adds the weight when the loadout has any of the tags (`Field_cfbc2f7b` of its parts), polarity 0 when it has none; the highest score wins. **Evidence:** reproduces the SV-98 barrel/sight pairs (514/650/730 mm); not otherwise confirmed. Run it under the capture lock after `guard`. |

`list-bundles` comes from [frostycmd-list-bundles-2026-11-17.patch](../../reference-data/provenance/frostycmd-list-bundles-2026-11-17.patch).
`export-res` comes from [frostycmd-export-res-2026-11-17.patch](../../reference-data/provenance/frostycmd-export-res-2026-11-17.patch).
`export-strings` and `scan-string-usage` come from
[frostycmd-string-tools-2026-09-13.patch](../../reference-data/provenance/frostycmd-string-tools-2026-09-13.patch);
`export-textures` from [frostycmd-export-textures-2026-11-17.patch](../../reference-data/provenance/frostycmd-export-textures-2026-11-17.patch);
`export-meshes` from [frostycmd-export-meshes-2026-11-17.patch](../../reference-data/provenance/frostycmd-export-meshes-2026-11-17.patch).
Those patch files record the changes made before 7 December 2026. From that date, make
each Frosty source change as a commit on `bf6-local` in the tools root, and do not add
`.bak` copies or new patch files; pushing to the public fork needs the operator's OK.

Build only FrostyCmd, so the existing FrostySdk and FrostyHash builds stay unchanged:

```powershell
& "C:\Program Files\Microsoft Visual Studio\2022\Community\MSBuild\Current\Bin\MSBuild.exe" `
  "<toolsuite>\FrostyCmd\FrostyCmd.csproj" /p:Configuration="Release - Final" /p:Platform=x64 `
  /p:BuildProjectReferences=false /p:SolutionDir="<toolsuite>\FrostyEditor\\" /t:Build
```

## Procedure

1. **Build check.** Run `frosty-build.py guard <open build> --game "<game>"`. If it
   stops after a game update, follow the [game update runbook](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_GUIDE.md#stage-1--identify-the-new-build)
   (`client-check`, then either add the hotfix client or seal and create a new build).
   `scripts/frosty-update-run.py` runs the guide's Stage 0 (`stage0`: checks whether a new
   pre-update baseline is needed, then captures it) and Stage 1 steps 1 to 5 (`stage1`:
   cache rename, capture, `client-check`, comparison, watched values, hotfix check, and a
   `stage1-summary.md`; it stops before the decision). `--dry-run` prints every command and
   changes nothing. `stage1` was run in full on 2.1.3.0 on 21 December 2026.
2. **Cache.** After an update, rename `Caches\bf6.cache` (for example
   `bf6-1.4.2.5.cache`) before the first export. Frosty only patches a cache whose head
   number differs, and that path is not tested for BF6. The first export then builds a
   full cache (880 MB for 1.4.2.5).
3. **Export** with `export-ebx-list` into the open build (`builds\<build>\xml\...` or
   `capture\...`), then run `record`. A previous build cannot be exported again after the
   game files update.
4. **Check for decoding gaps.** Count `<!-- Object could not be loaded (unknown type) -->`
   in the new XML before you trust a diff. Decode those routes with
   `site-scripts/frosty-ebx-decode.py` (see [SDK and decoding](#sdk-and-decoding)).
   The marker count misses fields the SDK does not know: Frosty leaves those out of the
   XML with no marker.
5. **Strings.** Export `fs_us_loc` with `export-strings`.
6. **Raw EBX.** Capture material grids and other raw assets with the scripts below.

## Safety rules

- **Material grids.** Never decode a level `materialgrid_win32` with `export-ebx`,
  `export-ebx-list` or the Frosty Editor. It reached 49–52 GB and crashed the machine
  once. A failed or timed-out export keeps reading in the background.
- **One FrostyCmd at a time.** Do not run exports in parallel. `frosty-capture.py` enforces
  this for raw captures.
- **After a failed or slow export,** check `Get-Process FrostyCmd` and stop it with
  `Stop-Process -Name FrostyCmd -Force`. Git Bash `timeout` does not stop the Windows
  process.
- **Never write to a sealed build.** Its files are read-only; `guard` stops exports into it.
- **Generators write by default.** Several `scripts/frosty-*.py` write into Analyzer data
  or provenance. Pass explicit output paths and check `git status` after each run.
  `frosty-attachment-tooltips.py` writes back into its `--mapping-json` input: copy the
  dated file to a new date first. The same applies in
  [raw mode](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/MAINTENANCE.md#raw-mode).

## Raw EBX scripts

| Script | Use |
|---|---|
| `scripts/frosty-capture.py <name> <route ...> \| --routes-file <file> [--catalog] [--build]` | **Use this for every capture** instead of running the collector by hand. Takes an exclusive lock (`<datamining>\.frosty-capture.lock`), refuses if a FrostyCmd or collector process is running, runs `guard`, runs the collector into a new `builds\<build>\reports\<name>\` (or `--into <dir under the build>`), prints failed routes and runs `record`. Exits non-zero if any step fails. `--update-check` (Stage 1 of the update guide) skips `guard` and `record`. The lock covers captures started through this script; the process check catches the rest, but a capture started by hand at the same moment can still slip past it. |
| `scripts/buildpaths.py folders <build>` / `index <build> <out.tsv>` | **The one way to read a build (8 December 2026).** Prints a build's capture folders in reading order, or writes its file index. Update scripts take `--build <label>` (or `--old-build` and `--new-build`) and get their folders, descriptors and catalogs from it, so no folder is listed by hand. |
| `scripts/frosty-update-run.py stage3` / `lists` / `lists --selftest` | **Update inputs and change lists (8 December 2026).** `stage3` writes a run folder's shared inputs and runs the always-run scripts on the new build and the old one; `lists` runs the four change lists with their controls, sorts their rows into `to-read.md` (`frosty-update-assign.py`), a generic diff of the other gameplay files and the route ledger; `--selftest` replays 2.1.2.5 to 2.1.3.0 and compares with the stored counts. |
| `scripts/frosty-update-run.py hotfix --check <folder> --label --label-source --why [--dry-run]` | **After a hotfix is decided (21 December 2026).** Records the client in `BUILD.json` from the Stage 1 check folder's files and makes that capture the baseline of the next update: loaded-cache catalog, graph bodies, sight files when needed, toolchain, strings, multiplayer copies, `record`, `verify`. Needs the game closed. First run on the 17 December client (2.1.3.1). |
| `scripts/frosty-update-run.py newbuild --check <folder> --label --label-source --why [--patch-notes] [--run] [--dry-run]` | **After a new build is decided (22 December 2026).** Creates the build folder with its descriptors and `BUILD.json` (client entry written from the check folder's files), the run folder and the update record. Stops when the installed game is not the one that was checked. `window` seals the old build after it has printed that the game can start |
| `scripts/frosty-update-scans.py --old-build <old> --new-build <new> --run <run folder>` / `--selftest` | **Consistency scans on both builds (21 December 2026; `stage3` runs it, about 40 s, no Frosty).** Descriptions against stored effects, magazines, ammunition and barrels against the weapon's default, table bounds of every loadout, Precision fallback rows, and every changed in-game text; `update-scans.md` lists what is new and gone. |
| `scripts/frosty-names.py <hash> [...]` / `--annotate <file>` | **Likely names of hashes (L4139, 23 December 2026).** Looks a hash up in `reference-data/frosty/field-names.tsv`, or prints a file with names after its hashes: `Field_42c8b257(DefaultValue)`; `?` marks the weakest rule. For reading only: scripts look fields up by the bare hash. `frosty-update-assign.py` writes `to-read.md` this way. |
| `scripts/frosty-graph-diff.py --old-build <old> --new-build <new> --run <run folder>` / `--selftest` | **Game logic of two builds (21 December 2026; `stage3` runs it, about 35 s, no Frosty).** Reads every changed compiled expression graph of `scripts/update-graph-sources.txt` as a list of operations and compares what it does, so a re-bake does not show ([method](#l4057---expression-graph-diff-per-build-30-october-2026)). On 2.1.2.5 to 2.1.3.0: 13 of 321 to read, the 11 the update's review found by hand among them. |
| `scripts/frosty-update-record.py new` / `fill` / `check` / `selftest` | **The update record (21 December 2026).** `docs/updates/<version>.md`, one page per update in place of a checklist and a report. `fill` writes the builds, steps, times and counts from the check and run folders; `check` fails while a hand-written part is open, a patch-note line is unplaced or a change is unjudged. It also searches each update for the announced changes still waiting in `reference-data/patch-notes/announced-not-in-files.md`, and fails until every hit is looked at. The gate runs `check`. |
| `scripts/frosty-update-ledger.py --run <run folder> [--acks <json>]` | **Route ledger (8 December 2026).** Every changed, added and removed file ends as decoded (a reader's `routes-read-*.tsv`), out of scope by class (`scripts/update-scope-rules.json`), hash-listed (the build's `docs/updates/<build>-route-acks.json`, each group with a reason) or unclaimed; any unclaimed route is exit 1. |
| `scripts/frosty-material-grid-read.py --build "<datamining>/builds/<build>" --site "<Analyzer repo>" [--write]` | Compares the site's hit zones and the ten-row collateral table with the build's two captured material grids (Abbasid, Badlands), through the site's bounded reader, and the site's collateral value of every weapon and ammunition with the row its files select (base penetration index plus the ammunition's steps); no Frosty. `--write` puts the game's values into the site data. `frosty-check-all.py` runs it as its `material-grids` step. On 2.1.3.0: 1,008 values, 96 collateral rows and 366 site collateral values equal; an altered site copy is caught (hit zone and collateral). |
| `scripts/frosty-update-gate.py --build "<datamining>/builds/<build>" --site "<Analyzer repo>" [--skip <check>] [--self-test] [--write-mapping]` | **The update gate (8 December 2026).** Every final check of an update in one command, exit 0 only when all pass: the site data validation, every site check (`frosty-check-all.py`, which also fails on a data section nothing checks), the records check, a complete update record (`frosty-update-record.py check`), and the newest site-to-game mapping holding what the generator writes now (its hashes settle it; when they are stale the mapping is regenerated and compared). `--self-test` runs a control per check (a broken copy the check must fail). Run it before the independent review and before the final report. `--write-mapping` writes the new dated mapping and descriptions files when their content changed. A lesson that a script can check becomes one more check here, with a control. |
| `scripts/frosty-mp-copies.py mp-copies-<yyyy-mm-dd> [--build]` | **Run after every build capture.** The install holds a campaign copy (`win32/sp/...` superbundles) and a multiplayer copy of many assets under one name, and Frosty keeps the first it meets, so a capture holds the campaign copy of the `AAM_*` name lists, most `AD_*` descriptors and the main UI metadata files (3,740 of 42,319 captured routes on 2.1.2.0; no `GS_`, `WPM_`, `Attachment_`, bullet, registry or tweakable file among them). This reads every superbundle toc and the CAS files directly (read-only, no Frosty process, the game's own Oodle DLL), checks each record's SHA-1 and writes the multiplayer copies that differ from the captured file to `builds\<build>\reports\<name>\raw` with `raw-status.jsonl` and `summary.json`, then runs `record`. Takes the capture lock and runs `guard` first. The update readers and the site's `frosty-check-all.py` read `reports\mp-copies-*\raw` after the main capture. Also writes `asset-catalog.json`: the multiplayer route for each file GUID that the loaded-cache catalog gives to a campaign-only route of a renamed asset (`--catalog-only` for that file alone). |
| `scripts/frosty-capture-compare.py <baseline collection> <new collection> <out.json> [--baseline-catalog <dir>]` | Update check: catalog added/removed/GUID/size/SHA-1 changes and raw SHA-256 changes by area. Re-hashes every compared raw file on disk against `raw-status.jsonl`. Lists baseline routes missing from the new capture (and the reverse), new failures and files that do not match their recorded hash, and exits 1 when coverage is incomplete. `--baseline-catalog` takes the baseline catalog from another folder (a rebuilt-cache catalog beside a loaded-cache raw capture). |
| `scripts/frosty-registry-diff.py <old collection> <new collection> --old-descriptors --new-descriptors [--old-extra/--new-extra <capture folder>] --out <tsv>` | Update guide Stage 7: named-row diff of every tweakable registry (files under `Tweakables`, plus `GRX_*`, `MUT_*`, `MutatorDatabase*` anywhere). Matches rows by `Field_0c59fa06`, compares decoded values with boxed values resolved and in-file references by row name, so layout-only changes do not show. Flags REDSEC rows instead of dropping them. |
| `scripts/frosty-equipment-list-diff.py <old collection> <new collection> --old-descriptors --new-descriptors [--old-extra/--new-extra <capture folder>] --out <tsv>` | Update guide Stage 7 availability census (10 November 2026): for every `Equipment_*` list under `Common/Hardware/Weapons`, the `Attachment_*` files of the same weapon folder it imports, by file GUID, folder case ignored; writes removed and added rows. A removal takes an attachment out of the game while its record, ability binding and kill-switch row stay. On 2.1.1.0 to 2.1.2.0: 77 lists, 3 removed (DRS-IAR Synthetic Tip, Interdictor DLC Bolt, NSW4 Harris bipod), 265 added. |
| `scripts/frosty-sight-diff.py export <name> --build <build> --meshes <list>` and `compare <old folder> <new folder> --out <tsv> [--old-index --new-index --old-descriptors --new-descriptors]` | Update guide Stage 0, 2 and 7 (18 November 2026): the sight list. Lens blocks, reticle textures and sight meshes are resources, so no capture or change list covers them, and the weapon list leaves out `MD_*` files. `export` runs `export-res` and `export-textures` under the capture lock after `guard` and writes `builds\<build>\reports\<name>\`: `sight-files.tsv` (SHA-256 of every 1P lens-block depot, reticle and FLIR texture, and the MeshSet header resource and meta of every listed mesh; the vertex chunks are not read, so no mesh is exported), `sight-values.tsv` (decoded lens-block parameters), `texture-list.txt`, `mesh-list.txt`; the raw dumps are deleted unless `--keep-raw`. A lens block is a shader block with a `T_RET*` or `T_RE_*` texture; skin variants are left out. `compare` writes added, removed and changed rows in three sections: `file`, `lens` and, with the index and descriptor arguments of the weapon list, `eye` (MD.Sight.Main per part record of each changed `MD_*` file). **Controls:** two exports of 2.1.2.0 (`sight-files-2026-11-18`, `sight-files-check-2026-11-18`) give no rows, and their hashes equal the 17 November dumps (1,236 mesh files, 84 texture files); on the 2.1.1.0 to 2.1.2.0 indexes `eye` lists the PA-SL 2.50x (`dpf_wepatt_midzoom_pac25`) added on 64 weapons and three changed iron-sight eye heights (Devgru, MRGGS twice). The `file` and `lens` sections have not been run across two builds yet: 2.1.2.0 (`sight-files-2026-11-18`) is the first build with a folder. |
| `scripts/frosty-update-extras.py --old <builds/old> --new <builds/new> --out <report.md>` | Update guide Stage 8 (8 December 2026): what else changed outside the weapon lists. From the two catalogs: player-facing files outside weapons whose hash changed, by folder group, and every one that shrank. From the new capture: attachment menu records sharing one key set with different in-game names. No Frosty. On 2.1.2.5 to 2.1.3.0: 4,696 files in 197 groups, 183 shrank, one record pair (M39 EMR). |
| `scripts/frosty-hotfix-check.py <old collection> <new collection> --out-dir <dir> --old-descriptors --new-descriptors [--old-extra] [--new-extra] [--old-catalog] [--new-catalog] [--route-list]` | Update guide Stage 1 addition (L4059, 30 October): runs `frosty-registry-diff.py` over every `GRX_*`, `KST_*`, `MUT_*` and `Tweakables` file and `frosty-mutator-values.py`, then diffs the two catalogs filtered to the gameplay path shape; exits non-zero when anything gameplay changed. Run it on every `guard` failure before deciding hotfix or new build. Mode files and level gameplay layers (`Gamemodes/`, `_Layers_Gameplay/`) are their own group, `modes-levels` (17 December 2026), and the watched-mutator read takes the old collection's loaded-cache catalog. On the 15 and 22 October hotfixes it flags only `SimEx_BR_ApplyProgressionWeapon` (REDSEC); on 2.1.3.1 only the Vegas Strip and Area 51 `Gameplay` layers; on 1.4.3.5 to 2.1.1.0 it flags the six XP-cap mutators and 6,651 registry rows, byte-identical to the 14 October `registry-diff.tsv`. Compare against a rebuilt-cache catalog: a loaded-cache old catalog shows 243 false "added" gameplay paths. The gameplay-shape route list for 2.1.1.0 (41,196 routes: all of `Common/Gameplay` and `Common/Hardware` except cosmetics, `GameSetup/Tweakables`, UI metadata, affectors, 36 material grids listed for `frosty-material-grid-inventory.py` only, the 315 expression-graph sources; holds all 283 changed-not-captured 2.1.1.0 assets) is `builds/2.1.1.0/capture/raw-routes-gameplay-shape-2026-10-30.txt` (beside it, `expression-graph-resource-ids.txt` lists the 304 compiled-body resource IDs of the 315 expression-graph sources for `--resource-ids-file`, L4057); 18 registries in it (`GRX_WeaponsTemp`, `TweakableRefsData`, 15 `MUT_*`) have never been captured. |
| `scripts/frosty-mutator-values.py <collection ...> --descriptors <file ...>` | Update guide Stage 1 step 5: default / min / max of the watched `MutatorDatabase_CH1` settings (the `WATCHED` list; the 2.1.1.0 XP caps), one column per collection. |
| `scripts/frosty-ui-text.py <raw .ebx ...> [--build] [--strings] [--descriptors] [--catalog] [--out]` | One row per UI metadata object with its text resolved against `fs_us_loc` and imports resolved to catalog paths ([UI text](UI_TEXT.md)). Strings, descriptors and catalogs come from the open build unless `--build` names another. |
| `scripts/frosty-collect-raw.ps1` (site repo) | Optional routes-file raw set, without object decoding, plus a small `capture-identity.json` (Head, SDK version). The full catalog (about 110 MB) is written only with `-Catalog`: use it for build and hotfix captures. Use a new output directory per capture. |
| `scripts/frosty-raw-assets.ps1` | Raw dump of specific routes (routes in its header; has a size limit). |
| `scripts/frosty-material-grid-inventory.py --descriptors <SharedTypeDescriptors.ebx> --class-guids FrostyPlugin/Sdk/ClassGuids.txt --grid <raw .ebx> --out <json>` | Bounded, safe reader for material grids. Ran on both 1.4.3.0 grids. |
| `site-scripts/frosty-hit-zones.py` | Reads raw grids with `SharedTypeDescriptors.ebx`. |
| `site-scripts/frosty-ebx-decode.py` | SDK-independent RIFF EBX decoder (below). |
| `scripts/frosty-level-links.py --catalog <asset-catalog.json> --decoded <json ...> --map <MP_Level ...> [--mode-layer MP_Operations]` | Sector membership on a map (12 December 2026). Reads the links in the map's decoded `_Layers_Gameplay/Gameplay` file and prints each sector the mode includes, the objects linked under it, the mode-layer objects under no sector or with no link, and each mode node's sector list in link order, very likely the play order; a list not in front-line order (from the attackers' first sector, the one with the most insertions, each next one the nearest remaining by capture points) prints OUT OF ORDER and exits 1 (17 December 2026: flags Vegas Strip and Area 51 on the 8 December files, passes them after the hotfix and passes Contaminated and Hagental Base) ([Data graph](DATA_GRAPH.md#level-layers-where-object-links-are-stored-12-december-2026)). Needs the `Gameplay` file, the mode layer, `Breakthrough/Breakthrough0` and their schematics decoded with `frosty-ebx-decode.py`. Run on four maps of 2.1.3.0 only. |
| `scripts/frosty-catalog-files.py <asset-catalog.json> <folder>` | Writes `ebx_manifest.txt`, `ebx_manifest.csv` and `ebx_directories.txt` for a build (`--check` compares). |

### Single-player packages inside weapon files (8 December 2026)

A multiplayer weapon file can hold campaign-only packages. Before counting any value from a `_WB` file as a multiplayer value, check the package it sits in: a package object (`Class_897c99a7`) whose unlock list (`Field_819acc98`) holds one of the three single-player owner selectors is campaign content.

| Selector | Owner | Weapon files holding it on 2.1.3.0 |
|---|---|---|
| `7672760d-2f20-455c-a08b-32f76a8484a1` | Player | 10 |
| `6d45cd64-1cce-4736-8d81-b2b8a03eef5a` | Enemy | 11 |
| `e67ab0f5-fb2e-40b6-8e8b-689bc69bbeaf` | Squad | 7 |

A modifier reached only through such a package does not act in multiplayer. Example: the SVK-8.6 file names a sniper lens flare, but only in an Enemy package beside `PD_SP_Enemy_.338LapuaMagnum_Semi` (L4129, first read as a multiplayer glint and corrected). A census over weapon files states how many of its hits sit in these packages and leaves them out of the count.

### Two reading rules for research (8 December 2026)

- **Look a hash up before calling it unnamed:** the class-name bridge (`<datamining>\reports\weapon-analyzer-research\2026-12-07-older-game-names\bf6-class-guid-bridge.tsv`) and the field-order proposals (`2026-12-07-field-order-test\proposals.tsv`). A class name from the bridge is firm; a field name is a hypothesis, and "the values fit" is not support.
- **Read the previous build before calling something new.** A single reading with no comparison and no control is a first reading.

## SDK and decoding

### Separate cache-variant index

The external index of selected and alternate cache captures records raw identities,
objects, complete EBX import tables and references. The [335-pair receipt](../../reference-data/provenance/frosty-audit-cache-variants-index-2026-09-23.json)
pins its decoder, database and summary hashes. Native cache-record selection
and alternate dependency semantics remain unresolved. Use this index for a specific
Analyzer question; capture coverage alone is not a reason to expand the graph.

### Exhaustive audit coverage ledger

The external 1.4.3.0 audit ledger is under `reports/exhaustive-audit-2026-09-23/` of that
build. It records every catalog row, captured source variant, raw/descriptor hash, header
import, decoded object body and reference location. Source capture, structural decoding,
semantic review and active gameplay behavior are separate states. Prior findings count
only as field-specific evidence. Uncatalogued GUIDs stay in the import table;
reachability is not resolved dependency closure.

The active continuation is `coverage-decoder-v5.sqlite`; the original, working, v2,
v3 and v4 databases preserve earlier states. V3 adds two validated empty boxed arrays;
v4 adds 34 more from the next capture layer. V5 refreshes one capture with two
validated count-one boxed structures. The ledger records `decoder_sha256` per
capture because unchanged bodies retain their original reader while 919 affected
captures use the reviewed delegate/boxed reader.

The [accepted skin receipt](../../reference-data/provenance/frosty-audit-skin-validation-2026-09-23.json)
checks 19,334 catalog assets and four unknown GUID targets. It supports 16,103
cosmetic exclusions; 3,231 known unresolved roles remain candidates. The 34
functional-retain labels follow the named `Camo_SPO` slot. The cosmetic census checks
3,765 assets and 923 assignment roots. Nested layout warnings remain in both.

The raw collector's `-BundleRoutesFile` accepts exact EBX routes and writes
`bundle-status.jsonl`. It records bundle IDs, SDK types, blueprint routes and super
bundles without exporting object bodies. Run it with Windows PowerShell
(`powershell.exe`), as required by Frosty's .NET Framework assemblies.
The [weapon package receipt](../../reference-data/provenance/frosty-audit-weapon-bundle-context-2026-09-23.json)
pins the cache, reader and nine SDK comparison rows.

`-CacheVariantRequestsFile` uses `frosty-capture-cache-variants.ps1` to reconstruct
temporary SDK entries at exact cache offsets. It checks the cache hash before and
after extraction, matches each requested record identity, and writes distinct
GUID/SHA1/offset paths with raw SHA-256 values. It does not register these entries
or change the SDK's selected GUID records. Keep variant evidence outside the
effective-catalog ledger. The [three-pair pilot](../../reference-data/provenance/frosty-audit-cache-variant-pilot-2026-09-23.json)
matches all selected controls to prior raw captures and verifies different raw
bytes in all three skipped records. Native record selection remains unresolved.
The [next seven modifier pairs](../../reference-data/provenance/frosty-audit-cache-variant-modifiers-2026-09-23.json)
also match their selected controls. Four pairs have different object layout-key
sequences despite matching class-hash sequences. Preserve layout keys and raw
identities when comparing variants.

`-ResourceMetadataOnly` with `-ResourceIdsFile` writes `resource-metadata.jsonl`
without reading resource bodies. Its `metadata-only` status must not count as a
raw capture. The [current candidate census](../../reference-data/provenance/frosty-audit-candidate-resource-metadata-2026-09-23.json)
resolves all 12,086 nonzero resource IDs. All 1,297 expression resources now have
raw bodies: the original 22 plus [1,275 additional captures](../../reference-data/provenance/frosty-audit-candidate-expression-resources-2026-09-23.json).
The original [22-body identity census](../../reference-data/provenance/frosty-audit-expression-resources-census-2026-09-23.json)
finds 14 distinct byte payloads. These counts do not decode the expression grammar
or establish runtime use. The [full corpus check](../../reference-data/provenance/frosty-audit-expression-structure-validation-2026-09-23.json)
finds 1,111 distinct payloads across all 1,297 IDs. Fixed preamble values are
verified, but the proposed section boundary at word offset 32 remains unproven.
Two functional SimEx caller references match fresh EBX decoding; their release
captures and the hotfix resource captures are not same-Head pairs.
Texture, mesh, physics and animation resource types alone
do not establish a cosmetic exclusion.
The [animation-reference review](../../reference-data/provenance/frosty-audit-animation-resource-scope-validation-2026-09-23.json)
checks all 40 animation resource IDs against fresh caller-body decodes and 257
incoming EBX import rows. All remain scope-ambiguous; no animation bodies were
exported for that review. Mode-like directory names do not prove exclusive use.

The [structural snapshot](../../reference-data/provenance/frosty-audit-coverage-2026-09-23.json)
and [capture receipt](../../reference-data/provenance/frosty-audit-capture-2026-09-23.json)
record the first exhaustive-audit checkpoint. Later checkpoint counts are in the
`b3040e7` version of the research queue; current work is in the
[queue](../working/FROSTY_RESEARCH_QUEUE.md).

### SDK strings file

`FrostyToolsuite-battlefield6/FrostyPlugin/Sdk/Bf6-Strings.txt` lists engine type
names with their member lists (a type hash line, a member count, then the members)
and enum values in declaration order. Use it for candidate member names and enum
order, for example `FireLogicType` and `BoltActionData`. Its hashes are not the
`Field_` hashes in decoded EBX, so it does not map a hash to a name; confirm a name
with values or structure. The engine lists can be older than BF6: `BoltActionData`
has ten members there and sixteen fields in BF6.

### Descriptor reader

The exhaustive pass added eight-byte delegate type references to the shared reader.
The [review](../../reference-data/provenance/frosty-audit-delegate-review-2026-09-23.json)
checks 8,601 fields in 102 captured variants against raw bytes and confirms unchanged
surrounding object data. The full type GUID table must be retained: delegate references
can address entries beyond the layout-signature table. These are type identities,
not executable delegate bodies. Original layout warnings remain.

The [boxed-value validation](../../reference-data/provenance/frosty-audit-boxed-validation-2026-09-23.json)
checks 903 captures against the prior reader. It recovers 25,283 values and 789 null
references without changing other fields. Boxed headers consume 16 bytes. Their
struct indices address the asset-local type table; nested descriptor fields retain
the ordinary global-index context. The reader preserves type/offset metadata and
restores the cursor after each value. Unknown types/categories, invalid bounds,
missing rows and excessive nesting remain unresolved. Missing rows are deliberately
not collapsed to null, although the SDK returns its default null value.
The [empty-array follow-up](../../reference-data/provenance/frosty-audit-empty-boxed-arrays-2026-09-23.json)
checks all 1,299 captured bodies with boxed values. Exactly two values change to
empty arrays; no other fields change. Both point to the ordinary empty-array
sentinel and have a zero element count. The reader accepts only these validated
integer/struct forms. The [layer 4 follow-up](../../reference-data/provenance/frosty-audit-empty-boxed-arrays-layer4-2026-09-23.json)
compares all 1,818 boxed-bearing captures and validates 34 more empty defaults in nine
files: 33 float arrays and one unsigned-integer array. No other values change.
Those checks covered empty arrays only.

The [populated-array validation](../../reference-data/provenance/frosty-audit-populated-boxed-array-validation-2026-09-23.json)
compares 2,818 boxed-bearing captured bodies. Two values in
`WorldIconTrackingQueryGraph` now decode as complete count-one local structures;
the containing object also gains a propagated layout warning. The other 2,817
bodies are unchanged. Raw import/pointer fixups and ordinary EBXX rows confirm the
64-byte layout. A first-field-only read would miss the field offset and the other
structure members. The reader requires matching offset, count, hash, type and local
class reference, valid alignment and bounds. It retains layout warnings and rejects
unvalidated counts and element types. Twenty focused tests pass. This is serialized
layout evidence; native field meaning and multi-element stride remain unverified. The shared
ordinary-array reader still lacks a complete EBXD span check for nested members;
this current-corpus validation is not a malformed-input bounds guarantee.

A single-selector match between an underbarrel action and a parent WB part does not
establish full part activation, and package labels do not change scope dispositions.

The [registry binding report](../../reference-data/provenance/frosty-audit-registry-bindings-2026-09-23.json)
records 16,889 equal scalar pairs and all other outcomes for the GS/WB fields of the 64
candidate roots. It names serialized fields without assuming runtime formulas.

The raw collector also accepts `-ResourceIdsFile <list>` for exact 16-digit
resource IDs. It uses the existing read-only SDK path, enforces the byte limit,
rejects modified entries and existing outputs, and records resource type, metadata,
record SHA1 and raw SHA-256 in `resource-status.jsonl`. The [first core-weapon
resource receipt](../../reference-data/provenance/frosty-audit-core-resources-2026-09-23.json)
captures 22 `SerializedExpressionNodeGraph` resources (367,552 bytes). The
[four-sample format review and parent validation](../../reference-data/provenance/frosty-audit-expression-resources-validation-2026-09-23.json)
confirm generic SDK resource handling and repeatable byte prefixes, but establish
no body grammar or operation meanings. The local SDK source has no located reader
for this format. A reader/specification or independently validated structural
evidence is needed. Embedded asset-like strings are not automatically active
runtime imports or evidence that named source files survive in the current catalog.

**Type identity.** A RIFF EBX file names each top-level object by a class GUID: the type
GUID's last 12 bytes plus a 4-byte layout signature. `EbxReaderRiff` looks that GUID up
in the local `BF6SDK.dll`. A layout change moves the signature and the GUID, so a stale
SDK cannot resolve the object, and the exporter writes
`<!-- Object could not be loaded (unknown type) -->`. The class name hash (for example
`Class_535682be`) does not change.

**`SharedTypeDescriptors.ebx` is the authority.** It ships with the game, is rewritten in
the runtime folder when the cache rebuilds, and holds every class size, alignment, field
offset, field type and field-name hash. Keep a copy per build; the old one cannot be
recovered after an update.

**1.4.2.5 → 1.4.3.0.** 9,470 → 9,513 type keys, 108 new: 13 signature-only moves, 69 real
layout changes, 26 new type names. 341 of 835 exported assets lost at least one object in
Frosty, including every attachment `AD_*` (`Class_535682be`) and every `Aim_*_PiP`.

**Do not patch Frosty to fall back to the type name.** For the changed layouts, the stale
SDK offsets then give plausible wrong values with no error.

**We cannot regenerate the SDK.** Generation reads the running game process, and EA
anticheat blocks it. The installed `BF6SDK.dll` (30 August 2026, version stamp 4414275)
stays as it is. HarGabt's `battlefield6` branch sometimes publishes a newer one.

**An SDK drops fields it does not know.** Frosty takes offsets from the build's
descriptors for the layout the file names, but skips any field missing from the SDK class,
with no marker in the XML. Some SDK types list two layout GUIDs with one field set, so a
type can resolve and still lose fields.

**HarGabt's 10 December 2026 SDK is not installed.** It is stamped 1114766, the same head
as the 17 December 2.1.3.0 client (branch commit `299ac5ab`, SHA-256 `5bf2a3ec…8d2e`).
Both SDKs were compared with that client's descriptors over the 43,805 raw assets in
`builds\2.1.3.0\capture\collection\raw` on 23 December 2026. The counts cover top-level
objects only, not nested structures, and come from type tables, not a Frosty export:

| Assets with | Installed SDK | 10 December SDK |
|---|---|---|
| An object that does not resolve | 4,874 | 2,761 |
| A resolved object with fields missing from the SDK | 8,251 | 103 |
| Either problem | 12,327 | 2,863 |
| Either problem, `Common/Hardware/Weapons` (26,763 assets) | 7,387 | 747 |
| An unresolved object, `AD_*` (1,107 assets) | 345 | 762 |
| An unresolved object, `Aim_*` (59 assets) | 56 | 3 |

- 6,198 of the 8,251 assets with missing fields use one type, `Class_a9b2eb87`.
- The new SDK has one layout per type, and the game still ships files in older layouts, so
  2,173 assets that fully resolve with the installed SDK do not with the new one.
- It adds no readable type or field names.
- Merging the two is not worthwhile: 985 assets have a problem under both, and the
  descriptors already hold every type key these assets use, which the decoder below reads.
- It is useful only for browsing in the Frosty Editor, in a separate copy of the runtime.

The official Frosty 1.0.6.4 beta 1 (CadeEvs, 23 December 2026) has no BF6 profile. Do not
merge HarGabt's December code changes wholesale: one drops an asset from the list when two
share a GUID, which would break catalog comparisons with older builds.

**Use `site-scripts/frosty-ebx-decode.py`.** It decodes RIFF EBX with the build's own
descriptors and writes a JSON tree with the same `Class_`/`Field_` names as the XML.

- **Field encoding** (for changes to the reader): the descriptor stores `flags` as the raw
  u16 shifted right by one (`FrostySdk.EbxField.Type`). `DebugType = (flags >> 4) & 0x1F`,
  `DebugCategory = flags & 0xF`; category 4 is an array whose element type is the field's
  own `DebugType`. Read fields at `objectStart + field.offset`, not in sequence. An array
  field holds a relative offset: `resolved = fieldPos - dataStart + value`, matched against
  the EBXX table; the array is empty when the value is 0 or resolves to
  `arraysOffset + 0x10`.
- **Validation.** On 400 random 1.4.2.5 assets against Frosty XML: 234 identical, 151
  supersets (fields the SDK class drops), 14 disagreements, 0 failures. All 14 are type
  names with more than one layout; the reader follows the layout the asset declares.
  Such objects, and objects that contain them, are tagged `$layoutAmbiguous` and are
  provisional. All 27 saved PiP comparisons are provisional.
- **Hashes.** The catalog's Frosty record `sha1` is not proof of content: 142 assets in
  1.4.3.0 kept their record SHA1 but had a different raw stream. Compare a recomputed raw
  SHA-256. Compare hashes only within one format (raw EBX or XML).

The [23 September layout review](../../reference-data/provenance/frosty-layout-review-2026-09-23.json)
clarifies the warning: the release descriptor set has 9,513 unique type keys and
803 repeated name hashes. The decoder selects by the asset type key and explicit
nested `classRef`, not by name. The M4A1 chain selects indices 515 and 539 exactly.
The duplicate-name warning is conservative. Keep it: the earlier 14 XML mismatch
cases have no itemized paths/field differences in the saved summary, so their cause
was not audited individually. This review does not clear PiP or weapon layout limits.

A [bounded PiP comparison](../../reference-data/provenance/frosty-pip-review-2026-09-23.json)
re-decoded `Aim_03x50_PiP` with each build's own descriptors. Object 1 starts at
byte 104 in both captures. Its selected layout grows from 168 to 176 bytes and
adds `Field_0d48404d` at relative offset 32; the prior array field moves from
offset 32 to 40. All shared decoded values match. Exact type keys and nested
class references make this comparison reproducible. The root and three nested
`Class_f55e66db` blocks still have conservative layout warnings; their semantics
remain provisional. This is one asset pair, not proof that every PiP asset or
its gameplay behavior is unchanged.

## Export coverage (1.4.2.5)

For the later 1.4.3.0 [research inventory](../../reference-data/provenance/frosty-research-inventory-2026-09-23.json),
`scripts/frosty-research-inventory.py` checks a bounded set of gameplay-style weapon
names against raw captures and the XML overlay. All 6,659 candidates have at least
one captured representation. The pass excludes 3,040 art/charm routes by path. It
does not establish valid decoding, active multiplayer use, or recursive closure;
other asset names and categories remain outside that test. Its 23,975 unique raw
routes combine three capture directories and are not a replacement collection
manifest. The script also extracts selected timing fields from 63 weapon blueprints
without writing production data. Give it a new output filename on each run.

The bounded follow-up readers `frosty-idle-duration.py`, `frosty-zeroing-review.py`
and `frosty-spotting-review.py` are in `scripts/`. They record source hashes and
exact object/field references, and require a new output path. The spotting reader
checks all 13 captured Subsonic packages for both spotting imports and keeps fresh
hotfix expressions separate from release operands. These reports establish source
configuration; they do not supply native equations or active mode settings.

- The catalog lists 48,940 routes under `Common/Hardware/Weapons`,
  `Common/Hardware/Common/Arrays`, `Common/GameSetup/Tweakables` and
  `Common/GameSetup/GameConfigurations`; 26,086 are exported. Of the 22,854 missing,
  22,761 are art, texture, skin, VFX, audio or UI. No `_WB`, `GS_`, `Attachment_`,
  `U_PRG_`, `U_ATT_`, `WPM_`, `PD_`, array or tweakable route is missing. `Game/` and
  gadgets were not checked.
- The blanket export has 36,658 XML files; 6,978 are watchlist assets.
- Research exports added on 14 September: 1,002 attachment UI descriptors, 7 weapon UI
  metadata assets, `UIPlayerAbilityDescriptionMetadata` and the strings TSV. Export
  status files are in `_support/export-status`.
- **Not in the XML tree:** level material grids (raw EBX), localized strings (binary
  chunks), `SoldierMotionMachine` (export timed out) and native runtime equations.

## Per-build collection rules

- Use a separate directory for each verified build. Store raw EBX, XML, the matching
  `SharedTypeDescriptors.ebx`, tool and SDK identity and export results there.
- Write a `collection-manifest.json` per build that follows
  [collection-manifest.schema.json](../../reference-data/frosty/collection-manifest.schema.json).
  It separates successful, failed, skipped and missing exports. Do not present a partial
  result as a complete snapshot.
- Record the build evidence (executable hash, Frosty archive head) and tool hashes. A patch
  label alone does not verify a build.
- Follow relevant external references with a visited set. For Analyzer research,
  require a link to a modeled or proposed stat before expanding a dependency. Record missing targets,
  GUID-only references and assets that could not be decoded.
- A changed raw hash alone does not prove a stat change. Compare decoded fields with
  matching decoder versions.

| Build | Collection | Status |
|---|---|---|
| 1.4.2.5 | `builds/1.4.2.5/capture/collection/collection-manifest.json` | Partial; 23,557 raw captures, 464,499-path catalog. Archive head `4420709` differs from SDK `4414275`. |
| 1.4.3.0 | `builds/1.4.3.0/capture/collection/collection-manifest.json` | Partial; 23,709 asset rows, schema-valid, 24,565 files re-verified by hash. Archive head `4892017`. |
| 1.4.3.5 | `builds/1.4.3.5/capture/collection/raw-status.jsonl`; extended pre-update capture in `builds/1.4.3.5/capture/pre-update-60769-2026-10-12/` | Partial; 23,554 of 23,557 routes (30 September, archive head `4909002`). The 12 October pre-update capture holds 31,981 of the extended 31,984-route list (client 1.0.443.60769, head `4909067`). |
| 2.1.1.0 | `builds/2.1.1.0/capture/collection/raw-status.jsonl` | Partial; 31,432 of the 31,984 routes (13 October, archive head `5382784`). Season 5 additions are in the `reports/season5-*-2026-10-13/raw` captures ([2.1.1.0 checklist](../updates/2.1.1.0-checklist.md), Stage 2). |

The 1.4.3.0 capture reuses the 1.4.2.5 route list, adds the 12 assets the update
introduced and 152 dependency routes. Animation routes, `_af/` tag collections, decal
textures and `.physics` assets are excluded on purpose. The full record is the
[1.4.3.0 update plan](../archive/FROSTY_1.4.3.0_UPDATE_PLAN.md).

## Generators and checks after an update

Selector graph on 2.1.1.0 (L4065B, 30 October): `builds/2.1.1.0/xml` is empty, so `frosty-configuration.py` runs in raw mode (`--raw --descriptors --catalog`, 69 weapons, 3,656 records). For the 63 launch weapons the 2.1.1.0 raw graph has 3,399 records against 3,308 on 1.4.3.5 raw (9 changed branches, 91 added: 48 DD Vertical, 36 Actuated Module, 6 polymer links, 1 Desert Tech HTI) and against the retained 1.4.3.0 XML build 11 changed, 91 added, 1 removed. `--include-optics` needed `U_WPM_SCP_FML19`, and the HK433 `WPM_ERG_MatchTrigger_W15` package was absent; both were captured on 30 October (`builds/2.1.1.0/reports/missing-attachments-2026-10-30`; `WPM_MAG_100Cpt1_PKM_W05` is not in the catalog, only its `U_` selector). Optic render FOV: 0 values changed on the 157 shared optic and weapon files; the FML19 thermal is new at FOV 55; the Elcan DR pair `Field_149939ab` / `Field_e9129d03` went 1.0005 to 0.55 with the FOV unchanged.

Which source each generator reads (L4058, 30 October): `frosty-barrel-ads.py`, `frosty-attachment-handling.py` (base indices from `GRX_Weapons`, effects from files), `frosty-attachment-effects.py` and `frosty-ammo.py` read owner files (the last with registry rows first); `frosty-hit-zones.py` and the handling base indices read the registry. On 2.1.1.0 registry and file agree on every site-weapon row, so the choice has no effect today; a registry-against-file assertion for `frosty-configuration.py` (fails when any of the 15,879 site-weapon pairs differs as float32) is designed in the run folder `2026-10-30-review-gaps/L4058/assertion-proposal.md` and waits for the operator.

Run the consumer for each evidence source on the new export and compare with the dated
baseline. The `frosty-*` generators below also run on the raw capture with no XML export:
see [raw mode](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/MAINTENANCE.md#raw-mode).

| Area | Command or check | Baseline |
|---|---|---|
| Precision tables | `python scripts/frosty-precision-tables.py --root "<xml root>" --out reference-data/provenance/frosty-precision-tables-<date>.json`, then `node scripts/frosty-precision-check.mjs` | `frosty-precision-tables-2026-09-14.json` |
| Hit zones | `scripts/frosty-raw-assets.ps1`, then `site-scripts/frosty-hit-zones.py` | `frosty-hit-zones-2026-09-15.json` |
| Tooltips and optics | `site-scripts/frosty-attachment-tooltips.py` with a new dated `--optic-mapping-json` (see [UI text](UI_TEXT.md)) | `frosty-optic-category-mapping-2026-09-15.json` |
| Optic render FOV and iron-sight zoom | Method in [Attachments](ATTACHMENTS.md#optic-render-fov-and-zoom) | `frosty-optic-render-fov-2026-09-16.json` |
| Weapon display names | [UI text](UI_TEXT.md) | `frosty-weapon-display-names-2026-09-13.json` |
| Handling, barrel ADS | `site-scripts/frosty-attachment-handling.py`, `site-scripts/frosty-barrel-ads.py` | The matching `*-generated.json` reports |
| Slots and prerequisites | `site-scripts/frosty-attachment-compatibility.py` ([maintenance command](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/MAINTENANCE.md#regenerate-attachment-modifiers)) | `frosty-attachment-compatibility.json` |
| Arrays, damage, draw time, spread | `node --test scripts/source-arrays.test.mjs scripts/damage.test.mjs scripts/draw-time.test.mjs scripts/spread-distribution.test.mjs` | `frosty-array-review-2026-09-09.json`, `frosty-damage-curve-review-2026-09-13.json`, `frosty-draw-time-2026-09-09.json` |
| New or recategorized vehicles | Capture the four `Persistence/StatCategories` routes named in `scripts/frosty-vehicle-archetypes.py` with `frosty-capture.py`, then `python scripts/frosty-vehicle-archetypes.py --capture-dir "<capture folder>" --descriptors "<current SharedTypeDescriptors.ebx>" --out "<new json>" --compare reference-data/frosty/vehicle-archetypes.json`. Exit 1 lists added, removed or changed ids; replace the baseline and pass the new file to the KDM rankings bot ([Vehicles](VEHICLES.md), L3306). | `reference-data/frosty/vehicle-archetypes.json` |
| Visual recoil values (not modelled on the site) | `python scripts/frosty-visual-recoil-census.py --raw "<capture>/collection/raw" --raw "<capture>/collection-fresh-cache/raw" --descriptors "<current SharedTypeDescriptors.ebx>" --out "<new json>" --compare reference-data/frosty/visual-recoil-census.json`. Records every kick-animation modifier object (`Class_bfd4f199`, `Class_daaa7328`), each weapon's three camera recoil fields and every `GCR_*` object under `Common/Hardware/Weapons`. Exit 1 lists objects added or removed and fields changed; record them in the update checklist and replace the baseline. The base firing animation per weapon is not covered. Checked on 10 November 2026: 2.1.1.0 against 2.1.2.0 gives the 28 Aftermarket Buffer field changes (checklist T1). | `reference-data/frosty/visual-recoil-census.json` |
| Stored values for every vehicle, gadget and vehicle equipment stat entry (L3307) | `python scripts/frosty-roster-values.py --build-dir "<builds\X>" --descriptors "<SharedTypeDescriptors.ebx>" --name-joins reference-data/frosty/roster-registry-name-joins.json --names reference-data/frosty/roster-display-names.json --out-dir "<new folder>"`, then `python scripts/frosty-raw-check.py --manifest "<new folder>\raw-check-manifest.json" --out "<new folder>\raw-checks.json"`. See `docs/working/ROSTER_VALUES.md` (L3307). | `reference-data/frosty/roster-values.json` (copy of `roster-compact.json`) |
| Watchlist (historical) | `python scripts/frosty-watchlist-merge.py --datamining "<datamining root>"` (dry run; add `--write`). Seeded the watchlist for the 1.4.3.0 update and is not part of the update flow; do not re-run it. Its `interdictor-1.4.3.0` evidence file now lives only in the Weapon Analyzer repo (`docs/archive/`), so a re-run fails on the missing file. | `reference-data/frosty/asset-watchlist.json` |

### Recorded primary scalar scan

`python scripts/frosty-primary-field-scan.py --help` describes a read-only scan
of recorded route/object pairs with explicit build identity and scalar paths.
It verifies descriptor/raw hashes, float32 types, offsets and decoded values.
`--plan` also accepts per-record build identities, Boolean/Int32 fields, expected values
and recorded offsets/bytes; keep each build in a separate external output.
Float checks account for the decoder's six-decimal display rounding; raw bytes
and expected values retain their separate checks.
`--heat-site-mapping` adds conditional RPM/magazine arithmetic; labels require
independent naming evidence. Use a new external `--out`; existing files are refused.
[L36](../../reference-data/provenance/frosty-2026-09-24-L36-primary-heat-scope.json)
records the exact arguments and comparison with the earlier scan.

### Research reproduction methods

- `frosty-registry-association.py --manifest`: extends the registry audit with
  declared owner anchors, raw scalar offsets and bounded linked-group checks.
  Each receipt pins its manifest. Exported child GUIDs come from the 16 raw bytes
  before the object start; fields-only body dictionaries do not contain GUID
  metadata, so a null from such a lookup does not show that the raw GUID is absent.
- `frosty-selected-chain-check.py`: checks declared object paths, selected imports
  and raw bytes against exact build/hash identities; `localized_text` links a decoded
  StringId to a hash-pinned TSV entry; `localized_missing` checks that an exact
  decoded StringId has zero matches in that table only. The external plan records
  expected source facts; unresolved runtime and specialized checks remain explicit.
- `frosty-reference.py`: `vectors` compares declared Boolean fields in the
  read-only ledger; `controls` raw-checks the recorded bolt controls;
  `trace-array` verifies imported file/object GUIDs at raw array offsets.
  L1 and L12 receipts give exact build arguments and external comparison reports.
- `frosty-projectile-lifetime.py`: verifies exact projectile GUIDs, typed raw
  lifetimes and conditional site reachability; its Node helper calls the current
  site functions unchanged. L22/L25 inputs and comparisons remain external.

- `frosty-build-compare.py --manifest --out`: rehashes pinned raw files, catalogs
  and descriptors for two recorded builds, then compares the listed bytes.
  It checks catalog Heads and makes no whole-build or runtime claim.
  `--mode catalog-screen` instead compares declared route groups by nonzero
  asset-record SHA1, size and GUID; it pins catalogs, descriptors and route inputs.

- `frosty-simulation-summary.py --weapons ID,ID --out`: compares spread summaries
  with per-shot values for bare and software-reset loadouts. Pins the unchanged
  site modules/data; checks software consistency, not native gameplay.
- `frosty-projectile-lifetime.py --consistency --root --range-report
  --prior-site-check --out`: compares scalar/vector site travel times over the
  supported chart/view ranges; keeps configured lifetime sensitivity conditional.

- `frosty-projectile-lifetime.py --zeroing --root --weapons --out`: checks
  selected site ammo with other attachments at application defaults, across the
  five zero settings. Compares the current bracket with a wider bracket in the
  same trajectory model; records null-to-zero UI fallback, not native behavior.

- `frosty-recoil-integration.py --repo --source-details --source-details-sha256
  --dec-exp --time-exp --out`: compares the current decay helper with independent
  integration for selected source-checked aim groups. The scalar sequence is
  capped at base magazine size and does not reproduce the full recoil pattern.
  `--full-path --full-path-weapons m87a1 db12 --aim ads --seed 0` instead resolves
  reset attachments and compares actual pre-shot points with independent RK4,
  including finite delivery and paired cadence. The receipt pins raw checks and
  records step convergence; use a fresh external `--out` path.

- Site data precision audit (L107, 28 September 2026). Rule and criterion: a stored
  float is full precision when it parses to the source float32
  (`struct.unpack('<f', struct.pack('<f', site))[0] == source`); the shortest
  round-trip decimal counts (830.769 for 830.768982), integers must be equal, and a
  converted or derived value passes when it parses back to the same float32 after
  inverting the conversion or equals the formula on the float32 operands within
  float32 resolution (the audit's `sub-f32` class passes; `beyond-f32` fails).
  Method: enumerate every
  numeric leaf of `data/*.json`, join it to the site-input ledger by file and JSON
  pointer, compare the raw operand bytes the ledger row records (never its rounded
  `sourceValue`), re-decode arrays that carry only 6-decimal copies with an unrounded
  subclass of `frosty-ebx-decode.py`, and run controls first (one known violation and
  one known exact value). The scripts live in the external run folder and are pinned
  by SHA-256 in the
  [receipt](../../reference-data/provenance/frosty-2026-09-28-L107-precision-audit.json);
  the receipt also lists the 48 `frosty-raw-check.py` reads. Display impact is
  checked by driving `sim/` over every weapon and single selection with unmodified
  and patched copies of `data/`, and comparing the strings the UI formatters
  produce. Two couplings to remember when changing a stored value: the Fire Rate
  row looks the stored rpm up in `IN_GAME_RPM_BY_SYM` by `toFixed(8)` (a changed rpm
  needs its key migrated), and `tacRldOverrideMs` must stay an integer.

Use `python scripts/<name> --help` and the receipt arguments. Outputs require a
new external `--out` or `--report-dir`; existing output paths are refused.
These checks reproduce configured source facts, not native runtime behavior.

### Worker run helpers

Added 28 September 2026 for Codex worker runs. They check process, not meaning.

- `frosty-raw-check.py --path --offset --type [--expect]` (or `--manifest`):
  reads a typed little-endian value at a raw EBX offset and prints the path,
  file SHA-256, bytes and value; exits 1 when an expectation fails. Workers use
  it for every consequential operand.
- `frosty-worker.py crosswalk --run-root`: writes `weapon-crosswalk.json` (site
  ID, class, internal name, GS/WB/Ability raw paths and hashes) from the pinned
  roster, once per run.
- `frosty-worker.py check-site --pointer` and `assemble --lead-dir --sections
  --control-site`: confirm that a control's site value exists, then build
  `brief.txt` from the preamble, the chosen sections of
  `docs/working/frosty-worker-conventions.txt` and the lead's `lead.txt`.
  Assembly refuses a missing control value or an existing brief. In Git Bash, write
  pointers as `data/file.json#/path`: Git Bash rewrites `:/` into a Windows path
  (or set `MSYS_NO_PATHCONV=1`).
- `frosty-worker.py prior-work --terms`: searches topic pages, working docs,
  receipts and the generated lead index and site evidence for earlier work on the
  named assets before a lead is chosen.
- `frosty-worker.py review --lead-dir`: checks a result against the worker
  result schema (control, scope counts, raw checks, receipt keys, the draft
  receipt's `record`) and re-reads the control operand and two sampled operands
  from raw bytes. The lead still checks comparisons against the site's actual
  encoding.

### Run cleanup and push helpers

Added 30 September 2026 (moved from local agent skills so every agent uses one copy).

- `frosty-run-cleanup.py <run folder>` lists links, uncited `asset-catalog.json` copies and
  uncited files over 50 MB in a closed research run folder and writes `cleanup-plan.json`.
  `--apply` acts only on that reviewed plan, re-checking each link, size, hash and citation
  first. A failed citation search stops it. It refuses build `capture\`, `xml\` and toolchain
  folders.
- `repo-squash.py plan|apply|citations` performs the push-time squash in both repos'
  `CLAUDE.md` with `git commit-tree`, without touching the working tree. `apply` refuses a plan
  whose base is no longer `origin/<branch>`, whose groups are not exactly the unpushed commits
  in order, or that puts a site commit in a research group. Squashed messages carry the union
  of the member commits' `Co-Authored-By` trailers.

### Frosty records

Added 28 September 2026. `python scripts/frosty-records.py` (standard library only)
keeps one structured `record` per receipt, so a lead's title, status, assets and
site pointers live in one place instead of five hand-kept lists. Roots:
`--site-root`, `--research-root` (both default to the repo) and `--datamining-root`.

- `schema` prints the record header workers copy into `draft-receipt.json`.
  `check-receipt FILE` validates one draft (read-only); `frosty-worker.py review`
  runs the same check.
- `status` prints under 60 lines for orchestrators at run start: live leads,
  what awaits the operator, the latest closed leads, ledger drift and stale pointers.
- `check` exits 1 only on structural errors: every receipt parses and has exactly
  one record, each legacy sidecar hash matches its receipt (committed receipts are
  superseded, never edited), records follow the schema, and the generated files are
  byte-identical to a fresh `build`. Cross-document rules are warnings for now:
  stale or changed site pointers, lead titles and status changes, queue and
  proposal or capture-plan membership, binding disagreements and ledger drift.
  `--external` adds raw asset hashes and the ledger artifacts in BF6 Datamining.
- `build` regenerates `reference-data/frosty/asset-findings.json` (the frozen
  `asset-findings-base.json` plus `record.assets`), `lead-index.json`,
  `site-evidence.json` and the Closed leads table between the `<!-- generated -->`
  markers in `docs/archive/FROSTY_QUEUE_CLOSED.md`. Output is sorted and has no dates.
- `ledger-drift [--out F]` lists the data and sim files that differ from the pinned
  site-input ledger and, with the external JSONL, the changed, removed and new
  data leaves with their old review status.
- `new --kind decision --lead L67 ...` writes a skeleton decision record for a
  parked, duplicate or operator-decided lead.

The site-input ledger baseline is the newest `frosty-site-input-inventory-v*.json`
that lists a file as reviewed: data files are pinned by v4 (28 September, with its delta
ledger classifying the 1,739 leaves changed since v3), while sim files stay on the v3
baseline because v4 marks them `reviewed: false`. `frosty-site-input-inventory.py`
takes `--date` for the next inventory.

Receipts committed before this tool carry their record in
`reference-data/provenance/records-legacy.json`, keyed by file name with the receipt's
sha256 (CRLF read as LF, the form git stores, so a checkout's line endings do not
matter). New receipts embed a top-level `record`.
`binding` is `site` when a site file (`data/`, `sim/`, `ui/`, `scripts/*.mjs`) pins
the receipt's hash or names it by path, else `research`. Site pointers accept
`[key=value]*` to name every matching list element (`frosty-worker.py check-site`
does not). `frosty-records.py new` writes a skeleton record; `--searched` (repeat)
fills an exhausted lead's search list and `--asset path|format|sha256` (repeat) adds
assets whose question and conclusion start as `TODO`. `check` rejects any `TODO`
left in a record.

<!-- native-semantics:L1001:start -->
### Exact descriptor enum reader (L1001)

`python scripts/frosty-enum-meaning-reader.py --decoder site-scripts/frosty-ebx-decode.py --descriptors "<current SharedTypeDescriptors.ebx>" --self-check --control-manifest "<native-semantics run>/L1001/reader-control-manifest.json" --atlas "<atlas.json>" --out "<new output.json>"` validates current FireLogic raw controls and exact enum membership. Repeat `--atlas` for weapon, soldier and vehicle atlases. The descriptor is pinned to Head 4909002. Unknown enum members keep hashes; labels do not transfer across enum types. L1001 records the three-atlas application and zero new semantic names.
<!-- native-semantics:L1001:end -->

<!-- native-semantics:L1002:start -->
### Curve and table reader boundary (L1002)

`python scripts/frosty-curve-table-reader.py --control "<native-semantics run>/L1002/reader-control-portable-v3.json" --self-check [--out "<new overlay.json>"]` rechecks pinned source hashes and raw operands before matching controlled curve/table schemas across three atlas sources. The explicit control stays in the run folder; the installed script has no sibling input dependency. Exact schema matches authorize structural reading only. No native interpolation or axis-unit transfer is claimed. L1002 records the software-model controls and zero new semantic meanings.
<!-- native-semantics:L1002:end -->

## L4019 - Expression-graph listings (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4019-expression-graph-corpus-listings.json). `frosty-capture.py --resource-ids-file <file>` captures compiled resource bodies through the guarded path. Captures `expression-graph-sources-2026-10-10` (319 assets) and `expression-graph-bodies-2026-10-10` (256 bodies) are in build 1.4.3.5.

The run folder `expression-graphs` holds the reader (`exdis.py`), the named lister (`exgraph.py <source.ebx>`), `bulk.py`, `graph-index.md` and 679 listings. Names: imports by catalog file GUID and instance GUID, inputs by name hash, soldier variables from the `SoldierMotionMachine` parameter lists.

- No listed graph writes `WeaponMoveSpeedMultiplierInput`; the gun sprint factor (L4016) is not graph logic.
- `SimEx_DamageReceived` is kill bookkeeping; damage arithmetic is not in a graph.
- Several soldier sub-graphs have no body of their own and live inside `SimEx_RootLayerLogic`.

3 raw-offset checks matched.

**Slot-binding table (L4083, 9 November 2026).** Directly after the code of a compiled graph body sits a table of (slot data offset, source data offset) pairs; header word 56 is its count (`tab8` in `exdis.py`). Each source offset points at the payload of a (length, length, payload) record in the data area: text (tunable and section names) or a 4-byte id such as an upgrade id for `HasUpgrade?`. A data slot that is zero in the file and absent from the source asset's import list is bound here. [Receipt](../../reference-data/provenance/frosty-2026-11-09-L4083-upgrade-slot-binding-and-firing-smoothing.json).

**Slot-binding table (L4083, 9 November 2026).** Directly after the code of a compiled graph body sits a table of (slot data offset, source data offset) pairs; header word 56 is its count (`tab8` in `exdis.py`). Each source offset points at the payload of a (length, length, payload) record in the data area: text (tunable and section names) or a 4-byte id such as an upgrade id for `HasUpgrade?`. A data slot that is zero in the file and absent from the source asset's import list is bound here. [Receipt](../../reference-data/provenance/frosty-2026-11-09-L4083-upgrade-slot-binding-and-firing-smoothing.json).

## L4057 - Expression-graph diff per build (30 October 2026)

For an update, `stage3` captures nothing and runs `scripts/frosty-graph-diff.py`, which does steps 3 to 5 below; the bodies come from `stage0`, `window` or `hotfix`.

[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4057-expression-graph-diff-1435-to-2110.json). A compiled-expression re-bake is not noise: when `Field_aa4fa860.$resourceRef` (with `Field_0c18a620` / `Field_c7ffe639`) changes on a `Class_25c12137` object the body was rebuilt and must be listed and diffed; an unchanged resource id means a byte-identical body. Method (run folder `2026-10-30-review-gaps/L4057`): (1) decode the expression-graph source routes with the new build's descriptors and collect every `$resourceRef` (`derive-resource-ids.py`; the current list is `builds/2.1.1.0/capture/expression-graph-resource-ids.txt`); (2) capture the bodies with `frosty-capture.py --resource-ids-file` (an id "not in current catalog" is recorded as needs-capture); (3) rebuild the `SoldierMotionMachine` variable table for each build (`build_mmp.py`; it renumbered 743 names between 1.4.3.5 and 2.1.1.0, so listings made with the old table misname variables); (4) list both sides with the build's own reader copy (`exgraph.py` with its own descriptors, body folders and `mmp.json`); (5) diff and classify (`classify.py`): identical, id line only, body identical with naming differences, compiler lowering and renumbering only, enum case added, changed in substance; raw-check the changed constants of every substantive graph. Control: three graphs with equal source SHA-256 and equal id must list identically apart from the header path. Worked example 1.4.3.5 to 2.1.1.0: 319 routes, 4 absent, 11 with no graph object, 304 graphs; 188 ids equal (all bodies byte-equal), 116 re-baked (115 captured, `SimEx_BR_ApplyProgressionWeapon` not in the catalog); 171 identical, 6 identical by bytes where the reader fails, 11 naming-only, 17 id-only, 65 lowering-only, 16 enum case added, 17 changed in substance: four Spooky Rush contract graphs, `ArmorGrant` (the `ArmorGrantSpawnPlate` gate, the IsFiring check removed, a spawn argument 1.5 to -1.5), the Engineer and Recon gadget interaction-enable conditions (one extra condition, unexplained), `SimEx_PlayerOwner` (two lookup entries and a constant 182), `MainExternalStateLogic` (the stance-override condition ORs in an unnamed variable), `IsInMandown` (a PVE bleed-out branch, two native calls removed) and seven persistence and XP graphs (Rapid Royale branches, matching the registry diff). No site impact. The Stage 5 rule for the update guide is in `L4057/stage5-rule.md` and applied to the Analyzer guide on 30 October.

## L4036 - Native function names from use, and the hipfire comparison (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4036-native-function-names-and-hipfire-comparison.json). Read from compiled expression graphs with `exgraph.py`; detail in the run folder (`expression-graphs/findings/native-function-names.md`).

- Hipfire (`WeaponAttributesConfig_HipfireAttributeDelegate`, 0x20 to 0x68): factor = 1.2 if `IncreasePerShotFraction` != 1.0 else 1.0, then x 0.425 inside the square root. The site's rule (1 at the base value, sqrt(1.2) otherwise) is the same; any departure from 1.0 selects 1.2.
- `c07cd1f5` is float not-equal: less-than and greater-than are other identifiers, and less-or-equal would give 1.2 at the base value, which the site's verified cases rule out.
- `16f0b3aa` is read as float equal; `7072f0cc` integer not-equal; `c22c64f8` integer greater-than; `bb9ecb3e` integer greater-or-equal; `f78bc893` integer less-or-equal; `a46ea4fe` integer subtract.
- The reader (`exdis.py`) and NOTATION.md carry the names with a question mark; evidence per function is in the findings file.
- 33,083 candidate names under four hash functions matched no identifier, and the graph source assets hold no node list.

3 raw-offset checks matched.
