# Gadget source evidence

Gadgets are research for a possible future Analyzer section. Vehicles are a separate game category and have their own page, [Vehicles](VEHICLES.md). Cosmetics, skins and artwork are excluded. Sound is out of scope. Battle royale, Granite and Gauntlet mechanics are excluded, and shared objects stay candidates where standard multiplayer use is unproved. Site implementation is not authorized.

This page records what the saved game data says about each gadget: attributed UI text, dated EA statements, stored source values and the selection chains that reach them. It does not say what a gadget does in a match.

**Season 5 (2.1.1.0).** Most values below were read at 1.4.3.5. Where a stated value changed in 2.1.1.0, the new value follows it as `(2.1.1.0: x)`; `registry` means the registry row changed and the file value did not. Derived columns (products, hit counts, EA comparisons) are not recomputed. Source: `builds\2.1.1.0\reports\registry-diff-2026-10-14\` and the 13 October update trace (`2026-10-13-update-2110-post\STAGE6-8-TRACE-RESULTS.md`).

## Evidence classes

Every statement below belongs to one class. A source value can be quoted next to a UI or EA statement, but the page never converts one into the other.

| Class | Meaning | What it cannot prove |
|---|---|---|
| Stored source value | A value in a selected export, read by exact owner, member, offset and hash. | Units, role, activation, default loadout, effective stat. |
| Inherited default | A value on a base-class field the selected export inherits. | That it drives the gadget's behaviour. |
| Attributed UI statement | Exact card or ability text, with its string id and client build. | A join to a gameplay export, or current availability. |
| Dated EA statement | A line from a pinned EA article snapshot, with its version. | That the saved build still behaves that way. |
| Hypothesis | An interpretation with named alternatives and a discriminating test. | Anything. |
| Effective runtime behaviour | Observed or proved operation. | Nothing on this page reaches it. |

**Registry defaults are not selected values.** A selected export's own value must never be replaced by, or averaged with, the registry or leaf default, and the same rule holds when only one of them is known.

A UI number that equals a stored value is recorded as a correspondence. It is not an execution control. Where this page puts them side by side it says so.

Receipts for everything below are in `reference-data/provenance/`, found through [`lead-index.json`](../../reference-data/frosty/lead-index.json). Raw run folders are under `BF6 Datamining/reports/weapon-analyzer-research/`.

## Where earlier gadget findings live

- [Data graph: gadget routes](DATA_GRAPH.md#gadget-routes-hotfix-head-4892087) holds the selection chains traced up to L215 (hotfix Head 4892087), including Spawn Beacon, Ladder, Supply Crate, Decoy, drones, mines and the call-in, launcher, explosive, tools and utility censuses.
- [UI text](UI_TEXT.md) holds the 78 gadget UI records (63 substantive, 12 label or stub texts, 3 missing ids) and the tooltip mapping. [`gadget-ui-metadata.json`](../../reference-data/frosty/gadget-ui-metadata.json) holds their exact text and ids.
- [Gadget research and potential additions](../working/GADGET_SITE_ADDITIONS.md) holds the working proposals and the validation checks that have not been run.

## Transfer census, gadget side (L640, L645, L648)

Moved from the vehicle page, which keeps the vehicle side ([Vehicles](VEHICLES.md#vehicle-semantic-transfer-census-l640)).

[L640](../../reference-data/provenance/frosty-2026-09-30-L640-transfer-census.json) inventories 39 gadget comparison rows, 17 shared vehicle comparison rows and the per-family vehicle stat map. Exact class, descriptor key and field identity permit transfer of configured RateOfFire, MagazineCapacity, reload source fields and Shot.InitialSpeed components. Replenishment and reserve-count semantics are unconfirmed on infantry and do not transfer. Gravity and drag transfer only for the exact infantry projectile schema consumed by `frosty-ballistics.py`; other projectile owners keep their own field identities. M4A1 and L115 extraction controls pass the IEEE float32 contract.

[L645](../../reference-data/provenance/frosty-2026-10-01-L645-weapon-shape-profiles.json) extracted 11 weapon-like gadget firing owners with full source precision. Effective reload totals stay null because the selector and composition are unconfirmed. L648 adds 15 selected gadget, underbarrel or source-only throwable owners, including Breaching Dart, M26 and M320 HE; unsupported AT, TB and Smoke selections stay explicit, and C4, Claymore and M4 SLAM remain included. Durability and named Season 5 validation exclusions stay separate from extraction.

## Displayable gadget stats (L224-L228)

These are the gadget half of the 1 October display-stat run. They keep configured fields, attributed UI or EA statements and unresolved effective stats apart.

| Lead | Result |
|---|---|
| L224 | All 39 comparison rows, 28 current proposals and 78 metadata records classified with separate configured and effective support. |
| L225 | Twelve high-impact mechanic groups keep source or dated EA meanings without an effective numeric consumer mapping (exhausted). |
| L226 | The proposed gadget stat schema maps all 39 candidate rows; site use needs separate authorization. |
| L227 | All 28 proposal rows audited at named-field level, repeated fields mapped to L224. |
| L228 | 130 exact named configured heat operands on 26 selected gadget and underbarrel owners; effective heat and cooldown unresolved. |

## Repair Tool, Defibrillator and Squad Revive (L232)

[L232](../../reference-data/provenance/frosty-2026-10-02-L232-repair-defibrillator-squad-revive.json). Saved utility sources are Head 4892087; matching Head 4909002 copies are byte carry-forward, not new measurements.

| Item | Class | Statement |
|---|---|---|
| Repair Tool range | Stored source value | Named RepairTool_Range stores 2 / 0 / 10, selected by SimEx binding 0. Slot roles, units and query geometry unproved; no effective 2 m range. |
| Repair Tool interval | Stored source value | Apply Damage / Repair Interval stores 0.10000000149011612 / 0.009999999776482582 / 1 (binding 1), vehicle-damage rank 3 / 0 / 6. Shared interval candidate; cadence unproved. |
| Repair amount | Stored source value | Named Repair Amount Per Second stores 40 / 0 / 250 (`Field_42c8b257`, offset 39572 of GRX_Gadgets_Glacier, f32 40.0, re-read 2 October). **40 is not verified health per second.** |
| Repair Tool heat | Stored source value | HeatPerBullet 0.0142000000923872, HeatDropPerSecond 0.4000000059604645, OverHeatDropDelay 0.10000000149011612, OverHeatThreshold 0.15000000596046448, OverHeatPenaltyTime 0.5, named through the M27IAR own-wrapper control. Configured heat is separate from repair rate and cooldown. |
| Repair Tool projectile | Stored source value | Class_23637dce StartDamage and EndDamage 13 / 13, falloff 100 / 200. Hit cadence unknown. DestroyGadget is a selected affector; its IsDisarmingGadget invocation is unproved. |
| Defibrillator | Stored source value | 13-row curve candidate, two six-entry revive affectors, a separate damage affector (ordinary CT Defib_Damage, address 2792). Supercharge selects TraitSprintSpeedMultiplier without a proved setter. Selected true channels: FastSprintRequired, Defibrillator_ManuallyEquipped, CanReviveTeam_WithGadget; unselected IsReviving stores false. |
| Defibrillator charge | Dated EA statement | EA 1.2.3.0: 0.35 s minimum charge before revival, 1 s full charge (charge duration, not total interaction time). Not measured at Head 4909002. |
| Squad revive | Stored source value | Named total time 4.71999979019165 s and Support 2.200000047683716 s (`GRX_Glacier_Soldier`, offsets 24244 and 22900, re-read 2 October), buffer 0.4000000059604645. Provisional HealthRestored affector stores eleven values 100, 90, 80, 75, 70, 60, 50, 40, 30, 25, 20; class rank 6 / 0 is not equated with list slots. Regen selects named rate 10, delay 0, amount 0. |
| Recipient query | Stored source value | Exposes RootTransform, TeamId, SquadId and ReviverPlayerId; no proved predicate, list operation or reach. |

Open: the Squad file `d0a2de18-a7b2-4c3c-9e87-aff6ddc8a180` (two exact child GUIDs) and the FasterRecharge selector owner `aeb43f2c-3c7b-4056-a8f6-f965da671da3`. A Killshot export/import control reproduced; no owner was found in the historical index, and no global absence is claimed. On 4 October 2026 none of the six retained catalogs (Heads 4420709 to 4909067) listed the Squad file GUID or the three other unresolved caller-table GUIDs, while two controls resolved in every catalog ([lookup receipt](../../reference-data/provenance/frosty-2026-10-04-squad-revive-file-guid-catalog-lookup.json)). With no catalog route a guarded capture cannot be requested; that is a lookup limit, not evidence the file is absent from the game.

Operator description of revives (4 October 2026; not measured): Support can drag and revive any teammate to half health and has a buff that speeds up revives; Support's defibrillators revive to half health on a tap and to full health when fully charged; any class can drag and revive squadmates to half health.

## Regeneration and healing schemas (L229)

[L229](../../reference-data/provenance/frosty-2026-10-02-L229-gadget-regen-healing-effect-schemas.json), Head 4909002 with historical comparison.

| Item | Class | Statement |
|---|---|---|
| Regeneration affectors | Stored source value | Three affectors share root key `12c2e0050200181dda3acd681d713afb` and entry key `4c0e9affce5b0ddafd22b9f84a957a3e`. FasterRegen 30 / 2.5 / 0 (enum 0, Boolean false); Hemostatic 12.5 / 2.5 / 0 (enum 2, Boolean false); post-revive inline 0 / 0 / 0 (enum 0, Boolean true) importing named rate 10, delay 0, amount 0; baseline named declarations 10 / 5 / 0. The Boolean and enum operations are unnamed. |
| Pouch and Crate healing | Stored source value | Share root key `3ee7f406b86151f14a9e86c1c739f345` and entry key `1c1c478ebbf923a9ac8ef7ae4b6e26c2`; both store 0 / 20 / 2.5 candidates. `Field_33d6811e` is true for Pouch and false for Crate. The healing entry differs from regeneration, and a shared wrapper identity does not transfer field or Boolean meaning. |
| Enum key census | Stored source value | The exact regeneration enum-key reverse field-reference check finds one typed field user in each of the current and historical descriptors (the regeneration entry). A descriptor census, not an instance census or operation control. |
| Cover and CB90 health | Stored source value | Each declares its own `Field_9040392c` under a different key; their shared base does not. MaxHealth transfer between them is invalid. |

No operation control (add, replace or multiply) exists for any of these. Equal numbers and common wrappers do not name one.

## Supply, medic and ActiveMedic (L233)

[L233](../../reference-data/provenance/frosty-2026-10-02-L233-healing-resupply-functional-dossiers.json). UI text is from client 1.4.3.1, Head 4892087; source is 1.4.3.5, Head 4909002, where stated. Granite and BR material is excluded; Standalone Medic Crate and Ammo Bag are identity candidates, not confirmed multiplayer items; Supply Drop has no relevant multiplayer caller.

| Item | Class | Statement |
|---|---|---|
| Supply Pouch | Attributed UI statement | UI `CF806780`: single-use pouch that replenishes ammo and medical supplies for the owner or teammates; fully restores health and a portion of ammo capacity for primary and secondary weapons (text unchanged in 2.1.2.0 and 2.1.2.5). |
| Supply Pouch | Stored source value | Provider selects five effect entries (auto-replenish, GasMask and NVG resupply, three ammo rows to PrimaryWeapon and Sidearm). Unnamed lifetime candidate 60 and UI-only 30 / 15 classified. Resource and mode applicability of the GasMask and NVG effects is unproved. |
| Supply Crate / Supply Bag | Stored source value | Pickup reaches enable and callback graphs (RIDs `4416c7136c35d68f`, `0ec7446691fdd4a3`); the callback binds the self-speedup affector. AmmoCrate selects PrimaryWeapon and Sidearm. Crate parents select the MedicCrate healing affector: two null-reference f32 wrappers with literals 0 and 20, a direct 2.5, three false flags; its selector selects the Ignore_Damage token, a configuration token and not damage immunity. |
| ActiveMedic (Restock Allies) | Attributed UI statement | UI `B29284A3`: "Resupply and heal nearby friendly forces for 10 seconds. Reviving teammates takes only 1.7 seconds." Both Support paths select ActiveMedic (slot 3); Support path 2 selects CrateResupplyPlus (slot 0). KST children store Boolean false with unknown polarity. |
| Pouch and crate rules | Dated EA statement | EA 1.0.1.0: deployed pouches cannot be picked up, vehicle healing removed, pouches grant one extra C4 as overstock and use repair-station-style over-time healing. |

**Open question: the 1.7 s revive.** No source value for 1.7 was found. The squad-revive source stores 4.72 s and Support 2.2 s (L232). Whether the ActiveMedic state shortens the revive, and where 1.7 comes from, is unresolved.

Ready prediction (not dispatched: revive time is not a site number today): a squad drag revive takes 4.72 s for a non-Support, 2.2 s for Support, and 1.7 s for Support with ActiveMedic active (1.7 from the UI text only). The check is frame counting on existing footage from the trusted creators, with no new recording request. Whether 4.72 s includes the 0.4 s buffer is unknown, so a footage check should report both readings.

The Vehicle Supply Crate side of this run is on the [vehicle page](VEHICLES.md#from-the-gadget-runs-vehicle-supply-crate-and-cover-health-channels).

## Protection and concealment (L234)

[L234](../../reference-data/provenance/frosty-2026-10-02-L234-protection-concealment-functional-report.json), from `CURRENT_REPORT.md` and `current-handoff.json`. The run's earlier `blockers.json` is stale and not used.

| Item | Class | Statement |
|---|---|---|
| MP-APS and EIDOS | Stored source value | `VEH_Gadget_MPAPS` object 38 and `VEH_Gadget_EIDOS` object 40 select feature exports; each feature selects the logic SimEx. Named AliveTimer 5.0 / 0.0 / 50.0, MaxIntercepts 3 / 1 / 10 (`Field_42c8b257 / Field_c06d0cbb / Field_3ff76ddb`: DefaultValue, LowerBound and UpperBound, [L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)), EIDOS Max Intercept Range 5.0 / 0.0 / 20.0 and a Previous Targets state. **Only the serialized association is closed.** Compiled feature boundaries (RIDs `3ca94ebf63445fbd`, `ff4984bf5104a851`), projectile predicates and recharge stay opaque, and neither "3 effective intercepts" nor 5 s or 5 m is claimed. |
| MP-APS and EIDOS | Attributed UI statement | UI `3F62B7B5`: larger projectiles including missiles, mortars and tank shells, up to 3 per activation window after initial detection. UI `67725988` (EIDOS, card-labelled GPDIS): thrown and launched grenades, up to 3 per detection-started window. The UI 3 and stored MaxIntercepts 3 are a correspondence, not a control. |
| Hemostatic | Stored source value | Affector_AutoRegen_HemostaticSmoke RegenerationRate 12.5, RegenerationDelay 2.5, RegenerationAmount 0.0 (re-read 2 October); enum member 2 qualified but unnamed. |
| Hemostatic | Attributed UI statement | UI `41BB4EBC`: revival 2.2 s, regeneration 12.5 hp/s after 2.5 s, slower bleedout. The 12.5 and 2.5 match the stored values and 2.2 matches the Support squad-revive time (L232). Units and activation are unproved. |
| Deployable Cover | Stored source value | Four named part associations (all Front); four f32 200.0 operands (DamageZones offsets 340, 548, 756, 1028, re-read; no HP or total claimed); selected suppression -100 and explosive 0.5 candidates. Zone health operation unproved. |
| Smoke, M320 Smoke, Flashbang, Concussion, mask | Attributed UI statement | UI `61638249` (Smoke Grenade: concealment, clears infantry markers within the radius), `3A7EE575` (M320 Smoke), `7D174130` (Flashbang: blindness scaled by proximity and line of sight), `B8B7884E` (Concussion: disorientation, temporary ADS and sprint prevention), `71DC2D9B` (protective mask against VL-7 disorientation). Source selections and parameters are in the run report. M320 Flash has no established standard multiplayer projectile selection. No standard multiplayer armor mechanic was established. |
| Fixes | Dated EA statement | EA 1.1.2.0 (2025-11-18): Deployable Cover persistence after vehicle destruction fixed; MP-APS smoke propagation between friendlies fixed; GPDIS placement-preview interference fixed. |

## Deployment and lifecycle (L235)

[L235](../../reference-data/provenance/frosty-2026-10-02-L235-deployment-lifecycle-functional-handoff.json). Historical Head 4892087 and 1.4.3.5 Head 4909002, each stated; current byte equality is checked per asset.

| Item | Class | Statement |
|---|---|---|
| Spawn Beacon | Attributed UI statement | UI `3A5A0145`: single-use deploy point for the operator and each squad member; constant sound audible to hostiles; inactive after the owner deploys; squad-member deployment disabled in Small Scale Battles. Inactive is not necessarily destroyed. |
| Spawn Beacon | Stored source value | Ability, CUST, WB, Shot to the base VEH export. Ammo 1 / 1 / -1, AutoReplenishMagazine true, rounds -1 (a resource tuple, not an active count or unlimited uses). Killswitch Boolean false has unproved polarity. |
| Ladder | Stored source value | Separate deployed mesh, physics and LadderConfig; one plain interaction branch against three Assault branches including LadderTop (not three active ladders); vector (0.5, 3.84, 0.249939) without units; persistence exports 30 and 6 are not proved cooldowns. UI: higher vantage points; placement angle can enable bridge or ramp use. |
| Recon and common drone | Stored source value | Selected TimeToLive and OutOfBounds branches; three attached-projectile battery-drain multipliers, Drone_MaxLifetime, NormalizedRemainingLifetime, detonation on lifetime elapsed or destroyed and nearby-explosive range. Nine current parameter exports carry operands but no proved capacity or lifetime. Payload-drone and SP rows (operands 2.0 and 0.35) are SP routes, not multiplayer evidence. |
| EOD Bot | Attributed UI statement | Remote robot for repair, objective arming and disarming, gadget disruption and deployment; self-destructs after remote M-COM arming completes. Aim tuple -180 / 180 / -22 / 45 and a durability-like 75 are unnamed configured values without units. |
| NVG | Stored source value | WB and client imports reach a captured relay and Subsurface lighting (two captures at Head 4909002). Mutator triplets MaxDuration 51 / 1 / 99, Degradation_Start% 0.25 / 0 / 1, MaxExposureOffset -2 / -10 / 0 (`MutatorDatabase_CH1_S02`, re-read 2 October). UI for both NVG records is only "NVGs". |

## Detection, jamming and designation (L236)

[L236](../../reference-data/provenance/frosty-2026-10-02-L236-detection-designation-functional-result.json). UI is historical Head 4892087 card text; EA statements are dated and snapshot-pinned. Audio findings in the run are excluded.

| Item | Class | Statement |
|---|---|---|
| T-UGS | Attributed UI statement | UI `37A814D7`: spots moving enemies, vehicles and gadgets; crouching or prone infantry can evade; team world and minimap marks. |
| T-UGS | Stored source value | Vehicle and gadget flags true; SpottingRadius payload 15, duration 2, pulse delay 1.5, Intel radius multiplier 1.5, ShadowSpeedThreshold 4; Ammo 1 / 1 / -1. Seven subsets of three query ids are unmapped filter clues; anonymous 75 / -1 / -1 operands are kept apart from named parameters. |
| T-UGS | Dated EA statement | The owner's death no longer destroys the device; spotting persistence after the owner respawns improved. |
| MTN-55 / proximity | Attributed UI statement | UI `EE72583F`: spots enemies within visible range; one scan per second; two-second mark; world and minimap marks. EA 1.3.1.5 describes enemy-soldier spotting reliability. |
| MTN-55 / proximity | Stored source value | Vehicles true, gadgets false, LOS true; radius payload 7; pulse 1 and duration 2. **The UI timing and the stored pulse and duration correspond; that is not an execution control.** Primary owner selection is a candidate. |
| Mobile Jammer | Stored source value | Radius default 10, Ammo 1 / 1 / -1, AutoReplenishDelay 45 (source only); NumJams is not a cap. UI `2C7891A8`: carried or tossed, temporary effect on enemy equipment. |
| Drone gadget disruption | Dated EA statement | EA 1.3.2.0: close targets through walls, distant targets need line of sight, no threshold stated. Source candidates: max-distance 80, max-angle 2.5, thresholds 12 / 18 / 25; DestroyGadget has unmapped 1000 fields; no damage amount proved. UI `34F9718C`. |
| PLD / Laser Designator | Stored source value | Zoom distance candidates 80 / 180 / 360 / 540, angles 10 / 3.75 / 1.875 / 1.25; duration candidates 5 / 30 / 20, MarkTarget 15, laser progress 0.5. Dated EA: 20% lock-range benefit (1.3.1.0), designation 20 to 9 seconds. The EA 9 s, source 5 / 30 / 20 and MarkTarget 15 stay distinct. UI `8DE53FB4`, card association ambiguous. |
| Tracer Dart affector | Stored source value | EnableLocalLocking, TemporarilyDisabled, RemoveProjectile, Destroy, Stop, Valid and TTL carry **null defaults** (no zero or false claim). UI `5F6B5F0A`; EA 1.4.2.0: marked targets can lock via launchers. Do not compare with the projectile's TimeToLive 20 below. |
| HSS / Lancet | Attributed UI statement | UI `72DE420D` (internal name Lancet, display DGMK4; no UI-to-gameplay join). Selected chain and ammo configuration at Head 4892087; the current chain is in the selection-chain section. |

## Gadget projectiles and explosions (L230)

[L230](../../reference-data/provenance/frosty-2026-10-02-L230-gadget-projectile-explosion-values.json), Head 4909002. Names come from the exact current IGLA declaring-schema control where the gadget's own wrapper names nothing.

| Gadget | Class | Values |
|---|---|---|
| IGLA | Stored source value | Own Damage 100, Drag 0, MaxSpeed 640, InitialSpeed 500, TimeToLive 40. The MaxSpeed registry leaf is 480 and separate. The declaring key differs from the older L152 key; no historical transfer. |
| Stinger (gadget) | Stored source value | Own wrappers zero. Controlled-schema Damage 100, Drag 0, MaxSpeed 400, with inherited InitialSpeed 350 and TimeToLive 18. |
| TracerDart projectile | Inherited default | InitialSpeed 350, TimeToLive 20 (owner-01, offsets 336 and 340, re-read 2 October). Inherited declared default; not shown to be the effective launch speed or lifetime. **This is the projectile, not the Tracer Dart affector** whose TTL is a null default. |
| Airburst | Stored source value | Primary InitialSpeed 250, TimeToLive 0.25; lingering object InitialSpeed 0, TimeToLive 5 (not an own Airburst wrapper and not the effective fire duration). Lingering damage affector holds four unnamed tuples. |
| Incendiary | Stored source value | Primary InitialSpeed 300, TimeToLive 10, own DamageMultiplier 1; MinimumBlastDamage hash absent in the seven-slot array. |

The Airburst and Incendiary primary explosion roots are the same nonexported class (key `a57116aedf259bd743cedc6f7d0622f5`); no member or value transfers between them.

## Selection chains (L231)

[L231](../../reference-data/provenance/frosty-2026-10-02-L231-gadget-selection-chains.json). Exact source edges only; no UI join, activation owner or runtime behaviour.

- Lancet / HSS Equipment, Ability, Feature, TrackAndDestroy: three exact current pointer checks pass at Head 4909002 (two-owner safe capture, no failures). This closes the missing-current-owner gap the detection run left.
- Claymore projectile to `SimEx_ClaymoreFrag`: exact source pointer, import pair and target export; no fragment behaviour.
- AT Mine ([L237](../../reference-data/provenance/frosty-2026-10-04-L237-atmine-current-continuity.json)): ten historical selected owner, member, import, local and channel relationships retain source continuity. Five owners captured at Head 4909067 are byte-identical to their Head 4892087 inputs. The channel targets remain retained Head 4909002 collection inputs; the independent review also found them byte-identical to raw inputs pinned at Head 4892087. No fresh Head 4909067 channel capture is claimed. Activation, arming, recipients, damage, mine count and lifecycle behaviour remain unproved.
- Deployable Mortar ([mapping receipt](../../reference-data/provenance/frosty-2026-10-04-deployable-mortar-continuity.json)): seven known selection checks retain continuity from WB through VB local objects 1, 48 and 50 to the exact FeatureEx export and its child ResourceRef `20827a2678e50d17`. WB and VB are saved Head 4909002 inputs; FeatureEx was captured at Head 4909067; each equals its own Head 4892087 historical raw input. The ResourceRef stays opaque; no standard-MP admission, placement, ownership, arming, removal, lifecycle operation or runtime behaviour is established.
- Drones: two separate chains; the Recon-to-TRV150 variant join is unproved.
- Proximity: an unknown-role Shot field reaches a SimEx detector dependency; the primary projectile object stays separate.
- T-UGS and Proximity share the declared query-result type; parameter comparison covers eleven current detector values and keeps MTN-55 timing as a comparison clue only.
- Airburst and L154: Equipment, Ability, CUST, WB and a separate PF root reach the lingering and FireRadius exports; no equipment-to-PF bridge.

## Method limits

- **No compiled utility operation reader** was found in the inspected inventory (L190 stays blocked). Repair, supply, revive and regeneration operations are therefore unnamed. The enum and curve readers (L1001, L1002) do not read the utility format. This is a limit of what was inspected, not proof that no reader exists.
- A name, equal scalar, wrapper identity or authored port is insufficient to name an operation.
- UI-to-source number matches (Hemostatic 12.5 and 2.5, MP-APS 3, MTN-55 1 s and 2 s, revive 2.2 s) are consistent with each other, which makes them good questions for a future capture, not controls.

## L3307 - Stored values for every gadget stat entry (9 October 2026)

`Categorization_Gadgets` holds 68 entries. `scripts/frosty-roster-values.py` traced each from its GUID list to its defining object, its carrier files and the damage, blast and projectile fields those files reach, and joined named `GRX_Gadgets_Glacier` rows. 63 entries have a defining object, 60 have own values, 44 have registry rows and 53 have a UI name. Five have no value of any kind: the two underbarrel shotgun entries (`gad_ubsg_buck`, `gad_ubsg_slug`: no saved file contains their GUIDs) and the three underbarrel launcher entries (`gad_ubl_gl_he`, `gad_ubl_gl_smoke`, `gad_ubl_gl_tb`: carried by rifle ability files in the weapon tree, not decoded in this pass).

Evidence class: stored source values with raw-offset checks (11,854 checks over 470 files, all matched, shared with the vehicle rosters). Registry rows are joined by owner name or by a hand-reviewed name table; UI names are a hand name table. None of this shows units or runtime use, and registry defaults are recorded separately from own values.

Per-entry tables, the unresolved list with what was searched, and the open questions with an in-game test for each are in `docs/working/ROSTER_VALUES.md`. Data: `reference-data/frosty/roster-values.json`, `roster-registry-vs-own.json`, `roster-registry-name-joins.json`, `roster-display-names.json`. Receipt: `reference-data/provenance/frosty-2026-10-09-L3307-roster-values.json`.
## L3308 - Lock-on values (9 October 2026)

Every lock-on weapon points at one or more locking controller objects (`Class_9a3efaa2`); 106 such objects sit in 62 saved gadget and vehicle files. Six of their fields are named by equality with registry rows of the same controller: lock time, unlock time, release time, release-on-new-target time, minimum range and ray length. All values are in `reference-data/frosty/locking-controllers.json`; 636 raw-offset checks matched.

| Weapon file | Own objects: lock time / unlock / release / release on new target / ray length / minimum range |
| --- | --- |
| `WB_Stinger` | 1.5 / 0.5 / 1.5 / 1 / 650 / 0 and 1 / 0.5 / 1.5 / 1 / 750 / 0 |
| `WB_IGLA` | 1.8 / 0.5 / 1.5 / 0.1 / 600 / 39 and 1.2 / 0.5 / 1.5 / 0.1 / 800 / 39 |
| `WB_Javelin` | 1.8 / 0.5 / 1.5 / 0.1 / 650 / 39 and 1 / 0.5 / 1.5 / 0.1 / 750 / 39 |
| `WB_MBTLAW` | 3 / -1 / 5 / 0.5 / 650 / 0 |
| `WB_PLD` (laser designator) | 1.2 / -1 / 1 / 1.5 / 750 / 0 and 1.2 / -1 / 1 / 1.5 / 650 / 0; the registry agrees (lock 1.2 on both, ray 750 and 650; L4126) |
| Fighter air-to-air (`F22`, `SU57`) | 1 / -1 / 0.5 / 1.5 / 800 / 0 and 0.625 / -1 / 0.5 / 1.5 / 800 / 0; registry 665 default and 800 painted, lock time 1 for both |
| Attack helicopter air-to-air | 1.25 / -1 / 0.5 / 1.5 / 800 / 0; registry 650 default and 780 painted |
| Mobile AA missile (`Gepard`) | 1 / -1 / 0.5 / 1 / 800 / 0 and 0.625 / -1 / 0.5 / 1 / 800 / 0; registry 650 default and 780 painted |
| Air-to-ground (`F16`, `JAS39`, `AH64E` gunner) | 0.75 / -1 / 0.5 / 1.5 / 800 / 0; registry equal |
| IFV homing missile (`Bradley`, `CV90`) | 0.75 / -1 / 1.5 / 1 / 800 / 0; registry equal |

The registry also stores `Vehicle_HUD_Locking_PainterPainterMaxDuration` 9, `PLD_World Lock On Time`, `PLD_World Locking Cooldown` and `LockingTimeMultiplier` rows. EA's 1.3.1.0 note of a 20% lock-range bonus on painted targets corresponds to the registry's 650 to 780 pair, and its 20 to 9 second designation change to the stored 9; both are correspondences, not controls.

Open: which object of a pair applies to a painted target; whether a match uses the registry rows or the own objects (they differ only in the ray length of air-to-air default controllers); units; the gadget that owns the registry's `PrimaryLockingController` (1.5, ray length 687.5) and `SecondaryLockingController` (1.4, 550). In-game test: with a Stinger, time the lock tone on a hovering helicopter at a fixed range, unpainted and then laser-painted, and find the longest range at which each locks; 1.5 s against 1 s and a range ratio near 650 to 750 would identify the pair. Receipt: `reference-data/provenance/frosty-2026-10-09-L3308-locking-controllers.json`.

## L3309 - Recon drone, laser designator and sensor spotting values (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3309-spotting-detection.json). Dataset: `reference-data/frosty/registry-spotting-detection.json`. Registry defaults from `GRX_Gadgets_Glacier` (Lancet rows from `GRX_Gadgets_Glacier_CH1_S02`), each read back at its raw offset; meaning is read from the row name, and units and use in a match are unconfirmed. Soldier spotting rows are in [SOLDIER.md](SOLDIER.md).

| Gadget | Rows | Stored defaults |
|---|---|---|
| Recon drone | `Drone_Controlled_Max Spotting Distance_ZoomLevel 0 / 1` | 60 / 160 (uncontrolled rows equal) |
| Recon drone | `Drone_Controlled_Max Spotting Angle_ZoomLevel 0 / 1` | 10 / 5 |
| Recon drone | `Drone_GadgetSpotting_Spotting Radius`, `_Time Intreval` | 40, 1.5 |
| Recon drone | `Drone_Lock On Gadgets Max Distance`, `Max Angle` | 80, 2.5 |
| Recon drone | `Drone_Destroy Gadget Cooldown`, `Lock On Time` | 5, 0 |
| Recon drone | `Drone_MaxLifetime`, `_Granite` | 80, 45 |
| EOD bot | `EODBot_GadgetSpotting_Spotting Radius`, `_Time Intreval`, `EODBot_Max Detection Distance` | 40, 1.5, 40 |
| Laser designator | `PLD_Controlled_Max Spotting Distance_ZoomLevel 0..3` | 80 / 180 / 360 / 540 |
| Laser designator | `PLD_Controlled_Max Spotting Angle_ZoomLevel 0..3` | 10 / 3.75 / 1.875 / 1.25 |
| Laser designator | `PLD_Handheld Spotting Max Distance`, `Angle` | 500, 10 |
| Laser designator | `PLD_*_Soldier / Gadget / Vehicle_SpottingDuration` | 5 / 20 / 30 (handheld and deployed equal) |
| Laser designator | `PLD_SpotVehicleOnLaserPaintProgress` | 0.5 |
| Lancet | `Lancet_HipFire / ZoomLevel1 / ZoomLevel2_Max Detection Distance` | 30 / 60 / 80 |
| Lancet | `Lancet_MaxDetectionRange_UAV`, `Lancet_Spot Duration Of Driver` | 450, 5 |
| T-UGS | `TUGS_Spotting Radius`, `Delay Between Spotting Pulses`, `Spotting Duration` | 15, 1.5, 2 (as recorded earlier) |
| Proximity grenade | `ProximityGrenade_Spotting Radius`, `Delay Between Spotting Pulses`, `Spotting Duration` | 7, 1, 2 |

The laser designator spot durations (5 / 20 / 30) equal the soldier registry's default, gadget and vehicle spot durations.

Open, with the test that would settle each:

- Recon drone range: fly at a stationary enemy and note the distance at which they are marked without zoom (stored 60) and with zoom (stored 160); check whether deployed gadgets are marked within 40 m.
- Laser designator range by zoom level: mark a vehicle at 150 m, 300 m and 500 m at each zoom step.
- Whether the recon drone also uses the `GRX_Characters` cylinder rows: hover above an enemy without aiming at them and note whether they are marked.

## L3310 - Gadget counts, replenish, cooldown and effect rules (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3310-gadget-rules.json). Dataset: `reference-data/frosty/registry-gadget-rules.json` (517 rows, each default read back at its raw offset). Registry defaults from `GRX_Gadgets_Glacier` and `GRX_Gadgets_Glacier_CH1_S02`; own asset values are in L3307. Meaning is read from row names; units and use in a match are unconfirmed.

Ammunition and replenish rows by registry owner (`-1` is stored as written; its meaning is not established):

| Owner | Magazine capacity | Magazines | Initial ammo | Auto replenish magazine | Auto replenish rounds | Auto replenish delay |
|---|---|---|---|---|---|---|
| `AT4_Weapon Blueprint` | 1 | 2 | -1 | true | -1 | 30 |
| `AirburstIncendiary_Weapon Blueprint` | 1 | 3 | -1 | true | -1 | 30 |
| `AntiTankGrenade_WB` | 1 | 2 | -1 | true | -1 | 30 |
| `ConcussionGrenade_WB` | 1 | 1 | -1 | true | -1 | 30 |
| `Defibrillators_Equipped_WB` | 1 | 3 | 3 | true | -1 | 4 |
| `DeployableCover_WB` | 1 | 1 | -1 | true | -1 | 30 |
| `DeployableMortar_WB` | 1 | 1 | -1 | true | -1 | 90 |
| `Drone_Weapon Blueprint` | 1 | 1 | -1 | true | -1 | 30 |
| `Flashbang_WB` | 1 | 1 | -1 | true | -1 | 30 |
| `Gadget_ATMine_WB` | 1 | 3 | -1 | true | -1 | 10 |
| `Gadget_SupplyCrate_WB` | 1 | 1 | -1 | true | -1 | 15 |
| `IncendiaryGrenade_WB` | 1 | 1 | -1 | true | -1 | 30 |
| `Javelin_Weapon Blueprint` | 1 | 3 | -1 | true | -1 | 30 |
| `M18Claymore_WB` | 1 | 1 | -1 | true | -1 | 30 |
| `M4SLAM_WB` | 1 | 3 | -1 | true | -1 | 15 |
| `MBTLAW_Weapon Blueprint` | 1 | 3 | -1 | true | -1 | 18 |
| `MPAPS_WB` | 1 | 1 | -1 | true | -1 | 18 |
| `MiniV40_WB` | 1 | 2 | -1 | true | -1 | 30 |
| `PLD_Controlled_VehicleWeaponComponentData` | 1 | 0 | 0 | false | -1 | 5 |
| `PLD_Handheld_Weapon Blueprint` | 1 | 1 | 1 | true | -1 | 15 |
| `PTKM1R_WB` | 1 | 1 | -1 | true | -1 | 21 |
| `RPG7V2_Weapon Blueprint` | 1 | 3 | -1 | true | -1 | 18 |
| `RepairTool_Weapon Blueprint` | -1 | -1 | -1 | false | -1 | 5 |
| `SmokeGrenade_WB` | 1 | 2 | -1 | true | -1 | 18 |
| `SniperDecoy_WB` | 1 | 3 | -1 | true | -1 | 12 |
| `SpawnBeacon_Weapon Blueprint` | 1 | 1 | -1 | true | -1 | 30 |
| `Stinger_Weapon Blueprint` | 1 | 3 | -1 | true | -1 | 18 |
| `SupplyPouch_WB` | 1 (2.1.1.0: 3) | 3 (2.1.1.0: 1) | -1 | true (2.1.1.0: false) | -1 (2.1.1.0: 1) | 39 |
| `TUGS_Weapon Blueprint` | 1 | 1 | -1 | true | -1 | 30 |
| `ThrowingKnife_WB` | 1 | 5 | -1 | true | -1 | 15 |
| `TracerDart_Weapon Blueprint` | 1 | 3 | -1 | true | -1 | 9 |
| `VB_VEH_DeployableMortar_HE Shell` | 1 | -1 | -1 | false | -1 | 8 |
| `VB_VEH_DeployableMortar_Smoke Shell` | 1 | 3 | 0 | true | -1 | 45 |
| `WB_AdrenalineShot` | 1 | 1 | -1 | true | -1 | 45 |
| `WB_C4` | 1 | 4 | -1 | true | -1 | 30 |
| `WB_M26Mass` | 5 | 2 | -1 | true | -1 | 60 |
| `WB_VehicleSupplyCrate` | 1 | 1 | -1 | true | -1 | 120 |
| `X95BRE_BreachingDart` | 1 | 3 | -1 | true | -1 | 15 |

The 2.1.1.0 values in this table are registry-row changes, as everywhere in this table; the
`SupplyPouch_WB` file also changed (6,462 to 8,554 bytes) and its own tuple was not re-read.
Of the nine changed `GRX_Gadgets_Glacier` values, this page annotates five (the four Supply
Pouch values above and the frag bounce delay below) and leaves four off: Supply Pouch
`ReloadTime` 0 to 1 and the second `AutoReplenishRounds` field (`Field_c06d0cbb`) -1 to 0,
`AssaultLadderConfig.RampAngle` 52 to 45, and a bare `Range` row 3 to 15 whose owner the row
name does not give (`builds\2.1.1.0\reports\registry-diff-2026-10-14\registry-diff.tsv`).

### Supply Pouch in 2.1.2.5 (26 November 2026)

Patch note: "Reduced the delay before firing a weapon after throwing a Supply Pouch." Traced on
2.1.2.0 against 2.1.2.5, each build decoded with its own descriptors (run folder
`reports\weapon-analyzer-research\2026-11-26-update-2125\SP-supply-pouch`; controls: the change
below found, and byte-identical `SmokeGrenade_WB` gives no rows).

| Where | Field | 2.1.2.0 | 2.1.2.5 | Status |
|---|---|---|---|---|
| `GRX_Gadgets_Glacier` row `SupplyPouch_WB…PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | `Field_42c8b257` | 1.0 | 0.1 | Named by the row; the registry overrides the file. Found by the hotfix check and the registry diff |
| `SupplyPouch_WB` own `ReloadTime` | `Field_85ff24a0` | 1.0 | 1.0 | Unchanged; overridden by the row above |
| `SupplyPouch_WB` object 8 (`Class_01419c76`) | `Field_279679c7`, `Field_2e9bf47e`, `Field_31b5942c` | 0.1, 0.2, 0.2 | 0, 0, 0 | Unnamed. Decoded diff and raw bytes agree (offsets 0xD5C to 0xD6C). Frag, smoke, flashbang, Mini V40, anti-tank grenade and throwing knife store 0 / 0 / 0 there |

History of the registry row: 0 before 2.1.1.0, 1 from 2.1.1.0, 0.1 from 2.1.2.5. Every other
thrown gadget's row and file hold 0.1 (the M26 Mass 3.53), so the pouch now matches the
grenades. Nothing else about the pouch changed: carried count, replenish, ammunition and healing
effects, throw speed and the UI text are equal on both builds.

Stored on 2.1.2.5 (one worker read; values that confirm an earlier lead say so):

- Magazine 1, magazines 3, initial ammo -1; auto-replenish on, rounds -1, delay 39 (named
  registry rows; confirms L217). Granite (REDSEC) replenish modifiers 1.5 and 0.3333 (pairing
  with the pouch a candidate).
- Thrown at `InitialSpeed` z 20 (grenades 25, Supply Crate 6.5); thrown pouch and supply sphere
  `Field_5ef7b9a1` 60 (the hash is TimeToLive elsewhere; here a candidate).
- Ammunition entries 0, 1, 2: `Field_5b881d59` 2, 3, 4 (unnamed; confirms L3315; which weapon
  class takes which entry is not stored in a read field). Healing 0 / 20 / 2.5 (confirms L3315).
- The supply sphere lists ten effects: healing, ammunition, auto-replenish, gas mask,
  NVG resupply and five REDSEC ammunition pouches (1.0 each).
- Not found: cooldown, pickup radius, gravity, gas mask and NVG amounts. The "health regeneration
  25 for 4" in the Supply row below is not in the gadget registry on 2.1.2.5: the rows were removed.
- Open: whether the 0.1 registry value is the whole throw-to-fire delay at run time, and what the
  three zeroed object-8 fields are. A timing from throw to the next shot would settle both.

The three zeroed fields, follow-up (26 November 2026; census script and outputs in the session
scratchpad, not kept: `frosty-ebx-decode.py` over every `*_WB`, `WB_*`, `VB_*` and
`* Weapon Blueprint` file of `builds\2.1.2.5\capture\collection`, 143 objects of
`Class_01419c76` in 139 files):

- Object 8 is the pouch's `WeaponEntityData.WeaponFiring` block. The registry row names give
  the path (`SupplyPouch_WB.WeaponEntityData.WeaponFiring.PrimaryFire…`), and object 8's
  `Field_e29fe7dd` points at object 1, which holds `ReloadInfoArray`. So `Class_01419c76` is the
  weapon-firing class, the same one that carries the deploy index (`Field_2c3e0fbf`) and the
  deploy-time array import on every weapon.
- After the change the pouch's block equals the frag grenade's in every stored number and
  flag. The change made the pouch a standard thrown gadget; it did not give it new values.
- The old values 0.1 / 0.2 / 0.2 were the same on 1.4.3.0, 1.4.3.5, 2.1.1.0 and 2.1.2.0 (each
  build decoded with its own descriptors). They were not part of the 2.1.1.0 change that set the
  registry delay to 1, and no other blueprint on 2.1.2.5 holds that combination.
- Values by kind of item, in the order `Field_279679c7`, `Field_2e9bf47e`, `Field_31b5942c`:

  | Items | Values |
  |---|---|
  | 69: all 63 primary weapons, plus battle pickups, two launchers and an underbarrel | 0, -1, -1 |
  | 38: six sidearms and most gadgets (launchers, tools, mines) | -1, 0, -1 |
  | 20: aircraft and drone weapons, call-ins, other gadgets, one sidearm | -1, -1, -1 |
  | Frag, smoke, flashbang, Mini V40, anti-tank grenade, throwing knife, and now the pouch | 0, 0, 0 |
  | Concussion, incendiary, proximity | 0, 0.3, 0 |
  | Defibrillator (equipped) | -1, 0.05, -1 |
  | Mobile Jammer | -1, 1.5, -1 |
  | Decoy | 0.1, -1, -1 |
  | NVG | 0.1, -1, 1.0 |
  | UAV Overwatch | 0, -1, 0 |
  | Adrenaline Shot | -1, -1, 0 |

  -1 reads as "not set". The set values are short times (0.05 to 1.5), which fits delays in the
  firing block, but nothing stored says which delay each one is.
- Names: not recoverable from the files. No registry (`GRX_*`) has a named row for a direct
  member of `WeaponFiring` other than `PrimaryFire` (3,292 name hits in `GRX_Weapons`, all
  `WeaponFiring.PrimaryFire`). The field hashes are not plain djb2 or FNV of a name (`ReloadTime`
  does not hash to `85ff24a0` under either).
- Still open: which delay each field is. A throw-to-fire timing on 2.1.2.5 cannot separate them
  from the registry change, because both shipped together.

EA patch notes that name the pouch (all 26 update pages from 1.0.1.0 to 2.1.2.5 read on 27
November 2026; own-words summaries; "Supply Bag" is EA's other name for it):

| Update | What the notes say |
|---|---|
| 1.0.1.0 | Cannot be picked up once deployed; no longer heals vehicles; no longer pushes players into geometry; pings like a repair station; resupplies as intended and gives one extra C4 |
| 1.1.1.0 | Fix: sometimes did not resupply |
| 1.1.2.0 | Fix: interaction logic (with the Assault Ladder) |
| 1.1.3.0 | Initial heal on deployment removed, heals over time only; ammunition setup corrected; a thrown pouch now favours players who are low or have asked for health or ammunition |
| 1.2.1.0 | Fix: the player did not return to the previous weapon after a throw and kept throwing pouches |
| 1.3.1.0 | Portal: the Supply Bag resupply type gave nothing; now two magazines for primary and secondary and 20 health per second |
| 1.3.3.0 | Fix: Goliath pouches absorbed by nearby friendlies |
| 1.4.2.0 | Fix: now breaks glass when thrown through it |
| 1.4.3.0 | Fix: Saboteur accolade awarded for destroying your own Supply Bag |
| 2.1.1.0 | Description corrected to full health and partial ammunition. REDSEC: Support's first gadget; can drop as ambulance loot; ammunition per use 10 shotgun, 5 sniper or DMR, 50 LMG, 60 AR or carbine, 60 pistol or SMG |
| 2.1.2.0 | Fixes: thrown pouches did not lock onto friendlies; helicopters flipped or launched when a pouch was thrown from or hit them; ammunition count inconsistent after a Supply Crate resupply |
| 2.1.2.5 | Throw-to-fire delay reduced; REDSEC in-world icon fixed |

No mention in the other 14 updates. Matches with stored values: the 1.1.3.0 "no initial heal"
and the Portal "20 health per second" fit the healing effect's 0 / 20 / 2.5; the five REDSEC
quantities fit the five REDSEC ammunition effects on the supply sphere. No note names the
2.1.1.0 change that raised the throw delay from 0 to 1, which 2.1.2.5 then cut to 0.1.

File history of the pouch's own folder (`Common/Hardware/Gadgets/Supply/SupplyPouch`, 26 November
2026; every `.ebx` there decoded on 1.4.3.5, 2.1.1.0, 2.1.2.0 and 2.1.2.5 with each build's
descriptors, 21 / 21 / 27 / 27 files, no decode failures; numbers compared per class and field
with object order, references and offsets ignored; scripts in the session scratchpad, not kept):

| Step | What changed in the files |
|---|---|
| 1.4.3.5 to 2.1.1.0 | `SupplyPouch_WB` gained six entries of `Class_ab79af5f`: five with `Field_2b213f7d` 0.5, 0.6, 0.7, 0.8, 0.9 and `Field_3f680d24` 11 to 15, and one with 1.5 and `Field_99ef031e` 0.3333 (the two Granite replenish modifiers already noted). The two carried-count numbers swapped in `SupplyPouch_Ability` (`Field_710f4e55` 1 to 3, `Field_8483f840` 3 to 1), and the blueprint gained a `Class_e7d2410a` object holding the same pair as 1 and 3 (`Field_4614adfe`, `Field_7f22bfb4`). Healing, ammunition, sphere and projectile numbers: none changed; their classes were only re-laid-out |
| 2.1.1.0 to 2.1.2.0 | The five 0.5 to 0.9 entries were removed again; the 1.5 / 0.3333 one stays. The carried-count numbers swapped back in both files, to their 1.4.3.5 values in `SupplyPouch_Ability`; the registry rows in the table above kept their 2.1.1.0 values. Which of the two the game uses is not known. Five `Affector_Ammunition_AmmoPouch_BR_*` files joined the folder. The sphere's `Class_9966532d` gained two fields at 1.0. Ammunition and healing numbers: none changed |
| 2.1.2.0 to 2.1.2.5 | Only the three `WeaponFiring` values above |

What this adds:

- The healing (0 / 20 / 2.5) and ammunition (2 / 3 / 4) numbers have not moved since 1.4.3.5.
  Every pouch change in these four builds is to how many are carried, how they come back, and
  the throw delay.
- The five 0.5 to 0.9 entries existed for one build only. They share the class and the field of
  the 1.5 replenish-delay multiplier, so they read as five more replenish-delay steps (ids 11 to
  15); what selected them is not stored in the pouch folder. Candidate, not proved.
- 2.1.2.0's note about the pouch's ammunition count going wrong after a Supply Crate resupply
  lines up with the carried-count numbers being swapped back in the files in that build.
- Supply sphere (`PBNS_SupplyPouch_SupplySphere`) object 1 holds `TimeToLive` 60 and
  `Field_ee5ca261` 20.0, equal to the throw speed row; its other set numbers (0.2, 0.75, 5, 3, 45,
  0.23, 10, 0.7) are unnamed. Object 9 holds two fields FIELD_MAP names on other classes
  (`InnerBlastRadius` 1.0, `ShockwaveRadius` 1.1) beside 35.0 and 0.25; the class differs, so the
  names are candidates only. Pickup radius is still not identified.
- Lock-on and priority: see the next section.

Who the pouch picks and what it applies (26 November 2026; compiled graph of
`SimEx_SupplyPouch_NEW`, resource `41cb0320b8778b5b`, 6,144 bytes, captured on 2.1.2.5 in
`builds\2.1.2.5\reports\supply-pouch-graphs-2026-11-27` with the three other pouch graph bodies;
listed with `exgraph.py` pointed at the 2.1.2.5 descriptors and catalog; listing and wrapper in
`reports\weapon-analyzer-research\2026-11-26-update-2125\SP-supply-pouch\graphs`). Function
roles marked "inferred" are read from how the graph uses them, not from a name.

- `PRJ_SimEx_SupplyPouch` (resource `4365d3e2a8c738a9`) is an empty graph, 128 bytes, the same
  resource id as on 1.4.3.0. The projectile runs no graph logic of its own.
- The graph has one input, `IsSharedAmmoExperience`, and one output, `AffectorApplied`.
- Picking a recipient. The graph stores the time of its first run, fetches a list of candidates
  (inferred: the soldiers the supply sphere touches) and takes the first one that passes two
  affector queries: one against the pair `Affector_AutoReplenish_AmmoCrate` and
  `Affector_Ammunition_SupplyPouch`, and one against `Affector_Healing_MedicCrate`. The test is
  "first query returns 1, and the second returns 1 or a further handle is not set". What result 1
  means (needs it, or can take it) is not stored. This test is the stored form of the 1.1.3.0
  note about favouring players who are low or have asked.
- A one-second rule. Until the pouch is more than 1 second old (stored constant 1.0 added to the
  stored start time), a passing candidate goes through one more check that takes the candidate
  and the thrower; after 1 second the candidate is taken directly. Reading: for the first second
  the thrower is treated differently from everyone else (candidate: the thrower cannot take
  their own pouch at once). Not proved.
- What is applied to the recipient, always these three, with the thrower as instigator:
  `Affector_AutoReplenish_AmmoCrate`, `Affector_Ammunition_SupplyPouch` and
  `Affector_Healing_SupplyPouch`. The healing and auto-replenish calls take a parameter that is
  10.1, or 15.1 when the thrower has upgrade id `0x0fd703d0` (name not resolved); the ammunition
  call takes 1. What the parameter scales (amount, duration or range) is not stored in the graph.
- Shared-ammunition mode only (`IsSharedAmmoExperience`, the REDSEC case): for the recipient's
  primary and then secondary weapon the graph reads the weapon's category tag and applies one
  Supply Crate ammunition affector, each with parameter 4.95: `Rifle` for assault rifle and
  carbine; `PDWPistol` for SMG-PDW, pistol and revolver; `Shotgun` for shotgun; `BoltDMR` for DMR
  and bolt-action; `MG` for LMG (read from the tag test's nine outputs and the branches on them).
  These are the Supply Crate's affectors, not the five `AmmoPouch_BR` files in the
  pouch folder; the graph calls `SimEx_SharedAmmoSupply` by name for the rest.
- Not in this graph: any steering of the thrown pouch toward a player. The 2.1.2.0 "did not lock
  onto friendly players" fix has no counterpart here, so the flight behaviour is in engine code
  or in the unnamed sphere and projectile numbers. The presentation graph (`PresEx_SupplyPouch`,
  45,696 bytes) reads player id, health and transforms only; it was not read line by line.

Ability rows: `Ability_AdrenalineShot` active 1, recharge 0; `DeployableCover_Ability` active 1, recharge 0; `DeployableMortar_Ability` active 1, recharge 0; `Gadget_ATMine_Ability` active 1.8, recharge 0; `Gadget_SupplyCrate_Ability` active 1, recharge 0; `MPAPS_Ability` active 0, recharge 20.

Effect rules (flat rows):

| Topic | Stored defaults |
|---|---|
| Grenade fuse | Frag and default: minimum time before detonation 1.1, delay after bounce 1.4 (2.1.1.0, frag: 1.1). Concussion: 0.7 and 0.4. Flashbang: 1.1 and 1.4. |
| Flash and stun | Flashbang, M320 flash and stun drill store the same rows: duration in front 3.5 close / 2.5 far, sides 1.5 / 1.0, behind 0.6 / 0.2; close range 6, max range 12; angle in front 60, sides 90. |
| Concussion grenade | Duration 3.5 within 5, 2.5 within 7, 1.5 within 9. |
| Incendiary | Grenade radius 1.7, height 1.0; `Fire damage duration` 2.5; thermobaric fire damage duration 4.0 (the live player graph reads 2.5 s fire and 1.0 s concussion, L4109 below). |
| Repair tool | Repair 40 per second (active 60), anti-repair 30 (active 45), interval 0.1, range 2. EOD bot: repair 40 (active 75), anti-repair 30 (active 45), range 3.2. |
| Defibrillator | Charge time minimum 0.3, time to full charge 1.0; max range friendly 2.0, enemy 1.5. |
| Supply | Supply pouch health regeneration 25 for 4; supply crate open 0.4; vehicle supply crate 15 supplies, resupply interval 5, construct 0.6. |
| Adrenaline | Duration 8, rank 5. |
| C-4 | Arm delay 0.5. |

Open, with the test that would settle each:

- Carried counts and which side is live: count a gadget's items on spawn and compare with the stored magazines and capacity.
- Replenish: use all of a gadget away from any supply source and time the return of each item (stored delay, for example 30 for the AT4 and 18 for the RPG-7V2).
- Flash duration by angle and range: time the white-out at 5 m and 10 m facing, side-on and facing away.
- Repair rate: time a repair of a tank from a known health to full.
- Grenade fuse: time a frag from release to detonation with and without a bounce.

## L3315 - Healing and ammunition supply effects (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3315-resistance-heal-ammo-effects.json). Dataset: `reference-data/frosty/effect-resistance-heal-ammo.json`. Every saved object of the healing effect class (`Class_1486fe7f`, seven objects) and the ammunition supply effect class (`Class_42da642c`, 17 objects) was read, each scalar checked at its raw offset. Flak effects from the same lead are in [SOLDIER.md](SOLDIER.md).

Healing. `Field_77f58095` and `Field_3202ac10` are named InitialHeal and HealOverTime by a stored link: the vehicle medbay effect fills them from the registry rows `Passives_Vehicles_Medbay_InitialHeal` and `Passives_Vehicles_Medbay_HealOverTime`. `Field_8bba458c` is unnamed.

| Effect file | InitialHeal | HealOverTime | `Field_8bba458c` |
|---|---|---|---|
| `Affector_Healing_SupplyPouch` | 0 | 20 | 2.5 |
| `Affector_Healing_MedicCrate` | 0 | 20 | 2.5 |
| `Affector_Healing_MedicalTriage` | 0 | 20 | 1.0 |
| `Affector_EmergencyDamageControl_ExtraHeal` | registry `EmergencyDamageControl_ExtraHealingAmount` (50) | 70 | 2.0 |
| `Affector_VEH_PassiveAbility_Medbay_Heal` | registry (5) | registry (20) | 2.5 |
| `Affector_SelfHeal_AdrenalineShot` | 0 | 5, 10, 12.5, 15, 17.5, 20 and further ranks | 0 |
| `Affector_RepairTool_HealVehicle` | 2.5, 5, 7.5, 10, 12.5, 15 and further ranks | 0 | 0 |

Ammunition supply. No field of this class is named. The stored values that differ between effects:

| Effect file | `Field_2e02f8ac` | `Field_5b881d59` | `Field_f502de34` | `Field_89e9d098` |
|---|---|---|---|---|
| `Affector_Ammunition_Rifle_AmmoCrate`, `_MG_`, `_PDWPistol_` | 0 | 1 | 20 | 1 |
| `Affector_Ammunition_BoltDMR_AmmoCrate`, `_Shotgun_` | 0 | 1 | 5 | 1 |
| `Affector_Ammunition_AmmoCrate` (entry 0) | 1 | 1 | 0 | 1 |
| `Affector_Ammunition_SupplyPouch` (entries 0, 1, 2) | 0 | 2, 3, 4 | 0 | 1 |
| `Affector_LethalGadgets_AmmoCrate` | 1 | 0 | 0 | 1 |
| `Affector_VehicleSupplyCrate_Ammo` | 1 | 0 | 0 | 0.8 |

Open, with the test that would settle each:

- The unnamed healing field (2.5 or 1.0): stand on a medic crate at 50 health and record health per second and any delay before it starts.
- The ammunition integer (5 or 20): stand on a supply crate with an empty rifle reserve and with an empty shotgun reserve and count rounds gained per supply tick.
- The supply pouch values 2, 3, 4: pick up a pouch with each weapon class empty and count magazines gained.

## L3332 - Blast radius fields, and radii for launchers, C-4 and mines (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3332-explosion-radius-fields.json). Dataset: `reference-data/frosty/explosion-radius-fields.json`. The soldier damage table of L3329 (`SOLDIER.md`) had no radius for weapons without a registry row. Three fields of the explosion object (`Class_9966532d`) are named here by comparing them with the registry rows of the 19 owners that have them:

| Field | Name | Agrees with the registry row |
|---|---|---|
| `Field_33f3a8ab` | BlastRadius | 14 of 19 owners |
| `Field_95e340fe` | InnerBlastRadius | 17 of 19 owners |
| `Field_524836d3` | ShockwaveRadius | 19 of 19 owners |

All 7 exceptions are pairs already recorded as disputed, where the registry was changed and the asset kept the older value (L3318, L3324). The naming rests on value agreement, not on a stored name link.

The asset's own values for the weapons with no registry radius row, in metres:

| Item | Owner | Blast radius | Inner blast radius | Shockwave radius |
|---|---|---|---|---|
| IFV MPLD round (no EA figure) | `PD_Vehicles_IFV_PrimaryWeapon_MPLD` | 5 | 1 | 10 |
| M136 AT | `PB_AT4` | 5 | 2 | 7.5 |
| MBT-LAW | `PB_MBTLAW` | 4 | 1 | 6.5 |
| 9K93 IGLA | `PB_NS_IGLA` | 5 | 1 | 7.5 |
| SLM-93A | `PB_NS_Stinger` | 5 | 1 | 7.5 |
| C-4 | `PNS_C4` | 3 | 1 | 5 |
| M4A1 SLAM (body) | `PB_M4SLAM` | 1 | 0.99 | 3.5 |
| EOD Bot mine | `PB_NS_EODBot_Mines` | 2 | 1.99 | 4.5 |
| PTKM-1R | `PB_PRJ_PTKM1R_EFP` | 4 | 3.99 | 8 |

The mines store an inner radius just below the radius, which reads as full damage across the whole radius (inference). No field was found for the minimum blast damage. 141 raw-offset checks matched.

Still open, with the test that would settle each:

- Radii in game. Detonate C-4 with a teammate at 2.5 m and at 3.5 m: damage at 2.5 m only confirms the radius 3.
- Minimum blast damage. A tank HE shell at 4.9 m from a soldier: 20 means the stored minimum applies at the edge.
- Shockwave radius. Stand 7 m from an RPG impact (between the radius 6 and the shockwave radius 8.5) and note any effect.

## L3333 - C-4: the registry row PB_C4 is bound to nothing (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3333-c4-registry-row-orphan.json). L3327 left open whether C-4 uses the asset's own BlastDamage 100 or the registry row `PB_C4...BlastDamage` 180. Stored data settles it:

- The build's asset catalog has no file named `PB_C4`. The C-4 folder holds `PNS_C4` and its presentation and logic files only.
- The C-4 weapon file `WB_C4` imports `PNS_C4` (by file GUID). `PNS_C4` imports no registry row.
- For comparison, `PB_NS_RPG` imports 7 registry rows and `PB_M4SLAM_EFP` 6, each under its own owner name; `PB_AT4`, `PB_MBTLAW` and `PB_M4SLAM` import none.

So the `PB_C4` rows are leftovers bound to no saved file, and C-4's stored damage is 100 (350 against tanks, L3327). The same check separates the two groups seen so far: projectiles that import their registry rows follow the registry, and projectiles that import none use their own values. 7 raw-offset checks matched.

Still open, with the test that would settle each:

- C-4 does 350 to a tank wherever it is placed ([L4160](../../reference-data/provenance/frosty-2026-12-24-L4160-c4-on-tanks.json)), so the unused 180 row plays no part.
- Other orphan registry owners were not surveyed.

## L3340 - Stored blast falloff curves (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3340-blast-falloff-curves.json). Dataset: `reference-data/frosty/blast-falloff-curves.json`. Six curve files hold the shape of blast damage with distance. The explosion object points at one through `Field_0839b22b` (BlastDamageFalloffCurveAsset). Other explosions hold their curve themselves; those are in [the next section](#l4142---blast-damage-steps-stored-inside-the-explosion-23-december-2026). x is distance as a fraction of the blast radius; y is the fraction of blast damage.

| Curve file | Points (x, y) | Imported by |
|---|---|---|
| `Javelin_BlastDamageFallOffCurve` | (0, 1), (0.125, 1), (0.125, 0.67), (0.33, 0.67), (0.33, 0.33) | `PB_Javelin` |
| `BlastCurve_C4` | (0, 1), (0.599, 0.9958), (0.6, 0.8), (0.758, 0.8), (0.761, 0.4063), (0.9026, 0.4021), (0.9036, 0.2), (1, 0.2) | `PD_Railgun`, `VB_VEH_SP_Drone_Payload_Gameplay`, `VB_VEH_Drone_Payload`, `PNS_C4` |
| `FragGrenade_BlastDamageFalloff_Curve` | (0, 1), (0.2, 1), (0.6, 0.8), (0.601, 0.6), (0.799, 0.4), (0.8, 0.2), (1, 0.2) | `PB_NS_EODBot_ClusterCharge_Submunition`, `PBNS_FragGrenade`, `PBNS_SP_Player_FragGrenade` |
| `BlastCurve_Vehicles_InnerRadius25` | (0.25, 1), (0.9, 0.2) | `PB_Vehicle_AGL_Grenade`, `PD_Vehicles_IFV_PrimaryWeapon_HEAB`, `PD_Vehicles_IFV_SecondaryWeapon_LightRockets`, `PD_Vehicles_MBT_AmmoTypes_MPAT` |
| `BlastCurve_Vehicles_InnerRadius40` | (0.4, 1), (0.9, 0.2) | `PD_Vehicles_MBT_AmmoTypes_HE` |
| `BlastCurve_Vehicles_InnerRadius50` | (0.5, 1), (0.9, 0.2) | `PB_Missile_AGM84`, `PB_Missile_TOW2B`, `PB_Missile_TOW2B_AirVehicle`, `PB_Missile_TOW2B_SP`, `PB_NS_Missile_AA_Secondary_AimGuided`, `PB_NS_Missile_AA_Secondary_HighVelocity` |

How the axes were named: the frag grenade's own inner radius (1 m) is 0.2 of its radius (5 m) and its curve leaves full damage at x = 0.2; the vehicle curves are named InnerRadius25, 40 and 50 and start at 0.25, 0.4 and 0.5; all three end at 0.2 of damage, the 20% minimum EA announced in [1.3.1.0](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-1-0) (L3337).

In metres, with straight lines between points:

| Explosive | Blast damage | Radius | Damage by distance |
|---|---|---|---|
| Frag grenade | 100 | 5 m | 100 to 1 m; 80 to 3 m; 60 near 3 m; 40 to 4 m; 20 to 5 m |
| C-4 | 100 | 3 m | 100 to 1.8 m; 80 to 2.27 m; about 40 to 2.71 m; 20 to 3 m |
| MAS 148 Glaive | 155 (registry) | 4 m | full to 0.5 m; 67% to 1.32 m; 33% beyond |
| HEAT-MP-T shell | 100 | 5 m (registry) | full to 1.25 m; falls to 20 at 4.5 m; 20 to 5 m |
| HEMP-T shell | 100 (registry) | 5 m | full to 2 m by the curve (registry inner radius 2.25); falls to 20 at 4.5 m |

- **EA's HEAT-MP-T lethal radius comes from the curve.** 0.25 x 5 m = 1.25 m, the figure in [1.3.3.0](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0); the `InnerBlastRadius` row holds 1.0 (L3337).
- 9 of the 10 owners with a non-zero `MinimumBlastDamage` row import a vehicle curve.
- No curve in either place: the mines, C-RAM and tandem charges and other explosions not named here or in L4142. They use only the inner and blast radius.
- Each point also stores a mode and tangents that were not interpreted.

106 raw-offset checks matched.

Still open, with the test that would settle each:

- HEMP-T full-damage distance (2 m by curve, 2.25 m by inner radius). A shell landing 2.1 m from a full-health soldier without flak: a kill means 2.25.
- Where the frag grenade changes from 60 to 40. In game it deals only 100, 80, 60, 40 or 20 before the splash factor, with no slope between ([L4154](../../reference-data/provenance/frosty-2026-12-24-L4154-frag-splash-factor.json)).

## L4142 - Blast damage steps stored inside the explosion (23 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-23-L4142-embedded-blast-curves.json), with every point. An explosion holds its falloff curve itself (`Field_0df20cb3` BlastDamageFalloffCurve) or imports a file (L3340). `Field_1e37503e` UseBlastDamageFalloffCurve switches it on: 42 of 332 explosions, each with a curve.

| Explosive | Blast damage | Radius | Damage by distance |
|---|---|---|---|
| RPG-7V2 | 70 | 6 m | 70 to 3.6 m, 56 to 4.2, 42 to 4.8, 28 to 5.4, 14 to 6 |
| MBT LAW | 80 | 4 m | 80 to 2.4 m, 64 to 2.8, 48 to 3.2, 32 to 3.6, 16 to 4 |
| Panzerfaust 3 | 130 | 5 m | 130 to 0.6 m, 87 to 1.65, 43 beyond |
| Stinger, IGLA | 100 | 5 m | 100 to 0.6 m, 67 to 1.65, 33 beyond |
| M320 HE | 120 | 5 m | 120 to 0.7 m, 90 to 1.5, 66 to 2.5, 32 to 3.5, 13 beyond |
| M320 Thermobaric | 50 | 3 m | 50 to 0.9 m, 34 to 1.5, 17 to 2.1, 8 to 2.8 |
| Mortar HE shell | 60 | 7.622 m | 60 to 2.4 m, 50 to 4.2, 35 to 5.0, 20 to 6.8, 5 beyond |
| Anti-tank grenade | 50 | 1.5 m | 50 to 0.3 m, falling to 31 at 0.6 and 19 at 1.2, 19 to 1.5 |
| Mini frag (V40) | 40 | 5 m | 40 to 1.5 m, falling to 27 at 3.5, then 20 falling to 13 at 4.5 |

- Blast only, before body part, flak and direct hit. Stored values with registry defaults.
- **In game, splash is 1.5625 times these steps (1.25 x 1.25)** ([L4154](../../reference-data/provenance/frosty-2026-12-24-L4154-frag-splash-factor.json), 24 December 2026, bots, which take damage as players do, on a Portal server set to match normal multiplayer). Seen on the RPG-7V2 (88, 66, 44, 22 from 56, 42, 28, 14; [L4151](../../reference-data/provenance/frosty-2026-12-24-L4151-rpg-splash-range-test.json)), the M320 HE (51, 20 from 32.4, 12.77; [L4148](../../reference-data/provenance/frosty-2026-12-24-L4148-m320-he-range-test.json)) the frag grenade (94, 62, 31 from 60, 40, 20) and C-4 (63, 31 from 40, 20; [L4155](../../reference-data/provenance/frosty-2026-12-24-L4155-c4-splash-factor.json)).
- **The boost stops at the health the target has left, but never goes below the stored damage.** So a splash kill shows the larger of the two: 100 from full health, 40 or 20 on a hurt target. From full health any stored step of 64 or more kills. This is inferred from the numbers and fits every splash hit in the clips.
- **The factor's source is not known.** The material grids hold 1 for these blasts on chest and abdomen and nothing for head and limbs ([L4150](../../reference-data/provenance/frosty-2026-12-24-L4150-m320-he-body-part-check.json)). It is not the registry, an older or campaign curve, or the M320's cluster bomblets ([L4149](../../reference-data/provenance/frosty-2026-12-24-L4149-m320-he-splash-source.json)). `DamageMultiplier` is 1 for the RPG, the M320 HE and the frag. 1.57, a near match, is in the bullet headshot list, but the RPG's fire setting picks no entry from it (index -1) and the blast cells hold no such list ([L4153](../../reference-data/provenance/frosty-2026-12-24-L4153-splash-factor-head-list-check.json)). One unnamed cell field differs by damage type, `Field_7fa53094`: 2 on explosives, 1 on bullets, 0 on incendiary fire. The RPG's direct hit also holds 2 without showing the factor, so it is a lead and not an answer.
- **Direct hits** show 126 with the RPG (registry direct damage 125) and 142 or 146 with the M320 HE.
- **The factor does not apply to vehicles:** C-4 does its stored 350 to tanks, IFVs and boats, 450 to the Flyer and 850 to the quad and dirt bike ([L4159](../../reference-data/provenance/frosty-2026-12-24-L4159-c4-on-eleven-vehicles.json), [L4160](../../reference-data/provenance/frosty-2026-12-24-L4160-c4-on-tanks.json)). The golf cart is the one exception seen: 1000, not 850.
- Not measured in game: every other explosive in the table. The same factor on a launcher, an underbarrel grenade, a hand grenade and C-4 makes it likely for all.
- **The scale is supported twice:** the mortar's inner radius is 0.3206 of its blast radius and its curve steps at 0.32; the frag grenade's is 0.2 and 0.2.
- **The Glaive stores two different curves.** Its own keeps 155 to 2.4 m and 124 to 2.8 m; the file of L3340 gives 155 to 0.5 m and 104 to 1.3 m. Which one is used is not known.
- Curves stored but switched off: ground TOW (`PB_Missile_TOW2B`), the EOD bot's cluster submunition and the payload drone.
- Test: one Glaive at a wall 2 m from a full-health soldier without flak. A kill means the own curve.

## L4143 - Underbarrel launchers in play (23 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-23-L4143-underbarrel-launcher-profile.json). Damage is in L3342 and L4142.

| | M320 (HE, Smoke, Thermobaric) | M26 Dragon's Breath |
|---|---|---|
| Launch speed | 63 m/s, no drag | 400 m/s, gone after 0.1 s (about 40 m) |
| Loaded / spare | 1 / 2 (`NumberOfMagazines`) | 5 / 10 |
| Reload | 2.28 s | 3.0 s, 3.53 s empty |
| Shot | Arms after 0.02 s, about 1.3 m | 12 pellets, 5 damage to 5 m falling to 2.5 at 15 m, plus burning |
| Refill | delay 30 s, passive refill 0 | delay 3 s (x20 for an ammo pickup, probably REDSEC only), passive refill 0 |

- **The grenade flies almost flat at first.** `GravityCurve` holds gravity at 0 for 0.24 s and reaches full strength at 0.40 s. A level shot drops 0.04 m at 25 m, 1.1 m at 50 m, 3.8 m at 75 m and 7.9 m at 100 m. The curve's x values are read as seconds.
- To hit at the same height: aim up 1.3 degrees at 50 m, 4.6 at 100, 8.1 at 150 and 11.9 at 200. Flight takes 0.8, 1.6, 2.4 and 3.2 s.
- Unrelenting Reload makes the M320 reload 2.07 s; Extra Grenades adds one grenade.
- **Spare rounds come back only from a supply crate** (operator, 24 December 2026); a supply pouch does nothing for launchers. The operator believes ammo pickups exist only in REDSEC.
- **Which gadgets refill by themselves.** `AutoReplenishMagazinesForPassiveReplenish` is -1 on the defibrillator, adrenaline shot, supply crate and pouch, ladder, deployable cover, T-UGS and EOD bot, and 0 on grenades, mines, C-4, the M320, the M26 and all launchers but the Panzerfaust 3 (1). 0 needs a resupply, which the operator's answer confirms for launchers; -1 refilling alone is inferred, and the Panzerfaust 3's 1 is unexplained.
- M26 burning adds about 23 damage over 0.9 s within 15 m and 8 out to 20 m ([L3379 table](#l3379---fire-damage-affectors-and-their-stages-9-october-2026)). Whether several pellets stack it is not known.
- The M320 AT package exists but its kill switches are off.
- **Flight confirmed in game** ([L4148](../../reference-data/provenance/frosty-2026-12-24-L4148-m320-he-range-test.json), 24 December 2026): over 13 aimed shots the blast came a constant 0.19 s (standard deviation 0.011 s) after the predicted time, at flights of 0.7 to 1.5 s. Gravity acting from launch does not fit. The cause of the delay is not known. On screen, 50 m takes about 1.0 s and 100 m about 1.75 s.
- **Hip fire spreads.** Stored minimum spread is 1.0 degree from the hip and 0.1 aimed (L82/L84); hip blasts landed up to about 1.2 degrees to the side. One degree is 0.9 m at 50 m and 1.7 m at 100 m.
- A direct hit shows 142 or 146 damage.

## L3342 - Grenades, 40 mm grenades and the mortar shell against soldiers and vehicles (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3342-grenade-and-mortar-damage.json). Dataset: `reference-data/frosty/grenade-and-mortar-damage.json`. Full blast damage = blast damage x grid value of the explosion's material against the target. The registry default is used where a row exists; the own value is shown when it differs. Names are joined to files by name only, and none of these has an EA figure.

| Item | File | Blast damage | Inner / blast radius (m) | Soldier body | Tanks, IFVs (119) | Helicopters (121) | Jets (120) | Flyer, Vector, RHIB (122) | Quad, bikes (187) |
|---|---|---|---|---|---|---|---|---|---|
| Frag grenade | `PBNS_FragGrenade` | 100 | 1 / 5 | 100 | 0 | 100 | 100 | 100 | 100 |
| 40 mm HE grenade (M320) | `PB_NS_M320HE` | 120 | 1 / 5 | 120 | 6 | 96 | 96 | 96 | 96 |
| 40 mm thermobaric grenade (M320) | `PB_NS_M320Thermobaric` | 50 (own 30) | 2 / 3 | 50 | 2.5 | 20 | 20 | 10 | 10 |
| Anti-tank grenade | `PBNS_AntiTankGrenade` | 50 | 0.75 / 1.5 | 42.5 | 150 | 325 | 500 | 350 | 350 |
| Mortar HE shell (M720A1) | `PBNS_M720A1` | 60 | 2.444 / 7.622 | 60 | 0 | 60 | 60 | 60 | 60 |

- The frag grenade and the mortar blast do nothing to armoured vehicles but full damage to aircraft and light vehicles.
- The anti-tank grenade's blast material has the same values against tanks, helicopters and jets as the Glaive's (L3339): 150 to a tank, of 1200.
- Mortar HE direct hit: material 167, registry Damage 100 (own 200), value 1 on armour, 7 on aircraft, 4.5 and 11 on light vehicles.
- The hand and 40 mm grenades' impact objects have a material but no damage field.
- Falloff with distance: all five have a stored curve (L3340, L4142).

4346 raw-offset checks matched.

Tests that would check these:

- One anti-tank grenade on a full-health tank: 150 removed.
- One thermobaric grenade at a soldier's feet: 50 (registry) or 30 (own).
- One frag grenade under a landed helicopter: 100 removed.

## L3343 - Launcher missile speed, lock time and lock range against EA (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3343-launcher-speed-and-lock-values.json). Dataset: `reference-data/frosty/launcher-speed-and-lock-values.json`. EA's [1.3.1.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-1-0) give speeds, accelerations, lock times and one lock range for the launchers. Names are joined to files by name only. A Haiku worker proposed candidate fields; each value here was re-read by script.

Missile object (`Class_6a25e89d`): `Field_1a2b6380` is MaxSpeed and `Field_0f6601e1` is EngineStrength, named by the files where a registry row of that name holds the same number.

| Item | File | Max speed own | Max speed registry | EA max speed | Equal to EA's new | Engine strength own | EA acceleration | Equal |
|---|---|---|---|---|---|---|---|---|
| MBT-LAW | `PB_MBTLAW` | 300 | none | 75 to 300 | yes | 100 | 50 to 100 | yes |
| MAS 148 Glaive | `PB_Javelin` | 60 | 70 | 60 to 70 | yes | 40 | not stated | - |
| Attack helicopter TOW | `PB_Missile_TOW2B_AirVehicle` | 90 | 120 | 90 to 120 | yes | 50 | not stated | - |
| Ground vehicle TOW | `PB_Missile_TOW2B` | 150 | 90 | remains 90 | yes | 50 | not stated | - |
| 9K93 IGLA | `PB_NS_IGLA` | 640 | none | 640 to 480 | no | 65 | 65 to 100 | no |
| SLM-93A | `PB_NS_Stinger` | 400 | none | 540 to 480 | no | 50 | not stated | - |
| SLM-93A (second file) | `PB_Stinger` | 350 | none | 540 to 480 | no | 200 | not stated | - |
| Stinger, vehicle file | `PBNS_Stinger_Vehicle` | 540 | 540 | 540 to 480 | no | 65 | not stated | - |

Weapon file: lock time is `Field_1351d684` in `Class_a4fe2c96`; lock range is `Field_f41246df` in `Class_6191fd53` (two objects, two ranges).

| Item | File | Lock time (s) | EA lock time | Lock ranges (m) | Ratio | EA base range |
|---|---|---|---|---|---|---|
| 9K93 IGLA | `WB_IGLA` | 1 | 1.2 to 1 | 840 and 700 | 1.2 | not stated |
| MAS 148 Glaive | `WB_Javelin` | 1.4 | 1.8 to 1.4 | 650 and 780 | 1.2 | not stated |
| SLM-93A | `WB_Stinger` | 1.5 | not stated | 550 and 687.5 | 1.25 | 650 to 550 |
| MBT-LAW | `WB_MBTLAW` | 3 | not stated | 650 | - | not stated |

- EA's "missile acceleration" is EngineStrength.
- **IGLA and SLM-93A speeds are not updated in these files.** The IGLA stores 640 and 65, EA's old values; no file stores 480.
- The two lock ranges differ by 1.2 for the IGLA and Glaive, EA's "consistent 20%" laser designator bonus, but by 1.25 for the SLM-93A.
- Tank active protection: `Ability_MBT_ActiveProtectionSystem` `Field_85c11a9b` = 0.55, the activation time in [1.3.3.0](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0). The same object stores 32 (registry RechargeTime 32) and 4.0 (registry ActiveTime 5.0).

55 raw-offset checks matched.

Still open, with the test that would settle each:

- IGLA and SLM-93A missile speed: time a missile over a known distance.
- SLM-93A designated lock range: try to lock a designated helicopter at 675 m (possible if 687.5, not if 660).
- Active protection window: 4 s or 5 s.

## L3352 - Gadget registry rows not recorded before (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3352-gadget-registry-global-rows.json). Dataset: `reference-data/frosty/gadget-registry-global-rows.json`. `GRX_Gadgets_Glacier` has 276 rows without an owner prefix; 187 of them were not named anywhere in the docs. All are in the dataset with default, minimum and maximum. These are registry defaults: the row name is the only description, units are implied by the name, and nothing here shows which mode reads a row.

Rows matching `Damage / Radius / Health / Heal / Cooldown / Duration / Range / Resupply / Regen / Charges / MaxCount / Limit` (52 of 187):

| Row | Default | Min | Max |
|---|---|---|---|
| `BaseDamage` | 2 | 1 | 9 |
| `Defibrillators_PeepholeRadius` | 0 | 0 | 10 |
| `Defibrillators_SP_Max Range` | 4 | 0 | 10 |
| `Drone_NearbyProjectile_Explosive Trigger Range` | 0.5 | 0.5 | 5 |
| `Drone_RangeFinder Max Distance` | 1000 | 0 | 10000 |
| `DroneMovement_Initial Upward Momentum Duration` | 1.5 | 0 | 3 |
| `EIDOS_Max Intercept Range` | 5 | 0 | 20 |
| `EODBot_Apply Damage/ Repair Interval` | 0.1 | 0.01 | 1 |
| `EODBot_BR_Damage Vehicle Rank` | 5 | 0 | 6 |
| `EODBot_Damage Vehicle Rank` | 3 | 0 | 6 |
| `EODBot_Repair_Range` | 3.2 | 0 | 10 |
| `Fire Radius` | 2.2 | 0.1 | 5 |
| `FirePutOut_Duration` | 1 | 0 | 1.5 |
| `Flashbang_Duration_Sides_Close` | 1.5 | 0 | 10 |
| `Flashbang_Duration_Sides_Far` | 1 | 0 | 10 |
| `Flashbang_Max Range` | 12 | 0 | 30 |
| `FumigatorHealthGate` | 0.35 | 0 | 0 |
| `GasDealsDamage` | True | none | none |
| `M26Dragon_MaxDistanceAffectorsLowDamage` | 20 | 0 | 30 |
| `M320_AT_Thermite Affector Duration` | 3.5 | 0 | 5 |
| `M320_Flash_Close Range` | 6 | 0 | 30 |
| `M320_Flash_Duration_Behind_Close` | 0.6 | 0 | 10 |
| `M320_Flash_Duration_Behind_Far` | 0.2 | 0 | 10 |
| `M320_Flash_Duration_Infront_Close` | 3.5 | 0 | 10 |
| `M320_Flash_Duration_Infront_Far` | 2.5 | 0 | 10 |
| `M320_Flash_Duration_Sides_Close` | 1.5 | 0 | 10 |
| `M320_Flash_Duration_Sides_Far` | 1 | 0 | 10 |
| `M320_Flash_Max Range` | 12 | 0 | 30 |
| `M320_LVG_BlastRadius` | 3.5 | 2 | 5 |
| `M320_Thermobaric_Incendiary Radius` | 1 | 0 | 10 |
| `PelletLimit` | 25 | 4 | 700 |
| `PLD_Deployed_Controlled_Gadget_SpottingDuration` | 20 | 0 | 30 |
| `PLD_Deployed_Controlled_Soldier_SpottingDuration` | 5 | 0 | 30 |
| `PLD_Deployed_Controlled_Vehicle_SpottingDuration` | 30 | 0 | 30 |
| `PLD_Deployed_Uncontrolled_Gadget_SpottingDuration` | 20 | 0 | 30 |
| `PLD_Deployed_Uncontrolled_Soldier_SpottingDuration` | 5 | 0 | 30 |
| `PLD_Deployed_Uncontrolled_Vehicle_SpottingDuration` | 30 | 0 | 30 |
| `PLD_Handheld_Gadget_SpottingDuration` | 20 | 0 | 30 |
| `PLD_Handheld_Soldier_SpottingDuration` | 5 | 0 | 30 |
| `PLD_Handheld_Vehicle_SpottingDuration` | 30 | 0 | 30 |
| `ProximityGrenade_Spotting Duration` | 2 | 0.5 | 12 |
| `ProximityGrenade_Spotting Radius_GraniteMulti` | 2.14 | 0 | 10 |
| `StunDrill _Duration_Behind_Close` | 0.6 | 0 | 10 |
| `StunDrill _Duration_Behind_Far` | 0.2 | 0 | 10 |
| `StunDrill _Duration_Infront_Close` | 3.5 | 0 | 10 |
| `StunDrill _Duration_Infront_Far` | 2.5 | 0 | 10 |
| `StunDrill _Duration_Sides_Close` | 1.5 | 0 | 10 |
| `StunDrill _Duration_Sides_Far` | 1 | 0 | 10 |
| `StunDrill_Close Range` | 6 | 0 | 30 |
| `StunDrill_Max Range` | 12 | 0 | 30 |
| `SupplyCrate_OpenCrateDuration` | 0.4 | 0 | 2 |
| `VSC_Resupply Neutral Vehicles Max Time` | 15 | 0 | 30 |

187 raw-offset checks matched.

## L3353 - Repair Tool and EOD Bot repair rows (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3353-repair-rate-rows.json). Registry defaults, by exact row name:

| Tool | State | Repair amount per second | Anti-repair amount per second |
|---|---|---|---|
| Repair Tool | standard | 40 | 30 |
| Repair Tool | active repair | 60 | 45 |
| Repair Tool | battle royale | 30 | 15 |
| Repair Tool | battle royale, active repair | 60 | 30 |
| EOD Bot | standard | 40 | 30 |
| EOD Bot | active repair | 75 | 45 |
| EOD Bot | battle royale | 30 | 15 |
| EOD Bot | battle royale, active repair | 60 | 30 |

Related rows: tool range 2 m, bot range 3.2 m, apply interval 0.1 s for both, `Repair Exhaustion Recovery Rate` 6, `VehicleRepairedAmount_AccumulatorTime` 2.

If the amount is health per second on the vehicle's own scale (not verified; see the note in the repair table above on this page):

| Vehicle | Root health | Seconds from 0 to full at 40 | at 60 | Own regeneration per second (L3346) |
|---|---|---|---|---|
| Tank (Abrams, Leopard) | 1200 | 30 | 20 | 120 |
| IFV, anti-air, helicopters, jets | 1000 | 25 | 16.6667 | 100 |
| Armoured transport (JLTV, Marauder) | 800 | 20 | 13.3333 | 80 |

A standard repair at 40 would then be a third of a tank's own regeneration rate, which is a reason to doubt the plain reading. 23 raw-offset checks matched.

Test: repair a tank from a known health for exactly 10 s; 400 gained means 40 health per second.

## L3366, L3367 - Claymore: the 50 in its projectile file is a shared value, not its damage (9 October 2026)

Receipts: [L3366](../../reference-data/provenance/frosty-2026-10-09-L3366-claymore-fragment-damage-50.json), [L3367](../../reference-data/provenance/frosty-2026-10-09-L3367-claymore-50-shared-default.json). EA's [1.3.1.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-1-0): Claymore fragmentation base close-range damage 65 to 50. The blast object holds BlastDamage 1 (L164), and no registry row is named for Claymore damage. `M18Claymore_Projectile` has a property list (`Class_1788e77e`) of name-hash and value pairs with three floats:

| Name hash | Value |
|---|---|
| `2b715869` | 30 |
| `2b71592f` | 50 |
| `2b7158ae` | 15 |

The same three values under the same name hashes are in 8 gadget projectile files, among them `PBNS_ATMine`, `PB_M4SLAM`, `PB_NS_EODBot_Mines`, `PBNS_MobileJammer` and `PBNS_ProximityGrenade`. A value shared by mines, a jammer and a sensor grenade is not a damage figure, so this 50 is not the Claymore's damage; what the three values mean is not read. 7 raw-offset checks matched.

The Claymore's damage is computed in its graph: 50 against a standing target and 100 against a sprinter (L4105 below).

Test: health lost to an enemy Claymore at 1 m.

## L3375 - Portable Mortar firing profile (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3375-portable-mortar-profile.json). Dataset: `reference-data/frosty/portable-mortar-profile.json`. Registry defaults (own values not read):

| Registry row | Default |
|---|---|
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.Shot.InitialSpeed.y` | 48.3 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.Shot.InitialSpeed.z` | 31.37 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 2.65 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.OverHeat.HeatPerBullet` | 0.03 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.OverHeat.HeatDropPerSecond` | 0.25 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.Ammo.MagazineCapacity` | 1 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.Ammo.NumberOfMagazines` | -1 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.Ammo.AutoReplenishDelay` | 8 |
| `VB_VEH_DeployableMortar_HE Shell.WeaponFiring.PrimaryFire.Ammo.AutoReplenishMagazine` | 0 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.Shot.InitialSpeed.y` | 48.3 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.Shot.InitialSpeed.z` | 31.37 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 2.65 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.OverHeat.HeatPerBullet` | 0.03 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.OverHeat.HeatDropPerSecond` | 0.25 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.Ammo.MagazineCapacity` | 1 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.Ammo.NumberOfMagazines` | 3 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.Ammo.AutoReplenishDelay` | 45 |
| `VB_VEH_DeployableMortar_Smoke Shell.WeaponFiring.PrimaryFire.Ammo.AutoReplenishMagazine` | 1 |
| `DeployableMortar_WB.WeaponEntityData.WeaponFiring.PrimaryFire.Ammo.AutoReplenishDelay` | 90 |
| `DeployableMortar_WB.WeaponEntityData.WeaponFiring.PrimaryFire.Ammo.MagazineCapacity` | 1 |
| `DeployableMortar_WB.WeaponEntityData.WeaponFiring.PrimaryFire.Ammo.NumberOfMagazines` | 1 |
| `VB_VEH_DeployableMortar.MaxHealth` | 50 |
| `VB_VEH_DeployableMortar.RegenerationRate` | 0 |
| `ArtilleryMasteryMortarReload` | 0.75 |
| `SupplyCratePlusMortarReload` | 0.835 |
| `Mortar_Supply Crate Reload` | 0.623 |

Arithmetic on these (inference):

- Launch speed 57.6 m/s at 57.0 degrees; about 309 m with no drag and gravity 9.81 (upper estimate).
- Reload 2.65 s; with the multipliers 1.99 s (0.75), 2.21 s (0.835) or 1.65 s (0.623). Which multiplier applies when is not read.
- Heat 0.03 per shell against 0.25 per second cooling: no practical overheat.

Shell damage is in L3342. 26 raw-offset checks matched.

Test: time the gap between two shells with and without a Supply Crate nearby.

## L3376 - Launcher and gadget reload times (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3376-gadget-launcher-reload-times.json). Dataset: `reference-data/frosty/gadget-reload-times.json`. Own reload entries of the gadget weapon files, with the registry default where a row exists (file and registry owner joined by name):

| Weapon file | Own reload time | Own reload time, rounds left | Registry default |
|---|---|---|---|
| `WB_RPG7V2` | 3.4 | -1 | 3.4 |
| `WB_Stinger` | 3.4 | 3.66 | 3.4 |
| `WB_MBTLAW` | 3.4 | -1 | 3.4 |
| `WB_AT4` | 3.66 | 3.66 | 3.66 |
| `WB_Javelin` | -1 | -1 | -1 |
| `WB_TracerDart` | 3.38 | 3.38 | 3.38 |
| `WB_RepairTool` | 3.59 | -1 | 3.59 |
| `WB_M26Mass` | 3.53 | 3 | 3.53 |
| `WB_AirburstIncendiary` | 2.53 | 2.53 | 2.53 |
| `WB_IGLA` | 3.4 | 2.33 | no row |
| `WB_Panzerfaust3` | 4.96 | 4.96 | no row |
| `DrillGL_WB` | 2.53 | 2.53 | no row |
| `Railgun_WB` | 4.266 | -1 | no row |
| `Minigun_WB` | 6.7 | 5.83 | no row |
| `Lancet_WB` | 3.233 | -1 | no row |
| `SupplyDrop_WB` | 3.6 | -1 | no row |
| `KineticStrike_WB` | 20 | 20 | no row |

- All nine with a registry row agree with it.
- Javelin: -1 in both, no timed reload stored.
- Rounds-left value differs for the Stinger, IGLA, M26 MASS and Minigun; which applies to a one-round launcher is not shown.
- EA's notes state no launcher reload time.

43 raw-offset checks matched.

Test: time one RPG-7V2 reload and one Stinger reload.

## L3377 - Railgun and Panzerfaust 3 under the damage rule (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3377-railgun-panzerfaust3-damage-rule.json). Dataset: `reference-data/frosty/railgun-panzerfaust3-damage.json`. Stored damage times the grid value for each target (before the hit factor of L3323 for aimed hits):

| File | Part | Material | Stored damage | tank / IFV | helicopter | jet | light vehicle | quad / bike | soldier chest | soldier stomach |
|---|---|---|---|---|---|---|---|---|---|---|
| `PD_Railgun` | blast | 679 | 0 | 0 (x0) | 0 (x0) | 0 (x0) | 0 (x0) | 0 (x0) | 0 (x0) | 0 (x0) |
| `PD_Railgun` | direct | 678 | 150 | 375 (x2.5) | 525 (x3.5) | 525 (x3.5) | 825 (x5.5) | 1350 (x9) | 150 (x1) | 150 (x1) |
| `PB_Panzerfaust3` | direct | 125 | 100 (file only) | 200 (x2) | 900 (x9) | 1000 (x10) | 550 (x5.5) | 500 (x5) | 100 (x1) | 100 (x1) |
| `PB_Panzerfaust3` | blast | 164 | 130 (file only) | 0 (x0) | 0 (x0) | 0 (x0) | 39 (x0.3) | 1105 (x8.5) | 130 (x1) | 130 (x1) |
| `PB_Panzerfaust3_DM32` | direct | 167 | 100 (file only) | 100 (x1) | 700 (x7) | 700 (x7) | 450 (x4.5) | 1100 (x11) | 100 (x1) | 100 (x1) |
| `PB_Panzerfaust3_DM32` | blast | 164 | 230 (file only) | 0 (x0) | 0 (x0) | 0 (x0) | 69 (x0.3) | 1955 (x8.5) | 230 (x1) | 230 (x1) |

- Railgun registry rows: speed 1029 m/s, magazine 1, magazines 11, reload 4.266 s, falloff 100 to 200 m with 150 at both ends.
- Panzerfaust 3 shares material 125 with the RPG (registry damage 125). Its 100 is a file-only value and may be stale.

2089 raw-offset checks matched.

Test: one Railgun hit on a tank's rear (750 expected) and one Panzerfaust 3 hit on a tank's side (300 expected).

## L3378 - Call-in strike munitions under the damage rule (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3378-call-in-strike-munitions-damage-rule.json). Dataset: `reference-data/frosty/call-in-strike-munitions.json`. File damage times the grid value for each target. None of these has a registry damage row, so the values may be stale (L3343):

| File | Part | Material | File damage | tank / IFV | helicopter | light vehicle | soldier chest |
|---|---|---|---|---|---|---|---|
| `PB_PRJ_Missile_AGM179_JAGM` | direct | 125 | 175 | 350 (x2) | 1575 (x9) | 962.5 (x5.5) | 175 (x1) |
| `PB_PRJ_Missile_AGM179_JAGM` | blast | 206 | 160 | 347.2 (x2.17) | 1067.2 (x6.67) | 1360 (x8.5) | 80 (x0.5) |
| `PB_Bomb_Mk82_AirStrike` | direct | 125 | 450 | 900 (x2) | 4050 (x9) | 2475 (x5.5) | 450 (x1) |
| `PB_Bomb_Mk82_AirStrike` | blast | 95 | 335 | 1172.5 (x3.5) | 1172.5 (x3.5) | 1507.5 (x4.5) | 335 (x1) |
| `PB_Bomb_Mk82_AirStrike_Delayed` | direct | 125 | 450 | 900 (x2) | 4050 (x9) | 2475 (x5.5) | 450 (x1) |
| `PB_Bomb_Mk82_AirStrike_Delayed` | blast | 95 | 335 | 1172.5 (x3.5) | 1172.5 (x3.5) | 1507.5 (x4.5) | 335 (x1) |
| `PB_PRJ_Artillery_155mmM795HE_SP_Beach` | direct | 125 | 330 | 660 (x2) | 2970 (x9) | 1815 (x5.5) | 330 (x1) |
| `PB_PRJ_Artillery_155mmM795HE_SP_Beach` | blast | 95 | 120 | 420 (x3.5) | 420 (x3.5) | 540 (x4.5) | 120 (x1) |
| `PB_PRJ_Missile_KineticStrike_TEMP` | direct | 20 | 1000 | 0 (x0) | 0 (x0) | 1000 (x1) | 1000 (x1) |
| `PB_PRJ_Missile_KineticStrike_TEMP` | blast | 130 | 1 | 0 (x0) | 1 (x1) | 3 (x3) | 1 (x1) |
| `PB_PRJ_Missile_AIM9X_CarrierStrike_SSMBattery` | direct | 743 | 1000 | 2000 (x2) | 9000 (x9) | 5500 (x5.5) | 1000 (x1) |
| `PB_PRJ_Missile_AIM9X_CarrierStrike_SSMBattery` | blast | 607 | 160 | 160 (x1) | 480 (x3) | 400 (x2.5) | 128 (x0.8) |
| `PB_40x46mmLVG_Drill` | blast | 429 | 40 | 16 (x0.4) | 100 (x2.5) | 120 (x3) | 40 (x1) |
| `PB_40x46mmLVG_Drill_Gas` | blast | 429 | 40 | 16 (x0.4) | 100 (x2.5) | 120 (x3) | 40 (x1) |

Pattern and warning rows (registry):

| Registry row | Default |
|---|---|
| `Artillery_ShellCountPerVolley` | 18 |
| `Artillery_VolleyCount` | 1 |
| `Artillery_TimeBetweenShells` | 0.5709 |
| `Artillery_TimeBetweenShellsVariation` | 0.175 |
| `Artillery_DispersionRadius` | 45 |
| `Artillery_FireDelay` | 4 |
| `Artillery_RangeingShotCount` | 2 |
| `Artillery_RangeingTimeBetweenShots` | 2 |
| `JAGMStrike_MapInnerBlastRadius` | 4 |
| `JAGMStrike_MapBlastRadius` | 10 |
| `JAGMStrike_MapShockwaveRadius` | 20 |
| `JAGMStrike_WarningRadius` | 200 |
| `AirStrike_WarningDelay` | 3 |

3877 raw-offset checks matched.

Test: health lost by a tank to one JAGM hit.

## L3379 - Fire damage affectors and their stages (9 October 2026)

Receipts: [L4147](../../reference-data/provenance/frosty-2026-12-24-L4147-fire-damage-per-tick.json) (meaning, ranks, 2.1.3.0), [L3379](../../reference-data/provenance/frosty-2026-10-09-L3379-fire-damage-affector-stages.json) (first entries). Dataset: `reference-data/frosty/fire-damage-affectors.json`. Fire damage is not in a blast object. Each affector file (`Class_14965f9f`) holds ranks; a rank is an instant amount, a tick interval and steps. **A step is a number of ticks (`Field_5a3e0df7` Ticks) and a damage per tick (`Field_5cc15360`, unnamed).**

| Fire | Rank used | Instant | Tick | Steps: ticks x damage | Full-health soldier |
|---|---|---|---|---|---|
| Incendiary grenade, on foot, "no protection" | 1 | 0 | 0.1 s | 5 x 0, 15 x 2.5, 10 x 5, 5 x 7.5 | dies in 3.2 s |
| Incendiary grenade, on foot, "protection" | 0 | 0 | 0.1 s | 2 x 0, 15 x 2.5, 10 x 7, 5 x 10 | dies in 2.6 s; 3.4 s measured |
| Incendiary grenade, open vehicle seat | 0 | 1 | 0.1 s | 8 x 2, 6 x 3.5, 4 x 5 | dies in 2.7 s |
| The same, "protection" | 1 | 1 | 0.1 s | 8 x 1.34, 6 x 2.345, 4 x 3.35 | dies in 3.7 s |
| After leaving the grenade fire (4 s) | 0 or 1 | 0 | 0.2 s | 3 x 1, or 4 x 2 | see below |
| Airburst incendiary | 2 | 12.5 | 0.3 s | 10 x 8 | dies in 3.3 s |
| M320 thermobaric (2.5 s) | 0 | 5 | 0.4 s | 8 x 2, 5 x 1.5 | loses about 17 |
| Dragon's Breath, within 15 m (1 s) | 0 | 0 | 0.1 s | 3 x 5, 2 x 2, 4 x 1 | loses about 23 |
| Dragon's Breath, 15 to 20 m (1 s) | 1 | 0 | 0.1 s | 3 x 2, 2 x 1 | loses about 8 |
| `Affector_FireFizzleOut` | - | 0 | 0.2 s | 2 x 2, 50 x 1 | - |

- **Measured in game** ([L4152](../../reference-data/provenance/frosty-2026-12-24-L4152-incendiary-self-damage-clip.json), 24 December 2026): the operator's health bar in their own incendiary fire dropped in 15 steps of 2.5 and then 9 steps of 7. That is damage per tick, rank 0. Whether an enemy's fire uses the same rank is not shown.
- **Ticks came every 0.133 s, not 0.1 s.** That is one 1/30 s step longer. If the other fires wait the same way, the times in the table are too short; they are worked out from the stored tick.
- **Fire starts gently.** Measured: no damage for the first 0.4 s after the flames appear, 37.5 over the next 2 s, then 7 per tick, about 52 a second.
- Times hold the last amount once the steps run out, which is assumed. It matters most after leaving the fire: 3 or 8 damage as listed, 20 or 40 if held.
- The ranks come from the graphs (L4105, L4109, read on 2.1.2.5); the rank rows and damage lists were re-read on 2.1.3.0. What "protection" means is not shown.
- Material 169 against the soldier: neck / chest and stomach scalar 1; head and limb store none.

Test: health lost after stepping out of an incendiary fire.

## L3385, L3386 - Repair Tool and EOD Bot: affectors, vehicle damage and the stacking table (9 October 2026)

Receipts: [L3385](../../reference-data/provenance/frosty-2026-10-09-L3385-repair-tool-vehicle-damage-affector.json), [L3386](../../reference-data/provenance/frosty-2026-10-09-L3386-repair-tool-affectors-and-stacking-table.json). `Affector_RepairToolDamageVehicle` and `Affector_EODBot_DamageVehicle` hold the same seven damage entries. Dataset: `reference-data/frosty/repair-tool-affectors-and-stacking-table.json`. Registry rows:

| Registry row | Default |
|---|---|
| `RepairTool_Damage Vehicle Rank` | 3 |
| `RepairTool_BR_Damage Vehicle Rank` | 5 |
| `RepairTool_Apply Damage/ Repair Interval` | 0.1 |
| `RepairTool_ActiveRepair_AntiRepair Amount Per Second` | 45 |
| `RepairTool_ActiveRepairBR_AntiRepair Amount Per Second` | 30 |
| `RepairTool_Default_Repair Amount Per Second` | 40 |
| `RepairTool_ActiveRepair_Repair Amount Per Second` | 60 |
| `RepairTool_DefaultBR_Repair Amount Per Second` | 30 |
| `RepairTool_ActiveRepairBR_Repair Amount Per Second` | 60 |
| `RepairTool_Default_AntiRepair Amount Per Second` | 30 |
| `RepairTool_DefaultBR_AntiRepair Amount Per Second` | 15 |
| `RepairTool_Range` | 2 |

Stacking table in `Affector_VehicleRepair` (eight of 16 entries, all identical):

| Count (`621f70fb`) | Multiplier (`6be2817d`) | Count x multiplier |
|---|---|---|
| 2 | 0.75 | 1.5 |
| 3 | 0.58 | 1.74 |
| 4 | 0.5 | 2 |
| 5 | 0.4 | 2 |
| 6 | 0.33 | 1.98 |
| 7 | 0.28 | 1.96 |
| 8 | 0.25 | 2 |

- Fits: with several repairers each one is scaled, and the total caps at about twice one repairer (candidate; hashes only).
- Heal entries in `Affector_RepairTool_HealVehicle`: 2.5, 5, 7.5, 10, 12.5, 15, 17.5, 20.

Damage entries (both damage affectors, material 479), per application, times the grid value:

| Entry | InitialDamage | Tank / IFV (x1) | Helicopter (x1.25) | Light vehicle (x2) |
|---|---|---|---|---|
| 0 | 10 | 10 | 12.5 | 20 |
| 1 | 5 | 5 | 6.25 | 10 |
| 2 | 7.5 | 7.5 | 9.375 | 15 |
| 3 | 12.5 | 12.5 | 15.625 | 25 |
| 4 | 15 | 15 | 18.75 | 30 |
| 5 | 17.5 | 17.5 | 21.875 | 35 |
| 6 | 20 | 20 | 25 | 40 |

- `Damage Vehicle Rank` 3 and 5 point at 12.5 and 17.5 if the rank is the entry index (candidate, joined by name).
- Damage to an enemy vehicle is the damage entry (12.5 at rank 3), not an `AntiRepair` row: those rows are reduced repair on a friendly vehicle under Anti-Repair (L4114 below). Whether every 0.1 s tick re-triggers the damage is not stored.
- Test: health an enemy tank loses in 5 s of Repair Tool use.

81 raw-offset checks matched.

Tests: repair time of a damaged tank with one and with two repairers; health an enemy tank loses in 5 s of Repair Tool use.

## L4021 - Explosive, throwable and supply gadget graphs (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4021-explosive-and-supply-gadget-graphs.json). Read from compiled expression graphs with `exgraph.py`; detail in the run folder (`expression-graphs/findings/gadgets-explosives-supply.md`).

- Claymore (`SimEx_ClaymoreFrag`): damage = BaseDamage x pellets x sprint modifier x range term x (0.67 if the target's armour is above 0), rounded to steps of 5. Pellets come from PelletCount, a stance factor and distance, with constants 2.3 and 25, clamped to PelletLimit. A -3 offset enters the range term. The tunable values themselves are not in the graph.
- Supply crate (`SimEx_SupplyCrate_Granite`): tick period 5 s (floor 0.01); each tick applies a per-weapon-class ammunition affector with parameter 4.95; the target must have health above 0.
- Flashbang, Stun Drill and Stun Drill trigger flash share one rule: effect class from view angle (in front, sides, behind) and close or far range, six duration tunables, plus 0.2 s, through `Affector_Flashbang`.
- Concussion grenade: three rings (close, mid, max radius tunables), each with its own duration tunable and its own entry of `Affector_ConcussionGrenade`.
- PTKM1R: only vehicles faster than `VehicleMovingThreshold` and between MinimumRange and MaximumRange trigger it; scan period 0.1 s; without a perk the scan uses a 180 half-angle and range 50, with it a 90 half-angle and 1.5 x MaximumRange (L4105 below).
- Incendiary, thermobaric, proximity grenade and others are described in the findings file; those rows are a delegated reading and are not individually raw-checked.

14 raw-offset checks matched.

## L4026 - Tool and miscellaneous gadget graphs (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4026-tool-and-misc-gadget-graphs.json). Read from compiled expression graphs with `exgraph.py`; detail in the run folder (`expression-graphs/findings/gadgets-tools-misc.md`).

- Defibrillator (`SimEx_Defib`): charge time = clamp(`TimeToFullCharge` - `ActiveReviveTimeReduction`, `ChargeTimeMinimum`, `TimeToFullCharge`). Effects: `Affector_Damage_Defibrillator` parameter 0.5, `AffectorRevive_Defibrillator_Ranked` parameter 2.0 (entry 6 when the action enum is 24), `Affector_Supercharge` parameter 5.0 when an upgrade test passes. Search radius is the larger of the friendly and enemy range tunables.
- EIDOS (`SimEx_EIDOS_Logic_GameVolume`): alive time = `EIDOS_Alive Timer` + `PerimeterDefenseTimerExtension` (upgrade only); ends when the timer completes or intercepts reach `EIDOS_Max Intercepts` + `PerimeterDefenseProjectileAddition` (upgrade only); intercept search every 0.1 s within `EIDOS_Max Intercept Range`. MPAPS has the same structure with its own tunables.
- Mobile jammer: radius x `ImprovedJammerRadiusMulti` with the upgrade; jam, lock-jam and projectile-jam effects applied with parameter 0.2; self-jam uses `JammingDuration_Self`.
- Drone out-of-bounds timer: rises at 1 x and decays at 2 x frame time, capped at `Drone_Max Time Out Of Bounds`, checked every 0.25 s.
- Adrenaline shot: three self effects (flak, suppression, debuff removal) all take `AdrenalineShot_Duration`.
- Gas mask, TUGS, laser designator, repair tool, deployable cover, Lancet and tracer dart are described in the findings file; those rows are a delegated reading and not individually raw-checked.

10 raw-offset checks matched.

## L4029 - Game-mode graphs (battle royale, Gauntlet, shared modes, single player) (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4029-game-mode-graphs.json). Read from compiled expression graphs with `exgraph.py`; detail in the run folder (`expression-graphs/findings/gamemodes.md`).

- Sabotage gadget: arming 30 s (needs on ground), interact fill 0.45 s, search range = `Sabotage_Distance` + 1 (+ `ImprovisorDistanceAdd` with the upgrade), applies the disable-all-vehicle-weapons effect for 29 s; blocked during the insertion sequence.
- Sabotage projectile: the vehicle-sabotaged effect lasts 26 s; state steps at 28.7 s and at 6.5 s and 10.5 s after attach; immobilise duration = 26 - state 1 duration.
- Capture rate (`TeamInsideVolume`): `CaptureSpeedMultipliers`[clamp(players, 0, 4)], x `fAssaultClassCaptureModifier` when the assault-class kill switch is on.
- Battle royale loadout crate points: radius = zone radius x random^0.66, 20 tries per crate.
- Battle royale airdrop placement: small-ring mode when ring radius < `BR_Airdrop_Small_Ring_Radius`; slope accepted below 0.1; a buffer ratio pulls the point toward the centre; reward-drop search constant 0.35.
- Night Raid (single player) speed modifier: (0.715 + 0.285 x clamp((d - 2) / 13, 0, 1)) x 0.85, otherwise 0.87.
- Contract counters (damage, headshot, kill, vehicle, capture, loot) are squad accumulators with thresholds passed in.
- MCOM interaction graphs hold 60 and 4 constants (read as seconds; role inferred).

13 raw-offset checks matched.

## L4030 - In-round progression, remaining gadget and AI graphs (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4030-in-round-progression-and-remaining-gadget-graphs.json). Read from compiled expression graphs with `exgraph.py`; detail in the run folder (`expression-graphs/findings/gadgets-perks-ai.md`).

- Passive upgrades (period / effect duration): low profile 1.0 / 1.1 s, stance flak 1.0 / 1.1 s, mechanized infantry 2.0 / 2.1 s, vehicle health plus 2.0 / 2.0 s, enhanced filtering every 0.333 s.
- Active Medic: 7 m radius, crate-healing and ammo effects of 1.1 s, plus a 10 s self buff. Active Attack: 10 m squad radius, ends after 4.9 s. Active Repair and Anti-Repair: 10 s.
- Combat High: kills within 5 s of each other raise a stack from 0 to 5; each stack applies `Healing_CombatHigh` with parameter 0.1. Repeatable Reward stacks to 4.
- Mortar fire support: a ranging shot, then volleys; shells spawn 300 above the target with vertical velocity -100, landing in a random disc of `Mortar_DispersionRadius`; `FireSupportActive` multiplies shell count by `Artillery_IncreaseShellCountPerVolley`.
- Sniper decoy: every 2 s applies an anti-glint effect (2.1 s) within 5 m; fires a fake effect every 1.5 to 6 s at random.
- AI health ping: starts below 95 health and clears at 100; a squad leader counts as recently damaged for 2.0 s.
- Sabotage timings repeat L4029 (29 s weapon disable, 26 s sabotaged).

11 raw-offset checks matched.

## L4035 - Values in the effect assets that graphs apply (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4035-effect-asset-values-for-graph-effects.json). Decoded from the effect (affector) assets named by the expression graphs; table in the run folder (`expression-graphs/affectors-table.tsv`).

- The table `expression-graphs/affectors-table.tsv` lists the 208 effect assets named by simulation graphs with their class and non-default stored fields.
- Defibrillator: both revive effects (`AffectorRevive_Defibrillator_Revive`, `_Ranked`) hold six entries of 50, 60, 70, 80, 90, 100 (read as health restored, chosen by entry index); the damage effect holds entries rising from 50 in steps of 10. `AffectorRevive_HealthRestored` holds 100, 90, 80, 75, 70, 60, 50, 40, 30, 25, 20.
- Explosive damage multipliers: `Affector_Flak` 0.67 (the same 0.67 the Claymore graph uses, L4021), adrenaline shot flak 0.8, giga shield 0.5.
- Combat High healing entries 5, 6, 7, 8, 9, 10 (one per stack). Medical triage healing 20 with 1.0; emergency damage control extra heal 70 with 2.0. Auto-regeneration: resilient 30 and 2.5; hemostatic smoke 12.5 and 2.5.
- Spotting: low profile spot duration x 0.667 and spot delay 1.2; improved jammer target spot duration x 0.5 and time until spot 1.5; anti-air anti-spotting spot time x 0.75.
- Lock-on: mark target 1.34; anti-air and attack helicopter passive lock-on time 0.8; tracer dart locking signature multiplier 11; smoke discharger locking jammer 25, 15 and 0.2.
- Mechanic overheat: stationaries 0.5, vehicles 0.9. Gadget over-repair 20. Ceramic armour entries 121 and 242 (and 40, 80) with 0.5. Race-mode catch-up boost entries are 1.02^n, from 1.0 to 1.148685.
- Defibrillator charge against EA: stored full charge 1.0 s matches the 1.2.3.0 note; the stored minimum is 0.3 s where the note says 0.35 s (L232). The graph rule gives 1.0 - 0.7 = 0.3 s when the active-revive reduction applies.

52 raw-offset checks matched.

## Signal Jammer (ADS-17 6GHz), new in 2.1.2.0 (10 November 2026)

First read of a gadget added in 2.1.2.0. No lead number and no receipt: one worker read the 2.1.2.0 raw capture with `frosty-ebx-decode.py --exact-floats`, and the radius, health, replenish and kill-switch rows were cross-checked against the update's registry diff. Nothing else here has been reviewed. Evidence files are in the update run folder (`reports\weapon-analyzer-research\2026-11-10-update-2120-post\ADS17-trace\`).

Internal name `UAVJammer`. Files: `Common/Hardware/Gadgets/Misc/UAVJammer/` and `Common/Hardware/Gadgets/Tools/UAVJammer/`; none exist in 2.1.1.0. It is a placed object built as a small vehicle (`VEH_UAVJammer`), and its weapon file reuses the Spawn Beacon's deploy-time table.

| Gadget | Class | Finding |
|---|---|---|
| Signal Jammer | Attributed UI statement | UI record `Common/UI/Static/MetaData/S5/UIGadgetAbilityMetaData_C2S1B2`. Model name `088FF15E` "ADS-17 6Ghz"; name `C7595836` "Signal Jammer"; description `088A875C` "Deployable information denial device. Enemies within its radius cannot spawn squadmates and suffer restricted intel, including distorted maps, spotting, killfeed, and objective status."; short description `B4B3A019` "Deployable information denial device." |
| Signal Jammer | Attributed UI statement | Tutorial strings, not in a captured file: `7796FD80` "You are in the radius of a deployed Signal Jammer. Minimap and Spotting will be disrupted until you leave the radius or destroy the source gadget." and `D97F0E4F` "Deploying the Signal Jammer will disrupt the minimap and restrict spotting distance for enemies while the gadget is active." |
| Signal Jammer | Stored source value | Availability: last of 11 in the four Recon gadget slot lists (`EquipmentSlot_Gadget1_Recon`, `_Gadget1_Recon_Loadout2`, `EquipmentSlot_Gadget2_Recon`, `_Gadget2_Recon_Loadout3`); no other class list references it. Kill switch `UAVJammer_Ability` false in `KST_CH2_S01_B2`. Stat id `gad_uavjammer`. The unlock requirement is not in the captured files. |
| Signal Jammer | Stored source value | Radius: `MUT_CH2_S01` rows `UAVJammer_Radius_MP` 21.0 and `UAVJammer_Radius_Granite` 100.0 (battle royale, out of scope here). Both are read by `SimEx_UAVJammer` and `VEH_UAVJammer`. |
| Signal Jammer | Stored source value | `GRX_Gadgets_Glacier`: `VEH_UAVJammer.MaxHealth` 25.0 (min 0.0, max 4095.0), `RegenerationDelay` 5.0, `RegenerationRate` 0.0. Ammo 1 / 1 / -1, `AutoReplenishDelay` 30.0, `AutoReplenishMagazine` true (a resource tuple, as for the Spawn Beacon). Destruction explosion damage 0.0. |
| Signal Jammer | Stored source value | Effects named by `SimEx_UAVJammer`: `Affector_UAVJammer_Jammed` (no numbers) and `Affector_UAVJammer_SpotSharing` (one stored value, 10.0; unit and rule unknown). The soldier graph gains a state `IsUAVJammed`, set when a soldier holds at least one jammed marker. `Glacier_Soldier` reads a new switch `KS_UAVJammerBlocksSquadSpawn` (false). |
| Signal Jammer | Stored source value | Links to other gadgets, checks only: `VEH_SpawnBeacon` reads the Signal Jammer's jammed marker (new in 2.1.2.0), and `VEH_UAVJammer` reads the Mobile Jammer's jammed marker. What either check does is not traced. The Mobile Jammer's UI name changed to "Gadget Jammer" in the same build. |

Not established:

- How the radius, the marker and the 10.0 are applied (who is affected, line of sight, tick rate). The compiled graph of `SimEx_UAVJammer` (resource `1155f12ce08ad45f`) is not captured.
- The minimap, killfeed and objective-status disruption: no captured file reads `IsUAVJammed`. Uncaptured candidates are `Common/UI/HUD/WorldIcons/Widgets/Map_JammerRadius_Bigmap` and the two tutorial records `CAT_UAVJammerRadius` and `CAT_UAVJammerUse`.
- The squad-spawn block: the switch and the marker check sit in the soldier file, but the wiring between them is not traced.
- Any duration, lifetime or placed-count limit: none found. The 60.0 time to live on the spawner projectile is a Spawn Beacon template value and is not the jammer's lifetime.
- Effects on drones, guided missiles or lock-on: none found. Its graph does not import the lock-jam or projectile-jam effects the Mobile Jammer's graph uses (L4026).

## Named settings 1.4.3.5 to 2.1.2.5, and lock controllers re-read (26 November 2026)

Run folder `reports\weapon-analyzer-research\2026-11-27-gadget-pass` (datamining folder): the full
registry diff (`reg-1435-2125.tsv`, `frosty-registry-diff.py` over the two collections, each with its
own descriptors), the gadget rows as a list (`ledger-1435-to-2125.txt`), and the scripts. A plain
reader's summary per gadget is in [the mechanics overview](../guides/GADGET_MECHANICS_OVERVIEW.md).

- `GRX_Gadgets_Glacier` rows: 47 changed, 186 added, 222 removed. Most of the count is layout: the
  `GS_DrillGL` dispersion block (94 removed, 9 changed), duplicate `GS_M4SLAM` `#2` rows, and
  duplicate-named locking-controller rows whose order differs between the builds.
- Changed scalars with a named owner: `FragGrenade_Detonation Delay After Bounce` 1.4 to 1.1;
  `AssaultLadderConfig.RampAngle` 52 to 45; Supply Pouch `ReloadTime` 0 to 0.1 (1 in between); bare
  `Range` 3 to 15 (owner not given).
- Removed rows (their values are no longer named): `C4_Arm Delay` 0.5 and the unbound `PB_C4` rows;
  `EODBot_Max Detection Distance` 40, `EODBot_Time To Full Track` 0.5, `EODBot_Tracking Max Angle`
  12.5, `EODBot_Should Detonate Explosives`; `PLD_World Lock On Time` 1, `PLD_World Locking Cooldown`
  0.5, `PLD_World Locking Max Angle Deviance` 20, `PLD_Handheld Spotting Max Distance` 500;
  `M320_LVG_BlastRadius` 3.5; four `Thermobaric …` rows (fire damage duration 4); `AirburstIncendiary_
  SmokeBlockingRadius` 2.5; `Drone_Destroy Gadget Cooldown` 5; `VSC_Total Ammo Supplies` 15 and
  `VSC_Resupply Neutral Vehicles Max Time` 15; `AdrenalineShot_Rank` 5; `SupplyPouch_
  HealthRegenerationRate` 25 and `SupplyPouch_RegenerationDuration` 4 (the "25 for 4" rows); `PB_M320Smoke` and `PB_M320StickyLauncher`.
- Added rows: full `WB_IGLA` and `PB_NS_IGLA` sets; `WB_UAVJammer` and `VEH_UAVJammer` (Signal
  Jammer); `BR_*_AmmoProvided` 60, 5, 50, 60, 10; `ATMine_TransportDetectionInterval` 2; four
  `PTKM1R_CivilianVehicle…` rows (dispersion 4 to 12, velocity 10 to 30).
- Lock controllers (`Class_9a3efaa2`, the six fields named in L3308) read from every gadget weapon
  file on both builds (`locks.py`, 189 and 200 files, 11 with controllers): identical on 1.4.3.5 and
  2.1.2.5 for `WB_Stinger`, `WB_IGLA`, `WB_Javelin`, `WB_MBTLAW`, `WB_PLD`, `WB_AT4`, `WB_RPG7V2`,
  `LTLMII_WB`, `KineticStrike_WB` and the two shared controllers. The registry's lock-row "changes"
  are therefore not shown to be real; they sit on duplicate names.
- The IGLA's own file (1.8 and 1.2, ray 600 and 800, minimum range 39) and its registry rows (1.0,
  ray 700 and 840 painted, minimum range 50) disagree. Which applies is the standing L3308 question.
- Gadget files by raw hash (`gad_a.py`): 540 of 2,251 changed from 1.4.3.5 to 2.1.1.0; 714 changed,
  1,573 added and 302 removed to 2.1.2.0 (the capture's route list also grew); 2 changed to 2.1.2.5.
  Only the Supply Pouch folder was diffed value by value.

### Value-level recheck of every changed gadget file (26 November 2026)

`recheck.py` in the same run folder (`reports\weapon-analyzer-research\2026-11-27-gadget-pass`): of 1,949
gadget files present on both 1.4.3.5 and 2.1.2.5, 829 differ by raw SHA-256; all 829 decoded on both builds with
each build's descriptors, no failures. Scalars are keyed by their last field hash, so object order, class
renames and re-nesting do not count. Result: 220 files have no scalar difference, 179 differ only in which fields
exist, 430 hold some value-level difference; after dropping known layout fields and files that are artwork,
sound, UI, prefabs or graph sources by name, about 35 gameplay files hold a like-for-like change
(`recheck_report.txt`). Limits: a change inside a field whose entry count also changed is not paired (a second
pass over FIELD_MAP-named fields found five such files, all ammunition blocks added or removed); graph bodies
are not read.

| File | Field | 1.4.3.5 | 2.1.2.5 |
|---|---|---|---|
| `Mines/PTKM1R/PB_PRJ_PTKM1R_EFP` | `Field_19861d8c` (BlastDamage) | 160 | 142 |
| `Mines/ATMine/PBNS_ATMine` | `Field_09f31feb` | 0 | 0.1 |
| `Misc/CeramicArmor/CeramicArmor_WB` | `Field_8dcef541` (SpawnDelay) | 2.0 | 1.725 |
| `Misc/PLD/WB_PLD`, `VEH_GAD_PLD` | `Field_ed10e827` (Duration) | 9 | 2 |
| `Misc/MobileJammer/MobileJammer_WB` | `Field_151d848e`, `Field_e70158eb` | 0.4674, 0.4675 | 1.0, 1.0 |
| same | `Field_2e9bf47e` (WeaponFiring, unnamed) | 1.0 | 1.5 |
| same | `Field_16e6fa59`, `Field_1180f1ee`, eight flags | 4, 2 | 0, 1 |
| `Throwables/SupplyCrate/Gadget_SupplyCrate_WB_TempWeaponDeployTimeArray0` | `Field_ada3e7d9` | 0.68 | 0.65 |
| `Throwables/SupplyCrate/PB_SupplyCrate`, `PB_SupplyCrate_FireSupport` | `Field_242ccf78` | 2 | 1 |
| `Tools/DeployableCover/DeployableCover_WB` | MagazineCapacity, NumberOfMagazines, InitialAmmo | 30, 6, -1 | 1, 1, 0 |
| `Throwables/C4/WB_C4` | `Field_825a1c00`, `Field_33ebe359` | 2, 2 | 1, 1 |
| `Throwables/C4/BlastCurve_C4` | one point | 0.99579 | 1.0 |
| `Tools/SniperDecoy/PB_SniperDecoy` | `Field_825a1c00`, `Field_33ebe359` | 10, 9 | 8, 7 |
| `Tools/SpawnBeacon/VEH_SpawnBeacon` (and `_SpawnAdrenaline`) | vector 0, 0.2, 0 and a flag | | 0.11, 0.65, -0.21 |

The registry row `Vehicle_HUD_Locking_PainterPainterMaxDuration` 9 (L3308) is not in the registry diff, so it is
unchanged; whether the files' `Duration` (9, now 2) is the same quantity is not established. No like-for-like change in the gameplay files of the grenades,
Claymore, M4 SLAM, launchers, Defibrillator, Repair Tool, MP-APS, EIDOS or T-UGS.

### Registry default against own value, both builds; new folders; card check (26 November 2026)

Same run folder. `rva.py`: for the 22 gadget weapon files whose name equals a registry owner on both builds, the
eight named values of the primary-fire block (MagazineCapacity, NumberOfMagazines, InitialAmmo, AutoReplenishDelay,
AutoReplenishMagazine, AutoReplenishRounds, ReloadTime, RateOfFire) were read from the file (first occurrence under
the object `WeaponFiring.PrimaryFire` points at) and from `GRX_Gadgets_Glacier` on 1.4.3.5 and 2.1.2.5.

- 153 pairs agree on both builds; 14 differ on both; none converged or diverged. The only moved value among the 14
  is the Supply Pouch registry `ReloadTime` (0 to 0.1; file 1.0).
- The 14: `ReloadTime` registry 0.5 against file 0 for `DeployableCover_WB`, `DeployableMortar_WB`,
  `Gadget_ATMine_WB`, `M18Claymore_WB`, `MPAPS_WB`, `PTKM1R_WB`, `SniperDecoy_WB`, `WB_VehicleSupplyCrate`, and 0.5
  against 0.75 for `M4SLAM_WB`; `RateOfFire` 200 / 85 (`Gadget_ATMine_WB`), 300 / 60 (`M18Claymore_WB`), 550 / 60
  (`SniperDecoy_WB`); `WB_C4` `NumberOfMagazines` 4 / 3; the Supply Pouch row above.
- Limit: 13 registry owners (names with spaces, such as `PLD_Handheld_Weapon Blueprint`) were not matched to a
  file; first-occurrence reading can pick a modifier's block where a file holds several.
- In-game checks this suggests: C4 carried count 4 or 3 (operator reading in game, 26 November 2026, 2.1.2.5:
  4, the registry value; the file's 3 is not used); IGLA lock time about 1.0 or 1.8; AT mine 195
  or 300 (the L3314 test).

Gadget folders by full asset catalog (`cat.py`): 130 on 1.4.3.5, 132 on 2.1.1.0 (`BattlePickups/DSPulse`,
`Launchers/M320AT` added), 134 on 2.1.2.0 and 2.1.2.5 (`Misc/UAVJammer`, `Tools/UAVJammer` added). The other
folders first seen in the 2.1.2.0 capture were in the October catalog and only not captured. DS Pulse named rows
are in `GRX_Weapons` (`DSPulse_WB…`: capacity 160, 1 magazine, rate of fire 479.999, reload 6.7 and 5.83,
`InitialSpeed.z` 300, replenish delay 5); `MutatorDatabase_Loot` has `BP_PulseRifle_Disabled` true; the kill-switch
file has `DSPulse_Ability` and four `…M320AT…` rows, all false. `M320AT` has no weapon file in its folder.

Card check for the mechanics overview: four Haiku 5.5 readers compared each card's numbers with the guide text
(about 720 numbers, 25 flagged); every flag was traced by hand: 24 are values from this page that the readers did
not have, one a miscount (22 `GS_M4SLAM` rows, not "about 25"), corrected.

**2.1.3.0 (8 December 2026)**, `reports\weapon-analyzer-research\2026-12-08-update-2130\O-lists\`: `Lancet_WB` `AutoReplenishDelay` 3 to 25 and `AutoReplenishRounds` 1 to -1, so the file now equals its registry rows (the registry row was renamed `Lancet_Ammo` to "Lancet_WB - Ammo"). `WB_IGLA` and `WB_Stinger` `Field_ae9b5ff5` from 800, 750 or 1000 to 1500 in eight places: `CheckVisibilityLength` of the locking controller, next to its lock range `RayLength` ([L4141](../../reference-data/provenance/frosty-2026-12-23-L4141-vehicle-thresholds-and-damage-candidates.json)). By its name it is the distance over which line of sight to the target is checked. Assault Ladder `MinLength` 1.3 to 2.0 (registry; the file was restructured). None is in the notes. Follow-up, same day: `Gadget_SupplyCrate_WB` shrank from 15,378 to 7,752 bytes (35 to 18 objects) because the deployable entity it held inside the file was taken out. In 2.1.2.5 one of its three modifier branches pointed at that embedded entity; in 2.1.3.0 that branch has no projectile override, and a new fourth branch (unlock `4102c130`, not in the catalog by GUID) imports `PB_SupplyCrate_FireSupport`, which gained an area block `Class_86c8d676` (two radius values 1.75, seven or more linked assets, `Field_cf9689b1.Field_043d7a08` 5.1). The embedded entity of 2.1.2.5 had the same class with 1.25, two linked assets and 0.1. This is note line 19 (Logistics Expert in the Fire Support path now raises gadget resupply speed). The block is the supply area: `Field_a5344c85` holds its radius pair and `Field_a21a7b29` the effects given to soldiers in range (seven gadget files use it: supply pouch 4.0 m with two effects, vehicle supply crate 6.5 m with one, campaign squad crate 3.5 m). `PB_SupplyCrate` and `PB_SupplyCrate_FireSupport` now have the same radius (1.75) and the same seven effects but one: the ordinary crate lists `Affector_SupplyBase`, the Fire Support crate `Affector_AutoreplenishPlus` (`Common/Gameplay/InRoundProgression/CrateResupplyPlus`). In 2.1.2.5 the Fire Support crate file had no supply-area block and the gadget file did not import it; the embedded entity it used instead had a 1.25 area with two effects (`Affector_Ammunition_AmmoBox`, `Affector_GadgetsAndThrown_AmmoBox_Instant`). `Affector_AutoreplenishPlus` also gained `Field_492c22c3` = 3, the value `Affector_SupplyBase` and `Affector_AutoReplenish_AmmoCrate` already had. So the fix is the wiring: the path now selects a crate that applies the plus effect. How much faster the plus effect is, is not stored in these three effect files (same two integers, different class).

## L4105 - Gadget graphs: mines, Claymore, throwables, drones, call-ins (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4105-gadget-graphs-mines-throwables-callins.json). Read from 35 of the 87 gameplay graphs among 148 gadget bodies captured on 29 November (run folder `2026-11-29-reopen-sweep/L4105`; all 99 recorded constants re-read by the lead). Stored logic; not checked in game.

- **Launchers:** the graphs in this slice are presentation only (the Javelin locking-rate graph holds UI thresholds). Lock rules stay with the locking-controller objects above.
- **Mine arming (new):** the M15 AT mine arms 2.0 s after placement, the PTKM-1R 1.5 s.
- **PTKM-1R scan:** without the perk (id 3318450748, unresolved) the scan uses `SearchHalfAngle` 180, range 50 and minimum range 5; with it the half-angle is 90 and the range `MaximumRange` x 1.5 = 75. Scan every 0.1 s; vehicles slower than 4.5 are ignored. Its civilian-vehicle dispersion runs 4 to 12 over speeds 10 to 30.
- **Claymore (formula completed):** `Range` 15, `BaseDamage` 2, `PelletCount` 700, `PelletLimit` 25, stance factors 1.19 standing and 0.79 crouched, armour 0.67, rounded to 5, and `SprintModifier` 2 for a sprinting target. Result: 50 against a standing target and 100 against a sprinter (35 and 65 with armour). No range falloff in this graph.
- **Concussion:** rings confirmed (3.5 s within 5 m, 2.5 s within 7, 1.5 s within 9). The ADS block (L4099) compares remaining **ticks** with 40, not seconds.
- **Thermobaric:** two graphs. `SimEx_Thermobaric` hard-codes fire 3.0 s and concussion 2.5 s; `SimEx_OverlapAndApplyThermobaricAffector` reads `Fire damage duration` 2.5 and `Concussion effect duration` 1.0. The player projectile uses the second (L4109 below); the 4.0 s in the table above is in neither.
- **Incendiary:** fire radius 2.2 against the grenade radius 1.7; exit burn 4.0 s; update every 0.25 s.
- **Flashbang:** durations confirmed (3.5 / 2.5 / 1.5 / 1.0 / 0.6 / 0.2 s plus 0.2, ranges 6 and 12 m, angles 60 and 90); screen intensity by rank 1.0 / 0.8 / 0.6 / 0.3 / 0.2 / 0.1.
- **Supply Pouch:** effect lasts 10.1 s (15.1 s with perk id 265749456, unresolved), 1 s tick.
- **Drones:** battery drain x7 per attached explosive (about 11.4 s of flight with one); maximum range 350 m with signal glitch from 300 m; out-of-bounds timer 3.0 s; drone spotting 60 or 160 m by zoom level, with the Enhanced Perception factors.
- **Call-ins:** nine call-in ability ids mapped; a call-in is removed 0.3 s after use; artillery 18 shells 0.57 s apart over 45 m and smoke 6 shells over 50 m (rows registered in the battle-royale registry; multiplayer use not shown); air-drop landing rule 20 m / 0.35 m / 6 s.
- **Smaller:** smoke puts out fire gadgets (0.5 s tick); proximity sensor radius 7.0 (x1.5 with perk id 424427872), 2.0 s; ammo crate tick 5 s.
- **Checks without a recording:** drive over a fresh AT mine within 2 s (no detonation); Claymore 50 at 1 m standing and 100 sprinting; healing continues about 10 s after leaving a Supply Pouch.

## L4104 - Gadget graphs: defibrillator, NVG, gas mask, Perimeter Defense, PLD, jammers, EOD bot (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4104-gadget-graphs-defib-nvg-pld-repair.json). Read from 19 of the 61 gameplay graphs among 118 gadget bodies captured on 29 November (run folder `2026-11-29-reopen-sweep/L4104`; all 44 recorded constants re-read by the lead). Stored logic; not checked in game.

- **Defibrillator charge tiers (new):** charge time 0.3 s; progress below 0.40 gives tier 0, then tiers step at 0.52, 0.64, 0.76 and 0.88, with full charge the top. Both the revive affector and the enemy damage affector hold 50, 60, 70, 80, 90, 100, so a tap revives for 50 and a full charge for 100 (the full-charge index is one past the six entries and resolves to the last, L4126 below). A perk (id 2964503376, unresolved) changes one parameter from 2.0 to 5.0.
- **Quick Plating (answers the 25% against 1.5 question):** `SimEx_CeramicArmor` multiplies the plating stat by 1.76 with the Pointman perk and 2.34 without: ratio 0.752, about 25% faster, as the text says. Battle royale only.
- **NVG:** reserve 51, drain 1.0 per second, recharge 11 per second, usable again at 20; each extra goggle pickup adds 15 (cap 75) and drains first at 0.5 per second.
- **Gas mask:** multiplayer values reserve 40, drain 1.0 (only in gas), recharge 3.0, usable at 20. The Fumigator 1.2 multipliers are only in the battle-royale branch, so the text's +20% is not applied in the multiplayer branch.
- **Perimeter Defense (conflict with text):** lifetime 5 s plus `PerimeterDefenseTimerExtension` 3.0 with the Defense-Focused perk; the text says extended by 5 s. Intercepts 3 plus 2 match the text.
- **PLD:** a painted vehicle is spotted at paint start when `PLD_SpotVehicleOnLaserPaintStarted` is on (stored true; polarity assumed), otherwise at half the lock. Enhanced Perception adds 3 s to the soldier 5 s, vehicle 30 s and gadget 20 s spot durations, with range x1.33 and angle x1.1.
- **Signal (UAV) jammer:** radius 21 m; the jammed state is re-applied with a 2.1 s parameter, so it clears about 2 s after leaving. Handheld jammer self-use 15 s.
- **EOD bot:** the 120 s lifetime stops draining while it is arming an objective; arm distance 3.0; repair range is the tunable 3.2 (the graph's 4.0 is an unreached fallback, L4126).
- **Repair tool:** rank 3 selects 12.5 from the damage table; parameters 0.1 (damage) and 0.25 (repair). The repair rows are per second (L4114 below).
- **Drone:** top speed 8.5, slowed to 0.85 / 0.75 / 0.70 with one, two or three stuck items. **Sniper Decoy:** hides scope glint for friendlies within 5 m. **Tracer dart:** Interact within 4 m removes an attached dart.
- **Checks without a recording:** tap-revive against a full-charge revive (50 against 100 health); NVG shuts off after about 51 s; in gas with Fumigator the mask lasts 40 s, not 48; Perimeter Defense lasts 8 s with the perk, not 10.

## L4109 - Gadget graphs, second pass: live thermobaric values, proximity sensor, breaching dart, payload drone (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4109-gadget-graphs-second-pass-thermobaric.json). Continues L4105 (run folder `2026-11-29-reopen-sweep/L4109`; 27 more graphs read, every recorded constant re-read from the body). Stored logic; not checked in game.

- **Thermobaric, settled:** the player projectile `PB_NS_M320Thermobaric` references the tunable graph: **fire 2.5 s, concussion 1.0 s**, radius 1.0. The hard-coded 3.0 s / 2.5 s graph is referenced only by a single-player enemy projectile. The 4.0 s in the table above is in neither. No vehicle thermobaric exists.
- **Proximity sensor, vehicle rule:** vehicles in the sphere are spotted only when moving faster than 0.5, whatever the soldier threshold of 4.0; parked vehicles are dropped. Radius 7.0 (10.5 with the Intel upgrade), spot 2.0 s. Rests on two assumed set operations.
- **Breaching and gas dart:** drills a surface thinner than `MaxDrillDepth` 0.4 m (up to 10 surfaces, 0.1 m apart), taking `DrillTime` 2.0 s, then stuns after 0.5 s; surface angle threshold about 58 degrees. The gas dart hard-codes its 0.5 s. The stun flash reuses the flashbang rule with its own rows.
- **Payload drone (TRV-150):** maximum velocity 6.0, minimum height 1.0 (rows in the free-to-play registry; multiplayer use not shown); speed x0.85 / 0.75 / 0.7 with one, two or three attached projectiles.
- **Smaller:** M4 SLAM placement ray 2.5 m; supply crate parachute cut 0.35 above ground or after 6.0 s below 20; a throwable Decoy that is in no loadout fires fake shots every 0.5 to 2.5 s (the Sniper Decoy is 1.5 to 6 s, L4126); an explosion removes tracer darts in its radius and disarms incendiary grenades; destroying a UAV call-in starts a 3.0 s ramp before the ability is removed.
- **Not in any graph:** mobile respawn placement rules, spawn delay and maximum deployed. Nine projectile bodies (C-4, supply crate and pouch, AT mine, Claymore and others) are empty graphs.
- **Checks without a recording:** throw a proximity sensor beside a parked and a slowly moving tank (only the moving one is spotted); a breaching dart on a thin wall drills through about 2.0 s after sticking.

## L4114 - Tool gadget graphs, second pass: repair rates, PLD lock, T-UGS, MP-APS, reading rules (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4114-gadget-graphs-repair-pld-tugs-polarity.json). Continues L4104 (run folder `2026-11-29-reopen-sweep/L4114`; 36 more graphs read). Stored logic; not checked in game.

- **Repair rates, keyed:** `Affector_VehicleRepair` has 16 entries, each bound to a named per-second row: Repair Tool 40, 60 with Active Repair; EOD bot 40, 75 with Active Repair; and the same with Anti-Repair on the target, 30 and 45. So the "anti-repair" rows are reduced repair on a friendly vehicle under Anti-Repair, not damage. A 0.1 s tick refreshes the repair affector, making it a per-second rate. Against an enemy vehicle a separate affector applies 12.5 (rank 3) in the initial-damage slot; whether every tick re-triggers it is not stored. `SimEx_Generic_Repair` is in no capture.
- **Defibrillator index:** both affectors hold exactly six entries (50 to 100) with no clamp field; the full-charge index 6 is one past the end, and only clamp-to-last fits a full charge reviving at all. `DefibRevive_RankMultiplier` is read by no graph.
- **PLD:** lock time 1.2 s on both controllers, ray 750 m primary and 650 m secondary (confirmed from the registry and the PLD's own file, L4126), release 1.0 s, new-target hold 1.5 s. Painting grants the LaserPainted lock type, which 48 raw files list (Javelin, Stinger, IGLA, MBT LAW, mortar shells, about 20 vehicles): those can lock a painted target (inferred from list membership). A tracer dart grants the same tag.
- **T-UGS:** radius 15 m (x1.5 with the Intel upgrade), spot 2.0 s, health 40 regenerating 2 per second after 5 s; spots vehicles and gadgets (both switches true). Its detection rule for moving, sprinting or crouched soldiers is not decoded.
- **MP-APS:** 5 s alive (+3 with Perimeter Defense), ends at 3 intercepts (+2), recharge 20 s. Radius and what it intercepts are not in this graph.
- **Gadget vehicles:** drone health 30, lifetime 80 s, removed when its owner is dead or downed; EOD bot 120 s; PLD health 20; spawn beacon 25.
- **Adrenaline shot:** flak 0.8, suppression cleared and debuffs removed, each for 8 s.
- **Reading rules for later readers:** behaviour switches read by graphs (`KS_*` and named mutator rows) are read raw, true meaning the named behaviour is on (a graph wanting the off case uses NOT); this is a different thing from the `KST_*` unlock rows of the availability registries, where a stored true means the item is switched off (L4097); team-filter mode 1 is the owner's team and 2 other teams; function `a04ff621` allocates a local-variable slot and game time is `e2eec2be` (corrects the L4095 function table; no reading changes).
- **Checks without a recording:** 10 s of repair on a friendly tank adds 400 health (600 with Active Repair); a PLD-painted tank is spotted at once; a teammate within 5 m of a Sniper Decoy has no scope glint.

## L4126 - Conflicting values reconciled from raw (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4126-reconciled-conflicting-values.json). Ten places where two records disagreed, each re-read from raw on 2.1.2.5 (run folder `2026-11-29-reopen-sweep/L4126`). The verdicts below are the values to use.

| Item | Verdict |
|---|---|
| PLD second ray | **650** (primary 750, lock 1.2 s on both). Two copies that stored 750 on both were removed after 2.1.1.0; the deployed unit's blueprint still matches 750 by value. |
| Decoy fake-shot interval | Two gadgets. The **Sniper Decoy is 1.5 to 6 s**. The 0.5 to 2.5 s read in L4109 belongs to a throwable Decoy that is in no loadout. |
| Incendiary interval | Two quantities: the exit affector's stored tick 0.2 (burn affector 0.1), and a 0.25 argument when the fire-radius graph applies it. |
| EOD bot repair range | **3.2** (the tunable). The 4.0 in L4104 is a fallback the graph never reaches. |
| AT mine 1.8 and 2.0 | Two quantities: 1.8 is the ability file's active field; 2.0 is the arming value in the mine's graph. |
| Quick Plating | 1.76 with the perk against 2.34 without, ratio 0.752; the 1.5 is a clamp on another stat. Battle royale path. |
| Overheat Control vehicle factor | **0.9**, in the perk's vehicle affector; 0.5 for stationary weapons. Matches the text. |
| Mission Focused 3.5 | The same affector as Commanding Presence (Mission Focused is its in-game name): regeneration delay 3.5 s against 5 s; Low Profile applies the same affector. |
| Lock-on resistance | The registry value is live for IFV and AA: **0.6** (EA's 1.3.1.0 line gives 40% locking resistance; the file's own 0.8 fits neither 30% nor 40%). Helicopters likely 0.7, with no EA figure. |
| Defibrillator index 6 | **Decided by operator observation (29 November 2026, in game, not recorded):** a fully charged defibrillator revives to 100 health and an uncharged tap to 50. Index 6 therefore resolves to the last entry (100), as clamp-to-last predicts. Six entries, no seventh, no clamp flag stored. Index 6 is also passed when the target is being dragged, so a tap on a dragged teammate should also give 100; that case is not observed. |

## L4133 - Switchblade launcher (Loitering Munition), new on 2.1.3.0 and switched off (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4133-switchblade-launcher.json). Stored values; not in game yet by the stored switches.

- **What it is.** A multiplayer copy of the single-player Switchblade: a placed launcher that fires a drone the player steers in first person (TV-missile firing configuration). 24 new files under `RemoteControllable/SwitchbladeDrone`. New UI text "Loitering Munition" with a description saying its warhead is effective against vehicles and inflicts mobility damage.
- **Where.** The weapon file filters on game mode and names only the five Granite (REDSEC) modes; the ability imports the loot-gadget asset and there is a loot mesh. No loadout-menu metadata exists. It reads as a REDSEC pick-up, not a class gadget.
- **State.** `SwitchbladeLauncher_Ability` and `VehicleAbility_MP_SwitchbladeFiring` are stored true (switched off) in `KST_Glacier`.
- **Numbers.** Blast damage 70, blast radius 4 m, shockwave radius 8.5 m; max speed 28 m/s, engine strength 18, time to live 15 s (about 420 m at full speed); ability recharge 30 s; applies `Affector_Vehicles_MobilityDamage`. Damage by vehicle material is not read. The two unnamed 500 values are `BlastImpulse` and (likely) `ShockwaveImpulse` by the 7 December field-order proposals (`Class_9966532d` is `BFExplosionEntityData`): physics pushes, not damage.
