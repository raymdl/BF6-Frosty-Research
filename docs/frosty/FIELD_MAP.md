# Frosty field map

[Frosty docs](README.md) · [Tools](TOOLS.md) · [Game update guide](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_GUIDE.md)

BF6 EBX field and class names are hashes (`Field_xxxxxxxx`, `Class_xxxxxxxx`,
`Struct_xxxxxxxx`). This page is the single list of hashes with a known or probable
meaning. Check it before you investigate a hash, and add every new result here.

**The hash algorithm is not known.** FNV-1 and FNV-1a (32 and 64 bit), djb2 (both
forms, and the variant Frosty uses for string ids), SDBM, one-at-a-time, CRC32 and
Murmur3 do not reproduce known names (checked 13 and 16 September 2026). Do not try to
hash candidate names. Names come from value matching, structure, in-game tests and older
Frostbite games: look a hash up in [`field-names.tsv`](../../reference-data/frosty/field-names.tsv)
first ([how far to trust it](#names-from-older-frostbite-games-l4139-23-december-2026)).

**Confidence**

| Value | Meaning |
|---|---|
| Named | A named registry leaf (`GRX_Weapons`) matches all stated observations; current raw child/hash associations provide additional direct name evidence where linked. |
| Structure | Proven by links between objects (pointers, GUID joins, selector lists). |
| Value | Inferred from values that match site data, a formula or a UI string. |
| Tested | Confirmed by in-game screenshots or panels. |
| Probable | Best reading; not proven. |

A generic hash means nothing alone. Read the enclosing class or struct first
(see [Generic structures](#generic-structures)).

## Asset identity and references

| Hash | Where | Meaning | Confidence | Evidence |
|---|---|---|---|---|
| `Field_0c59fa06` | Asset root objects | Asset name (internal path), `CString` | Structure | [SDK field types](../../reference-data/provenance/frosty-sdk-field-types.json) |
| `Field_50f33881` | Asset wrapper (`Class_b2468102` and others) | Pointer to the primary object of the asset | Structure | Any WPM/zoom asset |
| `Struct_9bc51bd0.Field_6b28f68f` | Many | Wrapped external reference (for example a kill-switch registry) | Structure | [Attachment graph](DATA_GRAPH.md) |
| `Field_3f680d24` | Modifier objects | `Priority` (single-value GRX name). In GS bindings: entry index | Named (weak) | [GRX names](../../reference-data/provenance/frosty-grx-field-names-2026-09-13.json) |
| `Field_de6f63b3` | `Attachment_*`, `U_PRG_*` | Attachment ID hash, used by equipment prerequisites. On `Ability_*` files it is the id that `HasUpgrade?` graph calls test, and equals the DJB-xor hash (`h = 5381; h = h * 33 ^ c`) of the lowercase hyphenated instance GUID text (L4091; verified on 14,895 objects and every ability class, L4108) | Structure | [Compatibility](../../reference-data/provenance/frosty-attachment-compatibility.json) |

## Attachments, abilities and selectors

| Hash | Where | Meaning | Confidence |
|---|---|---|---|
| `Class_a9b2eb87` | `Attachment_*` | Attachment record | Structure |
| `Field_157a7d74` | `Attachment_*` | Progression (`U_PRG_*`) reference | Structure |
| `Field_fe77e9a9` | `Attachment_*` | Attachment category | Structure |
| `Field_6ee865a5` | `Attachment_*` | Point cost; the only cost field (`_W##` package suffixes are not costs) | Value, Tested |
| `Field_d7605aab` | Ability root | List of branches that the weapon offers | Structure |
| `Class_74f6b9e4` | Ability branch | One attachment branch | Structure |
| `Field_f86e0433` | Ability branch, Equipment | Progression (`U_PRG_*`) of the branch | Structure |
| `Field_64ef48eb` | Ability branch | Slot category; types in one slot share one choice | Structure |
| `Field_ffba60f0` | Ability branch | Action list (`Class_4ed159fb`) | Structure |
| `Field_def7f8dd/Struct_181e89a5` | Ability branch | Kill switch: registry `Field_e0b43a29/Struct_9bc51bd0/Field_6b28f68f`, local fallback `Field_043d7a08` | Structure |
| `Field_7e54e22c` | Action `Class_4ed159fb` | Unlocks: `U_WPM_*` package selectors and art unlocks; one action can list several | Structure |
| `Field_f1f008ba` | Action `Class_4ed159fb` | Additional unlock-import list; the primary census has 190 underbarrel WPM imports and one legacy bipod import. Application order is unresolved. | Structure |
| `Field_2717f5c2` | Action `Class_4ed159fb` | Exact `SRU_*` reference in 135 underbarrel actions; runtime function remains open. | Structure |
| `Field_072fe4eb` | Action `Class_4ed159fb` | Linked Ability: 135 underbarrel roots and four bipod roots. | Structure |
| `Field_b9875db0` | Action `Class_4ed159fb` | Matches the linked Ability's `Field_de6f63b3` ID in all 139 non-null cases; zero in all 5,976 null cases. | Structure |
| `Class_897c99a7` | WB part, `WPM_*` root | Weapon part (modifier package) | Structure |
| `Field_0cd9f20f` | WB | Part list: external `WPM_*` files and inline `Class_897c99a7` objects | Structure |
| `Field_819acc98` | `Class_897c99a7` | Selector GUIDs that enable the part (bare GUID strings) | Structure |
| `Field_9690d604` | `Class_897c99a7` | `WME_*` effect assets | Structure |
| `Struct_3e61171a` | GS binding | `Field_6d011165` selector GUID; `Field_2f0e5b83` bound modifier (`GRM_*`, `GID_*`, `GDM_*`); `Field_3f680d24` entry index | Structure |
| `Field_e70ce6be/Struct_4f9523cc` | Equipment | Prerequisite rule: `Field_399fae20` dependent attachment, `Field_f4142987` allowed attachment IDs | Structure, Tested (PP-19) |
| `Class_e7d2410a.Field_7f22bfb4` | Magazine package | Capacity including the chambered round (40 Rnd = `0x29`) | Value |

The [full raw action census](../../reference-data/provenance/frosty-audit-action-fields-2026-09-23.json)
and [Ability ID check](../../reference-data/provenance/frosty-audit-action-ability-ids-2026-09-23.json)
support the additional action fields above. These are class-specific structural
meanings, not canonical SDK names or native activation rules.

## Modifier operands and effects

`Struct_b1f8b400` is the operand record of a modifier. Across all `Common` records:
multiply `Field_5695ee1c` 209, override 164 (+9 flag only), multiply `Field_98a799ba` 56,
add 6. No record combines two operations. The order between modifiers on one field is
not known.

| Hash | Operation | Evidence |
|---|---|---|
| `Field_bbffe8bc` = True with `Field_bbbfe9cc` | Override with value; `Field_bbffe8bc` is the enable flag | Smooth `RecoilDuration` 0.05 / 0.066667; GCR camera values |
| `Field_4692836a` | Add (neutral 0) | `GRM_AutoIdentifier_P00` duration −0.0006 |
| `Field_5695ee1c` | Multiply (neutral 1) | Smooth recovery ×1.2 / ×1.728 |
| `Field_98a799ba` | Multiply operand (neutral 1); target and native order must be kept separate | FiringDecreaseCoefficient examples; [L17](../../reference-data/provenance/frosty-2026-09-24-L17-match-trigger-indirect-effects.json) also raw-verifies 1.728 under RecoilDecreaseFactor |
| `Field_9540bd8e` | Signed step on `WME_ADSTime_FOV_*`, `WME_ADSTime_Anim_*` (must agree), `WME_Draw_*` | Barrel ADS, draw (`P05` = 1) |

| Effect class | Field | Meaning | Confidence |
|---|---|---|---|
| `Class_743a3ce0` (`GDM_Array_*Dispersion_*`) | `Field_94752c29` → `Field_84e57075`; `Field_9540bd8e/Struct_d204f959/Field_4692836a` | Target array; signed index step (`0xffffffff` = −1) | Value |
| `Class_743a3ce0` | `Field_b574fa40` | Boolean; true on bipod/grip pod `HipDispersion_BTM_P20`, false on `_NoBipod`. Probably limits the step to a bipod/deployed state ([L61](../../reference-data/provenance/frosty-2026-09-24-L61-bipod-hip-dispersion.json)); see the shared header below | Inferred |
| Shared modifier header (inherited by `Class_743a3ce0` GDM, `Class_5e5631ff` GBM, `Class_bb838ff6` GRM, `Class_bb7f4ea1`, `Class_219954e8`; 110 roots) | `Field_94752c29` int32 at object offset 32; booleans `Field_9ca063e9` 36, `Field_b0057325` 37, `Field_897a3f2c` 38, `Field_b574fa40` 39, `Field_92cdfefc` 40, `Field_93dd77b9` 41, `Field_15cae63e` 42 | Activation conditions, read by value over every 1.4.3.5 modifier ([L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json)): `Field_897a3f2c` light enabled (the twelve `GBM_Increase_Hip_*_RGT_P10` only; engine dump `OnlyOnWeaponLightEnabled`); `Field_b574fa40` bipod or grip pod deployed (nine assets; dump candidate `OnlyInSupportedShooting`); `Field_93dd77b9` mounted up and `Field_b0057325` mounted side (`GRM_MountedVertical` / `GRM_MountedHorizontal` only; executable `DispersionAsRecoil_OnlyWhenMountedUp/Side`); `Field_9ca063e9` fire-mode gate (the six ERG/Semi modifiers: `GBM_NoIncrease_ERG/Semi`, `GRM_MatchTrigger_ERG_P15`, `GRM_RecoilConversion_ERG_P10`, `GRM_Recoil_ERG_P10/P20`); `Field_92cdfefc` the four `GDM_Array_*_TOP_*` only; `Field_15cae63e` never true. The integer is 0 everywhere except 2 on `GRM_Recoil_Controller_03` | Value (names: value-supported; the dump's declaration order does not match the layout) |
| `Class_104c2294` / `Class_016623ac` | `Field_9540bd8e` | ADS time step on named `WME_ADSTime_FOV_*` / `WME_ADSTime_Anim_*` packages; inline optic settings remain unresolved ([L94](../../reference-data/provenance/frosty-2026-09-26-L94-optic-accessory-and-local-sight-sway.json)) | Value; optic interpretation unresolved |
| `Class_4aac041b` / `Class_03db7a68` | `Field_9540bd8e` | Draw step (deploy / sprint) | Value |
| `Class_303a33cc` (`WME_ADSMoveSpeed_*`) | `Field_c427eabf` | ADS movement step (`M05` = −1, `P10` = 2) | Value |
| `Class_9705264b` (`WME_ReloadSpeedRegular_P10`) | `Field_348b8cd1` | Reload multiplier 1.13 | Value |
| `Class_2fea847d` / `Class_28d25398` | `Field_90fd0310` and following floats | Weapon / camera sway multipliers | Value |
| `Class_d11a23a2` / `Class_e85fff64` | `Field_fbfacac9` | Penetration / protection steps (`P05` = 1, `P15` = 3) | Value |
| `Class_5830cb87` | `Field_8359723e` | Health regeneration delay added, seconds | Value |
| `Class_0045e7fa` | `Field_d98b0371` / `Field_6f8d5f40` | Minimap / in-world spot range factors | Value |
| WB `Class_542ac52c` | `Field_5ebda408/Field_31022dc5` / `Field_5ebda408/Field_9918e670` | Minimap / in-world spot-on-fire base, m (150/54 on 61 weapons in 1.4.3.5; in 2.1.1.0 the in-world value is 75 on `HK433_WB`, `MPX_WB`, `Minimi_WB` and `M18_WB`) | Raw values checked. In-world role confirmed in game: after the 2.1.1.0 change to 75, the operator read 75 m on the weapon panel (13 October 2026; weapons checked not recorded). Minimap role inferred; native consumer unresolved ([report](../../reference-data/provenance/frosty-spot-range-bases-2026-09-23.json)) |
| `Class_c6c66955` | `Field_ffba8126` | Silenced flag | Value |
| `WME_DynamicPivot` | `Field_f235e44f`, `Field_a4f104cc` | X/Y/Z multipliers (M10 1.333333, P10 0.75, P20 0.5625) | Probable |
| `WME_*` muzzle velocity | `Field_6a5c4efd` | Velocity tier factor 0.8^n | Value |
| `WME_Firerate*` | `Field_14c4a054`, `Field_be31b12d` | Rate of fire values (P90 Heavy Recoil Spring 800 / 400) | Probable |
| `Class_20a02ed5` (`WME_ADSBoltRechamber_P25`) | Bolt-block boolean hashes | DLC Bolt override: sets `Field_68c40b57` true and the six leave-ADS flags false (Mini Scout's pattern) | Structure, Value |
| `Class_582cbe36` | `Field_14c4a054`, `Field_a1abbce8`, `Field_1c57216a`, fractions | Firing/bolt override; `-1` on every float it does not override (nine instances) | Value |
| `Class_032c7d25` (`WPM_ERG_BurstFire*`, `FullAutoReplace*`) | `Field_7313f5d3` / `Field_2a5a28ee` | Primary / alternate fire mode (`FireLogicType`) | Value |

## Weapon stats (GS and WB)

| Hash | Where | Meaning | Confidence |
|---|---|---|---|
| `Field_22810b21` | GS | Recoil amount | Value, Tested |
| `Field_865174fa` | GS | Recoil direction variation | Value |
| `Field_7b609515` / `Field_6b84de87` | GS dispersion | Unzoomed / Zoomed aim branch | Named |
| `Field_0a160c57` / `Field_447d6d51` | GS dispersion | Stationary / MovingJumpingSprinting branch | Named |
| `Field_1867639b` / `Field_c5401fc2` | ZDA hip rows | `hipStand` / `hipMove` minima | Value |
| `Field_160ef028`, `Field_b3ab862b`, `Field_1ef3a223`, `Field_553bcee0`, `Field_39b31415` | ZDA hip rows | H1–H5: jumping/sprinting, crouch stationary, crouch moving, prone stationary, prone moving | Probable |
| `Field_6c73f45b`, `Field_624b1a88` | `ZDA_Moving_Weapons` | Moving ADS minimum (standing or crouching) | Probable |
| `Field_bd300f62` | `ZDA_Moving_Weapons` | Jumping/sprinting ADS minimum (ZDA column 4; L4079: matches GS `MinMaxDispersion` Zoomed Standing.JumpingSprinting slot 11 by position, jump and sprint share the label) | Probable |
| `Field_440ed7fa` | WB | Shot interval of the default fire mode in whole 1/60 s frames (`ceil(3600 / rate)`), 24 frames on manual-action weapons; 66 of 67 site weapons (L4094). **Not** the rate of fire; consumer unknown | Value |
| `Field_52a8ad43` | WB | Constant 0.067 (four frames) on every weapon | Value |
| `Field_5b6caeda/Struct_038e6367` | GS | Idle-duration block: `Field_6138f58f` = `StationaryIndex`, `Field_54a69c98` = `MovingIndex`; pointers `Field_fdc3ebd3` and `Field_d9d776d4` target `IDA_Weapons` | Names resolved by current raw GRX child/hash arrays in 62 anchors; native indexing and runtime use unresolved ([review](../../reference-data/provenance/frosty-audit-registry-bindings-2026-09-23.json)) |
| `Class_35259f6b/Field_58d70acb/Struct_29ea5d2b/Field_808dd66c` | WB | Primary projectile selection | Structure |
| `Class_35259f6b/Field_58d70acb/Field_ca2ec42a` | WB shot block | Rounds per burst (`NumberOfBulletsPerBurst` in SDK `ShotConfigData`); matches site `burstRounds` on all nine burst weapons | Value, Probable name |
| `Field_f8822efa/Field_16e6fa59` | WB fire logic | Primary fire mode, SDK `FireLogicType` order: 0 single, 1 single with bolt action (bolt and pump), 2 automatic, 3 burst | Value |
| `Field_f8822efa/Field_9b956c3d` | WB fire logic | Alternate fire modes, same enum (`[3,0]` = burst, single) | Value |
| `Field_f8822efa/Field_eebe0fd8` booleans `Field_68c40b57` … `Field_7e9e4ae5` | WB bolt action | Ten bolt-behavior flags. Six (`Field_168e57d5`, `Field_65310f94`, `Field_c2b88435`, `Field_85df0c4a`, `Field_a60870ff`, `Field_3ff462cc`) are true on the five leave-ADS snipers and false on Mini Scout and pumps; SDK candidates include `UnZoomOnBoltAction` and `ReturnToZoomAfterBoltAction` | Value; individual names unassigned |
| `Struct_739f3ac5.Field_32a99b9c` | WB | Muzzle velocity (`Shot.InitialSpeed.z`) | Value |
| `Field_d9d33d20` / `Field_30c37c24` | Projectile | Gravity (−9.81) / drag (0.0035) | Named, Value |
| `Class_6aa794ef.Field_c52d90b8` | Material grid relation | Collateral multiplier array (raw offset 24) | Value |

GS names from `GRX_Weapons` (recoil, dispersion, reload, projectile and camera recoil
fields) are in the [GRX appendix](#grx-registry-names).

## Damage curves (`PD_*`)

| Hash | Meaning | Confidence |
|---|---|---|
| `Field_edfc6df6` of `Struct_c45202f2` | Curve as a point list | Structure |
| `Field_5279388d` | Same curve as a flat interleaved array. **It can disagree with the point list** (1.4.2.5 Interdictor: 170 against 175) | Value |
| `Field_3901db14` / `Field_42fc0f5e` | Distance / damage inside a curve point | Value |
| `Field_2ad7e688` | Health damage curve (site source) | Named (registry `TweakableDamageCurve`) |
| `Field_6008eb31` | Second health damage curve | Value |
| `Field_0bdc38c4`, `Field_7e05a1ae` | Armor damage curves | Named (`TweakableArmorDamageCurve`) |

Hit-zone multipliers are in the level material grids, not in weapon assets. See
[Weapons](WEAPONS.md).

## Camera recoil (`GCR_*`)

| Hash | Meaning | Confidence |
|---|---|---|
| `Field_bbbfe9cc` (with `Field_bbffe8bc` = True) | One value per magnification, strictly monotonic (−0.5 at 1.00× to 0.762266 at 10.00×). Higher probably means less camera shake | Value, Tested (SU-230 fix) |
| `Field_7f1bb9d4` / `Field_9532eb28` | Paired fields (`IdleCameraRecoilWhenZoomedAmount` / `CameraRecoilWhenZoomedAmount`); both hold the same value in one member | Named |

The full ladder is in [Weapons](WEAPONS.md#camera-recoil-ladder).

## Optics, aim and zoom

| Hash | Where | Meaning | Confidence |
|---|---|---|---|
| `Field_7768ebf2` | Optic part `Class_3a930efc`; WB `Class_76a3b0eb` | Weapon render FOV in degrees; 55 is the default | Value, Tested |
| `Class_76a3b0eb` | WB | Render object; the one that links `DefaultHipFireRenderFovScale` holds hip fire (59) | Structure |
| `Field_6eb133f8` | `Class_76a3b0eb` | Per-zoom view block: 222 occurrences in weapon XML, 90 `(0,0,0)` and 64 `(0,0,-99.8)`, so −99.8 is a common standard value | Unknown |
| `Class_542ac52c.Field_4f917af5` | WB | Weapon default aim; all weapons `Aim_1x50` | Structure |
| `Class_fe7cd16a.Field_4f917af5` | Part | Aim override (optics); iron sights have none | Structure |
| `Class_8cdc5b63` | WB | Inline part sub-object that holds a render object (iron sights; built-in optics on the G36) | Structure |
| `Class_86ce0d70.Field_65ad1346` | Zoom level | Camera FOV: 2·atan(tan 27.5° × factor / zoom) | Value |
| `Class_86ce0d70.Field_3edbd391` | Zoom level | 1/zoom | Value |
| `Class_86ce0d70.Field_28ae4fd6` | Zoom level | PiP main-camera factor (1.0 at 1×, 1.5 at 10×) | Value |
| `Class_86ce0d70.Field_c9eb5f30` | Zoom level | FOV zoom curve reference | Structure |
| `Class_86ce0d70.Field_58cc4905` | Zoom level | Zoom sensitivity option reference | Structure |
| `Field_149939ab`, `Field_e9129d03` | Some `_Riser` optic parts | Multiplier pair (1.25 or 1.3); not the render FOV | Unknown |
| `Field_0d48404d` | `Aim_*_PiP` (1.4.3.0) | Reference to `OptionEnablePiPZoom` | Structure |
| `Class_76a3b0eb` referenced by `Class_8cdc5b63` | WB | ADS (iron-sight) render record. Its `Field_7768ebf2` is the iron render FOV. This reproduces every value in the 2026-09-16 FOV file and fills Mk 24 30, M123K 29, NSW4 55, RSPR 43, ELR-40 28, Z84M 29 (2.1.2.0) | Structure, Tested |
| `Class_8f378838` | `MD_<W>` | Gamestate-keyed transform: `Field_b7b33071` imports the position gamestate, `Field_53b7932a` the rotation gamestate, `Field_8cf424e7` the 4×3 transform (translation `.Field_bc4b07b4` = {x `Field_3901db14`, y `Field_42fc0f5e`, z `Field_32a99b9c`}, metres) | Structure |
| `Class_0653128c.Field_eb9379b0` | `MD_<W>` part record | Array of `Class_8f378838` transforms for the part | Structure |
| MD.Sight.Main (gamestate `4c59b0bd-e1c1-ac8d-4c59-b0bde1c1ac8d`) | `Class_8f378838` on a part record | ADS eye point. **Iron sights:** weapon space. Eye z reproduces 46 of 46 in-game screenshots within 5% (median 0.8%, worst 4.2%) at the iron render FOV; y is not needed: the ADS camera looks along the sight line (rear opening to front post tip), so the eye height that registers the whole picture is the sight line's height at the MD z, with a small pitch (front tip at screen centre). MD y equals it within 2 mm on 46 of 64 long guns; on 18 it is off by −33.6 mm (VSSM, pitch +4.5°) to +17.0 mm (PP-19), pitch −1.9° to +2.9°; on three pistols it is 53–59 mm low (M45A1, P18, GGH-22). These offsets are the weapon pose: the meshes are stored at the shared skeleton's bind positions and the pose resource moves each bone (row below; VSSM barrel −21.5 mm). Use MD z, not MD y, with the mesh sight line; per-weapon table in the provenance file (`eyeHeight`). Re-checked on 7 Dec 2026 by drawing all 72 iron sights both ways against screenshots: MD y is the front post tip height (within 0.5 mm on 66 of 70, the same y as `MD.FrontSight.Main`), so it equals the eye height only where the rear opening is level with the tip (49 of 70 within 1.5 mm); where the rear opening sits higher (19 sights, AK-205 +5.9 mm to M240L +12.2 mm) the sight-line eye fits and the MD height does not. The one sight that needed the MD height, the SGX, had a wrongly detected rear opening (the gap between its wing plates), not a different camera rule; notes in `builds/2.1.2.5/reports/iron-redraw-2026-12-07/README.txt`. **Optics:** the optic's own frame, one value per optic part on every weapon. Eye-to-lens = lens-mesh z − (MD z + 8.483 mm): the optic meshes are stored at the bind position of `Wep_Scope_ATT` (0, 104.632, 8.483 mm) and MD.Sight.Main is measured from that bone (7 Dec 2026: housing size on 28 optics within 0.6% on average with the 8.483, 4.2% without). The first check of this rule, without the 8.483, was within 4.5% on two recordings (ROX on M4A1, Mini Flex on M433). Evidence: `reference-data/provenance/frosty-iron-sight-eye-2026-11-17.json` | Value, Tested |
| `MD.FrontSight.Main` (and `.Secondary`) | `Class_e0dd60ca` on an iron-sight part record (`Field_eb9379b0`) | Front post tip in weapon space, metres (VSSM 0, 82.86, 585.11 mm). Same y as MD.Sight.Main on iron records; optic records hold z = 100 m | Value |
| `MD.AttachOffset.Sight` / `.SecondarySight` / `.Underbarrel` / `.Laser` / `.Flashlight` / `.Magazine` / `.Magnifier` / `.RangeFinder`; `MD.AttachPoint.Muzzle` / `.MuzzleAdapter` / `.TopMountedSight` / `.ScopeGlint` | `Class_50e48f10` (transform) or `Class_e0dd60ca` (vector) on part records | Per-part offsets added on top of the weapon's attachment bone (`Wep_Scope_ATT` and so on). 43 `MD.*` gamestates exist under `Animations/Glacier/Global/Gamestates`; none places the barrel or a moving sight part | Structure |
| `Common/Characters/_Soldier/_WeaponSkeleton` (`Class_bc177fd5`) | Skeleton | One skeleton for every weapon: 66 bones. `Field_059e9a54` names, `Field_d47aa24e` name hashes (FNV-1, offset 0x811c9dc5, multiply then xor), `Field_bc1b3e30` parent index, `Field_0b50d1d9` local bind transforms, `Field_793003f0` model bind, `Field_ba751ae2` its inverse. Bind positions are generic (`Wep_Barrel_ATT` 0, 67.5, 551 mm; `Wep_Scope_ATT` 0, 104.6, 8.5; `Wep_MagRelease` −16.5, 29, 72.4), not per weapon | Structure, Tested |
| MeshSet vertex element usage 2 (format 23) and usage 4 (format 13) | 1P weapon mesh `.res` section record (+0x44) with stream strides as u16 at +0x84; streams are stored one after another, each `stride × vertex count` | Bone indices (4 × u16, into the skeleton above; the section bone list is the identity 0–65) and weights (4 × u8). Weapon parts are rigid: one bone at weight 255 | Structure, Tested |
| Pose resource, resType `4088bf7e` (`P_WepAtt_<W>_01`, `P_1P_<W>_Stand_Idle_01`; `Class_b4a1900b.Field_aa4fa860`) | Animation data | u32 0x0C channel count N; u64 0x1C offset of u16[N] slot per channel; u32 0x24 / u64 0x28 animated values (frames × A, 4 floats); u32 0x30 / u64 0x34 constant values. Slot < A → animated, else constant [slot − A], A = N − constants. Channels: dofs of `Soldier.Fullbody.WepParts.DSL` (DofSet names are plain strings in each `.DS` file), quaternions (x, y, z, w) first, then `.t` translations in metres. Weapon channels by position: last quaternion (`Wep2_Extra4.q`) is channel 148; last `.t` is 245 of 247, or 244 of 245. A part's place on the weapon = pose(bone) × inverse bind(bone) × stored vertex, both relative to `Wep_Align`; a channel left at zero while its bind is not is unused. Reproduces the measured offsets of five barrels and three rear sights (provenance file) | Value, Tested |

## UI text

| Hash | Where | Meaning | Confidence |
|---|---|---|---|
| `Class_fbe1d3bc.Field_3d34898a` | UI metadata | Localization string id (hex) | Structure |
| `Class_593f6146` | `UIWeaponAbilityMetaData*` | Weapon record | Structure |
| `Class_593f6146.Field_55aded8d` | Weapon record | Text label (not always the internal name) | Structure |
| `Field_ebe3976f`, `Field_53078b86` | Weapon record | Package image links (`T_UI_<internal>_PKG`) | Structure |
| `Field_fd698f51` | Weapon record, AAM record | Pointer to the name id object | Structure |
| `Field_490f0dd0` | Weapon record, `AD_*` | Pointer to the description id object | Structure |
| `Field_f8c63ce7` / `Field_8c7f991f` | Weapon record | Category pointer / three role tags | Structure |
| `Class_ccf7da47` | `AAM_*` | Attachment UI record; `Field_55aded8d` label, `Field_85b318a1` AD asset | Structure |
| `Field_33a358a7` | `AD_*` | Pointer to the label id object | Structure |
| `Field_c39698a3` | `AD_*` | Moved from `0xffffffff` to a small integer in 241 of 248 assets in 1.4.3.0 | Unknown |

## Composite stat tables (`GlacierGameConfiguration/settings`)

| Hash | Meaning | Confidence |
|---|---|---|
| `Class_fe5894b1.Field_d0874615` | List of 63 per-weapon Precision tables (`Class_0fd27406`) | Structure |
| `Field_22ce7cf3` / `Field_303e9335` | Recoil amount tier sum / recoil variation tier sum (table keys) | Value |
| `Field_59491962` | Table rows (`Struct_81d94d9f`) | Structure |

Row fields are in the [Precision report](../../reference-data/provenance/frosty-precision-tables-2026-09-14.json) `fieldMap`.

## Soldier and expression assets

| Hash | Meaning | Confidence |
|---|---|---|
| `Class_25c12137/Field_a2734e52/member/Field_8cf424e7` | External pointer list; four file GUIDs stay unresolved | Structure |

## Generic structures

| Hash | Rule |
|---|---|
| `Struct_cb53a662` | Three members `Field_3901db14`, `Field_42fc0f5e`, `Field_32a99b9c`, reused everywhere. The meaning comes from the enclosing field. `Field_32a99b9c` is muzzle velocity only inside `Struct_739f3ac5` |
| `Struct_b1f8b400` | Modifier operand record; see [Modifier operands](#modifier-operands-and-effects) |
| `Struct_9bc51bd0` | Reference wrapper (`Field_6b28f68f`) |

## Fields that change without a gameplay meaning

These fields change between builds for reasons other than stats. Ignore them in diffs
(from the [game update reference](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/GAME_UPDATE_REFERENCE.md#diff-correctly)).

| Cause | Fields |
|---|---|
| String-id renumbering | `Field_8cf424e7`, `Field_fefe9de1` |
| Compiled-expression re-bake (NOT noise since L4057, 30 Oct 2026: the body was rebuilt; list and diff it, see [Tools](TOOLS.md#l4057---expression-graph-diff-per-build-30-october-2026)) | `Field_0c18a620`, `Field_aa4fa860`, `Field_c7ffe639` |
| FX reference swap | `Field_0679f638` |

## Still unnamed

`Field_0ef83ce9` (changed in 1.4.3.0), `Field_6eb133f8`, `Field_c39698a3`,
`Field_149939ab` / `Field_e9129d03`. Add a row above when one is named.

## GRX registry names

Generated from [frosty-grx-field-names-2026-09-13.json](../../reference-data/provenance/frosty-grx-field-names-2026-09-13.json).
A GS/WB/projectile block that links a `GRX_Weapons` node is compared with the node's
named leaves; a hash is named only when one field matches in every observation. This
is name evidence only. Operand meaning and runtime use need their own checks.

### Value-matched names (72)

| Hash | Name | Block types |
|---|---|---|
| `Field_46afa73c` | AutoReplenishDelay | `Struct_598cc52c` |
| `Field_19861d8c` | BlastDamage | `Class_9966532d` |
| `Field_33f3a8ab` | BlastRadius | `Class_9966532d` |
| `Field_2320e742` | BurstsPerMinute | `Struct_30331789` |
| `Field_36c2f877` | CameraRecoilAmount | `Class_539cff9b` |
| `Field_f53f8877` | CameraRecoilUseTimeSinceLastShot | `Class_539cff9b` |
| `Field_9532eb28` | CameraRecoilWhenZoomedAmount | `Class_539cff9b` |
| `Field_68be3481` | DamageFalloffEndDistance | `Class_23637dce` |
| `Field_e5b11905` | DamageFalloffStartDistance | `Class_23637dce` |
| `Field_7e2be65f` | DamagePenetrationMultiplierIndex | `Struct_29ea5d2b` |
| `Field_9ba8b76b` | DamageProtectionMultiplierIndex | `Struct_29ea5d2b` |
| `Field_94efea57` | DistributionExponent | `Struct_3ee1d169` |
| `Field_30c37c24` | Drag | `Class_23637dce` |
| `Field_bc7acc94` | EndDamage | `Class_23637dce` |
| `Field_2ca8533e` | FiringDecreaseCoefficient | `Struct_3ee1d169` |
| `Field_f37351e6` | FiringDecreaseExponent | `Struct_3ee1d169` |
| `Field_1b9eef5d` | FiringDecreaseOffset | `Struct_3ee1d169` |
| `Field_edbd0711` | HorizontalRecoilLeft | `Struct_bcfafb0d` |
| `Field_65700a5d` | HorizontalRecoilRight | `Struct_bcfafb0d` |
| `Field_7f1bb9d4` | IdleCameraRecoilWhenZoomedAmount | `Class_539cff9b` |
| `Field_38a38f94` | IdleCameraRecoilWhenZoomedAmountSwitchTime | `Class_539cff9b` |
| `Field_66d08b86` | IdleDecreaseCoefficient | `Struct_3ee1d169` |
| `Field_0b26c028` | IdleDecreaseExponent | `Struct_3ee1d169` |
| `Field_aa558d2b` | IdleDecreaseOffset | `Struct_3ee1d169` |
| `Field_af333987` | IdleTime | `Struct_3ee1d169` |
| `Field_0084b1d1` | IncreasePerShot | `Struct_3ee1d169` |
| `Field_2b6f2936` | Index | `Struct_a152fb6e` |
| `Field_0bf4f62b` | InitialSpeed | `Class_23637dce` |
| `Field_95e340fe` | InnerBlastRadius | `Class_9966532d` |
| `Field_7f22bfb4` | MagazineCapacity | `Struct_598cc52c` |
| `Field_c59cc6a8` | MaxAmmoCountInWeapon | `Struct_b50f190f` |
| `Field_60e4e484` | MaxAngle | `Struct_0efdda3f` |
| `Field_205e8a1c` | MaxVerticalRecoil | `Struct_bcfafb0d` |
| `Field_82265a82` | MinAmmoCountInWeapon | `Struct_b50f190f` |
| `Field_7baf4297` | MinAngle | `Struct_0efdda3f` |
| `Field_d94fe6ad` | MovingZoomedMinAnglesArrayIndex | `Class_539cff9b` |
| `Field_b5ee0f41` | NotFiringDecreaseCoefficient | `Struct_3ee1d169` |
| `Field_0f79aaed` | NotFiringDecreaseExponent | `Struct_3ee1d169` |
| `Field_4d3f0635` | NotFiringDecreaseOffset | `Struct_3ee1d169` |
| `Field_4614adfe` | NumberOfMagazines | `Struct_598cc52c` |
| `Field_b480c17a` | PostReloadDelay | `Struct_b50f190f` |
| `Field_3f680d24` | Priority | `Class_2fea847d`, `Class_45930daa`, `Class_8cdc5b63`, `Class_bfd4f199` |
| `Field_14c4a054` | RateOfFire | `Struct_30331789` |
| `Field_5bd8006c` | RateOfFireForBurst | `Struct_30331789` |
| `Field_be31b12d` | RateOfFireForSingleFire | `Struct_30331789` |
| `Field_22810b21` | RecoilAmount | `Struct_bcfafb0d` |
| `Field_50b8fd5b` | RecoilAmountMultiplier | `Struct_bcfafb0d` |
| `Field_22ce7cf3` | RecoilAmountMultiplierExponent | `Struct_bcfafb0d` |
| `Field_9045ba17` | RecoilDecreaseExponent | `Struct_bcfafb0d` |
| `Field_28df1cde` | RecoilDecreaseFactor | `Struct_bcfafb0d` |
| `Field_39740463` | RecoilDecreaseNorm | `Struct_bcfafb0d` |
| `Field_04490b34` | RecoilDecreaseOffset | `Struct_bcfafb0d` |
| `Field_1d04f0f6` | RecoilDecreaseTimeExponent | `Struct_bcfafb0d` |
| `Field_f888cb38` | RecoilDirection | `Struct_bcfafb0d` |
| `Field_865174fa` | RecoilDirectionVariation | `Struct_bcfafb0d` |
| `Field_7404fa33` | RecoilDirectionVariationMultiplier | `Struct_bcfafb0d` |
| `Field_02433593` | RecoilDirectionVariationMultiplierExponent | `Struct_bcfafb0d` |
| `Field_c0c7c72f` | ReloadDelay | `Struct_b50f190f` |
| `Field_1c533b56` | ReloadSpeed | `Struct_b50f190f` |
| `Field_9c1e1476` | ReloadThreshold | `Struct_b50f190f` |
| `Field_85ff24a0` | ReloadTime (not used when it differs from `Field_fc66e75e` in the empty entry; [capture](../../reference-data/provenance/frosty-empty-reload-capture-2026-09-23.json)) | `Struct_b50f190f` |
| `Field_fc66e75e` | ReloadTimeBulletsLeft (effective reload time in both `ReloadInfoArray` entries) | `Struct_b50f190f` |
| `Field_dc244b57` | Reload phase-time list (unnamed); last entry equals `Field_fc66e75e` on 56 of 57 weapons (Value) | `Struct_b50f190f` |
| `Field_3ef01f58` | ShockwaveDamage | `Class_9966532d` |
| `Field_524836d3` | ShockwaveRadius | `Class_9966532d` |
| `Field_94869d67` | StartDamage | `Class_23637dce` |
| `Field_5ef7b9a1` | TimeToLive; exact current GRX child/hash pairing verified in [L22](../../reference-data/provenance/frosty-2026-09-24-L22-projectile-lifetime.json) | `Class_23637dce` |
| `Field_fe708077` | UnzoomedMinAnglesArrayIndex | `Class_539cff9b` |
| `Field_8bd6dcdd` | UsePolarRecoil | `Struct_bcfafb0d` |
| `Field_9546447c` | VerticalRecoilIncrease | `Struct_bcfafb0d` |
| `Field_a63f14a6` | VerticalRecoilMax | `Struct_bcfafb0d` |
| `Field_ce4b3347` | VerticalRecoilMin | `Struct_bcfafb0d` |
| `Field_32a99b9c` | z | `Struct_739f3ac5` |

### Container names (24)

| Hash | Name | Observations |
|---|---|---|
| `Field_e7f4ce7c` | AltAnimationZoomSettingsIndex | 65 |
| `Field_4cc9e2ed` | Ammo | 65 |
| `Field_ae4adc54` | AnimationZoomSettingsIndex | 65 |
| `Field_956304be` | Crouching | 128 |
| `Field_0a5922e0` | DispersionBehavior | 64 |
| `Field_f8822efa` | FireLogic | 65 |
| `Field_5b6caeda` | IdleDecreaseTargetDuration | 64 |
| `Field_0bf4f62b` | InitialSpeed | 65 |
| `Field_a059dd20` | JumpingSprinting | 128 |
| `Field_3ed1c995` | MinMaxDispersion | 64 |
| `Field_e2ae7c09` | Moving | 384 |
| `Field_447d6d51` | MovingJumpingSprinting | 128 |
| `Field_43a8d9ab` | OverHeat | 1 |
| `Field_97ff0ca4` | Prone | 128 |
| `Field_c5d1c8fe` | Recoil | 64 |
| `Field_58d70acb` | Shot | 65 |
| `Field_5198399a` | SprintSettingsIndex | 65 |
| `Field_8c7ee85a` | Standing | 128 |
| `Field_0a160c57` | Stationary | 512 |
| `Field_7b609515` | Unzoomed | 192 |
| `Field_8c46f71b` | WeaponHipMoveSpeedMultiplierIndex | 65 |
| `Field_dcb8bf9e` | WeaponZoomedMoveSpeedMultiplierIndex | 65 |
| `Field_db03e8a9` | WeaponZoomTransitionIndex | 65 |
| `Field_6b84de87` | Zoomed | 192 |

### Weak names: one distinct value (11)

| Hash | Candidate name(s) |
|---|---|
| `Field_27b15985` | BridgeDelay |
| `Field_3f680d24` | Priority |
| `Field_5a02dd65` | RecoilDuration; historical weak label strengthened in the current MP5 GS context by [L13](../../reference-data/provenance/frosty-2026-09-24-L13-burst-duration-bindings.json) |
| `Field_72a2b562` | HeatPerBullet; historical weak label strengthened by the current raw M27IAR registry pair in [L35](../../reference-data/provenance/frosty-2026-09-24-L35-lmg-heat-source-scope.json) |
| `Field_aea8977a` | DecreaseOffset |
| `Field_bf650805` | FirstShotIncreaseMultiplier |
| `Field_cee5ebfe` | StationaryZoomedMinAnglesArrayIndex |
| `Field_d14921ea` | DecreaseCoefficient |
| `Field_d9d33d20` | Gravity |
| `Field_e6120d22` | HeatDropPerSecond; current raw M27IAR registry pair verified in L35 |
| `Field_f7a76bcf` | DecreaseExponent |

31 further leaves hold constant values shared by several fields and are not named; see `ambiguousLeaves` in the evidence file.

## GS dispersion collections: distinct targets

SDK reflection reviewed on 21 September 2026 identifies two separate arrays on
`Class_539cff9b`:

| Field | Element type | SDK index / offset | Meaning and confidence |
|---|---|---|---|
| `Field_b30a73ed` | `Struct_a92e7ee4` | 18 / 1528 | Runtime target unknown; do not label moving ADS from modifier filenames |
| `Field_2ffeb6ac` | `Struct_28529b7f` | 19 / 1536 | Moving-ADS dispersion binding collection, source/value tracing |

18.5KS-K Slim Angled places the named ADS-move modifier in the first array.
Its indicator and Mobility panel do not show the presumed moving penalty.
SDK layout establishes distinct types, not the unknown array's semantic name.
The [L29 direct registry check](../../reference-data/provenance/frosty-2026-09-24-L29-dispersion-registry-scope.json)
found neither collection hash in the exact GS_185KSK root pairs or its linked
MinMaxDispersion/DispersionBehavior registry groups. A named camera scalar passed
the same raw association check. This route does not resolve the unknown target;
it does not show that the collection is unused.
See the [Mobility trace](../../reference-data/provenance/composite-mobility-source-trace-2026-09-21.json)
and [attachment follow-up](ATTACHMENTS.md#weapon-attributes-attachment-tracing-21-september-2026).

Precision table extraction for current panels must use the
[1.4.3.0 report](../../reference-data/provenance/frosty-precision-tables-1.4.3.0-2026-09-21.json).
The changed settings export takes precedence over a stale overlay; the older
report above remains historical evidence.

## Weapon zeroing block

The [zeroing extraction](../../reference-data/provenance/frosty-zeroing-parameters-2026-09-23.json)
finds the block at `Field_58d70acb/Field_7d5dc312` in the captured WB firing object.
Twelve direct GRX anchors name the block `Shot.Zeroing`; 51 anchors are null.
Nested layout warnings remain. The following scalar matches apply to the 12
named blocks, not a native consumer or a proof of units.

| Field in the block | Source association | Confidence |
|---|---|---|
| `Field_fdf17e6a/Field_6b28f68f` | Reference to the named GRX zeroing block, or null | Structure |
| `Field_0910a3f6` | MinimumCustomZeroingDistance = 100 | Named; 12 matching records |
| `Field_7a592b4e` | MaximumCustomZeroingDistance = 1000 | Named; 12 matching records |
| `Field_812f7451` | CustomZeroingDelay = 0.4 | Named; 12 matching records; units unverified |
| `Field_4e34fabb` | RangeFindingInAdsOnly = true in the named group | Value; only true boolean in that block |
| `Field_4b636fc6` | RangeFinder; false on all 69 weapon blueprints (2.1.1.0), true in the FN Elity package `WPM_RGT_RangeFinder_W10` | Named: the `GRX_Weapons` `CDX40_WB….Shot.Zeroing` node pairs its hash array with its named child rows ([19 Oct note](../working/SEASON5_ATTACHMENTS_2026-10-19.md)) |
| `Field_4449ee55` | CustomZeroing; true on `CDX40_WB` (ELR-40) only, false on the other 68, true in the FN Elity package | Named, same pairing; registry row `CDX40_WB….Zeroing.CustomZeroing` = true |
| `Field_410f6aa8` | Zero distances in metres: single 60/75/100 or 100–500. One entry = no adjustment (Mk 1 Mod 0 stuck at 75 m in game) | Value; active selection unresolved |

## Additional current raw registry names (1.4.3.0)

The [current raw association report](../../reference-data/provenance/frosty-audit-registry-bindings-2026-09-23.json) pairs named child references with stored field hashes. It checks 16,889 equal scalar pairs across 5,381 GS/WB anchors, covering 126 hashes. There are no conflicts with the 60 overlapping names in the earlier value-match report. Twelve older names lie outside this root pass; their absence here does not invalidate them.

The table adds hashes not listed elsewhere on this page. Confidence is **Named by raw registry association**, within the stated source context. It does not establish units, equations or active multiplayer values. The same hash in another context still needs review. Earlier weak labels in this page are strengthened only where this report records the exact linked context.

| Hash | Named field | Source context |
|---|---|---|
| `Field_74b1aad2` | `IdleSpringConstant` | CameraRecoil |
| `Field_abf3655a` | `IdleSpringConstantSwitchTime` | CameraRecoil |
| `Field_eff75a4b` | `IdleSpringConstantZoomed` | CameraRecoil |
| `Field_43b22d90` | `IdleSpringConstantZoomedSwitchTime` | CameraRecoil |
| `Field_c7ccd1a7` | `IdleSpringDamping` | CameraRecoil |
| `Field_2b61552e` | `IdleSpringDampingSwitchTime` | CameraRecoil |
| `Field_bbd799e1` | `IdleSpringDampingZoomed` | CameraRecoil |
| `Field_131218dc` | `IdleSpringDampingZoomedSwitchTime` | CameraRecoil |
| `Field_f260924b` | `IdleSpringExponent` | CameraRecoil |
| `Field_c2d55f05` | `IdleSpringExponentSwitchTime` | CameraRecoil |
| `Field_99f2d08c` | `IdleSpringExponentZoomed` | CameraRecoil |
| `Field_def6553a` | `IdleSpringExponentZoomedSwitchTime` | CameraRecoil |
| `Field_01e71818` | `SpringConstant` | CameraRecoil |
| `Field_cea8c368` | `SpringConstantZoomed` | CameraRecoil |
| `Field_bfc65eb8` | `SpringDamping` | CameraRecoil |
| `Field_3d7a9f12` | `SpringDampingZoomed` | CameraRecoil |
| `Field_67cfff28` | `SpringExponent` | CameraRecoil |
| `Field_469a2fb5` | `SpringExponentZoomed` | CameraRecoil |
| `Field_560bbb82` | `SpringMinThresholdAngle` | CameraRecoil |
| `Field_57f8e02b` | `UseTimeSinceLastShot` | CameraRecoil |
| `Field_2859e2fd` | `FirstShotMultiplierVerticalRecoil` | Recoil |
| `Field_834a710f` | `HorizontalRecoilDecreaseMultiplier` | Recoil |
| `Field_1e41c505` | `RecoilFadeOutEnd` | Recoil |
| `Field_27f30454` | `RecoilFadeOutFactor` | Recoil |
| `Field_89e9f16e` | `RecoilFadeOutStart` | Recoil |
| `Field_ddac0349` | `RecoilPatternMultiplierPitch` | Recoil |
| `Field_b468bc2c` | `RecoilPatternMultiplierYaw` | Recoil |
| `Field_0fc53def` | `RecoilPatternSeed` | Recoil |
| `Field_9b46e71d` | `ShootingRecoilDecreaseScale` | Recoil |
| `Field_54ba3947` | `VerticalRecoilDecreaseMultiplier` | Recoil |
| `Field_8dcef541` | `SpawnDelay` | WB.Shot |
| `Field_caf2ace0` | `BoltActionDelay` | WB.FireLogic.BoltAction |
| `Field_1c57216a` | `BoltActionSpeed` | WB.FireLogic.BoltAction |
| `Field_a1abbce8` | `BoltActionTime` | WB.FireLogic.BoltAction |
| `Field_2084d4bf` | `BoltActionTimeCompletedFraction` | WB.FireLogic.BoltAction |
| `Field_21f2d4ee` | `BoltActionTimeCompletedFractionZoom` | WB.FireLogic.BoltAction |
| `Field_19b2eed9` | `SuppressionBoltActionDelay` | WB.FireLogic.BoltAction |
| `Field_6e081af4` | `ReloadType` | WB.FireLogic.ReloadInfoArray[0], WB.FireLogic.ReloadInfoArray[1] |
| `Field_7909bca5` | `AutoReplenishMagazine` | WB.Ammo |
| `Field_db4fa3c2` | `AutoReplenishRounds` | WB.Ammo |
| `Field_80a58418` | `InitialAmmo` | WB.Ammo |
| `Field_661b879d` | `InitialSpeedVariation` | WB.Shot |
| `Field_ed10e827` | `Duration` | StanceChangePenalties.CrouchToProne, StanceChangePenalties.CrouchToStand, StanceChangePenalties.ProneToCrouch, StanceChangePenalties.ProneToStand, StanceChangePenalties.StandToCrouch, StanceChangePenalties.StandToProne |
| `Field_7ce404e6` | `MinAngleOffset` | StanceChangePenalties.CrouchToProne, StanceChangePenalties.CrouchToStand, StanceChangePenalties.ProneToCrouch, StanceChangePenalties.ProneToStand, StanceChangePenalties.StandToCrouch, StanceChangePenalties.StandToProne |
| `Field_3b078489` | `OverHeatDropDelay` | WB.OverHeat |
| `Field_3ad34fcc` | `OverHeatPenaltyTime` | WB.OverHeat |
| `Field_37a30bd2` | `OverHeatThreshold` | WB.OverHeat |

<!-- native-semantics:L1000:start -->
## Field and type hash reader control (L1000)

Three direct current GRX field name/hash pairs pass 15 fresh raw reads: RecoilDuration `5a02dd65`, InitialSpeed `0bf4f62b`, and TimeToLive `5ef7b9a1`. None of 24 finite source-derived algorithm/representation hypotheses reproduces all three pairs. The source-pair control passes; the algorithm candidates fail qualification. This bounded result does not establish a universal negative. No field or class names were changed in the atlases. An inverse-seed method is tested separately in L1005.

Evidence: [receipt](../../reference-data/provenance/frosty-2026-10-01-L1000-name-hash-qualification.json). Known-answer source controls and parent raw re-reads pass. Native semantics remain separate from serialized facts.
<!-- native-semantics:L1000:end -->

<!-- native-semantics:L1001:start -->
## Exact descriptor enum reader (L1001)

The current descriptor enum reader checks declaring local keys, descriptor indices, field flags and enum references before exposing member hashes and numeric values. Current Single 0, Automatic 2 and Burst 3 controls pass exact typed raw reads. The installed self-check and application qualify 244 weapon, 638 soldier and 438 vehicle enum field identities, with zero identity rejections. The 1,320 identities retain existing FireLogic labels only; no new zeroing, stance/state or spotting meaning is established. Hash-only members remain unnamed. Atlas overlays record zero limit-to-meaning changes. This reader reports descriptor membership, not native enum use.

Evidence: [receipt](../../reference-data/provenance/frosty-2026-10-01-L1001-descriptor-enum-reader.json). Parent review, independent raw samples and receipt validation pass.
<!-- native-semantics:L1001:end -->

<!-- native-semantics:L1005:start -->
## Inverse-seed hash method (L1005)

After the first hash and resource batches produced limits, the method changed to algebraic inverse-seed checks. Synthetic recovery from two distinct strings passes for each scoped recurrence/representation. A fresh current RecoilDuration name/hash read also passes. All 36 finite recurrence, encoding and case variants yield no shared initial seed across the three confirmed shipped field pairs. The Frosty source function named Fnv1 uses multiply-33/XOR; its labels do not establish conventional FNV. No candidate reaches a held-out field pair or a type-name control. This finite result leaves the field/type name algorithm unresolved and changes no atlas names.

Evidence: [receipt](../../reference-data/provenance/frosty-2026-10-01-L1005-inverse-seed-hash-control.json). Parent review, independent raw samples and receipt validation pass.
<!-- native-semantics:L1005:end -->

<!-- native-semantics:L1006:start -->
## Authored local-state enum boundary (L1006)

Current named local objects use `Class_3038efcc.Field_b6657270` as exact enum descriptor 852, hash `3a012691`. InLobby stores 0 and Active stores 1 in OverlayPicker. Other exact current owners contain multiple distinct authored names with the same value: mode settings have ten names at 0, mutators have four at 0, and the NVG filter has RawAlign and NVG at 1. Independently controlled type and raw reads pass. The proposed unique state-ordinal control fails: that route is wrong. No semantic absence claim follows from it. Keep the enum role unnamed; these values are not qualified global stance/state IDs or compiled state transitions. No reader or atlas semantic promotion is made.

Evidence: [receipt](../../reference-data/provenance/frosty-2026-10-01-L1006-authored-state-enum-control.json). Parent review and receipt validation pass.
<!-- native-semantics:L1006:end -->

<!-- native-semantics:L1008:start -->
### UI choice/value enum boundary (L1008)

The final enum method tests exact retained UI choice/value bindings. Current widget-to-zeroing DBD pointers, exported GUIDs and local keys pass the source identity control. The selected enum 536 UI array is empty, and its retained UI text list has zero records. Five selected spotting reset entries store exact INT32 values 0, 0 and 31; they are not established named enum choices. No complete named UI choice/value mapping exists in the inspected selected artifacts. This scoped limit does not establish absence elsewhere. Missing contracts and exact reopen conditions are in the two result rows. No zeroing or spotting enum meaning is promoted. See the [receipt](../../reference-data/provenance/frosty-2026-10-01-L1008-ui-enum-binding-control.json).
<!-- native-semantics:L1008:end -->

## L4002 - Dead end: registry rows give no further weapon field names (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4002-registry-names-add-no-weapon-field-names.json). Value matching of registry defaults against decoded leaves (L4000 method) names 102 fields of the weapon, firing-data and bullet files; 101 are already in this page. The remaining match, `Field_0fb2d151` as `AutoReplenishMagazine`, has two distinct values and is a weak candidate.

- `Field_440ed7fa` is in the FireLogic block (`Class_35259f6b/Field_f8822efa`) beside `RateOfFire` and the reload array. No registry row carries its values.
- None of the 15 hashes in OPEN_QUESTIONS.md is named.
- Audit of earlier negative closures: 399 `Field_` hashes cited by 116 exhausted, rejected, parked or limit-worded weapon, attachment and soldier leads (112 receipts read); 28 have a registry name and all of those were already recorded. No closure is reopened.

4 raw-offset checks matched.

## L4117 - Naming from the engine type dump: tested and closed (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4117-engine-type-dump-naming-test.json). Tested on 2.1.2.5 (run folder `2026-11-29-reopen-sweep/L4117`). **Negative on both routes.**

- **No order rule.** `Bf6-Strings.txt` lists each engine type with its member names but no field types, sizes or offsets. Its member order matches no descriptor order: the best of 24 order pairings scores 25 of 117 positions, chance level. L4116 found the same on 12 structs (2 match).
- **No hash.** About 40 hash functions and 45 parametrised variants reproduce 0 of 262 known field-hash pairs (a positive control passed). The hash is a function of the name alone, is not integer-affine or CRC-like, and has no constant relation to the dump's own name hash.
- **The dump is old:** only 154 of 259 known field names appear in it.
- **What works:** match a class to an engine type by its already-known field names, then eliminate names bound to other hashes. That gives 30 unique names (many generic), listed in `l4117-proposed-names.json`. The useful ones, all hypotheses:

| Field | Class | Proposed name | Confidence |
|---|---|---|---|
| `Field_18f6a79f` | `Class_8e53cf47` (FiringDispersionData) | DecreasePerSecond | medium-high |
| `Field_7cb2a25f` | same | EnableUniformDispersion | medium-high |
| `Field_38941f45`, `Field_987d381c` | same | NumInnerCirclesForUniformDispersion and NumSubdividesForUniformDispersion, order unresolved | medium |
| `Field_23637942` | `Class_64277aab` (RecoilData) | RecoilFollowsDispersion | high |
| `Field_440ed7fa` | FireLogicData | AutomaticDelay (alternatives PreFireDelay, PendingFireWindow) | low |
| `Field_c30df0ef` | bullet and missile data | ImpactImpulse | low to medium |

- **Do not repeat:** common 32-bit hashes of the field name in any casing or with the class as seed, and ordering by offset, list position, hash or alphabet.

## Names by field order against Battlefield 2042 (7 December 2026)

Run folder `BF6 Datamining\reports\weapon-analyzer-research\2026-12-07-field-order-test` (`result.md`, `proposals.tsv`). Tested on 2.1.2.5. No receipt; every name below is a hypothesis.

- **Method.** 10,890 BF6 classes share a class GUID with a Battlefield 2042 or Battlefield V class (`2026-12-07-older-game-names\bf6-class-guid-bridge.tsv`). The older SDKs carry field names and a declaration index. Fields are aligned by BF6 descriptor table order against that index, with known names as anchors and type as a constraint.
- **Order holds in table order, not in offset order.** Known names sort identically in 59 of 59 class pairs with two or more anchors (chance 31%), and 18 of 18 with four or more (chance 0.9%). By memory offset only 54% match. This differs from L4117, which tested the order of `Bf6-Strings.txt`, not of the older SDKs.
- **Accuracy, leave-one-out on 366 known names:** 70% correct first guess overall; 90.5% where the name exists in the 2042 class; 54% on weapon classes. Proposals marked `unique`: 200 of 206 correct, and the 6 misses are names absent from the 2042 class.
- **Limits.** 40 class pairs and 98 distinct names carry the order test. `FiringDispersionData` and `FiringFunctionData` have no 2042 partner. `GunSwayRecoilModData` and `GunSwayStanceZoomModifierData` get only short lists (8 BF6 floats against 7 older names). 3,347 fields are new in BF6.

Proposals value-checked against all 90 `GS_*` files of 2.1.2.5 (180 recoil blocks, 360 dispersion blocks). Values fit the name in each case; that is consistency, not proof of use.

| Field | Class | Proposed name | Value evidence |
|---|---|---|---|
| `Field_1afd1bf1` | `Class_bcfafb0d` (GunSwayRecoilData) | MaxHorizontalRecoil | 10 in 169 blocks beside MaxVerticalRecoil 20; 8 beside 15 on AT4, MBTLAW, RPG7v2, Stinger; 0 beside 0 on Railgun and Lancet; 5 beside 20 on Panzerfaust3 |
| `Field_a1ec29c4` | `Class_539cff9b` (GunSwayData) | DispersionAnglesBaked | array of 60 (54 on two files); each element holds MinAngle, MaxAngle and a registry link |
| `Field_fc724c05` | same | StanceChangePenaltiesBaked | array of 200; already identified as the stance-change penalties by L124 |
| `Field_cfd82dee` | `Class_3ee1d169` (GunSwayDispersionSettings) | UseDispersionAsRecoilOnly | 0 in 357 blocks; 1 on IGLA, Stinger and Panzerfaust3 |
| `Field_38b10e54`, `Field_8a5e3c5b` | GunSwaySuppressionSettingsZoomTypes | UnzoomedWithThreshold, ZoomedWithThreshold | same shape as Unzoomed and Zoomed, placed directly after them |
| `Field_1cf8a610` | same | SuppressionThresholdLevel | 0.9 on 87 files; 1.0 on Railgun, LTLMII and VSSM |
| `Field_29ce9478` | GunSwaySuppressionSettingsAbsolute | DistributionExponentOffset | 0 in 273 blocks; -0.67 in 86, all under `Field_8a5e3c5b`; 0.5 once (Grenade). Weakest of the set |

- **`IndirectFireDispersionData` (`Class_a7682317`), checked on the 6 files that carry it** (DrillGL_WB, VB_VEH_DeployableMortar, VB_VEH_SP_Drone_Payload, VB_VEH_SP_DeployableMortar_Drone_Switchblade, VB_VEH_Boat_CB90, VB_VEH_SixWheeler_HIMARS; found by the class GUID of the containing `Class_b9594bad`). `Field_18f6a79f` as DecreasePerSecond fits: it is MaxAngle / 30 on both mortars (0.043333 for 1.3, 0.008667 for 0.26). The same hash is a field of `FiringDispersionData` (`Class_8e53cf47`), where L4117 gave it the same name by a different method; it is not in the ground-truth set, so the two results are independent. The other four (`Field_068500a5` DispersionAimMove, `Field_9be845a6` DispersionAimMoveThreshold, `Field_54babdeb` DispersionFiring, `Field_ae500a37` DispersionDeployment) are neither supported nor refuted: all are floats, `068500a5` is 9999 on the mortars and `9be845a6` is 999 on DrillGL (either could be the threshold), and `54babdeb` is negative on three files (-0.155, -0.052, -0.1).
- **Not used by any model:** neither recoil cap is in the site's recoil model.

## Names from older Frostbite games (L4139, 23 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-23-L4139-cross-game-field-names.json). List: [`field-names.tsv`](../../reference-data/frosty/field-names.tsv), 33,674 hashes: 13,847 of the 36,647 field hashes, the rest types and enum members. Every name is a hypothesis about what the field is called, not about what the game does with it.

- **Why it works.** A type keeps its GUID between Frostbite games, a name hash depends only on the name, and fields keep their table order. Twelve older SDKs are used; Veilguard, Battlefield 2042 and Dead Space add the most.
- **The `basis` column says how far to trust a name:**

| Basis | Rule | Held-out check | Names |
|---|---|---|---|
| `known` | The pairs of L4117 | | 259 |
| `aligned` | Type by GUID, enum member by value, field in a class with equal count and type order. `support` is the number of types that agree | 46 of 46 | 30,977 |
| `gap` | Equal, type-matching run between two named fields | 48 of 48 | 1,589 |
| `moved` | The same, in a class whose GUID changed | 492 of 493 | 354 |
| `unique` | A type that occurs once on both sides between two named fields. Weakest | 15 of 16 | 495 |

- **Limits.** Most recoil-model names are new in BF6 and cannot be found this way. `UpperBound` 0 means no bound was set.
- **Next source.** The game skate. (2025) stores each name beside its hash in its own EBX. Its hashes use another seed, but its types share GUIDs, so an installed copy would add names.

Names checked against raw 2.1.3.0 values:

| Field | Name | Check |
|---|---|---|
| `Field_42c8b257`, `Field_c06d0cbb`, `Field_3ff76ddb` | DefaultValue, LowerBound, UpperBound | Lower <= default <= upper in 3,097 of 3,115 registry records with an upper bound |
| `Field_c124c7d8` | NameHash | Equals the djb2-xor hash of the name beside it in 13,604 of 13,667 objects |
| `Field_5d05d9dc` | WeaponClass | Enum labels fit: 17 wcShotgun, 18 wcSmg, 20 wcSniper, 7 wc545x45mmWP on the 6P67 and AK-205 |
| `Field_668292c7` | AnimBaseSet | Typed WeaponAnimBaseSetEnum |
| `Field_c7584f55.Field_48288193` | MaterialPair.Packed | Holds the packed bullet material already read there |
| `Field_731e0047` | Bone | Imports bone-definition assets (`WeaponGameplayBones`, `BD_*`) |
| `Field_f7791e41`, `Field_c78408a3`, `Field_f5dfcfc5` | LinkConnections, PropertyConnections, EventConnections | Arrays of exactly those connection types |
| `Field_059e9a54`, `Field_d47aa24e`, `Field_bc1b3e30`, `Field_0b50d1d9`, `Field_793003f0` | BoneNames, BoneNameHashes, Hierarchy, LocalPose, ModelPose | Fit the skeleton roles read earlier |
| `Field_b7b33071`, `Field_53b7932a` | GameStateVec, GameStateQuat | Position and rotation gamestates |
| `Field_0bd67ec6`, `Field_66a77748` | PropertyOverrides, FieldFlagOverride0 | The name list and mask of L4134 |
| `Field_d3605883`, `Field_890a772b`, `Field_85b318a1`, `Field_808dd66c` | DamageModifierCurve, SvgIcon, AttachmentData, ProjectileData | Import angle-damage curves, SVG images, `AD_*` files and projectile files |
| `Field_65ad1346`, `Field_edfc6df6`, `Field_043d7a08`, `Field_fd698f51`, `Field_490f0dd0` | FieldOfView, Points, FallbackValue, NameSid, DescriptionSid | Match the meanings read earlier |

Names that fit but were not tested by value: `Field_33d6811e` RemoveOnDamage, `Field_85c11a9b` ActivationTime, `Field_f41246df` RayLength, `Field_1636b8bd` ItemIds, `Field_55aded8d` TelemetryId, `Field_32cf19f5` DefaultUnlocked, `Field_825a1c00` and `Field_33ebe359` Client and ServerRuntimeComponentCount, `Field_c30df0ef` ImpactImpulse, `Field_242ccf78` ScaleMultiplier, `Field_d160f72c` ModifierValidBelowSpeed, `Field_79600a6a` Magnitude.

## Shader parameter names read from the game files (8 December 2026)

The shader-parameter seed of 7 December (`6875ca4d`; run folder `2026-12-07-shader-param-candidates`, `kh.py`) names a key from any candidate path. The seven names the scope collection `SPC_Scope` lists, with their 32-bit name hashes (id<<16 | hash>>48):

| Name (`Common/Shaders/SharedParameters/Scope/`) | Name hash | Note |
|---|---|---|
| `SP_ReticleColorHighlightColorblind` | `aecac042` | vec3; the custom reticle colour the scope shader manager sets ([L4130](../../reference-data/provenance/frosty-2026-12-08-L4130-update-follow-ups.json)) |
| `SP_ExternalMagnifier` | `d7114db6` | float; the second key that graph sets |
| `SP_ScopeLensActive` | `1a5ba08d` | |
| `SP_LensCarousel` | `4f0e39fb` | |
| `SP_HandOverToUnlit` | `0d137ba3` | |
| `SP_ScopeLens_PixelResolution` | `0c4e9bb8` | |

Method note: test candidate names against every key the files hold, not only the keys of one shader dump set. The 7 December search tested 321 keys from M4A1 dumps; the reticle colour key is not among them.
