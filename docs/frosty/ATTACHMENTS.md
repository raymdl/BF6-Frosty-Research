# Attachment and optic data in Frosty

[Frosty docs](README.md) · [Field map](FIELD_MAP.md) · [Data graph](DATA_GRAPH.md) · [Attachment bugs](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_BUGS.md) · [Open questions](OPEN_QUESTIONS.md)

What the game data says about attachments and optics, and which site values are
generated from it. The site model is in the [attachment model](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_MODEL.md);
game data errors are in [attachment bugs](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_BUGS.md). The link path from a
site choice to its modifiers is in the [data graph](DATA_GRAPH.md).

<!-- gunfight-ranked-equipment:start -->
## Attachment weight and functional package source boundary

[L743-L744](../../reference-data/provenance/frosty-2026-10-01-gunfight-ranked-equipment-qualification.json) checks attachment-weight candidates, base UI package imports, SVDM/P90 package bodies and the exact Season 2 metadata owner. No semantic weight field or receiver qualified. Point costs and animation pose weights are separate concepts.

Season 2 text resolves `7BFF8D02` to Professional's Headtaker and `B2FEF564` to Side Effects. Four pointer/StringId reads and two independent parent StringId re-reads passed against the current strings table. The package metadata and token bodies inspected do not establish fitted choices. Their resolved image references and similarly named token objects are not a functional identity chain. EA's remaining 50/45 points are validation predictions until the exact choice/budget consumer is joined. No weight, handling or package value change is proposed.

SVDM file/exported GUIDs are `05ca9d8b-e332-4c53-9088-6673203a37ac` / `fe832261-9f01-415b-a7dc-f530a519af9a`. 
<!-- gunfight-ranked-equipment:end -->

## Supplemental source owner atlas (1.4.3.5, L792)

[L792](../../reference-data/provenance/frosty-2026-10-01-L792-supplemental-owner-field-atlas.json) adds 256 current owner files, 30,392 typed occurrences, 2,558 descriptor/path families and 1,019 outward imports in 14 bounded batches. The M433 same-owner control passed before conclusions. Parent native review and sampled raw re-reads passed. Reconciliation covers 50,482 original graph edges and 20,620 exact target identities.

Current captures close every qualified missing body in this pass, including pistol optic records, Blacklight selectors and affectors, PiP, breath/zeroing UI and reticle draw/property bodies. Exact current file and exported-object GUIDs retain their source pointer proofs. Historical wrapper bytes remain qualification context. Broad registry reachability does not select a weapon effect.

Global configuration, presentation/resource and native-consumer limits remain explicit. They do not establish no effect. Fifty-one compact rows in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain investigated routes, fields, attempts and reopen conditions. Newly typed scalar roles remain frontier work; zero capture gaps does not mean all field roles are known.

## Selection wrapper field atlas (1.4.3.5, L791)

[L791](../../reference-data/provenance/frosty-2026-10-01-L791-selection-wrapper-field-atlas.json) accounts for 9,679 candidate wrappers: 7,728 current owners decoded and 1,951 current raw gaps. The exact AK-205 branch/action/exported selector and same-owner internal-token control passed first. Current extraction contains 39,545 typed records, 7,793 local objects and seven descriptor-qualified field families. All current inventory hashes match. The worker verified 420 outward object joins and 3,508 pointer operands; parent review and sampled raw re-reads passed.

All 1,951 gap routes exist in the current catalog with the expected file GUIDs. Historical captures pin 63 to Head 4892017 and 1,888 to Head 4892087; their bytes are qualification context and are not current values. The gap evidence retains 2,823 exact imports from 66 current parents. Typed progression/action references, broad registry reachability and native selected effects remain separate. Wrapper names and configuration references do not establish gameplay effects. L792 reconciles the relevant selected targets before capture and supplemental coverage.

## Attachment modifier field atlas (1.4.3.5, L790)

[L790](../../reference-data/provenance/frosty-2026-10-01-L790-attachment-modifier-field-atlas.json) covers 128 initial packages and 102 exact linked supplemental owners, with 2,157 families qualified by both declaring descriptor and concrete owner. The M39 EMR iron-sight selector/exported sway-input control passed first: 0.6666666865348816 matches the current site factor and consumer. The recovered registered Blacklight capture adds 561 typed fields. The worker completed 3,978 independent raw checks; parent review and sampled raw re-reads passed.

One relative weapon-sway context has an exact site input/consumer join. Other effect contexts retain their own inference limits or unexplained roles. The 1,968 graph edges include 15 occurrences to nine exact missing current target files, checked against current report captures. A broad configuration import does not imply every contained rule affects a selected weapon. Arrays and field hashes retain their declaring type; no percentage, unit or runtime modifier order follows from numeric resemblance.

## Attachment record field atlas (1.4.3.5, L789)

[L789](../../reference-data/provenance/frosty-2026-10-01-L789-attachment-record-field-atlas.json) accounts for 5,546 attachment candidates: 5,542 decoded current owners, 18 typed field families and four raw gaps. The same-owner M433 brake point-cost and exact progression control passed first. The atlas reproduces 4,554 current point-cost proofs and 4,522 complete serialized progression/Ability/action/selector/WPM associations. The worker raw-checked 32,716 consequential operands plus four control reads; parent review and sampled re-reads passed.

Point-cost fields retain exact site consumers and per-weapon override contexts. Other fields remain known limits or unexplained identifiers, categories and alternate-record references. The four gaps are M145MGO and QMK171A attachment records for RagingHunter and TRR8, absent from the searched current capture/report folders. All 11,084 import edges retain exact identities; candidate records without a selected choice chain remain separate. No attachment effect follows from a route name, category number or missing raw file.

## Ability field atlas (1.4.3.5, L788)

[L788](../../reference-data/provenance/frosty-2026-10-01-L788-ability-field-atlas.json) covers all 63 weapon Ability owners, 150 typed field families and 260,587 occurrences. The AK-205 magazine branch/action/exact selector control passed before extraction. All 63 offered-branch arrays target the current local branch class. The worker reproduced 182 source magazine associations, with 542 selection reads and 63 offered-list reads; parent raw re-reads and review passed.

These are source selection structures, not the site effect consumers. The atlas retains 33,883 outward import edges, six missing current targets and 23 additional owner candidates for reconciliation. The 135 exact SRU-linked underbarrel branches have explicit excluded-profile dispositions; their external profile bodies were not examined. IDs, flags and repeated array positions do not supply gameplay meanings. Missing raw targets do not support effect-absence claims.

## Ammo package field atlas (1.4.3.5, L786)

[L786](../../reference-data/provenance/frosty-2026-10-01-L786-ammo-field-atlas.json) covers 260 current source files and 55 typed families: 132 selector/token owners, 125 ammo-value owners and three effect-only packages. The exact AK-205 Ability branch/action/selector control gives source capacity 37 for the 36-round menu choice. The actual package capacity owner is `Class_e7d2410a`; the WB `Struct_598cc52c` context is separate. All hashes match, and parent raw re-reads pass.

The current exact serialized chains link 182 site choices to 113 WPM owners. Source capacity minus menu capacity is +1 for 171 choices and 0 for 11; this does not assign loaded/chambered-round behavior. The unexplained `Field_bd024e1d` has four integer values across the 125 ammo owners, from -1 to 99. Six local reload objects retain exact phase-array leaves from 0.5 to 7.984000205993652; no phase-duration formula follows. The atlas separates modeled capacity, traced fields without a site reader, known limits and never-examined fields. Additional exact outgoing owner candidates remain part of Stage 1 coverage.

## Current site value audit (30 September–1 October 2026)

The [census](../../reference-data/provenance/frosty-site-audit-attachments-census-2026-09-30.json)
contains **113 numeric field families and 7,578 numeric leaves**. A01 applies:
the site baseline combines source versions and reviewed panel evidence. Owners
follow the site's `docs/data-flow/REGISTER.md` and "Attachment source generation".
The four named generator scopes and prior field comparisons exclude 7,248 leaves;
251 leaves retain prior no-source-field contracts or observations. Magazine points
(287 leaves), nominal capacity (287) and stored reload tiers (282) have prior field
records. Source loaded/chamber capacity remains separate from nominal menu capacity.

All **79 remaining candidate leaves in 12 families** now have a disposition in
the run's `census-reconciled.json`, with one receipt per family. **No new material
value mismatch or Analyzer change proposal was established.** The original census
and its earlier usage stop are retained as history; the operator removed that stop
condition on continuation.

L540 supplied the only new source extraction: six offered AG Coating Attachment
owners on 1.4.3.5 / Head 4909002 / descriptor `4c28ad65...`. The same-owner 185KSK
Canted Iron Sights control passed first (5 points). All six owner fields
`Class_a9b2eb87.Field_6ee865a5` read **10** at raw offset **128**, u32,
bytes `0a000000`, matching the site. Worker review passed; the parent independently
re-read M2010ESR. Serialized point cost does not prove every compatibility/runtime
condition. No capture was needed.

| Family | Candidate leaves | Result |
| --- | ---: | --- |
| [SIGHTS.adsMoveSpeedTierShift](../../reference-data/provenance/frosty-site-audit-attachments-sights-adsmovespeedtiershift-2026-10-01.json) | 2 | 275 prior optic selection rows: source -1 becomes site +1; matches. |
| [MUZZLES.worldSpotMult](../../reference-data/provenance/frosty-site-audit-attachments-muzzles-worldspotmult-2026-10-01.json) | 18 | Direct source factors match; neutral packages without a comparable operand stay class (d). |
| [MUZZLES.minimapSpotMult](../../reference-data/provenance/frosty-site-audit-attachments-muzzles-minimapspotmult-2026-10-01.json) | 11 | 3D-only spotting effects retain minimap 1; other neutral packages stay class (d). |
| [MUZZLES.hipSpreadTierMod](../../reference-data/provenance/frosty-site-audit-attachments-muzzles-hipspreadtiermod-2026-10-01.json) | 1 | 53 Standard Suppressor selections match current effective values; L115 keeps reviewed bug 12. |
| [BARRELS.movingAdsSpreadTierMod](../../reference-data/provenance/frosty-site-audit-attachments-barrels-movingadsspreadtiermod-2026-10-01.json) | 8 | Eight zero defaults: no comparable owner scalar in retained selector review; class (d), no lead. |
| [BARRELS.velMult](../../reference-data/provenance/frosty-site-audit-attachments-barrels-velmult-2026-10-01.json) | 6 | Six inactive fallback values; present velTierMod=0 controls displayed velocity. |
| [BARRELS.worldSpotMult](../../reference-data/provenance/frosty-site-audit-attachments-barrels-worldspotmult-2026-10-01.json) | 2 | Both VSSM choices match source world factor 0. |
| [GRIPS.movingAdsSpreadTierMod](../../reference-data/provenance/frosty-site-audit-attachments-grips-movingadsspreadtiermod-2026-10-01.json) | 12 | Twelve defaults: no comparable bound scalar in retained review; class (d), no lead. |
| [GRIPS.adsRecoilTierMod](../../reference-data/provenance/frosty-site-audit-attachments-grips-adsrecoiltiermod-2026-10-01.json) | 8 | Eight defaults: no comparable bound scalar in retained review; class (d), no lead. |
| [GRIPS.frostyModifiers.movingAdsSpreadTierMod](../../reference-data/provenance/frosty-site-audit-attachments-grips-frostymodifiers-movingadsspreadtiermod-2026-10-01.json) | 2 | KS18K Slim Angled zero is intentional (a rejected bug finding, 21 September); L115 QD Grip Pod has no comparable scalar, class (d). |
| [ACCESSORIES.pts](../../reference-data/provenance/frosty-site-audit-attachments-accessories-pts-2026-10-01.json) | 4 | AG Coating: all six current raw costs match 10; prior paid accessory costs match 5/10; None=0 is a site contract. |
| [WEAPON_MAG.tacRldOverrideMs](../../reference-data/provenance/frosty-site-audit-attachments-weapon-mag-tacrldoverridems-2026-10-01.json) | 5 | Five integer-ms rounding cases, class (b), under L107; no proposal. |

The 79-leaf disposition is: 18 prior field matches, one new current-raw match,
five precision-only reload values, one intentional grip override, six inactive
velocity fallbacks, one None cost contract and 47 bounded no-source-route leaves.
These are leaf counts, not weapon-attachment pair counts. The five reload aliases
are PP-19/53, M60/50, M240L/75 and /100, and RPK-74M/95; retained integer-ms
rounding follows [L107](../../reference-data/provenance/frosty-2026-09-28-L107-precision-audit.json).
No precision-only proposal was added.

Earlier source evidence keeps its original Head and carries forward by equal raw
hash; 90 reused raw bodies were rehashed against current capture. Reuse is not a
new field extraction. No-route defaults do not establish source zero or native
absence. Spotting operands remain conditional on native composition; the four
existing SP suppressor minimap candidates (.10 versus .14, L47/L49) remain unresolved
and do not become a new mismatch claim. Reviewed bugs 6 and 12 and the KS18K Slim Angled zero remain in force.
No site data, simulation or UI edits, source-generator runs, underbarrel profiles
or in-game tests were included.

## 1.4.3.5 recheck (30 September 2026)

The captured AD/Attachment set (6,546 records) and weapon-modifier folder (721
records) have unchanged raw content. The 17 attachment-bug rows retain their prior
source and description status; this is not new in-game confirmation. Current
metadata roles and localization were checked separately. All 1,004 AD metadata
assets have layout ambiguity, but their raw bytes and the complete English strings
table are unchanged.

The 34 GCR assets have no paired-value/flag mismatch, disabled nonzero residue or
value outside the recovered 14-value ladder. The retained multi-package scan returns
15 candidate actions, not confirmed bugs. Re-reading 629 current raw magazine
operands supports 287 relative-to-default selections without a value disagreement
or missing default. The five checked handling fields match between KTS100 50 Rnd
and default 60 Rnd; reload and sway were not newly measured. Three unrelated
Blacklight inputs lack current/reference raw in the retained selector graph.
See the [dated receipt](../../reference-data/provenance/frosty-update-1.4.3.5-2026-09-30.json)
and its per-entry recheck and consistency artifacts. Native activation and earlier
panel observations keep their original evidence limits.

## Exhaustive source census (1.4.3.0)

The [reviewed primary-root census summary](../../reference-data/provenance/frosty-audit-branches-summary-2026-09-23.json)
(full report in the external audit reports directory, pinned by hash)
covers all 64 candidate base weapon triples: 6,112 referenced branches, 6,111 referenced
action objects and 14,015 selector references. All branch/action references resolve within
this set. Its 358 WPM selector lists support 6,007 selector-to-WB joins. The GS pass
covers 8,367 binding structures across eight structure types, supporting 5,089
selector-to-GS joins. The [parent fresh-decode check](../../reference-data/provenance/frosty-audit-branches-validation-2026-09-23.json)
independently matches every root branch/action reference, selector identity and GS
binding tuple.
Eight references whose target XML was absent were resolved through the catalog and
hash-checked raw target objects. Layout warnings remain.

The [complete action-field check](../../reference-data/provenance/frosty-audit-action-fields-2026-09-23.json)
freshly enumerates all 6,115 action objects in those raw bodies. Four are outside
the branch census: one in M27IAR and three in MP7A2. They have no internal caller
in their decoded source files; global/native use remains unresolved. All eight
action fields are retained. In addition to the main selector list, 191 imports
occur in `Field_f1f008ba`, 135 in `Field_2717f5c2` and 139 in `Field_072fe4eb`.
These fields include underbarrel and bipod references and require separate joins.
The selector-to-GS/WB totals cover `Field_7e54e22c` only.
The [linked Ability ID check](../../reference-data/provenance/frosty-audit-action-ability-ids-2026-09-23.json)
matches all 139 action IDs to the exact linked Ability's ID. This confirms the
serialized association for 135 underbarrel and four bipod actions; it does not
establish when the game executes them.

The [underbarrel secondary-selector trace](../../reference-data/provenance/frosty-audit-underbarrel-parts-2026-09-23.json)
joins all 135 underbarrel actions across 27 weapons to their parent WB parts.
Its 190 secondary-selector references yield 393 single-selector matches across
14 shared parts and three inline parts. These are structural matches, not fully
evaluated activations. The four M320 families each have base, Plus and Reload
parts; M26DB has base and Reload parts. Plus parts list the Grenadier trait as a
second selector. Reload parts list Assault Gadget Reload and contain the same
`1.1` reload operand. Native selector evaluation and timing remain unresolved.

The shared M320 parts reference `PrimaryFire_M320` and `GS_M320HE`; smoke, AT and
thermobaric parts also carry distinct projectile references. M26DB contains a
buckshot firing reference and a separate Dragon's Breath projectile effect with
priority `9000`. That composition needs native application proof. HK417A2, M4A1
and XM7 also have inline Generic parts with a draw-step operand of `1`.
All 40 unmatched secondary references are `U_WPM_UBL_Any` in the checked parent
WB part lists; they are not evidence of global non-use. Zero
WPM counts from the main action list alone cannot describe these paths.

The [SRU membership check](../../reference-data/provenance/frosty-audit-sru-validation-2026-09-23.json)
freshly validates all five SRU roots and their 186 distinct member targets. The four
M320 lists share 186 unique entries; M26DB has 183. The three M320-only entries are
the 1P86, QMK171A and M145MGO optic selectors. Every list repeats ANPAS35_Base at
indices 68 and 69. None of the SRU member targets overlaps the same action's
secondary selectors in the 135 checked actions. This confirms membership, not
whether the game adds, removes or resets these selectors. The repeated entry is
not a proven gameplay defect.

This is structural coverage, not native activation or multiplayer availability.
The progression-to-metadata join leaves 537 branches without a matching metadata
record and one with two matches. A [600-body raw check](../../reference-data/provenance/frosty-audit-branch-metadata-gaps-validation-2026-09-23.json)
confirms all 537 progression links and targets. None has a reference from the
scanned `Class_a9b2eb87` metadata class in the captured index. This is a metadata
join gap, not a missing raw target or proof that the attachment is unavailable.
A [follow-up grouping](../../reference-data/provenance/frosty-audit-phase1-checkpoint-2026-09-23.json)
reconciles the 537 branches into 135 known underbarrel choices, 51 default-like
selector paths, 350 further attachment action candidates and one VSSM branch.
The 51 paths include 46 `_Empty`-named records and five named optics: one Steiner
CQT and four ZT410 records. Their exact structural joins are checked; neither
names nor paths prove default selection or no-op behavior. VSSM branch 93 links to
`U_ATT_VSSM_Stock`, but has no exact identity join to the separate Folding Stock
ADS spread receipt. Availability and native activation remain unresolved.
The [Ultimax follow-up](../../reference-data/provenance/frosty-audit-ultimax-metadata-2026-09-23.json)
finds that `Short` and `ShortBarrel` share a progression entry, while the captured
Equipment lists select `ShortBarrel` by exact GUID. This resolves that source
association without proving that the other record is globally unused.

The [additional Ability census](../../reference-data/provenance/frosty-audit-additional-abilities-validation-2026-09-23.json)
checks another 142 roots: 135 UBL-labelled and seven melee-labelled records, not
bipod variants. Their branch arrays are empty, but each has an exact captured caller:
135 attachment action objects and seven equipment objects. Fresh raw decoding checks
all 142 roots and all 34 caller files, including both file and object GUIDs. These
records remain in scope. Empty branch arrays do not mean unused abilities. Their
other fields and the caller selectors still need review; source links alone do not
prove runtime activation.

## Composition rules

- A package's `WME_*` effects apply to a weapon only when that weapon's WB lists the
  package's part. M2010 ESR lists `WPM_BTM_FastBOLT02_W15`; L115, Mini Scout and
  Interdictor select that package but do not list its part.
- GS bindings are per weapon. `Vertical03_W20` has a recoil binding in `GS_BREN3` and
  none in `GS_M27IAR`.
- One action can select several packages; `scripts/frosty-multi-package-scan.py` lists
  them. Two such cases are game errors (Slim Angled, M121 A2/M45A1 ammo).
- `_W##` suffixes on `U_WPM_*` names are not costs; `Field_6ee865a5` is the only cost.
- WB animation and FOV ADS effects are parallel. When they agree they count once; a
  conflict stops generation. The GS ADS route is separate and not added.
- Magazine shifts on the site are relative to the default magazine. Regular packages
  (`U_WPM_MAG_Std_W05`) add draw +1 (site −1), so other magazines draw slower than the
  default even without a draw operand.

## Availability

- 5,542 attachment records; 11 have no branch in the ability root list. Of 5,531 linked
  branches, 5,388 have kill-switch default False and 143 True. These are exported
  defaults, not a live roster.
- A True default is good exclusion evidence (all 15 unmapped SubsonicFrangible assets
  are True). An unset switch does not prove availability.
- Source presence is not availability: SVK-8.6 Adjustable Angled and AK-205 Underslung
  Mount exist in the data but are not offered in game, and were removed.

## Unmatched branch follow-up (1.4.3.0, 23 September 2026)

The [reviewed branch evidence](../../reference-data/provenance/frosty-attachment-branches-reviewed-2026-09-23.json)
keeps source identities separate from live availability:

- M4A1 `ERG_Magwell` has a zero-cost MagazineWell category entry in the Ergonomic
  slot and selects `U_DPF_MagWell_Empty`. It is distinct from `ERG_FlaredMagwell`,
  which selects magwell-flare art and its shared modifier selector. Do not create
  a second player-facing Magwell Flare from the plain record; its purpose remains
  unresolved. Both inspected registry defaults are false.
- `AD_M4A1_ERG_Flare` directly resolves to **Mag Flare** (`ECC4BCCE`) and
  **Enables reloading while aiming down sights.** (`ECC670D6`) in the current US
  strings export. UI wording is not native effect activation proof.
  The [exact package trace](../../reference-data/provenance/frosty-mag-flare-capability-2026-09-23.json)
  links the selected FlaredMagwell package to `WME_ADSReload_P10`, which contains
  boolean settings and no established reload-speed multiplier. A future utility
  indicator could distinguish this from a numerical stat change; active behavior
  and weapon eligibility still need validation.
- BROD 3 is source `BREN3`, as established by the weapon identity mapping.
  Its treated-barrel metadata directly names **Cryo**. The associated registry
  default is true; the current live offer is unverified.
- All 15 Subsonic Frangible attachment/progression/ability branches have individual
  registry references with true defaults. File hashes and all 15 registry values
  were checked, with three branch samples independently decoded. Current menu
  offers and server overrides remain unverified; true defaults are not proof of
  active exclusion or gameplay behavior.

The current-build strings file is under `builds/1.4.3.0/xml/Common/Localization/`;
the XML overlay holds a different strings snapshot. The reviewed report records
the exact current file hash. Stale metadata XML was replaced by raw decoding for
this review; conservative descriptor-layout warnings remain.

## Generated site values

| Area | Generator | Result |
|---|---|---|
| Barrel ADS | `site-scripts/frosty-barrel-ads.py` | 233 unique weapon/barrel selections (234 records). Basic, Short, Light, Cryogenic, Extended Light, Short Light +1; Extended, Heavy, Heavy Extended and both VSSM barrels 0. M4A1 Basic 200 ms; both VSSM barrels 250 ms. |
| Grip, laser, magazine handling | `site-scripts/frosty-attachment-handling.py` | 1,487 selections, 5,489 fields. Grips and lasers store per-weapon `frostyModifiers`; magazines use their existing per-weapon fields. |
| Sniper brakes | `site-scripts/frosty-attachment-effects.py` | 16 weapon/brake pairs, +6 amount tiers (`GRM_Recoil_MZL_Bolt_P10`). |
| Linear Comp and burst | `site-scripts/frosty-assumption-review.py` | 45 Linear Comp and 8 burst selections (below). |
| Slots and prerequisites | `site-scripts/frosty-attachment-compatibility.py` | See [data graph](DATA_GRAPH.md#slots-and-prerequisites). |
| Collateral, ballistics | `scripts/frosty-material-grid-read.py`, `site-scripts/frosty-ammo.py` | See [Weapons](WEAPONS.md). |
| Tooltips, optic categories | `site-scripts/frosty-attachment-tooltips.py` | See [UI text](UI_TEXT.md#current-site-mapping). |

All generators accept `--root <Frosty export root>`; most accept `--check` for a
read-only comparison. They stop when a generated field loses its source mapping or the
input hashes change. Commands: [maintenance](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/MAINTENANCE.md#regenerate-attachment-modifiers).
They also read a raw capture directly instead of `--root`: see
[raw mode](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/MAINTENANCE.md#raw-mode).

### Handling details

- **Coordinates, not effects.** M60 and PW7A2 base indices come from `GRX_Weapons`
  (M60 ADS 2 → 1, M60 ADS movement 6 → 4, PW7A2 ADS movement 10 → 8). Bases and magazine
  modifiers changed together, so results are unchanged
  ([proof](../../reference-data/provenance/frosty-handling-coordinate-proof.json)).
- **Unbound selectors.** DRS-IAR Alloy Vertical and both RPK-74M 30-round magazines
  generate from matched sibling modifiers; three extra selectors have no binding and are
  recorded, not assigned values
  ([evidence](../../reference-data/provenance/frosty-handling-unbound-selector-review.json)).
- **Green laser.** The earlier handling trace finds the hip step on normal LA-23,
  but not on the `_IR_SP` variant. The current DRS-IAR mapping retains normal
  LA23PEQ and LA-23 IR SP alternatives. Their runtime selection and the latter's
  mode exclusivity are not established; the suffix alone does not exclude it.
  The [visibility review](../../reference-data/provenance/frosty-site-laser-visible-2026-09-23.json)
  preserves both source records.
- **Shotgun tube variants.** M1014 4 Rnd / 4 Fast are `MAG_Compact1` / `Compact2`; M87A1
  5 Rnd / 5 Fast are `590A1 MAG_Compact1` / `Compact3`. Variant values (99 tube; 4 and 5
  speedloader) identify the variants; they are not reload multipliers.
- **VZ.61 "lasers".** Canted, Folding, Ribbed and Stippled Stubby and Compact Handstop
  are grips on a shared rail.
- **Belt boxes.** M240L 75 Rnd binds `GDM_Array_ADSMoveDispersion_MAG_P10` (+1: 0.32 →
  0.22°). The L110/M123K 200-round selector has no spread binding; the site uses 0
  (bug entry 7).
- **Suppressor identities.** `ImprvdSuppressor01` is CQB, `ImprvdSuppressor02` is
  Lightened.

### Magazine capacities and reload operands (23 September 2026)

The [current magazine review](../../reference-data/provenance/frosty-site-magazines-2026-09-23.json)
traces all 287 selections through their exact ability actions, selectors and WB
effect lists. It checks 569 site leaves against descriptor-derived raw values.
The site reports nominal magazine rounds: 263 selected capacities are one below
the raw configured count, DB-12 is two below, and 23 match directly. This is a
representation and loaded-state question, not an automatic correction. The
current `Mag Size` tooltip says rounds in the selected magazine; `sim/core.js`
does not use that number for cadence. A future loaded-capacity value should state
whether chambers are included and distinguish spawn, empty and tactical reloads.

Of 282 reload-tier leaves, 101 select the raw 1.13 multiplier, one selects 1.277,
and 179 are neutral with no reload-speed effect in their selected graph. M121 A2
50 Fast is the exception: its selected package replaces `ReloadInfoArray`, with
`5.6 / 1.009009 ≈ 5.550` seconds. The site's generic tier gives
`6.267 / 1.13 ≈ 5.546018` seconds. A selection-specific animation override is a
source-backed proposal; native activation is still unverified. Ordinary 60 fps
shot timing cannot reliably distinguish this roughly four-millisecond difference.

The five existing magazine animation overrides are also source-backed after
time/speed division and millisecond rounding: M240L 75/100 Rnd 7100 ms, M60
50 Rnd 4534 ms, PP19 53 Rnd 2667 ms and RPK-74M 95 Rnd 2950 ms.
The [exception review](../../reference-data/provenance/frosty-reload-exceptions-leaves-2026-09-23.json)
retains the separate PP19 bug and composed-observation evidence.

### Ammunition effect operands (23 September 2026)

The [current ammo review](../../reference-data/provenance/frosty-site-ammo-effects-2026-09-23.json)
checks 83 effect leaves against exact attachment selectors and descriptor-offset
raw fields. All 337 applicable weapon/ammo comparisons agree. These include
subsonic recoil shifts of +1, penetration shifts of -6 on M2010/SV-98/PSR and -7
on Mini Scout, and the -9 hip-spread tier shifts on the four site shotguns.
The seven shared recoil/movement tier values agree for every applicable current
selection after per-weapon overrides are accounted for.

The same review checks the six shared spotting factors and the frangible/flechette
regeneration additions. Selected source operands support the site's index sums,
reversed spread/movement ladder signs, spot factors and delay additions. Native
activation and composition order remain separate questions.

All 77 class-based collateral fallback values are inactive for current choices:
all 328 selectable weapon/ammo pairs have a per-weapon collateral override. Their
retained values are software fallback data, not verified effective mechanics.

The [subsonic velocity review](../../reference-data/provenance/frosty-site-ammo-velocity-2026-09-23.json)
sources all 26 tier inputs from selected velocity factors and checks the slug ADS
spread increment (0.05 in both source movement branches for four shotguns).
Five prior screenshot-based absolute velocity inputs discarded source precision:

| Weapon / ammo | Prior site input | Base source velocity × selected factor |
|---|---:|---:|
| M417 A2 Subsonic / Subsonic HP | 273 m/s | 560 × 0.488570005 = 273.599203 m/s |
| PW7A2 Subsonic Tungsten | 341 m/s | 576 × 0.592999995 = 341.567997 m/s |
| USG-90 Subsonic / Subsonic HP | 265 m/s | 543 × 0.488570005 = 265.293513 m/s |

Every integer equals the floor of the source-derived candidate. This can explain
the original menu transcription; it is not evidence that the menu is wrong.
The site now retains these source-derived values. Ammo/barrel composition remains
an explicit native-consumer limit.

### Recoil operands

| Attachment | ADS amount / variation steps | Hip amount / variation steps |
|---|---|---|
| Linear Comp | −1 / +3 | −1 / +3 |
| Burst Training; SL9 Burst Mode | 0 / +3 | 0 / +3 |
| GRT-BC Burst Training | +1 / +3 | +1 / +3 |

Burst attachments select a fire-mode modifier and a behavior node (mode mask 8 = enum
value 3) whose selector the GS recoil bindings use. The +1/−1 amount operands cancel on
ordinary burst attachments; GRT-BC has +2/−1.

Applied follow-ups:

- Smooth Bolt: −0.5 time-exponent addition on 17 muzzles.
- `GRM_AutoIdentifier_P00`: −0.0006 s duration addition on five weapons, after any muzzle
  duration override.
- Mini Scout Tungsten: −7 amount steps (combined −1/−6 links).
- Slim Angled: moving-ADS index −1 on PSR, SV-98, L115, Mini Scout and
  Interdictor (bug entry 1). KS18K is excluded; see the trace below.

The [current muzzle operand audit](../../reference-data/provenance/frosty-site-muzzle-operands-2026-09-23.json)
checks 172 recoil/spread/handling leaves: 151 match selected source operands and
17 are neutral or inactive software fallbacks. The audit recorded four source questions.
PP-19 Flash Comp has no GS selector binding in the captured body, and its WB package
contains a spotting effect without a recoil modifier. The site now uses neutral
ADS/hip recovery factors and no duration override for that choice. L115 Standard
Suppressor also lacks the GS hip-spread index binding; the site now uses zero tier
shift. These changes follow the recorded bug observations; the bounded graphs alone
do not prove native absence. See the attachment-bug records for those observations.

A raw byte search confirms the PP-19 result: `GS_PP19` does not contain the
`U_WPM_MZL_FlashCompensator_W15` selector GUID, while the `GS_UMP40` control does.
It is bound on 39 of the 40 Flash Comp weapons. This is the same kind of binding
omission as the L115 suppressor; see [attachment bugs](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_BUGS.md) #6, which also has the operator report.

### Current grip and barrel field review (1.4.3.0, 23 September 2026)

The [grip/sight leaf review](../../reference-data/provenance/frosty-site-grips-sights-effect-review-2026-09-23.json)
covers 167 site entries. Its current selected GDM trace contains 535 moving-ADS
bindings in `Field_2ffeb6ac`, nine distinct-target KS18K bindings in `Field_b30a73ed`,
and 151 hip bindings in `Field_b53510be`. Compare effective per-weapon overrides,
not just shared catalog values. The QD Grip Pod and sniper Slim Angled outliers
match their mapped source operands. A missing direct selector operand is retained
as a bounded source gap, not proof of zero effect. The nine `noEffect` flags are
Analyzer UI flags; they are not native boolean findings.

The [heavy-family barrel review](../../reference-data/provenance/frosty-site-barrel-ads-spread-2026-09-23.json)
checks 61 selected weapon/barrel choices. Heavy, Heavy Extended and Cryogenic
match the site's four ADS spread factors: increment `0.666667`, firing decrease
coefficient `1.837117`, firing offset `0.666667`, and not-firing offset `0.666667`.
All 488 operand checks agree across both source branches, decoded values and raw
bytes. The [barrel velocity review](../../reference-data/provenance/frosty-site-barrel-velocity-2026-09-23.json)
sources `0.8/1.25` factors; the site's `-1/+1` tiers encode those values through
`0.8^(-tier)`. This does not claim that the native source stores those tier integers.
Native activation, priority and composition remain unresolved.

### Ergonomic attachment field review

The [ERGOS receipt](../../reference-data/provenance/frosty-site-ergos-2026-09-23.json)
records 51 effect leaves with exact selected attachment routes and raw bytes.
Draw timing uses the selected WME's `Field_9540bd8e=+1`; the site's `-1` shift is
its inverse representation because the resolver subtracts the shift. Mag Catch's
`1.063` maps to `Class_9705264b/Field_348b8cd1` in `WME_ReloadSpeedSmall_P05`.
VSSM automatic RPM maps to the WB's `799.999` RateOfFire, distinct from its single
shot rate and the Folding Stock's separate single-fire modifier.
The [L68D receipt](../../reference-data/provenance/frosty-2026-09-26-L68D-vssm-full-auto-replace-naming-limit.json)
records `Field_503c0ef4=true` and `Field_1180f1ee=1`; neither hash pairs with a
child name in the scoped pinned `GRX_Weapons` scan after the `StartDamage=25` control. This does not establish the enum domain, damage meaning, or runtime activation.

Buffer's `visualRecoil=-1` only selects the site's "Decreased" badge. Do not read
it as a measured magnitude or a native `-1` operand. The selected package contains
an opaque `Field_c4814c93` with `-1/0` variants and a separate three-component
`0.75` vector at `Field_3b707594`; their consumers and relation to this badge remain
unresolved. A recording can test visible motion but cannot identify that anonymous
field by itself. Other unmapped recoil tier and duration leaves retain their exact
source routes as semantic blockers; equal numbers are not accepted as mappings.

### ADS Bolt and sniper cadence

The [ADS Bolt source receipt](../../reference-data/provenance/frosty-site-ads-bolt-cadence-2026-09-23.json)
checks the site ID `ads_bolt` (DLC Bolt), available for M2010ESR, SV98M, MRAD and
L115A3. Its exact selector binds `WPM_ERG_DLCBolt_W25`, which imports
`WME_ADSBoltRechamber_P25`. The latter stores `Field_68c40b57=true` (one byte
`01` at offset 144). The package supplies a capability flag, not a demonstrated
25% speed bonus. Mini Scout and Interdictor are not in this attachment's current
four-weapon choice set; their base behavior needs separate comparison.

The Analyzer shows a Rechamber in ADS utility and does not apply an ADS Bolt cadence branch.
The proposed output must distinguish the next accepted shot from the next shot
with ADS fully restored. Without the attachment, ADS exit, rechambering and ADS
entry may affect the latter. Their overlap and the meaning of the zoom completion
fraction are unresolved, so adding three full durations is not yet justified.
Keep Recon's separate bolt-speed modifier fixed during the attachment comparison.
See [weapon timing](WEAPONS.md#timing-fields) and
the former capture rank 6 ([removed 28 September](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026)).

## Lights

All twelve `GBM_Increase_Hip_{S1..S5,A30..A60}_RGT_P10` assets hold the same ten entries:
two hip branches (`Field_447d6d51`, `Field_0a160c57`), each with

| Target | Name | Operand |
|---|---|---|
| `Field_0084b1d1` | `IncreasePerShot` | ×0.666667 |
| `Field_2ca8533e` | `FiringDecreaseCoefficient` | ×1.837117 (= 0.666667^−1.5) |
| `Field_1b9eef5d` | `FiringDecreaseOffset` | ×0.666667 |
| `Field_4d3f0635` | `NotFiringDecreaseOffset` | ×0.666667 |
| `Field_aa558d2b` | `IdleDecreaseOffset` | ×0.666667 |

Links cover 62 weapons. The site applies these factors to 137 supported light
selections, treats a selected light as on, and does not model idle recovery. The
activation condition is now read from source: all twelve assets, and no other gun-sway
modifier, set the shared header boolean `Field_897a3f2c` ([L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json)), which by value is the
engine dump's `OnlyOnWeaponLightEnabled`. The factors apply while the light is switched
on; the native consumer is still not decoded.

### Laser visibility to other players (L4138)

Each laser's effect object (`Class_98c02a2b`, reached through its `Field_5c15b40c` to a
`Class_ce8b79f5`) names up to two beam effects: `Field_3ebc21d9`, the user's own
(`FX_Weapon_Attachment_LaserSight_<colour>_1P`), and `Field_b2ec59f7`, the one other players
see (`..._3P`). The second is empty on 5 mW Red, 50 mW Violet and the red combination device
(`WPM_RGT_LightLaser01_W20`) and filled on 5 mW Green, 50 mW Green, 50 mW Blue, 120 mW Blue
and the green combination device (`WPM_RGT_LightLaser02_W30`)
([receipt](../../reference-data/provenance/frosty-2026-12-21-L4138-laser-visibility.json), 2.1.3.0). That is the site's `laserVisible` on all eight lasers and every
weapon that offers them, and it agrees with the in-game descriptions, which state the
visibility of every laser except the red combination device. Both combination devices hold a
second effect object for the flashlight, which others do see. `Class_bc0062dc/Field_32cf19f5`
is true on every laser and says nothing about visibility.

The field meaning rests on the `_1P` / `_3P` effect names and the full match; the code that
spawns the effect is not decoded. The site reads the field with
`frosty-attachment-effects.py`.

## Sway

206 weapon-sway and 3 camera-sway objects. Shared P05/M05/P10 factors are
0.6666667/1.5/0.4444444. The site shows muzzle and magazine amount changes as a
percentage against the bare weapon (magazine strengths include −33.3% and −55.6%;
adverse muzzle factor 1.5 gives +50%). Iron-sight weapon sway (L62) is shown; camera
sway is not. `WME_DynamicPivot` uses
`Field_f235e44f`/`Field_a4f104cc` multipliers; canted iron sights set only
`Field_f235e44f` (2.5 or 3).

[L129](../../reference-data/provenance/frosty-2026-09-29-L129-absolute-sway.json)
screened the WB/GS roots of six sniper rifles and six DMRs for an absolute sway
baseline. The direct WB candidates are selector-owned `Class_2fea847d` records:
one `Field_90fd0310` operand and an iron selector were raw-checked per weapon.
The six sniper operands range from 1.008332 to 1.072083. Cached parent references
establish the candidate ownership; their pointer bytes were not independently
checked. L115 and SV-98 have two selector tokens beside one child reference, so
their ordering and activation are unresolved.

These candidates extend the sight-state context already recorded by L94 below;
they do not establish an absolute amplitude, an operation, or missing sniper
iron-sight factors. The site multiplies relative attachment factors, and the
existing L94 captures do not support applying local sight values as general ADS
multipliers. This bounded pass omitted external imports and broader target walks;
the provisional GS screen is not an absence claim. Reopen for a concrete absolute
baseline/consumer route rather than repeating these operands.

The [23 September optic discovery](../../reference-data/provenance/frosty-optic-discovery-2026-09-23.json)
captured `Affector_HoldBreath` and `PresEx_HoldBreath` from the registered hotfix
(Head 4892087). The expression's external pointer resolves to the existing
`SoldierOnlyPublicChannels.IsSniperHoldingBreath` object; the collection also
contains `InputBreathControl`. The expression references compiled resource
`08a1a89d496bbf73`. These records do not establish hold duration, sway reduction,
or standard multiplayer activation. A bounded search of 230 older soldier raw
captures found no caller of the expression. Keep breath-control modeling blocked
on an activation/consumer trace or controlled measurements.

The later [multiplayer ability review](../../reference-data/provenance/frosty-multiplayer-ability-candidates-reviewed-2026-09-23.json)
found a direct `Ability_StanceFlak/Field_a21a7b29[0]` import of that same
`Affector_HoldBreath`. Its separate StanceFlak expression imports `CurrentStance`,
`IsBenefittingFromBipod` and the left/right/up mounted channels. This supplies an
authored ability caller for the affector. It does not decode the condition, identify
an active standard MP class, or establish a breath-control/protection bonus.

## VSSM barrel ADS follow-up (1.4.3.0, 23 September 2026)

The [reviewed source trace](../../reference-data/provenance/frosty-vssm-ads-reviewed-2026-09-23.json)
confirms two separate paths. `GS_VSSM/Field_4d248d91[11]` binds
`GID_ADSTime_BRL_P10` to the regular-barrel selector
`2d77eab2-17a5-48bb-b917-3a35913e0dd4`. Both integer modifier operands are 1.
The WB package list is `Class_542ac52c/Field_0cd9f20f[72:74]`: its regular and
no-port packages contain four silenced/audio/spotting effects each, with no ADS
animation or FOV timing effect in either package.

Six raw assets passed independent hash and file-GUID checks. The GS/WB containing
layouts retain decoder warnings. The raw enum value 0 is labeled `Field_84e57075`
in XML; that label alone does not identify a native calculation.

Keep the separate GS tier visible in research. It is not evidence to add another
delay to the current 250 ms WB-derived value. A controlled regular/ASM barrel
comparison with the factory optic and a fixed magazine, or the native GS consumer,
is still needed to determine its effect on completed ADS.

The [63-weapon ADS comparison](../../reference-data/provenance/frosty-site-ads-2026-09-23.json)
also identifies an Interdictor exception. Full Angled selector `8ad0e9cd…` maps to
GS binding 1; Slim Angled has that selector and `8cf80d8c…`, mapping to bindings
1 and 2. Both bind the +1/+1 ADS operand package. The site gives one tier to each
grip. Whether the native bindings add, deduplicate or use priority is unresolved.
The ranked capture plan gives 300 versus 366.667 ms predictions for Slim Angled
with Basic barrel, Standard ammo and 5 Rnd held fixed.

## Spotting candidates

The [exact-choice audit](../../reference-data/provenance/frosty-site-spotting-2026-09-23.json)
checks 653 muzzle, 233 barrel and 328 ammo choices. Four selections bind an
SP-prefixed suppressor package carrying 0.1 at priority 9001: M39 EMR/M417 A2
CQB and DRS-IAR/M2010 ESR Lightened. The site uses 0.14 (21 m); a controlling
0.1 package would give 15 m. Do not multiply the linked packages into 0.014
without native composition evidence. A prefix alone does not exclude these
multiplayer-bound packages.

[L47](../../reference-data/provenance/frosty-2026-09-24-L47-selected-spotting-chain.json)
checks the exact M39 EMR WB import through the selector-matching SP wrapper to
its recorded WME target. Three raw-backed assertions pass. This strengthens one
existing association; Attachment/AAM identity comes from the prior mapping.
Native activation and composition remain open, so the existing rank-1 capture
and site factor stay unchanged.

[L49](../../reference-data/provenance/frosty-2026-09-24-L49-spotting-package-context.json)
also verifies the ordinary wrapper at WB index 81 with the same selector. Both
are listed; this does not prove eligibility or a winner. SP metadata priority
9001 and two opaque false flags supply no verified mode rule. Keep the existing
spotting test; neither package naming nor priority establishes composition.

VSSM's actual default selects `vssm_suppressed`, whose package imports P35
(world 0, minimap 0.06); the site gives 0/9 m. PP-19 Flash Hider and Flash Comp
both bind `WME_SpotRange_3D_P10` (world 0, minimap 1), matching site factors.
These checks resolve exact associations; activation and priority remain open.

## Optic categories and costs

- The site keeps six sight categories: Iron Sights (5), Standard Optic (10), Variable
  Low (20), Variable High (25), Thermal (25), Thermal Hybrid (35).
  `WEAPON_ATTS[id].sight` restricts categories; `sightPoints` overrides cost (iron 15 on
  six bolt-actions, including the Interdictor since 1.4.3.0).
- `optic_category` in `site-scripts/frosty-attachment-tooltips.py` classifies each Frosty
  optic by its UI label only ("Basic Sight" = iron; variable ranges listed explicitly).
  It stops on an unknown label or two costs for one category on one weapon.
- `scripts/optic-costs.test.mjs` compares the newest
  `frosty-optic-category-mapping-*.json` with `data/attachments.json` (category set,
  `sightPoints`, default costs).
- 350 site optic choices map to 1,927 Frosty sight records. Optic names:
  [UI text](UI_TEXT.md#attachment-and-optic-names-aam-records).

## Optic render FOV and zoom

Evidence: [frosty-optic-render-fov-2026-09-16.json](../../reference-data/provenance/frosty-optic-render-fov-2026-09-16.json).
Field meanings come from values and in-game screenshots.

### Optic field atlas (1.4.3.5, L784)

[L784](../../reference-data/provenance/frosty-2026-10-01-L784-optic-field-atlas.json) covers 158 initial optic candidates and 114 additional exact linked owners: 731 typed field families and 1,735 import edges. Supplemental owners include input options, aiming controllers, render/zoom curves, lens-flare settings and aim-assist settings. Zoom, PiP, world/render FOV, glint-related sources and zeroing-related fields remain separate. Numeric optical settings were inventoried beyond the initial route-prefix scope; texture/bone/registry context retains explicit descriptor dispositions.

The render-FOV controls passed before extraction: base RMR 55 degrees and RMR Riser 40, both from the same exact `Class_3a930efc` descriptor. Three zoom-definition owners also reproduce the L133 type, raw-hash and input-reference controls. The worker raw-checked 4,507 consequential operands; the parent review separately checks the controls and sampled operands. Array positions, legacy labels, equal values and asset names do not establish a field role. Optical sensitivity, magnification, render scale, relative sway and glint strength are not interchangeable. Source settings without a confirmed consumer stay known limits or unexplained frontier fields; this pass does not turn O1-O3 into numeric gameplay claims.

### Glint, zeroing and breath frontier (1.4.3.5, L795)

[L795](../../reference-data/provenance/frosty-2026-10-01-L795-optic-glint-zeroing-frontier.json) records 348 current owner and consumer dispositions. The M2010 iron-sight selector, NoScopeGlint and NoFlare control passed nine raw reads before findings. The worker checked 56,591 operands; parent review and sampled raw re-reads passed. The semantic pass covers 98 glint/zeroing families, 20 modifier-control families and exact rangefinder/breath schemas.

Exact current registry links name six fields in 12 WB zeroing blocks. Two enum fields retain their raw signed values and hashed members. Current SoldierInfoPromptZeroing pointers join the exact HUDLoadout_WeaponZeroingDBD export and its ZeroingDistance binding. They provide no selectable numeric UI array or native zeroing equation. Anti-Glare UI text supports the existing qualitative glint wording; source differences do not establish a cone angle or strength percentage.

The breath presentation expression joins an exact public channel and compiled resource RID `08a1a89d496bbf73`. Four qualified resource inventories contained no matching body. [L818](../../reference-data/provenance/frosty-2026-10-01-L818-compiled-breath-resource-frontier.json) later captured and verified the exact current body; its compiled grammar remains unresolved. No native expression grammar, breath duration or recovery stat was established. Eleven compact routes in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) record the attempted sources and reopen conditions. New exact source-owner candidates remain frontier work; no new numeric comparison is proposed.

### Optic source frontier (1.4.3.5, L794)

[L794](../../reference-data/provenance/frosty-2026-10-01-L794-optic-fov-pip-frontier.json) traces 125 current FOV/controller/zoom/input owners plus three exact PiP/reset supplements: 2,155 scalar occurrences and 99 concrete families. The RMR 55 and Riser 40 controls passed first. All 4,182 consequential raw reads passed; parent native review and sampled re-reads passed.

Sixteen current zoom bodies reproduce the existing three-field source relationship. Thirty-one current options resolve 75 localized records. Exact descriptor, SDK, prior-receipt, registry, UI and available consumer searches retain the unknown numeric roles. Selected-part and inline/shared precedence remain unresolved. No new effective numeric stat is proposed; the existing optic identity/PiP-FOV proposal is retained. Exact visual composition targets remain separate frontier work.

The batch's compact family limits are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json). Field names, array order and matching scalar values do not establish native optical meaning.

### Optic visual composition frontier (1.4.3.5, L797)

[L797](../../reference-data/provenance/frosty-2026-10-01-L797-optic-composition-frontier.json) covers 41 optical composition roots and two exact linked resource-backed owners: 11,251 typed occurrences, 383 full field families and 292 numeric families. The RMR incoming pointer, exported root/type key and same-owner enum control passed first. All 10,594 consequential reads passed; parent native review and sampled raw re-reads passed.

The exact graph contains 171 local edges and four external imports; all four reach the two included thermal owners. RMR contains the text tokens Zoom, Distortion, IsRound, Attenuation and BackgroundBlur. The descriptor, 27 SDK type records and available independent consumer/schema sources do not bind those tokens to numeric array members. Array order supplies no confirmed view or reticle statistic. The atlas retains 84 lens/glint operands with their separate role limits.

Each of the 292 numeric family routes has a compact tried/stop/reopen row in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json). Exact typed source coverage does not establish optical units or native composition. No new numeric stat is proposed.

### Optical consumer residuals (1.4.3.5, L802)

[L802](../../reference-data/provenance/frosty-2026-10-01-L802-optic-consumer-residual-frontier.json) reconciles 3,289 source candidates from the optic and linked-owner inventories, plus all 224 initially ranked identities. All 100 optical ranked identities retain exact prior dispositions. RMR and zoom controls passed first. The pass adds 309 raw reads and qualifies 24 exact imported target objects; parent review and an independent new-owner operand read passed.

The 22 CrosshairPropertyInterface entries identify case-sensitive property-name hashes through the confirmed hash algorithm. They supply structural identifiers, without a numeric reticle size, opacity or zoom meaning. Current option UI states behavior; the remaining shader, aiming-input and NoAssist fields do not establish native optical equations. The exact sight-to-canted blend owner adds [13 typed source contexts](../../reference-data/frosty/weapon-frontier/field-atlas-addendum-L802.json), including 11 scalars and 12 identities absent from the Stage 1 baseline; its float at offset 152 is zero, with role and units unresolved.

Every candidate maps to its immutable source context. This mapping records the available field evidence and limits; generic ability, handling and configuration meanings remain open. The batch has 171 compact source groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json). No missing qualified owner request or new numeric comparison stat is established. Remaining source contexts continue in later batches.

### Modifier residual fields (1.4.3.5, L804)

[L804](../../reference-data/provenance/frosty-2026-10-01-L804-modifier-residual-frontier.json) traces 42 assigned modifier identities across ten current representative bodies. The same-owner control passed six raw reads first. Fifty new operand/import-export reads, 15 local-owner pointer reads and two qualified rangefinder proof reuses retain the actual declaring descriptors and container parents. Parent review and independent samples passed. Ten direct current edges have no missing target body.

Twenty-one prior receipt matches have equal source hashes, offsets and bytes. Existing fire-mode source/model context remains prior evidence; unknown flags and enum members gain no native operation from those matches. No new comparison stat or capture target is established. Forty new compact limits in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain exact modifier context. Shared WB, optic, projectile and ammo contexts remain separate.

### Laser and light source fields (1.4.3.5, L807)

[L807](../../reference-data/provenance/frosty-2026-10-01-L807-laser-light-source-frontier.json) traces 150 identities and 158 previously unexamined contexts on ten exact laser/flashlight FX source routes. Three qualified controls and 157 new representative raw reads passed. Parent review and an independent sample passed. The pass preserves 13 prior outgoing graph contexts and repeats no L802 context.

Ten current declaring schemas retain hashed field names. Exact source/registry and independent consumer checks establish no new numeric role or player comparison stat. Serialized FX fields are source context; their values do not establish a laser or light gameplay effect. Compact source groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) record the attempted sources and reopen conditions. Roles, units and native operation remain explicit limits.

### Mixed optical owner fields (1.4.3.5, L809)

[L809](../../reference-data/provenance/frosty-2026-10-01-L809-mixed-optic-source-frontier.json) traces 150 identities in 362 remaining WB, modifier, projectile, registry and ammo source contexts. The RMR control passed first. All 420 consequential checks and 92 declared parent-container proofs passed; parent review and an independent sample passed. The batch repeats no L802 or L807 source context.

Nineteen current declaring schemas retain hashed names. Eighteen exact same-source prior contexts preserve role limits. Consumer mentions are qualified against their actual property and owner; a shared hash supplies no alias or operation. No new unit, operator or comparison stat is established. Compact groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain tried sources and reopen evidence. Mixed owner context does not establish an optical role.

### Optical container source contexts (L812)

[L812](../../reference-data/provenance/frosty-2026-10-01-L812-mixed-optic-container-frontier.json) maps 200 identities in 847 remaining mixed-owner contexts. Controls passed first. The pass adds 917 raw operand checks and 372 declared parent proofs; parent review and an independent container read passed. Exact underbarrel source memberships remain excluded from semantic processing: 135 external profile routes and 270 source memberships. No representative operand uses an excluded route.

Sixteen declaring schemas retain hashed names. Thirty-six exact prior context joins retain their limits; 21 consumer-mention files are qualified by actual property and owner. There is no new same-source registry role or numeric comparison stat. Compact source groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain tried routes and reopen evidence. Serialization, field names and native operation remain separate.

### Optical sway source contexts (L814)

[L814](../../reference-data/provenance/frosty-2026-10-01-L814-optic-sway-source-frontier.json) maps the next 111 optical/mixed identities in 491 remaining source contexts. Controls passed first. All 625 consequential raw reads and 351 declared parent proofs passed; parent review and an independent sample passed. No previously reviewed optical context is repeated.

Three exact inherited Class_2fea847d/Field_90fd0310 source contexts retain typed sway candidates. They do not establish a selected WB/WM receiver, operator, unit or native composition. The batch establishes no new numeric stat. Compact source groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain available evidence limits and reopen conditions. A typed candidate is distinct from a confirmed player comparison effect.

### Remaining linked optical and FX fields (L815)

[L815](../../reference-data/provenance/frosty-2026-10-01-L815-remaining-extra-owner-frontier.json) The pass covers 242 identities in 268 remaining linked-owner contexts. Five controls passed first. There are 287 new operand reads and 112 declared parent proofs; parent review and an independent sample passed. Exact contexts do not repeat earlier optical or FX batches.

Nineteen declaring schemas retain hashed names. Three qualified prior zoom contexts retain their limits. Consumer mentions are checked against their actual properties and owners. No new numeric role, comparison stat or missing selected consumer is established. Compact source groups retain the available evidence and reopen conditions. The compact limits are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json).

### Current compiled breath resource (L818)

[L818](../../reference-data/provenance/frosty-2026-10-01-L818-compiled-breath-resource-frontier.json) follows the exact current PresEx_HoldBreath RID `08a1a89d496bbf73` through the installed SDK lookup and raw export route. The source/channel controls passed first. The shared helper captured a known resource control and the 224-byte target on Head 4909002. Current source identity, resource status and both body hashes passed independent checks. This supersedes the earlier scoped inventory gap with a current body proof.

The target type is SerializedExpressionNodeGraph. The inspected current SDK, collector and 273 C# source files supply raw access and type identity, without a validated graph grammar or known-answer node/operator control. No typed graph fields, breath duration, recovery equation or new comparison stat were decoded. The resource owner and source edge are retained; the compact limit in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) names the parser or native-consumer evidence needed to reopen it. Installed handler metadata continues in L824.

### Installed compiled resource handlers (L824)

[L824](../../reference-data/provenance/frosty-2026-10-01-L824-compiled-resource-handler-frontier.json) inspects 19 current installed root, plugin and BF6 assemblies, covering 29,626 types with zero loader failures. Texture resource inheritance and its declared Read contract pass a positive metadata/source control; the exact current breath RID operand is independently re-read. Parent review passed. Assembly identities, references and hashes qualify the bounded inventory.

Texture is the sole Resource subclass in that inventory. The localization plugin handler registration names UITextDatabase and is distinct from expression graph decoding. The inspected metadata establishes no validated SerializedExpressionNodeGraph grammar, typed graph fields or new stat. Native and unnamed mechanisms remain unknown. The grouped limit in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) reopens with a validated graph parser and current semantic control, or an exact native-consumer contract.

### Emitter and atlas resource types (L825)

[L825](../../reference-data/provenance/frosty-2026-10-01-L825-emitter-atlas-resource-frontier.json) qualifies two current EmitterGraphResource bodies and one AtlasTexture body from exact source RID operands. Known source/resource and Texture contract controls passed first. Current resource identities, body hashes and consequential source operands passed independent checks. Parent review passed. The bounded grammar search covers 287 source files and 19 current installed assemblies.

The local AtlasTexturePlugin source declares a dedicated Read and SaveBytes layout. Its version-three length agrees with the current 92-byte body. This is a parser candidate; length agreement and an unloaded plugin source do not provide an independent current semantic control. Texture's Read contract is not transferred to AtlasTexture. The emitter type remains opaque under the inspected source and handler routes. No typed resource field or new comparison stat is promoted. Compact boundaries in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) name the required controls and consumer contracts. The atlas-control route continues in L826.

### Current atlas resource control (L826)

[L826](../../reference-data/provenance/frosty-2026-10-01-L826-atlas-resource-control-frontier.json) The pass checks 688 receipt, document and index files, three current resource inventories, the current manifest and six plugin source files. Known controls passed first; parent review and an independent source operand read passed. The sole qualified current AtlasTexture body is the captured 92-byte target. Earlier atlas bodies are on Head 4892087 with Read False and supply no current semantic control.

The source DDS export contract consumes Width, Height and MipCount. The checked evidence contains no independently known current dimensions, mip count, chunk or DDS fixture to validate that candidate reader. The route stays open at a precise control gap; no payload field or comparison stat is promoted. The compact boundary in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) records the required validation evidence.

### Current mesh resource control (L827)

[L827](../../reference-data/provenance/frosty-2026-10-01-L827-mesh-resource-control-frontier.json) The pass checks the exact current 1,344-byte MeshSet body, 19 current assemblies, 676 prior receipts, four current resource inventories, 23 plugin source files and the current manifest. Known controls passed first; parent review and an independent RID operand read passed. Historical metadata-only bodies are retained as context.

The dedicated MeshSet source reader has an explicit Battlefield6 branch. It is a positive parser candidate, without an independent current bounds, LOD, vertex or chunk control in the checked scope. Older game field positions do not qualify the current body. The route stays open at that control gap; no payload field or comparison stat is promoted. The compact boundary in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) records the required validation evidence.

### Further linked optical and FX owners (L822)

[L822](../../reference-data/provenance/frosty-2026-10-01-L822-linked-optical-fx-owner-frontier.json) types seven further current metadata owners reached by exact source pointers: the NVG expression and query data, volume-light emitter, mesh, shader, texture metadata and World LOD group. The same-current expression/channel/RID control passed first. The owners contain 673 typed occurrences in 465 families: 321 new full descriptor/path identities and 144 existing identities with new contexts. Field/export, string and selected-channel reads passed; parent review and an independent operand sample passed.

All 14 actual EBX pointers resolve to exact current exported objects. Five nonzero resource edges retain their actual body/type proofs and the parser/control limits in L824-L827. Five DQD labels have same-struct and local exported bindings; import-array position supplies no channel meaning. Shared rendering owners are qualified graph context, without a selected weapon value or native comparison equation. No new displayed stat is established. Fifty-nine compact class/route groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain source attempts and reopen conditions. The current atlas adds every qualified typed field while preserving the baseline.

### Current optic field atlas (L819)

[L819](../../reference-data/provenance/frosty-2026-10-01-L819-current-weapon-field-atlas.json) includes optic, attachment/modifier and linked presentation owners in the [current field atlas](../../reference-data/frosty/weapon-frontier/field-atlas.json). The declared optic group has 749 distinct identities in 1,574 source contexts. Mixed modifier, camera, shader, UI and FX owners retain their own qualified graph contexts. Group counts overlap; registry reachability does not select an optic effect.

The source passes cover zoom, PiP, FOV, glint, zeroing, aiming input, sway, reticle/lens composition and exact linked resource edges. Sixteen current zoom bodies reproduce the existing three-field source relationship. Thirty-one optic options resolve 75 localized records. Exact zeroing HUD and public-channel bindings are traced. Anti-Glare text supports the existing qualitative glint wording. Field names and array positions supply no native units or numeric effect.

The current breath and NVG expression bodies, emitter resources, AtlasTexture and MeshSet bodies are captured and hashed. Their grammar or same-current semantic control remains a precise limit. O1-O3 are retained as known gaps. The field atlas and [compact route limits](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) show what was tried and what would reopen each route. No new effective zoom, glint percentage, zeroing distance or breath timer is promoted.

### Finding the part an attachment uses

Take the attachment's selector GUIDs (the `selectors` in
`frosty-optic-category-mapping-*.json`). In the WB, the part in `Field_0cd9f20f` whose
`Field_819acc98` lists the GUID is the part (an external `WPM_*` file or an inline
`Class_897c99a7`). Follow its local pointers to `Field_7768ebf2` (render FOV) and to any
`Class_fe7cd16a` (aim override). Ignore inline `U_ATT_*` model parts that list the same
selector without an aim; they caused about 35 false aim mismatches.

### Render FOV

`Field_7768ebf2` is the weapon render FOV in degrees; 55 is the default. It changes how
large the weapon, optic and arms are drawn, not the world zoom.

- **RPK-74M and L115 (bug entry 11).** They link the base
  `WPM_SCP_{RMR,RomeoX,EotechEFLX,AcroP2,TrijiconSRO,ShieldCQS}` parts (55). Other long
  guns use `_Riser` or `_LowRiser` parts at 40 (CQ RDS 44). Confirmed in game on the
  RPK-74M: the optic looks small and the arm stretched.
- **Consistency.** 57 of 63 optics have one value on every weapon. Riser, low-riser and
  mounted versions give the same value everywhere; only the six base parts differ.
- **Pistols.** ES 5.7, GGH-22, P18 and M45A1 use the base parts; M44, vz. 61 and M357
  Trait use `_LowRiser` (40). 55 on the four may be unintended; not checked in game.
- **Mounted parts.** `RMR_Mounted` (38), `AcroP2_Mounted` (42), `TrijiconSRO_Mounted`
  (42) and `EotechELFX_Mounted` (55) are not linked by any WB. `ShieldCQS_Short_Mounted`
  (44) is linked by one weapon.
- **M2010 ESR.** Inline model parts hold SDO 55 (shared part 34) and LERT 59 (shared 20).
  Which value applies is not known.
- **No formula.** Render FOV does not follow magnification (correlation about −0.6 with
  log magnification). 6× to 10× scopes use 16–28; red dots and low-power optics mostly
  28–44; at 3.50× the SDO has 34 and the MGO 48. Read the value per part.
- **Rejected causes.** Riser model height (same model and aim), the
  `Field_149939ab`/`Field_e9129d03` pair (1.25–1.3 on some riser parts; the reviewed
  MRO blocks have the pair at 1.0, without that non-unit value) and the zoom levels.

The [23 September raw review](../../reference-data/provenance/frosty-optic-parts-2026-09-23.json)
confirms the distinct M2010 paths: WB part entry 15 selects local object 34, which
leads through object 41 to model/render object 6 (55); LERT's local object 30 leads
through 42 to object 5 (59). Shared parts at entries 11 and 48 hold 34 and 20.
The local render objects retain layout warnings. Named GRX anchors identify the
modifier structure, but do not establish native precedence. Do not treat array
order as priority or these render records as aiming-controller overrides.
The same review reads the Riser field pair as 1.3 on RMR and 1.2 on Acro P2;
sampled RMR base and MRO values are 1.0. The pair's physical meaning remains unknown.

### Iron sights

- No iron-sight part overrides the aim, so every weapon uses `Aim_1x50` → `1_5xZoom`:
  **1.50×**. 1.00× optics (`Aim_01x00_PiP`) zoom less. The operator confirmed this in
  game; the site shows "Iron Sights (1.50x)".
- Iron render FOV is weapon specific: 18 (KTS100 MK8) to 50, except SL9 and four
  pistols at 55. The SL9 was checked in game with no visible effect found; the value may
  still be unset by mistake. Screenshots with very different values (SL9 55, KTS100 MK8
  18, PW7A2 50) show the same world zoom; only the weapon size differs.

### Sight drawings (2.1.2.0, 17 November 2026)

The Analyzer's Sight menu shows a drawing of each sight: the view from behind it, made
from the game's 1P meshes and reticle textures. 41 optics have one drawing each and 72
iron sights one per weapon. The full record, with per-optic tables and everything ruled
out, is `builds\2.1.2.0\reports\preview-sourcing-status-2026-11-17.md` in the datamining
folder; an independent centring check is `reports\reticle-centering-check-2026-11-17\results.md`.
Field and command details are in the [field map](FIELD_MAP.md) (MD.Sight.Main, the ADS
render record) and [tools](TOOLS.md#frostycmd) (`export-meshes`, `export-textures`,
`export-res`, `list-bundles`).

**What comes from the files, and how well it matches the game**

| Part of the drawing | Source | Match |
|---|---|---|
| Housing and lens outline | The optic's 1P base and lens meshes, rear view | Shape checked by overlay on screenshots |
| Reticle image and colour | The optic's `dpf_` lens block: texture `d7f54c3ed369d3bc`, colour `9f434c7fc8d3f804` | Checked by overlay. The per-weapon `md_` blocks are not the live copy |
| Glass tint | Lens block `a14c1b18dd8641b8`; the rule's constants are chosen, not file values | No number |
| Thermal palette | Part → `VE_*` → `T_FLIR_*` | GRIM, PAS-35 and TS-HD left clear, TH-RDS green: operator decisions |
| Lens opening on screen | Lens width (mm) × 720 / tan(render FOV / 2) / (lens z − MD.Sight.Main z), px of a 2560×1440 screen | Median 4.5% on 37 optics. Magnified optics run about 8% large (a dark vignette inside the eyepiece): multiply by 0.919 when there is no screenshot |
| Red-dot core size | 2.62 / tan(render FOV / 2) px | Median 6.5% on nine optics |
| Reticle size, any other optic | Texture width on a 2560×1440 screen = 7.2 × size / tan(render FOV / 2) px, size = lens block `97fa34b5d22335f5`; no zoom term | k = 7.06 to 7.32 on the 24 optics with a usable fit; the other eight (weak fits) match by overlay |
| Iron-sight outlines | The iron attachment's meshes through the variant chain, every distinct section; the default barrel and `Weapon_Base` meshes for a missing front or rear | Outlines match 72 aimed screenshots |
| Iron-sight size on screen | Eye at MD.Sight.Main z on the mesh sight line, at the ADS render FOV | Median 0.8%, worst 4.2% on 46 screenshots |

**Limits**

- The opening rule fails on three kinds of optic: the scope vignette above, the CQ RDS
  (window wider than its glass mesh) and the TS-HD (the visible circle is the eyepiece
  ring).
- Parts stored away from their place on the gun (rear leaves of the M121 A2, Z84M and
  L110, barrels of the VSSM, M87A1, RPKM, RPK-74M and M240L, revolver cylinders, pistol
  slides) are placed from the files since 18 November 2026: see "Part placement" below.
  The site's iron-sight drawings were regenerated this way on 19 November 2026.
- Three iron sights are drawn from an ambiguous variant (M16A4, M16A4 Flip-Up Irons,
  ES 5.7). The M45A1 notch is about 25% narrower in the mesh than in game and is drawn
  as the mesh has it.

**Drawing a new sight.** The scripts are run-folder scripts, not repository tools. They
sit in `builds\2.1.2.0\reports\` (`iron-sights-all-2026-11-17`, `optic-icons-all-2026-11-17`,
`optic-reticle-params-2026-11-17`, `reticle-textures-chunks-2026-11-17\scripts`) with the
2.1.2.0 paths written into them, and have been run only on that build. On a later build,
copy them and their kept inputs into dated folders under the open build's `reports\` and
change the build paths first; a sealed build is never written to. Decode caches and the
GUID index were removed by the run cleanup and are rebuilt on the first run. Every
FrostyCmd step goes through `iron-sights-all-2026-11-17\run_frosty.py` (capture lock,
`guard`, one process).

*An iron sight for a new weapon* (the weapon must already be in the site data with its
point-cost mapping row and identity row):

1. `list-bundles` with `/art/ob_wep_` → `bundles-weapon-art.tsv`.
2. `resolve_variants.py` → the sight meshes for the site default loadout
   (`iron-variants.json`); `second_sights.py` for a second iron sight on the weapon.
3. `export-meshes` for the new mesh list.
4. `md_eye.py` (MD.Sight.Main) and `fov_wb.py` (ADS render FOV).
5. `rollout_iron.py` with `AIM_Y=24` → `svg\<weapon id>.svg`, or
   `<weapon id>__<sight id>.svg` for a second sight, and `iron-geometry.json`. The
   existing weapons keep their scale through `FIX_SCALE=iron-geometry-v10.json`; a new
   weapon has no row there and is scaled by the fit rule.
6. Check the result against one aimed screenshot with `proj_all.py` when the operator
   has one. A rear that does not land on the sight line is placed with the weapon's pose
   ("Part placement" below), not from a screenshot.

*A new optic* (it must already be in the site's `SIGHTS`):

1. Add its row to `optics_table.py` (mesh folder, base mesh, lens mesh), picked from the
   catalog, and `export-meshes` those.
2. `export-res` its `dpf_<part>` shader state and read the lens block (`sbd.py`,
   `optic_table.py`) → reticle texture, size, colour, tint.
3. `export-textures` the reticle texture and decode it (`decode_tex.py`).
4. `part_fov.py` (render FOV) and `md_optics.py` (MD.Sight.Main) → the opening by the
   rule above (`make_sheet.file_opening`).
5. Reticle size: the red-dot rule for a `T_RET_RedDot` optic; otherwise fit the
   operator's aimed screenshot (`fit_screenshots.py`), or use the size model and mark
   the drawing "reticle estimated" (PA-SL 2.50x is the one such drawing).
6. A thermal optic: `thermal_links.py` for its palette.
7. Add it to a scale band in `rollout.py` (0.48 for 1.00x–2.00x, 0.30 for fixed
   2.50x–5.00x, 0.268 for LPVOs, 0.155 for 6.00x and up), and to `build_all.EXTRA`
   and `make_sheet.FILE_OP` when it has no screenshot. Run `rollout.py "<in-game name>"`
   → `svg\<name, letters and digits only>.svg`.

Then copy the drawings into the site (Analyzer `MAINTENANCE.md`, "Regenerate sight
drawings").

### Optic redraw after the reticle rework (2.1.2.5, 7 December 2026)

The screenshots behind the 17 November drawings predate the September reticle rework, so
the reticle rows of the table above were fitted to old reticles. Against the operator's
screenshots of 7 December 2026 (all 41 optics, B36A4 and M2010 ESR, variables at every
zoom level; `reference-data/Optics/Optic screenshots` in the Analyzer) the files give
more than was thought. No sight file changed between 2.1.2.0 and 2.1.2.5 (772 hashes).
Scripts and check images: `builds\2.1.2.5\reports\optic-redraw-2026-12-07`
(`rollout2.py`, `eyeview.py`, `size_rule.py`, `fit_new.py`).

| Part of the drawing | Rule from the files | Check on the new screenshots |
|---|---|---|
| Reticle size | Texture width on a 2560×1440 screen = 7.2 × size / tan(render FOV / 2) px, size = lens block `97fa34b5d22335f5`. No zoom term: the texture spans size / 100 in tangent units of the render FOV | k = 7.06 to 7.32 on the 24 optics with a usable fit; the other eight (weak fits) match by overlay |
| Line weight | The texture's SDF edge is lens block `f7d324c09b21388d` (0.49 to 0.54 on most, 2Pro 0.596, 1p87 0.635, 1p88 0.72, TH-RDS 0.39, R4T 0.396) | By eye on all 41. The old per-optic cut (0.33 to 0.49) had thickened lines to match pre-rework shots |
| Red-dot size | The same size rule; the dot is the `T_RET_RedDot_SDF` texture inside its edge (0.375): 0.128 of the texture width, 2.6 to 3.9 px | Bright core 2.3 to 3.9 px on nine optics; with glow 3.9 to 6.7 px at half brightness |
| Reticle position | The lens-mesh centre. Lens block `0933dd6b5696b82a` holds that point on 31 of 41 optics; the rest carry another optic's value | Screenshots show sway and are not used for position |
| Lit marks on four variables | Lens block `bb58169a4c1d1138` = 1 (MC-CO, DVO, NGFC, SM Rifle Variable): the lit marks are smaller than the etched ones and grow with zoom (MC-CO 0.48 × zoom on eight levels) | 0.45 × the rule size at the lowest zoom is read from the four screenshots (0.42 to 0.48), **not a file value** |
| Scope housing | Every housing triangle projected from the MD.Sight.Main eye point at the render FOV (`eyeview.py`), cut by the preview box | PAS-35 eyecup 705 px against about 760 px. The PAS-35 needs its separate `thermal_anpas35_eyepiece` mesh |

Still measured, not from the files: the shadow ring (eye-view rules below) and the 0.45 above.
Separate housing meshes, exported on 7 December 2026 to
`builds\2.1.2.5\reports\optic-meshes-parts-2026-12-07` and checked by overlay on the
screenshots: drawn are `sniperoptic_nx84_cap` (NFX flip cap) and
`midzoom_pac25_capfront` (PA-SL: only its tab shows, at the left edge); not shown in game
and left out are `midzoom_qmk171a_reflexmount` (wider than the QMK body in the shot),
`midzoom_spitfire5x_topcover` (inside the SF-G2 outline) and `midzoom_po4x17_reflex`
(stored 110 to 140 mm below the BF-2M lens). Which separate meshes a part shows is not
yet read from the files. The stepped dashes at the lower left of `T_RET_Elcan_SDF` (LDS
4.50x, SU-230) are in game where the size rule puts them. In every chevron texture (QMK, PVQ-31, Osa-7, BF-2M) the
texture centre, which is the aim point, is the tip of the chevron.

Housing detail (operator choice, 7 December 2026): flat fill with a 1 px line in `#8f9897`
at every depth step over 2.5 mm, in place of the four thick lines. The 72 iron-sight
drawings got the same line colour and weight (`builds\2.1.2.5\reports\iron-redraw-2026-12-07`).

Lit reticle look (7 December 2026, `glow_measure.py`, `glow_sheet.py`, `glow\`). In game a lit
mark is pale at its centre and saturated at its edge: a file red with 0 to 40 in green and
blue shows 255,107,~108 at a line's 1 px core (SU-123, 2Pro, 1p87, TH-RDS) and about
255,175,170 at a dot's centre, with a 1 px saturated rim. The drawings carry a white overlay inside each mark (60% at a
dot's centre; lines 18% to 35%), fading out before the edge; flat colour with a blur reads as fat. The line strength follows lens
block `3df79acbaaeb73e5` (0 to 1, 1.47 on PA-SL; name not in the files): measured core
green/blue is about 40 to 66 where it is 0, 107 at 0.7, 120 to 155 at 1. This is a
correlation on 38 optics, not a traced shader input. Not from files: GRIM 1.50x, PAS-35
3.00x and TS-HD 6.00x show a dim flat reticle in their thermal picture (drawn at 60 to 70%
opacity, no pale centre, no blur). Still open: lit lines thinner than one drawn pixel are drawn
at one pixel, so the 6x and up scopes (1p88, SSDS, NFX) show heavier lines than the game.

**Eye view for every optic (7 December 2026).** All 41 optics are drawn the same way from the
meshes, checked by an overlay of each drawing on its screenshot (`overlay.py`, `eye_pure.py`)
and three independent visual reviews. A flat whole-optic view draws the windows of low-zoom
and variable optics too large, and measured openings get the shape wrong (BF-2M and LDS ovals).

- **Housing**: every housing triangle from the MD.Sight.Main eye point at the render FOV,
  with a true per-pixel depth buffer. A one-depth-per-triangle fill draws false
  step lines on slanted faces (2Pro, R-VPS).
- **Glass is not housing**: base meshes hold lens discs, domes and panes as their own
  sections (6 to 270 vertices; housing bodies have 1,700 and up). Sections under 400
  vertices, or under 3 mm thick about their own plane, are left out. Treated as
  housing they hide the window on LDS, MGO and the open reflex sights.
- **Which glass**: the picture is on the glass nearest the eye. On ten optics that is a
  glass section of the base mesh, 1 to 7 mm nearer than the `_lens` mesh. The reticle
  stays centred on the `_lens` mesh. Exception, the A-P2 1.75x: its rear pane is only a
  cover, and the picture is 168 x 152 px, the size of the far pane (167 x 157), with the
  tube between drawn black. Rule: where a cover pane sits in front of the `_lens` mesh on
  flat (non-round) glass and a pane 5 mm or more behind it looks under 95% of its size,
  the picture is that far pane. Only the A-P2 meets it; on the 1p87 the `_lens` mesh is
  the near pane and the picture fills it.
- **PAS-35 status text**: all 7 etched marks of its texture only outline the lit text
  (a dark backing). Etched marks lying 60% or more within a few texture px of a lit mark
  are not drawn; no other optic has any.
- **Edge trim (full-resolution check, `win_check.py`, `wincheck\`)**: on TH-RDS, ROX (top
  and sides) and GRIM the whole nearest glass matches the game window to the pixel, while
  "less housing in front" shaves 4 to 14 px a side. The rule takes housing in front
  off only where it reaches into the glass (a covered strip under 8% of the glass width
  is ignored), ignores a ring that trims all four sides about evenly (largest trim under
  2x the smallest), and ignores a mesh that covers the whole glass (RO-M, S-VPS). Real
  cut-ins stay: the flat bottom on RO-S and R-MR, the ROX notch, the Mini Flex deck. The
  shadow ring is drawn on round glass only. Left over against the measured widths: GRIM -3%,
  DVO -6% (its whole drawing is about 5% small, so its eye values are probably off).
- **Shadow ring**: on 28 optics the game draws a black ring inside the lens edge
  (picture 85 to 97% of the lens). Nothing in the meshes or the lens block gives it (best
  correlation of any block value 0.41), so its inner edge is the measured picture width.
  This is the one screenshot-measured value left in the drawings.
- **SDO 3.50x** is stored left-right mirrored against the game picture (the only one of
  41; seen on the screenshot, no file flag found).
- **Risers**: Mini Flex, R-MR, RO-S and A-P2 use their `_riser` mesh, CQ RDS its
  `_extendedriser`, ROX the R-MR riser (it has none of its own). They sit directly under
  the base in the same frame. Which variant a weapon uses is not traced; these are the
  ones the B36A4 shows. Meshes: `builds\2.1.2.5\reports\optic-meshes-risers-2026-12-07`.

Frame lines (operator choice, 7 December 2026, "moderate"): besides depth steps, a line is
drawn where the surface normal turns by more than 55 degrees between neighbouring pixels
(bevels, panel edges, buttons), creases under 90 raster px left out. 35 degrees was the
fuller option shown and not chosen. Smooth housings (LDS) still carry few lines. The CQ RDS alone uses 35 degrees
with creases down to 50 px (operator choice): it is a smooth casting and this picks up the
hood pillars beside the window.

Further rules (full-size overlays, `zoom_overlay.py`):

- **TS-HD 6.00x** is the HISS-HD thermal unit clipped in front of the NX81 day scope (the
  S-VPS scope; the files hold `OB_WEPATT_MidZoom_NX81_Base_1P_HISSHD`). The eye looks
  through the NX81, so the drawing is the NX81 base and lens at the TS-HD's own values
  (MD.Sight.Main z -120, render FOV 22). That gives the round rim with the crown at the
  top right; the thermal box is hidden behind the rim. The projected rim is about 5 to 7%
  smaller than in the screenshot.
- **Tube interior**: housing that faces the sight axis and joins the glass all the way
  round is the inside of a tube or hood. It is drawn black where the wall runs 9.5 mm or
  more towards the eye from the glass: SU-123 (19.3), R-VPS (14.0), 1P86 (11.7), GRIM
  (10.2), MGO (10.0). The files do not say which interiors are lit; 9.5 is set from the
  screenshots, between the LERT (8.8 mm, lit gold) and the MGO (black).
  Drawn in a neutral dark housing tone (`#3d4040`), not black, by operator choice: pure black read
  as a void. Where a ring sits directly inside a tube (R-VPS, MGO) the ring is a step darker
  (`#2b2d2d`) so the two do not merge. The A-P2 band and the measured shadow ring use the same tone: the frames are drawn light, so a black
  ring read as a hole (operator choice; the game's ring is black). Interior shading that is
  not about evenly thick all the way round is not drawn (2Pro, R-MR, ROX).
- **Covered glass**: each connected piece of glass covered by housing in front
  is kept whole if it reaches 8% of the glass width into the glass anywhere, and ignored
  whole otherwise. On the ROX, RO-S and R-MR the hood and deck are one piece, so the
  hood's rounded corners are kept; on TH-RDS and GRIM the lapping strip is dropped.
- **1p87 window**: its 8-vertex glass pane is tilted and sits up to about 1 mm proud of the
  frame lip in the mesh, so the lip does not count as in front and the bare pane would give an octagonal window
  (387 x 283 px). In game the lip shows through the glass edge as a rounded
  rectangle of about 364 x 259 px. Counting housing up to 1.5 mm behind the pane as covering
  it gives 359 x 257 px (`PANE_PROUD`, 1p87 only).
- **The shadow ring is not housing just behind the glass** (`ring_lead.py`, `ring-lead.json`):
  counting housing up to a margin behind the glass as covering it was tried on all 41 at
  margins of 0 to 3 mm, against the picture width read on each 7 Dec screenshot by a radial
  walk in from the glass edge. No one margin fits: at 1.5 mm 10 of 29 readable optics are
  within 2%, at 0 mm 9 are, and the best margin per optic runs from 0 to 3 mm. CCO, LDS,
  ST Prism and QMK come out 12 to 17% small at any margin. The R-VPS edge is a soft gradient
  about 90 px wide, which is a shader vignette, not geometry. The ring stays a measured
  value. (The automatic reading triggers at the first light, so it reads wider than the
  half-brightness widths used in the drawings.)
- **1p88 ring**: at full resolution its picture starts about 20 px inside the glass edge
  (909 of 949 px), so it has a ring.
- **1p88 hidden piece**: its housing mesh holds a separate 464-triangle piece standing up
  to 47 mm above the objective end and out to one side (an open front cap by its place and
  shape). It projected as a block at the top left of the ring; the M2010 screenshot shows
  nothing there. Left out by `HIDDEN_PIECES` in `eyeview.py` (a connected piece of a mesh
  lying wholly inside a given box). Seen on the screenshot, not from a file value; not
  mirrored (the side knob is on the correct side).
- **Thermal glass**: GRIM, PAS-35 and TS-HD get a black glass (operator choice; their
  picture is near black in game). The TH-RDS keeps its green screen.
- **The eye is at the scope bone.** Optic meshes are stored at the bind position of
  `Wep_Scope_ATT` in the weapon skeleton (0, 104.632, 8.483 mm from `Wep_Align`), and an
  optic's MD.Sight.Main is in the optic's own frame, that is, measured from that bone. So
  in mesh coordinates the eye is at MD z + 8.483 mm and MD y + 104.632 mm (that equals the
  lens-mesh centre within 1 mm on 30 of 34 optics that have a record on the screenshot gun;
  the two far off, RO-M and Osa-7, are matched to a short/tall variant's record).
  `EYE_FORWARD` is 8.483, a file value. Screenshot check (`rim_scale.py`, `rim-scale.json`):
  without the offset the housing's outer edge on the 7 Dec screenshots is 1.03 to 1.08 times
  the projection's, and the ratio grows as the eye-to-optic distance falls (about 1.035 at
  260 mm, 1.07 at 125 mm), while far parts such as the 1p88 turret line up; the offset that
  fits 21 optics with clean readings has a median of 8.5 mm (middle half 6.7 to 9.4), and
  applying it lowers the mean size error on 28 clean optics from 4.2% to 0.6%. The glass
  grows with it, which is why the shadow ring is drawn on 28 optics.
- **Eye x and y from the files** (`eye_xy` in `eyeview.py`): the eye is at MD.Sight.Main
  x, y plus the scope bone on 37 of 41 optics. That is within 0.4 mm of the lens centre
  except on the CQ RDS (1.3 mm lower and 0.5 mm to one side, a 10 px shift of the whole
  housing on screen, with which its outline, hood ears, riser and glass fit the screenshot),
  Mini Flex (-1.1 mm) and MGO (-1.2 mm). Kept at the lens centre: Osa-7 and 3VZR (the record
  found is another mount variant's, 8 to 10 mm off) and MC-CO and SSDS (no record found).
- **Lit marks over the shadow ring**: lit marks are clipped to the whole glass, etched
  marks to the picture (the PAS-35 status text sits on the ring in game).
- **Hair-thin lit lines**: a lit line under one drawn pixel is still drawn one pixel wide
  but at an opacity equal to its true width in pixels (not under 0.35). Dots stay solid.
- **Thermal reticles keep full line weight**: the hair-line fading is off on GRIM, PAS-35
  and TS-HD (`NO_FAINT`); with their 60 to 70% opacity on top their lines had become too
  dim to read.
- **Osa-7 knob tip**: the tip of its side knob lies inside the glass disc, level with the
  glass (under 3 mm in front of it). It is housing, not glass, but in game the soft glass
  edge shows over it, so it carries a 14% glass tint (`TINT_NEAR_ON`, Osa-7 only; operator
  choice from a three-way preview).

**Iron sights checked against screenshots (7 December 2026).** `iron_overlay.py` in
`builds/2.1.2.5/reports/iron-redraw-2026-12-07` lays each of the 72 drawings over its
screenshot at true scale (`overlay/`). All 72 fit; two are special cases:

- **UMG-40 CQB Sights**: the screenshot is `Iron sights/UMG40_CQB_Sights.webp` (the file
  in `Iron sights/older/` shows the aperture sight); the drawing fits it.
- **SGX**: uses the MD.Sight.Main height (133.4 mm, `MD_EYE_FOR` in `all72.py`), which is
  within 2 mm of the line through the centre plate, its real notch, and fits. The sight-line
  rule takes the 9.9 mm gap between the two wing plates for the notch and puts the eye on
  the line through their tops and the front post tip (139.3 mm, above the whole rear
  sight, 4.6 mm too high). With the M60 (notch-bar rule above) it is one of two weapons
  where the rule picks the wrong opening.
- **Why not the MD height everywhere** (`eye_compare.py`, `eye-compare.json`): all 72 were
  drawn both ways and scored. MD.Sight.Main y is the front post tip height (66 of 70
  within 0.5 mm). It matches the sight-line eye on 49; on 19 the rear opening sits above
  the tip, the game looks down the tilted sight line, and the MD height draws worse on 17
  (AK-205 0.93 to 4.61 px mean outline error). The sight-line rule stays. No automatic
  test for a wrongly picked opening was found (tried: eye above the whole rear sight,
  notch width); the folder's `README.txt` has the detail.
- **Outside cross-check**: battlefield6tracker.com renders the same first-person meshes in
  3D with per-weapon bone positions. Its SGX sight mesh is identical to ours (3,434
  vertices, same bounds) and its scope bone is at the same 104.632 / 8.483 mm, so it
  confirms the mesh and bone reads. It has no aimed view; nothing was taken from it.

**B36A4 iron sight (7 December 2026).** Its blueprint holds several ADS render
FOV records (37, 20, 32). The iron-sight part's own value is 20 (the September render-FOV
report), and the B36A4 is the only weapon where the first record is not the iron sight's.
The drawing uses the value joined to the iron-sight part: the opening is 143 px wide in the
screenshot against 145 px at FOV 20, where the first record (37) would draw the sight at
0.53 × its size. That rule is in the copied `all72.py` in
`builds\2.1.2.5\reports\iron-redraw-2026-12-07`, and the site drawing uses it
(60 mm body, as picked before). That copy runs on the open build: it and a copy of
`resolve_variants.py` keep their caches (`guid-index.pkl`, `decoded\`) in that folder and
read everything else from the sealed 2.1.2.0 folders; `python all72.py <weapon id>`.

### Part placement (2.1.2.0, 18 November 2026)

1P weapon meshes are not stored assembled. Every vertex is bound to one bone of a single
skeleton shared by all weapons (`Common/Characters/_Soldier/_WeaponSkeleton`, 66 bones),
and the mesh is stored at that skeleton's generic bind positions. Each weapon has a pose
resource (`P_WepAtt_<W>_01`; `P_1P_<W>_Stand_Idle_01` where there is none, with the same
weapon values) that says where its bones sit. A part's place is
pose(bone) × inverse bind(bone) × stored vertex, relative to `Wep_Align`. Layouts are in
the [field map](FIELD_MAP.md); evidence and limits in the
[provenance file](../../reference-data/provenance/frosty-weapon-part-placement-2026-11-18.json).

Checked against offsets measured earlier from screenshots or from MD.Sight.Main:

| Weapon | Bone | From the files (mm) | Measured before |
|---|---|---|---|
| VSSM | `Wep_Barrel_ATT` | y −21.5, z +48.4 | y −21.4 |
| M87A1 | `Wep_Barrel_ATT` | y −21.3 | y −21.3 |
| RPK-74M / RPKM | `Wep_Barrel_ATT` | y −20.9 | y −20.9 / −22.3 |
| M240L | `Wep_Barrel_ATT` | y +12.1 | y +12.5 |
| M39 EMR | `Wep_Barrel_ATT` | y +5.5 | y +5.7 |
| M121 A2 rear leaf | `Wep_MagRelease` | +16.5, +98.5, +106.7 | +16.45, +97.2, +100.6 |
| Z84M rear leaf | `Wep_MagRelease` | +16.5, +53.3, +172.1 | +16.7, +53.6, +186 |
| L110 rear sight | `Wep_MagRelease` | 90° about x, then +16.5, +38.9, +193.4 | −90° about x, +16.5, +38.9, +198.1 |

Bone names do not say what a part is: rear leaves ride `Wep_MagRelease`, bolt handles
`Wep_Bolt1`, revolver cylinders the magazine bones. With the pose applied the front post
tip sits at the MD.FrontSight.Main height on every weapon tried, pistols included, so
MD.Sight.Main y can be used as the sight-line height. Not read: 6 of 134 pose resources
in another layout (USG-90 and BRoD-3 have no readable pose). Script:
`builds\2.1.2.0\reports\wepatt-poses-2026-11-18\wep_pose.py <pose name ...>` prints
each bone's move and turn.

### Iron-sight drawings, second version (2.1.2.0, 19 November 2026)

All 72 iron-sight drawings were redrawn so that they compare 1:1 with the 1.00x–2.00x
optics: every one is at 0.48 × its on-screen size at 2560×1440 (before, each was fitted
to the box, at 0.45 to 6.7 × that). The script is
`builds\2.1.2.0\reports\iron-body-all-2026-11-18\all72.py`; it runs a patched in-memory
copy of `iron-sights-all-2026-11-17\make_all.py` and needs that folder and
`wepatt-poses-2026-11-18`. Rules, all applied to every sight:

| Rule | What it does |
|---|---|
| Scale | `pxPerMm × 0.48 / (pxPerMm × eyeMm × tan(ADS render FOV / 2) / 720)` px per mm; never reduced to fit, cut by the box instead; front post at least 3 px wide |
| Part placement | Every mesh is posed with the weapon's pose file ("Part placement" above); selection windows stay in stored coordinates |
| Gun body | Default-loadout body meshes (`loadout-body.json`) within 20 mm in front of and behind the rear sight, same tone as the sight. Left out: the IronSight slot's own default record (folded sights: KTS100 drew a second ring), charm holders, magazines other than through the pose, and any mesh island with a point more than 1 mm above the eye-to-front-tip line within 2 mm of the centre line (hidden optic mounts) |
| Front sight | Kept whole where it reaches the frame around the rear opening (RPKM ears); pieces showing beside the rear housing more than 5 units from the aim point are dropped (front sight base wings: M433, L85A3) |
| Notch bar | If a rear part's top edge sits at the MD.Sight.Main height, spans the centre line, and the solved eye is more than 5 mm away from that height, the eye is put at the MD height (M60 only on 2.1.2.0: the frame window had been taken for the opening) |
| Tidy | Only the piece nearest the aim point is kept (gaps under 1.5 units do not separate); an outline ending within 5 units of the box bottom is carried down to it |
| Inner lines | A line where the surface turns more than 25° between neighbouring pixels, where depth jumps more than 2 mm, or where the sight meets the body; closed outlines stay closed; at most 18 lines, none shorter than 2.5 units or within 25 px of the silhouette edge. Replaces the dominant-axis face classes, which drew triangle diagonals on slanted faces |

Per-sight values that are not from the files, kept in `final_page.py` and `all72.py`:

- Body depth: 20 mm is used for 57 sights. Reviewer models picked another depth against
  the screenshots for 15: sight only (AK4D, M4A1, PW7A2 CQB Sights), 60 mm (B36A4,
  M240L, KS18K), and the body from 60 mm ahead of the eye to the rear sight (AK-205,
  PP-19, RPKM, M250, M121 A2, M39 EMR, SVDM, VSSM, vz. 61). A new weapon starts at 20 mm.
- Size corrections from screenshot overlays: ES 5.7 ×1.44, M357 Trait ×1.17, M45A1 ×1.23.
  Not retested with poses applied.
- USG-90 and BRoD-3 have no readable pose file and are drawn as stored.

Checks: reviewer models rated the outlines against 72 aimed screenshots 56 good, 16 fair,
0 poor (before the line and tidy rules were added); `review-pose.json`, `picks.json` and
the review page `iron-all-048-body.html` are in the same folder. For a new weapon: run
the 17 November steps 1–4 for its meshes, export its body meshes and pose file, then
`python all72.py <weapon id>` and copy `all72-pad20\<weapon id>.svg` into `svg\`.

**Current set (2.1.3.0, 17 December 2026).** 73 drawings in `builds\2.1.3.0\reports\iron-redraw-2026-12-17\svg`. The
Z84M (MD.Sight.Main y 131 to 129 mm, front sight moved) and the PW7A2 CQB Sights (z −230 to −240 mm) were redrawn and the
Mk 1 Mod 0 (`MRGGS`, y 133.8, z −192.4 mm, FOV 35) was added, by the rules above on fresh mesh and pose exports. All three fit the
operator's screenshots with no size or placement correction. That folder holds its own inputs; its `README.txt` has the steps.

### Zoom levels

| Asset | Camera FOV (°) | Zoom | PiP factor |
|---|---|---|---|
| `DefaultBase`, `1_0xZoom`, `Zoom_01x00_PiP` | 55 | 1.00 | 1 |
| `1_25xZoom` | 45.21893 | 1.25 | 1 |
| `1_5xZoom` | 38.27812 | 1.50 | 1 |
| `Zoom_01x50_PiP` | 39.2611 | 1.50 | 1.027778 |
| `Zoom_04x00_PiP` | 18.47956 | 4.00 | 1.25 |
| `Zoom_10x00_PiP` | 8.929769 | 10.00 | 1.5 |

Camera FOV = 2·atan(tan 27.5° × factor / zoom). All 36 levels are in the report
(`zoomLevels`). `Aim_Default_IronSight` (`1_25xZoom_IronSights`) exists, but no weapon
blueprint links it. The G36 built-in sights use `Aim_Fast_1x25` and
`Aim_300_6_1x00_8x00`.

### Recheck after an update

**PiP setting (1.4.3.0).** EA documents a new switch: disabled uses full-screen
FOV zoom; enabled combines that with extra zoom inside the optic. EA states that
total magnification stays unchanged. [Official update notes](https://forums.ea.com/blog/battlefield-game-info-hub-en/battlefield-6-update-1-4-3-0/13707600).
The raw `Aim_03x50_PiP` comparison adds an exact reference to
`Common/GameSetup/Options/Graphics/OptionEnablePiPZoom`; all shared decoded values
match the older capture. The option record contains `EnablePiPZoom` and `true`,
which does not establish the player's effective setting. Record PiP on/off with
camera FOV and ADS FOV settings in future optic comparisons. The documented
behavior does not clear nested decoder warnings or prove a native formula.
[Source review](../../reference-data/provenance/frosty-pip-review-2026-09-23.json)
and [setting context](../../reference-data/provenance/frosty-pip-setting-context-2026-09-23.json).

Compare `opticRenderFovByPart`, `riserFamilyLinksByWeapon` and `ironSights` in a new
dated report with this one. All 1,810 optic parts with their own aim zoom to the
magnification in their UI label.

### Optic input option references (1.4.3.0)

The [L133 source receipt](../../reference-data/provenance/frosty-2026-09-29-L133-optic-input.json)
traces six aiming controllers and the joystick-sensitivity camera root. The six
controllers share five references: SoldierZoomSensitivity, UniformSoldierAiming,
its coefficient, SmoothZoomInputSensitivity, and the separate Render option
FieldOfViewScaleADS. Four PiP zoom definitions (1×, 2×, 4× and 10×) reference
distinct per-tier sensitivity options through `Class_86ce0d70/Field_58cc4905`.
That field belongs to the zoom definition, not the controller. DefaultBase has
a raw null pointer there; this does not establish final no-zoom input behavior.

The four exactly referenced option bodies each have one `Class_921071e8` object
and the same numeric block: `Field_8ee32a15` 0.1, `Field_e2253f2b` 2,
`Field_8cf424e7` 1 and `Field_4276044b` 0.01. The first option's third field is
independently raw-verified. Default, range and step roles remain unresolved, as
do the effective sensitivity equation and activation. No attachment-to-controller
join is established here. These input references do not supply an optic sway,
movement or magnification multiplier, or support a numeric comparison proposal.

### Visibility and zeroing research

The [bounded glint trace](../../reference-data/provenance/frosty-optic-glint-reviewed-2026-09-23.json)
resolves the M2010 ESR iron-sight attachment through its ability action to
`U_WPM_IronSights`, which matches the selector of `WPM_NoScopeGlint` in the
weapon part list. Its modifier references
`WeaponLensFlareData_NoFlare`; the target's `Field_3062d390` array is empty.
The decoy anti-glint affector selects a separate unlock/package that references
the same target. The checked 6P67 part list lacks `WPM_NoScopeGlint`; this does
not establish whether the 6P67 can produce glint through another path. Active
multiplayer selection and a gameplay distance threshold are not established.

The narrow discovery pass found no zeroing name under gameplay/hardware/setup
folders. A wider catalog check found standard-MP zeroing HUD routes and a
RangeFinder weapon package. This is why a name-search miss is not proof that a
mechanic is absent. The [reviewed UI/package trace](../../reference-data/provenance/frosty-zeroing-reviewed-2026-09-23.json)
links the multiplayer widget to `ZeroingDistance`, and separately links the
rangefinder package to `Has Rangefinder`. The package has two true booleans;
their individual names and native application are not established. The
[weapon zeroing blocks](WEAPONS.md#zeroing-source-configuration-1430-23-september-2026)
provide named scalar limits and raw integer lists, with separate runtime limits.

### Anti Glare coating flare fields (1.4.3.0, 26 September 2026)

The [L95 source receipt](../../reference-data/provenance/frosty-2026-09-26-L95-anti-glare-coating.json)
records six selected sniper routes. Four same-weapon pairs and the actual
L115A3 baseline → MRAD_AG route change only per-record INT64
`Field_2e15621f` and a two-FLOAT32 `Field_c998527d` structure. The INT64 is not
an EBX resource reference. Both fields lack verified semantic names; the tuple's
components are `Field_3901db14` and `Field_42fc0f5e`.

| Record | Component 1: base → coating | Stored reduction | Component 2: base → coating | Stored reduction |
|---:|---:|---:|---:|---:|
| 0 | 0.015 → 0.007 | 53.3% | 0.015 → 0.007 | 53.3% |
| 1 | 0.03 → 0.015 | 50.0% | 0.015 → 0.01 | 33.3% |
| 2 | 0.06 → 0.03 | 50.0% | 0.015 → 0.01 | 33.3% |
| 3 | 0.06 → 0.03 | 50.0% | 0.06 → 0.03 | 50.0% |

MiniFix has three records; the other numeric comparisons have four. These are
stored component ratios only, not intensity, size, distance, angle, or
rendered-glint percentages. The Interdictor WB and coating WPM resolve to the
same serialized `WeaponLensFlareData_DesertTechHTI_AG` file/object; this source
equality does not establish runtime effect. Runtime activation and composition
remain unknown. No numeric site change is supported. The
[L96–L98 follow-up receipt](../../reference-data/provenance/frosty-2026-09-26-L96-L98-optic-accessories.json)
raw-verifies the shared description's StringId `3E3CC230`: “Reduces visible cone
of scope glint with an anti-reflective coating.” This supports a descriptive
utility label. It does not identify the tuple's units or establish a cone-angle
percentage. Reopen the numeric question for a typed field name/consumer or a
measurement of a defined glint quantity.

### SGX suppressor sway identity (1.4.3.0, 23 September 2026)

The [current SGX lineage review](../../reference-data/provenance/frosty-site-sgx-sway-lineage-2026-09-23.json)
traces exact attachment actions and selectors to MPX WB local object 20,
`Class_2fea847d/Field_90fd0310`. Its raw value is `0.9752820134` (offset 5156,
`15ac793f`). The wrapper lists the ConditionalExtended selector used by Long
Suppressor (SRD9) and CQB Suppressor (Compact Streamer). Light Suppressor
(SAI Cobra) selects a different package and does not share that selector.

The site's SGX Light Suppressor override `0.975282` therefore has a likely stale
attachment identity. The proposal is to move it to CQB Suppressor: Light's displayed
sway delta would change from -2.5% to neutral, and CQB from neutral to -2.5%.
Long's `1.462923` equals the local factor times its selected `WME_WSway_M05`
factor `1.5`; keep it as a source-compatible composition candidate. Current raw
hashes and exact attachment XML identities were checked separately from the older
13 September provenance. Native selector activation and multiplication remain
unproved. The local wrapper also lists a second selector; a shared selector alone
does not establish whether either or both are required. The override was moved
from Light to CQB Suppressor on 23 September; Long is unchanged. The paired capture
was [removed 28 September](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026).

**Same pattern on barrels.** Local WB sway overrides bound to the shared
`U_WPM_ANY_ConditionalShort`/`ConditionalExtended` selectors exist on three more
weapons, all on barrels:

| Weapon | Barrel choices | Local sway factor |
|---|---|---|
| GGH22 | Short and Extended | 0.850746 |
| Mini Scout | Short | 1.033862 |
| BROD3 | Short | Two parts: 1.016938 and 1.024638 |

No shared barrel package imports a sway effect, and the site models
barrel sway only through these per-weapon values (`weaponSwayMultByWeapon` on the barrel).
GGH22's Short and
Extended barrels are not offered in game. BROD3 is deferred: how its two parts combine
is not known.
[Receipt](../../reference-data/provenance/frosty-source-leads-2026-09-23.json).

**These locals are sight-gated (L94, 26 September).** The second
selector on the SGX wrapper is `U_WPM_SCA_CantedIronSights`, and the object's
`Field_e77336c8` is 2. That value appears only on the 60 canted-iron locals;
optic parts use 1 and unconditional sway effects use −1. Mini Scout Short 1.033862
and BROD 3 1.016938 have the same canted + ConditionalShort pairing. GGH-22's
0.850746 and BROD 3's 1.024638 pair with `U_WPM_IronSights`. Every weapon also has
an unconditional iron-sight local (1.05–1.22), which the 25 September recordings
do not show as a general ADS multiplier. The M4A1 iron/ROX ratios of 0.642 and
0.684 fit the shared ×0.667 package, not ×0.729, and BROD 3's 0.978 and 0.987 fit
1.0, not 1.076. The SGX CQB/Long and Mini Scout Short values therefore
likely apply only while aiming through canted irons, and the site does not apply them
(removed 26 September, operator approval); the menu descriptions for CQB and the
Mini Scout 12" SBR mention no sway, while Long keeps its shared ×1.5.
[L94 receipt](../../reference-data/provenance/frosty-2026-09-26-L94-optic-accessory-and-local-sight-sway.json).

### Optic Accessory effects (L94, L96–L98, 26 September 2026)

Of the 355 SCA ability entries, the only GS bindings are `GCR_*` camera recoil,
which is unmodeled. The shared `WPM_SCA_*` parts import visuals, PiP zoom, lens
flare (AGCoating) and `WME_HighZoom_Magnifier_P00`. Inline `Class_104c2294` stores
16 on canted irons and the variable magnifiers, 0 on canted/offset red dots and 24
on the G43. Ordinary optics store 8–72 in the same field, so here it is an
unresolved optic setting, not an ADS tier step. The L94 WB inline optic sway
records (`e77336c8`=1) store 1. The separate shared Piggyback Reflex package
stores `Field_90fd0310=0.9990040064` with `e77336c8=-1`; this is not a verified
general sway reduction. Canted-iron sway locals (0.84–1.21 per weapon, `e77336c8`=2) are
associated with the canted-iron selector. This supports a sight-state
interpretation; native activation and selector composition remain unproved.
`Class_bfd4f199` stores three 1.1 values in 10 canted-red-dot records across five weapon bodies.
Its operation is unknown; the values do not establish a recoil multiplier.
This source pass establishes no additional numeric correction to the site's
primary-sight statistics.

The [L96–L98 receipt](../../reference-data/provenance/frosty-2026-09-26-L96-L98-optic-accessories.json)
closes the scoped non-AG source pass against Head 4892017. All 301 captured
attachment identities and costs match the 25 September L65-catalog-a/b rows
(`2026-09-25T1100-0400/1.4.3.0`). These are source
records, not proof that each choice is available in the current game.

| Source accessory family | Captured records | Point cost |
|---|---:|---:|
| Canted Iron Sights | 56 | 5 |
| Canted Reflex, including one separate MG5 slanted record | 56 | 10 |
| Piggyback Reflex (`OffsetRedDot`) | 56 | 10 |
| G43 Magnifier | 53 | 10 |
| Adjustable Magnification 2x / 3x / 4x | 12 each | 10 |
| SecondarySight empty choice | 44 | 0 |

The XML set adds KSG canted irons and Piggyback Reflex without captured raw
attachment files. Keep these two entries unverified. Some G43/variable labels
lack exact AAM joins; retain their source IDs without guessing names. The 257
compatibility rules use exact weapon and primary-optic identities. With the six
AGCoating rules they make up the 263 optic-accessory entries among the 285 in
`frosty-attachment-compatibility.json` ([DATA_GRAPH](DATA_GRAPH.md)). The site's
broad sight categories cannot express all these requirements.

Of the 44 SecondarySight entries, 43 have a resolved route to
`U_DPF_SecondarySight_Empty`. Ultimax's current ability branch confirms its
progression and secondary-sight choice, but not this empty-selector edge.
M27IAR has a separate missing join in the reused branch index. These gaps do
not establish an absent gameplay effect or an unavailable choice.

L97 covers 31 non-AG `WPM_SCA`/`U_WPM_SCA` packages plus G43. Five common
magnifier packages each contain a PiP effect and a separate
`WME_HighZoom_Magnifier_P00` import. Selector and effect arrays are preserved;
index correspondence alone does not prove pairing or simultaneous activation.
The HighZoom field stores −1, with its operation unresolved. No direct
`WME_DynamicPivot` reference occurs in this fixed package scope. The 25
September queue entry listing `WME_DynamicPivot` on canted irons recorded no
source route; the canted-sight WB sway locals carry Pivot components but are a
different class. Treat that earlier entry as unsupported; indirect WB/GS routes
are not disproved.

L98 records the four unnamed `Variable_Any` classes in five optic packages.
`Class_daaa7328.Field_1261cdf1` stores a 1.1 triplet in each. The selected GCR
targets use the named camera-recoil fields in the
[existing ladder](WEAPONS.md#camera-recoil-ladder); their values are not recoil
percentages. The canted-red-dot author label places its triplet in a secondary
optic firing-animation context, but does not name the operation. No numeric
site effect is established for these unnamed fields. An accessory model would
need exact optic compatibility and active sight state before these routes could
be applied. Research is paused after this source pass; native activation,
composition and unresolved field meanings remain open.

## Evidence

- [frosty-attachment-handling-generated.json](../../reference-data/provenance/frosty-attachment-handling-generated.json),
  [frosty-barrel-ads-generated.json](../../reference-data/provenance/frosty-barrel-ads-generated.json),
  [frosty-sniper-brakes-generated.json](../../reference-data/provenance/frosty-sniper-brakes-generated.json),
  [frosty-assumption-review.json](../../reference-data/provenance/frosty-assumption-review.json)
- [frosty-barrel-ads-2026-09-13.json](../../reference-data/provenance/frosty-barrel-ads-2026-09-13.json):
  WB and GS ADS routes (24 selections differ; the site follows WB)
- [frosty-handling-mapping-followup.json](../../reference-data/provenance/frosty-handling-mapping-followup.json),
  [frosty-other-attachment-review-2026-09-13.json](../../reference-data/provenance/frosty-other-attachment-review-2026-09-13.json)
- [belt-box-moving-ads-2026-09-13.json](../../reference-data/provenance/belt-box-moving-ads-2026-09-13.json)
- [frosty-light-field-names-2026-09-13.json](../../reference-data/provenance/frosty-light-field-names-2026-09-13.json)
- History: [attachment generation review](../archive/FROSTY_ATTACHMENT_GENERATION_2026-09-13.md),
  [optic source plan](../archive/OPTIC_FROSTY_SOURCE_PLAN.md)

## Weapon Attributes attachment tracing (21 September 2026)

The source review covers saved builds 1.4.2.5 and 1.4.3.0. See the
[Weapon Attributes model](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/WEAPON_ATTRIBUTES_MODEL.md) for calculations and limits.

- **Tungsten Core:** M2010 ESR, PSR and SV-98 select
  `GRM_Recoil_AMO_Bolt_M10` (−6 ADS/hip recoil amount steps). L115 and Interdictor
  select normal `GRM_Recoil_AMO_M10` (−1). Mini Scout binds both (−7).
  Variation does not change. Production follows these bindings; six steps as the
  intended rule for all snipers remains a hypothesis.
- **L115 Standard Suppressor:** the selected source attachment/ability/action chain
  reaches selector `276be3b0-2455-46b7-a85e-52c37aa5b3b8`. In the saved Head 4909067
  GS owner, none of the 13 entries in the exact `Field_b53510be` container matches
  that selector. The same-owner positive selector and the M2010 ESR Standard
  Suppressor control both pass. This carries forward the retained source-binding
  exception; it does not prove native absence, activation or a measured effect. See the [current binding receipt](../../reference-data/provenance/frosty-2026-10-04-L115-standard-suppressor-current-binding.json).
- **L115 QD Grip Pod:** no moving-ADS penalty binding. Production uses zero.
  Light + Violet reads Mobility 54; adding the pod reads 58.
- **18.5KS-K Slim Angled:** selects normal `U_WPM_BTM_Fast02_W25`, unlike the
  affected sniper grips that select Full Angled. Its extra
  `GDM_Array_ADSMoveDispersion_BTM_M10` binding is under `Field_b30a73ed`, not
  moving-ADS collection `Field_2ffeb6ac`. A modifier filename alone does not identify
  the runtime target. Twelve ADS indicator captures show Slim Angled matching no
  grip within one pixel, with and without Violet; Folding Stubby widens the moving
  indicator. Production now uses zero moving-ADS penalty. The other field's exact
  effect remains unknown; indicator widths do not establish pellet distribution.
- **VSSM:** both 200 mm Factory (30 points) and 200 mm ASM (20 points) have integrated
  suppression. The paired Folding Stock captures use ASM, with no separate suppressor.

Evidence: [Tungsten trace](../../reference-data/provenance/sniper-tungsten-recoil-2026-09-21.json),
[Mobility trace](../../reference-data/provenance/composite-mobility-source-trace-2026-09-21.json),
[ADS indicator measurements](../../reference-data/provenance/ks18k-ads-indicator-2026-09-21.json),
[paired panels](../../reference-data/provenance/composite-combination-results-2026-09-21.json).
Dated trace files preserve the status at collection time.

## Burst recoil duration overrides (L13, 24 September 2026)

The current file has five `ERGOS.weaponOverrides` recoil leaves. All five store `recoilDurationAdd: -0.0006`: Burst Training
on SG553R, PW5A3 and CZ3A1; Burst Mode on SL9 and GRT-BC. Their GS records bind
`GRM_AutoIdentifier_P00` to `U_WPM_ERG_BurstFireActive`
(`588728fd-2ae7-4424-aa22-45d9b3c82ba0`). The shared modifier adds -0.0006 to
registry-named `RecoilDuration` for both aim states; all five bases are 0.025.

This supports the existing operands. The source model predicts 0.0244 when the
condition applies, before other modifiers. MP5 raw checks locate base floats at
1024/1176 and modifier additive floats at 1100/572. The GS selector and effect
pointer were also checked against raw bytes; the other four GS bindings were
independently decoded. [Receipt and reproduction](../../reference-data/provenance/frosty-2026-09-24-L13-burst-duration-bindings.json).

The Ability action selects `BurstFireEnabled`; the GS condition is the separate
`BurstFireActive` token. Native production of that token, firing activation and
composition remain unresolved. Keep the existing rank-9 capture requirement;
the 0.0006 duration delta alone is too small to identify reliably in normal video.
No numeric site change is proposed.

## Local non-sway parts (L6, 24 September 2026)

The `Class_45930daa` local-part family uses optic/iron-sight selectors. Its
three small floats must not be treated as recoil or spread multipliers. A direct
RPK74M trace resolves the registry author path `Tango Weapon Offset` /
`Weapon Offset for Optics`; this supports a weapon/optic placement role.
For Tango6T, the raw values at bytes 5216/5220/5224 are 0, -0.0175 and 0.02.
Individual component names, units and runtime behavior remain unknown.

EF88's instance has null registry references, but that did not exhaust the
family: RPK74M's non-null references supply this independent purpose clue.
No combat-stat change is proposed. [Reviewed trace](../../reference-data/provenance/frosty-2026-09-24-L6-local-optic-offset-scope.json).

The broader local-part inventory remains a source of bounded leads. Bipod flags
alone do not establish a recoil effect. M18's local MagazineCapacity 22 versus
the site's nominal 21-round magazine repeats the known chamber/nominal question.
The separate M250 numeric bipod part is recorded below as L16.

### M250 local bipod scalars (L16, 24 September 2026)

The [reviewed local part](../../reference-data/provenance/frosty-2026-09-24-L16-local-bipod-unmapped.json)
selects `Class_8b80c794` under `U_M250_Bipod`. Fields `e11a863e` and
`f9477ebd` are 1.0375; `6a647926` is 1.0. Their targets and operations remain
unknown. Two hotfix vehicle instances have the same checked class/inherited
descriptor layout and neutral operands. Their Stinger owner context does not
identify the effect. Keep release and hotfix records separate. No recoil, sway
or other numeric site change is supported; reopen with a typed consumer or
independently named target. Decoder layout ambiguity and runtime limits remain.

### Buffer animation-context limit (L18, 24 September 2026)

The [same-class registry trace](../../reference-data/provenance/frosty-2026-09-24-L18-buffer-animation-context.json)
finds author paths for secondary-optic proc-firing animation settings. The HTI
canted-optic example stores a 1.1 vector where Buffer stores 0.75. However, the
exact registry member arrays name only Priority. They do not name this vector
or its operation. Buffer has null anchors in both relevant objects. This is a
purpose clue, not proof of a 25% recoil reduction. Retain the qualitative site
badge; no numeric change is supported without a typed field or consumer.

### Match Trigger on 2.1.1.0 and the site's semi-only block (L4073, 30 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4073-match-trigger-2110-and-capture-brief.json). The site applies the Match Trigger only in semi-automatic fire since site commit `81371d5` (24 October): `data/attachments.json` ERGOS `match_trigger.semiAuto` holds ADS and hip recoil tier +3, recovery factor x1.728 and spread increase x0, and `sim/applyAttachments.js` gates it to the selected single mode with a semi mechanism. Those values equal the 2.1.1.0 source: `GRM_MatchTrigger_ERG_P15` raw-checks +3 (offsets 1144 and 616) and 1.7280000448 (924 and 396) with the same hash as 1.4.3.0 and 1.4.3.5, `GBM_NoIncrease_ERG_P00` is byte-identical with x0 at 912, 644, 376 and 108, and the gate flag `Field_9ca063e9` is true at offset 84 in both (253 raw reads). 28 weapons have a Match Trigger attachment file (26 on the site: the 24 of L24 plus Mk 24 and RSPR; M44 and Devgru are not site weapons); all 28 GS files bind the same GRM and GBM, and 26 WB files keep the local mask-1 selector chain. The M433 (`HK433_WB`) no longer holds the local chain: it imports `WPM_ERG_MatchTrigger_W15` (482 bytes), which holds only selector GUID `3eaeac2e` with an empty effect list, so the package replaces the local selector object and adds nothing; identifier `15cff9ff` is the object GUID of `U_WPM_ERG_MatchTriggerActive`, present only in the hotfix captures. The semi gate (mask 1, header flag) is still an inference and activation is unproven. Predictions for the capture (M433, ADS, 10 m, hole 2 above hole 1, bare against Match Trigger): 150 ms 7.54 against 4.45 cm, 200 ms 4.97 against 1.92 cm, 300 ms 0.97 against 0.00 cm; at 200 ms hole 5 sits 8.87 cm above hole 1 bare against 2.61 cm; auto shows no difference. The final brief (200 ms pairs, semi then auto, an AK4D control because the M433 chain differs) is `L4073/capture-brief.md` in the 30 October run folder and waits for the operator.

**19 November 2026 (2.1.2.0 raw capture and recordings).** A byte search of the 2.1.2.0 raw files
finds the import GUIDs of `GRM_MatchTrigger_ERG_P15` (`9e4de4fd`) and `GBM_NoIncrease_ERG_P00`
(`cccd28b8`) once each, and identifier `15cff9ff` twice, in all 27 GS files of weapons with a
standard Match Trigger, `GS_Devgru` (NSW4) included; both modifier files have the 2.1.1.0 hashes.
The identifier is in 26 of the 27 WB files and absent from `HK433_WB` only. A further 24 GS files
of weapons with no Match Trigger attachment (SMGs, belt LMGs, DMRs, shotguns) hold the identifier
once and import the GRM but not the GBM; 19 GS files hold neither. Traced the same day (decoded 2.1.2.0 `M4A1_WB`, `HK433_WB`, `WPM_ERG_MatchTrigger_W15`; byte search of
all 42,073 captured EBX files): the identifier occurs only in those 51 GS files and 26 WB files, so
nothing else in the capture defines or sets it. In `M4A1_WB` the chain is selector `3eaeac2e`
(`Class_897c99a7`, object 49) -> effect `Class_10713bed` (object 32) -> group `Class_1e5eeaaa`
(object 56) -> record `Class_9dfbb158` (object 35: identifier `15cff9ff`, mask 1) plus three other
conditions. `HK433_WB` has no object naming the selector, no `Class_10713bed` and no
`Class_9dfbb158`; it imports `WPM_ERG_MatchTrigger_W15` (file GUID `36d9d2e2`), whose
`Class_897c99a7` object holds the selector with an empty effect list, and it is the only WB that
imports that package. By raw bytes `HK433_WB` held the local chain in 1.4.2.5, 1.4.3.0 and one
1.4.3.5 copy, and the package import from another 1.4.3.5 copy onward (2.1.1.0, 2.1.2.0). So on the
M433 the Match Trigger selector has no effect and the GS bindings are keyed on an identifier the
weapon never defines; the 24 weapons without a Match Trigger are in the same state (GS binding
left over, no WB record). The M433 recordings above agree. Control pairs recorded the same way on weapons that hold the WB
chain show the recoil effects active: NSW4 28 and 29 shots, mean view kick 51.9 against 66.0 px
(ratio 0.79), time to recover 80% of the kick 188 against 248 ms; B36A4 30 and 29 shots, 44.7
against 54.4 px (0.82), 189 against 236 ms. Predicted kick ratio 0.844. This closes the L17 capture
for activation: the recoil tier and recovery effects are live in semi on weapons with the chain and
absent on the M433.

**Binding-key scan (19 November 2026, 2.1.2.0).** To look for other bindings like the M433's, every
keyed entry in all 70 GS files was listed (9,228 bindings, 259 keys) and each key searched for in
the 42,073 captured files. 253 keys are unlock-asset GUIDs and six are embedded identifiers: the
Match Trigger and semi-auto ones above, two single-player ones (`GS_SV98M`, defined; `GS_SVCh`,
defined nowhere), an LPVO camera-recoil binding on `GS_KSG` keyed on nothing, and a PP-19 compact
magazine key (`f7e5a764`) held only by package `WPM_MAG_020Cpt2_PP19_W05`, which no unlock asset or
ability entry reaches. No second case affects a site weapon's multiplayer values. 76 asset keys are
bound in GS files of weapons whose own files never name them, read as template leftovers and not
checked one by one. The reverse check (site effect with nothing stored) used the 2.1.2.0 description-scan
extract and the 24 October site mapping: ten site choices have no stored effect (nine Underslung Mounts and
the M433 Match Trigger) and the site changes nothing for them; no weapon-side-only choice was judged a
mismatch. It does not cover the NSW4 or effect sizes. [Receipt](../../reference-data/provenance/frosty-2026-11-19-gs-binding-key-scan.json). `Devgru_WB` no longer
has the direct `U_WPM_ERG_MatchTriggerActive` binding of 2.1.1.0, so the 2.1.2.0
description-versus-effect flag on the NSW4 ("claims recoil, none stored") is a scan artifact.
Operator recordings (Analyzer `reference-data/Recordings/11192026/Semi Auto Spread/`; hashes, measurements
and stills in Analyzer `reference-data/provenance/semi-auto-match-trigger-2026-11-19.md`; standing ADS,
4.50x optic) give: spread activation observed in semi on the Mk 24 and NSW4 (bare blooms per shot,
Match Trigger does not); and on the M433 at about 0.9 s spacing, 59 bare and 60 Match Trigger
shots, no recoil or recovery change (mean view kick 65.0 against 63.9 px, ratio 0.98; time to
recover 80% of the kick 236 ms in both; predicted 0.84 and a 1.728 times faster recovery). Method:
frame-to-frame phase correlation of the unmagnified ceiling band. Limits: the four clip means
range 60 to 68 px with 2 px scatter inside each clip, cause unknown, and no weapon with the WB
chain has been recorded the same way, so this does not yet separate an M433-only gap from a
recoil effect that is inactive everywhere. The operator states Match Trigger has no effect in
automatic fire; an early EF88 and BROD 3 bug that applied it there has been fixed.

**Follow-up checks (19 November 2026, 2.1.2.0).** The 76 keys were checked one by one: they expand to
1,035 weapon/key pairs, of which 723 are leftovers (the weapon offers nothing of that kind), 143 duplicate
an offered same-slot attachment that carries the same effects, 92 are class abilities and 69 the embedded
identifiers above. Six are mismatches, all camera recoil (`GCR_*`), which the site does not model: the HTI
(not a site weapon) binds its MRO effect to `U_WPM_SCP_MRO_Tall` while offering `U_WPM_SCP_MRO`, and
`GS_PP19` binds five `GCR_Magnifier_*` effects to magnifier-compatibility keys that none of its eight
scopes list. Two stay open: the P18 SRD9 Suppressor selects `U_WPM_MZL_ImprvdSuppressor01_W30`, bound on
no weapon, while `GS_M18` binds hip dispersion and `GRM_SmoothRecoil_P10` to `Suppressor02_W25`, the key
the same-named suppressor uses on four SMGs (the site applies no effect, as stored); and `MPX_WB` (SGX)
no longer imports `CMU_SemiAuto` (L4054), so the files cannot show whether its semi mode still reaches
the no-increase binding. The PP-19 leftover package `WPM_MAG_020Cpt2_PP19_W05` holds the x1.13 reload
effect missing from the offered 20 Rnd fast magazine (Analyzer bug entry 4); the UMP-40 key on its
25-round entry is inert. `Equipment_PP19` lists a 25-round Compact1 magazine the site does not offer.
The site-to-game mapping was regenerated as `frosty-site-attachment-mapping-2026-11-19.json` (3,396
non-optic choices, 68 weapons, NSW4 included; new identity rows in
`frosty-attachment-identity-followup-2026-11-19.json`; generated with `--keep-going`; descriptions from the new 2.1.2.0 file `frosty-attachment-descriptions-2026-11-19.json`, six magazine rows confirmed from stored capacity; first run used text
from the 13 October descriptions). The reverse check on it gives 11 site choices with nothing stored: ten
Underslung Mounts (NSW4 added) and the M433 Match Trigger. 38 attachment records with a live branch are
stored on site weapons but not offered by the site; their equipment lists were not checked. The bug-list
rules are now scripted (`scripts/frosty-bug-rules.py`); its 2.1.2.0 result
(`reference-data/provenance/frosty-2026-11-19-bug-rules-2.1.2.0.json`) found Analyzer entry 24 resolved
(the ELR-40 Single Shot text now says 30m and 80m) and flagged extra entry 23 scope pairs for review.

**Operator in-game checks (19 November 2026, 2.1.2.0).** The SGX blooms per shot in manually selected
semi-auto, so the lost `CMU_SemiAuto` import does disable its no-increase binding (Analyzer bug entry 26,
site flag set to false). Five more scope and weapon pairs remove the Optic Accessory slot as the files
say (entry 23). None of the 38 live-branch records the site does not offer appears in the game's menus
(Ballistic Tip ammo on seven weapons, the SOR-300SC and DB-12 bottom-rail items, Fast magazines and the
rest), so a live branch with the kill switch off does not mean an attachment is offered; the equipment
lists decide. `AD_Ammo_BallisticTip` carries the in-game label "Synthetic" and the text "Ammunition
with greatly improved headshot damage." The P18 SRD9 is the CQB Suppressor: its description states no
hip-fire penalty and its `ImprvdSuppressor01_W30` selector is the one 61 weapons use, so the unused
`Suppressor02_W25` bindings in `GS_M18` are leftovers and the case is closed.

**What hides a live attachment (19 November 2026, 2.1.2.0).** The menu offers an attachment only if its
ability branch is live and the record is listed in the weapon's `Equipment_<Weapon>` file (lists
`6d390b97`, `844f8184`, `e70ce6be` and the default and pre-attached lists). The kill switch and the
equipment list are independent gates. Of the 38 live records the site does not offer, 32 are campaign-only
(in no multiplayer bundle, `reports/campaign-only-2026-11-10/campaign-only.txt`) and unlisted; 5 sit in
multiplayer bundles but are unlisted (DRS-IAR Synthetic and the Interdictor `ERG_DLCBolt`, both listed in
2.1.1.0 and removed in 2.1.2.0; ELR-40 Match, VSSM FMJ and the M45A1 blacklight, never listed); the last,
`Attachment_VSSM_ERG_None`, is listed and live and is the 0-point Ergo tile the operator sees, labelled "Full Auto" (next paragraph). Tested both
ways on non-sight choices: 0 of 3,396 site choices lack an equipment entry and no listed, live,
non-placeholder record is missing from the site. Progression assets, categorization tags and unlock
registries do not separate hidden from offered records. Sights were not tested.

**VSSM second "Full Auto" Ergo tile (20 November 2026, 2.1.2.0).** In game `Attachment_VSSM_ERG_None` is not
labelled "None": it is the 0-point "Full Auto" tile next to the 40-point one, titled "Folding Stock" with
the Full Auto description (operator screenshot). Its descriptor `AD_VSSM_ERG_None` matches
`AD_VSSM_ERG_FullAuto` in every field except the asset name: name `737CF0F0`, description `D4A9BAC0`, tile
icon `MagazineWell_IconAtlas` 19. Its `AAM_VSSM` entry ("VSSM - None", object 25) has the same "Folding Stock"
title as the Full Auto entry. The record, its descriptor and AAM entry are new in 2.1.2.0. In 2.1.1.0
`Equipment_VSSM` listed Full Auto only. `U_PRG_VSSM_ERG_None` and its ability branch existed before. It is the VSSM's default Ergo unlock
(`VSSM_Ability` object 0 `Field_c4cea7e8`, with the default magazine, barrel, sight and ammo). Effects:
the None branch (`VSSM_Ability` object 242) grants only the stock part `U_ATT_VSSM_Stock`, which only
`MD_VSSM` references, so it has no stat effect: single fire at the WB's 449.999 RPM (`Field_be31b12d`).
The Full Auto branch (object 139) grants `U_WPM_ERG_FullAutoReplaceVSSM_W50` and `U_ATT_VSSM_BaseASVAL`.
The WPM sets auto primary and single alternate (`Class_032c7d25` 2 / [0]) and single 399.999 RPM
(`Class_582cbe36/Field_be31b12d`). The auto rate is the WB's 799.999 (`Field_14c4a054`), and the WB,
WPM and GS bind the same selector key for the L41 recoil and spread overrides. The extra tile is therefore
a mislabelled default-stock entry, with correct stats, not a working second Full Auto. The site matches
the files and offers no separate None choice. [Receipt](../../reference-data/provenance/frosty-2026-11-20-vssm-erg-none-full-auto-label.json).

**Camera recoil bindings on the Interdictor and PP-19 (19 November 2026).** The Interdictor's RO-M 1.75x
(`Attachment_DesertTechHTI_SCP_TrijiconMRO`, selector `U_WPM_SCP_MRO`) has no primary `GCR_01x75_P00`:
`GS_DesertTechHTI` binds it to `U_WPM_SCP_MRO_Tall`, which no Interdictor sight selects. Its PA-SL 2.50x
has no `GCR_*` binding at all; the other 40 sights are bound. On the PP-19 the five `GCR_Magnifier_*`
bindings are keyed on magnifier-compatibility keys none of its sights carry. Operator recordings (one
full-auto magazine per condition, CCO 2.00x with no magnifier, magnifier down, magnifier up, and a PVQ-31
4.00x, PP-19 against the PW5A3; Analyzer `reference-data/provenance/magnifier-view-kick-2026-11-19.json`)
do not settle the view-kick question: zoom-corrected vertical shake with the magnifier up is 1.66 times the
no-magnifier value on the PP-19 and 1.15 times on the PW5A3, while the magnifier-down to no-magnifier
ratio, which should be 1.0, reads 0.67 and 0.70, so take-to-take noise is as large as the difference. The
clips do show one clear difference: with the magnifier up the world view is about 2.0 times the CCO view on
the PW5A3 (same as the PVQ-31) but only 1.5 times on the PP-19, by template match and by the climb to
plateau (256 against 132 px, and 178 against 123 px). The files explain it: `WPM_SCA_Magnifier_1x00` to
`_2x00` (`_Attachments/Magnifier/`) each set a zoom of twice the base sight (`Zoom_02x00_PiP` to
`Zoom_04x00_PiP`, priority 9001) and are selected by the G43 key together with the sight's
`*_MagnifierCompatible` key; the default `WPM_G43Magnifier` needs only the G43 key and sets
`Zoom_03x00_PiP` (priority 123). With no compatibility key in `PP19_Ability`, the PP-19 gets 3.00x on all
eight sights (1.5 times further on a 2.00x sight), and also lacks `WME_HighZoom_Magnifier_P00`. It is the
only weapon offering the G43 without the keys, unchanged from 1.4.2.5 to 2.1.2.0 (Analyzer bug entry 30).
That the higher-priority package wins is inferred, not read from engine code.

### Match Trigger indirect effects (L17, 24 September 2026)

The [raw HK433 trace](../../reference-data/provenance/frosty-2026-09-24-L17-match-trigger-indirect-effects.json)
follows the attachment selector through a local WB target to embedded identifier
`15cff9ff-aab0-4230-9a53-5a2bb1606587`. The same identifier selects two GS effects:
`GBM_NoIncrease_ERG_P00` multiplies IncreasePerShot by zero in all four aim/stance
branches; `GRM_MatchTrigger_ERG_P15` adds 3 to RecoilAmountMultiplierExponent and
stores a 1.728 second-multiply operand on RecoilDecreaseFactor in both aim states.
Exact GRX child/hash pairs name all three targets.

This provides a source path beyond the site noEffect marker. It does not prove
native activation or composition. The description specifies semi-auto, but that
text is not a consumer. The three sibling WB identifiers relate to bipod/mounted
contexts and do not prove a fire-mode condition. Capture M433 with and without
Match Trigger in manually selected semi-auto and automatic control. A candidate
model gives recoil ratio 0.945^3 = 0.843908625, recovery factor 72*1.728 = 124.416
and no added per-shot bloom; minimum spread remains. These are conditional model
predictions, not runtime measurements. No cadence change or game bug is established.

The 25 September capture shows no hip bloom on M433 in semi with or without Match
Trigger. The bare semi baseline already lacks bloom (the L63 semi condition), so the
zero-increase operand cannot be isolated; recoil and recovery remain untested
([capture receipt](../../reference-data/provenance/frosty-2026-09-25-L63-L17-semi-bloom-captures.json)).

The 26 September existing-clip pilot verifies the paired video hashes and near-60 Hz
post-stall timing. The Trigger clip has three post-stall shots, but only two valid
steady event/baseline pairs because the first baseline crosses the recorder stall.
Static-background tracking measures camera/view motion, not isolated weapon recoil.
Without an input trace, established cross-clip framing, known FOV, and evidence for
the live capture build, these clips cannot test the conditional L17 recoil ratio.
This is a capture-sufficiency limit, not a negative finding about Match Trigger;
the L17 prediction remains open. The reticle-gap control differs by one pixel
between direct empty-pixel and prior inner-edge conventions; it is not recoil. See
the [L70 capture-limit receipt](../../reference-data/provenance/frosty-2026-09-26-L70-match-trigger-capture-limit.json).
Source release evidence and the unverified live capture build remain separate.

The [L24 family check](../../reference-data/provenance/frosty-2026-09-24-L24-match-trigger-family.json)
confirms the same exact GBM and GRM targets for all 24 Match Trigger
selections of 24 September (1.4.3.0). The site now lists Match Trigger on 26 weapons,
including the Mk 24 and RSPR; SGX and L110 lost the import at 2.1.1.0
([checklist](../updates/2.1.1.0-checklist.md) U45). The parent fresh-decoded each WB and GS and checked the selector
array, local references, embedded identifier and both GS imports. Source priority
values differ between weapons. Shared targets extend source coverage; they do
not establish universal activation, stacking or a single final multiplier.
Keep the L17 capture requirement and each weapon's base values.

### Compact Handstop utility candidate (L27, 24 September 2026)

The [current CZ3A1 trace](../../reference-data/provenance/frosty-2026-09-24-L27-handstop-boolean-scope.json)
follows the exact progression, Ability action and selector into the shared
Handstop WPM imported by the WB. Its `Class_a00773e3/Field_18774676` is true at
raw offset 216; the same field is false in the base WB at offset 4676. No typed
name or native consumer is established. A different local Burst Mode selector
in the same WB must not be attributed to Handstop.

The mapped description says the attachment permits firing while sprinting.
That is a capture hypothesis, not proof of this field's name. Keep numeric tiers
unchanged. If a controlled capture confirms the utility, consider a utility
indication instead of interpreting the site's noEffect flag as no gameplay effect.

The [L30 owner-registry follow-up](../../reference-data/provenance/frosty-2026-09-24-L30-handstop-registry-scope.json)
checked both non-null registry anchors on that WB owner and their direct linked
groups. They provide no child/hash pair for `18774676`. The boolean remains
unnamed; this negative result does not show that it is unused.

### Indirect fire-mode condition candidate (L31, 24 September 2026)

The [bounded source check](../../reference-data/provenance/frosty-2026-09-24-L31-fire-mode-mask-candidate.json)
confirms Match Trigger value 1 and Burst value 8 in `Class_9dfbb158.Field_1c85cbb1`.
The class adds one uint32 above a GUID-only base. SDK member lists for
`FireModeSpecificModifierUnlock.FireLogicTypesMask` and
`ContextSpecificModifierUnlock.UnlockAssetGuid` fit that structure. Values 1 and 8
also fit bit masks for the SDK single-fire and burst enum positions. These are
independent structural clues, not an exact field-name mapping or native bit test.

The selected VSSM Full Auto WB and WPM contain no instance of this class. Its GS
instead binds the Full Auto selector directly. This control provides no value 4;
it rules out a universal record layout across these three selected paths, not the
candidate mask meaning. Keep the L17 semi/auto capture and existing Burst runtime
limits. No new numeric site change follows from this result.

### A3 Receiver and burst recoil tiers (L59, 24 September 2026)

All 34 site recoil tier values for A3 Receiver and the three burst choices now
have exact source operands ([receipt](../../reference-data/provenance/frosty-2026-09-24-L59-ergo-recoil-tiers.json)).
A site tier value equals an additive operand on `RecoilAmountMultiplierExponent`
or `RecoilDirectionVariationMultiplierExponent`, same sign.

- **A3 Receiver (M16A4):** `GRM_Recoil_ERG_M10` adds −1 to the amount exponent in
  both aim states, matching the site's −1.
- **Burst Training, Burst Mode and GRT-BC Burst Mode:** the effects are bound in
  each GS under the `BurstFireActive` condition token, not the attachment selector
  (as for L13's duration add). `GRM_RecoilConversion_ERG_P10` adds +3 to the
  variation exponent (site +3 on all eight weapons) and −1 to the amount exponent.
  A second effect adds +1 (`GRM_Recoil_ERG_P10`, seven weapons) or +2
  (`GRM_Recoil_ERG_P20`, GRT-BC) to the amount exponent. The sums, 0 and +1,
  equal the site amount tiers.

The site values match only if the game adds these operands; activation and
composition remain unresolved. No numeric change.

### Reverse coverage of recoil and spread effects (L60–L61, 24 September 2026)

L60 listed every recoil, bloom and dispersion effect that a site choice selects
in source and checked whether the site models it
([receipt](../../reference-data/provenance/frosty-2026-09-24-L60-reverse-coverage.json)).
In ERGOS, GRIPS, MUZZLES, LASERS and magazines, every effect is modeled or
already known (Match Trigger, the PP-19 and L115 bugs), except one. Site laser
and grip spread steps sit in per-weapon `frostyModifiers` with the source sign
negated.

The 25 September sweep of sights, barrels, lights and ammo found no new effect
([receipt](../../reference-data/provenance/frosty-2026-09-25-L60-reverse-coverage-remaining.json)).
Sights bind only `GCR_*` camera recoil. Barrel, light and ammo operands all match
the site, apart from ADS idle-recovery offsets (idle state is not modeled). The
Mini Scout penetration −7 is the sum of `GRM_Recoil_AMO_M10` −1 and
`GRM_Recoil_AMO_Bolt_M10` −6. `GS_MiniFix` binds each light selector to two
identical hip modifiers (`GBM_Increase_Hip_S1` and `_A40`). A screen of all GS
files finds same-family double bindings only there. The penetration pair stacks
in game ([bug 13](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_BUGS.md#13-sniper-tungsten-core-recoil-penalties-are-inconsistent)),
so the light pair probably does too, giving 0.444 rather than 0.667. No displayed
value changes: the bloom recovers in about 0.07 s against a 1.27 s shot interval,
and the panel Hipfire factor does not depend on the size of the change.

The exception is the +2 hip dispersion step bound by bipods and grip pods
(`GDM_Array_HipDispersion_BTM_P20`, 142 weapon/choice pairs), which the site
omits. L61 ([receipt](../../reference-data/provenance/frosty-2026-09-24-L61-bipod-hip-dispersion.json))
found it identical to the `_NoBipod` copy that Canted Vertical binds, except one
boolean, `Field_b574fa40` (true on P20). Current EF88 panels show lasers raising
Hipfire from 40 to 47/54/62, while bipod and all grip pods stay at 40. The flagged
step therefore does not apply when the attachment is fitted; it most likely
requires a bipod or deployed state. The site omission matches the panel. Deployed
behavior stays with parked question W1.

### Reverse coverage of handling, velocity and sway (L62, 25 September 2026)

L62 repeated L60 for WME imports and `GID_*` bindings: ADS time, draw/deploy,
sprint recovery, ADS move speed, reload, sway and muzzle velocity
([receipt](../../reference-data/provenance/frosty-2026-09-25-L62-reverse-coverage-handling.json)).
Grips, muzzles, barrels, ergos, magazines and ammo agree with the site throughout.
ADS time keeps the source sign on grips and barrels and is negated on magazines;
draw, sprint and ADS-move shifts are negated everywhere. The only barrel exceptions
are GS-only `GID_ADSTime_BRL` +1 bindings on EF88 Extended, BROD3 Extended and the
VSSM barrels, where the site follows the WB (0). EF88 panels read Mobility 52 for
Basic and 48 for Extended, matching the WB-only index, which supports W2.

Sights carry category-wide effects. Every var_high and thermal optic
on all 56 weapons imports `WME_ADSMoveSpeed_M05` (one ADS-move tier slower; AK205
0.67 → 0.60, Mobility −2). Every iron sight except BROD3 and the six bolt-action
rifles imports `WPM_Sway_IronSights_P05` (weapon and camera sway ×0.666667). Iron
is the site's default sight, so any optic would show +50% weapon sway. Both effects are uniform across their category, so the site applies them (25 September);
confirmed in game the same day: M4A1 menu captures show ADS move 0.82 → 0.75 with
Variable High/Thermal, and M4A1 recordings show reduced iron-sight sway (ratio 0.67)
([captures](../../reference-data/provenance/sight-sway-ads-move-captures-2026-09-25.json)).
BROD 3's missing iron-sight package is bug 16.
The BREN3 `AAM_BREN3` lists one primary `Iron Sights` attachment and a separate
`CantedIronSights` optic accessory. The WSE0231 skin has regular and folded iron-sight
art assets alongside a handguard variant, but no second primary iron-sight attachment
or handguard-specific sway selector appears in the 1.4.3.0 source trace. These model
variants do not change the site's BROD 3 sight effect.

### Selected barrel damage-family check (L68C, 26 September 2026)

The [L68C receipt](../../reference-data/provenance/frosty-2026-09-26-L68C-selected-barrel-damage-families.json)
checks selected Interdictor basic, extended and light barrels, and VSSM regular
and ASM barrels. Nine reused controls pass. The selected-chain check covers 30
captures and 14 selected WPM effect references; all 124 assertions pass. Neither
the tested `Class_b1afeb65/Field_808dd66c` projectile-replacement family nor
`Class_e85fff64/Field_fbfacac9` protection-index family appears in those checked
paths. This is bounded to two families and five choices; it does not rule out
other damage mechanisms or establish runtime activation. Broader L68A/B route
reviews remain partial. Existing barrel handling, recoil and sway were not
re-audited, and no site change is proposed.

### Non-ammo damage, fire-rate and velocity effects (L93, 26 September 2026)

The [L93 receipt](../../reference-data/provenance/frosty-2026-09-26-L93-non-ammo-damage-effect-screen.json)
screens the whole weapon catalog rather than L68's four weapons. The shared
`HeadShotDamage` (protection), `Penetration` and subsonic `MuzzleVelocity`
effects are selected only by `_Ammo` parts. Barrel `WME_MuzzleVelocity_P05`/`M05`
(1.25/0.8) match the site's barrel `velMult`. The 33 inline projectile-replacement
and protection-index objects in 20 weapon bodies all sit on single-player owner
selectors (`7672760d` Player, `6d45cd64` Enemy, `e67ab0f5` Squad) that swap in
`PD_SP_*` bullets, so they are out of scope.

The one non-ammo, non-velocity hit is the P90 Heavy Recoil Spring
(`WME_Firerate900_M10`: RateOfFire 800, single 400). It does have an ability
branch: `P90_Ability` SC_Ergonomic entry → `U_PRG_P90_Improved_Recoil_Spring_Base_900`
→ `U_WPM_ERG_HeavyRecoilSpring900_W10`. No `Attachment_P90_ERG_*` asset or English string
references it, and the 7 September menu shows 900 RPM for every USG-90 ergo
choice (None, Improved Mag Catch, Aftermarket Buffer). Keep the site's 899.999
RPM and ergo list. The operator treats it as a probable in-development
attachment whose values may change before any release; do not pursue it
unless it appears in a live menu. No non-ammo attachment selects an unmodeled multiplayer
damage, penetration, fire-rate or velocity effect.

### M4A1 M320 HE/AT serialized source profile (L71, 26 September 2026)

The [L71 receipt](../../reference-data/provenance/frosty-2026-09-26-L71-m320-he-at-source-profile.json)
records ordinary M4A1 HE and AT selector paths. The HE projectile stores
`InitialSpeed=250` and `TimeToLive=15`. L71B joins projectile object 1 to its
serialized Explosion object 7 (`Class_9966532d`), with `BlastDamage=120` and
`DamageMultiplier=1`; its layout remains ambiguous. L71C finds seven common
effect-class signatures and two AT-only classes, including a sound reference
and unnamed fields. This is source structure only: it does not establish
effective launch speed, HE/AT damage equivalence, native precedence or runtime
behavior. The separate [L75 receipt](../../reference-data/provenance/frosty-2026-09-26-L75-m320-explosion-naming-limit.json)
records the bounded field-naming result below.

### M320 HE Explosion field-naming limit (L75, 26 September 2026)

The `BlastDamage` hash/value control reproduces on the actual M320 owner. In
the pinned `GRX_Gadgets_Glacier` capture, two other hashes have 24 exact name
pairs each (`BlastRadius` and `ShockwaveRadius`), all on non-M320 anchors. No
paired owner body matches the pinned Head and descriptor, so L75 does not
independently transfer either name to M320. Those two mappings already appear in
`FIELD_MAP.md`; L75 did not discover them. The third tested hash has no pair in
this registry and remains unnamed. No units, falloff relationship, runtime
effect or site value is established.

### M4A1 M320 HE firing inputs and capture feasibility (L76/L76B, 26 September 2026)

The [L76 receipt](../../reference-data/provenance/frosty-2026-09-26-L76-m320-he-firing-inputs.json)
records the selected ordinary M4A1 firing record's `Shot.InitialSpeed` as
`[0, 0, 63]`; its object and FireLogic layouts remain ambiguous. The primary
M4A1 control names `Shot.InitialSpeed.z` at 590, matching the current site
bullet velocity. The stored projectile value 250 and TTL 15 are separate. The
FireLogic value 0 is labelled single only by `FIELD_MAP`; stored rates are
100/550/-1. One reload row and three phase values are recorded, but reload
activation, cadence, launch precedence and phase composition remain unresolved.

The [L76B receipt](../../reference-data/provenance/frosty-2026-09-26-L76B-m320-he-capture-feasibility.json)
contains arithmetic only. If 63 and 250 are treated as m/s under its explicit
stationary, no-drag, 60 fps and ±2-frame transit-duration assumptions, the 20 m
intervals do not overlap; the minimum gap is 10.229 frames with the 0–5°
launch-angle sensitivity included. Capture endpoint errors must be measured and
bounded to support that duration uncertainty. This does not identify the active
native speed, establish units, or promise that the launch and collision events
are observable in a live capture.

### M4A1 M320 thermobaric Explosion fields (L78, 26 September 2026)

The [L78 receipt](../../reference-data/provenance/frosty-2026-09-26-L78-m320tb-explosion-profile.json)
records the ordinary M4A1 selector-to-`WPM_UBL_M320TB` route and its selected
projectile's `Class_9966532d` Explosion owner. Direct registry associations name
local `BlastDamage=30` (registry value 50) and `DamageMultiplier=1` (registry
value 1). The M4A1 HE control reproduces at 120/1. The part-to-effect hop is a
decoded-path assertion without raw pointer bytes in the reused receipt. These
serialized values do not establish precedence, runtime activation, total damage,
or blast/burn behavior; no site value change is proposed.
The [L79 receipt](../../reference-data/provenance/frosty-2026-09-26-L79-m320-explosion-name-limits.json)
records the passing HE `BlastDamage=120` control and zero pairs for
`Field_0df20cb3` and `Field_920ff0be` in one pinned `GRX_Gadgets` scan (1,618
anchors, 5,726 entries). The ambiguous TB Explosion owner has raw pointers to
`Class_afbfd124` and `Class_920ff0be`; names, curve units, equations and runtime behavior remain unresolved.

### M320 HE/TB ShockwaveDamage local fields (L85, 26 September 2026)

The [L85 receipt](../../reference-data/provenance/frosty-2026-09-26-L85-m320-shockwave-input.json) records existing FIELD_MAP.md member `Field_3ef01f58` as FLOAT32 `1.0` on the selected HE and TB Explosion owners, raw-checked at offsets 1776 and 1824 as `0000803f`. The name already maps to `ShockwaveDamage` on `Class_9966532d`; it is not a new same-owner name association. Each exact GRX_Gadgets owner anchor has seven child/hash pairs and no pair for this hash. Both layouts remain ambiguous. This bounded local result supplies no global name-absence claim, directly paired registry value, extra-damage/addition equation, precedence, activation, composition, or native behavior; the prior TB part/effect hop has no independent raw-pointer check. No current primary defect, numeric site change, or capture is proposed.

### M4A1 M26/M320 HE secondary spread roots and Shot inputs (L86/L87, 26 September 2026)

The [L86/L87 receipt](../../reference-data/provenance/frosty-2026-09-26-L86-L87-secondary-spread-protection.json) records exact direct-index links from M4A1 GS to the pinned HDA_Weapons and ZDA_Moving_Weapons roots. The captured index contains 63 caller files and 126 direct sites; caller bodies were not expanded. Raw checks show both selected secondary GS owners have null words at both root fields, and the exact incoming index has no direct rows for either owner. This does not establish native nonuse, fallback, effective association or precedence.

The same receipt records the named DP12 Shot index control and matching root/Shot descriptor identities for the selected M26DB and M320 HE owners. Their signed INT32 values are 0 and -1 at offsets 1168 and 592. The inspected direct Shot registry references are null; no target-local Shot name anchor was established. The control name transfers by exact descriptor identity, but no target-local name, table mapping, numeric meaning or runtime behavior is claimed. No site change follows.

### Ordinary M26DB and M320 HE configured ammunition counts (L88, 26 September 2026)

The [L88 receipt](../../reference-data/provenance/frosty-2026-09-26-L88-m26-m320-configured-ammo-counts.json) records the DP12_WB known-answer control and matching root/Ammo descriptor identities for the ordinary selected M26DB and M320 HE owners. The configured counts are M26DB capacity 5 and magazines 2; M320 HE capacity 1 and magazines 2. Names use the accepted L37 control/field basis; cached decodes agree with the raw words, while both nested Ammo layouts remain ambiguous.

These serialized values are possible inputs for an optional secondary display profile only. The Analyzer has no secondary selector. Runtime activation, composition, native magazine behavior, loaded/chamber/reserve totals, and primary-count behavior remain unestablished. No site change follows.

### M4A1 ordinary M26DB secondary source profile (L73, 26 September 2026)

The [L73 receipt](../../reference-data/provenance/frosty-2026-09-26-L73-m26db-source-profile.json)
records the ordinary M4A1 `WPM_UBL_M26DB` internal M26 buckshot base and
Dragon's Breath replacement-projectile paths. These are profiles inside the
package, not necessarily separate menu choices. Both exact projectile owners
have four matching FLOAT32 hashes. The M4A1 owner control associates them with
`StartDamage`, `EndDamage`, `DamageFalloffStartDistance` and
`DamageFalloffEndDistance`. Their stored values, in that order, are 8.4, 2, 6
and 25 on the base profile, and 5, 2.5, 5 and 15 on Dragon's Breath. Both
curve pointers are raw-null.

The [L73 child GUID receipt](../../reference-data/provenance/frosty-2026-09-26-L73-registry-child-guid-reporting-correction.json)
records the four exported child GUIDs of the M4A1 registry control; the supported names and values are unchanged.

These source names and values do not establish native scalar fallback or curve
precedence. No distance units are established. The [L73D receipt](../../reference-data/provenance/frosty-2026-09-26-L73D-ecr-m26-incendiary-naming-limit.json)
bounds three ECR_M26Incendiary hashes to one pinned `GRX_Gadgets` route; none has
a pair there after the positive `BlastDamage=120` control. This does not establish
global name absence or field meaning. No direct hit operation, burn behavior,
duration, tick rate or site change is established. Keep the M26 profiles separate
from M4A1 rifle-primary damage.

The [L77/L77B timing receipt](../../reference-data/provenance/frosty-2026-09-26-L77-m26db-secondary-timing.json) records two prior-name-basis fire-logic rate fields at 1799.999 RPM and a conditional 88.078 RPM result from applying the existing full-cycle formula to the exact matched nested bolt descriptor. Its one reload-info row has prior-name-basis `ReloadSpeed=1` and `ReloadTimeBulletsLeft=3`; this bounded result assigns no names to the other row members and does not establish native mode, completion, ADS overlap, reload selection, or a separate runtime profile.

### M4A1 M26DB secondary trajectory inputs (L80, 26 September 2026)

The [L80 receipt](../../reference-data/provenance/frosty-2026-09-26-L80-m26db-trajectory-inputs.json) records the selected inline `WPM_UBL_M26DB` `Shot.InitialSpeed=[0,0,400]` vector and two internal projectile profiles, each with `InitialSpeed=350`, `Gravity=-9.8100004196167` and `Drag=0`. Their `TimeToLive` values are 0.5 for M26Mass and 0.10000000149011612 for Dragonbreath. The inline firing vector and projectile speeds are separate serialized inputs; the two profiles are not asserted to be separate menu choices. Both projectile layouts and the firing-object layout remain ambiguous. Native activation, effective launch-speed composition, units, trajectory, range and expiry remain unresolved. This is optional secondary trajectory evidence only; no primary correction, numeric implementation or capture is proposed.

### M4A1 M26/M320 HE selected secondary recoil inputs (L81, 26 September 2026)

The [L81 receipt](../../reference-data/provenance/frosty-2026-09-26-L81-secondary-recoil-inputs.json) records raw-checked hip/ADS recoil inputs for the ordinary selected M26DB and M320 HE GunSway owners. Their exact root and nested descriptors match the M4A1 control; the seven field names follow prior `FIELD_MAP/source-recoil` evidence. M26 amount/direction/variation are 3/-10/12 for both aims. M320 HE stores amount 5 hip and 2 ADS, with direction and variation zero; multipliers are 1 and exponents are 0. Both target decoder `layoutAmbiguous` flags remain. Saved WPM imports resolve to the exact object GUIDs, but their pointer bytes were not checked. These are possible optional secondary inputs only: units, native activation/composition and final recoil remain unresolved. The rifle-primary model is not shown wrong; no numeric implementation or capture is proposed.

### M4A1 M26/M320 HE selected secondary spread inputs (L82/L84, 26 September 2026)

The [L82/L84 receipt](../../reference-data/provenance/frosty-2026-09-26-L82-L84-secondary-spread-inputs.json) records UINT32 zero in both selected GS HDA and moving-ZDA selectors. The common-table candidate association gives HDA row 0 candidates 7.400000095 (hip standing) and 9.25 (hip moving), and moving-ZDA row 0 candidate 0.680000007 (ADS moving). Stationary hip/ADS IncreasePerShot is 1.0/1.0 for M26DB and 0.5/0.5 for M320 HE. Local MinAngle/MaxAngle pairs in rows 0/1/9/10 are M26DB 1.5/1.5, 2/2, 0.5/0.5, 1.2/1.2; M320 HE 1/7, 1.5/7, 0.1/0.3, 0.3/0.7. The common-table candidates and local arrays are separate optional secondary inputs. The common HDA hip-minimum candidate 7.400000095 exceeds the local hip MaxAngle 1.5 for M26DB and 7 for M320 HE. This conflict does not establish precedence or effective spread. No direct GS-to-table import, native consumer, activation, composition or effective range is established. The selected WPM imports retain rawPointerByteCheck=false and both target layouts remain ambiguous. The optional-feature classification comes from the Astra code review; no primary-weapon defect or numeric site change is proposed.

The [L83 receipt](../../reference-data/provenance/frosty-2026-09-26-L83-secondary-recoil-recovery.json) records zero `RecoilDuration` in both aims for the selected M26 and M320 HE owners. M26 factor/exponent/time-exponent/offset are 70/0.6/3/0.001; M320 HE values are 3.6/0.8/2/0.001. Names use the prior `FIELD_MAP`/L13 basis and exact L81 descriptor match. Zero duration does not establish an instantaneous impulse, disablement, inheritance, fallback, or native timing; these remain optional secondary source inputs only.

### Legacy parts in KORD 6P67 and M250 blueprints (L64, 25 September 2026)

The WB part lists of these two weapons, and no others, import
`Game/KingstonLegacy/Mica` attachment parts
([receipt](../../reference-data/provenance/frosty-2026-09-25-L64-legacy-wb-parts.json)).
`WM_Foregrip` is keyed to the current Classic Vertical selector and holds 0.85/0.85
and 1.15/1.15 in `Class_d209d775` and `Class_be3e57cd`. `WM_Bipod` holds 0.75/1.25
under a key no current choice uses; the other legacy parts are empty. Neither class
occurs in any current asset, and the registry names none of their fields. No effect
or site change follows; reopen only with a consumer for either class.


The [L41 raw check](../../reference-data/provenance/frosty-2026-09-24-L41-vssm-selected-operands.json)
resolves the Full Auto selector to its GBM/GRM objects and matches ten dispersion,
two recoil-variation and four recovery operands to the existing Folding Stock
values. Recovery factor 76 and exponent 1.24 are enabled in both aim states.
Native evaluation and timing remain unresolved, so the existing assumption note
stays valid; the GRM layout warning is retained. No new capture is proposed.

## Current ammo modifier and point audit (1 October 2026)

This audit uses **1.4.3.5 / Head 4909002**, descriptor `4c28ad65...`, and
register assumption A01. Earlier identities retain their original Head and carry
forward by equal raw hashes. L589-L590 completed current typed raw selection
joins for all 328 choices: Attachment/progression, root-listed Ability branch and
action, exact selector GUID, WB modifier/effect lists, and GS condition/binding.
The controls passed before extraction. One missing M45A1 Blacklight import was
captured by the shared safe-capture script; the build manifest verification passed.

- [Recoil/spread, L589-L590](../../reference-data/provenance/frosty-2026-10-01-site-audit-ammo-recoil-spread.json): 186 selected operand comparisons match. 74 stored leaves were compared. Complete bounded graph checks also compare absent named owners with site consumer defaults. Source shotgun hip step +9 maps to site -9. Recoil amount and direction-variation exponent fields remain distinct. Slugs ADS spread increment 0.05 has no qualified source receiver/control; no lead.
- [Type modifiers](../../reference-data/provenance/frosty-2026-10-01-site-audit-ammo-type-modifiers.json): 120 selected operand comparisons are exact and 31 are float32 precision only, counted under L107 without a proposal. All offered Frangible and Flechette regeneration additions, Lightweight movement shifts, and Subsonic spotting factors now have complete selected joins. World and minimap factors are compared as products of separate selected operands.
- [Points and identities, L586-L587](../../reference-data/provenance/frosty-2026-09-30-site-audit-ammo-points-availability.json): all 328 point costs match exact current uint32 reads. The descriptor decoder's `layoutAmbiguous` flag is retained. Game menu availability and default selection have no qualified source route/control; no lead.
- [Per-class collateral tables](../../reference-data/provenance/frosty-2026-09-30-site-audit-ammo-class-tables.json): all 77 fallback leaves are inactive for the 328 current selections, which use per-weapon overrides. Native fallback origin is not established; no lead.

All 328 choices have complete bounded selected graphs. 137 choices contain
no named recoil/spread, ADS movement, regeneration-delay or spotting owner in
that graph. This establishes configured absence only. It does not establish
native runtime zero, activation, global default conditions or composition.
Sniper Tungsten exceptions and sidearm Subsonic omission retain
ATTACHMENT_BUGS.md entry 13 and former entry 5 (removed 14 October). The older 30 September receipts remain frozen;
the two new family receipts supersede their partial modifier coverage.
No new non-precision value mismatch was found. No Analyzer change is proposed.

## Patch-note coverage questions (1 October 2026)

[Coverage receipt](../../reference-data/provenance/frosty-2026-10-01-patch-notes-coverage.json). L743 separates attachment weight from cost, sway and ADS handling. EA announces a weight exchange/corrected descriptions without numeric operands; existing L115 choice identities and 25/30-point costs do not establish weight. L744 asks for exact functional-package fitted selections and remaining budget; predict 100 minus summed selected costs when the exact package chain is joined. Both remain source questions, not applied Analyzer changes.

All 153 official sources were read; the final coverage files preserve item-level mappings and release state. Only current released questions were ranked. No new recording, native execution claim or site edit.

<!-- L901-attachment-ui:start -->
## Player-facing attachment, ammo and optic text (L901)

[L901](../../reference-data/provenance/frosty-2026-10-01-L901-attachment-ui-census.json) retains current text and exact local pointer/import evidence for all 1,003 UI AD assets. Fifty-seven missing IDs remain visible. The 233 nonempty metadata arrays are retained with target objects and raw checks, but their effect/pro-con roles are not inferred from field names. A metadata statement or image link does not establish the selected gameplay modifier. Exact selection joins continue in L903; existing reviewed bug behavior remains unchanged.
<!-- L901-attachment-ui:end -->

<!-- L903-selection-edges:start -->
## UI selection identity limit (L903)

[L903](../../reference-data/provenance/frosty-2026-10-01-L903-ui-selection-edges.json) verifies 5,303 AAM-to-AD edges across path-corresponding candidates for 63 weapons. It does not prove the native scalar-key/property receiver from the selected attachment to those records. Exact text pointers and imports establish description storage, while old name-based joins remain candidate context. No negative native-effect conclusion follows from the direct-root check.
<!-- L903-selection-edges:end -->

<!-- native-semantics:L1003:start -->
## Current resource reader controls (L1003)

Two current Emitter bodies, one AtlasTexture body and one MeshSet body pass identity, size and Head controls. Eight fresh reads cover body prefixes and exact derived copies of captured metadata. The metadata files are not resource body headers. Emitter size minus metadata first word is 28 in both samples; the sole MeshSet sample gives 64. Atlas metadata version 3 and body size 92 agree with the retained source path. These are structural controls and correlations. No independently confirmed current semantic input/output control or held-out body validates these grammars. No resource reader or atlas meaning is promoted.

Evidence: [receipt](../../reference-data/provenance/frosty-2026-10-01-L1003-resource-grammar-qualification.json). Known-answer source controls and parent raw re-reads pass. Native semantics remain separate from serialized facts.
<!-- native-semantics:L1003:end -->

<!-- L906-statement-comparisons:start -->
## Player-facing quantities and intended effects (L906)

[L906](../../reference-data/provenance/frosty-2026-10-01-L906-attachment-ui-statements.json) changes method from graph expansion to exact localization-ID references and established source domains. It retains all 2,317 AD text occurrences and classifies 415 numerical tokens across 396 occurrences and 107 IDs. Thirteen tokens match exact site tooltip text references; 402 remain unmapped to a qualified source/site quantity. No source conflict or source-only scalar match is inferred from equal names, values or field hashes.

The tokens are 232 nominal capacities, 111 nominal zoom values, 61 angles, four burst counts, three lengths, two model identifiers and two shot-size identifiers. The census finds no displayed percentage or timing effect quantity in those strings. A nominal magazine title remains separate from chamber-inclusive source capacity; a nominal optic title remains separate from selected optical FOV/PiP precedence. Angle and length labels are not assigned recoil or dispersion units.

The qualitative index covers recoil, spread, handling, ADS, sprint recovery, reload, zoom, sway, velocity, spotting and capacity. It retains all 17 reviewed attachment-bug overview rows with their original confirmed, suspected, source-inconsistency or corrected-interpretation boundaries. Intended text does not override recorded actual bindings or observations. Existing bug models remain applicable; this pass supplies no new scalar implementation proposal. Its controls, occurrence/token coverage and parent raw reread pass. Selected UI/gameplay receiver limits remain explicit in L903.
<!-- L906-statement-comparisons:end -->

<!-- native-semantics:L1007:start -->
### Emitter input-schema reader boundary (L1007)

The two retained current volume-light emitter prefixes were tested against exact authored owner identifier arrays. Source/resource identities and consequential raw bytes pass the structural control. Apparent record counts at offset 4 and hash/packed-word pairs from offset 8 remain a candidate grammar. Three authored candidate IDs do not occur in those candidate tables, but no complete authored input count/type contract is established. This comparison does not establish a semantic negative or a complete resource reader. Input-table roles, offsets and emitter operation meanings stay unresolved. No further capture or widening was used. See the [receipt](../../reference-data/provenance/frosty-2026-10-01-L1007-emitter-input-schema-control.json).
<!-- native-semantics:L1007:end -->

<!-- native-semantics:L1008:start -->
### UI choice/value enum boundary (L1008)

The final enum method tests exact retained UI choice/value bindings. Current widget-to-zeroing DBD pointers, exported GUIDs and local keys pass the source identity control. The selected enum 536 UI array is empty, and its retained UI text list has zero records. Five selected spotting reset entries store exact INT32 values 0, 0 and 31; they are not established named enum choices. No complete named UI choice/value mapping exists in the inspected selected artifacts. This scoped limit does not establish absence elsewhere. Missing contracts and exact reopen conditions are in the two result rows. No zeroing or spotting enum meaning is promoted. See the [receipt](../../reference-data/provenance/frosty-2026-10-01-L1008-ui-enum-binding-control.json).
<!-- native-semantics:L1008:end -->

<!-- L907-source-boundaries:start -->
## UI frontier completion and remaining source limits (L907)

[L907](../../reference-data/provenance/frosty-2026-10-01-L907-weapons-ui-frontier-census.json) completes the available metadata/statement frontier. All 1,003 AD owners, their 2,317 text occurrences, 233 nonempty candidate effect/pro-con arrays and the exact extra MG5 iron-sight metadata target have dispositions. The current seven bar delegate resource bodies are verified, but no selected native UI/gameplay receiver or new operand-role control is established.

Intended recoil, spread, handling, ADS, sprint recovery, reload and optic statements stay separate from actual bindings and the existing reviewed bug models. The statement index preserves all 17 prior bug overview rows and their confirmed/suspected/source-inconsistency/corrected-interpretation scopes. No new scalar site proposal is qualified. Reopen exact effects only when the named dead-end condition supplies a same-owner receiver, arithmetic or operand-role control. No underbarrel, gadget, vehicle or soldier perk-display finding is added.
<!-- L907-source-boundaries:end -->

## Sibling-outlier review on 2.1.2.5 (L4084, L4093, 29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4093-sibling-outlier-review.json). The census script flags every member of an attachment or ammo family that lacks an effect, cost or step its siblings share. On the current site data it flags 99 groups: 59 follow a rule, 34 are already documented, 5 items are unexplained. No reviewed site value differs from the 2.1.2.5 raw files.

- **Weak bug candidate - NSW4 20 Rnd Fast:** `GS_Devgru` does not bind the selector `U_WPM_MAG_020Cpt1_556_W05` that `GS_M4A1` and `GS_SCARSC` bind twice each, so the magazine's gun-sway handling effect is absent on the NSW4 (the 25-round Compact2 is bound). Same class of omission as the L115 Standard Suppressor. The game text says only "improves handling", so intent is unproven. **Operator stat panel, 29 November:** the NSW4 20 Rnd Fast shows ADS 200 to 167 ms, ADS move x0.67 to x0.82, Mobility 60 to 68 and reload 2.367 to 2.095 s, the same ADS time as the M4A1's. The displayed handling comes from the WB side and is present; the missing binding is on the gun-sway side, which the panel does not show (as with the VSSM barrel, W2). It stays a stored outlier, not a bug-list row. The site's sim gives the same values for both magazines on its default build (ADS 200.0 and 166.7 ms, ADS move 0.67 and 0.825, sprint recovery 133.3 ms, reload 2.367 and 2.095 s, recoil 0.753 / 27.5, 654.5 RPM, 313 m/s); the Mobility score (60 and 68 in game) was not computed.
- **Stored cost outliers, intent unknown** (site equals raw): RPK-74M 60 Rnd 20 (RPKM 60 Rnd is 30), PP-19 53 Rnd drum 45, ELR-40 5 Rnd 10 with a reload step and no sprint or deploy steps, UMG-40 25 Rnd 10.
- Re-run the census script (run folder `2026-11-29-reopen-sweep/L4093`) after an update that adds weapons or attachments.

## Switched-off and unlisted weapon options on 2.1.2.5 (L4097, 29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4097-kill-switches-and-sway-archetypes.json). Census of 39 kill-switch registries against the equipment lists: 6,322 weapon option records, 5,854 offered, 37 blocked by a switch, 307 absent from the equipment list with the switch false, 11 without an ability branch. A stored true means switched off. Stored state only; the server can override it.

- **Switched off (37, all on site weapons):** Subsonic Frangible on 15 weapons (M417 A2, SOR-300SC, SG 553R, ES 5.7, GGH-22, P18, SCW-10, APDW, PW5A3, SGX, P90, PP-19, CZ3A1, UMG-40, KV9); FML thermal on seven sidearms; BROD 3 Cryo barrel (the other 20 weapons' rows are false); PP-19 25 Rnd and RS Micro Tactical muzzle; GRT-CPS Burst Training; recoil buffers on the M250 and M1014; ES 5.7 quickdraw; ELR-40 M50 muzzle; two SV-98 muzzles; a Zenitco RK2 grip on BROD 3, DRS-IAR and NSW4; two GGH-22 barrels. Slot, cost and bound effects are in the run folder's `l4097-killswitches.json`.
- **Unlisted, not switched off:** M4A1 plain `ERG_Magwell` (branch present, cost 0, absent from the equipment list); KSG has no equipment file and no registry rows.
- **Since 2.1.1.0:** switch lifted on 50 records (49 `BTM_DDVertical`, the site's Rubberized Vertical, and the M357 Trait Match Trigger); set on one (NSW4 Zenitco RK2). Newly not offered: ELR-40 DLC Bolt, DRS-IAR Ballistic Tip.
- **Site tooling:** the availability checker reads only `Common/.../Killswitches` and misses the `Game/GlacierGranite` and `Game/GlacierMP` registries. The only offered record not on the site is the VSSM `ERG_None` tile.

## Sway archetypes: per-weapon base sway is a class multiplier pair (L4097, 29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4097-kill-switches-and-sway-archetypes.json). No absolute sway amplitude or period is stored in any GS or WB file, and the labelled registry rows ("ZL2 Sway: Aim +x, Camera -y, Pivot -z") are designer labels on canted-sight modifiers whose numbers do not equal the stored operands. What is stored per weapon is one of five `WPM_Sway_Archetype_1..5` packages, imported by 67 of 68 weapons (the AK-205's file has none):

| Archetype | First / second multiplier | Weapons |
|---|---|---|
| 1 | 1.0905 / 0.8409 | 7 LMGs |
| 2 | 1.0443 / 0.9170 | 4 LMGs, 3 sniper rifles, 1 DMR |
| 3 | 1.0 / 1.0 | 11 assault rifles, 4 shotguns, 3 sniper rifles, 2 DMRs |
| 4 | 0.9576 / 1.0905 | 10 carbines, 3 DMRs, 1 sniper rifle |
| 5 | 0.9170 / 1.1892 | 11 SMGs, 7 sidearms |

The first multiplier reads as amplitude and the second as frequency (inference from field order and the inverse pattern). Also stored: iron sights x0.6667, the sniper penalty x2.25 that the Recon trait cancels (x0.4444), and 150 local canted and zoom effects. Units and composition are unread. The site shows sway only as attachment chips; the archetype pair would be a per-weapon base factor.

## L4130 - 2.1.3.0 follow-ups: record keys, shared unlocks, glint priority (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4130-update-follow-ups.json). The glint bullet is superseded by L4129 below; gadget and interface items are in `GADGETS.md` and `OPEN_QUESTIONS.md`.

Read from the 2.1.3.0 raw files after the update run (decodes in
`reports\weapon-analyzer-research\2026-12-08-update-2130\K-review\work`).

- **AAM record class.** The 32 Underslung Mount records are `Class_7f133c7b` since 2.1.3.0 (same
  GUIDs, fields and descriptor as before); every other record with a label is `Class_ccf7da47`
  (6,876). A reader that selects `Class_ccf7da47` only drops them. The site tooltip generator,
  this repo's copy and update reader C now read both.
- **AAM record keys (`Field_1636b8bd`).** Three keys per record (seven on the Underslung Mount
  records). They occur in no other captured file (30,102 raw files scanned), are not
  `Field_de6f63b3` ids, and their order rotates between builds with no meaning. 68 pairs of
  records in one file share a key set and always the same in-game name, with one exception:
  on the M39 EMR a leftover record with descriptor `AD_NX8_1` (S-VPS 6.00x) is now labelled
  "M39EMR - SCP - NX8-4" and carries the key set of the real NFX 8.00x record (`AD_NX8_4`). In
  2.1.2.5 it was labelled "M39EMR - SCP - M27IAR - NX8-4" and had two keys of its own. The
  S-VPS 6.00x the rifle offers has its own record ("M39EMR - SCP - NX8-1") with its own keys,
  so the risk is only that the NFX 8.00x resolves to the leftover and shows the S-VPS name.
  The keys are not GUID hashes or name hashes (DJB-xor and FNV-1 over 611,975 GUID strings and
  142,298 names: none resolved), so what selects a record is unknown; no stat is involved.
  **Checked in game 8 December 2026** (operator, M39 EMR scope list): the NFX 8.00x shows as
  "NFX 8.00x", so the leftover record is not the one the menu resolves.
- **One unlock, several packages.** `WPM_MAG_Fast_W10` and `WPM_MAG_Fast_Ultimax_W10` both answer
  to `U_WPM_MAG_Fast_W10` (`Field_819acc98`); the weapon's `_WB` part list decides which one a
  weapon has. `Ultimax_WB` lists only the Ultimax package, which has no reload effect, so the
  KTS100 MK8 60-round "fast" magazine (in game "60 AGIL") has none. Count reach from the `_WB`
  lists, not from the unlock name.
- **PP-19 magazines.** Six are in `Equipment_PP19`; the 25-round one (`U_PRG_PP19_MAG_Compact1`)
  has its kill switch stored `true` in `KST_CH1_S3_Weapons`, so five are offered.
- **Scope glint priority.** Glint is set by `Class_acc96a6e` modifiers with a priority
  (`Field_3f680d24`): AG Coating on six bolt-action rifles -1, on the ELR-40 2, the ELR-40
  Single Shot magazine 1, and `WPM_NoScopeGlint` (unlock `U_WPM_IronSights`, in the seven
  bolt-action `_WB` files) 10 since 2.1.3.0, -1 before. If the higher priority wins (assumed),
  iron sights now always suppress glint where a tie or the ELR-40 modifiers could win before.

## L4129 - Scope glint: lens-flare data, AG Coating and the modifier priority (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4129-scope-glint-lens-flare.json). The 15 `Common/FX/Weapons/LensFlareData` files were captured on 2.1.3.0 (`builds/2.1.3.0/reports/lens-flare-data-2026-12-08`).

- **Glint belongs to the weapon, not the scope.** Only the seven bolt-action rifles hold a default lens-flare file (in the main weapon component, `Class_542ac52c` `Field_d9effc5c`). No other weapon has one, whatever scope it carries, all seven DMRs included. The SVK-8.6 file does name the M2010 ESR flare, but only inside a package that also selects `PD_SP_Enemy_.338LapuaMagnum_Semi` under the single-player enemy unlock: that is the campaign enemy sniper, not a multiplayer glint . The flare objects embedded in 52 weapon files are taclight flares.
- **The Interdictor already uses its AG file.** `DesertTechHTI_WB` imports `WeaponLensFlareData_DesertTechHTI_AG`, the file its AG Coating selects, and no plain Interdictor flare file exists. By the files AG Coating changes nothing on the Interdictor, which always shows the small glint (candidate game bug or deliberate; not checked in game). No plain Interdictor flare file exists in any of the seven retained catalogs (1.4.2.5 to 2.1.3.0), so this is not new. A scan of every weapon for attachment modifiers that select the asset the weapon already uses (2,331 comparable aim-level and lens-flare pairs) finds this one case only.
- **Glint is a lens-flare file chosen by a modifier.** `Class_acc96a6e` objects carry a priority and point at a `WeaponLensFlareData_*` file. Ten exist: AG Coating on seven rifles, the ELR-40 Single Shot magazine, the iron-sight package `WPM_NoScopeGlint`, and the single-player enemy package in the SVK-8.6 weapon file.
- **All sniper flares are the same.** The ELR-40, M2010 ESR, L115, PSR and SV-98 files have no differing value: four sprites of 0.015 x 0.015, 0.03 x 0.015, 0.06 x 0.015 and 0.06 x 0.06. The Mini Scout has the first three.
- **AG Coating halves the sprites.** Each `_AG` file differs only in sprite size: 0.007 x 0.007, 0.015 x 0.01, 0.03 x 0.01, 0.03 x 0.03 (about half in each dimension, a quarter to a third of the area). No distance or brightness value differs. The effect is identical on all seven rifles.
- **The game text says "cone"; the files change size.** The coating is described as reducing the "visible cone of scope glint". Each sprite also carries eight four-number curves and two distance values of 1000 (unnamed; by the usual lens-flare layout they would be size and alpha curves against angle, screen position and occlusion). None of them differs between a rifle's plain and `_AG` file, so by the stored data the angle from which glint shows is the same with the coating and only the sprite is smaller. The site chip already says only the direction is modelled. Not checked in game.
- **The ELR-40 Single Shot magazine does not change the glint.** Its `CDX40_API` file equals the plain ELR-40 file. It only takes part in the priority order.
- **Iron sights and the 2.1.3.0 change.** `WPM_NoScopeGlint` selects an empty flare file. Its priority went from -1 to 10. Before, the Single Shot magazine (priority 1) outranked it, so by the stored order an ELR-40 with iron sights and that magazine kept its glint; now iron sights outrank every other glint modifier (AG Coating -1, ELR-40 AG Coating 2).
- **Priority convention.** Defaults carry -1 and overrides that must win carry large numbers (magnifier zoom 9001, canted reflex zoom 123, Single Shot reload override 9999). Higher-priority-wins fits every case; the resolver itself is not decoded, and none of this is checked in game.

## L4131 - Thermal optics: stored picture settings compared (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4131-thermal-optic-settings.json). Rendering values only; no stat.

- **Where they live.** Each optic has a `VE_*` file (69 under `Common/Hardware/Weapons`). Its components list in plain text the setting names they override (`Field_0bd67ec6`), which lets some hashed fields be paired with names by inference.
- **1.00x Thermal equals the 2.50x.** Their thermal and colour values are the same; they differ only in the punch-hole offset. That offset is the one thing 2.1.3.0 changed on the 1.00x Thermal (5 to -2 mm).
- **TH-RDS is the outlier.** Its thermal view has a temperature floor of 45 against -50 on the others, ambient 45 against 15, background blend 0.75 against 0.256, a different mapping technique and its own colour map: it shows only hot things over a mostly visible background, which fits a hybrid sight.
- **5.00x thermal.** Range 0 to 200 against -50 to 300, and the only one with lens distortion.
- **Names are not hashes of the field ids** (30 names tried), so the pairing above is by elimination and marked as such in the receipt.

## L4132 - Kill-switch tables on 2.1.3.0: the 1.00x Thermal ships switched off (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4132-kill-switch-diff-fml19.json). All `KST_*` tables of 2.1.2.5 and 2.1.3.0 compared row by row (8,797 against 8,935 rows).

- **The FML19 scope ("Thermal 1.00x") is in the files but switched off.** 2.1.3.0 extends it from seven sidearms to 70 weapons (63 new rows) and adds a canted version on 61 (not the seven sidearms, the KSG or `MSBSGROTCPS`, site id `grtcps`). Every one of the 131 rows is stored true (switched off) in `KST_CH2_S1_Weapons`. The equipment lists already import the records, at 25 points each, so a server-side switch can release it without a client update.
- **What it carries.** 1.00x aim, the thermal picture of L4131, and `WME_ADSMoveSpeed_M05`, the aim-walking penalty the 2.50x thermal has and the TH-RDS does not.
- **Nothing else changed state.** No existing weapon option was switched on or off; the 45 other switched-off weapon rows are the L4097 set (Subsonic Frangible, PP-19 25 Rnd and so on). One row was removed (`U_PRG_RPK74M_SCP_VortexM157`, was false).
- **Non-weapon rows.** New and switched off: `SwitchbladeLauncher_Ability`, `VehicleAbility_MP_SwitchbladeFiring`. `Vehicle_Neutral_ScoutHeli_Granite` went false to true. A new table `KST_CH2_S01_B3` holds one row (`ChatEnabled`). New and stored on: three `Ability_Bomber_Camera_Thermal*` rows and two `*Bomber_Trailer` vehicle rows.
- **Other new weapon files (from the update run's new-file list, 13,019 routes).** No wholly new weapon folder apart from the Mk 1 Mod 0 (`MRGGS`) and a `Melee/Karambit`. The other 31 new non-art weapon files are 18 skin packages, unlock assets split out of existing options (`U_WPM_MZL_HybridSuppressor01..03`, `U_WPM_BTM_Fast01_W15`, `U_WPM_MAG_020Cpt2_PP19_W05`; the options themselves existed), the Mk 1 Mod 0 magazines and Match bullet, two `Zoom_*_PiP_RWS` levels with no weapon importer, and `MG/M27IAR/MD_M38_01`, a mesh definition no weapon file imports.
- **Site.** The site omits the 1.00x Thermal, which matches the stored state. If it goes live the site needs the optic on 70 weapons and the canted version on 61.

## L4134 - Optic visual files name their own fields (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4134-visual-environment-field-names.json). Rendering settings; no stat.

- **The rule.** Each component in a `VE_*` file stores the names of the settings it overrides (`Field_0bd67ec6`) and a mask (`Field_66a77748`). Bit i of the mask is the i-th field after the common header. Matching which files list a name with which files set a bit names the field exactly.
- **Scope component (`Class_f4e8a68e`), all six named:** `Field_8e579795` Distortion, `Field_1b392af9` Attenuation, `Field_207ec69a` IsRound, `Field_9687792b` AimingTransition, `Field_80a1e466` BackgroundBlur, `Field_e29566c4` PunchHoleOffsetMm.
- **Thermal colour component:** `Field_83eb7e3d` MinimumTemperature, `Field_5d831a38` MaximumTemperature, `Field_b9bfde84` ColorMappingTechnique (confirms L4131).
- **Values worth knowing.** BackgroundBlur (blur of the surroundings while aiming) is 0 on every reflex and holographic sight, 0.2 to 0.25 on most mid-zoom scopes, 0.4 to 0.55 on sniper scopes and 0.7 on the 5.00x thermal.
- **Shadow ring: not this.** Attenuation (0.69 to 0.97) does not track the measured picture-to-glass ratio of the sight drawings on 11 paired optics, so the ring stays a measured value.
- **Cross-check against the Battlefield 2042 field-order names (7 December).** `Class_d2e7a1f3` is `DofComponentData` and `Class_3205ef37` is `TonemapComponentData` by class GUID. On depth of field the two methods agree on 10 of 10 shared fields. On tonemap they agree on 2 and differ on 2 (`Field_f5698b4b` is UseUniformSpotMeterScale, not ClampEV; `Field_99d0da97` is SpotMeterScaleX): the mask reads the file's own name list, so those two order-based proposals are wrong. The scope, thermal colour and lens-flare classes have no 2042 partner.
- **Scope of the method.** Only visual-environment components carry the name list; no other class in the 17,657 weapon files does. It would name fields in other visual-environment files (soldier screen effects, night vision) if those are ever wanted.

## L4135 - The hand drawn in the scope picture on some soldier skins (9 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-09-L4135-thumb-in-scope-view.json). Visual only; no stat. Site bug list entry #35; the GRT-CPS rail guards (entry #36) have their own heading below. Run folder `builds\2.1.3.0\reports\soldier-1p-arms-meshes-2026-12-09`. In-game checks are the operator's (2.1.3.0, firing range unless stated); stills and per-still readings are in the receipt.

- **The bug.** On some soldier skins the left hand, usually the thumb, is drawn inside the optic's picture: enlarged, in its lower part, at most up to the aim point. The hand itself stays below the optic at normal size. Seen from 1.00x to 8x.
- **What decides the skin.** One integer in the skin's first-person hand material, `65a3e3c636f88bf4` (unnamed; record id 26729): 0 on every skin seen showing the hand, 1 on every skin seen hiding it.
- **Suspected cause (inferred).** Every fixed optic draws its view as a separate picture. The game leaves the soldier's hand out of it by a route of its own, and the setting puts the hand material on that route; at 0 the hand is drawn. A drawn hand shows only where it falls inside the picture's view, so gun, grip and optic decide whether and how much. EA's 2.1.3.0 Last Hand fix fits a fix that turned the setting on and rebuilt the mesh.
- **Gun parts follow another rule.** They are drawn in the picture below 2.50x and left out from 2.50x up, by the optic's `SightType` (below); the hand is left out at every zoom checked on an unaffected skin. Gun and scope materials do not carry the hand setting. Gun-part materials have a switch of their own with the same mesh signature, `0576325c7dd2932d` (bug 36); the hand setting may be the hand material's counterpart of it (1 on most hand materials, 0 on body materials).

**Evidence for the setting**

- **Seven skins, each as the setting says** (Mk 1 Mod 0, PVQ-31 4.00x). Hand shown, 0: Seized Horizon and Trusted Reserve (Atlas), Night Owl (`CHA0014FUEL` Set_012), Primed Execution (`CHA0009ROAR` Set_020), Shoalshadow Harrower (`CHA0010WILT` Set_013); the last three were predicted before they were checked. Hidden, 1: Standard Issue (Atlas) and Fall Ranger (`CHA0017HIVE` Set_005; also none on the M2010 ESR). Four characters, Support and Assault, both factions show it; Trusted Reserve and Standard Issue are the same character and class. A match screenshot shows the same glove as the firing range.
- **Same character, gun and hand placement, 1.00x to 8x** (GRT-CPS, stubby grip, Atlas; at the hip both hold the thumb up over the top rail):

| Optic | Seized Horizon (0) | Standard Issue (1) |
| --- | --- | --- |
| Osa-7 1.00x, TH-RDS 1.00x, SU-123 1.50x, 1p87 1.50x, GRIM 1.50x, A-P2 1.75x, RO-M 1.75x | Hand at the bottom of every picture (largest in the RO-M and GRIM) | No hand; a small gun part at the bottom of the 1p87 and RO-M pictures |
| CCO 2.00x | Hand across the bottom | No hand; a small gun part at the bottom |
| 8x | Back of the hand fills the lower left | No hand |

- **Nothing else in the block moves with it** (`depot_struct.py` → `depot-struct.json`; receipt `rootCause.wholeBlock`). All 451 hand blocks have the same 102 settings in one of two record layouts, both found at 0 and at 1; no other value or texture separates the groups (best single value: 30 of 33 at 0, 315 of 418 at 1). The depot stores no shader or permutation id.
- **Spread.** 33 of 441 first-person outfits with a hand material store 0; over all soldier materials it is 1 on most hand blocks and 0 on body blocks (receipt `soldierSide.handMaterial`). The key occurs in none of 77,570 captured game data files.
- **Shadow-UV signature** (`mesh_sections.py` → `mesh-sections.json`; all 386 `*_1parms_mesh`). A mesh section's 8 bytes at +0x110 are a depot key, so each hand block has a hand section and a shadow section (`M_Hands_Shadow`). At 0 no shadow section carries TexCoord0: 381 of 381 blocks (22 hand, 359 body; 8 hand blocks at 0 have no shadow section). At 1, 305 of 319 hand shadow sections carry it. Nothing else in the sections follows the setting. Inferred: the mesh build gives the shadow section UVs only when the material needs them.
- **Read by a few shader programs** (`reader_scan.py` → `reader-scan.json`; receipt `rootCause.reader`). Of 42,201 shader and render resources, only expression-shader binding sets (1,923) hold parameter keys, and 5 hold this one, used by 24 `permutationshareddata` resources; which passes they draw was not decoded. Bytecode and shader databases hold no parameter key at all, so their silence says nothing.
- **EA's Last Hand fix** (2.1.3.0 notes, items 3 and 4: view obstructed with scopes of 2.50x or higher; shoulder in first person; receipt `soldierSide.lastHand`). Last Hand (Torrent, `CHA0042WIND` Set_003) stores 1 with shadow UVs; Torrent's Conspiracy Realist (Set_002) stores 0 without. Of Torrent's files only Last Hand's first-person arm and body meshes and the character data file (as for 71 of 103 characters) changed in 2.1.3.0; six other outfits' first-person meshes changed without a note. Last Hand's 2.1.2.5 value cannot be read (shader-state data sit outside the EBX catalogs and no 2.1.2.5 copy was kept), so whether its material changed is not known.

**What decides whether it shows on an affected skin**

- **Where the left hand sits.** The thumb shows when the hand stays on the handguard with the thumb up at rail height, in the optic's line of sight. Gun shape, grip reach and rail items set that.
- **Grip reach below the rail** (bounds `Field_8216b412`; `grip_enum.py` → `grip-enum.tsv`). Each grip's value (`Wep.Attachment.Grip.EnumGS`) picks a left-hand pose family in `HPoses.GripPose.Attach.LeftHand.CDB`. Seized Horizon, SSDS 6.00x:

| Grip (internal, value) | Pose family | Reach | Thumb in the picture |
| --- | --- | --- | --- |
| Low-Profile Stubby (`BCM`, 9) | `HPoses_Rifle_VertGrip` | 67 mm | Yes on the M39 EMR, SVK, SVDM and GRT-CPS (most on the GRT-CPS) |
| Ribbed Stubby (`Tango_Stubby`, 11) | VertGrip | 78 mm | Knuckle (Mk 1 Mod 0) |
| Folding Stubby (`LWRCI_VFG`, 20) | VertGrip | 85 mm | Knuckle (Mk 1 Mod 0) |
| Stippled Stubby (`MagpulMVG`, 14) | VertGrip | 91 mm | Tip only (M39 EMR) |
| Rubberized Vertical (`DDVertical`, 6) | VertGrip | 107 mm | No (Mk 1 Mod 0) |
| Alloy Vertical (`Zenitco_RK1`, 10) | VertGrip | 108 mm | No (Mk 1 Mod 0) |
| Folding Vertical (`FAB_TFS`, 12) | VertGrip | 114 mm | No (Mk 1 Mod 0) |
| Adjustable Angled (`HFGA`, 19) | `HPoses_Rifle_AngledGrip` | | Yes; across the lower half on the Mk 1 Mod 0 |
| Actuated Module (`ACEModule`, 23) | `HPoses_Rifle_AceModuleGrip` | | No (Mk 1 Mod 0) |
| No grip (0) | `HPoses_Rifle` | | Knuckle (Mk 1 Mod 0, M87A1); none (M39 EMR) |
| Bipod (`LT706QDHarrisBipod`; no grip value, `Wep.GripPose.EnumGS` 45) | | | No (Mk 1 Mod 0) |

- Reach sorts whether the thumb shows in the vertical family on every gun checked, not how much (the same Low-Profile Stubby gives four amounts on four guns). Neither pose family nor attach offset (`MD.AttachOffset.Underbarrel.Vec3`) sorts the results. How the hand follows grip length is not in the readable files.
- At the hip on the Mk 1 Mod 0 the grips that show the thumb leave it up beside the top rail; with the Bipod the hand grips lower. The operator sees the hand hold vertical grips and grip pods. Inferred: a grip long enough to hold takes the hand off the rail. The hip view is a rough guide only (the SVK's thumb is below the rail at the hip yet shows when aiming).
- The thumb points forward on the M39 EMR, inward on the Mk 1 Mod 0, up on the SVK and SVDM and to the right on the M87A1 (receipt `noteDetail.thumbDirectionByGun`).
- **Rail items.** A red laser on the GRT-CPS top rail moves the left hand low under the handguard, and no hand shows in the picture (SSDS 6.00x and 8x). Rail items set `Wep.OccupyRail.Bool`, which no game data file reads (receipt `railFlagSearch`), so the rule runs in game code (inferred).
- **Gun shape** (spot check: Seized Horizon, Low-Profile Stubby, 4x scope; reasons are the operator's):

| Shows the thumb | Does not |
| --- | --- |
| L85A3, AK-205, CZ3A1, PW7A2, SCW-10, M433, M4A1, Mk 24, 18.5KS-K, M87A1 (anything loosely AR-shaped); B36A4 just barely (optic sits higher); sniper rifles checked (not named); from earlier checks Mk 1 Mod 0, M39 EMR, SVK, SVDM, GRT-CPS | VCR-2 (no room for the thumb over the rail guard), SL9, USG-90 (built-in grip, optic very high), M1014, DB-12, LMGs checked (no room to wrap the thumb over the rail cover; not named) |

- **Optic: how large the opening looks from the eye** (`optic_geometry.py` → `optic-geometry.tsv`). On the M39 EMR with the Adjustable Angled, sight height and render FOV do not sort five optics; the opening's angular size measured on the stills (opening radius × tan(render FOV / 2) / half the screen height) and the eye distance do. That fits the hand showing when it falls inside the cone the opening covers from the eye.

| Optic | Sight line above mount | Eye behind | Render FOV | Opening | Thumb |
| --- | --- | --- | --- | --- | --- |
| SSDS 6.00x | 35.1 mm | 120 mm | 28° | 0.129 | Yes |
| Mars-F LPVO 1-5x | 44.9 mm | 130 mm | 34° | 0.135 | Yes |
| LDS 4.50x | 42.0 mm | 160 mm | 32° | 0.118 | No (real thumb tip at the lens edge) |
| ST Prism 5.00x | 33.2 mm | 160 mm | 38° | 0.107 | No |
| PVQ-31 4.00x | 33.2 mm | 180 mm | 34° | 0.103 | No (yes on the Mk 1 Mod 0) |

- The Mk 1 Mod 0's thumb with the PVQ-31 is not explained: its hand pose differs (no thumb-table row) and cannot be read, and a per-gun placement offset (`136a6e5c`, meaning not established) moves the optic. On the GRT-CPS most low-zoom optics with a riser sit high enough that the hand does not show (operator).
- **Every fixed optic is a picture, down to 1.00x.** Each optic part links a picture-in-picture aiming controller (`Aim_XXxYY_PiP`); the controllers differ only in the zoom level they import. The game's controllers without a picture (`Aim_1x50`, `Aim_Normal_1x50`, `Aim_Default_IronSight` and others) are used by none of these:

| Sight | GRT-CPS part | Controller | `SightType` | Render FOV |
| --- | --- | --- | --- | --- |
| Osa-7 1.00x | `OPK7` (tall) | `Aim_01x00_PiP` | 4 | 38° |
| TH-RDS 1.00x | `HolosunDRSTH` | `Aim_01x00_PiP` | 4 | 32° |
| SU-123 1.50x | `EotechXPS3` | `Aim_01x50_PiP` | 4 | 32° |
| 1p87 1.50x | `PG350` | `Aim_01x50_PiP` | 4 | 32° |
| GRIM 1.50x | `TrijiconREAPIR` | `Aim_01x50_PiP` | 5 | 32° |
| A-P2 1.75x | `AcroP2` (riser) | `Aim_01x75_PiP` | 4 | 40° |
| RO-M 1.75x | `MRO` (tall) | `Aim_01x75_PiP` | 4 | 34° |
| CCO 2.00x | `CompM5B` | `Aim_02x00_PiP` | 4 | 30° |

- **`SightType` sorts gun parts** (`scope_split.py` → `scope-split.txt`; receipt `soldierSide.scopeSplit`). `Field_e5b5c7db` (`Class_3a930efc`) is the `SightType` enum (4 ShortRange, 5 MediumRange, 6 LongRange): 4 on all 34 fixed optics below 2.50x, 5 or 6 on the 16 from 2.50x, 8 on the 11 variable optics; the GRIM, a 1.50x thermal, stores 5. The game's "Sight" and "Scope" labels split at the same place. In game a red laser on the GRT-CPS top rail is drawn in the picture with the CCO 2.00x and not with the BF-2M 2.50x or SSDS 6.00x, though its beam is; nothing of the gun shows in the GRIM's picture. So gun parts are drawn for ShortRange sights and left out from MediumRange up; that this value switches them is inferred.

**Skins at setting 0 (33 outfits, named from the UI files)**

Predictions for the gun and optic pairs that show it; 0 is not enough on its own (on Seized Horizon the M39 EMR shows the thumb with two of five optics).

- Atlas (`CHA0034PUCK`): Seized Horizon and Trusted Reserve (both seen), `PUCK_CSE0297` (no English name). Standard Issue, Redline Crusher, Pax Patrol and Viral Agent are at 1.
- Bob (`CHA0056DARK`): Standard Issue, Wingside Shadow, Aviator Bob; Set_002, 004 and 005 have no skin unlock.
- Torrent: Conspiracy Realist. Brooke: Hero's Edge. Streets: Operational Discipline. Holm: Raving Punk. Brodie: Kick Drum. MacKenzie: Bounce Jockey. Saito: Equalizer (one of two hand blocks).
- Class soldiers. Assault (`CHA0009ROAR`): Fearsome Wraith, Primed Execution (seen). Support: Shoalshadow Harrower (seen) and `WILT_MarkedSoldier` (`CHA0010WILT`), Night Owl (seen) and Guaranteed Impact (`CHA0014FUEL`), `KNOW_CSE0012` (`CHA0002KNOW`). Engineer (`CHA0020RASP`): Bundled Brigadier, Cool Customer. Recon: `DUST_CSL0010`, `DUST_CSE0106` (`CHA0007DUST`), `MUTE_CSL0002`, `MUTE_MarkedSoldier` (`CHA0011MUTE`). The `CSE`/`CSL` and `MarkedSoldier` names have no skin UI record.
- No skin unlock: `CHA0015BELT` Set_005, Rooster (`CHA0055FANG`) Set_004. Not multiplayer: `CHA6014JUMP` (campaign), `VTar_Character_Set_01` (test data).

**Checked, does not explain it**

- **The ADS thumb pose table** (receipt `thumbTable`, `method`). While aiming, `Wep.ADS.LeftThumb.SLC` poses the left thumb only, from `Wep.ADS.LeftThumb.CDB`, keyed on sight type, weapon and grip; every matching row uses one pose, `P_1P_HK433_Stand_Idle_ADS_LeftThumb_01`.
  - Rows (18 on 17 weapons, any optic). Low-Profile, Ribbed Stubby and Adjustable Angled: AK-205, M433, NVO-228E, M39 EMR, M1014, AK4D, SVDM, QBZ-192, PW5A3. Low-Profile and Ribbed: UMG-40, SG 553R, PP-19. Low-Profile: 18.5KS-K, M2010 ESR. Ribbed: SCW-10, PW7A2. Also the Compact Handstop on the PW5A3, and no grip on the M433, QBZ-192 and L85A3, whose iron sights alone are exempt. The site offers no Adjustable Angled on the AK-205, NVO-228E or PW5A3.
  - It does not decide whether the thumb shows. The Mk 1 Mod 0, SVK, GRT-CPS and DRS-IAR have no row; the first three show the thumb. The SVDM (row) and SVK (no row) show nearly the same thumb with the same Low-Profile Stubby in the files. The M1014 and 18.5KS-K both have a Low-Profile Stubby row; only the 18.5KS-K shows it. Of the ten spot-check guns that show it, only the AK-205, M433 and 18.5KS-K have one.
  - It may turn the thumb forward (M39 EMR; inferred). A check that separates table from length: M39 EMR, SSDS 6.00x, Ribbed Stubby (row, 78 mm) against Folding Stubby (no row, 85 mm).
- **Hand geometry and outfit setup** (receipt `soldierSide.skeleton`, `thumbGeometry`, `characterData`, `meshFiles`). Same skeleton (`SKE_Soldier_1P`, 203 bones) with no per-skin bone scale, offset or hand pose; every outfit's thumb surface within 1.1 mm (median) and 5.3 mm (max) of Fall Ranger's; no stray vertices; the same first-person part entries and arm-mesh file settings on every outfit.
- **Gun and scope materials** (`weapon_flag.py` → `weapon-flag.tsv`, `grtcps-flag.tsv`). None of the 31 blocks of the Mk 1 Mod 0, M2010 ESR body and PVQ-31, or the 24 of the GRT-CPS, has the key; gun parts use a different material with 213 settings, 63 shared with the hand material's 102.
- **Names.** Hash runs over 2.76 billion and 245,859,880 candidates (controls land) give no real name (receipt `soldierSide.settingName`).
- **Old reports.** The community posts (M2010 ESR with the Low-Profile Stubby, an MP5 iron sight, an M27-IAR with an LPVO) predate the current build.

**Limits and what would settle it**

- The engine code that draws the scope picture and reads the setting cannot be read, and the ADS pose data is compressed and not decoded. So the files show neither where the thumb ends up in ADS on any skin nor what EA changed for Last Hand, nor what the bound shader programs do, nor why gun and optic matter beyond where the hand falls.
- **Forward detector.** `scripts/frosty-hand-setting.py table` writes each outfit's setting, hand-block hash, depot and arms-mesh SHA-256 and shadow-UV state; `compare` diffs two tables. Baseline: `hand-setting-baseline.tsv` in the run folder (459 hand blocks, 449 outfits). A changed setting, or a changed file on a setting-0 outfit, after an update is what a fix looks like; the update guide's Stage 8 runs it. The 2.1.3.0 hand depots and arm meshes are kept in the run folder.

### L4135: GRT-CPS rail guards drawn in the scope picture (9 December 2026)

Site bug list entry #36, a separate GRT-CPS fault (own entry by the operator's decision). Receipt fields `grtcpsRailGuards` and `grtcpsRootCause`.

- **The bug.** Two small tan plates, mirror images either side of the centre line, stand at the bottom of the scope picture from 2.50x up, where the gun's other parts are left out: BF-2M 2.50x (tips only), SSDS 6.00x and an unnamed 8x scope. Grip, laser and skin make no difference (Low-Profile Stubby and Alloy Vertical, with and without a top-rail laser, Seized Horizon and Standard Issue).
- **They are the rail guards (by shape).** `ob_wep_dmr_msbsgrotcps_railguards_1p_mesh` (`U_ATT_MSBSGROTCPS_RailGuards`; bounds x ±29.1, y 35.6 to 84.9, z 307.4 to 426.7 mm), drawn in perspective from an eye on the sight line, gives two curved plates leaning in, each with a round flanged fitting at its inner base: the shape in the 8x stills (`wedge_view.py` → `wedge-view.png`). On the gun model they sit on the handguard sides.
- **Suspected cause (inferred).** Gun-part materials have a switch, `0576325c7dd2932d` (int, record id 30673, unnamed), that puts a part on the shader path the scope picture uses to leave it out, as the hand setting does for the hand. It was left at 0 on the base rail guards. No binding set reads it, so it probably picks the shader variant when the asset is built.

**Evidence**

- **One setting separates the guards from the body** (`rg_depot.py` → `rg-depot.json`). Same material (`M_WEP_Carbine_GROTMSBS_Base`) and textures; the blocks differ in one of 240 records, this switch: 0 on the guards, 1 on the body and on every other GRT-CPS part that reaches the picture. Of the GRT-CPS parts at 0, only the guards come close to the sight line (method under Other guns):

| GRT-CPS part at 0 | Angle off the sight axis | In game |
| --- | --- | --- |
| Rail guards | 5.1° | Seen |
| Bare muzzle (no muzzle attachment) | 4.0° to 4.9° by barrel | Muzzle in the setups not recorded |
| Left rail | 6.8° | Not seen |
| Forward rail, back rail, magazine, charm holder | 8.3°, 10.3°, 10.9°, 13.7° | |

- **Every other gun's rail cover has it on** (`rg_railcovers.py` → `railcover-slot.tsv`). 27 of 80 weapon `MD_` files have `RailCover_Left`; its 32 parts on the 26 other guns (M-LOK and Manta covers, KAC and M4A1 panels, skins included) all store 1.
- **The bug 35 mesh signature on every gun** (`rg_survey.py` → `rg-survey.json`; 4,612 weapon-part depots, 1,340 weapon meshes). Of 1,476 weapon mesh blocks, at 0 no shadow section carries TexCoord0 (239 of 239), at 1, 688 of 697 do. On the GRT-CPS the guards, rails and standing sights lack shadow UVs and the body and folded irons have them; nothing else in five mesh headers separates them.
- **The WSE5733 skin** (`bundles-grtcps.tsv`). Its bundle has its own rail-guard mesh (setting 1, shadow UVs) and the base guards as a variation (0), so with it the base guards should still show (not checked in game).

**Checked, does not explain it** (receipt `grtcpsRootCause`)

- **Part records** (`rg_parts.py` → `rg-parts.json`). The guards are a default part of their own in `RailCover_Left`, differing from other slots' parts only where every slot differs; no field reads like a visibility value.
- **Hole-punch slots.** `SPC_MD_HolePunchableSlots` (`hardware/sp_usepunchhole`, ten slots) leaves out `RailCover_Left`, but also `Weapon_Base`, whose body is left out, and the value is 1 on every GRT-CPS block.
- **Mesh-variation databases** carry no per-mesh flag, and no binding set binds the switch.
- **Folded iron sights.** With an optic the gun fits a folded sight part (top 117 mm against 141 mm standing); its front sight would sit just below the aim point, where nothing shows, and stores 1.
- **Name.** A targeted hash run of 419.3 million candidates gives one off-style hit (`attachment/sp_masked_magnified_view`); the switch stays unnamed.

**Other guns**

- **Every part at 0** (`rg_reach.py` → `rg-reach.tsv`, `rg-reach-by-gun.tsv`). 19,712 first-person part records on 75 guns have a block at 0: 17,980 charms, the other 1,732 mostly magazines, sights and weapon bodies. Blocks are matched to the mesh sections they draw by the upper half of their keys.
- **Test** (`rg_reach2.py` → `rg-reach2.tsv`; rough). Each part's smallest vertex angle off the sight axis from an eye fitted on the GRT-CPS (25.3 mm above the mount, 140 mm behind), against the guards' 5.1°. Charms, sights and guns whose sights stop below 2.50x are not tested; 122 of 1,086 records match no exported section.
- **Candidates as close as the guards or closer** (file side only; one checked in game and ruled out):

| Gun | Part | Angle |
| --- | --- | --- |
| M357 Trait | Barrel (base and two skins) | 1.7° |
| TR-7 | WSL0053 skin body; its suppressor `U_ATT_SandmanSMIL_WSE0053` | 3.0°; 3.1° to 3.5° |
| SCW-10 | WSL0009 skin body; its suppressor `U_ATT_BTSQD10mm_Base_WSL0009` | 3.9°; 3.4° to 3.5° |
| SCW-10 | Flash Comp (`U_ATT_WyssenMB`) | 4.3° to 4.5°; ruled out in game |
| GRT-CPS | Bare muzzle | 4.0° to 4.9° |
| CZ3A1 | Own muzzle; 196 mm and 265 mm barrels (base and skins) | 4.2° to 4.6° |
| PW5A3 | Flash Comp | 4.2° to 4.4° |
| UMG-40 | Flash Comp | 4.6° on the 200 mm barrels (5.3° on the others) |
| M250 | SIG tapered QD skin (WSL0010), at the muzzle socket | 4.6° |

- **Weaker, 5.1° to 8°:** KORD 6P67 WSL0028 skin rail adapter 5.3°, M121 A2 100-round box 7.5°, RPKM 75-round drum 8.0°, and the GRT-CPS left rail 6.8° (not seen).
- **SCW-10 Flash Comp, ruled out.** With the extended barrel, nothing of the gun shows with the PVQ-31 4.00x or a 5x scope, the largest the SCW-10 offers (5.00x in the files too). The test over-predicts on this part.

**Limits**

- The guards' place in the picture is fitted: with the sight line about 133 mm high they land where the stills show them with a 16° field, not the 8x zoom's 10.86°. Only their shape is evidence.
- The test's eye rule and muzzle placement are inferred from the GRT-CPS, socket rotations are ignored, and the field differs by optic (the BF-2M 2.50x showed only the guards' tips). The candidate list says which parts could be drawn, not that they are.
- Not explained: what the switched-on shader variant does, and the switch's name.

## Z84M Unstoppable Force package: gun leaves the view when aiming (12 December 2026)

Site bug list entry #37. Visual and aiming fault; no stat. Build 2.1.3.0, compared with 2.1.2.5. Run folder
`builds\2.1.3.0\reports\z84m-skin-ads-2026-12-12` (raw captures, stills from the operator's video, scripts
`slot2.py`, `skinrules.py`, `mddiff.py`); package names from `ui-metadata-weapon-packages-2026-12-12`. Not a
queued lead; no receipt.

- **The bug.** Operator-supplied firing-range video (Polish client, 2.1.3.0): with the Unstoppable Force package
  (`WSE5230`, internal weapon `PKM`) the gun and arms are normal from the hip; as aiming starts they move forward
  and down out of view in about three frames at 30 fps, still drawn, and nothing is drawn while aiming. The
  Warfighter package (`WSR5229`) aims normally in the same video. The operator reports it began with 2.1.3.0.
- **Suspected cause (inferred).** 2.1.3.0 added a short iron sight for the short barrel: a second record
  `pkm_ironsight_short` under `U_ATT_PKM_IronSight`, and a new skin part `U_ATT_PKM_IronSight_Short_WSE5230`
  (absent from the 2.1.2.5 catalog). The two skin rules for the new skin part name the skin tag alone, so the
  part may be fitted whenever the package is on, also with an optic. Its record carries live iron-sight
  sockets, which would then stand beside the optic's.

**How skin parts are chosen** (`MD_<W>`, read here for the first time)

- A slot record (`Class_24ea529e`; slot name import `Field_64ef48eb`, e.g. `IronSight`, `Sight`, `Weapon_Base`)
  lists its part records in `Field_c3819e9c` and two rule lists, `Field_209b5f68` and `Field_cd185ccc`. A rule is
  `[polarity, weight (u16, signed), k, n, k tags, n record indices]`: it adds the weight to the listed records
  of the slot. This is the same clause form as a part record's `Field_67c7e5dd`; there the trailing numbers
  read as record indices too (not checked beyond these files).
- Tags are one numbered space per file (`Field_94a1b645` gives the count, 79 on the Z84M). Part records own
  tags in `Field_cfbc2f7b`. Skin slots get theirs from `Field_3b028052` on the file's first object
  (`Class_e16cbda1`): each entry gives an index into the sorted unlock-id list `Field_16bce662` (the
  `U_MDV_<W>_<skin>[_<slot>]` id) and the tag number. Numbers move when tags are added (+6 on the Z84M in
  2.1.3.0), so compare by owner, not by number.
- `Equipment_<W>` holds the packages (`Field_6780584d`: name, skin id, fitted attachment ids) and a table
  `Field_0e33a42e` of (package, attachment id) to skin slot.
- Socket names resolve through the catalog: `MD.Sight.Main.Vec3`, `MD.FrontSight.Main.Vec3`,
  `DEPRECATED_MD.Ironsight.Equipped.Bool`, `FB.Wep.ZoomMode.EnumGS`, `MD.AttachOffset.Sight.Vec3`.

**Evidence**

- **The rule** (`slot2.py`). `IronSight` slot, 2.1.3.0, four records: +10 to `IronSight_WSE5230` for
  [base iron-sight tag, skin] and [base iron-sight tag, skin iron-sight slot]; +10 to
  `IronSight_Short_WSE5230` for [skin] and for [skin iron-sight slot], with no base tag. The base short record
  owns no tag, so there was none to pair. Then -10 to the two short records with a 603 mm barrel, -10 to the
  two long records with the short barrel, and -10 to all four for tag 16, which no part or skin slot owns.
- **Counts** (`skinrules.py`). Z84M 2.1.3.0: 44 skin rules pair a skin tag with a part tag, 2 do not (these
  two). Z84M 2.1.2.5: 44 of 44 paired. RPKM 2.1.3.0: 184 of 184 paired.
- **All weapons** (215 `MD_` files, 126 with skins). 2,502 of 13,598 skin rules name a skin tag alone, so the
  form is not a fault in itself (folded sights, bases, melee and gadget skins use it). Only two of them point
  at a record with both `MD.Sight.Main` and `Ironsight.Equipped` on a gun: this one and
  `U_ATT_MP5MLI_Ironsight_WSE0134` (PW5A3, Broadsword package). Broadsword is a candidate, not checked in game.
- **The record.** `IronSight_Short_WSE5230` carries `Ironsight.Equipped` true, `ZoomMode` 2, `Sight.Main`
  (0, 129, -232.2) mm and `FrontSight.Main` (0, 129, 676.8) mm. It lacks the base record's
  `MD.AttachOffset.Sight` (0, 0, -5) mm and its heavy-barrel offset entry.
- **The package** (`Equipment_PKM`). Unstoppable Force fits `SCP_XPS3`, `LFT_TLMissionLight`, `RGT_Perst4`,
  `BRL_HeavyBarrel`, `MAG_Fast`, `MZL_FlashHiderM84`, `BTM_M84Bipod`, `AMO_FMJ`; Factory and Warfighter fit
  `SCP_IronSights` and no rail accessories.
- **What 2.1.3.0 changed** (`mddiff.py`, catalogs). Seven Z84M files changed and five were added; in `MD_PKM`
  the only changes to this skin's records are the new short part, the iron-sight rules and tag renumbering.

**Checked, does not explain it**

- **Materials.** Every `WSE5230` part block equals its base block in all value records, including
  `0576325c7dd2932d` and `sp_usepunchhole`; only the colour and normal textures are the skin's, none missing.
- **Part records.** Base, barrel, bipod, muzzle, magazine and the two `MLockAdapter_WSE5230` records differ
  from their base records only in bundle name, tags and the default-part flag, as RPKM skin records do.
- **Skinned accessories.** `EotechXPS3_WAE0001`, `PERST4_WAE0001` and `TLMissionLight_WAE0001` have the same
  sockets on the Z84M and the RPKM. `PERST4_WAE0001` owns both the laser tag and the left-light tag, so it
  calls up both rail adapters.
- **Models and animations.** The skin has no meshes or animations of its own.

**Not shown**

- How the engine scores and fits records is not readable, so whether the skin-only rule fits the part with an
  optic is an assumption, and so is the step from two sets of aiming sockets to the gun leaving the view.
- Only the package as shipped was seen. Expected if the cause is right: any optic on this skin fails and iron
  sights work.
