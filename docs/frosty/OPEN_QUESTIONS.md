# Open Frosty questions

[Frosty docs](README.md) · [Weapons](WEAPONS.md) · [Attachments](ATTACHMENTS.md) · [Attachment bugs](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_BUGS.md)

The single list of open questions about the game data. Add new questions here, not in
separate files. When a question is answered, move the result to the topic page and
delete the row (git history keeps it).

Most questions need either a decoded native consumer (not available: the game code was
not examined) or a controlled in-game test. The suggested test is given where one is
known.

Active investigations with their own files:

- [Ranked in-game capture plan](../working/BF6_CAPTURE_PRIORITIES.md) (current priorities and test steps)
- [Recoil and spread recordings](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/working/BF6_RECOIL_SPREAD_RECORDING_HANDOFF.md)
- [Composite stats](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/archive/COMPOSITE_STATS_FINDINGS.md) (includes which native
  provider supplies Precision)

## 2.1.3.0 update limits (8 December 2026)

From the [2.1.3.0 checklist](../updates/2.1.3.0-checklist.md) and the Stage 8 recheck (`reports\weapon-analyzer-research\2026-12-08-update-2130\O-lists\`: a copy of
`frosty-weapon-semdiff.py` over 1,522 changed vehicle, gadget and in-round routes, each build with its own
descriptors; no control, so "no row" is not proof).

| Question | Next step |
|---|---|
| GDF-009 Stationary AA dispersion 0.4 to 0.6 and hits-to-destroy (note lines L10 to L15): no changed scalar in its files or registry | The hits may sit in the material grid or in code; a grid read is the next route. |
| Vehicle passive regeneration after 12 s (L6): stored `RegenDelay` 12.0 unchanged; the regeneration graph `SimEx_Vehicles_MPExperienceFeatures` changed by index re-bake only | Body not re-read. |
| Panthera KHT Heavy Warheads Smart Rocket capacity (L7): no asset changed | None known. |
| Logistics Expert resupply speed (L19): candidates only, `Affector_AutoreplenishPlus` new `Field_492c22c3` = 3 and a new block in `PB_SupplyCrate_FireSupport` | Unnamed fields; unverified. |
| IGLA and Stinger `Field_ae9b5ff5` 800/1000 and 750/1000 to 1500 in eight places (unannounced; Javelin unchanged) | Field meaning unknown. |
| RPG-7V2 (registry 125, file 135) and AAHV (0.042, 0.036) | 2.1.3.0: no change. |
| Selector graph still built from the 1.4.3.0 export | Not re-read in 2.1.3.0 (out of scope). |
| Shrunken files from `frosty-update-extras.py` on 2.1.3.0, checked 8 December 2026. `WorldIcon_IconGrenadeWarning` 16,636 to 7,864 bytes: its logic moved to a new shared asset `Context_WorldIconGrenade` (one of ten new `Context_*` world-icon expressions); it still draws the same circle and ring images, both unchanged. `Glacier_Soldier` 159,246 to 155,254 bytes (282 to 270 objects): it no longer imports `PresEx_QueryMeshDefinitionUnlocks`, `MutatorDatabase_Cosmetics_CH2`, `CharacterSet` or two character set unlocks, and now imports `Enum_GameState`; the removed objects are cosmetic mesh-unlock queries. `GME_Sim_Breakthrough_Round`: six fewer entries of one opaque class. Supply crate: see `GADGETS.md`. | No 2.1.2.5 copy of the grenade widget or of `GME_Sim_Conquest_Round` exists. None of these touches a weapon value. |
| Bot markers reported gone from the scoreboard and kill feed in 2.1.3.0 (Reddit, 8 December 2026; not in the notes). Catalog: `KillFeedEntrySegmentListCell` 3,686 to 3,428 bytes; `KillFeedLogic` one bound input changed; `MP_GenericScoreboard_PlayerListCell`, `MP_ScoreboardPlayerCollection_ViewModelEx`, `MP_GenericScoreboard_DataProvider` (+80 bytes) and `DiceEx_KillFeed_PingQuery` (+576 bytes) changed. Unchanged by SHA-1: `MP_Scoreboard_PlayerWidget` (still has the `PlatformIcon` and `PlayerIcon` elements), `MP_ScoreboardPlayer_DBD` (still has `IsAIPlayer` and `PlatformIcon`), `KillFeedEntrySegmentDB` and the images `T_UI_Player_Bot_Icn` and `T_UI_Kill_Bot_Icn`. So the row layout and the bot images are still in the game; what fills them changed. Captures of 8 December: `builds\2.1.3.0\reports\ui-scoreboard-killfeed-2026-12-08` and `ui-scoreboard-playerwidget-2026-12-08`. | No 2.1.2.5 copy of the changed files exists, so the removed element cannot be named. No captured file references the two bot images by GUID in either build; the provider logic is compiled. Out of site scope. |
| Custom reticle colour reported not to apply on the Mk 1 Mod 0 (community report, sym Discord, 8 December 2026; not seen by the operator). The colour options (`OptionHUDColor_ScopeReticle`, `..._EnableOverride`) are read only by `VFX_Weapons_Shared_ScopeShaderManager` (compiled graph `d6bcc5f3fff8a519`), which every `DiceFeature_<W>` lists, `DiceFeature_MRGGS` included. Ruled out as the cause: the manager file (2.1.2.5 to 2.1.3.0 differs by index re-bake only); the feature list, client schematics and `CUST_` file of the Mk 1 Mod 0 (same shape and size as the Mk 24 and SVDM; not compared field by field); its optic lens depots (shared bundles, one own depot `hisshd_mrggs`); the reporter thinks every optic is affected (no examples given), so that depot is not the lead. Also compared with no distinguishing difference: `MRGGS_WB` component classes against the Mk 24, NSW4 and ELR-40 (the one class it lacks that 58 weapons have, `Class_7b50cff8`, is also absent on those three and on the pistols), `MD_MRGGS` (121 `Field_731e0047` records, like other weapons; top `Field_64c3659b` null as on 18 other files), `HIAO_MRGGS` and `PKG_MRGGS` against the Mk 24. | Graph body read on 8 December 2026 (captured in `reports/ui-baseline-2026-12-08` of 2.1.3.0, 172-line listing): when the enable option is on, it reads the colour option and sets one shader parameter (hash 822950480) on the parts in the definition slots `Sight` and `SecondarySight` (`Common/Gameplay/Weapons/Template/DefinitionSlots_Weapons`). Its other inputs are the slots `Base`, `Barrel`, `Muzzle`, `MuzzleDevice`, `FoldedIronSights`, `TopRailAttachment`, `LeftRailAttachment`, `RightRailAttachment` and `IronSight`, and the `BipodActive` flag. `MD_MRGGS` binds `Sight` (2), `SecondarySight` (1) and `IronSight` (1) exactly as `MD_MRGGA`, `MD_M39EMR`, `MD_SVDM`, `MD_Devgru`, `MD_CDX40`, `MD_HK433` and `MD_VSSM` do; `MRGGS_WB` references `Sight` twice, as seven other weapons do (B36A4, VCR-2, CZ3A1, GRT-CPS, BROD 3, EF88, NSW4). So no stored difference explains a Mk 1 Mod 0-only fault: what remains is game code, or the report. An in-game look comes first (one optic on the Mk 1 Mod 0 against the same optic on another DMR, option on). **Later on 8 December 2026:** the parameter is named. The 16 key bytes in the graph are the `SPC_Scope` entry `310d3a50-f595-c042-...`, and its name hash matches `Common/Shaders/SharedParameters/Scope/SP_ReticleColorHighlightColorblind` exactly under the 7 December shader-parameter seed (one hit among the 73 shared-parameter names in 51,610 raw files); the second key the graph sets is `SP_ExternalMagnifier`. The key occurs only in the manager, `SPC_Scope` and the IGLA presentation files, and in none of the 157 M4A1 optic shader dumps, so the unnamed vec3 key `9f434c7fc8d3f804` in those dumps is a different parameter. Nothing in this chain names the Mk 1 Mod 0: the cause is still not found and an in-game look is the next step. |

## 2.1.1.0 update limits (13 October 2026)

From the [2.1.1.0 checklist](../updates/2.1.1.0-checklist.md#outcome) ("Still open" and
"Open questions carried in"). Working files are in the post-update run folder's
`STAGE6-8-TRACE-RESULTS.md`.

| Question | Next step |
|---|---|
| Patch-note rows not found in the data: B4, C2, C3 | No source asset known; the 13 October grid trace did not find B4 either. |
| Does the Bradley use the SimplifiedTank curves (A3)? `VEHICLES.md` records null pointers | In-game test. |
| Transport helicopter hits-to-kill: the dataset says 7, EA's "from" says 11 (B5) | Re-read helicopter health, then an in-game test. |
| RPG-7V2: registry Damage 125 gives the 250 base; the file's own wrapper names 135 | Carried into the update; not settled by it. |
| AAHV heat per shot: file 0.042, registry 0.036 (C5) | Carried into the update; not settled by it. |
| Armor plates in standard multiplayer (L3380, L4076): every source route says REDSEC and Gauntlet only | One HUD glance in a standard multiplayer mode: no armor bar confirms it; an armor bar reopens L3380 with `SpawnWithArmor` and the mode layers as the route. |
| Quick Plating text 25% against the stored 1.5 (L4056, L4060): answered from the graph (L4104). `SimEx_CeramicArmor` uses 1.76 with the perk and 2.34 without, ratio 0.752, which matches the 25% text | Optional: plate time with and without the perk, 0.75 of base. Battle Royale path only. |
| Low-Zoom 2x and 3x descriptors resolve to the "Low-Zoom 4x" string (L4060): no captured asset holds the added 2x and 3x ids | Read the attachment panel label for the 2x and 3x add-ons in game; if it says 4x, record an attachment-bug row; else find the asset that holds `11714E75` / `11714E76` (needs capture). |
| CDX40 Single Shot text "30m to 60m" against the API curve peak 42 to 68 m (L4060); the bullet join is the site's inference | One damage-readout shot each at 30, 36, 64, 68 and 75 m with the single-round ELR-40; 120 at 30 to 36 m means the text, 120 only from 42 m means the curve. |
| 283 changed gameplay assets captured after the update have no 1.4.3.5 capture | They cannot be diffed; do not substitute current bytes for old. |
| Unnamed fields with a changed value | Candidates only, listed in `STAGE6-8-TRACE-RESULTS.md`. |
| In-game tests listed by the checklist: A1 and A2 damage against the video, A3, A4, A6 regeneration timing, B5, D3, D4, D5, D6, E4, attachment bug 14, the SU-230 recoil fix, C-4 against a tank | Not yet in the [capture plan](../working/BF6_CAPTURE_PRIORITIES.md). |

## 1.4.3.5 update limits (30 September 2026)

The [update receipt](../../reference-data/provenance/frosty-update-1.4.3.5-2026-09-30.json)
pins the current evidence and the exact missing routes.

| Question | Next step |
|---|---|
| Content changes in 751 patch-summary routes with no retained old raw, including 110 catalog-hash changes | A search of 70 other retained captures recovered 2 more (both drone gadget features, byte-identical; `supplemental-old-raw-search.json` in the 1.4.3.5 reports). Obtain a retained pre-update capture for the rest; do not substitute current bytes. |
| Before/after damage multipliers in the three current changed-record material grids | Obtain old raw for the exact maps, then use the bounded reader with each build's own descriptors. Current cross-map agreement is insufficient. The 13 October grid trace (two levels, same result; [2.1.1.0 checklist](../updates/2.1.1.0-checklist.md#outcome)) compared 1.4.3.5 with 2.1.1.0 only; the 1.4.3.0 values before 1.4.3.5 still have no old raw. |
| Asset/consumer implementing the announced APHEI/carrier damage restriction and shallow-water AI fix | Join exact consumers and compare old/current source; patch wording and current-only AI records are not proof. APHEI: [L3033](../../reference-data/provenance/frosty-2026-09-30-L3033-vehicle-aphei-current-only.json) is exhausted (30 September): four vehicle UI assets and two named cannon candidates did not establish an exact owner; reopen with a current APHEI text record and an exact serialized owner-selection join. The shallow-water AI fix has no lead. |
| Native significance of Class_d8dce156 enum member classRef changes | Resolve the descriptor metadata targets. Integer offsets, class size and alignment are unchanged; no instance-offset change is established. |
| Native effect of two purchase deeplinks moving from KST_Glacier_Meta to GRX_Online | Trace the store consumer. The serialized ownership move is established, not its runtime effect. |
| Three Blacklight selector inputs outside current/reference raw coverage | Capture exact inputs before a complete selector-graph claim. This does not block the listed unrelated attachment-bug retention. |

## Field meanings

| Question | Next step |
|---|---|
| The `Field_`/`Class_` hash algorithm | Not known; see the [field map](FIELD_MAP.md). Use exact registry child/hash associations where available, then other stated name evidence. **Candidate scheme (7 December 2026):** Frosty v2 (`FrostySdk/Sdk/TypeSdkGenerator.cs`, `HashTypeName`) hashes stripped names as the last 4 bytes, big-endian, of SHA-256(lower-case name + seed), with seed `1030` for Battlefield 2042 and `1032` for Anthem. Seed `1030` reproduces the `Bf6-Strings.txt` hashes (3 of 3 tested; a search of seeds 0 to 1,999,999 on `DataContainer` returns only 1030), so that file's hashes use the 2042 seed. Whether retail BF6 uses this scheme with another seed is not confirmed. **Negative so far**, all with the seed as decimal text: (1) seeds 0 to 40,000,000 appended, tested by whether the hashes of 20 common type and member names occur in the runtime `SharedTypeDescriptors.ebx`; (2) 2.9 million whole text strings of 1 to 24 characters from `bf6.exe` (ASCII and UTF-16) as the appended seed, same test; (3) against 255 unambiguous pairs of `l4117-ground-truth.json`: SHA-256, SHA-1, MD5, SHA-512, SHA-384, SHA-224, BLAKE2b, BLAKE2s and SHA3-256, seeds 0 to 1,999,999 appended and 0 to 299,999 prepended, name as stored, lower-case and upper-case, the 4 hash bytes accepted anywhere in the digest in either byte order. These were inline runs with no saved script or receipt. (4) A scripted run of 18.3 billion seeds against the 8 most-observed pairs (SHA-256, lower-case name, 4 hash bytes anywhere in the digest, either byte order): after the name, all digit seeds up to 10 long, lower-case letters and digits up to 6 long, mixed-case letters and digits up to 5 long; before the name, digits up to 9 long, lower-case letters and digits up to 6 long, mixed case up to 4 long and 43 of 62 chunks of length 5; plus a 41 million entry word list in both positions. No match; the control finds 1030 in the dump. Script, progress and log: `BF6 Datamining/reports/weapon-analyzer-research/2026-12-07-hash-seed-search/` (resumable). A non-numeric seed cannot be found by search. If a seed is ever obtained, the 259 known pairs confirm it in one step, and guessed names become testable. |
| `Field_0ef83ce9`, `Field_6eb133f8`, `Field_c39698a3` | Find a registry value or a consumer. |
| `Field_149939ab` / `Field_e9129d03` (non-unit Riser samples include 1.2 and 1.3; L4088 reads the pair as visual push and kick multipliers, and 2.1.2.0 moved the Buffer's from 0.525 to 0.725, L4090) | Visual only by that reading. Corroborated for the Buffer by a creator's in-game measurement (Dr. Smiley Henry, December 2026: 24 to 34% less screen shake on six guns against the stored 27.5%; see [visual firing animation](WEAPONS.md#visual-firing-animation-l4088-24-november-2026-2120)). Still open: how the pair combines with other multipliers, and an optic with and without the pair in game. |
| Reticle size on screen for optics that are not red dots: no lens-block value gives it ([sight drawings](ATTACHMENTS.md#sight-drawings-2120-17-november-2026)) | Likely one of the run-time `SPC_Scope` shared parameters, set by code. Until found, one aimed screenshot per new optic. |
| Size of the dark vignette inside magnified scopes (the opening rule runs about 8% large) | Not searched for in the files yet. |
| TS-HD 6.00x and A-P2 1.75x: which mesh edge bounds the visible opening | TS-HD: the eyepiece ring gives −7% to −11%. A-P2: a base-mesh glass plane gives +2.1% against the lens mesh's −8.4%. |
| `Field_440ed7fa`: what reads it (it is the default-mode shot interval in frames, [L4094](WEAPONS.md#l4094---field_440ed7fa-is-the-default-mode-shot-interval-in-frames-29-november-2026)) | Click a semi-automatic faster than the stored interval (M39 EMR, 14 frames): a cap near 4.3 shots per second means a click-rate limit. |
| WB firing `Field_c5d1c8fe/{Field_91121984,Field_0d926433}` | [All 63 weapon comparisons](WEAPONS.md#anonymous-wb-recoil-candidates) reject a direct substitution for named GS recoil bounds. Need a consumer or independent activation control; ordinary gameplay motion cannot name the anonymous source field. |
| Native ZDA/HDA state selection and H1 meaning | Ordered source rows and exact selectors reproduce all nine named Sym minima for 63/63 weapons ([receipt](../../reference-data/provenance/frosty-site-constants-2026-09-23.json)). This supports the ZDA stance columns and H2–H5 associations. H1 has no named Sym minimum. Use jump/sprint and stance captures or a native consumer to settle H1 and activation. |

## Source coverage

| Question | Next step |
|---|---|
| What walks the sector list, what a `GEM_Reinforcement` does to sector progression, and why rounds did not end after the battalions were used up (Operation High Roller, 12 December 2026) | The play order is very likely the order of the Operations schematic node's links to the sectors, the only thing EA's 17 December hotfix changed on Vegas Strip and Area 51; inferred from the fix, not read from code ([game-modes note](../working/GAME_MODES_2026-10-21.md#operation-high-roller-vegas-strip-then-area-51-build-2130-12-dec-2026)). EA's investigation was still open on 17 December and the mode still disabled, so a further fix may follow: compare its files with `high-roller-sectors-2026-12-17`. Area 51's misplaced reinforcement links were not changed by the hotfix, and nothing in it explains the rounds that did not end. Read `GME_Sim_Operations_Round` and the `GEM_Reinforcement` and `GEM_Sector` prefabs (captured in `high-roller-sectors-2026-12-12` and `-b`, unchanged on 17 December). |
| Complete source review of Analyzer inputs | Every input is classified in the final ledger, but about 1,176 rows remained blocked at the 23 September ledger, which covered the 63 site weapons of that date (the site now has 67). Work the [active source leads](../working/FROSTY_RESEARCH_QUEUE.md#active-source-leads). All site weapons are in scope; KSG is a source-only reference with proven campaign roots. Follow non-site branches only when they can affect a displayed or proposed value. Capture coverage is not semantic review. |
| Five imported object GUIDs absent from captured target files | [Verified caller report](../../reference-data/provenance/frosty-audit-object-targets-reviewed-2026-09-23.json): 15 raw pointer callers reach absent objects in PB_AT4, KST_Vehicles and SPC_RenderLayers. Need target definitions or resolution evidence; do not infer runtime failure. Keep shader caller mode scope unresolved. |
| Serialized expression resource format | [22 core-weapon resource bodies are captured](../../reference-data/provenance/frosty-audit-core-resources-2026-09-23.json). The [four-sample review](../../reference-data/provenance/frosty-audit-expression-resources-validation-2026-09-23.json) found no body reader in the inspected SDK source. Establish boundaries, fields and EBX metadata relationships before naming operations or treating embedded asset strings as runtime imports. Since then: [L1004](../../reference-data/provenance/frosty-2026-10-01-L1004-compiled-expression-qualification.json) (1 October, exhausted) found no independent check of the operation grammar; the 10 October reader listed 679 graphs from 256 compiled bodies captured on 1.4.3.5 ([L4019](../../reference-data/provenance/frosty-2026-10-10-L4019-expression-graph-corpus-listings.json)), disassembled the weapon attribute graphs ([L4017](../../reference-data/provenance/frosty-2026-10-10-L4017-weapon-attribute-graphs-disassembled.json)), joined tunable defaults ([L4034](../../reference-data/provenance/frosty-2026-10-10-L4034-tunable-defaults-for-graph-names.json)) and named seven native functions from use ([L4036](../../reference-data/provenance/frosty-2026-10-10-L4036-native-function-names-and-hipfire-comparison.json)). Still open: the 32 layouts the reader does not read. |

## Weapons

| Question | Suggested test |
|---|---|
| Controller recoil: activation and composition of 0.95 (0.8836 before 2.1.1.0); six sniper rifles have no binding; `GRM_Recoil_Controller_03` is the only modifier with header integer `Field_94752c29` = 2 ([L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json)), enumeration undecoded | Mouse and controller on the same PC and build, ADS and hip, identical M4A1 builds, plus a sniper. Separate amount, variation, growth and recovery. |
| Spotting: product or minimum composition (bases found per weapon in WB `Field_5ebda408`; [review](WEAPONS.md#spot-on-fire-base-ranges-1430-23-september-2026)); M45A1/Skorpion built-in 27/64.29 base; the source 0.1 versus site 0.14 CQB/Lightened candidates (M39 EMR, M417 A2, DRS-IAR, M2010 ESR; [exact M39 chain](../../reference-data/provenance/frosty-2026-09-24-L47-selected-spotting-chain.json)). Do not infer their product without composition evidence | Native activation/composition remains unresolved. The former observer recording request was removed as unnecessary ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)); retain the exact source-consumer question. |
| Regeneration: native addition and reset of the 5 s base plus ammo delay | No compiled graph holds the timer ([L4095](SOLDIER.md#l4095---unread-soldier-graphs-aim-spotting-fall-slowdown-fire-block-door-barge-29-november-2026)): the graph route is closed. Native addition/reset remains unresolved. The former regeneration recording request was removed as unnecessary ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)); retain the exact source-consumer question. |
| Recoil recovery: the native arithmetic behind the 0.8 factor scale, the 100 ms tail on the AK-205 and TR-7, the missing Lightened advantage in the LMR27 tail, and the camera layer above the bullets | Bullet-hole and camera captures on four profiles ([L4040](../../reference-data/provenance/frosty-2026-10-14-L4040-ak205-recoil-recovery-capture.json) to [L4049](../../reference-data/provenance/frosty-2026-10-17-L4049-stretched-time-fit.json); [summary](WEAPONS.md#recovery-captures-14-to-17-october-2026-l4040-to-l4049)): x0.8 applied on the site; no structural variant beats it on every weapon. Reopen on a readable implementation of the law or a season that changes the operands; a capture placing bullets against the camera on one shot would separate a stretched aim from a camera offset. |
| Spread: the switch rule between firing, not-firing and idle recovery; the site has no idle state | Firing to not-firing answered on the M433 ADS indicator ([L4050](../../reference-data/provenance/frosty-2026-10-15-L4050-m433-spread-indicator-law.json)): firing recovery 2.7 + 1.2 x delta^2.5 deg/s between shots and for one shot interval after the last shot, then not-firing 7.2 deg/s, each within 5% at 120 fps, as the site computes it. The idle state after 0.4 s is never reached in the 0.2 s tail and remains open (recording scenario 4 in the recoil handoff). |
| `IdleDecreaseTargetDuration`: native use, and the VSSM/Interdictor index exceptions | [Source table link resolved](WEAPONS.md#idle-duration-table-1430-23-september-2026): the first eight values match the ADS-time ladder minus one 60 Hz frame within 0.001 ms when interpreted as seconds, and the index equals the ADS animation index in 62 of 64 weapons. Spread settling on entering ADS is a supported hypothesis; the native consumer is unresolved. Test with VSSM ADS timing; do not equate its floats to measured recovery times. |
| Unused recoil bounds (`VerticalRecoilMin/Max/Increase`, `HorizontalRecoilLeft/Right`) | Compare with recordings before modeling. [L33](../../reference-data/provenance/frosty-2026-09-24-L33-polar-recoil-build-separated.json) withdrew the non-polar outlier; native use of these bounds remains open. [L111](../../reference-data/provenance/frosty-2026-09-28-L106-L111-orchestrator-trial.json) records all 882 current values; the 20 degree `MaxVerticalRecoil` cap is never reached by the site's recoil path (peak 8.6 degrees). |
| `ReloadThreshold`, `ReloadDelay`, `PostReloadDelay`; phase list `Field_dc244b57` (threshold × time lands nearest its second-to-last entry on 47 of 57 weapons) | Reload captures that mark ammo commit. The effective empty time is settled ([capture](WEAPONS.md#reload-values-and-empty-reload-capture-23-september-2026)). |
| Class traits and perks: the activation consumer is the `HasUpgrade?` call ([L4091](SOLDIER.md#l4091---perk-and-trait-checks-in-the-compiled-graphs-29-november-2026): 44 calls, 32 ids). Open: nine unidentified ids, thirty caller bodies not captured on 2.1.2.5, and the weapon-trait operands, which no graph tests | Compare a trait weapon with and without the class; revive, fall and spotting checks are listed in L4091. |
| Agile Shooter removes the x0.8 firing movement multiplier ([L4083](SOLDIER.md#l4083---agile-shooter-the-commando-ability-gates-the-firing-movement-penalty-9-november-2026)): pairing stored in the resource's slot-binding table, 2.1.1.0; native activation unverified | Walk and fire with and without the perk (no slowdown predicted with it; without it the slowdown eases in over about a third of a second). The same list gives the Support LMG sprint exemption (`Ability_SupportTrait` skips x0.95): sprint with an LMG on and off Support. |
| DLC Bolt (`ads_bolt`): effective sniper fire rate while scoped | The site keeps base RPM and marks the attachment unmodeled. Trace the exact ADS-bolt effect against ordinary/zoomed completion fields for all six snipers, retain the scoped/unscoped readiness and overlap question while holding Recon trait fixed. The former bolt-cadence recording request was removed ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)). A true capability operand alone does not quantify the cadence change. |
| General soldier/class settings: FasterHealing, Flak/StanceFlak, DamageSpot, LowProfile and movement defaults | Exact source operands and links are retained in the topic notes. Need a standard MP class/loadout selection path and the compiled/native consumer before assigning effective bonuses. Record class/specialization and mode settings in captures. |
| Mode/map application of shared health, damage, regeneration and spotting settings (answered on stored data by [L4127](WEAPONS.md#l4127---mode-and-mutator-overrides-no-standard-mode-changes-a-site-number-29-november-2026): no standard mode overrides them; only live server settings remain unknown) | [Registry, Conquest/Breakthrough and two-map source checks](WEAPONS.md#mode-and-map-context) are complete within the bounded pass. Need compiled/inherited application or live server values; registry membership, tags and stored defaults do not establish effective rules. Keep mode and round state fixed in captures; avoid Breakthrough retreat phases for baseline spotting. |
| Bipod and mounted states (recoil, no per-shot spread increase) | Not modeled. Bipods do not change hip dispersion ([L61](../../reference-data/provenance/frosty-2026-09-24-L61-bipod-hip-dispersion.json), site-supported). The recoil operands are sourced ([L108](../../reference-data/provenance/frosty-2026-09-28-L106-L111-orchestrator-trial.json)); the operator deferred the model proposal on 28 September ([queue](../working/FROSTY_RESEARCH_QUEUE.md)). The header flags that gate the bipod/grip-pod and mounted modifiers are read by value ([L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json)); activation, the state flags' meaning and the unnamed `WM_MountedPlus*` vectors stay open. |
| Collateral: native lookup code (the clamp rule is confirmed) | None needed for the site. |
| vz. 61 damage-number drift: 5 mid-run shown numbers differ by 1 from the Frosty curve (12.76 / 11.32, x1.4 head, x0.84 limb), some high and some low; a clean semi-auto chest-only run at 50 m fits 12.81–12.83 per hit and a 2-head run 12.51–12.66. Stock gun, FMJ ammo, stat screen matches (DMG 17, long range 11, x1.40). QBZ-192 and AK-205 match exactly. Ruled out: fire mode, limb hits, headshot multiplier, 1-decimal rounding, the display expression ([kill threshold tests](SOLDIER.md#kill-threshold-firing-range-tests-27-october-2026)) | Repeat the chest-only 50 m run two or three times: shown numbers that change between runs mean per-hit damage varies. Does not affect BTK at current values. |
| Kill threshold between 99.53 and 100; kill-shot damage numbers read rounded up | Totals of 99.18–99.53 do not kill. The display expression has no rule above 100 ([UI_TEXT](UI_TEXT.md#hit-indicator-damage-numbers-27-october-2026)), so the round-up comes from native code. A test total in 99.6–99.99 is needed; a search of head/chest combinations at the 10 m and 50 m markers found none. |

## Attachments

| Question | Suggested test |
|---|---|
| Lights: idle recovery (on/off activation is answered: the twelve light modifiers alone set the header flag `Field_897a3f2c`, the dump's `OnlyOnWeaponLightEnabled`, [L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json)) | Same 6P67 build, light on, stationary and moving hip growth and recovery; ADS as a control. A light-off trial would now test the flag, not the site. |
| SGX CQB/Long and Mini Scout Short sway: source gates the site values on canted iron sights ([L94](../../reference-data/provenance/frosty-2026-09-26-L94-optic-accessory-and-local-sight-sway.json)); removed 26 September | Optional: SGX CQB versus no muzzle with an optic, ADS sway pair. |
| Sway and ADS: camera versus aim motion; VSSM regular barrel has a GS +1 ADS binding but no WB effect (site 250 ms on both barrels) | [23 September source review](ATTACHMENTS.md#vssm-barrel-ads-follow-up-1430-23-september-2026) keeps the two paths separate. Measure regular/ASM barrel ADS with factory optic and fixed magazine, or decode the native GS consumer. |
| Sniper Tungsten: intended balance across weapons remains unknown; source-specific −6/−1/−7 steps are now implemented and panel-checked | Further gameplay captures can test shot behavior; they cannot establish design intent. |
| Order of several modifiers on one field | No record combines two operations, so it cannot be seen in the data. |
| BROD 3 `TreatedBarrel` (label **Cryo**): offered in game? The site has no Cryogenic option. Stored switched off on 2.1.2.5, the only one of 21 weapons (L4097) | [Source identity/default confirmed](ATTACHMENTS.md#unmatched-branch-follow-up-1430-23-september-2026); check the BROD 3 barrel menu or active availability consumer. |
| M4A1 plain `ERG_Magwell`: player-facing purpose | Source branch selects an empty default part and is distinct from FlaredMagwell; [review](ATTACHMENTS.md#unmatched-branch-follow-up-1430-23-september-2026). A direct menu or consumer trace is still needed. |
| `AMO_SubsonicFrangible` on 15 weapons: no site selection (all 15 kill-switch rows still true on 2.1.2.5, L4097) | All 15 branch defaults rechecked in1.4.3.0; live availability and overrides remain unresolved. Check the ammo menus after updates. |
| PP-19 25 Rnd and GRT-CPS burst fire: source-only branches | Recheck if a build offers them. |

The full list of Frosty records without a site match is the
[13 September inventory](../archive/FROSTY_UNMATCHED_WEAPONS_ATTACHMENTS.md).

## Optics

| Question | Suggested test |
|---|---|
| L115 optics at render FOV 55 (same as RPK-74M bug 11) | Compare R-MR, ROX or Mini Flex on the L115 and another sniper. Historical comparison suggestion only; optic-framing recordings were removed as unnecessary ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)). Source/model precedence remains unresolved. |
| ES 5.7, GGH-22, P18, M45A1 optics at 55, while other pistols use 40 | Compare an optic on the P18 and the M44. Historical comparison suggestion only; optic-framing recordings were removed as unnecessary ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)). Source/model precedence remains unresolved. |
| M2010 ESR inline model parts: SDO 55 and LERT 59 beside the shared parts (34, 20) | Exact raw paths and GRX structure reviewed; native precedence remains unknown. Compare scope size with another sniper at the same PiP/FOV settings. Historical comparison suggestion only; optic-framing recordings were removed as unnecessary ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)). Source/model precedence remains unresolved. |
| SL9 iron sights at the default 55 | Checked 16 September: no visible effect found; the value may still be unset. |

| Breath control: duration, sway effect and standard multiplayer activation | [Source expression/channel link](ATTACHMENTS.md#sway) is resolved. No graph or affector stores a duration, cooldown or sway factor (L4095). Need a caller/compiled consumer trace or controlled measurements. |

| Zeroing: effective list selection, units, attachment activation and ballistic correction | [63 raw WB blocks](WEAPONS.md#zeroing-source-configuration-1430-23-september-2026) are recorded; 12 have named min/max/delay. Effective selection, units, activation and correction remain unresolved. The former zeroing recording request was removed as unnecessary ([operator removal decision, 28 September 2026](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)); this does not authorize ballistic correction. |
| Glint: final selector application and visibility thresholds | M2010 iron-sight and decoy no-flare source chains are resolved. Need native composition or controlled observer tests for gameplay visibility. **8 December 2026 (L4129):** who glints, the AG Coating change (sprite size only) and the priority order are now read from the files; the SVK-8.6 flare is a single-player enemy package. Still open: the thresholds. Each sprite stores two distances of 1000 and eight four-number curves, the same on every sniper file; one of them is (0, -49, 50, -1) on all four sprites, which as a quadratic in a 0-to-1 input is positive only between 1/49 and 1 (with 1000 that would be about 20 m to 1,000 m). That reading is a guess at unnamed fields: an observer test of glint at under 20 m and at long range would settle it. |

## Game updates and collection

| Question | Next step |
|---|---|
| 1.4.3.0 `Aim_*_PiP` comparisons retain provisional field semantics | [Bounded layout review](TOOLS.md#sdk-and-decoding) reproduces one pair through exact type keys and nested class references. Shared decoded values match; one import was added. Keep warnings until affected fields have independent layout/consumer evidence. |
| 1.4.3.0 patch note "incorrect impact visual effects": no matching asset change in the captured set | Widen the capture to impact effects. |
| Collections for 1.4.2.5, 1.4.3.0, 1.4.3.5 and 2.1.1.0 are partial | See [Tools](TOOLS.md#per-build-collection-rules). |

### Unresolved soldier file GUIDs

Confirmed references in `Class_25c12137/Field_a2734e52/member/Field_8cf424e7`. All
file/object pairs were already `BadRef` in 1.4.2.5 XML. Neither build catalog contains
the target files, and the 16,426 captured raw bodies have no matching objects. Caller
names do not identify the targets or prove runtime use.

| File GUID | Caller context | Caller assets | Pointer uses |
|---|---|---:|---:|
| `2631e8f8-a115-413d-a696-5ec194081d73` | Ladder, traversal, revive, melee, fire | 15 | 33 |
| `8f992c03-80cb-4ed5-8a6e-0274a57f659c` | In-air and parachute | 3 | 11 |
| `b4765624-c221-4138-b446-3b3aa155cf3b` | Overlay, melee, in-air | 3 | 3 |
| `d0a2de18-a7b2-4c3c-9e87-aff6ddc8a180` | Mandown, revive, rope, zipline | 8 | 16 |

Reopen only if a target body becomes available, a catalog resolves a GUID, the caller
pointers change, or a consumer can answer a specific question. Evidence:
[GUID trace](../../reference-data/provenance/frosty-1.4.3.0-unresolved-guid-trace-2026-09-16.json);
the 16 caller assets are indexed in `asset-findings.json`.

## Weapon Attributes follow-up

- `Field_b30a73ed` / `Struct_a92e7ee4`: exact runtime target remains unknown.
  KS18K Slim Angled moving-ADS penalty is no longer pending: source collection,
  menu score and twelve indicator captures support zero. Trace the native consumer
  to name the alternate field; do not infer it from the modifier asset name.
- Precision native provider and all fallback rules remain incompletely decoded.
  (Answered: the Hipfire comparison is float not-equal, so the 1.2 factor applies
  whenever `IncreasePerShotFraction` differs from 1.0 ([L4036](../../reference-data/provenance/frosty-2026-10-10-L4036-native-function-names-and-hipfire-comparison.json));
  Control and Mobility match the site formulas term for term ([L4017](WEAPONS.md#l4017---weapon-attribute-graphs-disassembled-10-october-2026)).)
- Mobility uses ADS animation index, not necessarily the zoom-transition index.
  L115 bases are 2 and 1 respectively. The runtime score now preserves this distinction.

Current scope and evidence: [Weapon Attributes model](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/WEAPON_ATTRIBUTES_MODEL.md).

### Burst recoil activation (21 September 2026)

GRT-BC and SL9 captures show the same recoil values in the hover and equipped
states. KORD also has an equipped capture with unchanged recoil. SG 553R and
PW5A3 currently have hover evidence only. These observations do not establish
recoil behavior during firing.

The GRT-BC source chain resolves through `MSBSGROTB_WB.xml` objects
`...0028` (unlock binding), `...001e` (behavior operation), `...0033`
(behavior list), and `...0022` (fire-mode selector). The selector mask is
`0x8`, equal to `1 << 3`; SDK enum `Enum_16e6fa59.Field_c57b586e` is 3,
and the separate `WPM_ERG_BurstFireReplace_W10` operation selects that enum.
The selector GUID `588728fd-2ae7-4424-aa22-45d9b3c82ba0` matches all three
GS bindings: recoil conversion, recoil P20, and AutoIdentifier. No broken
reference or mask mismatch was found in this chain.

The shared `CMU_SemiAuto` uses the same selector class (`Class_9dfbb158`)
with mask `0x1`. This supports interpreting the burst selector as a fire-mode
condition. Linear Comp has direct attachment bindings instead. A menu provider
that does not evaluate this condition could therefore show the changed mode
list without applying burst recoil. This remains an explanation, not a confirmed
native execution trace. XML and SDK field types do not show which mode state the
menu provider evaluates or whether it evaluates these behavior lists at all.

Next evidence needed: native menu-provider/selector execution, or a controlled
firing comparison that separates actual recoil behavior from menu display.
Do not classify this as a gameplay attachment failure from panel captures alone.

## L4006 - Parked questions screened against the registry and EA-note methods (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4006-parked-weapon-questions-against-new-methods.json). The methods of 9 and 10 October were applied to each parked row of the research queue. Weapon registry rows hold the same numbers as the files (L4000, L4004), add no field names (L4002), and attachment effect files (`WME_`, `WPM_`, `GDM_`, `GID_`, `AAM_`) have no registry rows at all.

| ID | Question | What the new methods give | Reopen condition |
|---|---|---|---|
| W1 | Bipod and mounted modifiers, idle table | GS registry rows equal own values (L4000) and add no name; no EA figure | not met |
| W2 | VSSM GS ADS +1 against WB timing | no registry row for the GS binding; no EA figure | not met |
| W3 | M4A1 Magwell, BROD3 Cryo, SubsonicFrangible | no registry row; EA notes do not mention them | not met |
| W4 | Reload threshold and delays, Field_440ed7fa | reload rows equal own values (L4000); Field_440ed7fa has no registry row (L4002) | not met |
| W6 | Burst recoil, controller activation, lights, modifier order, class traits, Slim Angled | no registry row beyond package Priority values; no EA figure | not met |
| W7 | Weapon Attributes provider, Field_b30a73ed | no registry row (L4002) | not met |
| W8 | Grid surface and velocity candidates | outside the three methods; no new field association | not met |
| W9 | Jump and landing inventory | no weapon registry row; soldier rows were recorded in L3350 | not met |
| O1 | Ambiguous PiP layouts | no registry row; no EA figure | not met |
| O2 | Riser fields, model precedence, render FOV | no registry row; no EA figure | not met |
| O3 | Optic glint and breath control | no registry row; no EA figure | not met |
| M1 | Regeneration and spotting activation and base values | EA 1.3.3.0 states M45A1 and vz. 61 are subsonic by default, matching their stored 27 / 64.29 ranges (L4001); soldier rows RegenerationDelay 5, RegenerationRate 10, SpotOnFireDuration 0.4 and DefaultSpotDuration 5 were already recorded | partly: official statement added, activation still open |
| M2 | Soldier settings, abilities, suppression, movement | soldier registry rows recorded in L3350; no new consumer | not met |
| M3 | Four soldier file GUIDs | outside the three methods | not met |
| G1 | Mode and map overrides | outside the three methods | not met |

4 raw-offset checks matched.

## L4009 - Audit of earlier negative closures (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4009-audit-negative-closures-evidence-reread.json). - **Byte re-read.** 109 receipts of 116 leads; 65 carry byte-level evidence; 16432 recorded checks over 553 files; 0 differ, 0 files changed, 0 missing.
- **Leads without byte checks.** 45, mostly of 23 to 26 September. Evidence kind as extracted: raw-offsets 23, decoded-values 12, counts-only 7, decision 3.
- **Re-tests by a second route:**

| Lead | Earlier claim | Independent re-test | Result |
|---|---|---|---|
| L34 | SpawnDelay is 0 on all 63 primary weapon files | registry row Shot.SpawnDelay (equal to own value by L4000): 0.0 on 63 of 63 | reproduced |
| L23 | InitialSpeedVariation (Field_661b879d) is 0 on every weapon | registry row present on 8 weapons, all 0.0; own Field_661b879d {0.0: 83, -1.0: 1} over 83 owners | reproduced (one owner outside the 63 holds -1.0 on a path ending in the same hash) |
| L36 | Only the DRS-IAR has a nonzero HeatPerBullet | registry row OverHeat.HeatPerBullet exists on ['drsiar'] only, value 0.0025 | reproduced |
| L21 | Field_54ba3947 and Field_834a710f are 1.0 in both aim branches | own values: {1.0: 152} and {1.0: 152} | reproduced |
| L1 | Field_c2b88435 is a 0/1 flag that differs on a few weapons | own values {0.0: 77, 1.0: 6} | reproduced |
| L48 | Field_bd024e1d stores -1, 2 or 99 | own values {-1.0: 93, 2.0: 1, 99.0: 2} | reproduced |
| L72 | Field_db0fcea2 holds 16 on DB-12 shells | own values {1.0: 79, 16.0: 4} | reproduced (1 elsewhere, 16 on four owners) |
| L116 | Field_8d6d2bc1 is not set on weapon files | own values {0.0: 83} | consistent |
| L7 | Per-weapon spot ranges are stored but no reader was found | L4001 and L4008: stored 27 / 64.29 on two sidearms; the stat screen shows them | claim stands; its consequence (leave the site at 54 / 150) was wrong and is corrected by L4008 |
| L17, L24 | Match Trigger binds recoil and recovery effects; the site shows none | screenshot audit: all 24 Match Trigger panels show recoil amount, recoil variation, Control and Precision equal to the weapon's other panels | site equals the stat screen; a single-fire effect is not displayed there, so the panels neither confirm nor refute it |

- **Lesson.** The earlier closures are accurate about file contents. The weak pattern is 'stored but no consumer found, so the site is left alone' (L7): check such values against the screenshot audit or EA notes before accepting the closure.
- Not re-tested: 35 leads whose claims concern names, routes or counts.

72 raw-offset checks matched.

## L4012 - UI metadata paths (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4012-ui-metadata-paths-review.json). Eleven UI metadata files not read before (seven under `Common/UI/Static/Metadata`, four `CAT_*` tutorial cards) hold display text, icons and references only. Dead end, closed by the operator.

- Hints, without numbers: the two knife descriptions and the Knife Sprint card say sprint speed is higher with a knife out (not on the Sledgehammer); the bipod card says accuracy improves when deployed.
- Reviews: Datamining `reports\metadata-review-2026-10-10`.

11 raw-offset checks matched.

## Checks from the 29 November run (no recording needed)

| Question | Check |
|---|---|
| NSW4 20 Rnd Fast: handling effect missing from `GS_Devgru` ([L4093](ATTACHMENTS.md#sibling-outlier-review-on-2125-l4084-l4093-29-november-2026)) | Panel checked 29 November: ADS 167 ms, move x0.82, Mobility 68, as on the M4A1. The missing gun-sway binding is not visible on the panel; only an aim-spread or sway comparison could show it. |
| Revive time by perk, Soft Landing, Enhanced Perception (L4091). Revive health by class is confirmed (operator, 29 November: 100 from a Support, 50 from other classes) | Revive 2.2 s with Urgent Aid against 4.72 s; no landing slowdown and 15% less fall damage with Soft Landing; spot after 0.25 s for 8 s with the perk. |
| Aim spotting range against zoom and suppression, door-barge block (L4095) | A 2x sight should spot to about 200 m; no fire, ADS or reload for 0.7 s after barging a door. |
| Landing roll, ladder grab while zooming (L4099). Confirmed Kill is confirmed (operator, 29 November: with the perk on the attacker the victim cannot be revived) | Roll after a 10 m drop without ADS: 0 damage against 50, and 50 when holding ADS; no ladder auto-grab while holding ADS. |
| Handstop branches on EF88, BROD 3, M4A1, SG 553R, VSSM: answered (L4098), branch only, no attachment record or equipment entry; the site's 14 offers equal the files | None. |
