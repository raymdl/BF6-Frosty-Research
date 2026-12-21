# Update checklists

One patch-specific checklist per game update, named `<version>-checklist.md`. Each holds what
is particular to that update: identity and baseline paths, decisions, a run-order row for
every stage, one row per change found in the files (patch-note lines attached as labels), the
"announced, nothing stored" lines, the decisions taken during the run, the items held for the
operator, and the outcome. The site values themselves are compared with the files by the
Analyzer's `frosty-check-all.py`; the `<version>-site-checks.json` files of 2.1.2.0 to 2.1.3.0 are
records of those runs. Method is in the Analyzer
[game update guide](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_GUIDE.md);
working files stay in the update's run folders under
`BF6 Datamining\reports\weapon-analyzer-research\`.

The run's final report is `<version>-report.md`. Work done after the run closes (follow-up findings, corrections to the report, the lessons and the guide rules they became, and what waits on the operator) goes in an "After the run" section at the end of that report, added by whichever session does the work; the run's own sections are not rewritten.

Start the checklist here before the update (identity, decisions, run order, the patch-note
watchlist), and add the change rows from the scripted change lists after the capture.

| Update | Checklist | Result | Run folders |
|---|---|---|---|
| 2.1.3.1 (hotfix), 17 December 2026 (archive Head 1114766, unchanged; label assigned by EA's hotfix numbering, not yet confirmed by EA) | None | Hotfix, same build: type layouts identical; 4 catalog record changes: Vegas Strip and Area 51 `_Layers_Gameplay/Gameplay` (Operation High Roller sector order: sectors 2 and 3, out of order since the mode shipped on 8 December, swapped; mode still disabled on 17 December; [game-modes note](../working/GAME_MODES_2026-10-21.md#operation-high-roller-vegas-strip-then-area-51-build-2130-12-dec-2026)), `GlacierGameConfiguration/settings` (data branch name `CH1-release` to `CH1-hotfix` only) and DataVersion; raw 2 changed; no site value changed; client label `2.1.3.1` | `builds\2.1.3.0\reports\client-new-check-2026-12-17\`, `high-roller-sectors-2026-12-17` |
| 2.1.3.0 (Season 5: Frozen Aces), 8 December 2026 | [2.1.3.0-checklist.md](2.1.3.0-checklist.md) | New build; site updated 8 December (Mk 1 Mod 0, balance); Stage 10 review done; [report](2.1.3.0-report.md) with an "After the run" section (8 December) | `builds\2.1.2.5\capture\`, `builds\2.1.2.5\reports\sight-files-2026-12-07` |
| 2.1.2.5, 26 November 2026 | [2.1.2.5-checklist.md](2.1.2.5-checklist.md) | New build (type layouts differ; archive Head went down, 5926293 to 1089922). One gameplay change, the Supply Pouch throw-to-fire delay (registry 1.0 to 0.1); no site value changed; SGX deviation row added and labels stamped; site check 5 of 5 ([2.1.2.5-site-checks.json](2.1.2.5-site-checks.json)) | `builds\2.1.2.0\reports\client-new-check-2026-11-26\`, `2026-11-26-update-2125` |
| 2.1.2.0 (Casino Heist), 10 November 2026 | [2.1.2.0-checklist.md](2.1.2.0-checklist.md) | New build; site updated 10 November (NSW4 Carbine, balance, new attachments); site check 220 of 220 ([2.1.2.0-site-checks.json](2.1.2.0-site-checks.json)) | `builds\2.1.1.0\capture\pre-update-5383516-2026-11-09\`, `2026-11-10-update-2120-post` |
| Hotfix, 22 October 2026 (archive head 5383516) | None | Hotfix, same build: type layouts identical; 6 catalog record changes (four single-player face BindAssets, `SimEx_BR_ApplyProgressionWeapon`, DataVersion); raw 4 changed, no stored values | `builds\2.1.1.0\reports\client-new-check-2026-10-22\` |
| Hotfix, 15 October 2026 (archive head 5383474) | None | Hotfix, same build: type layouts identical; 19 catalog record changes (13 non-English string tables, four single-player face BindAssets, sound MasterPatch, DataVersion); raw 3 changed | `builds\2.1.1.0\reports\client-new-check-2026-10-15\` |
| 2.1.1.0 (Season 5), 13 October 2026 | [2.1.1.0-checklist.md](2.1.1.0-checklist.md) | New build | `2026-10-12-update-2110-pretrace`, `2026-10-13-update-2110-post` |
| 1.4.3.5, 30 September 2026 | [1.4.3.5-report.md](1.4.3.5-report.md) (report from before the checklist template) | New build | `builds\1.4.3.5\reports\`, `2026-10-01T001542-0400-patch-notes-coverage` |
| Hotfix, client 1.0.443.60769, 3 October 2026 | None | Hotfix, same build: only DataVersion changed in raw; the catalog's 1,014 added entries came from a loaded versus rebuilt cache | `builds\1.4.3.5\reports\client-60769-check-2026-10-03\` |
| 1.4.3.0, 15 to 16 September 2026 | [1.4.3.0-report.md](1.4.3.0-report.md) (report from before the checklist template); plan in [FROSTY_1.4.3.0_UPDATE_PLAN.md](../archive/FROSTY_1.4.3.0_UPDATE_PLAN.md); site [Interdictor check](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/archive/INTERDICTOR_1.4.3.0_CHECK.md) | New build | `builds\1.4.3.0\capture\`, `builds\1.4.3.0\reports\` |
| Hotfix "1.4.3.1", 16 September 2026 | None | Hotfix, same build: catalog unchanged (467,208 assets); only `CL_PurchaseButtonGroup` (store UI) and DataVersion changed | `builds\1.4.3.0\reports\hotfix-2026-09-16-catalog\` |
