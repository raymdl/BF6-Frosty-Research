# Weapon data in Frosty

[Frosty docs](README.md) · [Field map](FIELD_MAP.md) · [Data graph](DATA_GRAPH.md) · [Open questions](OPEN_QUESTIONS.md)

What the game data says about weapon-level values, and how the site uses it. The model
equations live in the model guides ([damage and ballistics](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/DAMAGE_BALLISTICS.md),
[recoil and spread](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/RECOIL_SPREAD_MODEL.md), [stat ladders](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/STAT_LADDERS.md));
this page covers the source side. The native equations are in game code, which was not
examined; all findings use exported values and their structure.

<!-- gunfight-ranked-damage:start -->
## Ranked gunfight route qualification

[L741, L742 and L746 qualification receipt](../../reference-data/provenance/frosty-2026-10-01-gunfight-ranked-damage-qualification.json) records targeted retained-owner and caller checks. No source-value trace was launched without a question-specific control. These are route limits, not evidence that a mechanic is absent.

| Question | Source boundary | Reopen condition |
|---|---|---|
| Water-target damage (L741) | Exact Match projectile and swimming-expression identities do not identify water-damage attenuation. | Exact selected projectile/material or soldier damage caller and a known-answer water control. |
| Damage to destructible cover (L746) | Material-pair layouts do not identify the chosen cover health or damage receiver. | One exact cover owner, selected weapon damage receiver and same-owner threshold/damage control. |
<!-- gunfight-ranked-damage:end -->

<!-- gunfight-L1101:start -->
## Gunfight damage, cadence and ballistics cross-check

[L1101](../../reference-data/provenance/frosty-2026-10-01-L1101-gunfight-damage-ballistics.json) checks SOR-300SC, M433 and M2010 ESR against current source owners and site operators. Same-owner controls passed before findings. The selected damage curves, protection-index multipliers, base velocity, cadence terms, gravity and drag agree with the sampled site inputs. The worker made 79 raw checks; the parent independently confirmed SOR velocity `528` at WB offset `416`. Prior wider coverage is retained context, not a new all-weapon measurement.

The SOR health control is `0 m / 33.4` in the selected health curve. The site's damage input uses the separately selected tweakable curve, whose first value is about `35.22`. These are different exact curve owners. They are not a source/site disagreement. M433 protection index `11` resolves head material `24` to `1.4` and torso material `115` to `1`. The source's exact pointer, registry index and material joins are retained in the receipt and hashed result.

Firing-only TTK uses the site's selected damage curve, hit zone and cadence policy. Site health `100` and lethal tolerance are software rules. The M2010 bolt formula remains conditional on its accepted primary timing block. Matching projectile gravity/drag operands does not prove the native trajectory solver, zeroing or impact-time damage rule. The Match projectile context does not establish its active choice or velocity composition. Native curve precedence, hit selection and fatal precision remain open. No new correction is proposed.
<!-- gunfight-L1101:end -->

<!-- gunfight-L1102:start -->
## Gunfight spread and recoil cross-check

[L1102](../../reference-data/provenance/frosty-2026-10-01-L1102-gunfight-spread-recoil.json) checks M433 spread/bloom and recoil. The named Zoomed Stationary IncreasePerShot and Zoomed RecoilAmount controls passed first, with exact source/registry joins. All 93 fresh raw reads passed. The 69 scoped current site input comparisons agree within float32 precision. HDA/ZDA selectors and row pointers are exact; source maxima use the named MinMaxDispersion fields.

For the current bare M433 software model, spread per shot is `0.36` ADS and `0.648` hip. The software recoil amount is about `0.793332335`, with directional variation `41.4`. These are software outputs from the selected operands. Native cone sampling, recovery, random delivery, stance selection and input/camera composition remain unresolved. The parent re-read ADS IncreasePerShot at GS offset `736` (`ec51b83e`, `0.36000001430511475`). No new source/site correction is proposed. Creator titles and chapters establish research topics only.
<!-- gunfight-L1102:end -->

<!-- gunfight-L1100:start -->
## Community gunfight topic map

[L1100](../../reference-data/provenance/frosty-2026-10-01-L1100-community-gunfight-map.json) retains 21 dated primary metadata items across TheXclusiveAce, GhostGaming, Enders, zen3D, EclipseFPS and StriderBF. Six primary-author controls passed. Each title/date/topic row is linked to the read-only patch inventory and later relevant changes. Release proximity within two days is ambiguous; an upload date does not establish a test build. Exact primary timestamps and Eastern calendar dates are separate. The Enders limb video is July 2 in Eastern time; its Pacific timestamp is July 1.

The ranks below are research judgements of player impact. They are not measured creator results. Descriptions and chapters name topics; no spoken test result or community number is used as a source value. All 15 earlier items advertised caption tracks; 13 corrected requests returned empty text and two metadata retries failed. The six addendum items advertised tracks, but their caption text was not retrieved.

| Rank | Topic | Creator topic / citation | Source lead |
|---:|---|---|---|
| 1 | spread/bloom | [TheXclusiveAce](https://www.youtube.com/watch?v=TFO0qOd5DSY); [StriderBF](https://www.youtube.com/watch?v=E8rbwJbCjRQ) | L1102 |
| 2 | recoil | [TheXclusiveAce](https://www.youtube.com/watch?v=FZ7u5Baz4dg); [GhostGaming](https://www.youtube.com/watch?v=SdmvVcXLIKo) | L1102 |
| 3 | damage/multipliers | [TheXclusiveAce](https://www.youtube.com/watch?v=LaV-rot_w1c); [Enders](https://www.youtube.com/watch?v=Vx15nSvHM7A) | L1101 |
| 4 | velocity/drop | No direct primary topic item; gap retained | L1101 |
| 5 | TTK | [zen3D](https://www.youtube.com/watch?v=1VGO2cJbZJg); [EclipseFPS](https://www.youtube.com/watch?v=NYp7FA74dZc) | L1101 |
| 6 | movement/jump shooting | [StriderBF](https://www.youtube.com/watch?v=XD7e9grpWEw) | L1103 |
| 7 | ADS | [TheXclusiveAce](https://www.youtube.com/watch?v=mudrdyvKiUk); [StriderBF](https://www.youtube.com/watch?v=XD7e9grpWEw); timing gap | L1103 |
| 8 | sprint-to-fire | No direct primary topic item; gap retained | L1103 |
| 9 | hit registration | No direct primary topic item; gap retained | L1104 |
| 10 | swap | No direct primary topic item; gap retained | L1103 |
| 11 | suppression/flinch | [TheXclusiveAce](https://www.youtube.com/watch?v=YXmquB6M9oE); [EclipseFPS](https://www.youtube.com/watch?v=NYp7FA74dZc); flinch gap | L1104 |

Ranks are operator judgement. Links certify topics only; no creator result is verified.

Primary metadata leaves direct velocity/drop, sprint-to-fire, swap and hit-registration topics unresolved; ADS timing and flinch also remain gaps. These groups still receive source/site dispositions in L1101-L1104. The falsely attributed Enders candidate was excluded after its primary page identified Pvt_Rinzler. Full descriptions, chapters, hashes and immutable map revisions remain in the cited run artifacts.
<!-- gunfight-L1100:end -->

## Actual joins for added weapon graph contexts (L829)

[L829](../../reference-data/provenance/frosty-2026-10-01-L829-late-context-actual-joins.json) completes actual site, independent earlier receipt and September 30 census join attempts for all 481 contexts added after the original atlas: 16 from L802 and 465 from L822. The current M433 capacity and source/site/census bridge control passed first. Parent native review, exact identity/context checks and independent control/late optic operand reads passed.

The [late join index](../../reference-data/frosty/weapon-frontier/late-context-join-index-L829.json) contains 17 bounded parts, keyed to the exact family, context, source, descriptor and field path. All three attempt dispositions are present. The 21 current source-owner route/hash pairs have no matching asset record in the inspected census inputs. No exact current site operator or independent earlier receipt field bridge is established. Source extraction and current search receipts remain separate from independent prior semantics. Empty joins do not establish native non-use.

The canonical atlas now links both the original 11,687-context join index and this 481-context addendum. All 12,168 contexts have actual join attempts or explicit bridge limits. The original family values, qualifications, variation summaries and classifications are unchanged. No new semantic, consumer, capture target or comparison stat was found. Three compact route limits record attempts and reopen requirements in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json).

## Final ranked weapon source audit (L828)

[L828](../../reference-data/provenance/frosty-2026-10-01-L828-ranked-source-route-audit.json) audits all 133 current ranked source identities and their 347 exact contexts. The current source pointer/channel/resource control passed first. Every context resolves to actual source/schema and site/prior/census attempt records. Completed worker proofs and stops retain exact file/member/pointer identities. All 347 declaring owner, descriptor, field and path checks pass. Parent native review and independent control/operand reads passed.

The audit reuses 89 completed raw-proof rows and canonicalizes 44 existing typed-byte proofs with descriptor types and their stated layout limits. Four families have existing modeled site or choice bindings; 34 are named GS parameters without a current site path; 78 retain serialized roles or types with unresolved native receivers, units or state composition; 17 are reference or container routes. All 12 represented outgoing imports have exact current targets. Raw or named values supply no missing native operator or selected comparison equation.

There is no newly qualified missing current target or supported new comparison stat. The [route ledger](../../reference-data/frosty/weapon-frontier/README.md) retains every actual attempt and reopen requirement. The [compact limit batch](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retains exact qualified source-context pointers and fields. The checked available source frontier is exhausted; native meaning remains incomplete where stated.

## Current weapon field atlas (1.4.3.5, L819)

[L819](../../reference-data/provenance/frosty-2026-10-01-L819-current-weapon-field-atlas.json) publishes the [current field atlas](../../reference-data/frosty/weapon-frontier/README.md): 5,351 exact descriptor/path identities in 12,168 source contexts, across 458 declaring class hashes. All seven requested owner groups and all 63 site weapons are covered. There are 5,212 real field identities and 139 structural markers. The 337 added identities and 481 added contexts retain their exact source proofs. Known controls, native review, independent parent operands and the publication contract checks passed. The atlas predates 2.1.1.0: it was not re-run for the four Season 5 weapons (Mk 24, ELR-40, Z84M, RSPR), and no 2.1.1.0 atlas receipt exists.

The current view applies all 299 [L810 scalar corrections](../../reference-data/frosty/weapon-frontier/README.md): 298 combine one exact scalar from each of the 63 weapons; one remains a single-weapon source. Profiles and source occurrence frequency remain separate. Original source classifications, the [Stage 1 baseline](../../reference-data/frosty/weapon-frontier/README.md) and the [lossless original source archive](../../reference-data/frosty/weapon-frontier/README.md) are preserved.

[Current counts](../../reference-data/frosty/weapon-frontier/final-current-counts.json) retain 11,895 known-limit, 166 modeled and 165 traced-not-site context memberships. Forty-nine contexts have multiple labels, so these counts overlap. No typed context remains never examined in this bounded inventory. A known limit records attempted routes and missing evidence; it does not establish no native effect. [L823 actual joins](../../reference-data/frosty/weapon-frontier/current-join-disposition-index.json) distinguish exact site consumers, stored-unused values, earlier receipt field bridges and census asset coverage. Asset availability supplies no field meaning.

The [133 ranked source candidates](../../reference-data/frosty/weapon-frontier/current-ranked-frontier-draft.json) retain their exact contexts and native limits. [L828](../../reference-data/provenance/frosty-2026-10-01-L828-ranked-source-route-audit.json) audits their actual attempted routes and proof links. No unchased qualified source target remains in the checked graph. Units, activation, selected ownership and native composition remain unresolved where stated. No new numeric comparison stat is supported by the current proof. Existing conditional and qualitative proposals remain in the research queue.

## Atlas source, site and census joins (L823)

[L823](../../reference-data/provenance/frosty-2026-10-01-L823-field-atlas-actual-join-audit.json) audits all 5,014 baseline identities and 11,687 source contexts against exact owner route/raw SHA/build census records, canonical field/site proofs and earlier receipt field bridges. The current M433 capacity and site consumer control passed first. All 15 immutable source-part hashes match. Parent review and an independent raw sample passed. The earlier reference-key-only counts are superseded by the actual join packet.

There is exact census asset coverage for 7,052 contexts; 5,959 have every qualified source asset covered. There are 318 exact site-field or explicitly stored-unused consumer dispositions and 143 exact earlier receipt field bridges. Asset census coverage establishes source availability, without transferring a field meaning. A stored value is distinct from a current simulation consumer. Every remaining bridge has an exact context disposition and reopen requirement in the indexed overlay and [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json). Missing bridges do not establish native non-use. No new native effect or comparison stat is inferred.

## Selection and reference source audit (L817)

[L817](../../reference-data/provenance/frosty-2026-10-01-L817-selection-reference-source-frontier.json) covers 831 identities in 1,610 exact immutable source contexts. The M39 control passed first. Representative and parent checks, neutral-owner numeric child checks and 485 source pointer/import-header pairs passed. Parent review and an independent operand sample passed. The neutral audit qualifies all 317 assigned contexts across 201 retained assets, including 218 registry-only identities. Numeric children retain their own exact field identities and prior evidence.

The outgoing audit resolves 455 current target links and preserves 27 explicit gadget, vehicle or underbarrel exclusions. Three exact missing metadata owners were captured and parent-verified for L822: the NVG laser expression, volume-light emitter and flashlight texture metadata. Selection/reference names, array contents and zeros establish no native receiver operation or new player comparison stat. The batch adds 268 compact class/route groups to [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json); new captured fields continue separately.

## Exact shared source context residuals (L821)

[L821](../../reference-data/provenance/frosty-2026-10-01-L821-exact-shared-context-frontier.json) covers 129 identities in the final 190 comparative contexts left by exact context reconciliation: 86 balance, 101 WB and three modifier contexts. The M433/table control passed first. Twelve current bodies provide 220 operand checks and 39 distinct local-parent pointer checks; parent review and an independent sample passed. Reviewed contexts and the separate selection audit are excluded.

All 190 local routes retain exact parent proofs. No current registry association qualifies the assigned contexts, so prior names from other instances are not transferred. Twenty same-hash historical contexts preserve their older selection limits. The pass establishes no external target inside the assigned values, new native role or comparison stat. Each exact context has a compact tried/stop/reopen row in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json). Same-family evidence does not close another source context.

## Weapon comparison route audit (L820)

[L820](../../reference-data/provenance/frosty-2026-10-01-L820-weapon-stat-route-audit.json) audits 23 completed frontier packets and 49 graph, consumer, proposal and request packets across all 63 weapons and seven owner groups. The current index/table control passed first. Parent review and an independent table operand read passed. All 34 earlier optical exported-target gaps now have qualified current body proofs; earlier PiP and zeroing requests are also resolved.

Seventy-one exact current named source roles retain their occurrence boundaries. Bolt, heat, stance and movement labels do not establish native seconds, angles or percentages. The audit finds no omitted positive-proof stat target or new numerical comparison with a supported prediction. Existing source and qualitative proposals retain their stated effect and validation limits. Seven grouped boundaries in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) preserve exact reopen conditions. Breath resource analysis and exact context completeness continue separately.

## Remaining mixed weapon owner fields (L816)

[L816](../../reference-data/provenance/frosty-2026-10-01-L816-remaining-mixed-owner-frontier.json) The pass covers 260 identities in 560 remaining source contexts across 28 declaring classes and 21 current representative bodies. Seven controls passed first. There are 635 new operand and header checks; parent review and an independent sample passed. Repeated context references to those checks are not additional raw reads.

WB, projectile, balance and modifier contexts remain separate. The pass establishes no exact new registry alias, native operator, numeric comparison stat or qualified missing consumer. Constants and hashed members retain explicit role or selection limits. Twenty-eight compact class/source groups retain tried routes and reopen conditions. The compact limits are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json).

## Remaining GS source fields (L811)

[L811](../../reference-data/provenance/frosty-2026-10-01-L811-gs-source-residual-frontier.json) The pass covers 267 GS identities in 432 exact source contexts. The M433 control passed first. Current representative and parent checks, first-array-element reads and targeted registry proofs passed. Parent review and an independent sample passed.

Fifty-two representative families have exact occurrence-local registry names. The L810 correction supplies combined scalar statistics for 141 families; 70 vary across weapons. Other profiles retain their source partition limits. Source labels do not supply native units, selection or equations. No new comparison stat or capture target is established. The batch adds 267 compact descriptor/path limits. The compact limits are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json).

## GS and WB array residuals (L805)

[L805](../../reference-data/provenance/frosty-2026-10-01-L805-gs-wb-array-residual-frontier.json) The pass covers 150 assigned identities: 28 exact prior dispositions and 122 current representative proofs. Same-owner controls passed first. There are 220 representative reads, 122 aggregate-array reads and eight exact idle-table target reads. Parent review and an independent sample passed.

GS bound arrays have 60 positions in each of the 32 assigned owners. Prior evidence names positions 0 through 17; the additional tail operands retain values 1.0 and 0.10000000149011612 without native roles. An exact idle index 3 reaches the current table value 0.28333398699760437; its native timing meaning remains unresolved. No numeric comparison stat is established. The batch adds 119 compact limits. The compact limits are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json).

## WB bolt and heat source contexts (L813)

[L813](../../reference-data/provenance/frosty-2026-10-01-L813-wb-bolt-heat-source-frontier.json) traces 162 remaining WB identities in 319 exact source contexts. The M433 capacity control passed first. Four current representative bodies supply 248 scalar/container/header checks; parent review and an independent raw sample passed. Exact assignment and source context populations agree.

Ten bolt or heat field families retain current occurrence-local registry labels. They do not establish native selection, units or timing composition in other WB contexts. All 162 identities retain explicit role or selected/native consumer limits. Prior shared-token matches supply candidates rather than names. Twenty-one compact groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain tried routes and reopen evidence. No new comparison stat or qualified missing consumer body is established.

## Combined scalar variation correction (L810)

[L810](../../reference-data/provenance/frosty-2026-10-01-L810-gs-scalar-variation-correction.json) corrects 299 scalar summary records in the field atlas. The earlier summary helper omitted the second GS batch when combining weapon values; both 32- and 31-weapon source inventories were present. The M433 GS control and 299 representative raw re-reads passed. The correction combines 298 records across all 63 weapons and retains one record limited to one weapon.

[Corrected variation counts](../../reference-data/frosty/weapon-frontier/README.md) supersede the matching baseline family summary counts and ranges. Per-weapon values retain exact source/family index proofs. Ordered, repeated and opaque profiles remain separate from single scalar weapon counts. Source values, field meanings and site inputs are unchanged. This is an atlas count correction, with no new comparison stat.

## WB source residuals (1.4.3.5, L808)

[L808](../../reference-data/provenance/frosty-2026-10-01-L808-wb-source-residual-frontier.json) traces 200 field/container identities in 397 remaining WB source contexts. The M433 capacity control passed first. Three current representative bodies supply 338 scalar/container/header reads; parent review and an independent operand sample passed. Exact parent descriptors qualify array leaves.

All 63 primary fire-mode values match the site through current prior raw/profile joins. One family retains its modeled primary-mode role; an alternate-mode family retains a traced source role. Nine registry-name families have exact occurrence-local proofs. The remaining 198 roles retain source or native limits, including prior conditional rounds-per-burst meaning. Registry names do not establish global WB receiver behavior. Twenty-one compact groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain the tried routes and reopen conditions. No new comparison stat is established.

## Weapon Ability residual fields (1.4.3.5, L806)

[L806](../../reference-data/provenance/frosty-2026-10-01-L806-weapon-ability-residual-frontier.json) qualifies 103 assigned weapon Ability scalar and container families across 20 declaring classes. The AK205 branch/action/selector control passed five raw reads first. Three representative current bodies supply 129 field/container checks. Parent native review and an independent operand read passed. Array leaves retain their exact immutable parent descriptor and path proofs.

Two exact kill-switch/fallback paths retain prior structural meanings. The other 101 roles lack an exact selected/native receiver or same-owner alias bridge in the inspected evidence. Constant and zero operands remain source facts. Generic scheduling, selection and weapon handling effects are unresolved; no new movement, firing, ADS or handling stat is established. Twenty compact class/source groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain the routes and reopen evidence. These limits do not establish native non-use.

## Projectile and ammo residual fields (1.4.3.5, L803)

[L803](../../reference-data/provenance/frosty-2026-10-01-L803-projectile-ammo-residual-frontier.json) reconciles 229 exact projectile, ammo, reload and modifier scalar families: 37 previously examined families and 192 additional families. The AK205 magazine selector/capacity control passed first. There are 189 new independent operand checks and three qualified proof reuses, with no operand proof gap. Parent review and independent raw samples passed. Nineteen families have exact owner/path registry names; seven have existing site consumer references.

Constant values and source profile counts do not establish native selection or no effect. Member order supplies no suppression, flinch or reload phase meaning. The 291 related missing current wrappers retain exact catalog GUIDs and current parent import proofs, without a selected weapon/stat owner. Historical values remain context. New compact route/field limits are added to [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json); prior L799 limits are reused. No new stat or qualified capture target is established.

## Handling source frontier (1.4.3.5, L800)

[L800](../../reference-data/provenance/frosty-2026-10-01-L800-handling-source-frontier.json) covers all 63 WB roots, 441 exact default index/table joins across seven handling axes, 39 target files and 22 unchanged current modifier contexts. The M433 ADS index/table control passed first. The worker checked 5,577 new operands across 48 field families. All 756 site comparisons match or retain explicit nulls, including 123 reload totals. Parent review and independent raw samples passed.

Deployment has a separate index on Class_e9fe5f4c, joined through the exact Class_01419c76 pointer to DTA_Weapons/Sidearms. BridgeDelay is zero in all 124 entries. Seven varying firing/deployment sibling fields retain their hashes and values; available schema and consumer evidence does not establish their roles. Native modifier dispatch, selection, composition and animation phase timing remain unresolved. The batch's 85 compact route groups are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json). No site correction or new comparison stat is proposed.

## Ballistic recoil source frontier (1.4.3.5, L801)

[L801](../../reference-data/provenance/frosty-2026-10-01-L801-ballistic-recoil-frontier.json) traces 60 exact GS recoil paths across all 63 weapons; 32 scalar families vary. The current M433 GS control passed first. All 11,221 source/registry/field-hash reads passed. All 1,764 source/site input comparisons agree. Parent native review and sampled raw reads passed.

The current site consumes recoil amount, direction/variation, duration and recovery inputs through conditional equations. Norm and shooting-scale values are stored without a native-state consumer. Bound/cap, polar branch, axis/first-shot, pattern seed/multipliers and fade fields retain their exact source roles. Uniform neutral values do not establish native non-use, and registry names do not supply native RNG, cap application or axis composition. Six compact route groups in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain the missing evidence. No new comparison is proposed.

## Projectile and ammo source frontier (1.4.3.5, L799)

[L799](../../reference-data/provenance/frosty-2026-10-01-L799-projectile-ammo-frontier.json) examines 38 varying scalar families across 345 current source bodies: 37 comparison candidates and one selector identity. The exact projectile gravity/drag control passed before findings. The worker completed 12,174 raw reads; parent native review and consequential samples passed.

The 588 exact current registry/source associations name Drag, StartDamage, EndDamage, damage falloff distances, InitialSpeed and TimeToLive on their actual declaring descriptors. Six reload schema names have same-descriptor proof. Source-file inventories, exact ammo choices, WB baseline pointers and native activation remain separate. Local array roots retain their individual paths and offsets; flattened inventory order does not form a single curve.

WB `Field_bd024e1d` is -1 on 60 weapons, 2 on DP12 and 99 on M1014/M87A1. WPM contexts contain -1, 4, 5 and 99. These owner contexts do not establish a shared reload-state/count meaning. The current five-float body retains its hashes without legacy suppression/flinch positional names. Current ammo UI and consumer receipts supersede older coverage gaps. No new stat or qualified missing capture target was established. The batch's compact route/field limits are in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json).

## Combined weapon field atlas (1.4.3.5, L793)

[L793](../../reference-data/provenance/frosty-2026-10-01-L793-combined-field-atlas.json) combines all seven owner groups for the 63 site weapons: 11,687 source contexts normalize to 5,014 exact descriptor/path identities, including 4,890 real fields and 124 structural markers. The M433 capacity control passed before assembly. Parent native review and sampled raw reads passed. Current enum values were independently checked against 82 raw integers in nine owners.

The [Stage 1 field atlas](../../reference-data/frosty/weapon-frontier/README.md) retains field class/key, hash/path/type, ranges, source-profile and actual scalar weapon variation, site consumers, prior receipts and audit joins. [Class counts](../../reference-data/frosty/weapon-frontier/owner-class-counts.json) preserve the full census. Repeated source asset qualifications are indexed into a verified [lossless full atlas](../../reference-data/frosty/weapon-frontier/README.md). Modeled, source-traced, known-limit and never-examined contexts remain distinct, including mixed uses of a field.

This completes the finite typed inventory and required direct-owner capture pass. It does not identify every native field role. The frontier continues through ranked variable and source-only contexts, including unnamed members; new owners or families extend it. Selected HDA/ZDA minima, raw GS/cache fields, global registry reachability and runtime selection remain separate.

The corrected current view is in [L819](../../reference-data/provenance/frosty-2026-10-01-L819-current-weapon-field-atlas.json). The original counts and classifications above remain Stage 1 facts.

## Spread and recovery source frontier (1.4.3.5, L798)

[L798](../../reference-data/provenance/frosty-2026-10-01-L798-spread-recovery-frontier.json) traces 128 exact GS spread and recovery paths across all 63 weapons; 83 scalar families vary. The M433 GS and HDA controls passed first. Current registry/source associations, same-descriptor BROD3 leaves and selected table chains passed 19,915 raw reads. Parent review and sampled re-reads passed.

The 4,284 direct source/site comparisons include 194 differences in raw GS MinAngle contexts. These are separate stored paths: all 189 minima from the exact current HDA/ZDA selectors and serialized row references match the site. Both table hashes match the L69 source. A raw GS difference does not establish an incorrect site minimum or native cache precedence.

Current consumers use the stored firing, not-firing and distribution inputs through conditional site equations. Idle and first-shot inputs are stored without a current spread consumer. Generic recovery fields and posture/jump contexts retain their source roles and native selection limits. The existing L69 posture proposal remains applicable. Four compact routes in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) record the missing consumer/equation evidence; no new stat is proposed.

## Camera source frontier (1.4.3.5, L796)

[L796](../../reference-data/provenance/frosty-2026-10-01-L796-camera-frontier.json) traces 25 exact camera amount, idle spring, firing spring and switching fields across all 63 weapons. Nineteen scalar families vary. The same-owner M433 GS recoil control passed first. The 1,550 current registry/source associations and the BROD3 same-descriptor leaves passed 4,676 raw reads. Parent review and sampled re-reads passed.

The registry names identify source roles; they do not supply a camera output equation, physical units, runtime selection or composition with optic modifiers. The site has no consumer for these camera families in the examined recoil paths. Existing L127 spring meanings remain prior evidence. Three compact routes in [where-not-to-look.json](../../reference-data/frosty/weapon-frontier/where-not-to-look.json) retain the missing evidence and a precise reopen condition. No new numeric comparison stat is justified.

## Weapon balance field atlas (1.4.3.5, L787)

[L787](../../reference-data/provenance/frosty-2026-10-01-L787-weapon-balance-field-atlas.json) inventories 201 current files, 1,269 exact descriptor field families and 367,919 typed occurrences. The additive duration and exact recoil registry child/hash controls passed first. All 18 outward imports resolve current exported objects. The worker raw-checked 21,734 role operands and 63,421 association operands; parent review and sampled re-reads passed.

The registry supplies 16,765 exact scalar associations across all 63 weapons. Each association retains the source owner, declaring descriptor, field path, offset and bytes, plus the registry anchor/child/hash and wrapper import proof. All scalar pairs agree. These associations can supply source role names; they do not establish native units, activation or composition. Two exact burst-control contexts join existing site consumers and five weapon overrides. Other occurrences retain their own limits or unexplained roles. Global registry imports remain candidate context rather than selected weapon effects.

## Projectile field atlas (1.4.3.5, L785)

[L785](../../reference-data/provenance/frosty-2026-10-01-L785-projectile-field-atlas.json) inventories 87 projectile files: 170 typed field families and 23,681 occurrences, including inherited projectile fields, local curves and suppression bodies. The same-owner gravity/drag control passed first. The parent review and raw re-reads passed. All 63 WB PrimaryFire.Shot pointers join the exact current base projectile objects used by the site; 64 of the 87 routes also occur in its configured projectile mapping. Graph-only and SP variants retain their own disposition.

Gravity, drag and accepted damage-curve paths have conditional site joins. Seven families have traced source context but no site reader; the remaining families retain their known limits or unknown roles. The 895 outward import edges resolve exact current file/exported-object identities across 29 target files. This extends field coverage and does not identify a native suppression/flinch formula, assign legacy names to the five-member current suppression body, or establish runtime projectile selection for every graph candidate. The linked atlas records value ranges and source-byte provenance for later frontier tracing.

## Weapon root field atlas (1.4.3.5, L780-L783)

The source atlas covers all local typed fields in the WB and GS owners of all 63 site weapons. [L780](../../reference-data/provenance/frosty-2026-10-01-L780-root-field-atlas.json) and [L781](../../reference-data/provenance/frosty-2026-10-01-L781-root-field-atlas.json) cover 32/31 WB roots; [L782](../../reference-data/provenance/frosty-2026-10-01-L782-root-field-atlas.json) and [L783](../../reference-data/provenance/frosty-2026-10-01-L783-root-field-atlas.json) cover the same GS partitions. The partition counts are 1,284/1,301 WB and 563/581 GS field families. These counts overlap and must not be added as unique families across all weapons. The atlas preserves exact descriptor identities, inherited fields, array containers/elements, pointer identities, value ranges and cross-weapon profiles. Hash names alone do not state field meanings.

The same-owner controls passed before extraction: M433 magazine capacity 31, M250 capacity 50, M433 ADS recoil amount 0.6694999933242798 and M250 maximum vertical recoil 20. Parent reviews passed and independently re-read raw operands. All 126 root hashes match the retained roster captures and the current 1.4.3.5 bytes; earlier receipts retain their original build. Known source roles and site consumers are recorded separately from inferred names and unexplained fields. The bulk layout atlas does not raw-validate native behavior or treat a numeric match as a site mapping.

The 12,935 direct WB imports and the GS bindings retain exact file/exported-object GUID edges. L781 initially reported one missing direct target, `WPM_RGT_Blacklight_W10` from M45A1 WB. The parent later recovered its already-registered current capture and verified the raw pointer plus exact file/exported-object GUIDs; no zero-effect result follows. A graph import establishes reachability; selected effect and runtime activation require their own trace. The linked projectile, attachment/modifier, ammo, optic and weapon-balance atlases remain in Stage 1. Zoom, PiP, FOV, glint and zeroing receive explicit optic-owner coverage. This root pass does not exhaust the weapon frontier.

## 1.4.3.5 update review (30 September 2026)

Head 4909002 is a new snapshot under the maintained update procedure. The captured
weapon-folder set has 19,846 byte-identical assets against retained old raw, including
88 bullet records. No weapon balance value change is established in that set. The
patch summary is not content evidence: 371 of its entries have unchanged raw bytes.
The 41 raw differences elsewhere are 38 known-noise/build-identity changes and three
non-gameplay store-configuration changes. One killswitch comparison uses release Head
4892017; the other 40 use hotfix Head 4892087.

This is not a global no-change result. Old raw is absent for 753 summary entries,
including 110 catalog-hash changes and three material grids. Current bounded grids
agree across maps but cannot prove unchanged damage multipliers across the update.
The announced APHEI/carrier damage restriction and AI water-navigation fix remain
unverified against retained old raw. The APHEI owner search (L3033, 30 September) ended
exhausted without an exact owner; no lead has traced the AI water-navigation fix (L741
asked about water-target damage, a different question). No site numeric data was changed.
See the [dated update receipt](../../reference-data/provenance/frosty-update-1.4.3.5-2026-09-30.json)
for hashed reports, scope and proposed validation steps.

## Weapons site audit census (30 September 2026)

The [L500 audit](../../reference-data/provenance/frosty-2026-09-30-L500-weapons-audit-census.json) finds no family that needs a new extraction after excluding existing field-level reviews. The current `weapons.json` numeric leaves were checked against the earlier leaf ledger and later accepted receipts. The 169 relevant GS/WB/base-projectile raw assets equal their recorded release hashes in 1.4.3.5. Earlier measurements keep their original Head and carry forward by hash; the M433 velocity control was re-read as 630 m/s at offset 416.

No new value-mismatch proposal follows from this census. L107 precision decisions, the reviewed M45A1 damage step, and in-game reload deviations remain as recorded. ADS/deploy/sprint indices are outside `weapons.json`; numeric provenance and unused literals are not displayed stats. The external census was not committed. No worker extraction, source recapture or site implementation was required. The existing reviews retain their native-runtime limits.

## Multiplayer audit scope (1.4.3.0)

Weapon sound profiles are outside the Analyzer research scope, per the
[operator scope decision](../../reference-data/provenance/frosty-2026-09-29-L135-sound-scope-decision.json).

The [archive package census](../../reference-data/provenance/frosty-audit-weapon-bundle-context-2026-09-23.json)
checks all 192 GS/WB/Ability roots for 64 candidate weapons. The 189 roots for the
63 mapped weapons have GlacierMP package assignments. KSG's three core roots have
only the campaign assault sublevel assignment. KSG's folder also contains shared
content, so scope decisions must use individual records. These package assignments
establish archive context, not live inventory or native activation. The
[accepted scope review](../../reference-data/provenance/frosty-audit-ksg-scope-validation-2026-09-23.json)
excludes 19 exact KSG records: five in the campaign assault sublevel and 14 in the
campaign root package. The other 108 KSG-folder records retain their prior scope.

A separate [three-weapon consumer check](../../reference-data/provenance/frosty-audit-mp-consumers-validation-2026-09-23.json)
freshly verifies 13 exact source references for KSG, 590A1 and 6P67. They connect
weapon blueprints, settings, abilities, unlocks and equipment. The four checked
primary/secondary loadout and Conquest/Breakthrough roots have no direct import to
the 12 selected weapon records. This is a bounded direct-reference result, not a
complete mode traversal. KSG's `Art/U_KSG` is captured and decoded; the older
collection-only lookup missed it.

## Damage curves (`PD_*`)

- Each curve stores distance and damage together (`Field_3901db14` distance,
  `Field_42fc0f5e` damage), twice per object: as a point list (`Field_edfc6df6` of
  `Struct_c45202f2`) and as a flat interleaved array (`Field_5279388d`).
- **The two copies can disagree.** In 1.4.2.5 the Interdictor had 170 in the point list
  and 175 in the flat array on the fourth distance. Read both and reconcile.
- The Interdictor has a site curve (`Field_2ad7e688`, registry `TweakableDamageCurve`), a
  second health curve (`Field_6008eb31`) and armor curves (`Field_0bdc38c4`,
  `Field_7e05a1ae`, REDSEC). 1.4.3.0 moved the site curve to 100/80, 120/100, 160/100,
  180/80, 200/80 ([1.4.3.0 record](../archive/FROSTY_1.4.3.0_UPDATE_PLAN.md)).
- Review: [frosty-damage-curve-review-2026-09-13.json](../../reference-data/provenance/frosty-damage-curve-review-2026-09-13.json).

The [23 September projectile audit](../../reference-data/provenance/frosty-site-projectile-2026-09-23.json)
inventories 64 PD assets and compares 63 base curves plus 328 ammo selections.
All stored drag/gravity pairs agree with the captured fields. The two separately
referenced health curves differ in 41 assets; that count is not a comparison of
two copies within the same curve object. For example, PD_556x45mmNATO
`Field_6008eb31` points to a point-list curve with 25/20/16.7 damage, while
`Field_2ad7e688` points to the named tweakable curve with flat values
26.05/20.67/17.13 and an empty point list. The selected flat curves are function-equivalent to the site
for 62/63 bases and 324/328 ammo selections under `damageAtRange`; comparing
point counts alone would incorrectly flag three more weapons.

M45A1 is the remaining functional difference. Both referenced current curves describe a
54–75 m ramp from 14.3 to 12.5, while the site retains 14.3 through 75 m. This is
the documented transformation supported by the 13 September damage/BTK test,
not a newly established error. At 60 m the competing values are 14.3 and about
13.7857; at 74 m they are 14.3 and about 12.5857. Keep the observed step until a
current-build test contradicts it. Four M45A1 ammo selections share this curve.
The dated Sym disagreement count does not establish a build change by itself.

## Hit zones

- Multipliers are in the level material grids, not in weapon assets. Read the grids as
  raw EBX with the bounded reader ([Tools](TOOLS.md#raw-ebx-scripts)); never export them
  as XML.
- `site-scripts/frosty-hit-zones.py` maps each weapon/ammo projectile material to the head,
  torso and limb arrays. At the 1.4.3.0 run ([receipt](../../reference-data/provenance/frosty-hit-zones-2026-09-15.json)):
  63 weapons and 328 ammo choices; both maps (MP_Abbasid, MP_Badlands) agree. The site
  file now also lists the four Season 5 weapons.
- 2.1.1.0 (L4065A, 30 October): the Mk 24's WB `DamageProtectionMultiplierIndex` is 12 (the
  launch weapons' 11), which selects head 1.57 on both grids against 1.4 at index 11 (M4A1 control);
  the site's `hit_zones.json` holds 12 and 1.57, and the operator confirms the higher multiplier
  is intended. The four Season 5 WB files carry the default heat block (HeatPerBullet 0) and
  base-projectile limb arrays of 0.84 / 0.67 (ELR-40) / 0.84 / 0.84, equal to the site.
  [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4065A-season5-loose-ends-elr40-mk24.json).
- 1.4.3.0: the Interdictor projectile material moved 781 → 784 and its limb multiplier
  0.67 → 1.0; headshot stays 1.75.
- 2.1.3.0 (16 December 2026): all 34 multiplayer grids changed by catalog SHA-1. The Abbasid and Badlands
  grids hold the same soldier multipliers and collateral row as before: all 69 weapons and 366 ammo choices on the site match,
  collateral included: 364 stored values and the two M357 Trait choices that use the ammunition's class value.
- Evidence: [frosty-hit-zones-2026-09-15.json](../../reference-data/provenance/frosty-hit-zones-2026-09-15.json)
  and the material-grid inventory
  ([frosty-material-grid-inventory-2026-09-14.json](../../reference-data/provenance/frosty-material-grid-inventory-2026-09-14.json)).

### Hit capsules and target zones (L99, 27 September 2026)

`GlacierSoldierBoneCollision` (imported by `Glacier_Soldier`) holds 11 hit
capsules: Head (material 24), Neck (115), Spine (25) and eight limb bones (26),
with no hands or feet. Each stores an offset and two floats read as length and
radius, for example Head 0.06/0.14, Neck 0.005/0.225 and Spine 0.25/0.22. The
chest multiplier 1.0 comes from material 115 on all 328 selections. Spine uses
the abdomen value, which equals limb.

Placed on the `SKE_Soldier_3P` bind pose, the head capsule is larger than the
target artwork's head (about 760 vs 539 cm², top about 186 vs 178 cm); this
compares with the artwork, not the in-game helmet or animated pose. The Spine
capsule, not the chest capsule, covers the centre line from 108 to 136 cm. The
site draws that band, including its default chest aim point, as chest.
This holds under both offset readings; it is a candidate until an in-game
damage-number test. [Receipt](../../reference-data/provenance/frosty-2026-09-27-L99-soldier-hit-capsules.json).

## Projectiles and ballistics

- All 63 base projectiles have gravity −9.81 (`Field_d9d33d20`) and drag 0.0035
  (`Field_30c37c24`), named by the registry on 61 weapons and matched raw on RPK74M and
  VSSM.
- 25 projectile-swap branch records: 14 with drag 0.0035, 10 with 0.002, one with 0.0025
  (SV-98 Perst4 → `PD_SP_Enemy_762x54mmR_Bolt`, outside the ammo map).
- `site-scripts/frosty-ammo.py` checks and writes per-weapon/ammo projectile links
  (`data/ballistics.json`). It rejects stale XML hashes, missing ammo attachments, roster
  mismatches and SP projectiles. 1.4.3.0 changed only labels and hashes.
- Two unsupported Lightweight ammo choices (M60, M121 A2) were removed: no Frosty
  attachment, and the operator confirmed the game does not offer them.

### Unassigned projectile fields (L136, 29 September 2026)

The [six-family source trace](../../reference-data/provenance/frosty-2026-09-29-L136-projectile-candidate-fields.json)
pins Head4892017 and verifies 54 float32 values plus six local-pointer reads.
Each `Class_23637dce` wrapper has four checked fields and a `Field_538b9219`
link to a local `Class_3d3dd0d2` body with five floats. Their roles and units
remain unassigned. The arrays below use these explicit field orders:

- Wrapper: `556dd6d1`, `ee5ca261`, `5c031026`, `4f720886`.
- Linked body: `1f61855d`, `832e839f`, `97755b2a`, `2f621799`, `f8149be8`.

| Projectile under `Common/Hardware/Weapons/_Bullets/` | Wrapper values | Linked-body values |
|---|---|---|
| `PD_556x45mmNATO` | 20, 100, 150, 0.8 | 0.1, 10, 12, 100, 1 |
| `PD_68x51mm_MG` | 20, 20, 150, 0.8 | 0.1, 15, 12, 100, 1 |
| `PD_.300WinMag` | 20, 20, 150, 0.8 | 0.1, 20, 12, 100, 1 |
| `PD_762x51mmNATO_Semi` | 20, 20, 150, 0.8 | 0.1, 15, 12, 100, 1 |
| `PD_12gaNo01Buck275_Pump` | 20, 20, 150, 0.3 | 0.1, 2, 12, 100, 1 |
| `PD_.44Magnum` | 20, 20, 100, 0.8 | 0.1, 12, 12, 100, 1 |

The decimal display is rounded; the receipt retains exact float32 values, bytes,
typed owners and offsets. The six WB imports reach the corresponding candidate
families from site metadata, but this pass did not follow `PrimaryFire.Shot`
selection. M2010 also imports `PD_SP_Player_.300WinMag`. This limit does not
supersede the existing base-projectile selection evidence used by the site generator.

No suppression or near-miss function is identified. The older SDK
`WeaponSuppressionData` has four members; its names cannot be assigned by order
to this five-float body. A comparison needs independent current field roles and
the applicable selected-chain evidence. No new site value or capture is proposed.

### Zeroing on 2.1.1.0: singletons and the ELR-40 CustomZeroing (L4072, 30 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4072-zeroing-singletons-2110-proposal.json). All 67 WB zeroing lists raw-checked (521 reads); the 63 launch lists equal 1.4.3.0. 54 weapons carry a single distance (21 x 100, 21 x 60, 9 x 75 on the launch weapons; Mk 24 100, Z84M 100, RSPR 60) and 13 carry the bracket 100 to 500 (12 launch plus the ELR-40). `CDX40_WB` `Field_4449ee55` CustomZeroing (boolean at +442) is true, the only one of 67; RangeFinder is false on all 67; the FN Elity package `WPM_RGT_RangeFinder_W10` sets both true (+344 / +345). Whether the ELR-40 zeroes without the sight is the operator's observation, not a source fact; no consumer is traced. Site today: a null zero is bore-relative (`sim/ballistics.js` line 94) and `ui/app.js` applies a zero only to DMRs and Sniper Rifles (13 weapons, default 100 m), so 54 weapons are bore-relative. M4A1 (590 m/s, site solver): bore-relative -3.97 / -18.05 / -46.45 cm at 50 / 100 / 150 m against +2.37 / -5.36 / -27.42 cm with its 75 m zero; PW5A3 (60 m) -17.30 against -37.74 cm at 100 m; the mean 100 m shift over the 54 singletons is +16.6 cm. Proposal: apply the singleton as the default zero in the Soldier Target view (bracket defaults stay 100); the units are an assumption (no in-game menu-label evidence is in the repo); validation is one firing-range M4A1 iron-sight shot at a 100 m plate centre (about 5 cm low under the 75 m zero, about 18 cm low bore-relative).

### Zeroing source configuration (1.4.3.0, 23 September 2026)

All 63 captured weapon blueprints contain a zeroing block. Twelve (six bolt-actions
and six DMRs) link directly to named GRX `Shot.Zeroing` records. Their named values
are minimum custom distance 100, maximum 1000 and custom delay 0.4; rangefinder and
custom zeroing are false, and rangefinding in ADS only is true. All 12 named
minimum/maximum/delay values match the raw block. The other 51 blocks have null
GRX anchors; do not fill those anchors from another weapon.

The raw `Field_410f6aa8` lists follow weapon families:

| Source family | Weapons | Raw integer list |
|---|---:|---|
| Sidearm, shotgun, SMG | 21 | `[60]` |
| Carbine | 9 | `[75]` |
| Assault rifle, machine gun | 21 | `[100]` |
| Bolt-action, DMR | 12 | `[100, 200, 300, 400, 500]` |

The list is inside the zeroing block, but its name, units, indexing and active
selection are not established. The 51 unanchored blocks store raw scalar values
−1/−1/0.01 where the named group has 100/1000/0.4. Do not interpret −1 as an
unlimited distance or 0.01 as measured timing. Layout warnings remain.

This is a candidate input for later bullet-drop/aim-point research. It does not
justify adding a correction to the ballistic model yet. Check the effective zero,
attachment state and native correction with controlled impacts before implementation.
[Extraction and exact source identities](../../reference-data/provenance/frosty-zeroing-parameters-2026-09-23.json);
script: `scripts/frosty-zeroing-review.py`. Three representative XML lists match
the raw lists (M2010 ESR, M4A1, FiveSeven).

The [site comparison and predictions](../../reference-data/provenance/frosty-site-zeroing-2026-09-23.json)
now checks all 63 list pointers through their selected descriptor fields and typed
EBXX array entries. All 12 named blocks map to the site's DMR/sniper identities.
The site's configurable 100 m default is not an established game default. The
inspected WB flags, GRX children and HUD binding do not supply the selected spawn
distance. Record the untouched-spawn HUD state before changing zero settings.

The other 51 weapons expose a separate model gap: `ui/app.js` supplies no zero
distance, so `sim/ballistics.js` predicts a bore-relative trajectory despite the
stored singleton lists. If a singleton controls an active fixed zero, the target
prediction would change. At 100 m, the current M4A1 base model gives −18.045 cm;
using its stored 75 m candidate gives −5.357 cm. SGX gives −43.962 cm relative to
the bore or −20.151 cm with its 60 m candidate. These use the site's drag/gravity
solver, base velocity and standard projectile. They omit sight height and do not
establish native correction. Controlled impacts can distinguish the tested
behaviors; they cannot prove which serialized field the engine consumes.

The SDK defines `WeaponZeroingModifier` with `Modes` and `DefaultZeroingDistance`,
so a default would come from a modifier, not the WB block. A structural search of
every captured modifier object found no instance of that shape; nothing in captured
data overrides the default. The engine default is probably the first list entry
(100 m, the site default); this is not proven.

L53 software check: VSSM Penetration and Frangible with other site defaults
cannot solve the selected 500 m zero inside the current +/-0.1 rad bracket.
The helper returns null and the target display substitutes zero offset. The same
model with a wider bracket solves at 0.112973 rad and gives +10.73 m at 100 m.
Propose robust bracketing and an explicit unavailable state for operator review;
this does not establish native zeroing. [Receipt](../../reference-data/provenance/frosty-2026-09-24-L53-zeroing-bracket.json).

## Collateral

- Base index: named WB `DamagePenetrationMultiplierIndex`. Steps: `Class_d11a23a2`
  `Field_fbfacac9` (P05/P10/P15 = 1/2/3).
- Table: `Class_6aa794ef.Field_c52d90b8` (raw offset 24) holds
  `[0, 0.166667, 0.25, 0.333334, 0.500001, 0.571429, 0.666667, 0.750001, 0.833334, 1]`
  for every checked projectile and body material on both maps. The
  `CollateralMultiplierAttributeDelegate` resource `FB59FAF31E5E634B` has the same ten
  values at byte 140.
- Rule: base plus steps, clamped to 0..9 (operator confirmed). M121 A2 Tungsten:
  6 + 3 + 1 = 10 → 9 → 1.00. `scripts/frosty-material-grid-read.py` checks and writes the site values.

The [L40 prior-evidence review](../../reference-data/provenance/frosty-2026-09-24-L40-collateral-route-review.json)
found no new link from the named index to native table selection. Keep the
operator-confirmed clamp separate from that unresolved source route.

### Ricochet and cover penetration census (L4078, 30 October 2026, 2.1.1.0)

[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4078-ricochet-penetration-census.json). "ricochet" has 0 hits in both string tables; "penetrat" has 18 (2.1.1.0) and 17 (1.4.3.5), all in ten `AD_Ammo_*` descriptors that describe damage to soldiers behind the target, which the site already models as collateral. The WB `DamagePenetrationMultiplierIndex` is 6 on 46 weapons, 4 on 14, 3 on 4 and 5 on 3 (all 67 raw-checked); the site collateral recomputes 327 of 327 values. Control: grid cell 276 to 25, `Class_6aa794ef.Field_c52d90b8` element 7 (M4A1 base 6 plus `WME_Penetration_P05` step 1) reads 0.750001 in both grids, the site's `COLLATERAL_MULT_OVERRIDE.m4a1.standard`. Grid populations: `Class_6aa794ef` 25 objects in 1,629 cells; `Class_7d765f18` 150 objects, Boolean true on 99; `Class_d4177d69` 1,655 / 1,621 objects with nine distinct `Field_4782a5a1` values. `Class_7d765f18` is `MaterialRelationPenetrationData` and `Class_d4177d69` is `MaterialRelationDamageData` ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)); the flag is read per surface in L4140 below. No expression-graph listing has a ricochet or penetration input. Out of scope: `GRX_Characters` rows `DeflectedBullets` (true) and `DeflectedBulletsProjectileIndex` (3).

### Surfaces flagged as never penetrated (L4140, 23 December 2026, 2.1.3.0)

[Receipt](../../reference-data/provenance/frosty-2026-12-23-L4140-surface-penetration-flags.json). The grid stores one flag, `NeverPenetrate`, per bullet material and surface material. Surfaces were identified from 331 world physics files.

| Flag | Surface material ids and what uses them |
|---|---|
| Never | 188 rock, asphalt, brick and concrete rubble; 360 sandbags, gypsum stacks; 416 cinder block; 297 drywall, plaster and roof-tile pieces; 354 sofas, bamboo fence, drywall pile; 298 container, barn blocker, curtain rod; 519 explosive barrels; 34 materials in all |
| None stored | 463 cardboard boxes; 376 tarp fence; 296 curtains, bushes, hanging tarps; 266 and 285 bottles, monitors, paper; 424 corrugated sheet; 267 oil barrels, wooden doorways, camo netting, a brick row |
| Stored as false | 20 broken-off debris, 107 water, 477 vehicle glass or plating, and 108, 189, 350, 478 (not identified) |

- **The weapon makes no difference on world surfaces.** Fifteen infantry bullet materials, from pistols to machine guns, slugs and flechette, share the same 34. Bolt-action, 5.56 bolt and Interdictor rounds add one (238, not identified).
- **No stored flag does not mean blocked:** rifle bullets have none against soldier materials, and those collateral hits are operator confirmed. It does not prove a bullet passes either; thickness and other rules are not in this table.
- Test: shoot a target through a cardboard stack or tarp fence, then through sandbags. The first may hit; the second should never.

### Material-pair candidates (L128, 29 September 2026)

[L128](../../reference-data/provenance/frosty-2026-09-29-L128-primary-material-pairs.json)
joined six base primary projectile materials (AK-205 276, M433 277, M39 EMR 498,
M2010 ESR 290, Interdictor 784, DB-12 buck 279) to 11 target IDs on Abbasid and
Badlands: 132 cells. Record presence and present values match between maps.
Of 66 source/target pairs, 50 have the candidate penetration record on both maps
and 36 have the candidate damage record; absent records remain unresolved.

`Class_7d765f18.Field_b162a322` at +24 is a descriptor Boolean, false in all 100
present map occurrences. The old helper calls it `NeverPenetrate` and inverts it
to generate `CanPenetrateTargets`. The name is supported by [L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026); the inversion is inferred. Its separate inherited +0 block is 24 opaque
bytes, with no declared permission enum in the inspected descriptor chain.

The candidate damage record's `Field_4782a5a1` at +40 is f32. For target IDs
24/25/26/115, DB-12 buck stores 0; M2010 ESR and Interdictor store 1; the other
three store 0.9 or 1. It is `DamagePenetrationMultiplier` ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)). These are source differences, not wall damage or
pass-through results. Target-material names and the consuming equation remain
unresolved. An opaque numeric-ID table is not yet a useful Analyzer comparison,
so no feature is proposed. Do not combine these candidates with the site's
operator-confirmed body-collateral percentage. Reopen for an authoritative field
association and a concrete consumer route that resolves a weapon comparison.

[L130](../../reference-data/provenance/frosty-2026-09-29-L130-grid-speed-candidates.json)
inspected the nine Abbasid objects labeled `BelowSpeedModifier` by the prior
inventory (`Class_d686a7c7`). Their two descriptor f32 fields are
`Field_52bf99dc` at +24 (0–2.5) and `Field_d160f72c` at +32 (approximately
0.1–10); the inherited 24-byte prefix remains opaque. All nine objects have raw
checks. The bounded inventory records no direct grid-cell occurrences of this
type, and the six specified base-primary WB/projectile/material joins did not
establish a connection to it. No velocity threshold, range effect or field units
follow from the type label. This is a limit of the inspected route, not global
absence or inactivity. Reopen for a concrete pinned primary-projectile association
and consumer; the L128/L130 grid line is parked after two leads without a
correction or useful comparison proposal.

## Controller recoil

`GRM_Recoil_Controller_03` holds 0.95 (`Field_bbbfe9cc`, enabled) in both aim states from
2.1.1.0 (EA: gamepad recoil compensation 11% to 5%; [checklist](../updates/2.1.1.0-checklist.md)
E3); the 1.4.3.5 value was 0.8836. It was bound on 57 weapons at 1.4.3.5. L115, M2010 ESR,
Mini Scout, PSR, SV-98 and Interdictor have no binding. The raw branch values (53 × 100,
2 × 1001, 1000, 28) are `Int32`, not a named input enum. The site uses 0.95 (0.8836 before
2.1.1.0) as its controller amount multiplier at the operator's request; native activation
is not decoded.

[L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json) (14 October): of the 110 gun-sway modifier roots in 1.4.3.5, `GRM_Recoil_Controller_03` is
the only one whose shared header integer `Field_94752c29` is not 0 (it is 2, at object offset
32, unchanged in 2.1.1.0). A device or platform selector is the natural reading; the
enumeration is not decoded, and the six sniper rifles still have no binding.

The [L19 raw and registry check](../../reference-data/provenance/frosty-2026-09-24-L19-controller-recovery-operand.json)
finds a distinct 0.8836 multiply operand on `Field_54ba3947`, named
`VerticalRecoilDecreaseMultiplier`, in both aim states. The horizontal counterpart
has neutral operands. This field is distinct from `RecoilDecreaseNorm` and
`RecoilDecreaseFactor`. The site platform factor changes amount; its recovery
calculation uses the same decay factor for both axes. A separate vertical recovery
effect is a source-backed candidate, not a verified equation. Capture10 now
compares axis-specific return at matched initial displacement before any change.

The [L21 base check](../../reference-data/provenance/frosty-2026-09-24-L21-neutral-base-recovery-axes.json)
finds both axis multipliers at 1.0 in each aim state of the 63 release site GS
sources. Omitting those neutral base fields causes no numeric difference within
this scope. This does not remove the separate controller-modifier question.

**Aim assist (L118, 29 September).** The catalog has 49 aim-assist routes (32 with
release-pinned raw EBX). All 63 site weapon bodies import one shared soldier aim-assist
object at the unnamed `Field_c3a2561e`, and the 27 release-pinned aiming controllers
reference one NoAssist object (55 attachment parts import 21 of them), so the captured aim
assist does not vary by weapon or optic. The controller recoil control above reproduces
(0.8836 at offset 1196). Runtime activation and precedence between weapon and optic
settings are unresolved; no site value follows.
[Receipt](../../reference-data/provenance/frosty-2026-09-29-L118-aim-assist-links.json).

## Weapon metadata

The [23 September label/source review](../../reference-data/provenance/frosty-site-base-fields-detail-2026-09-23.json)
identified the GGH22 mismatch: its localized description says `.40 caliber` and
its WB selects `PD_.40SW`. The site label is now `.40 S&W`; this run does not
change it or the projectile binding.

The [L42 text check](../../reference-data/provenance/frosty-2026-09-24-L42-caliber-text.json)
links the SOR-300SC `.300 BLK` and M45A1 `.45 ACP` labels to exact localized
descriptions through raw StringIds. This supports the words, not a typed caliber
field or ballistic mechanism; both metadata records retain layout warnings.

The [L54 text check](../../reference-data/provenance/frosty-2026-09-24-L54-sidearm-caliber-text.json)
verifies `.32 ACP` in the exact vz. 61 description. Its stored `7.65×17mm` label
uses different wording; the text alone does not establish equivalence or an error.
Exact source wording is an operator-review option, with no mechanics claim.

[L55](../../reference-data/provenance/frosty-2026-09-24-L55-rifle-caliber-text.json)
adds M39 EMR `7.62x51mm` (without `NATO`), SVK-8.6 `8.6x70mm`, and Interdictor
`10.4x83mm`. Their named-label equivalence remains unresolved. M2010 ESR and
SV-98 StringIds have no entry in the retained English table; this is a precise
localization gap, not whole-source absence. Metadata layout warnings remain.

[L58](../../reference-data/provenance/frosty-2026-09-24-L58-remaining-caliber-text.json)
screens 39 remaining AR/carbine/SMG/LMG descriptions: nine dimension phrases,
NVO-228E `7.62 Soviet`, SCW-10 `10mm`, and partial UMG-40 `.40 caliber`.
All 12 candidate chains pass raw checks; the other 27 descriptions contain no
explicit caliber wording. Text does not establish NATO/S&W suffixes, label
equivalence, a typed cartridge field, or ballistic behavior.

L50: the exact M87A1 source choices have separate localized `#01 Buckshot` and
`#00 Buck` names, while its stored `cal` is `12ga (00 Buck)`. Consider removing
the fixed ammo suffix during operator review; no direct current JS/HTML consumer
was found. This does not establish physical shot size, typed gauge, or a native
default; the metadata layouts remain ambiguous. [Receipt](../../reference-data/provenance/frosty-2026-09-24-L50-shotgun-caliber-label.json).

## Regeneration and spotting

The [L38 targeted recheck](../../reference-data/provenance/frosty-2026-09-24-L38-spotting-candidates.json)
confirms ordinary/SP-prefixed minimap operands of 0.14/0.1 on the existing four
CQB/Lightened suppressor choices. Their conditional 21/15 m distinction does not
resolve activation or composition; reuse rank 1 without changing the site factor.

- **Regeneration.** `GRX_Glacier_Soldier` `RegenerationDelay` = 5. Frangible and
  Flechette source operands are 4 and 2 (the prior review covered 58 and 4 choices).
  The [23 September raw review](../../reference-data/provenance/frosty-regen-2026-09-23.json)
  rechecks the base and the Frangible/M1014 Flechette selector/import chains. The
  site adds these values and shows 9 s and 7 s. Native addition, activation and
  hit-reset behavior remain unverified.
- **Spotting.** In minimap/world order, suppressor operands are 0.14/0 and VSSM
  operands are 0.06/0. All 13 captured Subsonic packages import two separate effects:
  0.4285714/1 and 1/0.5. The old single-effect summary omitted the world reduction.
  The site already uses both factors. It hardcodes bases of 54 m (world) and 150 m
  (minimap) in `sim/applyAttachments.js`, then multiplies barrel, muzzle and ammo
  factors. EA's [1.2.1.0 patch notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-2-1-0)
  corroborate the historical 54 m world value for weapons with neither a suppressor
  nor a flash hider (previously 75 m), and the 21 m suppressed minimap value
  (previously 15 m). The per-weapon blueprint fields below now supply source
  evidence for the bases; native composition remains unresolved. For weapons
  with a 54/150 base, model predictions include 21 m suppressed,
  about 64 m Subsonic, and about 9 m
  with both on the minimap.

### Spot-on-fire base ranges (1.4.3.0, 23 September 2026)

Each inspected weapon blueprint stores a two-float block consistent with its
spot-on-fire bases. The main WB object (`Class_542ac52c`) holds `Field_5ebda408`:
`Field_9918e670` maps to the world (3D) range and `Field_31022dc5` to the minimap (2D)
range. These roles are inferred from the values and modifier family; the native
consumer remains undecoded. The block contains only these floats, with no named
GRX anchor found in the inspected structure
([source report](../../reference-data/provenance/frosty-spot-range-bases-2026-09-23.json)).

| World / minimap | Weapons |
|---|---|
| 54 / 150 | 61 of 64 candidates |
| 27 / 64.285713 | M45A1, Skorpion (vz61) |
| 75 / 150 | KSG |

- M45A1 and Skorpion match 54 × 0.5 and 150 × 0.4285714 within float rounding.
  Their Analyzer descriptions identify subsonic cartridges. This supports a built-in
  range reduction; it does not establish the native calculation.
- The captured KSG blueprint has the older published world value of 75 m. This
  exact blueprint is among the reviewed single-player exclusions; that disposition
  does not apply to the whole KSG folder.
- The `WME_SpotRange_*` packages (`Class_0045e7fa`) carry only factors: minimap
  `Field_d98b0371`, world `Field_6f8d5f40`, priority `Field_3f680d24`. Their native
  application to the blueprint values and their composition still need validation.

**Site impact.** `sim/applyAttachments.js` hardcodes 54/150 for every weapon. Neither
`m45a1` nor `vz61` offers Subsonic ammo in `data/ammo.json`, so the site shows
54/150 where the source base is 27/64.29. Generating per-weapon bases from WB would
remove this source/model difference; the code is unchanged. Identity rests on
values, block structure and the modifier
class; the native consumer and multiplier composition remain open.

**Later changes.** The site has used 27 / 64.285713 for the M45A1 and vz. 61 since
10 October ([L4008](#l4008---the-stat-screen-confirms-the-m45a1-and-vz-61-spotting-base-10-october-2026)).
At 2.1.1.0 the world base went from 54 to 75 on `HK433_WB` (M433), `MPX_WB` (SGX),
`Minimi_WB` (L110) and `M18_WB` (P18); the minimap base stays 150 and the patch notes do
not mention it ([checklist](../updates/2.1.1.0-checklist.md) U24). The operator saw 75 m on
the in-game panels, and the site uses 75 / 150 for those four (site
[bug 17](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/ATTACHMENT_BUGS.md)).

The [current spotting review](../../reference-data/provenance/frosty-spotting-reviewed-2026-09-23.json)
records release operands separately from fresh hotfix feature/expression captures.
`FL_Soldier_SingleFeature_8_WeaponFireSpotting` imports `SimEx_WeaponFireSpotting`.
The expression references the exact named `SpotOnFireDuration` value 0.4 and
`SpottingAllowed` default true. Its compiled resource ID is `2715dacdf212b88f`, also
seen in the older trace; equal IDs do not prove equal compiled bytes. No runtime
range formula follows from those references or from unrelated occurrences of 150.

M2010, M39 and HK417 shared blueprints import SP-prefixed suppressor packages with
the 0.1 minimap operand at priority 9001. The ordinary operand is 0.14 at priority 9000.
Neither the prefix nor the priorities establish mode exclusion or multiplication.
The [patch-note comparison](../../reference-data/provenance/frosty-spotting-patch-context-2026-09-23.json)
shows that a 150 m base gives 21 m with 0.14 and 15 m with 0.1. This is consistent
with the published before/after distances. It makes older tuning a useful
hypothesis for the 0.1 packages, but does not establish that they are obsolete or
inactive. The patch notes do not resolve Subsonic combinations or effect priority.
The old 0.014 candidate remains a composition question. The
[ranked capture plan](../working/BF6_CAPTURE_PRIORITIES.md) puts spotting and
regeneration first because they can test current displayed assumptions.

No serialized reader of the per-weapon base was found. Only the 119 WB roots hold
`Field_5ebda408` and its two range fields; no modifier class carries them.
`SimEx_WeaponFireSpotting` reads `SpotOnFireDuration` (0.4) from `GRX_Glacier_Soldier`,
`SpottingAllowed` from `MUT_UI` and the weapon fire event state, but not the range.
The range is therefore read natively, and product-versus-minimum composition can only
be settled by the rank-1 capture ([receipt](../../reference-data/provenance/frosty-source-leads-2026-09-23.json)).

### Shared soldier settings (1.4.3.0, 23 September 2026)

The [reviewed soldier trace](../../reference-data/provenance/frosty-soldier-settings-reviewed-2026-09-23.json)
records exact registry imports in `Glacier_Soldier` object 55: regeneration delay 5,
rate 10 and amount 0. This establishes the source binding, not a healing equation.
The containing layout remains provisional; the wrapper fallback 0 must not replace
the referenced registry value.

The same object binds `HeadshotMultiplier_PerTeam` and `BodyshotMultiplier_PerTeam`.
Both source records have scalar default 1 and 33 array entries of 1. The shared mutator
registry also contains named per-team damage, maximum-health, regeneration-allowed
and regeneration-rate controls. Their defaults do not establish the active values
or team indexing in a match. These controls make mode/server settings relevant to
damage and regeneration capture interpretation.

`SimEx_SetSoldierMutators` and `SimEx_SetSoldierModeSettings` expose squad-revive,
death-flow and swimming settings in the inspected references. They do not provide
the missing direct application path for the health/damage/rate controls. The reviewed
report corrects that premature claim in the initial report. Native application and
standard MP mode overrides remain open.

The [ability candidate review](../../reference-data/provenance/frosty-multiplayer-ability-candidates-reviewed-2026-09-23.json)
adds 17 captured healing, protection and spotting-family assets with 44 exact import
joins. `Affector_FasterRegen` stores local rate/delay/amount fields 30/2.5/0, using
the same field hashes as the base soldier's named wrappers. Override versus addition,
duration and active class selection are not established. `Flak` and `StanceFlak`
store 0.67 and 0.75 in the same unnamed affector field; these are not yet proven
reductions for any particular damage category.

`SimEx_Ability_DamageSpot` imports the named `DamageSpot_Duration` value 8. Its
compiled evaluation remains unread. `Ability_SilentMovement` has no listed affector (the damage-received graph applies `Affector_PathfinderSilence` with parameter 5 for it, [L4091](SOLDIER.md#l4091---perk-and-trait-checks-in-the-compiled-graphs-29-november-2026))
and a null feature reference in this source; its name does not prove a footstep
effect. The ability families reference MP killswitch records, but a killswitch
default does not establish whether a class selects the ability. A GUID-byte scan
found no FasterHealing/Flak ability or unlock callers in 23,970 historical raw files
under 2 MB (five larger files skipped). That partial capture is not proof of non-use.

The [movement review](../../reference-data/provenance/frosty-movement-reviewed-2026-09-23.json)
retains named registry values for `Jump_HorizontalVelocityCap` 8,
`Swimming_DiveSpeed` 1.5 and `SuppressionResistance` 0.75. The bounded root/reference
pass did not establish their standard MP activation or native units/application.
Do not add them to the simulation as effective player settings.

**Jump and combat-dive source context (L132, 29 September).** The release
`Feature_JumpAcceleration` and `Feature_CombatDiveAcceleration` import their exact
simulation-expression objects. Those expressions directly import four named
`GRX_Glacier_Soldier` children. Each child uses local type key
`c03e3ff27f5cfebb73c91d2973a7dfc1` / `Class_d59e68b9`. Its three float32 slots are
raw-verified; values below are shown rounded.

| Registry name | `Field_3ff76ddb` (+64) | `Field_42c8b257` (+68) | `Field_c06d0cbb` (+72) |
|---|---:|---:|---:|
| `Jump_HorizontalVelocityCap` | 12 | 8 | 3 |
| `Jump_MinSpeedForHorizontalImpulse` | 10 | 3.6 | 0 |
| `Jump_StrafeSpeed` | 10 | 0.125 | 0 |
| `CombatDiveDuration` | 2 | 0.1 | 0 |

The slots are UpperBound, DefaultValue and LowerBound ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)).
Units, compiled equations, activation and composition are unresolved.
The named imports do not establish a weapon-ready delay or a loadout-specific
movement calculation. The site's ADS movement ratios and sprint recovery times
provide no mapping for these slots. [Reviewed receipt](../../reference-data/provenance/frosty-2026-09-29-L132-maneuver-source-context.json).

**Landing speed penalty source context (L134, 29 September).**
`Traversal/OnGround/SimEx_OnGround` names `JumpLandingMovementSpeedPenalty`,
`LandingPenaltyProcessed` and `LandingPenaltySet`. Its object 8 directly imports
the three exact GRX children below, using the same typed slot order as L132.

| Registry name | `Field_3ff76ddb` (+64) | `Field_42c8b257` (+68) | `Field_c06d0cbb` (+72) |
|---|---:|---:|---:|
| `Jump_LandingPenalty_Strength` | 100 | 9 | 0 |
| `Jump_LandingRecovery_IncreasePerSecond` | 5 | 0.5 | 0 |
| `Jump_LandingPenalty_MinScaleClamp` | 1 | 0.5 | 0 |

The nine raw float32 slots and their import joins are established. Their roles,
units and composition remain unresolved; 9 is not established as 9%, and 0.5 is
not established as a half-second duration. The compiled resource reference
`cc04055a48e4ccad` is an identity, not a decoded formula or activation proof.
These tuples do not support an effective landing-speed comparison. The jump and
landing inventory line is parked until new consumer evidence exists.
[Reviewed receipt](../../reference-data/provenance/frosty-2026-09-29-L134-landing-speed-penalty.json).

The [LowProfile and suppression verification](../../reference-data/provenance/frosty-multiplayer-final-review-2026-09-23.json)
closes the selected LowProfile chain: Ability → FL → SimEx → both spot affectors.
Their raw operands 1.2 and 0.667 remain unnamed; no delay/duration multiplier is
assigned. The referenced release MP killswitch record is named `Ability_LowProfile`
and stores false. Its effective state and class selection remain unknown.

The Soldier suppression feature points to `PresEx_Suppression`, which has named
`Suppression Wedge` and `Suppression Vignette` VFX members. The separate
`SimEx_SpotOnSuppression` references a mortar `Affector_LockTypeSecretlyGuided` and
the named `KS_DisableSuppressionSecretlyGuidesMunitions` setting (release default
false). The [exact target review](../../reference-data/provenance/frosty-multiplayer-closure-2026-09-23.json)
does not establish whether suppression guides any munition in standard MP.
The presentation and simulation expressions are not treated as the same mechanic.
Their compiled evaluation and activation remain unresolved.

### Mode and map context

The [five-asset registry review](../../reference-data/provenance/frosty-mode-settings-2026-09-23.json)
confirms that `MutatorDatabase_Glacier` imports `MutatorDatabase_CH1`, which imports
`MUT_UI`. CH1 contains 1,046 setting references and 33 other imports; `MUT_UI`
contains 35 setting references. Supported-type entries and tags classify the
records. They do not identify an applied override, active mode or team-array mapping.

The [Conquest/Breakthrough review](../../reference-data/provenance/frosty-mode-roots-2026-09-23.json)
resolves the inspected mode-property imports to `CQ_fNoInteractivityTimeoutOverride`
and `BT_fNoInteractivityTimeoutOverride`. Each target stores 120, 0 and 600 in three
numeric fields; each root wrapper stores a 0 fallback. These individual timeout
properties do not establish a combat-rule override. The hotfix roots join by exact
file/object GUID to release mutator captures; their values are not independently
confirmed for the hotfix. Root layout warnings remain.

The release Breakthrough registry also contains `RetreatersSpotting_NoOcclusion`,
`RetreatersSpotting_InMinimap` and `RetreatersSpotting_InWorld`, each stored true.
These are retreater-specific setting defaults, not proof of general spotting or
live activation. Avoid retreat phases in baseline spotting tests. No named health,
regeneration or combat-damage override was found in the two inspected mode lists.
Compiled/inherited rules and live server selection remain unresolved.

The [bounded map review](../../reference-data/provenance/frosty-map-rules-2026-09-23.json)
captures current hotfix roots for MP_Abbasid and MP_Badlands plus three directly
referenced schematics. Both roots point to their own material grid. The 102 decoded
objects have no direct import of the three specifically tested soldier/UI/mutator
registries. Their default schematic references include round/mode-listener,
lighting and footprint systems. This does not prove equal effective rules on both
maps: inherited rules, compiled schematics and live mode/server selection remain
outside that bounded result. The prior two-map hit-zone/collateral evidence above
is retained; no large material grid was exported through the whole-object reader.

## Spread

### Current site input comparison (1.4.3.0, 23 September 2026)

The [source/site receipt](../../reference-data/provenance/frosty-site-spread-reviewed-2026-09-23.json)
checks all 63 site identities against their captured GS records. All 3,276
comparisons agree: 13 stored fields in ADS and hip, checked against both stationary
and moving/jumping/sprinting source blocks. The moving distribution exponent uses
the site's explicit override where present. Other moving fields agree with the
stationary values that the site inherits.

The check resolves descriptor field offsets and reads the float32 bytes at each
location. It checks 4,096 words in 64 GS bodies, including the unused generic
`DecreaseCoefficient`, `DecreaseExponent` and `DecreaseOffset` fields and the
separate KSG reference. KSG is not a multiplayer site weapon. The report preserves
raw hashes, archive Head, descriptor identity, named registry links, null-anchor
cases and float precision. This establishes configured values, not the native
recovery equation or state switch. The stored `idle*` and `firstShotMul` inputs
still require separate runtime evidence before use.

### Tables and indices

**Jump and sprint columns (L4079, 30 October 2026, 2.1.1.0).** The site's `HIP_SPREAD_TABLE` holds HDA column H1 (`Field_160ef028`, 18 x 7 cells equal) and `MOVING_ACC_TIERS` holds ZDA column 1; `Field_bd300f62` (ZDA column 4) is not in site data. The M433 GS selectors (3, 3) resolve to HDA row 3 and ZDA row 3, whose hipStand 2.432, hipMove 3.04 and ADS-move 0.32 equal the site on 67 of 67 weapons (154 table cells, 201 selector words and 268 GS leaves raw-checked; HDA and ZDA bytes identical since 1.4.3.0). H1 and ZDA column 4 are, by position and by value match with GS `MinMaxDispersion` slots 2 and 11 (named by the registry on 80 owners), the hip and ADS Standing.JumpingSprinting minima: jump and sprint share one label and no dispersion state is Jump, InAir or Slide alone; no registry row names the table fields and no graph listing pairs a motion token with a dispersion token. The table H1 differs from the GS own leaf on all 67 weapons (M433 hip in-air 6.08 against standing 2.432, 2.5x, where the GS leaf would give 1.75x), so one spread-indicator glance while jumping can tell which source governs but cannot separate jump, slide and sprint. [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4079-jump-dispersion-column.json).

- `ZDA_Moving_Weapons` holds the moving ADS rows; GS `MovingZoomedMinAnglesArrayIndex`
  (`Field_d94fe6ad`) selects the row. Hip rows: `UnzoomedMinAnglesArrayIndex`
  (`Field_fe708077`). Column meanings are in the [field map](FIELD_MAP.md#weapon-stats-gs-and-wb)
  and [stat ladders](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/STAT_LADDERS.md).
- Distribution exponent: 0.5 in all 252 source states except Interdictor moving ADS
  (0.67). The site samples `r = spread · U^exponent`.

The [site/shared-table audit](../../reference-data/provenance/frosty-site-constants-2026-09-23.json)
checks source row order through HDA `Field_d37c6521` and ZDA `Field_ed5a92bf`,
then applies all 63 GS selectors. All six named hip minima and three ADS moving
minima agree with the dated Sym 1.4.2.0 snapshot for every weapon. H2–H5 meanings
have this cross-weapon support; H1 has no corresponding named Sym minimum and
remains provisional. These checks establish table values and associations, not
the native movement-state consumer.

### Crouch and prone candidate inputs (L69, 26 September 2026)

The selected HDA hip rows contain crouch and prone minima for stationary and
moving states. The selected ZDA moving ADS row contains crouch and prone moving
minima. The 33 raw words and six HDA/ZDA selector-to-row mappings pass checks;
the current hip standing/moving and ADS-moving minima match the site. Values are
in degrees.

| Weapon (source) | Hip crouch stationary | Hip crouch moving | Hip prone stationary | Hip prone moving | ADS crouch moving | ADS prone moving |
|---|---:|---:|---:|---:|---:|---:|
| M433 (HK433) | 1.824 | 2.432 | 1.216 | 1.824 | 0.32 | 0.32 |
| M39 EMR (M39EMR) | 2.514 | 3.352 | 1.676 | 2.514 | 0.32 | 0.32 |
| DB-12 (DP12) | 1.824 | 2.432 | 1.216 | 1.824 | 0.32 | 0.32 |

Posture labels follow the constants audit's named Sym crosswalk for HDA H2-H5
and the selected ZDA crouch/prone fields, including `Field_97ff0ca4`; equal
numeric values alone do not establish a posture label. These source minima
support an omitted-feature proposal, not native behavior or a claim that current
standing values are wrong. The selected rows expose no posture-specific maxima,
and no stationary ADS posture minima were established. DB-12 pellet-direction
statistics remain unavailable. See
the [L69 provenance](../../reference-data/provenance/frosty-2026-09-26-L69-posture-spread.json).

### Stance change penalties and posture minima on 2.1.1.0 (L4069, 30 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4069-stance-penalty-posture-2110-proposal.json). All 67 GS files x 24 `StanceChangePenalties` leaves raw-checked (1,608 reads): none of the 1,512 values of the 63 launch weapons changed although 56 GS files have new bytes. `GRX_Weapons` carries the rows for 14 owners only (all 360 equal the own value at the L124 index rule); the other 53 use the rule. Profiles: A, 57 weapons, prone 6 degrees over 0.9 s (ELR-40, Z84M and RSPR included); B, five handguns, 3 degrees; C, SOR300SC, L110, DB-12 and Mk 24, 7 degrees; D, M357 Trait. No weapon has a zero prone leaf. HDA and ZDA are byte-identical to 1.4.3.5, the L69 selectors hold, all 18 site `HIP_SPREAD_TABLE` rows equal the HDA rows, and `sim/` and `ui/` never read the crouch and prone columns (`Field_b3ab862b`, `Field_1ef3a223`, `Field_553bcee0`, `Field_39b31415`). M433 hip minima standing / crouch / prone: 2.432 / 1.824 / 1.216 (100 / 75 / 50 percent) and moving 3.04 / 2.432 / 1.824; ADS static minima do not vary with posture (ZDA 0.32 in all three columns). Proposal: a hip posture selector from the existing columns plus a stance-change line (angle and duration), composition (floor added to or replacing the static minimum) stated as unresolved; validation is the drop-prone glance of L4066 (ADS, drop prone: a transient widening over about 0.9 s on a profile-A weapon). The DB-12's GS-named hip minimum (0.784) differs from its selected HDA row (2.432), as on 1.4.3.5.

### Stance change penalties (L120, 29 September 2026)

Every weapon body's GS stores 24 `StanceChangePenalties` leaves: Zoomed and Unzoomed, six
stance transitions (StandToCrouch, CrouchToStand, CrouchToProne, ProneToCrouch,
StandToProne, ProneToStand), each with `MinAngleOffset` (degrees, the unit of the spread
minima) and `Duration` (seconds). [L120](../../reference-data/provenance/frosty-2026-09-29-L120-stance-change-penalties.json)
read all 1,512 values from raw bytes (control: M433 CrouchToProne 6 degrees / 0.9 s at raw
offsets 3216/3220). Prone transitions are 6 degrees over 0.9 s on 54 weapons; outliers are
Carbine/LMG/Shotgun/Sidearm bodies with 7 degrees or 0.6-0.8 s (one per class, for
example DB-12: 7 degrees / 0.6 s on CrouchToProne, 3 degrees / 0.8 s on ProneToStand),
and sidearms mostly 3 degrees (0.5 degrees on one). The eight crouch/stand leaves carry
0.2-1 degree over 0.3 s in the same array. The leaves are elements of a 200-slot array
(`Field_fc724c05`, 16 bytes each) indexed 10 x from + to for Stand 0, Crouch 1, Prone 2,
plus 100 when zoomed ([L124](../../reference-data/provenance/frosty-2026-09-29-L124-stance-leaf-join.json)),
so all 24 joins are exact; StandToCrouch and CrouchToStand hold identical values on all 63
weapons.
No site choice and none of 895 verified release modifier bodies targets these leaves; 93
catalog routes lack pinned raw. Their runtime meaning is unresolved: the names suggest a
transient spread floor after a stance change, but composition with the static minima is
unknown. The 13 September "identical on 9 weapons" note described the nine directly named
registry owners and does not hold for the 63 raw owners. L122 searched for an activation
route and found none in the captured data: the neighbouring GS families are dispersion,
recoil and idle-duration fields, and of 2,316 named registry entries 491 float32 values
equal a penalty duration or angle, 216 inside the family and 275 by value only, which
establishes no shared quantity ([receipt](../../reference-data/provenance/frosty-2026-09-29-L122-stance-activation-route.json)).

### Recovery law

Per branch (aim × stationary/moving), GS `DispersionBehavior` values follow one design:

- Firing: `FiringDecreaseOffset = FiringDecreaseCoefficient × c` with c = 9.72 in hip
  (62 of 64 weapons) and 2.25 in ADS (40 of 64); `FiringDecreaseExponent` 2.5. The other
  22 weapons (bolt-actions, DMRs, pistols, shotguns) have ADS coefficient 0, offset 6.6.
- Not firing: coefficient 0; offset = firing offset × 8/3 (ADS 7.2 for the 40), hip
  12.96. Idle: coefficient 0, offset 25 (hip) or mostly 7.5 (ADS); `IdleTime` 0.6 s hip
  (55 weapons), 0.4 s ADS (62).
- `FirstShotIncreaseMultiplier` 1 and the generic `Decrease*` (1.8/0.25/0.4) are
  uniform. Exceptions: Minigun and Railgun.

All 24 scaling modifiers (12 lights, 7 ADS barrels, 5 bipod) multiply `IncreasePerShot`
and the three offsets by k (0.666667; bipod 0.333333) and `FiringDecreaseCoefficient` by
exactly k^−1.5. With Δ = spread − minimum, `dΔ/dt = −(C·Δ^2.5 + O)` is unchanged when Δ,
the increase and O scale by k and C by k^−1.5. So the power applies to spread above the
minimum, as in the site's `applySpreadRecovery`.

- Sustained fire: `Δ* = max(0, (I/τ)/C − c)^0.4`. M240L hip (I 0.941, C 0.5, c 9.72,
  600 RPM): about 2.42° above the minimum.
- The engine has three recovery states (firing, not firing, idle); the site has two and
  no idle state. The switch rule is not in the data.
- **AK4D check.** From exported values only, the time from the last shot to the minimum
  is 0.199 s with the not-firing branch, 0.425 s firing, 0.103 s idle and 1.201 s with the
  generic branch. Recordings show about 0.21 s
  ([analysis](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/archive/RECORDING_REUSE_ANALYSIS_2026-09-12.md)), which supports a
  switch to not-firing recovery soon after the burst and no idle before about 0.2 s.
- **M433 ADS check (L4050, 15 October 2026).** The spread indicator through 52 automatic bursts of
  5, 10 and 15 rounds at 120 fps: between shots the spread falls at 2.68 / 2.97 / 3.62 / 4.42°/s at
  0.42 / 0.70 / 0.98 / 1.26° against 2.80 / 3.11 / 3.70 / 4.63 from `2.7 + 1.2·Δ^2.5` (firing branch),
  and after the last shot at 7.13°/s against the 7.2 not-firing offset, starting one shot interval
  after it; peaks within 0.045° of the site law at every shot. The indicator draws the spread radius
  at the lens scale (179 px/° at 5.04x). [Receipt](../../reference-data/provenance/frosty-2026-10-15-L4050-m433-spread-indicator-law.json).

### No per-shot increase: semi-auto and deployed

`GBM_NoIncrease_Semi_P00` and `GBM_NoIncrease_ERG_P00` configure `IncreasePerShot` ×0
for all states. Semi: selector `ba7bb6a2` (`_Ergo/CMU_SemiAuto`), bound in 40 GS files.
The earlier inventory found the ERG modifier in 25 GS files. Its name does not prove
an ergonomic attachment or an exclusively deployed state.

The [23 September raw review](../../reference-data/provenance/frosty-weapon-states-reviewed-2026-09-23.json)
corrects the earlier activation claim. M4A1 GS binds ERG to selector `15cff9ff`.
In its WB, that GUID belongs to `Class_9dfbb158` with mask `0x1`. Condition group
object 56 contains this fire-mode condition and the bipod/mounted conditions
`f6bad488`, `c9d17854`, and `d37fbd7e`; operation object 32 references the group.
This is a source condition graph, not proof that the group sets `15cff9ff` or that
all its branches combine in a particular way. Native evaluation remains unresolved.
The site has one fixed fire mode per weapon and no deployed state.

**VSSM default semi-auto (L63, 25 September 2026).** `CMU_SemiAuto` holds key
`ba7bb6a2` with mask 1. The 40 GS files that bind it cover every weapon with a
selectable semi mode (except EF88 and BREN3), plus VSSM and Skorpion. The other five
DMRs, bolt rifles, shotguns and other sidearms do not bind it. VSSM is the only site
weapon whose default mode is semi-auto that binds it: `GS_VSSM` binds
`GBM_NoIncrease_Semi_P00` (×0 in hip and ADS) at priority 100. The site keeps its
0.398° hip increase per shot. If the condition is active in default semi fire, bare
VSSM hip spread stays at 1.804° instead of rising to 3.004° by shot 10 (peak 3.679°).
The same condition makes the bare semi baseline in the L17 Match Trigger test lack
bloom. [Receipt](../../reference-data/provenance/frosty-2026-09-25-L63-vssm-semi-bloom.json).
**Captured the same day:** the bare VSSM hip reticle widens from 68 to 121 px over 10
shots, so the condition is not active in its default semi mode and the site keeps
0.398°. A second, clean VSSM clip matches the site's hip curve within 0.05° over four
shots at the 133 ms cap, and its slow and fast recovery rates match the firing and
not-firing offsets (1.82 and 12.96°/s); fast recovery starts about one shot interval
after each shot. The bare M433 in manually selected semi shows no widening across 10 hip
shots, consistent with the condition being active after a mode switch
([capture receipt](../../reference-data/provenance/frosty-2026-09-25-L63-L17-semi-bloom-captures.json)).

The same review establishes the following configuration in the M4A1 trace:

- `GBM_NoIncrease_ERG_P00`: four `Field_0084b1d1` blocks have multiplier
  `Field_5695ee1c = 0`, covering both aim and movement states.
- `GRM_BipodDeployed_BTM_P50`: amount exponent tier +10 and direction-variation
  exponent tier −4 in both aim states. Eligibility and native composition still need
  validation before a deployed comparison can use them.
- `GRM_MountedVertical` and `GRM_MountedHorizontal`: identity scalar operands and
  zero tier deltas. Different condition flags do not establish a recoil reduction.
  The `GRM_MountedPlus*` variants are non-neutral (+3 / -2, L108), and
  `GRM_BipodDeployed_Bolt_BTM_P50` is +30 / -5 beside the +10 / -4 above; the root
  booleans differ only in the state flag (`Field_93dd77b9` Vertical, `Field_b0057325`
  Horizontal, `Field_b574fa40` bipod). [L4038](../../reference-data/provenance/frosty-2026-10-14-L4038-gun-sway-modifier-header-flags.json) reads these as the mounted-up, mounted-side
  and bipod/grip-pod conditions of the shared modifier header (the executable's
  `DispersionAsRecoil_OnlyWhenMountedUp/Side/BenefittingFromBipod` vocabulary, [L4039](../../reference-data/provenance/frosty-2026-10-14-L4039-recoil-strings-and-consumes-aim-tweakables.json));
  the non-neutral `GRM_MountedPlus*` pair sets no header flag, so the mounted effect is
  selected elsewhere.
- Mounted ADS reload packages are in WB `Field_0cd9f20f[109:111]`. They contain
  state selectors and boolean effects. Their `Field_3f680d24` values 11/12 are not
  established operation codes or reload speeds; the general field map calls that
  field Priority. No new timing multiplier follows from these records.

### Mounted and deployed recoil (2.1.1.0, 23 October 2026)

The deployed-bipod condition is the `Field_b574fa40` header flag (`BenefittingFromBipod`,
L4038). Three recoil packages carry it, read from the 2.1.1.0 raw capture
(`BF6 Datamining/builds/1.4.3.0/xml/xml-overlay/Common/Hardware/Weapons/_WeaponModifiers/`):

| Asset | Amount exponent | Variation exponent | Bound under |
|---|---:|---:|---|
| `Bipod/GRM_BipodDeployed_BTM_P50` | +10 | −4 | the bipod part selector `a5578cf4` on automatic weapons, DMRs and the L115 (site bug list entry 40) |
| `Grippod/GRM_GrippodDeployed_BTM_P30` | +8 | −4 | the PTT, QD and Classic grip pod selectors on every grip pod weapon |
| `Bipod/GRM_BipodDeployed_Bolt_BTM_P50` | +30 | −5 | the bipod on the six other bolt-actions; also the QD and Classic grip pods on PSR, M2010 ESR, SV-98 and Mini Scout (ELR-40 binds both packages; Interdictor and L115 grip pods bind only `_P30`) |

The `_P30` and `_P50` files differ only in the two amount operands (`Field_4692836a`
0x08 against 0x0a). Grip pods also bind `GRM_Recoil_BTM_P20` (+2 amount tiers) with no
condition, so on an automatic weapon a deployed grip pod totals +10, the same as a deployed
bipod. The five `GBM_Increase_ADS_{30..50}_BTM_Bipod` files are byte-identical apart from
name and GUID (increase and offsets × 1/3, firing coefficient × 5.196152 = 3^1.5); the
suffix carries no value. The plain `GRM_MountedHorizontal` / `GRM_MountedVertical`
modifiers are identity operands, so mounting without a bipod changes nothing in the
files; the only non-neutral mounted effect remains the Steady Aim `MountedPlus` perk
(+3 / −2, L108).

**Measured (operator recordings, 23 October 2026, client 2.1.1.0;
[receipt](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/reference-data/provenance/deployed-recoil-measurement-2026-10-23.md)).**
M277 full-auto magazines on the firing range, standing and rested on the counter, with
no grip, Bipod, PTT, QD and Classic Grip Pod. Camera climb before shot 20, tracked on the
range signs, relative to the two no-grip standing clips (126 px, agreeing to 0.2 px):

| State | Measured ratio | Predicted (`0.9433^tiers`) |
|---|---:|---:|
| Standing with a grip pod (three clips) | 0.80 | 0.890 (+2) |
| Mounted without a bipod | 0.92 | 1.000 |
| Deployed bipod | 0.53 | 0.558 (+10) |
| Deployed grip pods (three clips, 61 to 68 px) | 0.52 | 0.558 (+2 +8) |

The deployed tiers compose as the site's exponent ladder predicts, within the clip-to-clip
spread of about 8%; the deployed bipod and the deployed grip pods are indistinguishable,
as the +10 totals predict; mounting without a bipod gives no deployed reduction. The standing grip-pod ratio read 0.80 at shot 20 against 0.890 predicted from the +2 tiers, but the same clips read 0.895 at shot 15, and no stored operand acts on a fitted, undeployed pod beyond the +2 step it shares with the Alloy Vertical grip (137 pod pairings on 48 weapons read on 2.1.2.5; [L4092](../../reference-data/provenance/frosty-2026-11-29-L4092-grip-pod-standing-recoil-source.json)). The 0.80 is a last-checkpoint reading from two reference and three pod clips, not a further mechanic; the site's +2 stands.
per-shot kick halves deployed (median 3.3 to 4.3 px against 7.0 to 9.6 px). The horizontal
track is not usable (the wall texture repeats at the template search scale), so the −4
variation tier is unmeasured on the M277.

PSR (four shots per clip, feature-tracked camera; bipod, QD and Classic grip pods, no PTT):
the four standing clips and the mounted-without-bipod clip agree (settled net pitch 31 to
34 px); the three deployed clips settle at 5.1 px, a ratio of 0.163 against the predicted
`0.94^30` = 0.156, and are identical to each other, as the shared Bolt package predicts.
The camera trace is a dip, a peak at about 90 ms, an oscillation and a settle by 250 ms;
only the settled net pitch follows the exponent ladder (the 15-frame peak ratio is 0.305).
Horizontal variation did not rise when deployed (jump SD ratio 0.52 against the predicted
1.51 for the −5 variation tier; four shots per clip, weak). Whether the variation exponent
acts with the sign the site assumes is therefore open.

### Idle duration table (1.4.3.0, 23 September 2026)

The [direct GS/table/registry trace](../../reference-data/provenance/frosty-idle-duration-2026-09-23.json)
resolves the source table association. All 63 captured GS assets have
`Field_5b6caeda`, with paired indices (`Field_6138f58f`, `Field_54a69c98`) and two
references (`Field_fdc3ebd3`, `Field_d9d776d4`) to `IDA_Weapons`. In 62 assets, the
same block's `Field_62694562/Field_6b28f68f` points to a GRX record named
`GS_<weapon>.IdleDecreaseTargetDuration`. BREN3 has a null registry anchor; its
table references and indices are still present. The table's folder is `Arrays/ZoomTransitions/`, and the ADS
comparison below supports an ADS-timing relationship.

`IDA_Weapons/Field_1d1fad13` has 20 floats, from 0.483334 to a repeated 0.116667.
The inspected GS indices range from 1 to 6. Both members of each pair are equal.
The later [raw registry binding audit](../../reference-data/provenance/frosty-audit-registry-bindings-2026-09-23.json)
resolves their names through paired field-hash and named-child arrays:
`Field_6138f58f` is `StationaryIndex`; `Field_54a69c98` is `MovingIndex`.
All 62 named GS anchors agree; the array entries and child pointers were also
checked directly in the 6P67 bytes.
Direct zero-based lookup gives candidate values 0.233334 for M4A1 (index 4) and
0.416667 for Interdictor (index 1). These are source lookup candidates, not measured
recovery times: native indexing, units, application and recovery-state switching
remain unverified. Raw containing layouts retain their conservative warnings.

**ADS comparison.** The [idle-table/ADS comparison](../../reference-data/provenance/frosty-idle-table-ads-comparison-2026-09-23.json)
finds that entries 0–7 of `IDA_Weapons`, multiplied by 1,000 for comparison,
match `ADS_SPD_TIERS` minus one 60 Hz frame within 0.001 ms:
483/417/350/283/233/183/150/117 against
500/433/367/300/250/200/167/133 ms. Across 64 raw GS/WB pairs, each weapon's idle
index equals its `AnimationZoomSettingsIndex` in 62 cases and its
`WeaponZoomTransitionIndex` in 61. L115 follows its animation index (2), not its
transition index (1). The two exceptions are VSSM (ADS 4, idle 2) and Interdictor
(ADS 0, idle 1). This supports an ADS/zoom-transition relationship. A
plausible reading is the time over which spread falls to its ADS target on entering
ADS. Do not feed this table into general idle spread recovery (`spreadDyn.*.idleTime`)
without consumer evidence. The relationship is pattern evidence; native units,
trigger state and application remain unverified. VSSM's idle index corresponds to
the ADS ladder's 367 ms step, while its IDA entry is 0.350001. The planned capture
can compare the animation transition with spread settling; they need not finish together.

The [site ADS audit](../../reference-data/provenance/frosty-site-ads-2026-09-23.json)
checks all 63 default site calculations. Interdictor's Basic barrel changes its
500 ms base to 433.334 ms before any grip is selected. Thus a 433 ms default does
not independently support the IDA interpretation. Full Angled and Slim Angled
both give 366.667 ms in the site; their source selector lists have one and two
ADS bindings respectively. Additive composition would predict 300 ms for Slim
Angled, but native deduplication, priority and activation remain unresolved.

Both AZT Main/Alt paths are present in all 63 WBs. Their eight ordered AZTT
children have identical pairs of time fields. The numeric candidate
`ADS_SPD_TIERS[i] = 1000 * AZTT_Ti.Field_a89997ad + 2 * 1000/60`
fits every tier within 0.000342 ms. These are byte-checked source fields, but the
opaque field's meaning and the two-frame adjustment are unproven. Do not turn
this relationship into a confirmed native ADS equation. L125 (29 September) found matching
source values: `FZTT_General_01_T0-T7` (f32 at raw offset 100) hold 0.5, 0.433334,
0.366667, 0.3, 0.25, 0.2, 0.166667 and 0.133334 s, equal to `ADS_SPD_TIERS` within 1.2e-5 ms,
supporting a candidate ADS-in role. This match does not establish the runtime consumer
or exclude a contribution from AZTT; its two-frame relation remains a numeric candidate
([receipt](../../reference-data/provenance/frosty-2026-09-29-L125-fzt-general01-ads-in.json)). The separate SSA sprint
array directly reproduces all 12 sprint timings after seconds-to-milliseconds
conversion, and its exact WB selectors agree for all 63 weapons.

**ADS-out on 2.1.1.0 (L4067, 30 October).** The index re-reads on 67 of 67 weapon bodies (UINT32 at `/Field_db03e8a9/Field_2b6f2936`; the registry names it `WeaponZoomTransitionIndex.Index` on 66 owners, RSAR999 has no row) and equals the site's per-weapon ADS index on all 67; the General_01 and General_10 ladders (16 FZTT files) are byte-identical to 1.4.3.5. Season 5: Mk 24 index 3 (233.334 ms), ELR-40 and Z84M 1 (333.334), RSPR 5 (166.667). No registry row names an ADS-out field or the receiving field of the ADS-time attachment steps (`Field_9540bd8e`, `Field_4692836a` still unnamed), and the nine ADS-time GID/WME assets are unchanged, so attachments are not applied to ADS-out. Proposal: an "ADS Out" Mobility row, base only; validation is one recording (M4A1 index 4 predicted 200 ms against M240L index 1 predicted 333 ms, ADS-in 250 against 433 in the same clip as the control). [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4067-ads-out-2110-proposal.json).

**ADS-out (L114, 29 September).** Each weapon body's raw `WeaponZoomTransitionIndex`
(GRX child `<Weapon>_WB.WeaponZoomTransitionIndex.Index`) equals the site's ADS-in index
(`defAds`) on 63 of 63 weapons and also selects an entry of the shared `FZT_Weapons`
array (`Field_e2c9902e`) that pairs a General_01 zoom-transition array (values matching
the site's ADS-in ladder, L125) and a General_10 one.
The General_10 durations by index are 400, 333.334, 266.667, 233.334, 200, 166.667,
133.334 and 100 ms (General_01: 500 to 133.334 ms), supporting a candidate ADS-out ladder
at the same index. The runtime transition directions remain unresolved. If the selector
drives ADS-out, that gives a per-weapon baseline `Aout`. None of the 55
traced ADS-relevant choice routes of the M4A1 and the six Sniper Rifles references FZT
directly and the `GID_ADSTime` add target is unresolved, so attachment shifts of ADS-out
are not established. [Receipt](../../reference-data/provenance/frosty-2026-09-29-L114-ads-out-transition.json).
L121 traced the ADS-time modifier chains (55 M4A1 and Sniper routes, ten Support-trait LMG
bindings) and found that neither the WME step (`Field_9540bd8e` in WPM entries) nor the GID
step (`Field_4692836a` in GS bindings) names the field that receives it: the WB
`WeaponZoomTransitionIndex` and `AnimationZoomSettingsIndex` are candidates only. If the
steps shift the transition index, the six M4A1 choices checked move from index 4 to 5
(ADS-in 200 ms, ADS-out 166.667 ms); that is conditional arithmetic
([receipt](../../reference-data/provenance/frosty-2026-09-29-L121-ads-time-modifier-targets.json)).

Three representative XML/raw index checks passed, including BREN3's null anchor.
Do not use the parent GRX `[1,0]` array or `Field_8cf424e7` registry values as weapon
indices; the named GRX leaf values are in `Field_42c8b257`.

The exhaustive root inventory now includes 64 candidate GS/WB pairs. It retains
KSG as an additional source candidate without claiming multiplayer availability.
Across these roots, the current raw registry has 5,381 resolved anchor references
and 16,889 equal scalar child/hash pairs, covering 126 field hashes. The 372
non-scalar/no-leaf entries and 55 null child slots remain explicit. Field names
identify configuration; they do not establish native equations or active values.

## Recoil

The [23 September source/site audit](../../reference-data/provenance/frosty-site-recoil-2026-09-23.json)
checks six recovery inputs in both aim states for all 63 site weapons. All 756
comparisons agree. The wider check verifies 3,964 field locations and raw scalar
bytes across 64 GS roots, retaining KSG only as a reference. Site recovery offsets
are all 0.06; KSG's reference value is 0.001. A KSG value must not become a global
multiplayer default.

Named camera spring values have outliers. `SpringConstantZoomed` is 1500 on 57
site weapons, 200 on four, and 1000 on two. Other spring and damping distributions
are in the receipt. These names and configured values do not establish the output
channel or native spring equation. The site's per-axis recovery law and impulse
delivery remain model assumptions; the reset-on-shot clock was confirmed by the pair camera
track (L4048) and the factor runs at 0.8 of the stored operand on four profiles (L4040 to
L4049; see the recovery captures below).

All site weapons store pattern seed 0, pitch/yaw pattern multipliers 0, fade-out
start/end −1, fade factor 1 and first-shot vertical multiplier 1. These values
do not prove that the fields are disabled or unused. Vertical and horizontal
recoil bounds vary. The external evidence compares numerical predictions from
the current recovery law with explicitly conditional spring and seed models.
The next recording must separate aim displacement, camera motion and projectile
spread before selecting a different model.

- Registry survey, 24 November 2026 (2.1.2.0, [receipt](../../reference-data/provenance/frosty-2026-11-24-recoil-registry-survey.json)):
  the per-shot-order lists `VerticalRecoilMultiplierByOrder` / `HorizontalRecoilMultiplierByOrder` are
  empty on every root, so with the neutral seed, pattern, fade-out and first-shot values above no weapon
  stores a fixed pattern or shot-order ramp. `CameraRecoilAmount` / `CameraRecoilWhenZoomedAmount` are
  -1.4 / -0.625 on 64 of 71 roots; the four semi-automatic pistols store -0.25, the two revolvers +0.25
  and the Railgun 0 (the Railgun is also the only non-polar root; it is a battle pickup, not a
  primary weapon). The camera layer has a firing spring and an idle spring: the idle-spring switch
  time equals the shot interval rounded up to 60 Hz frames plus one frame on 41 of 45 automatic and
  burst site weapons (720 rpm 0.1 s, 900 rpm 0.0833 s), so the camera goes idle one frame after the
  next shot was due. The separate 0.0333 s amount switch time is a camera value common to 70 roots;
  it is not the aim-recovery pause (a 33 ms dead time was already rejected on the AK-205 bullet
  holes, L4040: chi-square 208 against 48 for the 0.8 scale). Designer annotations name visual firing-animation modifiers ("Tango6T 60% Push/Kick on
  bolts", "Less kick/push for Canted RDS with NX8", "Procedural Firing 6.0x"); with the executable's
  `ProcVerticalRecoilKick` / `ProcRecoilSettle*` names and the `FB.Wep.Kickback.*` / `RecoilSettle.*`
  animation states they describe the procedural weapon motion that continues under compensation
  (L4087). Its values are not located.
- Recoil amount `Field_22810b21`, direction variation `Field_865174fa`.
- Compensation: the registry rows `RecoilCompensationConsumesAimPitch` and `...Yaw` are true
  ([L4039](../../reference-data/provenance/frosty-2026-10-14-L4039-recoil-strings-and-consumes-aim-tweakables.json), raw-checked in `GRX_WeaponsAndGadgets`; executable tweakables
  `TweakableRefType_GS_RecoilConsumesAimPitch/Yaw`). Counter-aim input is subtracted from the
  recoil state, so compensating also reduces the later recovery; the site's recoil-control
  slider does the same to the delivered vector. The operator saw this in game on 23 November 2026
  (a string pulled down against does not dip below the aim point afterwards). No stored value
  shapes it ([L4086](../../reference-data/provenance/frosty-2026-11-23-L4086-consumes-aim-registry-scope.json)):
  the table has eight rows and no cap, scale, aim-state or input-device row exists in any registry;
  the two switches are read by native code in the shared aiming module (beside `AimEntity`), and
  the animation states declare `FB.Wep.CompensatedRecoilDelta.Pitch` / `.Yaw` (names only). The
  arithmetic is undecoded, but the rule the site's Firing Range uses is observed in game
  ([L4087](../../reference-data/provenance/frosty-2026-11-24-L4087-recoil-consumption-wall-clips.json),
  AK-205 wall bursts at 120 fps, 24 November 2026): opposing input is consumed up to the delivered
  recoil and all other input turns the aim. A burst pulled down against settles within 9 px of its
  start where an uncontrolled one climbs 45 px and recovers all of it; a burst pulled up with the
  recoil drops by the same 42 to 48 px afterwards and keeps its extra 85 to 94 px; an over-pulled
  burst stays low. The sight housing keeps moving with each shot under compensation, so the visual
  weapon motion is a separate layer. Controller and aim-assist input are untested. The executable also names
  `WeaponComponent_RecoilForceTicksBits` (recoil force replicated as a tick count),
  `WeaponAttribute_RecoilSmoothness` and `_RecoilDecayMultiplier` (the two Smooth operands),
  and the `DispersionAsRecoil_*` enumeration; none has a decoded consumer.
- All 62 supported GS records, both aims: `RecoilDecreaseOffset` 0.06,
  `RecoilDecreaseNorm` 1, `ShootingRecoilDecreaseScale` 1, `RecoilDuration` 0.025; hip
  equals ADS for factor and offset. Factor and time exponent form 13 profiles (for
  example 72/1.2, 55/1.023, 104/1.459; 70/4.0 with exponent 0.6 for bolt-actions and two
  shotguns). Half-lives under the site law are 150–330 ms, with no fire-rate design
  target. Some recoil modifiers change amount through tier exponents. Match Trigger also
  carries a recovery-factor operand ([L17](../../reference-data/provenance/frosty-2026-09-24-L17-match-trigger-indirect-effects.json));
  the controller modifier carries a separate vertical recovery-axis operand
  ([L19](../../reference-data/provenance/frosty-2026-09-24-L19-controller-recovery-operand.json)).
  Their runtime composition remains unverified.
- Sniper brakes: `GRM_Recoil_MZL_Bolt_P10` adds 6 amount tiers (ADS and hip);
  `site-scripts/frosty-attachment-effects.py` checks the weapon/brake pairs.

**No stance-gated recoil (L4081, 30 October 2026, 2.1.1.0).** All 64 GS `Recoil.*` registry suffixes (32 per aim state) are Unzoomed or Zoomed only, and all 67 GS files share one recoil structure with no stance field; stance columns exist only for spread. The 62 `WM_*` / `GRM_*` routes (31 GRM roots, 31 WM bundles) hold every recoil exponent add in the GRM roots, gated by mounted side or up, bipod or grip pod, and fire mode (six ERG and Match Trigger roots); the catalog has exactly four `CMU_*` condition assets (MountedVertical, MountedHorizontal, BipodActive, SemiAuto) and none is a stance. Importers by GUID: BipodDeployed 51, Grippod 53, bolt bipod 6, MountedPlus 67, `CMU_BipodActive` 45. `GRX_Glacier_Soldier` has no recoil row. Controls: `GRM_MountedPlus*` +3 / -2 and `GRM_BipodDeployed_BTM_P50` +10 / -4 re-read at the L108 offsets. Exhausted; reopen only on an in-game stance difference the serialized values do not explain. [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4081-stance-gated-recoil-census.json).

### Recovery captures (14 to 17 October 2026, L4040 to L4049)

Bullet-hole pairs and bursts under a 5x optic on the AK-205, LMR27, TR-7 and M433 (four of the
13 factor/time-exponent profiles) all sit on the site law with the factor scaled by 0.8, which the site
applied on 14 October (`RECOIL_RECOVERY_SCALE`). Pairs at 133 to 650 ms and 5/10/15-round bursts:
stored law chi-square about 1100 over 56 observations, x0.8 about 360. Camera tracks at 120 fps confirm
the per-shot clock reset and show a camera layer that rings 7 to 10 frames after each kick and sits a
kick-proportional amount above the holes. Not reproduced by any variant tried (two-pool, rate cap,
time cap, stretched time, lower exponent, dead time): the last tenth of a kick lingering about 100 ms on
the AK-205 and TR-7, and the Lightened Suppressor's x1.2 recovery advantage absent in the LMR27 tail at
350 ms. The spread indicator confirmed the spread law separately (L4050, above). Receipts:
[L4040](../../reference-data/provenance/frosty-2026-10-14-L4040-ak205-recoil-recovery-capture.json),
[L4041](../../reference-data/provenance/frosty-2026-10-14-L4041-lmr27-pairs-second-profile.json),
[L4042](../../reference-data/provenance/frosty-2026-10-15-L4042-recovery-tail-template-fit.json),
[L4043](../../reference-data/provenance/frosty-2026-10-15-L4043-tr7-lmr27-tail-capture.json),
[L4044](../../reference-data/provenance/frosty-2026-10-16-L4044-recovery-law-shape.json),
[L4045](../../reference-data/provenance/frosty-2026-10-16-L4045-tr7-burst-camera-track.json),
[L4046](../../reference-data/provenance/frosty-2026-10-16-L4046-tr7-burst-extents-1x.json),
[L4047](../../reference-data/provenance/frosty-2026-10-16-L4047-m433-profile-capture.json),
[L4048](../../reference-data/provenance/frosty-2026-10-16-L4048-pair-camera-track.json),
[L4049](../../reference-data/provenance/frosty-2026-10-17-L4049-stretched-time-fit.json).

**Where the 0.8 is measured (L4062, 30 October 2026).** The scale rests on four weapons: AK-205
(Carbine), TR-7 and M433 (Assault Rifle) and LMR27 (a DMR in the site data), all on recovery
profiles with decay exponent 1. The other 63 weapons are transfer: 24 share a measured profile
exactly, 39 do not (every LMG, SMG, sidearm, shotgun and sniper). No existing clip constrains the
unmeasured classes: the KS-18K and DB-12 rapid strings are swamped by scatter and mouse input, the
ELR-40 and PSR clips fire about 1.5 s apart, and no pistol clip exists. A bolt-action capture is not
justified: the seven bolt rifles cannot fire twice within 1.27 to 1.88 s, the two scales differ by
at most 0.011 degrees at 300 ms, and at the real bolt cycle the recoil residual is 0 under either,
so no sniper number depends on the scale. The one unmeasured profile where the scale changes a
site number is the pump shotguns (70 / 0.6 / 4: M87A1, DB-12): a 633 ms pump pair predicts 1.57
degrees of separation at x0.8 against 1.21 at x1.0. The smallest capture is in the run folder's
`L4062/capture-brief.md` and waits for the operator; until then the global 0.8 stands.
[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4062-recovery-scale-by-class.json).

### Visual firing animation (L4088, 24 November 2026, 2.1.2.0)

The weapon model's per-shot motion is a separate layer from the aim recoil, with its own values
([receipt](../../reference-data/provenance/frosty-2026-11-24-L4088-visual-firing-animation-values.json)).
It is the motion that continues while recoil is compensated (L4087). The site does not model it.

- **Where.** Each `<Weapon>_WB` holds `Class_76a3b0eb` objects (three on 68 of 70 blueprints) whose member
  `Field_f2d603de` is a 59-member struct. `Common/Gameplay/Soldier/Glacier_Soldier` object 52 binds 54 of
  those member hashes to named animation states, which names them: `a732ab97` Kickback.Amount, `1982d3c1`
  Kickback.Time, `fa6b2996` Kickback.Settle.Cycles, `2abd11c6` Pushback.Amount, `65f78a49` PitchKick.Amount,
  `9aab20d7` Roll.Amplitude, `9923928e` Yaw.Amplitude, `0e7b114c` RecoilSettle.Amplitude, `f00a5d84`
  CameraShake.Amplitude. The full map is in the run folder (`visual-firing-animation/base_field_names.json`).
- **Values differ by weapon.** Kickback.Amount: AK-205 2.2, QBZ 2.75 (2.4 on one set), TR-7 4.9 (3.95 on
  one set), M18 0.757, CDX40 18 and 10. Kickback.Time is 0.0833 s on the three rifles, 0.15 s on the M18 and
  0.33 / 0.63 s on the CDX40. Which of a blueprint's settings objects is the hip, aimed or
  modifier-installed set is not established for every weapon.
- **Multipliers.** `Class_bfd4f199` objects (215) scale push and kick through `Field_149939ab` and
  `Field_e9129d03`, identified by the designer annotation "60% Push/Kick" matching 0.6 / 0.6; the two are
  equal in every object. `WPM_Procedural_GlobalScaling_Primary` stores 0.88 (selector -1) and 0.6
  (selector 0); Tango6T 0.6; Recoil Buffer 0.725; active bipod 0.4; and, from the trace only, mounted 0.525,
  risers 1.2 to 1.4, sniper scopes 0.37 to 0.8.
- **SU-230.** `WPM_SCP_ElcanDR` stored 0.3 at both zoom levels on 1.4.2.5, 1.0005 on 1.4.3.0 and
  1.4.3.5, and 0.55 from 2.1.1.0 (decoded on all six builds, 19 December 2026). 0.3 is the value the
  1P86 LPVO stores on every build, and 0.55 is the PVQ-31 and SDO value. The reduction EA's 2.1.1.0
  notes call incorrect ("no longer incorrectly reduces visual recoil") is the 0.3: 1.4.3.0 removed it,
  together with the stale camera-recoil 10 (L4071 below), and 2.1.1.0 set the scope to its peers'
  value. Lower therefore means less visual recoil, the same direction as the Buffer. The notes name
  six weapons (M433, GRT-BC, M123K, M250, M121 A2, M417 A2); all 56 blueprints that link the part
  link it the same way on 1.4.3.5 and 2.1.1.0, and no blueprint change is specific to those six.
- **Buffer measured in game (creator test, December 2026).** Dr. Smiley Henry's video
  (https://www.youtube.com/watch?v=_RuUNLV6iRY, 04:30 to 06:10) measures RMS screen shake in full-auto
  with and without the Recoil Buffer on six guns: 34% less on the AK4D (514 RPM) falling to 24% on the
  M4A1 and VCR-2 (900 RPM). The stored 0.725 is a 27.5% reduction, inside that range, which supports
  reading the pair as a visual push/kick multiplier. The fall with fire rate is not in the stored
  value (one scalar, selector -1); whole-screen shake also contains motion the pair does not scale.
- **Baker 3.00x and QMK 3.00x store the same values (19 December 2026).** `WPM_SCP_Bravo3` and
  `WPM_SCP_QMK171A` hold the pair at 0.62 (selector 1) and render FOV 34, every decoded number in the two
  files is equal, and both files have one raw hash on 1.4.2.5, 1.4.3.5, 2.1.1.0, 2.1.2.0 and 2.1.3.0. The
  `VE_` and `U_WPM_` files differ only in ids. The same video measures 26% less screen shake with the
  QMK than the Baker on the M417 A2 (one clip each); no stored optic value explains a difference.
  Not read: the 1P meshes and the weapon blueprint's per-optic placement.
- **Baker 3.00x and QMK 3.00x measured in game (operator clips, 19 December 2026, 2.1.3.0).** Firing
  range, 2560x1440 at 120 fps, no mouse input, the scope's lens ring tracked by circle fit each frame and
  the background by phase correlation. B36A4 full magazine and M417 A2 bursts, one clip per scope. The
  background rose the same distance with either scope (B36A4 315 against 312 px; M417 A2 192 against
  190 px). Ring shake about its 13-frame median, Baker then QMK, in px: B36A4 vertical 12.9 and 14.7,
  horizontal 8.2 and 6.9; M417 A2 vertical 14.9 and 16.8, horizontal 6.5 and 7.3. The QMK housing does
  not shake less than the Baker's, which agrees with the equal stored values. On both scopes the ring
  is drawn 17 to 24% larger while firing than at rest.
- **Per-optic table (2.1.3.0, 19 December 2026).** All 398 `WPM_*` files under
  `Common/Hardware/Weapons` decoded with `site-scripts/frosty-ebx-decode.py`; 84 hold a `Class_bfd4f199`
  object. Push and kick are equal in every one. Lower means less visual push and kick while aimed
  through that optic; the stacking with the global 0.88 is open (above), so read the values against
  each other. Multi-level optics store one value at every zoom level unless noted.

  | Multiplier | Optics (in-game name) |
  |---:|---|
  | 0.30 | 1P86 LPVO |
  | 0.37 | LERT 8.00x |
  | 0.40 | SF-G2 5.00x |
  | 0.45 | ST Prism 5.00x, NFX 8.00x, SSDS 6.00x |
  | 0.46 | 1p88 Variable |
  | 0.48 | R-VPS 10.00x |
  | 0.50 | S-VPS 6.00x, TS-HD 6.00x |
  | 0.55 | SU-230 LPVO, PVQ-31 4.00x, SDO 3.50x |
  | 0.60 | DVO LPVO |
  | 0.62 | Baker 3.00x, QMK 3.00x, MGO 3.50x, BF-2M 2.50x, PA-SL 2.50x |
  | 0.63 | Mars-F LPVO |
  | 0.64 | LDS 4.50x |
  | 0.68 | NGFC LPVO |
  | 0.77 | MC-CO LPVO |
  | 0.80 | PAS-35 3.00x |
  | 0.83 | 1p87 1.50x |
  | 0.95 | GRIM 1.50x |
  | 1.00 | CCO 2.00x, R4T 2.00x, RO-M 1.75x |
  | 1.05 | 3VZR 1.75x |
  | 1.07 | SU-123 1.50x, TH-RDS 1.00x, `FML19` thermal (in-game name not mapped) |
  | 1.10 | 2Pro 1.25x |
  | 1.20 | A-P2 1.75x (riser and low-riser parts; base part 1.00) |
  | 1.25 | Osa-7 1.00x; Mini Flex 1.00x (riser parts; base 1.00) |
  | 1.30 | R-MR 1.00x, ROX 1.50x, RO-S 1.25x (riser parts; base 1.00) |
  | 1.40 | CQ RDS 1.25x (riser parts; base 1.00) |

  SM Rifle Variable: `WPM_SCP_M7Xi` stores 0.97, 1.12, 1.06 and 0.88 at levels 1 to 4 and
  `WPM_SCP_M7Xi20x50` 0.80 at every level; which file the live scope uses is not established. Long guns
  link the riser parts of the six small red dots; the RPK-74M, L115 and four pistols link the base parts
  ([render FOV](ATTACHMENTS.md#render-fov)). Accessories, applied at their own level (selector 2):
  Piggyback Reflex 1.12; canted reflex and canted irons 1.00; G43 magnifier 0.80; the variable-zoom
  toggles repeat their scope's value (LERT 0.37, NFX and SSDS 0.45, R-VPS 0.48, S-VPS 0.50). The
  `TrijiconSCO_UNUSED` file (0.44 to 0.65 by level) is not the live MC-CO part by its name. Checked in
  game only through the Buffer measurement above and EA's SU-230 note.
- **Zoom levels.** The selector `Field_c4814c93` is the zoom-level index
  ([receipt](../../reference-data/provenance/frosty-2026-11-24-L4088-visual-animation-zoom-levels.json)):
  0 is not aimed, 1 to N are the levels of the fitted optic's aiming controller (SU-230: 4x, 1x; Tango6T:
  1.75x, 3x, 6x, 1x), and -1 is any level. A blueprint's first settings set is the hip set, its second
  the aimed set used with any optic, and the third replaces the aimed set with iron sights only.
- **Open.** Which field is push and which is kick; how multipliers combine (no combine-mode field
  exists: multiplying everything gives an aimed AK-205 with the Mini Flex 0.88 x 1.25 = 1.10, a
  level-specific entry replacing the generic one gives 1.25); whether -1 reaches level 0; and the
  animation graph that turns these inputs into motion. No on-screen prediction exists yet.
- **Where not to look for the graph (25 November 2026).** Of 42,073 captured 2.1.2.0 files only the
  game-state declaration, `Glacier_Soldier` and `Glacier_Target` refer to `FB.Wep.Kickback.Amount`, so no
  captured asset consumes it. The `Animations/Glacier/Controllers` and `Global/Expressions` entries are
  stubs of about 500 bytes that point into the compiled animation package, which is not an EBX asset, is
  not captured by the raw or resource-body routes and has no reader here. The readable expression graphs
  do not hold it: the October corpus lists no firing-animation graph, and `PresEx_AnimationMaster` handles
  slope adjustment only. Reading the graph would need the animation package located, exported and its
  format reverse-engineered; a recording is the cheaper route to the stacking rule.

### Camera layer: firing and idle springs (L4089, 24 November 2026)

The view carries a camera layer on top of the aim, with a firing spring and an idle spring per weapon
([receipt](../../reference-data/provenance/frosty-2026-11-24-L4089-camera-layer-idle-switch.json)). The
site does not model it, and the bullet-hole measurements (and so the 0.8 recovery scale) bypass it.

- **Stored.** Firing spring constant 1500 on 68 of 70 roots; idle spring constant 200 on 53 and 2000 on
  15. The idle switch time is the shot interval rounded up to 60 Hz frames plus one frame on 41 of 45
  automatic and burst site weapons; VZ61, MK24 and NSW4 store one frame less and the Z84M one more. No
  switch time changed between 1.4.2.5 and 2.1.2.0.
- **Seen in the camera tracks.** In the October single-shot tracks (pairs at least 0.4 s apart, 120 fps)
  the camera holds at its peak until frame 12 to 13 on the AK-205 and TR-7 (stored 0.1 s = 12 frames),
  then steps down over two frames (TR-7 1.04 to 0.80 degrees) and descends slowly. On the LMR27 (stored
  0.15 s) the fall runs over frames 14 to 20: later and longer, but it does not begin at frame 18.
- **Reading.** The camera adds a kick-proportional offset that it holds in the firing state and releases
  on the switch to idle, one frame after the next shot was due. In automatic fire the next shot arrives
  first, so the offset stays: this is the camera sitting above the holes in bursts (L4045) and the slow
  kick-proportional offset L4048 left open (0.23 to 0.29 of the kick on the TR-7; the step here is 0.26
  to 0.27).
- **Open.** The spring equation (stored exponents 30 and 50), the early LMR27 release, and the separate
  0.0333 s amount switch time.

### Anonymous WB recoil candidates

The [WB pair review](../../reference-data/provenance/frosty-wb-recoil-pair-triage-2026-09-23.json)
checks `/Field_f8822efa/Field_c5d1c8fe/{Field_91121984,Field_0d926433}` against
named GS horizontal and vertical bounds for all 63 site weapons, including a
separate raw BREN3 comparison. The first field equals HorizontalRecoilLeft for
21 of 63 weapons; the second equals HorizontalRecoilRight for only two. Interdictor
stores `20/6` here versus GS horizontal `0.2/-0.2`. These are not interchangeable
fields. Raw source presence is confirmed, but no corresponding Analyzer input or
native consumer has been established. Do not propose a new recoil model from these
value coincidences. A recording can reveal motion but cannot identify which
anonymous field caused it without an independent control or consumer trace.

## Camera recoil ladder

`GCR_*` optic modifiers set `Field_bbbfe9cc` (enabled by `Field_bbffe8bc`), one value per
magnification, strictly monotonic. Higher probably means less camera shake (operator
report and ladder shape); the unit is not decoded. The site has no camera recoil model.

**Consumption (L4071, 30 October 2026, 2.1.1.0).** The ladder has 14 magnification steps; the 34 `GCR_*` files carry them as 64 zoom-state elements (128 enabled values), each an enable + override that replaces only the GS `Class_539cff9b` fields `Field_9532eb28` (CameraRecoilWhenZoomedAmount) and `Field_7f1bb9d4` (IdleCameraRecoilWhenZoomedAmount); the multiply and add slots stay neutral and `Field_36c2f877` (CameraRecoilAmount, -1.4) is never enabled. The weapon value replaced is -0.625 on 61 of 67 weapons (registry bounds -10 to 10). All 34 files have the same raw SHA-256 on 1.4.3.5 and 2.1.1.0, and on the six weapons of EA's SU-230 fix neither the GCR file, the GS binding (`Field_a2bef75b[35]`, priority 37, selector `f66c9ab7`) nor the Ability action changed; the one SU-230-related change is the shared part `WPM_SCP_ElcanDR` (`Class_bfd4f199` objects 7 and 16), whose unnamed pair `Field_149939ab` / `Field_e9129d03` went from 1.0005 to 0.55, and 56 weapon WBs import that part. The target is a signed scalar with no named unit and no consumer equation, so no visual-recoil chip is proposed; a recording of one weapon with a 1.00x and a 10.00x optic can test direction and order only. [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4071-camera-recoil-ladder-consumer.json).

| Zoom | Value | Zoom | Value |
|---|---|---|---|
| 1.00x | -0.5 | 3.50x | 0.449399 |
| 1.25x | -0.254767 | 4.00x | 0.505185 |
| 1.50x | -0.084472 | 4.50x | 0.54968 |
| 1.75x | 0.041348 | 5.00x | 0.586081 |
| 2.00x | 0.138476 | 6.00x | 0.642258 |
| 2.50x | 0.279325 | 8.00x | 0.715803 |
| 3.00x | 0.377135 | 10.00x | 0.762266 |

`Field_7f1bb9d4` and `Field_9532eb28` must hold the same value in a member. All 34
assets were checked; the only defect was the SU-230 LPVO (`GCR_LPVO_4x00_1x00_P00`),
whose 1× state held 10, fixed in 1.4.3.0.

## Timing fields

**Weapon-swap total and sprint-to-fire (L4082, 30 October 2026, 2.1.1.0).** All 67 WB deploy indices equal the site's `WEAPON_MAG` sprint and deploy bases, and the WB `DTA` import matches the site's table key (61 primary, 6 sidearm). No WB has a holster field: holster is the `Field_6225d335` column of the same `DTA` row the deploy index selects, so draw and holster share one index, and all 54 table values equal `DRAW_TIME_TABLES` (holster raw-checked on the M4A1, P18 and Z84M). With site defaults, draw runs 200 to 866.667 ms and holster 83.334 to 300.001 ms, so swap(A to B) = holster(A) + draw(B) spans 300 ms (P18 to ES 57) to 1,167 ms (L110 to M60); sequencing and overlap are unproven. `WM_WeaponSwap` holds one +1 step, imported by 64 of 67 WBs (not CZ3A1, DB-12, vz. 61); whether it moves holster is unresolved. Sprint-to-fire has one stored input, `SprintSettings_T00` to `_T11` through `SSA_Weapons` (two identical fields, 400 down to 50 ms), which the site already shows as Sprint Recovery; no readiness or settle field exists. A swap trio on the Mobility card would be display-only arithmetic on existing numbers and stays conditional on one recording (one pair swapped five times, frames from key press to first shot, prediction holster(A) + draw(B)). [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4082-swap-time-and-sprint-to-fire.json).

- `Field_440ed7fa` (WB): 15 distinct values across 64 blueprints, all whole 1/60 s frames
  (4–24, and 0). It is **not** the rate of fire: `GRX_Weapons` names RateOfFire
  separately and they disagree on at least nine weapons (590A1 0.4 against 0.033; DP12
  0.4 against 0.167). Where they agree it equals 60/RateOfFire rounded to a frame. Most
  likely an animation or input window. 1.4.3.0 set ScorpionEvo3 and Skorpion to 4 frames.
  Not applied to the site.
- `Field_52a8ad43` (WB): 0.067 (four frames) on every weapon.

### Timing follow-up (1.4.3.0, 23 September 2026)

The [bounded raw inventory](../../reference-data/provenance/frosty-research-inventory-2026-09-23.json)
decoded 63 captured weapon blueprints with the release descriptor hash. It records
the reload threshold, reload delay, post-reload delay, both reload times and the
unnamed frame duration at their exact field paths. Four weapons have nonzero delay
fields: RPK-74M, M87A1, DB-12 and M1014. The DB-12, RPK-74M and M4A1 extracts match
the XML values and field counts within 0.00001.

All 63 containing weapon behavior objects carry the decoder's layout warning.
The raw values therefore remain provisional; agreement with XML does not remove
that warning. Internal objects have no serialized exported GUID, so the report
retains a null object GUID rather than inventing one.
The [M4A1 byte review](../../reference-data/provenance/frosty-timing-byte-review-2026-09-23.json)
adds its internal object index, absolute offsets and raw float bytes. Its selected
type key and nested descriptor indices are deterministic; the duplicate-name
warning remains pending a wider layout review.

No new serialized timing consumer was identified by the catalog-name pass. Native
reload commit/reset rules and delay composition remain unresolved. In particular,
do not add both delay fields to every displayed reload time or replace rate of fire
with `Field_440ed7fa`. Revisit with a decoded consumer or controlled reload timing
that distinguishes reload start, ammo commit, completion and next permitted shot.

The [current site comparison](../../reference-data/provenance/frosty-site-timing-2026-09-23.json)
retains all 63 identities, both timing blocks and the reload arrays. Primary
`60 / (BoltActionTime / BoltActionSpeed + BoltActionDelay + 60 / RateOfFire)`
reproduces all six bolt-rifle site RPM values within 0.00001 RPM. This numeric
agreement does not select the native block or establish the completion fraction's
role. Reload comparisons must divide stored time by `ReloadSpeed`. The three shell-fed shotguns also include
their documented reload and post-reload delays. The empty-reload capture below
settles the two differing stored-time choices for SOR-300SC and GRT-CPS under its
tested conditions. The DTA table and exact WB selector separately reproduce both Sym draw
times for all 63 weapons; sprint timing uses a separate selector.

The [direct draw-table review](../../reference-data/provenance/frosty-site-draw-2026-09-23.json)
verifies all 54 deploy/undeploy cells in the current DTA raw bodies at their
descriptor field offsets. Values convert from seconds to milliseconds. The
separate SSA review verifies the 12 sprint cells; the complete site draw tables
therefore contain 66 sourced cells. Sym is a dated comparison, not the source
authority for these current tables.

The second bolt block has a confirmed local owner chain:
`Class_542ac52c.Field_0cd9f20f/{index}` →
`Class_897c99a7.Field_9690d604/0` → `Class_582cbe36`.
Its parent selector includes `89c5e29e-fc24-495b-9435-d30f7403e993`, also the exact
selector in `WM_ReconTrait.Field_819acc98[0]`. The six exact per-weapon indices
are in the timing receipt. This identifies the Recon-trait binding. Native activation, inheritance of
the unset time, and speed/completion-fraction composition still need proof.

### ADS Bolt and scoped shot cadence (23 September 2026)

The [six-rifle cadence receipt](../../reference-data/provenance/frosty-site-ads-bolt-cadence-2026-09-23.json)
records raw primary and Recon timing fields, exact attachment choices and competing
predictions. It uses release 1.4.3.0 Head 4892017. A new recording must identify its
own client build; these source values are not measured 1.4.3.1 cadence.

The current site interval is `B = T/S + D + 60/R`. DLC Bolt (`ads_bolt`) has no
cadence consumer in the site. Its selected source package imports a named
ADS-bolt-rechamber effect with a one-byte true flag, but no numeric speed operand.
Only M2010, SV-98, PSR and L115 expose this choice. Mini Scout and Interdictor are
base-behavior controls, not inferred attachment users.

**What the flag changes.** `WME_ADSBoltRechamber_P25` (`Class_20a02ed5`) reuses the
boolean field hashes of the WB bolt-action block (`/Field_f8822efa/Field_eebe0fd8`).
It sets `Field_68c40b57` true and six flags false. Those six flags are true on the
four DLC Bolt rifles and Interdictor, and false on Mini Scout:

| Bolt-block booleans (decoded order) | Pattern |
|---|---|
| M2010, SV-98, PSR, L115, Interdictor | `T F T T T T T T F F` |
| Mini Scout | `T F F F F F F F F F` |
| `WME_ADSBoltRechamber_P25` | `T F F F F F F F F` |
| Pump shotguns (KS18K, M87A1, KSG) | all false |

So DLC Bolt gives these rifles Mini Scout's bolt behavior. The SDK's `BoltActionData`
member list includes `UnZoomOnBoltAction`, `ReturnToZoomAfterBoltAction`,
`HoldBoltActionUntilFireRelease` and `HoldBoltActionUntilZoomRelease`; which hash is
which is not established. The in-game text is "Enables rechambering while aiming down
sights." Prediction: with DLC Bolt the rifle stays in ADS while rechambering, as
Mini Scout does, and the mechanical bolt cycle is unchanged. Mini Scout is the
stay-in-ADS control; Interdictor is the leave-ADS control.

**Completion fractions.** Pump shotguns separate the two readings of the fractions:
M87A1 has hip fraction 0.6 and zoom fraction 1.0. Its site 94.737 RPM equals the
full cycle; a hip-fraction firing gate would give 138.46 RPM. The zoom fraction is
1.0 on every weapon whose flags never leave ADS, which fits a zoom-return role.

**Recon block `-1`.** All nine `Class_582cbe36` firing-override objects use `-1` on
float fields they do not override (for example `WME_Firerate900_M10` sets only the
rate of fire). This supports "inherit" for the Recon block's time. The Recon blocks
do set speed and both fractions; L115 and Interdictor use M2010's 0.75/0.859155.
[Receipt](../../reference-data/provenance/frosty-source-leads-2026-09-23.json).

| Weapon / source identity | Current RPM | Zoom fraction | RPM if fraction gates firing | RPM if Recon speed replaces base speed | Default modeled ADS-in (ms) |
|---|---:|---:|---:|---:|---:|
| Mini Scout / MiniFix | 47.093 | 0.875 | 52.640 | 51.429 | 250 |
| M2010 / M2010ESR | 43.902 | 0.859155 | 49.902 | 48.000 | 300 |
| SV-98 / SV98M | 38.208 | 0.875 | 42.885 | 41.860 | 300 |
| PSR / MRAD | 38.663 | 0.8 | 46.821 | 42.353 | 366.667 |
| L115 / L115A3 | 46.142 | 0.8 | 55.542 | 50.611 | 366.667 |
| Interdictor / DesertTechHTI | 31.915 | 0.8 | 38.860 | 35.928 | 433.334 |

The firing-gate column, `60 / (T*Fzoom/S + D + 60/R)`, is a hypothesis. The Recon column
inherits `T` into the selected block's `-1` time and substitutes its speed; the site shows
it when the Recon class is selected. EA's own Precision tables support that reading: their
fire-rate key is 47.99995 for the M2010 ESR and 41.85073 for the SV-98, the Recon rates
(47.99997 and 41.86043), not the base ones. The other rifles' keys are neither their base nor their Recon rate
(PSR and Interdictor hold the M2010's base 43.9024), so only these two are evidence. No
recording has timed the bolt with and without Recon. The zoom fraction may instead mark
when ADS can resume, with firing still gated by the full bolt cycle.

**Attachment effects on the cycle (L117, 29 September).** All 282 site choices of the six
Sniper Rifles and the two pump shotguns (M87A1, DB-12) resolve on release 1.4.3.0 with no
numeric modifier on the bolt or pump cycle fields: the only modifier of that class is the
DLC Bolt boolean rechamber effect on M2010 ESR, SV-98, PSR and L115. The catalog-wide
reverse scan adds only `WME_Firerate900_M10` (the USG-90 Heavy Recoil Spring, an asset no
attachment references) and the VSSM full-auto package, both outside these weapons.
The site's base-cycle RPM is therefore unaffected by attachment choices in source
([receipt](../../reference-data/provenance/frosty-2026-09-29-L117-bolt-pump-cycle-attachments.json)).

Propose a separate sustained fully-ADS cadence calculation. If exit, bolt and
entry are serial, its interval would be `Aout + B + Ain`. If phases overlap, that
sum is too large; the full stored bolt duration might already include a transition.
Compare next accepted shot and next fully-ADS shot separately. `Ain` above is the
Analyzer's default attachment-adjusted result, not a raw or measured universal
transition. `Aout` is unknown. IDA's ADS-ladder-minus-one-frame relation does not
establish ADS-out timing. The phase-overlap capture was [removed 28 September](../working/BF6_CAPTURE_PRIORITIES.md#removed-captures-28-september-2026); Recon rechambering is
now part of the class-trait proposal.

### Reload values and empty-reload capture (23 September 2026)

**ReloadSpeed divisor (L4065B, 30 October 2026, 2.1.1.0).** Tactical reload = (ReloadDelay `Field_c0c7c72f` + PostReloadDelay `Field_b480c17a` + ReloadTimeBulletsLeft `Field_fc66e75e`) / ReloadSpeed `Field_1c533b56` of `ReloadInfoArray[0]` equals the site `tacRld` on all 67 weapons (52 by the bare sum, 15 only after the division; M4A1 2.15 / 0.977272 = 2.2000017); empty reload by the same rule on entry [1] equals `emptyRld` on 62 (three shotguns have no site value, two revolvers no second entry). The 16 weapons L4007 listed as capture-based "frames over" are all the ReloadSpeed factor. The four Season 5 weapons match. That ReloadSpeed divides in play is inferred from the numeric match. 528 scalar reads raw-checked. [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4065B-stage8-roster-patch-notes.json).

The raw comparisons use 1.4.3.0 Head 4892017. The recorded client is labeled
1.4.3.1, Head 4892087; the build folder and source paths are unchanged.

**Full pass (L123, 29 September).** All 124 `ReloadInfoArray` entries of the 63 weapons
were read from raw bytes (1,352 checks): the site rule below reproduces every tactical
reload (63 of 63) and every non-null empty reload (60 of 60; three shell-fed shotguns are
null). `ReloadThreshold x ReloadTimeBulletsLeft` falls between phase indices 1 and 2 on
29 of 57 phase-bearing empty entries and nearest the penultimate `ReloadTimerArray` entry
on 47 of 57 (exceptions: GRT-BC, SOR-300SC, VSSM, KTS100, L110, M240L, CZ3A1, ES 5.7,
Vz. 61, SV-98). Class medians of the threshold fraction run 0.62 (Carbine) to 0.88
(Shotgun); ReloadType codes differ only on the shotguns, KTS100 and the two revolvers.
The phase items have no verified names and the threshold's runtime meaning is unresolved
([receipt](../../reference-data/provenance/frosty-2026-09-29-L123-reload-phases.json)).

**Site rule.** The site's reload values are the stored time divided by the
per-weapon `ReloadSpeed` (`Field_1c533b56`) of the same `ReloadInfoArray` entry.
`tacRld = [0].ReloadTimeBulletsLeft / [0].ReloadSpeed` matches 60 of 63 weapons;
the three shell-fed shotguns use the delay composition above. `emptyRld =
[1].ReloadTimeBulletsLeft / [1].ReloadSpeed` matches all 58 applicable weapons. M44 and TRR8 use their sole `[0]` entry,
giving 60 of 60 non-null empty values. For example, M4A1
gives 2.15 / 0.977272 = 2.200 and SL9 gives 3.284 / 1.031407 = 3.184. 

**Which empty value applies.** Entry `[1]` stores `ReloadTime` (`Field_85ff24a0`),
`ReloadTimeBulletsLeft` (`Field_fc66e75e`) and a phase-time list (`Field_dc244b57`).
On 56 of 57 weapons with a phase list, its last entry equals `ReloadTimeBulletsLeft`.
SOR-300SC and GRT-CPS store `ReloadTime` 3.284 while their other two values end
at 3.2 and 3.034. The [23 September capture](../../reference-data/provenance/frosty-empty-reload-capture-2026-09-23.json)
timed the last shot to the first shot of the new magazine (auto-reload, hipfire,
60 fps, four cycles each):

| Weapon | `[1]` `ReloadTimeBulletsLeft` | One fire interval | Measured |
|---|---:|---:|---:|
| M4A1 (control) | 2.634 | 0.067 | 2.700 |
| LMR27 (control) | 3.067 | 0.133 | 3.207 |
| SOR-300SC | 3.2 | 0.100 | 3.300 |
| GRT-CPS | 3.034 | 0.167 | 3.200 |

Every weapon measures `ReloadTimeBulletsLeft` plus one fire interval. `ReloadTime`
3.284 would predict 3.384 and 3.451 s, so it does not govern these two weapons.
The site's `emptyRld` is 3.2 (SOR-300SC) and 3.034 (GRT-CPS); both
`ReloadSpeed` values are 1. The extra interval most likely reflects the
auto-reload waiting for the next permitted shot; the video cannot place it before
or after the reload. Limits: one build, default loadouts, auto-reload only.

### Burst timing inputs (1.4.3.0 source, 23 September 2026)

The [final timing leaf review](../../reference-data/provenance/frosty-site-timing-leaves-final-2026-09-23.json)
separates stored burst inputs from their mode selector. DB-12's 74.999788 bursts/min
matches `60 / (2 * 60 / 359.9989929 + 0.433334 + 0.033334)` from its firing and
cycle fields. The two rounds per cycle must not be generalized to unrelated
weapons from the same field value alone.

KORD 6P67, SG 553R, PW5A3, UMG-40, KV9 and CZ3A1 use the shared
`WPM_ERG_BurstFireEnabled_W10` selector. Its `Class_032c7d25` effect only switches
fire modes: `Field_7313f5d3` sets the primary mode to 3 and `Field_2a5a28ee` sets the
alternates. The mode values follow the SDK `FireLogicType` enum order
(`fltSingleFire` 0, `fltSingleFireWithBoltAction` 1, `fltAutomaticFire` 2,
`fltBurstFire` 3), which also explains the WB primary mode `Field_16e6fa59`: semi 0,
bolt and pump 1, auto 2, burst 3.

**Bursts per minute.** The registry-named `BurstsPerMinute` (`Field_2320e742`) is
224.999 on M16A3, 239.998993 on GRT-BC and 327.272003 on SL9, and 0 on the six
weapons above. No other class contains the field, so no modifier supplies a rate.
The site's no-pause timing for the six matches source and the operator's
recordings (no burst delay; [28 September](../../reference-data/provenance/frosty-2026-09-28-burst-cadence.json)). M16A4 and GRT-BC show the
predicted ~33 ms extra delay after each burst; SL9's earlier mismatch came from
rounded 60 fps timing. The site stores rounded within-burst rates for GRT-BC (830)
and SL9 (771); source is 830.769 and 771.428 (operator review).

**Rounds per burst.** `Field_58d70acb/Field_ca2ec42a` matches the site's
`burstRounds` on all nine burst weapons: 2 on KORD 6P67, SL9, UMG-40 and KV9, 3 on the
others. It is 3 on most other weapons and 1 on sixteen. The SDK's `ShotConfigData`
lists `NumberOfBulletsPerBurst`, so the name is probable.
[Receipt](../../reference-data/provenance/frosty-source-leads-2026-09-23.json).

### Fire-mode selector source data (1.4.3.5, L600-L604)

Source data for all 63 site weapons of 1.4.3.5 feeds the implemented mode-selection,
simulation and share-state code ([ab5a0d2](https://github.com/raymdl/BF6-Weapon-Analyzer/commit/ab5a0d265b692a0960957c78c71c5f4a8e1af5c4));
the four Season 5 weapons carry `fireModes` from the 2.1.1.0 data refresh.
The selector row was hidden pending UI placement ([7a23b8c](https://github.com/raymdl/BF6-Weapon-Analyzer/commit/7a23b8cc21a34872526662d6eea8636cf72f5571));
the Firing Range selector ([81371d5](https://github.com/raymdl/BF6-Weapon-Analyzer/commit/81371d5882f0938c7fb42a03700811a6301c5a66))
and the header fire-mode badges ([b341984](https://github.com/raymdl/BF6-Weapon-Analyzer/commit/b341984e8166a770b299d4c863cd56b92474b531)) exposed it on 24 October.
This software status does not establish native activation or composition. New raw reads
use Head 4909002 and descriptor `4c28ad656c175d9a8540245a3e6b57284c2e54d76cbd41b4ab480be1024816a1`.
The run file `BF6 Datamining/reports/weapon-analyzer-research/2026-09-30T2323-0400-fire-modes/fire-modes.json` contains 110 rows, one per weapon and
source mode. Each row keeps full float32 precision, source field paths, raw file
hashes, byte offsets, bytes and Head. WB primary mode is `Field_f8822efa/Field_16e6fa59`;
alternates are `Field_f8822efa/Field_9b956c3d`. Each row contains `RateOfFire`,
`RateOfFireForBurst`, `RateOfFireForSingleFire`, `BurstsPerMinute` and rounds per
burst. Code 1 remains bolt/pump single; its cadence needs the separate cycle
inputs, so this data does not substitute a simple RPM value for the cycle.

All 13 required controls passed: M4A1 main/single
899.9990234375/399.9989929199219 RPM; rounds match `burstRounds` on all nine
burst weapons; GRT-BC within-burst rate is 830.7689819335938 RPM and SL9 is
771.427978515625 RPM. The parent compared 378 base fields with current decodes
and made 75 further typed raw checks after worker review.

Twelve source mode-changing branches are retained. Ten match site choices by
the existing exact weapon/attachment route crosswalk: six Burst Training
branches select burst plus auto/single; GRT-BC and SL9 Burst Mode select burst
plus single; M16A4 A3 Receiver and VSSM Folding Stock select auto plus single.
M16A4's additional source burst progression and GRT-CPS's source-only burst
branch remain in the data. The operator reported GRT-CPS burst unavailable on
28 September; it is excluded from the selector count prediction.

VSSM Folding Stock also supplies a `Class_582cbe36` single-rate override:
399.9989929199219 at byte 168 in `WPM_ERG_FullAutoReplaceVSSM_W50`.
Its main/burst slots contain -1. Their native sentinel meaning is unresolved.
M16A4's traced A3 mode effect has no cadence override in its selected modifier
list. Existing source rates are retained without a new composition claim.

L63 semi no-bloom and L17/L24 Match Trigger are recorded per row as conditional.
L63's 40 bound GS owners include five LMGs with no serialized single mode;
therefore 35 single-mode rows carry that note. EF88 and BREN3/BROD 3 are outside
that binding scope. A binding does not add a mode. Earlier evidence keeps its
original Head 4892017 and carries forward by raw hash. New mode reads remain
separate from that prior condition evidence. No recoil/spread composition or
native activation result follows.

The table gives a count prediction across the WB list and mode-changing
attachments offered by the site. It does not assert that every listed mode is
available in every loadout. WB arrays can include attachment-gated burst modes.
Counts are 26 weapons with one mode, 28 with two and nine with three. On 1 October
the operator confirmed all 11 named toggle predictions in game ([decision](../../reference-data/provenance/frosty-2026-10-01-decision-L604-toggle-check.json)).

| Weapon | WB primary, then alternates | Count prediction across site choices | Mode-changing site attachment lists |
|---|---|---:|---|
| AK4D | auto, semi | 2 |  |
| B36A4 | auto, semi | 2 |  |
| EF88 | auto, semi | 2 |  |
| KORD 6P67 | auto, burst, semi | 3 | Burst Training: burst, auto, semi |
| L85A3 | auto, semi | 2 |  |
| M16A4 | burst, semi | 3 | A3 Receiver: auto, semi |
| M433 | auto, semi | 2 |  |
| NVO-228E | auto, semi | 2 |  |
| SOR-556 Mk2 | auto, semi | 2 |  |
| TR-7 | auto, semi | 2 |  |
| VCR-2 | auto, semi | 2 |  |
| DB-12 | bolt/pump | 1 |  |
| 18.5KS-K | semi | 1 |  |
| M1014 | semi | 1 |  |
| M87A1 | bolt/pump | 1 |  |
| AK-205 | auto, semi | 2 |  |
| BROD 3 | auto, semi | 2 |  |
| GRT-BC | auto, semi | 3 | Burst Mode: burst, semi |
| M277 | auto, semi | 2 |  |
| M417 A2 | auto, semi | 2 |  |
| M4A1 | auto, semi | 2 |  |
| QBZ-192 | auto, semi | 2 |  |
| SG 553R | auto, burst, semi | 3 | Burst Training: burst, auto, semi |
| SOR-300SC | auto, semi | 2 |  |
| Interdictor | bolt/pump | 1 |  |
| L115 | bolt/pump | 1 |  |
| M2010 ESR | bolt/pump | 1 |  |
| Mini Scout | bolt/pump | 1 |  |
| PSR | bolt/pump | 1 |  |
| SV-98 | bolt/pump | 1 |  |
| GRT-CPS | semi | 1 |  |
| LMR27 | semi | 1 |  |
| M39 EMR | semi | 1 |  |
| SVDM | semi | 1 |  |
| SVK-8.6 | semi | 1 |  |
| VSSM | semi | 2 | Folding Stock: auto, semi |
| CZ3A1 | auto, burst, semi | 3 | Burst Training: burst, auto, semi |
| KV9 | auto, burst, semi | 3 | Burst Training: burst, auto, semi |
| PP-19 | auto, semi | 2 |  |
| PW5A3 | auto, burst, semi | 3 | Burst Training: burst, auto, semi |
| PW7A2 | auto, semi | 2 |  |
| SCW-10 | auto, semi | 2 |  |
| SGX | auto, semi | 2 |  |
| SL9 | auto, semi | 3 | Burst Mode: burst, semi |
| UMG-40 | auto, burst, semi | 3 | Burst Training: burst, auto, semi |
| USG-90 | auto, semi | 2 |  |
| DRS-IAR | auto, semi | 2 |  |
| KTS100 MK8 | auto, semi | 2 |  |
| L110 | auto | 1 |  |
| M121 A2 | auto | 1 |  |
| M123K | auto | 1 |  |
| M240L | auto | 1 |  |
| M250 | auto, semi | 2 |  |
| M/60 | auto | 1 |  |
| RPK-74M | auto, semi | 2 |  |
| RPKM | auto, semi | 2 |  |
| ES 5.7 | semi | 1 |  |
| GGH-22 | semi | 1 |  |
| M357 Trait | semi | 1 |  |
| M44 | semi | 1 |  |
| M45A1 | semi | 1 |  |
| P18 | semi | 1 |  |
| vz. 61 | auto, semi | 2 |  |

The operator can check M4A1 bare (auto/single), M16A4 bare (burst/single) and
A3 Receiver (auto/single), KORD 6P67 with Burst Training (burst/auto/single),
GRT-BC and SL9 with Burst Mode (burst/single), VSSM bare (single) and Folding
Stock (auto/single), GRT-CPS bare (single), vz. 61 bare (auto/single) and
M2010 ESR bare (single with bolt action). Compare the distinct toggle modes and
counts with these predictions. No recording is needed. All 11 matched in the
operator's check on 1 October. Source lists, mode-conditioned effects and player
availability remain separate. [Data receipt and validation](../../reference-data/provenance/frosty-2026-09-30-L604-fire-mode-selector-data.json).

## Class weapon traits

Raw-verified in release 1.4.3.0 on 28 September 2026 ([receipt](../../reference-data/provenance/frosty-2026-09-28-L100-L104-class-traits.json)).
Each class has an `Ability_<Class>Trait` and a `U_Ability_<Class>Trait` selector
(catalog/XML overlay only; no raw EBX) under
`Common/Gameplay/InRoundProgression/WeaponTraits/<Class>/`. Carbines, DMRs,
shotguns and sidearms have no trait. Membership was checked against all 63 site
roots: each trait reaches exactly the site weapons of its class, with no
exceptions. With the four Season 5 weapons (Mk 24, ELR-40, Z84M, RSPR)
the site has 12 assault rifles, 11 LMGs, 11 SMGs and 7 sniper rifles; L4070 (30 October, 2.1.1.0) confirms their membership by import-table GUID (Mk 24 `WM_AssaultTrait`, ELR-40 `WM_ReconTrait` and `WPM_SwayPenalty`, Z84M `WPM_SupportTrait`, RSPR the Engineer GS key) and re-reads all 11 trait operands unchanged (`WME_WSway_M10` 2.25, `WME_WSway_P10` 0.4444444). With the site's default loadout applied the Assault figures are deploy 533.3 off-class / 466.7 on-class ms and sprint recovery 166.7 / 133.3; Support one ADS step (L110 433 to 367 ms); Engineer hip 1.804 / 2.255 to 1.352 / 1.690 degrees; the site shows the off-class value for those three classes and the on-class value (sway 1.0) for Recon. The 19 audit-screen AR and LMG values equal the off-class numbers, and the audit does not record the soldier class, so the proposed chip's validation is one stat-screen glance (M433 Sprint Recovery on an Assault against a Support soldier: 133 against 167 ms if the screen applies the trait). [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4070-class-trait-chip-proposal.json). The official class guide (EA Help, "How do classes work in
Battlefield 6?") says the bonus applies when that class equips its signature
weapon; most modes use open weapons. Native activation is not decoded. The site
applies the trait when a class is selected; `frosty-attachment-effects.py` reads the
numbers, the sniper sway penalty and Steady Aim's recoil tiers through each class
selector (the first object of `U_Ability_<Class>Trait` and `U_Ability_MountedPlus`)
and stops when one weapon differs from its class. On 2.1.3.0 the traits sit on all 12
assault rifles, 11 SMGs, 11 LMGs and 7 sniper rifles and on no other weapon.

| Trait | Site weapons | Source operands | Conditional site values (bare) | Official description |
|---|---|---|---|---|
| Assault | 11 Assault Rifles | WB imports `WM_AssaultTrait`: `WME_Draw_Deploy_P05` +1, `WME_Draw_Sprint_P05` +1 (selector `522998ef…`) | Deploy 633 → 533 ms, undeploy 233 → 200 ms, sprint recovery 200 → 167 ms (index 5 → 6, all 11) | Faster draw and sprint recovery; also "sprint time" (no operand traced; sprint speed is not on the site) |
| Support | 10 LMGs | GS binds `GID_ADSTime_Trait_P10` (two ADS index adds +1; key `8430ed47…`, priority 1000); WB imports `WPM_SupportTrait` → `WME_ADSTime_Anim_P10` +1 and `WME_ADSTime_FOV_P10` +1 | ADS 433 → 367 ms (L110, M/60, M121 A2, M123K, M240L, M250) or 367 → 300 ms (DRS-IAR, KTS100, RPK-74M, RPKM) | Faster ADS; also no sprint-speed penalty (no operand in these assets) |
| Engineer | 10 SMGs | GS binds `GDM_Array_HipDispersion_TRAIT` (`Class_743a3ce0` step +1, `Field_b574fa40` false; key `d821968e…`, priority 100). No WM/WPM file | Hip spread minimum row 4 → 5: standing 1.804° → 1.352°, moving 2.255° → 1.690°. Increase and decay unchanged | Improved hip-fire control |
| Recon | 6 Sniper Rifles | WB imports `WM_ReconTrait` (selector `89c5e29e…`, also the bolt-timing key): `WME_WSway_P10`/camera P10 ×0.4444. The same six WB roots also import selectorless `WPM_SwayPenalty`: `WME_WSway_M10`/camera M10 ×2.25 | Weapon sway ×2.25 without the trait, ×1.0 with it (2.25 × 0.4444; operator-confirmed direction). Site currently shows 1.0 | Hold breath, faster rechambering (help article); less scope sway (class article) |

The Support GS index and WB animation step are separate coordinates, as with
VSSM (W2); the site's ADS time follows the WB animation index, so the displayed
change is one ladder step. The FOV step is a `Class_104c2294` step of +1, not
the unresolved optic 16/24 setting (L94). `GDM_Array_ADSMoveDispersion_TRAIT`
is in the catalog but has no raw capture and no binding among the 63 GS roots.
The sway ladder is ×1.5 per five points: P05 = 1/1.5 (iron sights, L62), P10 = 1/2.25,
M10 = 2.25. `WPM_SwayPenalty` has an empty selector array. The operator confirms (28 September)
that snipers sway more on non-Recon classes, which fits an always-active ×2.25
penalty cancelled by the trait; the site's current sniper value 1.0 is the Recon
case. Breath-control operands were not in these assets.

<!-- soldier-frontier-link:start -->
The [soldier field atlas and frontier findings](SOLDIER.md) extend the class and perk source comparison with movement, survival, detection and mode settings. Numeric configuration is kept separate from native match behavior.
<!-- soldier-frontier-link:end -->

### Class, path and perk source cross-check

The 30 September run examined nine perks on client **1.4.3.1 / Head 4892087**.
[UI table and proficiency comparison (L400)](../../reference-data/provenance/frosty-2026-09-30-L400-class-trait-ui.json)
keep the older L100-L104 release operands separate. No direct proficiency conflict
was found. Support sprint exemption and Recon breath control still lack operands.
The perk-text proposals below are not live: the operator parked perk descriptions on
1 October (research only; the site has no class/perk surface), as the queue's five L861
rows record. The class-trait proposal (L100-L104, L400-L403) stays in the queue for review.

| Perk text | Source finding | Serialized path or activation limit | Site proposal and validation prediction |
|---|---|---|---|
| AGILE SHOOTER | The ability file stores no operand. The compiled movement logic skips the x0.8 firing multiplier when the Commando upgrade is held ([L4083](SOLDIER.md#l4083---agile-shooter-the-commando-ability-gates-the-firing-movement-penalty-9-november-2026), 9 November; pairing by order, 1.4.3.5 constants). | Assault_2 slot 1 imports Commando Ability, which imports its U selector; UI identity is a candidate. | Finding only. Walk and fire with perk off/on; source predicts no slowdown with it (3.5 against 2.8 m/s). |
| WEAPON SWAP | Hotfix WM_WeaponSwap draw step +1. | No Ability/U owner in the current catalog; class/path/unlock unknown. | Conditional `data/` trait table and `sim/applyAttachments.js` draw index. Predict base deploy index +1; verify both swap directions and total duration. |
| STEADY AIM | Hotfix MountedPlus amount exponent +3, variation exponent -2, both aim states. | Support_2 slot 2 imports MountedPlus Ability and U selector; UI identity and runtime selection remain unresolved. | Keep L108 operator deferral. Conditional recoil in `sim/applyAttachments.js`; predict amount times amountMult^3 and variation times dirVarMult^-2 in matched mounted tests. |
| QUICK RECOVERY | FasterRegen rate/delay/amount 30/2.5/0; L405 establishes source field-role associations against named soldier baseline 10/5/0. | Assault_1 slot 2 imports FasterHealing. Override/addition and exact UI association unknown. | Finding before numeric implementation in `sim/target.js`/`sim/damage.js`, with display in `ui/target-stats.js`. Under replacement, the delay value halves and the rate value is 3x, while UI states 50% healing improvement. Measure healing start and slope to distinguish 1.5x from 3x. |
| EVASION TRAINING | Captured qualitative text; source alias and numeric operand unknown. | Class/path/unlock unknown. | Finding only; text predicts improved sprint under heavy fire. |
| HEAVY FLAK | Captured qualitative explosive-resistance text; no source operand. | Use metadata object 421; object 36 with the same internal name is RALLY SQUAD. Class/path/unlock unknown. | Finding only; text predicts less explosive damage during activation. |
| LOW PROFILE | SpotDelay 1.2 and unnamed SpotDuration field 0.667 raw-verified; no proved 1.5-second role. | Recon_2 slot 2 imports LowProfile Ability; UI identity, unlock and native consumers remain unresolved. | Proposed game-stated text in `data/` trait metadata and `ui/app.js`. Validate exact string first; before numeric use, predict spotted duration ratio about 0.67 and combat clearing 1.5 seconds earlier. Do not replace 1.5 with 1.2. |
| ENHANCED PERCEPTION | Named AdvancedSpot range 1.33, angle 1.1 and duration increase 3 agree with +33%, +10% and +3 seconds. BaseTime 0.25 is source-only. | Recon_1 slot 0 imports AdvancedSpot Ability; UI identity, unlock and native consumer remain unresolved. | Proposed perk information in `data/` metadata and `ui/app.js`. Confirm exact text, then predict range ratio 1.33, angle ratio 1.10 and duration +3 seconds under matched active/inactive tests. |
| CONFIRMED KILL | Explicit sniper-headshot/no-revive UI text; exact U selector matches WM_Killshot, whose boolean is true. | Recon_1 slot 2 imports Killshot Ability. Headshot/revive boolean consumer, unlock and native activation remain unresolved. | Proposed perk information in `data/` metadata and `ui/app.js`. Text must match; enabled sniper headshots should prevent revive in matched headshot/body-shot and perk off/on tests. |

Receipts: [handling L401](../../reference-data/provenance/frosty-2026-09-30-L401-class-perk-handling.json),
[survival L402](../../reference-data/provenance/frosty-2026-09-30-L402-class-perk-survival.json),
[spotting and revive L403](../../reference-data/provenance/frosty-2026-09-30-L403-class-perk-spotting.json).
Array position is not an unlock tier. Source path names do not prove class
selection. Image imports and equal internal names do not prove UI-to-source
identity. No site data, simulation or UI change is included.

**Activation and missing-operand preflight (L404, 30 September).** Earlier class-trait
raw evidence carries forward to **1.4.3.5 / Head 4909002** by hash; original receipt
Heads remain recorded. No `UI-to-asset joins` method was available in UI_TEXT.md.
The Recon class, Sniper path and Enhanced Perception UI lookup IDs did not equal
the inspected class, U-path or U-perk identity fields. One guarded capture of
`Common/Gameplay/Classes/Class_Recon` succeeded under the shared capture lock.
Its single decoded identity record did not complete an end-to-end selection
control. No activation worker was launched, and no absence or runtime conclusion
is drawn from that route. Class-to-path-to-perk links and unlock tiers remain open.

Agile Shooter has the named Commando_Base Ability/U route but no qualified numeric
same-owner movement control. Evasion Training lacks an exact SERETraining gameplay
route and control. Heavy Flak lacks an exact ActiveFlak gameplay route and control;
generic Flak is not a substitute. All three leads were skipped under the control
rule. This preserves their existing operand limits without adding route negatives.
[Preflight receipt](../../reference-data/provenance/frosty-2026-09-30-L404-class-trait-control-preflight.json).

**FasterRegen field roles (L405, 30 September).** Exact imports in the
`Glacier_Soldier` regeneration block select named exported children of
`Common/Gameplay/Soldier/GRX_Glacier_Soldier`. The delay control selects GUID
`37efb14f-d146-4998-aa9f-9b6e09108d85`, target hash `1017720342`, with baseline
value 5. The rate and amount imports likewise select their named children, with
baseline values 10 and 0. Separate local root keys were resolved for each owner;
the soldier expressions and affector entries use the same expression descriptor
`Class_c93fe299`. These joins establish the source field-role associations:

| Field | Named source role | Baseline value | FasterRegen value |
|---|---|---|---|
| `Field_3233bcbf` | RegenerationRate | 10 | 30 |
| `Field_5c9d2d82` | RegenerationDelay | 5 | 2.5 |
| `Field_507ad482` | RegenerationAmount | 0 | 0 |

The three raw assets are byte-identical to the earlier evidence. New reads use the
1.4.3.5 descriptor; the original Head 4892087 evidence is retained as carry-forward.
Worker review passed for all four scoped rows. Independent parent reads confirm
the rate import/export GUID, baseline 10 and all three affector values. Native
units, equation, composition and activation remain unresolved. Under replacement,
30/10 is 3x and 2.5/5 is one half; the comparison with UI 50% healing improvement
is still conditional, not a verified gameplay defect. No implementation is
proposed from this role check.
[Field-role receipt](../../reference-data/provenance/frosty-2026-09-30-L405-fasterregen-field-roles.json).

**Sprint speed (L106, 28 September).** No per-weapon sprint-speed operand exists in the
weapon assets. Sprint speed is soldier-level: `GRX_Glacier_Soldier` records
`DefaultStandSprintTopSpeedMultiplier` 1.857 and `FastSprintTopSpeedMultiplier` 2.05
(raw-checked); `MSA_Hip_Weapons` is [1] and the per-weapon sprint settings
(`SSA_Weapons` -> `SprintSettings_T00-T11`) store only recovery times. The Assault trait's
sprint entry is a recovery step and the Support trait carries ADS animation/FOV only;
an import-set scan of all 63 roots finds no other LMG-only asset. The official
"no sprint speed penalty" therefore has no source operand; it is probably native or
animation-driven. [Receipt](../../reference-data/provenance/frosty-2026-09-28-L106-L111-orchestrator-trial.json).

**Base traits and soldier features (L126, 29 September).** The catalog has 35 assets under
`InRoundProgression/_BaseTraits` and 32 under `Soldier/Features`. Only 13 of the 67 have
release captures and none carries a weapon-stat operand; the one feature imported by weapon
bodies is `CorpseDropFeatures/DroppedPrimaryWeapon` (56 site Ability roots, not the seven
sidearms). All 35 base traits lack release raw (22 exist only at the hotfix head), so their
effect on weapons is unresolved ([receipt](../../reference-data/provenance/frosty-2026-09-29-L126-basetraits-soldier-features.json)).

**Other in-round modifiers (L108/L109, 28 September).** `WM_WeaponSwap` is one draw step
(+1, faster) imported by 60 of 63 weapon bodies (not CZ3A1, DB-12, Vz. 61); its selector
`7727fe65…` has no owning asset in the collection (L115, 29 September: the GUID occurs only
inside `WM_WeaponSwap` across 109,593 captured raw and XML files, and the three exempt
bodies differ from the members only by that import and weapon-specific assets, so no
structural cause of the exemption is visible; a uniform +1 draw step does not change
comparisons among the 60; [receipt](../../reference-data/provenance/frosty-2026-09-29-L115-weaponswap-selector.json)). `WM_Killshot` is one unnamed boolean
(`Class_e218a1ca.Field_8d6d2bc1` true, no other operand) on the six Sniper Rifles under
`U_Ability_Killshot`. L116 (29 September) found no text, name or captured consumer for it:
`Ability_Killshot` is an ability-category record without an effect payload, the English
label "Killshot" (string `7F1B63AA`) is referenced by no captured raw asset, and the
related names (animation parameter `MM.KillshotKilled.Bool`, soldier
`KillshotSuppressionResistance` 0.25) point at kill feedback or suppression, not a weapon
stat; no site number follows ([receipt](../../reference-data/provenance/frosty-2026-09-29-L116-killshot-boolean.json)).
`GRM_MountedPlusVertical/Horizontal` add recoil amount exponent +3
and direction-variation exponent -2 in both aim states under selector
`U_Ability_MountedPlus` (`b9e5e8e5…`, entry indices 1003/1002, bound identically on all 63
weapons). Conditional site arithmetic (additive composition assumed): amount x0.800-0.855,
variation x1.161-1.223. The matching `WM_MountedPlus*` files also carry unnamed
camera/visual vectors (0.67, 0.33, 0.5/0.4/0.7) that were not decoded. Native activation
is unresolved. [Receipt](../../reference-data/provenance/frosty-2026-09-28-L106-L111-orchestrator-trial.json).

The [L131 tactical-movement receipt](../../reference-data/provenance/frosty-2026-09-29-L131-tactical-movement.json)
adds three release feature/expression roots and six direct target assets. Exact
imports resolve named mounted/aim channels, stance and transform channels, three
mount-choice options and five TWM registry children. FilterAngle(up) has a
three-f32 tuple 45/30/0; MountAimBreakoutDelay has 0/0.3/0; the edge-query duration
has 0/0.5/0. MountBreakoutDelay's middle field is a struct containing the float
array [0,0.5,1], not a scalar; ClearMountPathFromHead has a true boolean.
All 15 retained operands are raw-verified. Their roles, delay units, selected
options and execution remain unresolved. A GetWeaponBasicStateNode label does
not establish weapon-specific firing readiness or a link to the site's handling
inputs. This source context does not extend L108's separate recoil projection
into a new mounted comparison or proposal.

## Named GS/WB fields the site does not use

### Reserve rounds and the chambered round (L110, L4068, 30 October 2026)

On 2.1.1.0 every magazine package of the 67 site weapons was read through the Ability join (302 of 303 site magazine choices; the Z84M 100 Rnd package `WPM_MAG_100Cpt1_PKM_W05` is not in the raw tree). `MagazineCapacity` is the menu nominal +1 on 277 choices, +0 on 24 (the seven belt LMGs, the two revolvers, the ELR-40 Single Shot) and +2 on the DB-12 (14 to 16); 113 choices use the shared Std/Fast packages that carry no Ammo struct, so their values are the WB values. All values equal 1.4.3.0 on the 177 comparable packages. `NumberOfMagazines` is stored per package (M4A1 20 Rnd: 21 x 10). Proposal: a Magazine card line "20+1 / 189" (loaded plus chambered / reserve), decided by one spawn-HUD glance on the M4A1 20 Rnd: reading A, the count includes the loaded magazine (20+1 / 189, 210 total); reading B, it is reserve only (20+1 / 210); and the loaded count reads 21 after one tactical reload if the +1 is a chambered round. [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4068-reserve-rounds-2110-proposal.json).

### Reserve rounds and the chambered round (L110, L4068, 30 October 2026)

On 2.1.1.0 every magazine package of the 67 site weapons was read through the Ability join (302 of 303 site magazine choices; the Z84M 100 Rnd package `WPM_MAG_100Cpt1_PKM_W05` is not in the raw tree). `MagazineCapacity` is the menu nominal +1 on 277 choices, +0 on 24 (the seven belt LMGs, the two revolvers, the ELR-40 Single Shot) and +2 on the DB-12 (14 to 16); 113 choices use the shared Std/Fast packages that carry no Ammo struct, so their values are the WB values. All values equal 1.4.3.0 on the 177 comparable packages. `NumberOfMagazines` is stored per package (M4A1 20 Rnd: 21 x 10). Proposal: a Magazine card line "20+1 / 189" (loaded plus chambered / reserve), decided by one spawn-HUD glance on the M4A1 20 Rnd: reading A, the count includes the loaded magazine (20+1 / 189, 210 total); reading B, it is reserve only (20+1 / 210); and the loaded count reads 21 after one tactical reload if the +1 is a chambered round. [Receipt](../../reference-data/provenance/frosty-2026-10-30-L4068-reserve-rounds-2110-proposal.json).

109 of 170 GRX leaf names under GS/WB paths are not used by the site (13 September; a
1.4.2.5 snapshot whose grouping is not reproducible). [L119](../../reference-data/provenance/frosty-2026-09-29-L119-gs-wb-field-triage.json)
recounted on 1.4.3.0 (29 September): 272 distinct full suffixes on the 63 weapons (166 after
collapsing aim and movement-state components); 179 feed a documented site value and 93 are
candidates, of which 47 are uniform and 46 vary. Of the varying candidates only the
`CameraRecoil.IdleSpring*` family had no earlier explanation; the bounded source
trace below now records its inputs and limits. The 13 September table below is otherwise still current except for
`StanceChangePenalties`.

| Field family | Spread | Assessment |
|---|---|---|
| `Recoil.Zoomed.VerticalRecoilMin` / `Max` / `Increase` | 6 / 5 / 2 distinct | Per-weapon archetype constants (0.578, 0.42, 0.35, 0.43, or 0.6 with Max 0 and Increase 0.6), not tracking RecoilAmount; not imported. [L111](../../reference-data/provenance/frosty-2026-09-28-L106-L111-orchestrator-trial.json) extracted all 882 values; with `UsePolarRecoil` true they probably belong to a non-polar path. |
| `Recoil.Zoomed.HorizontalRecoilLeft` / `Right` | 6 distinct each (±0.2–0.6) | Per-weapon horizontal bounds; relation to direction variation not verified. |
| `Recoil.Zoomed.MaxVerticalRecoil`, `UsePolarRecoil` | Current raw values (L111): 20 on 60 weapons, 90 on ES57, GGH22 and P18; the site's full-magazine vertical climb peaks at 8.6 degrees (DB-12), so the cap is never reached. Polar flag true on all 63 site weapons | [L33 raw check](../../reference-data/provenance/frosty-2026-09-24-L33-polar-recoil-build-separated.json): both aim states are true. Native equation remains unresolved. |
| `IdleDecreaseTargetDuration.StationaryIndex` / `MovingIndex` | 6 distinct in the 63-weapon 1.4.3.0 raw pass | Linked to `IDA_Weapons`; values follow the ADS ladder minus about one frame, and indices match ADS animation indices in 62 of 64 weapons. Native use unresolved ([trace](#idle-duration-table-1430-23-september-2026)). |
| `ReloadInfoArray[].ReloadThreshold` | 36 distinct (0.72–0.8 common) | Probably the fraction at which ammo is committed. |
| `ReloadInfoArray[].ReloadDelay` / `PostReloadDelay` | 7 nonzero entries on 4 weapons ([L105](../../reference-data/provenance/frosty-2026-09-28-L105-reload-delays.json)) | M87A1, DB-12 and M1014 tactical reloads already add both delays; their empty entries are not displayed. RPK-74M empty reload 3.1 s omits `PostReloadDelay` 0.084 s (3.184 s if counted; operator review). Native timing unresolved. |
| `Ammo.NumberOfMagazines` | 12 distinct | Reserve ammo; not a TTK input. |
| `StanceChangePenalties.*` | Varies by class on 1.4.3.0 (L119): `MinAngleOffset` 0.2-7.0 degrees and `Duration` 0.6-0.9 s per transition, zoomed and unzoomed | See [Stance change penalties](#stance-change-penalties-l120-29-september-2026). |
| `CameraRecoil.Spring*`, `UseTimeSinceLastShot` | Near uniform | Camera recoil is not modeled. |
| `RecoilFadeOut*`, `FirstShotMultiplierVerticalRecoil`, `AutoReplenish*`, `BridgeDelay` | One value | Uniform configured values; native use is unresolved. Neutral values do not prove absence or inactivity. |

Other leads not modeled: bipod and mounted recoil (`GRM_BipodDeployed_*`,
`GBM_Increase_ADS_*_BTM_Bipod` on M4A1 and QBZ-192, `GRM_Mounted*`). The operator decided
on 13 September to document these without model changes.

### Camera idle spring inputs (L127, 29 September 2026)

[L127](../../reference-data/provenance/frosty-2026-09-29-L127-camera-idle-spring.json)
checked 12 named f32 fields on each of 12 selected GS roots (144 raw reads). Ten
fields vary in this sample: the unzoomed/zoomed constants are 200–2000 / 200–3500,
damping is 0.4–0.9 / 0.42–0.85, and six `*SwitchTime` fields each have seven values
between approximately 0.083334 and 0.25. Both exponent fields are 30 throughout.
These ranges describe serialized parameters; units and effective camera output
are unresolved. BREN3 was resolved through its release descriptor because its
registry anchor is missing; the other 11 roots have matching named registry children.

The site's ballistic recoil amount and decay inputs are separate from this
camera tuple. No settling time, visual ranking or feature proposal follows from
the tuple alone. Reopen for a concrete release consumer/equation route that can
establish units, activation and zoom/transition composition; do not repeat the
parameter extraction or request a recording solely to explain these fields.

## Composite stats

The Precision tables are in `GlacierGameConfiguration/settings`
([field map](FIELD_MAP.md#composite-stat-tables-glaciergameconfigurationsettings),
[report](../../reference-data/provenance/frosty-precision-tables-2026-09-14.json)).
The investigation is in [composite stats findings](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/archive/COMPOSITE_STATS_FINDINGS.md).

The [current raw comparison](../../reference-data/provenance/frosty-site-precision-2026-09-23.json)
checks the site's 63 Precision tables against exact settings object GUIDs. All
39,946 values agree, including 4,946 table rows and the six base keys per weapon.
Each scalar and each flag used to derive `valid` is checked at its descriptor
offset in raw body `95ac6ffced530d79722a69ab6a2e9d79419e02e32cb5d5fa2225119e74ad822d`
(archive Head 4892017). The retained weapon associations use multiple scalar
fields; this check does not turn those associations into decoded native weapon
names. Runtime row selection, wildcard rules and interpolation remain separate
model questions. Shotgun Hipfire and Mobility inputs are outside this receipt.

## Evidence

The [seven melee source chains](../../reference-data/provenance/frosty-audit-melee-cust-validation-2026-09-23.json)
were checked against 26 fresh raw decodes. Each Ability reaches a CUST parent,
then a WB weapon blueprint and a firing configuration. Combat Knife, Dino
Machete, Dive Knife, Geko Knife and Ice Climbing Axe share one firing target.
EOD Arm and Sledgehammer each use a separate target. The first six share
`DTA_Melee`; Sledgehammer points to its own temporary deploy-time array.
CUST also has a separate model branch, so CUST itself must not be excluded as
cosmetic. WB/firing layout warnings remain; these links do not prove equal attack
damage, timing or live activation.

- [frosty-global-operands-2026-09-13.json](../../reference-data/provenance/frosty-global-operands-2026-09-13.json)
  (`scripts/frosty-global-operands.py`): 238 objects, 4,235 attachment links, 750 named
  registry entries, controller bindings, material checks.
- [frosty-global-followup-2026-09-13.json](../../reference-data/provenance/frosty-global-followup-2026-09-13.json):
  regeneration, sway and spotting joins.
- [frosty-global-compiled-trace-2026-09-13.json](../../reference-data/provenance/frosty-global-compiled-trace-2026-09-13.json):
  compiled resources and the collateral byte match.
- [frosty-grx-field-names-2026-09-13.json](../../reference-data/provenance/frosty-grx-field-names-2026-09-13.json)
  and [frosty-light-field-names-2026-09-13.json](../../reference-data/provenance/frosty-light-field-names-2026-09-13.json).
- History: [global-candidates audit](../archive/FROSTY_GLOBAL_CANDIDATES_2026-09-13.md) and
  [stat discovery](../archive/FROSTY_STAT_DISCOVERY_2026-09-13.md).

```powershell
python scripts/frosty-global-operands.py --root '<Frosty export root>' --out reference-data/provenance/frosty-global-operands-<date>.json --grid <raw grid 1> --grid <raw grid 2> --descriptors '<runtime>/SharedTypeDescriptors.ebx'
```

### Current Weapon Attributes model

Use [Weapon Attributes model](https://github.com/raymdl/BF6-Weapon-Analyzer/blob/main/docs/WEAPON_ATTRIBUTES_MODEL.md) for the four menu bars:
Hipfire uses its own dispersion ladder and an inferred increase-per-shot gate;
Control uses unrounded ADS recoil amount and variation; Precision uses per-weapon
1.4.3.0 lookup tables; Mobility weights deploy, ADS animation, sprint recovery,
ADS movement and moving-ADS dispersion indices, plus sprint-fire permission.
The 160 current panels match all four displayed values (640 values), including
12 combined-loadout panels. This is sampled menu validation, not proof of every
loadout or gameplay behavior. Historical captures remain separate. The site now calculates and displays these bars for both loadouts.

## Single-fire configured rate (L14, 24 September 2026)

`Field_be31b12d` is named `RateOfFireForSingleFire` by the current raw GRX
child/hash association, beyond the earlier SDK-name hypothesis. A fresh VSSM
check resolves the exact named child and raw fields: main rate 799.999023 at
byte 832, single rate 449.998993 at byte 840, primary mode 0 at byte 888.
The site already uses 449.999 for semi-auto and 799.999 for Folding Stock auto.
All 14 primary-single weapons agree with their source single rate to the site's
precision. No base semi-auto RPM correction follows from this review.

The 63 release primary blocks store single-rate values from 149.998993 to
1799.999023; the earlier 300-450 range was incomplete. Weapons without an
available single mode also store the field. Fire-rate modifiers can set main
and single rates separately (800/400 in WME_Firerate900_M10). These facts support
separate configured coordinates, not a universal runtime limit.

At this review the Analyzer did not expose a general manual single-fire mode (the
fire-mode selector was added later; see [Fire-mode selector source data](#fire-mode-selector-source-data-1435-l600-l604)). M4A1's source
main/single pair (899.999023/399.998993) gives a useful alternate-mode cadence
test before adding that feature. Keep mode availability, input buffering and
accepted-shot timing unresolved. [Receipt and reproduction](../../reference-data/provenance/frosty-2026-09-24-L14-single-fire-cadence.json).

## Bolt flag isolation (L1, 24 September 2026)

An all-route decoded-release search adds melee and M320 blocks to the infantry
comparison but no new flag pattern. Only `Field_c2b88435` differs alone between
observed six-flag vectors. MiniFix is all false; RagingHunter differs only in that
bit; M2010ESR is all true. These vectors were checked at raw descriptor offsets.
The surrounding timings, anchors and weapon mechanisms differ, so this is not
a controlled semantic mapping. No individual flag name or cadence correction
follows. The current registry association report also lacks these six hashes.

The search had no path/suffix filter and found no vehicle-like route in the
decoded release slice. This does not rule out undecoded or uncaptured vehicle
cases. Retain capture rank6; reopen with a same-weapon isolated modifier or a
new named consumer. [Scope, raw controls and reproduction](../../reference-data/provenance/frosty-2026-09-24-L1-bolt-flag-contrasts.json).

## Shooting recoil decay scale (L15, 24 September 2026)

The site stores `recoil.shootingDecScale` but does not read it in `sim/core.js`.
A source check found `ShootingRecoilDecreaseScale` (`Field_9b46e71d`) equal to
1.0 in both aim states of every release weapon GS, with neutral operands in
every captured release `Class_bb838ff6` recoil modifier. Fresh decoding from
hash-verified files confirmed the base values and all five operand members.

Thus an omitted non-neutral multiplier does not explain a recoil difference
within this scope. No numeric change is proposed. This result does not validate
the assumed recovery equation or exclude a different runtime setting/class.
Reopen only with a relevant non-unit value, non-neutral effect or consumer.
[Evidence and reproduction](../../reference-data/provenance/frosty-2026-09-24-L15-neutral-shooting-recoil-scale.json).

## Shotgun pellet-direction limit (L20, 24 September 2026)

The [bounded 185KSK trace](../../reference-data/provenance/frosty-2026-09-24-L20-pellet-direction-scope.json)
verifies the standard and Slug projectile selections. The examined Shot registry
anchors name speed, speed variation, damage indices and spawn delay; they do not
identify a pellet-direction distribution. Empty arrays in the two PDs are unnamed
and cannot prove absence of patterns. SDK direction names remain mapping clues.
No random-only runtime mechanism is established.

Controlled impact result, 22 October 2026: the operator's Firing Range wall
recordings (Analyzer `reference-data/provenance/shotgun-pattern-measurement-2026-10-22.md`)
put every pellet of a shell inside a cone whose radius is the blueprint
firing-dispersion angle (KS-18K 0.8°, M87A1 1.0°, DB-12 1.2°), at ADS and standing
hipfire alike, with the hip spread moving the shell rather than widening the
pattern, random centre-weighted placement, and no widening across rapid ADS
strings. The Analyzer's Firing Range samples pellets on that model; the
source mechanism and the density law remain untraced.

## DB-12 pellet-field naming limit (L72, 26 September 2026)

The [L72 bounded direct-registry check](../../reference-data/provenance/frosty-2026-09-26-L72-pellet-field-naming-limit.json)
reproduces the same-owner `Shot.DamageProtectionMultiplierIndex` control (`int32`
0, `00000000`, DP12_WB offset 640). The primary `Shot` anchor at GRX_Weapons
object 18935 has four child/hash pairs, but none names `Field_db0fcea2`. The base
DP12_WB candidate word is `int16` 16 (`1000`, offset 580). Selected Slug and #00
Buck modifier captures store the hash in `Class_ef0525cd` as `int32` 1
(`01000000`, offset 312) and `int32` 8 (`08000000`, offset 152); neither directly
imports `GRX_Weapons`.

This limits the tested naming route. It does not identify a modifier operation,
reject pellet interpretation, or establish runtime activation or composition.
Keep the current base 16 and Slug 1 site counts; L72 establishes no #00 Buck site
count. Reopen only with an independent typed target/operator association or a
native consumer trace.

## Long-range reach against a creator's records (L4136, 11 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-11-L4136-long-range-reach-creator-records.json). The site's flight model (`dv/dt = g - k|v|v`, k = PD `Drag`) with `TimeToLive` as seconds matches the long-range records of the creator Virtual Projectile once each record is placed on its build:

| Record (creator's description) | Build values | Model reach at 6 s, same-height hit |
|---|---|---|
| M2010 ESR 1,935 m headshot, 29 Oct 2025 ("tied world record"; 1,822 m on 26 Oct) | before 1.3.3.0: 800 m/s, Extended x1.25, Match drag 0.001 | 1,943 m |
| "~1,245m" maximum after the June 2026 update | 2.1.1.0: 760 m/s, Extended, Match 0.002 | 1,255 m |
| (current) | 2.1.3.0: Match 0.0025 from 2.1.2.0; ELR-40 keeps 0.002 | M2010 1,086 m; ELR-40 1,273 m |

Without the lifetime, the pre-1.3.3.0 model would allow about 2,906 m, so a record ceiling near 1,935 m supports `TimeToLive` as an enforced limit in seconds. The pre-1.3.3.0 values are EA's stated figures and percentages (L3360, L3365), not captured files. Only the Extended barrel with Match drag reaches 1,935 m; the creator does not state his barrel or ammo. His VSSM "303m/s" (26 Jul 2026) equals `VSSM_WB` on 1.4.2.5 (321 from 1.4.3.0). The descriptions were read, not the videos.

A reader guide with every weapon's lifetime and reach on 2.1.3.0, the sniper patch history, charts, the data files and the scripts that make them: [Bullet lifetime and sniper reach](../guides/sniper-bullet-reach/README.md).

## Projectile lifetime against the damage curve on 2.1.1.0 (L4074, 30 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-30-L4074-projectile-lifetime-reach-2110.json). `TimeToLive` raw-checked on all 94 `PD_*` files (buckshot 0.5 s, slug 2.0 s as L22 read them); 69 projectile keys in `data/ballistics.json`, 68 referenced, `PD_.375EnABELR_API` unused; 25 PD files are not site projectiles. All 353 ammo selections of `data/ammo.json` were integrated with the site's own `sim/ballistics.js` functions for the stored lifetime (level reach; a gravity-vector reach agrees within 7 m): no selection reaches less than its damage curve's last range. The shortest reach is 151.6 m (buckshot and flechette, 0.5 s at 400 m/s) against curves ending at 22 to 34 m, and the smallest reach-to-curve ratio is 3.5 (subsonic 9x19 PDW, 262 m against 75 m). The site has no lifetime bound today (the vector solver stops at 30 s, the distance slider at 300 m), and none is needed: a Range card lifetime note would apply nowhere. Note on the brief's control: the PD `InitialSpeed` (350 on 57 files, 0 on 12) is not the muzzle velocity; the site's 590 m/s for the M4A1 is `M4A1_WB Shot.InitialSpeed.z` (offset 1184), so the worker used the site velocity throughout. Whether the lifetime is enforced at runtime is unread; the PD-to-site join was by file name on 2.1.1.0.

## Projectile lifetime and reachability (L22, 24 September 2026)

The [current raw registry check](../../reference-data/provenance/frosty-2026-09-24-L22-projectile-lifetime.json)
names PD `Field_5ef7b9a1` **TimeToLive** through the exact paired GRX child/hash.
The selected 185KSK standard buck projectile stores 0.5; its Slug replacement
stores 2.0. The name is current source evidence, independent of the value match.
The generated binding report omitted these inherited-wrapper associations.

The site has a 30 s integration guard, but no projectile lifetime gate. With the
current bare KS-18K velocity 400 m/s and drag 0.0035, a lifetime of 0.5 s would
end the modeled level flight near 151.61 m; 2 s would give about 381.35 m. At
200 m the site returns about 0.72412 s flight time and a conditional all-pellet
damage-curve value of 32. These calculations do not establish a native range limit.

Seconds, the lifetime start event and runtime expiry need the L22 capture.
If confirmed, model trajectory reachability separately from damage conditional
on a hit. Do not infer a zero-damage curve point from an expired projectile.

## Base shot-speed variation (L23, 24 September 2026)

The [release primary-WB check](../../reference-data/provenance/frosty-2026-09-24-L23-neutral-speed-variation.json)
confirms named `Shot.InitialSpeedVariation` (`Field_661b879d`) is 0.0 in all
63 checked release primary roots. Fresh decoding and independent descriptor/raw
checks agree. The site's deterministic initial velocity omits no nonzero value
from this specific base field. No change is proposed. This does not rule out
modifier or runtime effects and does not identify a sampling distribution.

## Recovery-axis modifier scope (L26, 24 September 2026)

The [31-object follow-up](../../reference-data/provenance/frosty-2026-09-24-L26-controller-only-axis-sample.json)
finds only the L19 controller modifier with a non-neutral vertical or horizontal
recovery-axis operand. It stores vertical multiply 0.8836 in both aim states.
The other 30 checked release `Class_bb838ff6` modifiers have neutral operands on
both targets in both aim states. No additional axis correction is proposed.
This scope does not cover other classes or different targets such as Match
Trigger's recovery factor, and does not establish runtime activation.

## Lifetime scope beyond shotguns (L25, 24 September 2026)

The [exact site-projectile check](../../reference-data/provenance/frosty-2026-09-24-L25-selected-projectile-lifetimes.json)
raw-verifies TimeToLive on all 64 projectile GUIDs currently used by the site.
Using current bare-weapon velocity plus each ammo treatment, 32 of 328 selections
have a conditional lifetime boundary within 300 m: 12 buckshot/flechette choices
on four shotguns and 20 Subsonic/Subsonic HP choices on ten weapons.
The parent checked the current projectile mappings and called the unchanged site
velocity and flight-time functions for each selection.

For CZ3A1 Subsonic, source lifetime 2.0 and current velocity 215.04 m/s give about
262.40 m in the level-horizontal model, or 262.30 m with the vector solver at
zero launch angle. USG-90 Subsonic is close to the display boundary at about
299.94 m (299.85 m vector), so it is a poor first capture control. Other barrel
velocities and launch angles change these predictions. The remaining selections
pass 300 m in this screening model; this is not a native range guarantee.

The L22 lifetime-units and native-expiry limits still apply. Add a subsonic
control to the capture before proposing loadout-dependent reachability.

The [L28 compensation check](../../reference-data/provenance/frosty-2026-09-24-L28-subsonic-compensation-scope.json)
verified the exact CZ3A1 Subsonic selection chain. It selects two SpotRange effects,
a muzzle-velocity operand about 0.64, a SubsonicSFX effect, and the separate GS
recoil modifier. Its primary WB projectile matches the current site base PD.
The SFX local child imports a handheld firing Sound source patch. No independently
identified lifetime compensation or projectile replacement was found in this
bounded chain. Unnamed muzzle-effect fields and native compensation remain open;
this check does not turn the conditional range into a confirmed game limit.

### Shooter-velocity inheritance source limit (L32, 24 September 2026)

The [bounded source check](../../reference-data/provenance/frosty-2026-09-24-L32-inherited-velocity-scope.json)
read BREN3's exact current Shot registry anchor and its linked InitialSpeed group.
Neither identifies `InheritedWeaponSpeedAmount`. The independently named
InitialSpeedVariation control is float32 zero at offset 432.

SDK `InheritedWeaponSpeed` has Up, Forward and Left members. A nested Shot
structure has three floats and three references, but that shape does not identify
its meaning. All three floats are zero and all three references are null in the
63 checked primary weapon roots. Thus the references provide no named target;
they do not prove that the game inherits zero shooter velocity. Keep the site's
stationary-launch scope and use the L32 capture to test moving-shooter behavior.

The [L34 primary spawn-delay check](../../reference-data/provenance/frosty-2026-09-24-L34-neutral-spawn-delay.json)
uses the independently named `SpawnDelay` field from that BREN3 anchor. All 63
checked primary WB values are raw float32 zero. No nonzero base delay is missing
from current flight timing on this evidence. Native time origin, trigger latency
and selected runtime overrides remain outside this result.

### LMG heat configuration (L35, 24 September 2026)

The [current raw registry check](../../reference-data/provenance/frosty-2026-09-24-L35-lmg-heat-source-scope.json)
independently names HeatPerBullet, HeatDropPerSecond, OverHeatThreshold,
OverHeatDropDelay and OverHeatPenaltyTime on the M27IAR primary firing block.
The same descriptor class on M250, M/60 (M60E6) and L110 (Minimi) stores
HeatPerBullet 0, drop rate about 0.2, threshold about 0.8, delay 0 and penalty 3.
These base values do not support adding per-bullet heat accumulation to those
three site weapons.

DRS-IAR (M27IAR source) stores HeatPerBullet about 0.0025,
HeatDropPerSecond about 0.2, OverHeatThreshold 1, OverHeatPenaltyTime 0 and
OverHeatDropDelay 0. Under a simple additive model with continuous cooling,
0.0025 * 771.428 / 60 = 0.03214 heat/s, well below 0.2 heat/s cooling;
a zero penalty supplies no timed lockout even if the threshold is reached.
Without cooling, a zero-start threshold would take about 400 shots. These are
conditional calculations, not native behavior. The L35 capture is optional and
low value unless source evidence shows cooling pauses during fire or another
penalty mechanism. Initial heat, threshold handling and native use remain unresolved.

The [L36 primary-root scan](../../reference-data/provenance/frosty-2026-09-24-L36-primary-heat-scope.json)
raw-verifies all five fields on 63 release roots: only DRS-IAR has nonzero
HeatPerBullet. Its site base magazine is 31; selected capacities are 30-60.
Even 60 shots without cooling add only about 0.15 heat against threshold 1
(about 400 shots). No base heat gate is proposed under this conditional model;
selected overrides and native cooling/penalty rules remain outside the result.

## Nominal and loaded magazine counts

The [L37 raw check](../../reference-data/provenance/frosty-2026-09-24-L37-configured-magazine-counts.json)
retains the pilot's site/source comparisons: M433 20 Fast 20/21, DB-12 14/16 and
M60 50 Rnd 50/50. Their base ammo structs all store `InitialAmmo = -1`; this is
not a positive loaded count. Neither the field name nor the differences prove
chamber, spawn or reload behavior. Keep the existing capture pilot unchanged.

[L48](../../reference-data/provenance/frosty-2026-09-24-L48-loading-fields.json)
adds a varying ammo integer, `Field_bd024e1d`: DP12 stores 2, M1014 and M87A1
store 99, and HK433/M60E6/185KSK store -1. No name was found in the retained
registry-binding receipt. These controls prevent calling the field a chamber
count from the DP12 value alone. Named replenishment and reload bounds/types
also do not establish loaded-at-spawn behavior. Keep the existing capture pilot;
reopen this field only with a name, consumer or relevant selected override.

[L110](../../reference-data/provenance/frosty-2026-09-28-L106-L111-orchestrator-trial.json) extracts the ammo struct for all 63 weapon bodies and 125 magazine WPMs
(`InitialAmmo` -1 on every row). Base `MagazineCapacity` equals the site `mag` on all 63
weapons (31 for the 30-round HK433 default), while site magazine choices store the menu
nominal. Joined through the Ability object and selector list, source capacity exceeds the
nominal by 1 on every non-LMG row (171 of 182 magazine-WPM rows and 94 of 107 default
rows), by 0 on large belt LMG magazines (45-200 rounds) and the two revolvers, and by 2 on
the DB-12. That fits a chambered round on closed-bolt weapons; the rule for when the game
loads it stays unresolved. `NumberOfMagazines` also varies with the magazine choice (M4A1
20 Rnd 21x10, 36 Rnd 37x6, 40 Rnd 41x6), so carried rounds differ by choice; whether the
count includes the loaded magazine is unresolved.

## Paired release and hotfix sample

The [L39 comparison](../../reference-data/provenance/frosty-2026-09-24-L39-paired-build-raw.json)
found byte-identical KORD 6P67 GS, WB and referenced projectile files between
retained release Head 4892017 and fresh hotfix Head 4892087 captures. This rules
out serialized changes in those three bodies only; selected modifiers, other
weapons and native behavior are outside the comparison.

The broader [L46 catalog screen](../../reference-data/provenance/frosty-2026-09-24-L46-site-route-build-screen.json)
finds equal SHA1/size/GUID records for 534 distinct site-linked routes across
those builds: 63 WB roots, 63 GS roots, eight selected modifier routes, and
463 projectile-input graph routes with overlap. The last group includes only
64 PD assets, plus ammo attachments and source links. These are catalog records,
not a new raw-byte audit or a native-behavior claim. No changed route in this
sample warrants further field comparison.

[L57](../../reference-data/provenance/frosty-2026-09-24-L57-muzzle-build-screen.json)
adds nine non-overlapping muzzle operand routes with equal catalog records.
No new raw follow-up is indicated in that sample; the same catalog limits apply.

## Ballistic calculation consistency

[L43](../../reference-data/provenance/frosty-2026-09-24-L43-ballistic-consistency.json)
compares the current scalar travel-time and vector trajectory functions for 328
recorded weapon/ammo selections. Across 32,378 integer TTK-chart points, the
largest difference is 0.00389 ms; across 97,088 target-view points it is 2.786 ms
(CZ3A1 Subsonic, 300 m). The functions use different gravity/drag assumptions;
this is not evidence of native behavior. No change or new capture is proposed.
Configured lifetime remains conditional; the existing L25 boundary test remains.

## Spread summary across a shot cycle

[L45](../../reference-data/provenance/frosty-2026-09-24-L45-spread-summary.json)
finds a software contradiction: the DB-12 reset loadout shows hip standing
spread **1.44 degrees to 1.44 degrees**, while its shot-2 tooltip shows
**1.95 degrees**. The summary returns the recovered sample after shot 50,
which falls after the long gap; it does not return the cycle peak. The difference
appears within two shots of the selected 14-round magazine. Raw checks cover
21 dynamic spread/timing operands; the two-shot cycle and baseline remain
existing site premises. Propose a peak pre-shot summary for operator review.
No new capture is needed for this software issue; native recovery and firing
gates stay open.

## Recoil integration check

[L44](../../reference-data/provenance/frosty-2026-09-24-L44-recoil-integration.json)
raw-checks 64 decay fields on eight GS roots and compares 16 aim groups with
independent integration of the same assumed equation. Maximum errors are
0.002474 degrees for one interval and 0.007623 degrees in a scalar pulse check
capped at base magazine size. This proxy omits shot delivery, direction and
attachment effects; it is not a full recoil pattern. No numerical change or new
capture is proposed. Native recovery remains unresolved.

[L56](../../reference-data/provenance/frosty-2026-09-24-L56-full-recoil-path.json)
compares actual reset ADS paths for M87A1 (7 shots) and DB-12 (14 shots), including
25 ms delivery and paired cadence, with finer integration of the same equation.
Maximum pre-shot point errors are 0.006992° and 0.009645°; adjacent finest results
differ by less than 2e-12°. All 24 source fields passed raw checks. Seed 0 and zero
compensation only; neither case overlaps impulses. This is not a native-equation
validation or an error bound for other loadouts; no new capture is required.

## Current ammo site value audit (30 September 2026)

The ammo audit uses 1.4.3.5, Head 4909002, descriptor `4c28ad65...`, and the
mixed-source baseline in register assumption A01. Current raw operands were read;
prior selection joins retain their original Head 4892017 and carry forward by raw
hash. This establishes serialized configuration, not native activation.

- [Curves, L580-L582](../../reference-data/provenance/frosty-2026-09-30-site-audit-ammo-curves.json): 328 selections; 20 exact, 293 float32-equivalent decimal differences, 11 reviewed function-equivalent representations, and four reviewed M45A1 step deviations. No new value mismatch. The eight curves stored in ammo.json are included; inherited weapons.json curves provide selection context for the separate weapons audit.
- [Pellets, L588](../../reference-data/provenance/frosty-2026-09-30-site-audit-ammo-pellets.json): all 16 primary shotgun selections match. Buckshot and Flechette have 16 pellets, #00 Buck eight, and Slugs one in the configured source routes.
- [Subsonic velocity, L583](../../reference-data/provenance/frosty-2026-09-30-site-audit-ammo-velocity.json): all 31 treatments agree within precision. The maximum conditional speed difference is 0.00001284 m/s. Source WPM effects serialize multipliers; site tiers represent powers of 0.8. Native ammo/barrel order and display rounding remain unresolved.

Precision differences are counted under [L107](../../reference-data/provenance/frosty-2026-09-28-L107-precision-audit.json)
and do not become proposals. The reviewed M45A1 step retains the 13 September
damage/BTK observation; it is not a newly found defect. Current raw field paths,
offsets, values and hashes are in the family receipts' external comparison and
worker artifacts. No site data, simulation or UI was changed.

## Interdictor range description conflict (L740, 1 October 2026)

[L740 receipt](../../reference-data/provenance/frosty-2026-10-01-L740-interdictor-range-description.json). The current selected normal-health curve and the matching health curve both reach 100 damage at 120 m and retain 100 at 160 m. The same-owner 120 m/100 control and 20 raw operands passed on Head 4909002. Selection identity reuses the original Head 4892017 exact association by raw hash.

The site numerical curve matches. L740 originally recorded a 150 m description conflict. [L905](../../reference-data/provenance/frosty-2026-10-01-L905-weapon-ui-statements.json) corrects the current-text assertion: exact metadata string ID A89AE617 in the pinned current TSV states 120-160 m, and the current site description also ends at 160 m. The older L740 receipt and historical 150 m wording remain preserved. Its current-localization assertion had no exact string-ID/raw-text proof. The selected curve remains at 100 damage through 160 m. No new site edit, native execution measurement or recording was made in the UI run.

## Patch-note coverage questions (1 October 2026)

[Coverage receipt](../../reference-data/provenance/frosty-2026-10-01-patch-notes-coverage.json). L741 asks whether the announced removal of unintended water-target reductions has a named consumer for the selected Match projectiles. L745 asks for normal melee damage/cadence; L746 asks for one exact destructible-cover owner. These could add conditional damage or comparison stats. All three are now closed as route-limit findings, each with its reopen condition: L741 and L746 in the [ranked gunfight route qualification](#ranked-gunfight-route-qualification) at the top of this page, L745 in [Soldier](SOLDIER.md#ranked-melee-ping-and-sneaking-route-qualification). The existing projectile/profile inventory does not establish those rules. Each question has its own EA prediction and missing-control gate in the coverage receipt. L740 is the completed text/curve conflict above.

All 153 official sources were read; the final coverage files preserve item-level mappings and release state. Only current released questions were ranked. No new recording, native execution claim or site edit.

<!-- L900-weapon-ui:start -->
## Player-facing weapon descriptions (L900, corrected by L905)

[L900](../../reference-data/provenance/frosty-2026-10-01-L900-weapon-ui-census.json) records current UI strings for the 63 site names. [L905](../../reference-data/provenance/frosty-2026-10-01-L905-weapon-ui-statements.json) corrects the wording comparison to 61 of 63: M4A1 and KTS100 were comparison decoding errors, while M2010 ESR and SV-98 are missing-string cases supported by archived screenshots. Exact selected UI/gameplay receiver joins remain unresolved. Text availability alone is not loadout activation or quantitative gameplay proof.
<!-- L900-weapon-ui:end -->

<!-- native-semantics:L1001:start -->
### Exact descriptor enum reader (L1001)

Exact descriptor enum membership is available through the L1001 reader. Current atlas application adds no zeroing, stance/state, spotting or vehicle enum names. Hash members stay unnamed. See the [receipt](../../reference-data/provenance/frosty-2026-10-01-L1001-descriptor-enum-reader.json) for identity counts, controls and limits.
<!-- native-semantics:L1001:end -->

<!-- native-semantics:L1002:start -->
### Curve and table reader boundary (L1002)

The L1002 reader identifies exact controlled curve/table schemas in the current atlas. Site-model interpolation controls do not name physical axes or native interpolation in other owners. No atlas semantic meaning or site number changes. See the [receipt](../../reference-data/provenance/frosty-2026-10-01-L1002-curve-table-reader.json) for identity counts, controls and limits.
<!-- native-semantics:L1002:end -->

<!-- L905-weapon-statements:start -->
## Displayed peak-damage intervals and cylinder count (L905)

[L905](../../reference-data/provenance/frosty-2026-10-01-L905-weapon-ui-statements.json) ties five displayed peak intervals to exact previously selected tweakable damage curves and rereads the current equal-hash bytes. It retains original Head 4892017 associations rather than relabeling them as new selection measurements.

| Weapon | Displayed interval and selected tweakable peak | Separate health-curve peak |
|---|---:|---:|
| L115 | 100-133 m | 100-150 m |
| PSR | 90-120 m | 100-150 m |
| M2010 ESR | 75-100 m | 75-120 m |
| SV-98 | 54-75 m | 54-90 m |
| Interdictor | 120-160 m | 120-160 m |

The first four parallel health curves differ and remain separate source facts; the selected tweakable intervals match the modeled site curves. Native health-curve selection is not inferred. M357's eight-shot statement agrees with current source MagazineCapacity 8. The current Interdictor metadata/TSV states 120-160 m, correcting L740's stale current-text assertion while preserving that receipt. These 11 numeric effect/count tokens match source and site. No new implementation proposal follows. A stat-screen or existing approved EA text check predicts these exact interval endpoints and the eight-shot capacity; no new recording was made.
<!-- L905-weapon-statements:end -->

<!-- L902-weapon-attributes:start -->
## Current player-facing bar model check (L902)

[L902](../../reference-data/provenance/frosty-2026-10-01-L902-weapon-attributes-ui.json) confirms current source support for the four implemented Weapon Attributes candidates: Hipfire, Precision, Control and Mobility. Seven compiled delegate hashes and the exact Precision settings body match reviewed evidence. The Control known-answer input/constant check passes. Menu-score candidates remain distinct from physical stat units, native provider selection and final renderer normalization. No universal clamp or new atlas field meaning is established; 0 known-limit families and 0 contexts receive meaning. No new implementation proposal follows.
<!-- L902-weapon-attributes:end -->

## L3359 - Bolt-action sweet spot ranges are the 100 stretch of the bullet damage curve (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3359-bolt-action-sweet-spot-ranges.json). Dataset: `reference-data/frosty/bolt-action-sweet-spots.json`. EA's [1.3.3.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0) give four sweet spot ranges. Each is the span over which the stored bullet damage curve (`Field_2ad7e688`, registry `TweakableDamageCurve.XYValues`) holds its top value 100:

| Rifle | Bullet file (name-only join) | EA old range | EA new range | Stored curve points (distance m, value) | Stored range at 100 |
|---|---|---|---|---|---|
| L115 | `PD_.338LapuaMagnum2` | 120-175 | 100-133 | (75, 80), (100, 100), (133, 100), (175, 62) | 100-133 |
| M2010 ESR | `PD_.300WinMag` | 75-120 | 75-100 | (54, 80), (75, 100), (100, 100), (133, 62) | 75-100 |
| PSR | `PD_.338NormaMagnum` | 100-150 | 90-120 | (75, 80), (90, 100), (120, 100), (160, 62) | 90-120 |
| SV-98 | `PD_762x54mmR_Bolt` | 54-90 | 54-75 | (0, 80), (36, 80), (54, 100), (75, 100), (100, 62) | 54-75 |

- Own curve, registry default and the Match ammunition file agree for all four; the armor curve is the same.
- The sweet spot is not a separate setting: 80 before the range, 100 inside, falling to 62 after.
- EA's old ranges are not in these files.
- `PD_.416Barrett` holds a 100 stretch from 120 to 160 m and `PD_556x45mmNATO_Bolt` none; EA gives no figure for either.

68 raw-offset checks matched.

Test: L115 body shot on a full-health soldier at 90 m and at 110 m.

## L3360 - EA's 1.3.3.0 muzzle velocity table against stored values (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3360-ea-muzzle-velocity-table.json). Dataset: `reference-data/frosty/ea-muzzle-velocity-1-3-3-0.json`. From the [1.3.3.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0). Registry row `<weapon>_WB...Shot.InitialSpeed.z`; own value `Class_35259f6b.Field_0bf4f62b.Field_32a99b9c`. Weapon names are joined by name only.

| EA name | Weapon file (name-only join) | EA old | EA new | Registry default | Own value |
|---|---|---|---|---|---|
| ES 5.7 | `FiveSeven_WB` | 650 | 510 | 510 | 510 |
| LMR27 | `ARADMR_WB` | 880 | 800 | 800 | 800 |
| SCW-10 | `APC10_WB` | 428 | 398 | 398 | 398 |
| SG 553R | `SIG553R_WB` | 519 | 483 | 483 | 483 |
| TR7 | `Tavor7_WB` | 648 | 604 | 604 | 604 |
| NVO-228E | `ACE32_WB` | 671 | 626 | 626 | 626 |
| M417A2 | `HK417A2_WB` | 600 | 560 | 560 | 560 |
| M121 A2 | `MG5_WB` | 600 | 560 | 560 | 560 |
| CZ3A1 | `ScorpionEvo3_WB` | 360 | 336 | 336 | 336 |
| M240L | `M240L_WB` | 630 | 590 | 590 | 590 |
| M4A1 | `M4A1_WB` | 630 | 590 | 590 | 590 |
| VCR-2 | `VHS2_WB` | 704 | 660 | 660 | 660 |
| SOR-300SC | `SCARSC_WB` | 563 | 528 | 528 | 528 |
| GRT-BC | `MSBSGROTB_WB` | 599 | 563 | 563 | 563 |
| RPKM | `RPKM_WB` | 670 | 630 | 630 | 630 |
| M123K | `MG4K_WB` | 670 | 630 | 630 | 630 |
| M433 | `HK433_WB` | 670 | 630 | 630 | 630 |
| SGX | `MPX_WB` | 402 | 378 | 378 | 378 |
| QBZ-192 | `QBZ192_WB` | 644 | 608 | 608 | 608 |
| DRS-IAR | `M27IAR_WB` | 720 | 680 | 680 | 680 |
| M/60 | `M60E6_WB` | 720 | 680 | 680 | 680 |
| AK4D | `G3A4_WB` | 720 | 680 | 680 | 680 |
| PW5A3 | `MP5MLI_WB` | 432 | 408 | 408 | 408 |
| M16A4 | `M16A3_WB` | 720 | 680 | 680 | 680 |
| SVK-8.6 | `SVCh_WB` | 720 | 680 | 680 | 680 |
| PSR | `MRAD_WB` | 720 | 680 | 680 | 680 |
| SV-98 | `SV98M_WB` | 720 | 680 | 680 | 680 |
| L115 | `L115A3_WB` | 703 | 664 | 742 (differs) | 742 |
| L110 | `Minimi_WB` | 780 | 740 | 740 | 740 |
| B36A4 | `G36_WB` | 780 | 740 | 740 | 740 |
| M277 | `XM7_WB` | 624 | 592 | 592 | 592 |
| PP-19 | `PP19_WB` | 468 | 444 | 444 | 444 |
| M39 EMR | `M39EMR_WB` | 800 | 760 | 760 | 760 |
| SVDM | `SVDM_WB` | 800 | 760 | 760 | 760 |
| GRT-CPS | `MSBSGROTCPS_WB` | 800 | 760 | 760 | 760 |
| M2010 ESR | `M2010ESR_WB` | 800 | 760 | 760 | 760 |
| Mini Scout | `MiniFix_WB` | 800 | 760 | 760 | 760 |
| M250 | `M250_WB` | 760 | 724 | 724 | 724 |
| Kord 6P67 | `6P67_WB` | 760 | 724 | 724 | 724 |
| USG-90 | `P90_WB` | 570 | 543 | 543 | 543 |
| SL9 | `APDW_WB` | 510 | 486 | 486 | 486 |
| L85A3 | `L85A3_WB` | 814 | 778 | 778 | 778 |
| UMG-40 | `UMP40_WB` | 488 | 467 | 467 | 467 |
| SOR-556Mk2 | `SCARL_WB` | 800 | 768 | 768 | 768 |
| PW7A2 | `MP7A2_WB` | 600 | 576 | 576 | 576 |
| VZ.61 | `Skorpion_WB` | 326 | 313 | 313 | 313 |
| AK-205 | `AK205_WB` | 737 | 708 | 708 | 708 |
| KTS100MK8 | `Ultimax_WB` | 840 | 808 | 808 | 808 |
| RPK-74M | `RPK74M_WB` | 840 | 808 | 808 | 808 |
| KV9 | `Vector_WB` | 348 | 362 | 362 | 362 |

- Registry default = EA's new figure for 49 of 50.
- Own values: 50 read, 49 equal EA's new figure, 0 equal the old one.
- L115: stored 742, EA 664. 742 x 0.8^0.5 = 663.7; 0.8^n is the barrel velocity tier factor (FIELD_MAP.md), so EA's figure may include the default barrel. Not traced. Withdrawn in L3361: no stored barrel gives that factor.

100 raw-offset checks matched.

## L3361 - The L115's 742 m/s is not turned into EA's 664 by any barrel (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3361-l115-velocity-barrel-check.json). L3360 suggested EA's L115 figure might include a barrel penalty. The stored velocity effects are `WME_MuzzleVelocity_M05` 0.8, `_M10` 0.64, `_M15` 0.512 and `_P05` 1.25. The L115's barrels:

| Barrel package (L115 ability references its unlock) | Velocity effect | Factor | L115 velocity |
|---|---|---|---|
| `WPM_BRL_Basic_W10` | none | 1 | 742 |
| `WPM_BRL_Fluted_W20` | none | 1 | 742 |
| `WPM_BRL_Short_W15` | `WME_MuzzleVelocity_M05` | 0.8 | 593.6 |
| `WPM_BRL_Extended_W05` | `WME_MuzzleVelocity_P05` | 1.25 | 927.5 |

- The factor needed for 664 is 0.8949; no stored effect holds it. The L3360 suggestion is withdrawn.
- The reductions are used by Short barrels and subsonic ammunition, the increase by Extended barrels (byte search of effect GUIDs).
- The earlier receipt `frosty-1.4.2.5-l115-velocity.json` already found no velocity modifier on the Basic Barrel.

The site keeps 742. 7 raw-offset checks matched.

Test: L115 with Basic Barrel, velocity on the stat card or time of flight at a known distance.

## L3362 - EA's 1.3.3.0 body-part multipliers are the grid arrays, not the scalar (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3362-ea-body-part-multipliers.json). Dataset: `reference-data/frosty/soldier-body-part-multipliers.json`. Each grid cell (projectile material x soldier bone material) holds a scalar (`Field_674633de`) and a multiplier array (`Class_c180226c`). Against EA's [1.3.3.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0):

| Material | Bullet files | Class (by name) | Abdomen array | Limb array | Old scalar, abdomen / limb | EA 1.3.3.0 stomach and limbs |
|---|---|---|---|---|---|---|
| 275 | .40SW, .45ACP, 57x28mm, 9x19mm | sidearm | 1 | 1 | 1 / 1 | 1 |
| 276 | .300BLK_Carbine, 545x39mm_Carbine, 556x45mmNATO_Carbine, 58x42mm_Carbine and 3 more | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 277 | 545x39mm, 556x45mmNATO, 762x39mm | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 278 | 545x39mm_MG, 556x45mmNATO_MG, 762x39mm_MG | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 279 | 12gaNo00Buck275_Pump, 12gaNo00Buck275_Semi, 12gaNo00Buck300_Pump, 12gaNo00Buck300_Semi and 4 more | shotgun | 1 | 1 | 1 / 1 | 1 |
| 286 | 12gaSlug275_Pump, 12gaSlug275_Semi, 12gaSlug300_Pump, 12gaSlug300_Semi | shotgun | 1 | 1 | 1 / 1 | 1 |
| 290 | .300WinMag, .300WinMag_Match, .338LapuaMagnum2, .338LapuaMagnum2_Match and 4 more | sniper | 0.67 | 0.67 | 0.8 / 0.8 | 0.67 |
| 291 | 556x45mmNATO_Semi | DMR | 0.91 | 0.91 | 1 / 1 | 0.91 |
| 351 | 556x45mmNATO_Bolt | sniper | 0.67 | 0.67 | 1 / 1 | 0.67 |
| 491 | .357Magnum, .44Magnum | sidearm | 1 | 1 | 1 / 1 | 1 |
| 492 | 46x30_PDW, 57x28mm_PDW | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 493 | .40SW_PDW, 10x25mm_PDW, 32ACP_PDW, 9x19mm_PDW | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 494 | 68x51mm_Carbine, 762x51mmNATO_Carbine | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 496 | 762x51mmNATO, 762x51mmNATO_MG | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 497 | 68x51mm_MG | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 498 | .338LapuaMagnum_Semi, .338LapuaMagnum_Semi_Match, 762x51mmNATO_Semi, 762x51mmNATO_Semi_Match and 2 more | DMR | 0.91 | 0.91 | 1 / 1 | 0.91 |
| 499 | 12gaFlechette275_Pump, 12gaFlechette275_Semi, 12gaFlechette300_Pump, 12gaFlechette300_Semi | shotgun | 1 | 1 | 1 / 1 | 1 |
| 621 | 556x45mmNATO_Minigun | automatic | 0.84 | 0.84 | 1 / 1 | 0.84 |
| 784 | .416Barrett, .416Barrett_Match | sniper | 1 | 1 | 1 / 0.8 | 0.67 |

- Not new: that the head, torso and limb multipliers are read from these arrays is already in [Hit zones](#hit-zones) (site-scripts/frosty-hit-zones.py, 63 weapons). New here: the arrays equal EA's 1.3.3.0 figures, and the scalar in the same cell is a stale value that must not be used for soldier body parts.
- The arrays hold EA's new stomach and limb figures (0.84 automatic, 0.91 DMR, 0.67 sniper, 1.0 sidearms and shotguns). The scalars hold the old ones.
- Head table, the same for every bullet: `[1, 1.34, 1.5, 1.75, 1.8, 1, 1, 1, 1, 1, 1, 1.4, 1.57, 1.8, 1.8]`. Indexes 1-3 are EA's old headshot values, 11-13 the new automatic ones.
- Chest (material 115) is 1.0 everywhere. EA's 'against armor' values need the armor target material, not identified.
- Earlier leads that used the scalar for a soldier's abdomen (L3329, L3338, L3342, L3357) need their arrays checked; vehicle targets are not affected (L3323).

115 raw-offset checks matched.

## L3365 - EA's 1.3.3.0 drag change against stored drag (9 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-09-L3365-ea-bullet-drag-change.json). EA's [1.3.3.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0): bullet drag up 40% for all weapons and 100% with Match Grade ammunition. Stored drag (`Field_30c37c24`, registry `BulletEntityData.Drag`) by group of bullet file:

| Group | Files | Drag values |
|---|---|---|
| Multiplayer standard bullets | 56 | 0.0035 (own) / 0.0035 (registry): 54, 0.0035 (own) / no row (registry): 2 |
| Match bullets | 9 | 0.002 (own) / 0.002 (registry): 8, 0.002 (own) / no row (registry): 1 |
| Single-player bullets | 23 | 0.0025 (own) / 0.0025 (registry): 19, 0 (own) / 0 (registry): 2, 0.0035 (own) / no row (registry): 1, 0.002645 (own) / 0.002645 (registry): 1 |

- 0.0025 x 1.4 = 0.0035: the single-player files hold what would be the value before the change. A correspondence, not a traced history.
- Match 0.002 is twice 0.001; no file holds 0.001 for a Match bullet.
- Match still has less drag than standard (0.002 against 0.0035).

172 raw-offset checks matched.

## L4000 - Registry default equals the own value on every site weapon row (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4000-weapon-registry-default-equals-own.json). Dataset: `reference-data/frosty/weapon-registry-own-comparison.json`. Vehicles and gadgets store two numbers for some properties, a registry default and an own value, and EA's figures follow the registry (L3356). The same comparison for the site's weapons:

| Family | Site owners | With registry rows and a saved file | Row names compared | Values compared | Differing |
|---|---|---|---|---|---|
| Weapon file (`_WB`) | 63 | 63 | 60 | 2771 | 0 |
| Firing data (`GS_`) | 63 | 62 | 206 | 11500 | 0 |
| Bullet file (`PD_`) | 64 | 61 | 13 | 567 | 0 |

- No row differs. Site values read from the own fields need no change on this ground.
- Not compared: rows under `WeaponModifierDataAssets`, and rows whose default is a list (damage curve points). Site owners without a row or saved file: WB: none; GS: GS_BREN3; PD: PD_545x39mm_MG, PD_9x39mm_Match, PD_9x39mm_Semi.
- The own path chosen for each row name is in the dataset; the rate-of-fire, reload, magazine and bolt paths equal the names already in FIELD_MAP.md.

Differences on other owners found by the same pass and not in the L3314 census (gadget and vehicle work, not examined here):

| Owner | Row | Registry default | Own value |
|---|---|---|---|
| `Gadget_ATMine_WB` | `eaponEntityData.WeaponFiring.PrimaryFire.Shot.InitialSpeed.y` | 0.333 | -0.1 |
| `SupplyPouch_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0 | 1 |
| `DeployableCover_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `Gadget_ATMine_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `PTKM1R_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `DeployableMortar_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `SniperDecoy_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `M4SLAM_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0.75 |
| `MPAPS_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `M18Claymore_WB` | `onFiring.PrimaryFire.FireLogic.ReloadInfoArray[0].ReloadTime` | 0.5 | 0 |
| `Gadget_ATMine_WB` | `aponEntityData.WeaponFiring.PrimaryFire.FireLogic.RateOfFire` | 200 | 85 |
| `SniperDecoy_WB` | `aponEntityData.WeaponFiring.PrimaryFire.FireLogic.RateOfFire` | 550 | 60 |
| `M18Claymore_WB` | `aponEntityData.WeaponFiring.PrimaryFire.FireLogic.RateOfFire` | 300 | 60 |
| `Gadget_ATMine_WB` | `eaponEntityData.WeaponFiring.PrimaryFire.Shot.InitialSpeed.z` | 1.25 | 3 |
| `Gadget_SupplyCrate_WB` | `eaponEntityData.WeaponFiring.PrimaryFire.Shot.InitialSpeed.z` | 6.5 | 5 |
| `GS_RPG7v2` | `MinMaxDispersion.Zoomed.Standing.Stationary.MinAngle` | 0.05 | 0 |
| `GS_AT4` | `MinMaxDispersion.Zoomed.Standing.Stationary.MinAngle` | 0.35 | 0 |
| `GS_MBTLAW` | `MinMaxDispersion.Zoomed.Standing.Stationary.MinAngle` | 0.35 | 0 |
| `GS_RPG7v2` | `MinMaxDispersion.Zoomed.Crouching.Moving.MinAngle` | 0.25 | 0.2 |
| `GS_AT4` | `MinMaxDispersion.Zoomed.Crouching.Moving.MinAngle` | 0.6 | 0.2 |
| `GS_MBTLAW` | `MinMaxDispersion.Zoomed.Crouching.Moving.MinAngle` | 0.6 | 0.2 |
| `GS_RPG7v2` | `MinMaxDispersion.Zoomed.Prone.Moving.MinAngle` | 0.25 | 0.15 |
| `GS_AT4` | `MinMaxDispersion.Zoomed.Prone.Moving.MinAngle` | 0.6 | 0.15 |
| `GS_MBTLAW` | `MinMaxDispersion.Zoomed.Prone.Moving.MinAngle` | 0.6 | 0.15 |
| `GS_RPG7v2` | `MinMaxDispersion.Zoomed.Prone.Stationary.MinAngle` | 0.05 | 0.1 |
| `GS_AT4` | `MinMaxDispersion.Zoomed.Prone.Stationary.MinAngle` | 0.35 | 0.1 |
| `GS_MBTLAW` | `MinMaxDispersion.Zoomed.Prone.Stationary.MinAngle` | 0.35 | 0.1 |
| `GS_AT4` | `MinMaxDispersion.Zoomed.Standing.Moving.MinAngle` | 0.6 | 0.25 |
| `GS_MBTLAW` | `MinMaxDispersion.Zoomed.Standing.Moving.MinAngle` | 0.6 | 0.25 |
| `GS_RPG7v2` | `MinMaxDispersion.Zoomed.Crouching.Stationary.MinAngle` | 0.05 | 0.15 |
| `GS_AT4` | `MinMaxDispersion.Zoomed.Crouching.Stationary.MinAngle` | 0.35 | 0.15 |
| `GS_MBTLAW` | `MinMaxDispersion.Zoomed.Crouching.Stationary.MinAngle` | 0.35 | 0.15 |
| `PD_Vehicles_MBT_AmmoTypes_APFSDS` | `ojectileEntityData.Explosion.ExplosionEntityData.BlastDamage` | 0 | 100 |
| `PD_Railgun` | `ojectileEntityData.Explosion.ExplosionEntityData.BlastDamage` | 0 | 100 |
| `PD_Vehicles_IFV_SecondaryWeapon_LightRockets` | `eEntityData.Explosion.ExplosionEntityData.MinimumBlastDamage` | 20 | 10 |
| `PD_Vehicles_IFV_PrimaryWeapon_HEAB` | `eEntityData.Explosion.ExplosionEntityData.MinimumBlastDamage` | 15 | 20 |
| `PD_Vehicles_RWS_LMG` | `BulletEntityData.TweakableDamageCurve.Points[0].X` | 20 | 25 |
| `PD_Vehicles_RWS_LMG` | `BulletEntityData.TweakableArmorDamageCurve.Points[1].X` | 75 | 60 |
| `PD_Vehicles_MBT_SecondaryWeapon_CoaxLMG` | `BulletEntityData.TweakableArmorDamageCurve.Points[0].X` | 25 | 20 |
| `PD_Vehicles_RWS_LMG` | `BulletEntityData.TweakableDamageCurve.Points[1].X` | 75 | 60 |

1488 raw-offset checks matched.

## L4001 - EA's 1.3.3.0 weapon lines against the site (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4001-ea-1-3-3-0-weapon-lines-against-site.json). Dataset: `reference-data/frosty/ea-1-3-3-0-recoil-variation.json`. Numeric weapon lines of EA's [1.3.3.0 notes](https://www.ea.com/games/battlefield/battlefield-6/news/battlefield-6-game-update-1-3-3-0) and 1.3.1.0 notes not compared before (velocity, sweet spots, body parts and drag are in L3359 to L3365).

- **Recoil variation.** 39 lines, 39 equal to the site's `recoilVar` (table below). The site value is the stat-screen figure.
- **Subsonic by default.** EA: "M45A1 and Vz.61 sidearms now use Subsonic Ammo by default." Stored spotting ranges (`Class_542ac52c/Field_5ebda408`, world `Field_9918e670`, minimap `Field_31022dc5`) on the 63 site weapon files: all 54 and 150 except m45a1 27 and 64.2857; vz61 27 and 64.2857. The site uses 54 and 150 for every weapon. This is the official statement behind the per-weapon spot-base proposal in the queue.
- **Head multipliers.** EA's automatic 1.4, 1.57 and 1.8 are the site's standard, hollow point and synthetic values on the automatic weapons.
- **Costs.** L115 iron sight 15 (site 15). RPK-74M Ballistic Tip 20 (site Synthetic 20; joined by name only). DVO LPVO 25 on three weapons: the site has one cost per sight class, so nothing to compare.
- No per-weapon number: the dispersion lines and the downed-state damage reduction.

| EA name | Site id | EA old | EA new | Site `recoilVar` |
|---|---|---|---|---|
| TR-7 | `tr7` | 47.1 | 40.8 | 40.8 |
| AK4D | `ak4d` | 25.4 | 20 | 20 |
| NVO-228E | `nvo228e` | 36.8 | 28.9 | 28.9 |
| VCR-2 | `vcr2` | 64.9 | 50.3 | 50.3 |
| M433 | `m433` | 50.9 | 41.4 | 41.4 |
| M16A4 | `m16a4` | 46.4 | 37.5 | 37.5 |
| B36A4 | `b36a4` | 37.4 | 28 | 28 |
| L85A3 | `l85a3` | 29.4 | 22.8 | 22.8 |
| SOR-556 MK2 | `sor556` | 17.3 | 12.7 | 12.7 |
| KORD 6P67 | `kord6p67` | 35.3 | 28.9 | 28.9 |
| M417A2 | `m417a2` | 19.8 | 15.4 | 15.4 |
| SG 553R | `sg553r` | 43.3 | 35.8 | 35.8 |
| SOR-300SC | `sor300sc` | 19.2 | 15.8 | 15.8 |
| M277 | `m277` | 39.4 | 34.4 | 34.4 |
| M4A1 | `m4a1` | 37.9 | 30.7 | 30.7 |
| GRT-BC | `grtbc` | 31.2 | 26.1 | 26.1 |
| QBZ-192 | `qbz192` | 23.5 | 19.9 | 19.9 |
| AK-205 | `ak205` | 7.8 | 7.4 | 7.4 |
| RPKM | `rpkm` | 22.7 | 17.5 | 17.5 |
| DRS-IAR | `drsiar` | 35.2 | 29.3 | 29.3 |
| KTS100 MK8 | `kts100` | 10.9 | 9.5 | 9.5 |
| RPK-74M | `rpk74m` | 18.9 | 16.1 | 16.1 |
| M121 A2 | `m121a2` | 39.5 | 31.8 | 31.8 |
| M240L | `m240l` | 41.8 | 34.5 | 34.5 |
| M/60 | `m60` | 38.8 | 29.9 | 29.9 |
| M250 | `m250` | 39.7 | 35.9 | 35.9 |
| M123K | `m123k` | 55.9 | 47.7 | 47.7 |
| L110 | `l110` | 39.4 | 31 | 31 |
| SCW-10 | `scw10` | 35 | 33.5 | 33.5 |
| UMG-40 | `umg40` | 17.4 | 13 | 13 |
| KV9 | `kv9` | 57.6 | 50 | 50 |
| CZ3A1 | `cz3a1` | 59.1 | 50.8 | 50.8 |
| SGX | `sgx` | 39.8 | 31.7 | 31.7 |
| PW5A3 | `pw5a3` | 33.2 | 28.3 | 28.3 |
| PP-19 | `pp19` | 21.4 | 18 | 18 |
| SL9 | `sl9` | 16.2 | 13 | 13 |
| USG-90 | `usg90` | 42.8 | 35.5 | 35.5 |
| PW7A2 | `pw7a2` | 33.3 | 27.8 | 27.8 |
| VZ. 61 | `vz61` | 20.8 | 18.4 | 18.4 |

Test: unsuppressed M45A1 against unsuppressed P18, a squadmate 40 m away watching the minimap; the P18 shooter should appear and the M45A1 shooter should not.

6 raw-offset checks matched.

## L4003 - Site base values against the registry rows and the 9 October datasets (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4003-site-values-against-registry-rows.json). - Muzzle velocity: 63 of 63 site values equal the registry default (`Shot.InitialSpeed.z`), including the 13 weapons EA's 1.3.3.0 table omits.
- Magazine capacity: 63 of 63.
- Rate of fire: 55 of 63 equal `RateOfFire`. The other eight (table) are the VSSM, whose site value is `RateOfFireForSingleFire` 450 for its default mode, and seven bolt-action and pump weapons where the site stores a cycle-derived rate.
- Drag: all 64 site projectiles hold 0.0035 (55) or 0.002 (9 Match), the stored values of L3365.
- Limb multiplier: 63 of 63 equal the stored arrays of L3362. The Interdictor is 1.0 in both.
- Bolt-action curves: L115, M2010 ESR, PSR and SV-98 equal the stored curves of L3359; the Interdictor equals the stored `PD_.416Barrett` health curve; the Mini Scout adds a 0 m point with the first stored damage.
- Not re-derived: reload totals (L123, L105).

| Site id | Registry `RateOfFire` | Site `rpm` |
|---|---|---|
| `vssm` | 799.999 | 449.999 |
| `m87a1` | 1800 | 94.7365 |
| `interdictor` | 299.999 | 31.9149 |
| `l115` | 299.999 | 46.1423 |
| `m2010esr` | 299.999 | 43.9024 |
| `miniscout` | 299.999 | 47.093 |
| `psr` | 299.999 | 38.6635 |
| `sv98` | 299.999 | 38.2075 |

No site value changes. 127 raw-offset checks matched.

## L4004 - Bullet damage curves: registry, own and site (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4004-bullet-damage-curves-registry-own-site.json). Dataset: `reference-data/frosty/bullet-damage-curves-registry-own.json`. L4000 compared single numbers. The curve rows (`TweakableDamageCurve.XYValues`, `TweakableArmorDamageCurve.XYValues`) for all 88 files under `_Bullets`:

| Curve | Registry default equals own | Own curve, no registry row | No curve stored |
|---|---|---|---|
| Health | 63 | 3 | 22 |
| Armor | 63 | 3 | 22 |

- No curve differs between registry and own.
- Own curve without a registry row: `PD_9x39mm_Semi`, `PD_9x39mm_Match` (VSSM) and one single-player file.
- Site base curves against the base bullet's own health curve (float32): 59 equal, 3 equal with an added 0 m point, 1 different (the reviewed M45A1 step between 54 and 75 m, kept since 13 September).

No site value changes. 101 raw-offset checks matched.

## L4005 - Weapon and attachment figures in the other EA notes (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4005-ea-other-updates-weapon-lines-against-site.json). The saved notes for 1.1.3.0 to 1.4.3.0, apart from 1.3.1.0 and 1.3.3.0 (L4001):

| Update | EA statement | Site | Result |
|---|---|---|---|
| 1.1.3.0 | L110 and M123K 200-round magazine cost 55 to 50; ADS movement dispersion penalty removed | 200 Rnd 50 points on both; moving ADS spread modifier 0 | equal |
| 1.2.1.0 | World spotting range when firing unsuppressed 75 to 54 m; suppressed minimap range 15 to 21 m | 54 m base (L4001: 61 of 63 weapon files store 54); 21 m in the 23 September spotting review | equal |
| 1.2.1.0 | Mini Scout muzzle velocity 880 to 800 m/s | 760, the later 1.3.3.0 figure (L3360) | superseded |
| 1.3.2.0 | L115 1.50x Thermal Sight cost 15 to 25 | Thermal sight class 25 | equal |
| 1.4.3.0 | Interdictor (L740; the extraction placed these lines under a BROD3 heading): minimum damage 62 to 80, sweet spot damage 150 to 100, sweet spot range 120 to 160 m | site curve [[100, 80], [120, 100], [160, 100], [180, 80], [200, 80]]; stored own curve [[100.0, 80.0], [120.0, 100.0], [160.0, 100.0], [180.0, 80.0], [200.0, 80.0]] | equal |
| 1.1.3.0 | Mini Scout minimum time between shots up by 100 ms | site rate 47.09 per minute is derived from the stored bolt cycle; EA gives no absolute figure | not comparable |

No site value changes. 10 raw-offset checks matched.

## L4007 - Follow-ups to L4003: head index, cycle rate, reload sums and two EA lines (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4007-head-index-cycle-rate-reload-and-ea-limb-lines.json). - **Head multiplier.** Registry `DamageProtectionMultiplierIndex` equals the site's `protectionIndex` on 63 of 63 weapons, and the L3362 head table at that index equals the site's head value on 63 of 63. Index 11 (1.4): the automatic weapons and the vz. 61. Index 3 (1.75): the six sniper rifles. Indexes 1, 2 and 4: DMRs and sidearms. Index 0: shotguns.
- **Cycle rate.** The seven rates that differ from `RateOfFire` equal 60 / (60 / RateOfFire + BoltActionDelay + BoltActionTime / BoltActionSpeed):

| Site id | `RateOfFire` | Delay | Time | Speed | Cycle rate | Site `rpm` |
|---|---|---|---|---|---|---|
| `m2010esr` | 299.999 | 0 | 1.2 | 1.02857 | 43.9024 | 43.9024 |
| `sv98` | 299.999 | 0 | 1.23333 | 0.9 | 38.2075 | 38.2075 |
| `psr` | 299.999 | 0 | 1.21667 | 0.9 | 38.6635 | 38.6635 |
| `miniscout` | 299.999 | 0 | 1 | 0.931034 | 47.093 | 47.093 |
| `l115` | 299.999 | 0 | 1.13333 | 1.03 | 46.1423 | 46.1423 |
| `interdictor` | 299.999 | 0 | 1.68 | 1 | 31.9149 | 31.9149 |
| `m87a1` | 1800 | 0.100001 | 0.500001 | 1 | 94.7365 | 94.7365 |

- **Reload.** Tactical = `ReloadInfoArray[0]` ReloadDelay + PostReloadDelay + ReloadTimeBulletsLeft on 48 of 63; empty = `ReloadInfoArray[1]` ReloadTimeBulletsLeft on 45 of 58. The others (table) are the capture-based values of L123 and L105, mostly a whole number of 1/60 s frames above the stored sum:

| Site id | Site tactical | Stored | Frames over | Site empty | Stored | Frames over |
|---|---|---|---|---|---|---|
| `tr7` | 2.4 | 2.35 | 3 | 3.3670034 | 3.3 | 4.02 |
| `nvo228e` | 2.5 | 2.434 | 3.96 | 3.0000021 | 2.9 | 6.0 |
| `l85a3` | 2.767 | 2.7 | 4.02 | 2.8340023 | 2.667 | 10.02 |
| `vcr2` | 2.434 | 2.334 | 6 | 3.117003 | 3.0 | 7.02 |
| `m4a1` | 2.2 | 2.15 | 3 | 2.634 | 2.634 | 0.0 |
| `m277` | 2.384 | 2.334 | 3 | 2.5500004 | 2.5 | 3.0 |
| `ak205` | 2.484 | 2.384 | 6 | 2.9170008 | 2.8 | 7.02 |
| `sg553r` | 2.5 | 2.45 | 3 | 2.934001 | 2.867 | 4.02 |
| `pw5a3` | 2.517 | 2.517 | 0 | 3.0000021 | 2.9 | 6.0 |
| `pw7a2` | 2.184 | 2.1 | 5.04 | 3.0670028 | 2.967 | 6.0 |
| `usg90` | 3 | 2.867 | 7.98 | 3.2840025 | 3.167 | 7.02 |
| `scw10` | 2.6 | 2.55 | 3 | 3.117003 | 3.05 | 4.02 |
| `sl9` | 2.65 | 2.734 | -5.04 | 3.184 | 3.284 | -6.0 |
| `pp19` | 2.467 | 2.417 | 3 | 2.967 | 2.967 | 0.0 |
| `m60` | 7.35 | 7.284 | 3.96 | 8.150001 | 8.05 | 6.0 |
| `m240l` | 4.25 | 4.034 | 12.96 | 5.6 | 5.6 | 0.0 |

- **Interdictor limb 1.0.** EA: "Limb damage now matches chest damage". The stored array and the site hold 1.0; the sniper figure 0.67 of 1.3.3.0 does not apply.
- **Match Trigger.** EA: "The Match Trigger attachment no longer affects fully automatic fire on the BROD and EF88.". An effect on automatic fire is treated as a defect, which supports the single-fire reading of L17. Wording only; the L17 test still applies.

No site value changes. 166 raw-offset checks matched.

## L4008 - The stat screen confirms the M45A1 and vz. 61 spotting base (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4008-stat-screen-confirms-m45a1-vz61-spot-base.json). Spot-on-fire ranges in the operator's attachment-panel screenshots (world / minimap, metres):

| Weapon | Panels that are not muzzle or ammunition | No muzzle | Flash Hider | Suppressor | Subsonic ammunition |
|---|---|---|---|---|---|
| M45A1 | 27 / 64 on all 15 | 27 / 64 | 0 / 64 | 0 / 9 | not offered |
| vz. 61 | 27 / 64 on all 18 | 27 / 64 | not offered | 0 / 9 | not offered |
| P18 | 54 / 150 on all 15 | 54 / 150 | 0 / 150 | 0 / 21 | 27 / 64 |

- Stored bases (L4001): 27 and 64.285713 on the M45A1 and Skorpion files, 54 and 150 on the other 61. EA 1.3.3.0: both sidearms use subsonic ammunition by default.
- 64.29 x 0.14 = 9: the suppressor factor multiplies the base. The site already multiplies.
- Site: 54 / 150 for every weapon, so it shows 54 / 150 and 0 / 21 for these two where the game shows 27 / 64 and 0 / 9.
- Proposal: per-weapon base 27 / 64.285713 for `m45a1` and `vz61` in `sim/applyAttachments.js`. No in-game test is needed.
- The screenshot records for these weapons are still marked provisional (machine-read).

6 raw-offset checks matched.

## L4010 - Operator video against the L99 capsule prediction (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4010-l99-operator-video-chest-zone.json). M433, bot soldiers at 5 m in a custom range, single shots with damage numbers; 56 hits located by the hit counter. Body shots with a clear aim point:

| Hit | Aim point (by eye) | Damage |
|---|---|---|
| 1 | thigh | 22 |
| 2 | thigh | 22 |
| 3 | hip, belt line | 22 |
| 4 | belt line | 22 |
| 5 | lower abdomen | 22 |
| 6 | mid chest, below the hands | 26 |
| 7 | belly | 22 |
| 8 | belly | 22 |
| 9 | upper belly | 26 |
| 10 | belly, slightly lower than 9 | 22 |
| 11 | centre of chest rig | 26 |
| 12 | upper chest | 26 |
| 13 | upper chest | 26 |
| 14 | upper chest | 26 |
| 15 | upper arm | 22 |
| 16 | upper arm | 22 |
| 17 | shoulder and arm | 22 |
| 18 | upper chest, base of neck | 26 |
| 19 | upper chest | 26 |
| 20 | shoulder | 26 |
| 21 | arm | 22 |
| 22 | chest | 26 |
| 23 | chest | 26 |
| 38 | chin and collar | 26 |
| 39 | upper chest | 26 |
| 49 | shoulder beside the head | 26 |
| 50 | shoulder and arm | 22 |
| 52 | upper chest | 26 |
| 53 | upper chest | 26 |
| 55 | upper chest | 26 |

- Mid chest and upper chest: 26. Belly, arms, legs: 22. Head: 36 (26 headshots).
- The 26-to-22 change is at upper-belly height (hits 9 and 10, 6 and 7), where the site draws it. A rest-pose projection would put 22 up to 136 cm; that is not what the game shows for a soldier in the aiming stance. The site's chest zone is kept.
- Several headshots registered with the sight just beside or above the visible helmet, in line with the larger stored head capsule. Not measured.
- Limits: aim points judged by eye; bots facing the shooter in an aiming stance; no upright or back-view test.

2 raw-offset checks matched.

## L4011 - Head extent in the operator video (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4011-l99-operator-video-head-extent.json). All 67 shots (53 hits), sight position at the firing frame:

| Shots | Sight at the firing frame, relative to the visible head | Result |
|---|---|---|
| 29, 30 | above the helmet top, about a third of a helmet width | headshot 36 |
| 41, 42, 43 | above the helmet top, about a quarter to a third of a helmet width (olive helmet) | headshot 36 |
| 46, 49 | just above the helmet top | headshot 36 |
| 31, 33, 35 | at or just outside the top-left corner of the helmet | headshot 36 |
| 28, 51, 53 | on the side edge of the helmet or hood | headshot 36 |
| 65, 67 | chin, throat | headshot 36 |
| 44 | above the helmet top, about two thirds of a helmet width | miss |
| 45, 47, 48 | above the helmet top, about a third of a helmet width (white-striped helmet) | miss |
| 27, 34, 36, 50, 61 | beside the helmet or cheek, about a fifth of a helmet width outside | miss |
| 52, 54 | beside the ghillie hood at face height, at its outer edge | miss |
| 62, 64, 66 | collar and shoulder beside the neck | 26 |

- The head volume reaches above the visible helmet but not beside it, the shape of the stored head capsule (28 cm wide, 34 cm tall).
- Misses beside the cheek exclude a chest sphere centred at 152 cm; the model-axis reading (centre 138 cm) fits these and the L4010 boundary if the chest sphere takes precedence over the abdomen capsule.
- By eye, in helmet widths; frames kept in the run folder (`l99-video/frames`). No site change.

2 raw-offset checks matched.

## L4017 - Weapon attribute graphs disassembled (10 October 2026)

[Receipt](../../reference-data/provenance/frosty-2026-10-10-L4017-weapon-attribute-graphs-disassembled.json). Read from the seven compiled `WeaponAttributesConfig_*` resources with `exdis.py` (run folder, `expression-graphs`). Input names are matched by hash from each graph's source asset.

```
Control (ControlAttributeDelegate1)
  = 4 + 96 / (1.1 * (2 * RecoilAmount * f(RecoilVariation * pi / 180)) / (2 * RecoilVariation * pi / 180) + 0.75) ^ 2.25
  RateOfFire is declared as an input but has no frame slot and is not read.

Hipfire
  F     = cmpA(IncreasePerShotFraction, 1.0) ? 1.2 : 1
  angle = cmpB(MinAngleIndex, 0) ? table18[clampInt(MinAngleIndex, 0, 17)] : MinAngle
  H     = angle + StandDispersionMinAngle
  Hipfire = 10 * g( (F * 0.425) / h(1.25 * H * pi / 180) * 83.3333 / 40.9241 )

Mobility
  = float(WeaponDeployTimeIndex + 4 * AnimationZoomSettingsIndex + SprintSettingsIndex
          + 2 * WeaponZoomedMoveSpeedMultiplierIndex + 4 * MovingZoomedMinAnglesIndex)
    + float(CanFireWhileSprinting == 1 ? 4 : 0)

Headshot Multiplier = table15[DamageProtectionMultiplierIndex]
  table15 = 1, 1.34, 1.5, 1.75, 1.8, 1, 1, 1, 1, 1, 1, 1.4, 1.57, 1.8, 1.8
Collateral Multiplier = table10[DamagePenetrationMultiplierIndex]
Rate of Fire = RateOfFire + 0.002
ControlAttributeDelegate (older, one input) = 77 / (RecoilAmount + 0.67) ^ 1.75
```

- Control and Mobility equal the site formulas term for term. Control does not read RateOfFire.
- Hipfire: `1.2` inside the root is the site's `sqrt(1.2)`; it is selected by comparing `IncreasePerShotFraction` with 1.0 (direction not read). The table is used only when a test on `MinAngleIndex` passes; otherwise the raw `MinAngle` input is used.
- No graph clamps its result; the site's `min(100)` is not in the Hipfire graph.
- `f`, `h`, `g` fit sine, tangent and square root; their hashes are not independently named.

34 raw-offset checks matched.

## L4094 - Field_440ed7fa is the default-mode shot interval in frames (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4094-field-440ed7fa-shot-interval-frames.json). Read on 2.1.2.5 from all 103 owners of the FireLogic block.

- **Rule:** the value is `ceil(3600 / rate of the default fire mode)` whole 60 Hz frames, or 24 frames (0.4 s) where the default-mode enum `16e6fa59` is 1 (manual action: bolt and pump). It fits 66 of 67 site weapons; the vz. 61 stores 4 frames where the rule gives 5. The default mode matters: the M4A1 (automatic 900) stores 4, the VSSM (default single 450) stores 8.
- **By class (frames):** assault rifles 4-7, carbines 4-6, SMGs 4-6, LMGs 5-7, DMRs 8 to 14 (SVK 24), sidearms 4 to 22, shotguns 12 / 18 / 24, all six sniper rifles 24.
- **Elsewhere:** every vehicle weapon, launcher, melee block, grenade and mine stores 0. Interdictor 0.4; MRGGS and Lancet 0.067 against a rule value of 14 and 20 frames, so the field is authored, not computed.
- **Nothing reaches it:** no attachment modifier class has a slot for it, and no other sourced timing (reload, deploy, sprint recovery, ADS tiers, spread timings, bolt cycle) fits better than 54 of 67. The L4089 camera idle-switch time is this value plus one frame on 41 of 44 automatic and burst weapons and is a separate field.
- **History:** unchanged on every older weapon from 1.4.2.5 to 2.1.2.5 except the vz. 61 and CZ3A1 (0 to 0.067 at 1.4.3.0, no patch-note line).
- **Meaning:** a frame-quantised shot interval. What reads it is unknown; a minimum time between accepted trigger pulls is the candidate. Test: click the M39 EMR (14 frames) faster than 0.234 s; a cap shows as about 4.3 shots per second.

## L4096 - NSW4 and the 2.1.2.0 additions through the roster-wide checks (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4096-nsw4-roster-checks.json). The September and October roster checks predate the 2.1.2.0 weapons. Weapon raw files are byte-identical between 2.1.2.0 and 2.1.2.5.

- **Registry against own value:** NSW4 258 pairs equal, 0 differing; old roster 0 mismatches over 134 owners. Mk 1 Mod 0 has no `GRX_Weapons` rows.
- **Site against source (NSW4):** 137 values equal, one precision-only (`recoilV`), none different.
- **Roster claims on 68 weapons:** L1, L15, L21, L23, L34, L36, L48 and L120 hold. L116 wording: `WM_Killshot` is imported by seven WB files, the seven site sniper rifles. Stance-change penalties are 6 degrees / 0.9 s on 57 of 68; NSW4 and Mk 1 Mod 0 share the outlier profile of Mk 24, SOR-300SC, L110 and DB-12.
- **New bolt and pump attachments:** `FastBOLT02_W15` (replaced `FastBOLT01_W05` on six bolt rifles) binds an ADS-time step and deploy and sprint steps and no longer binds the moving-ADS dispersion step or DynamicPivot. PA-SL is optic-only (render FOV 40). Rail Cover binds deploy and sprint steps.
- **Stored but unoffered:** L115 5 Rnd Fast Mag (reload multiplier 1.13) and DB-12 Dual Shot; neither is in an equipment list. Dual Shot (`WPM_ERG_DualShot_W25`, UI card name string "Placeholder"; [L4098](../../reference-data/provenance/frosty-2026-11-29-L4098-slim-angled-handstop-dual-shot.json)): its firing block equals the DB-12's own. It adds `Class_4498ea49`, a class found in no other file, with `Field_ebd2880e` = 2 (an integer that is 0 in all 33 instances of its parent and sibling classes; not the fire-mode enum), and a magazine-package object whose content is two 0.5 multipliers (capacity and reserve count, by comparison with InfiniteMags -1.0 and the CV90's 1.25); its 30 and 6 are class defaults shared by 47 instances. Reading: two discharges per trigger pull with capacity and reserve halved; the count reading rests on name fit only.
- **Sniper grips against the site ([L4098](../../reference-data/provenance/frosty-2026-11-29-L4098-slim-angled-handstop-dual-shot.json)):** Slim Angled (15 points, `FastBOLT02_W15`), Full Angled (5 points, `FastBOLT01_W05`, still with the moving-ADS step and DynamicPivot) and Low-Profile Stubby (10 points) equal the site on seven bolt rifles: ADS, sprint, deploy, moving-ADS spread and points. The L115's stubby has no GS binding. Site `docs/ATTACHMENT_MODEL.md` lines 362-369 still describe the pre-2.1.2.0 Slim Angled package.

## L4102 - Unnamed weapon fields that vary across the roster (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4102-unnamed-varying-weapon-fields.json). Method of L4094 applied to every scalar leaf of the 68 weapons' WB, GS and default projectile files on 2.1.2.5 (run folder `2026-11-29-reopen-sweep/L4102`; 92 raw reads match).

- **Filter:** 199,087 leaves; 2,448 unnamed identities on at least three weapons; 449 vary; 358 survive in 128 families.
- **Result:** none of the 15 most promising is an exact function of a site value, and only one family changed in any build since 1.4.3.5. The site is not missing a stored number it could read directly.
- **Candidates (low confidence unless stated; names are hypotheses):**

| Field | Values | Candidate reading |
|---|---|---|
| `Field_8ff6f90f` (WB config head) | about 1.0 on most; sidearms 1.5 to 2.3, SMGs 2.2 to 2.25 | handling scale for light weapons |
| `Field_79600a6a` | 0.2 sidearm, 0.3 SMG, 0.4 rifle and carbine, 0.5 shotgun, 0.8 LMG, DMR and sniper | `Magnitude` ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)): the strength of a firing effect, not a time; which effect is not known |
| `Field_bfc7eccf` (beside the firing logic) | 0.1 to 1.0 in whole frames; snipers 0.2 to 0.25, LMGs 0.3, shotguns 1.0 | a post-action delay |
| `Field_5d05d9dc`, `Field_668292c7` | integers 7 to 20; 0 to 10 | `WeaponClass` and `AnimBaseSet` ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)): the enum labels fit the weapons |
| `Field_832e839f` (projectile) | buckshot 1 to 2, SMG 3.5 to 6, pistol 8, rifle 10, MG 15, sniper 20, .416 and .375 50, railgun 100 | projectile energy class (moderate); no consumer |
| `Field_c30df0ef` (projectile) | 5 buckshot, 35 standard, 100 .416 and .375, 3500 APFSDS | `ImpactImpulse` ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)) |
| `Field_18f6a79f`, `Field_987d381c`, `Field_38941f45` | selectors beside MinAngle and MaxAngle | track the ADS spread-increase model the site already has |

- **Single-weapon outliers:** the VSSM has seven gun-sway values zeroed that every other weapon sets (unexplained; unchanged since 1.4.3.5); the Interdictor stores -0.0254 and -0.0762 (one and three inches in metres) in two recoil-struct fields beside its known 20 / 6 pair (position offsets, below). Forty-two outliers are listed in the run folder; 21 follow from the projectile choice.
- **Timing comparison that would test the remaining ladder:** ADS-exit to first shot on an L110, M2010 ESR and AK-205.

## L4111 - Suppression penalties in the gun-sway data, recoil position offsets and projectile suppression and impulse (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4111-suppression-penalties-recoil-offsets-projectile-scalars.json). Follow-up to L4102 (run folder `2026-11-29-reopen-sweep/L4111`). Struct identities come from layout fits against the engine type dump (`Bf6-Strings.txt`); member order inside each struct is not matched, so leaf names are tentative.

- **Suppression penalties (new mechanic in the weapon data).** `Field_61fdaea7` of the gun-sway class fits `GunSwayData.SuppressionPenalties`: a threshold level, angle penalties by stance and movement state, an exponent offset and relative penalties. On 67 weapons the threshold is 0.9 and the penalties are one shared set (angle 0.5 / 1.0 in one block and 0.05 or 0.2 / 1.0 in the other, exponent offset -0.67, relative 0.1 / 0.1 / 0.2). **The VSSM stores zero penalties and a threshold of 1.0.** Reading: above suppression level 0.9 every weapon but the VSSM gets added minimum spread. No modifier class targets the struct and no registry row names it.
- **Stance-change penalties are `Field_5c6d9405`**, not `Field_61fdaea7`.
- **Suppression is separate from sway.** L4099 found suppression sway stored switched off; this is a spread penalty in the weapon's own data, read natively.
- **Interdictor recoil position offsets:** in the `RecoilData` struct (`Field_c5d1c8fe`) the Interdictor alone stores -0.0254 and -0.0762 m (one and three inches): a rearward weapon or view displacement range. The 20 / 6 pair is another member of the same struct, angle-like.
- **Projectile scalars:** `Field_832e839f` sits in a five-float struct that fits `WeaponSuppressionData`: a per-projectile suppression amount in tiers (buckshot 1 to 2, SMG 3.5 to 6, pistol 8, rifle 10, MG 15, sniper 20, .416 and .375 50), with distance-like siblings (12, and 100 / 70 / 50 / 35 / 25). `Field_c30df0ef` reads as `ImpactImpulse` (shotgun 5, standard 35, tank APFSDS 3500; repair tools 15, so it is not suppression). Moderate confidence for both.
- **Firing-profile ladder:** `Field_79600a6a` (0.2 sidearm to 0.8 LMG, DMR and sniper; the VSSM 0.7) is `Magnitude` ([L4139](FIELD_MAP.md#names-from-older-frostbite-games-l4139-23-december-2026)). It sits in an object referenced from the weapon-firing container, beside a sibling class that adds `EndPosition`, and has the same form on vehicle weapons and underbarrel packages. It is not a handling time.
- **Checks:** under suppressing fire compare the group size of an SVDM or M39 EMR with a VSSM (the VSSM should not widen); compare suppression build-up from an LMG and an SMG passing a stationary observer.

## L4116 - Suppression data in full: per-bullet amount, penalty set per weapon, model as stored (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4116-suppression-per-bullet-and-penalty-table.json). Extends L4111 (run folder `2026-11-29-reopen-sweep/L4116`; the lead re-read 400 of its projectile raw checks, all equal). Field roles are layout and value fits, not stored names.

- **Per-bullet suppression amount (`Field_832e839f`), by cartridge, all 95 projectile files:**

| Amount | Cartridges |
|---|---|
| 1 or 2 | buckshot, flechette |
| 3.5 | 4.6x30 |
| 6 | 5.7x28 |
| 8 | 9 mm, .45, .40, .32, semi-automatic shotgun slugs |
| 9 | 10 mm, 7.62x39 PDW |
| 10 | 5.56, 5.45, 7.62x39, .300 BLK, 5.8x42, 9x39, .357 (LMGs in 5.56 and 5.45 too) |
| 12 | .44 Magnum, 5.56 bolt |
| 15 | 7.62x51, 7.62x54R, 6.5, 6.8, pump shotgun slugs |
| 20 | .300 Win Mag, .338 Lapua, .338 Norma |
| 50 | .416, .375 |

- **Other projectile values:** minimum distance 12 and maximum distance 100 on nearly all (70 on .416 and .375, 25 on 4.6x30); two multipliers 0.1 and 1.0 (2.0 on .416 and .375).
- **Ammo types and attachments:** only shotgun slugs change it. Subsonic, hollow point, frangible, tungsten, polymer, ballistic tip, supersonic and Match use the default projectile's values, and no modifier class can target these fields, so no attachment changes suppression.
- **Receiving penalty by weapon:** above level 0.9, a minimum and maximum angle by stance and movement. Zoomed minimum 0.05 on 51 weapons and **0.2 on 16** (M39 EMR, SVDM, SVK-8.6, LMR27, GRT-CPS, ELR-40, Interdictor, L115, M2010 ESR, PSR, SV-98, Mini Scout, M87A1, M1014, KS-18K, DB-12); hip minimum 0.5; maximum 1.0; zoomed exponent offset -0.67; relative penalties 0.1 / 0.1 / 0.2. **VSSM: none.** Launchers store 2.0 to 3.0; the railgun, payload drone, laser designator and MQ-9 store none.
- **Model as read:** a bullet passing within 12 m gives its full amount, beyond 100 m a tenth; at level 0.9 or above the receiver's minimum spread rises and the zoomed spread distribution widens. Who writes the level, how it rises and decays, and how the resistance perks scale it are not stored in any file read.
- **Conditional ranking (amount x rate of fire, default ammo):** TR-7, M277 and Z84M 180 per second; M250 169; M417 A2 and M121 A2 164; most assault rifles 138 to 150; bolt-action rifles 9 to 30; shotguns 3 to 12 (DB-12 192 if every pellet counts). All 68 in `l4116-site-table.json`.
- **Naming limit:** the engine type list's member order is not layout order (2 of 12 known structs match) and its hashes are not the file hashes, so names cannot be assigned by order or by hashing.
- **Checks without a recording:** a stationary observer takes equal-rate fire from a 5.56 rifle, a 7.62x51 rifle and a 9 mm PDW and notes the time to the full suppression indicator (ratio 10 : 15 : 8); passes at 3 m, 30 m and 110 m for the 12 m and 100 m breakpoints; VSSM against an SVDM under fire.

## L4118 - Selector-key census: class traits, perks and states that change a weapon (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4118-selector-key-census-perks-on-weapons.json). Every selector key in the 68 weapons' WB and GS files and the shared parts they import (run folder `2026-11-29-reopen-sweep/L4118`). A key match is a stored link; run-time activation is not shown.

- **Census:** 441 keys, 10,257 occurrences. 327 are attachment packages or optic selectors; 68 are each weapon's own base ability; 8 are abilities (four class traits, four perks); 4 are state tokens (mounted up, mounted side, bipod active, and the semi-auto condition); 19 have no owner in the catalog.
- **Class traits, on and off, in site terms:**

| Trait | Weapons | Effect |
|---|---|---|
| Assault | 12 assault rifles | sprint recovery 166.7 to 133.3 ms; deploy 533.3 to 466.7 ms; holster 200.0 to 166.7 ms |
| Engineer | 11 SMGs | hip spread 1.804 to 1.352 standing, 2.255 to 1.69 moving |
| Support | 11 LMGs | ADS one tier faster (for example 433.3 to 366.7 ms on seven of them) |
| Recon | 7 bolt-action rifles | sway x2.25 to x1.0; fire rate M2010 ESR 43.90 to 48.00, SV-98 38.21 to 41.86, PSR 38.66 to 42.35, Mini Scout 47.09 to 51.43, L115 46.14 to 50.61, Interdictor 31.91 to 35.93, ELR-40 36.26 to 39.13 RPM |

- **Recon rechamber numbers (L4115 found only a flag in `WM_ReconTrait`; the override itself is in each weapon's WB, and agrees with the Recon rechamber block of the September timing receipt, for example Mini Scout 47.1 to 51.4 RPM):** each bolt-action rifle's WB holds an inline override selected only by the Recon key, raising `BoltActionSpeed`: Mini Scout 0.931 to 1.034, ELR-40 0.825 to 0.9, Interdictor 1.0 to 1.143, PSR 0.9 to 1.0, L115 1.03 to 1.15, SV-98 0.9 to 1.0, M2010 ESR 1.029 to 1.143 (ratios 1.09 to 1.14). Every other value of the block is `-1` (keep the rifle's own) except the two completion fractions, which change only on the Interdictor and L115. Re-read on 2.1.3.0, 22 December 2026: unchanged. The site's effects check reads these into `SOLDIER_EFFECTS.recon.rpmByWeapon`.
- **Training-path perks that select a weapon modifier (4 of 28):**
  - **Steady Aim** (Support, Fire Support) is the MountedPlus modifier (L108): while mounted, recoil amount exponent +3 and direction variation exponent -2, on all 68 weapons.
  - **Confirmed Kill** (Recon, Sniper): a flag on the seven bolt-action rifles; no stat.
  - **Extra Grenades** (Assault, Breacher): +1 on the M320 underbarrel packages of 29 weapons.
  - **Unrelenting Reload** (Assault, Breacher): a 1.1 reload multiplier in each of the five underbarrel `WPM_UBL_*_Reload` packages, while `WM_AssaultGadgetReload` stores 1.15, the game text's 15% (both re-read by the lead).
  - The other 24 path perks select no weapon modifier.
- **Not perks:** DLC Bolt and canted sights are attachment packages; bipod and grip-pod deployed is the `CMU_BipodActive` state token; the Match Trigger and burst tokens are fire-mode conditions.
- **No owner found:** WeaponSwap (a +1 deploy step on 65 weapons; no kit or path lists it) and `U_DualPrimary` (all 68 weapons, a 0.5 magazine-count multiplier).
- **Leftovers:** 919 weapon and attachment-key pairs where the weapon carries a key none of its own abilities unlocks, mostly sight keys on sidearms from shared templates; a carried key is not an offer.
- **Stat-screen checks:** M433 sprint recovery 167 against 133 ms and deploy 533 against 467 ms (Support against Assault); LMG ADS time as Support against another class; SMG hip spread as Engineer against another class; launcher reload with and without the Breacher path (1.1 against 15%).

## L4120 - Shotgun uniform-dispersion fields and the pellet pattern (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4120-shotgun-uniform-dispersion-pattern.json). Follow-up to L4117's names for the firing-dispersion struct (run folder `2026-11-29-reopen-sweep/L4120`; 85 raw reads match). The names are hypotheses; this adds what the pellet counts say.

- **Stored:** a boolean that is true on the four shotguns and false on the other 64 weapons, with two counts and one angle (minimum equals maximum):

| Weapon | Angle | Count A | Count B | Pellets |
|---|---|---|---|---|
| M87A1, M1014 | 1.0 | 3 | 2 | 16 |
| KS-18K (and KSG) | 0.8 | 3 | 2 | 16 |
| DB-12 | 1.2 | 1 | 2 | 16 |
| #00 Buck package | as base | 0 | 2 | 8 |
| M26 underbarrel | 0.8 | 2 | 2 | 12 |

  Slug packages set the boolean false with one pellet; flechette and #01 Buck keep the base block. All 12 instances per weapon are identical: no hip, ADS or stance difference.
- **What the counts are:** pellet count is not a function of the two counts (22 formulas fail). The one rule that holds: (A + 1) x B cells with an equal number of pellets per cell (2 or 4), which fits A as inner circles and B as subdivisions. A shuffle test passes a quarter of the time, so this is weak evidence.
- **The site:** `samplePellets` scatters each pellet at a random radius up to `shotgunDispersion`, which equals the stored angle. A ring pattern with equal pellets per ring has the same radial distribution, so expected pellets on target differ by at most 0.03 (M87A1 torso: 15.6 at 15 m, 13.5 at 20 m, 9.5 at 30 m either way). **No displayed number changes**; one-shot-kill ranges are set by the damage-curve steps. This also fits the operator's 22 October wall measurements.
- **Also on non-shotguns:** counts (1,4) with `Field_18f6a79f` = 5.0 on all sniper rifles and most LMGs, DMRs and sidearms, with the boolean false; meaning unknown.
- **Wall test that would show a stratified pattern:** M87A1 or M1014 at exactly 10 m, single shells: exactly 4 pellets within 4.4 cm of the shell centre every time (a random scatter gives 4 plus or minus 1.7) and 8 in each half. DB-12: 8 within 10.5 cm and 8 outside.

## L4125 - Carried ammunition on 2.1.2.5 and the stored resupply payloads (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4125-ammo-carried-and-resupply.json). Extends L110 and L4068 to 2.1.2.5 (run folder `2026-11-29-reopen-sweep/L4125`; 87 raw checks through the repo tool).

- **Carried rounds:** capacity x number of magazines for 318 of 319 site magazine choices (the Z84M 100 Rnd package is not in the raw tree). M4A1: 20 Rnd 21 x 10 = 210; default 31 x 7 = 217; 40 Rnd 41 x 6 = 246. The carried total differs between magazines on 60 of 68 weapons. Table in `l4125-ammo-table.json`.
- **Chambered round:** there is no flag. The +1 is inside the stored capacity: +1 on 290 choices, +0 on 28 (belt LMGs, M44, M357 Trait, ELR-40 single shot), +2 on the DB-12.
- **Stripper clip size (`Field_bd024e1d`, named by registry link):** -1 for a whole-magazine reload; 99 on the bolt-action 7 Rnd and pump packages (round by round); 5 on the M87A1 5 Fast and 4 on the M1014 4 Fast speed-loader packages; 2 on the DB-12.
- **Seconds of continuous fire from the carried total** (cyclic rate, no reloads): sniper rifles median 69 s, DMRs 28 s, LMGs 18 s, assault rifles and SMGs 17 s, carbines 16 s, shotguns 14 s, sidearms 11 s. Longest: ELR-40 92.7 s; shortest: vz. 61 4.8 s.
- **Resupply payloads, decoded:** Support supply crate amount 1.0 to primary and sidearm on a 5.0 s tick; supply pouch rows 2.0, 3.0 and 4.0 (which row a recipient gets is not shown); Restock Allies applies the crate payload every 1.0 s within 7.0 for 10 s; corpse drop 0.5. **The unit of these amounts is not stored** (magazines, a fraction of the carried total, or a multiplier on a rounds value), so rounds per resupply are not established. Battle-royale rows store plain rounds: crate 20 for rifles and 5 for bolt-action, DMR and shotgun.
- **Not found:** a cap on refilling past the carried total; any soldier ammunition effect on the vehicle supply station; numbers for Active Resupply.
- **Unnamed fields:** `Field_d3385e74` (3 on rifles and SMGs, 1 on snipers and shotguns, 4 on belt LMGs) reads as a tracer frequency, low confidence; the package multipliers `54315b82`, `d1d55a1b`, `49ac3d27`, `e767b8cb` are 1.0 on every weapon package.
- **HUD check that fixes the unit:** empty the reserve, stand on a supply crate and read the rounds added at each 5 s step: 20 (or 5 on a shotgun) means the rounds rows, 31 on the M4A1 means one magazine, a jump to full means a fraction.

## L4127 - Mode and mutator overrides: no standard mode changes a site number (29 November 2026)

[Receipt](../../reference-data/provenance/frosty-2026-11-29-L4127-mode-and-mutator-overrides.json). Answers the parked mode question (G1) from stored data (run folder `2026-11-29-reopen-sweep/L4127`; 4,926 mutator rows raw-checked by the worker).

- **Plain answer:** no standard multiplayer mode changes soldier health, body-part or headshot multipliers, regeneration, spot-on-fire ranges or movement speeds. Every per-team damage, health, regeneration and movement multiplier is stored at 1.0 with no per-mode counterpart, and no hardcore preset is stored. The site's numbers apply in every standard mode, on stored data.
- **What a mode does carry** (each mode's own registry): the down-state type (crawling in Strikepoint, the other type elsewhere), squad-wipe bleed-out (off in TDM, SDM, Domination, King of the Hill and Sabotage), auto-request revive (Strikepoint), and retreater spotting (on in Breakthrough and Rush, off in Escalation). None is a number the site shows.
- **What the mode-setting graphs can set:** death-flow rules only (skip man-down, request revive, bleed-out on squad wipe, quick respawn, customise while down) and the diving breath time. Battle royale differs in down state and a 20 s skip-mandown time; single-player has a 0.87 movement modifier.
- **Limit:** a stored default is not proof of a live server's setting; playlists and Portal can set 69 listed rows. Dark and winter mode switches are stored false.
- **Census:** 5,365 mutator rows in 63 registries, 567 read by a graph; tables by topic in `L4127-mutator-census.json`.

## L4128 - Mk 1 Mod 0 through the roster-wide checks on 2.1.3.0 (8 December 2026)

[Receipt](../../reference-data/provenance/frosty-2026-12-08-L4128-mk1mod0-roster-checks.json). Every scalar leaf of `MRGGS_WB` and `GS_MRGGS` was compared with the six other DMRs and with the Mk 24, and the standouts tabulated across all 69 site weapons.

Read from the 2.1.3.0 raw files after the update run (decodes in
`reports\weapon-analyzer-research\2026-12-08-update-2130\K-review\work`).

- **Mk 1 Mod 0 flat damage is the authored site curve.** `PD_65x48mm_Semi_Match` holds the health
  curve (`Field_2ad7e688`) 41.5 at 0, 21, 21, 75 and 75 m, and the armor curve (`Field_7e05a1ae`)
  26.05 at 0, 31, 31, 85 and 85 m. The break points are the usual ones with equal values. The
  SVDM and M39 EMR bullets have the same shape with falloff on the health curve
  (41.5 / 37.6 / 34.4) and a flat armor curve (27.5). The plain-field falloff values in the bullet
  (start 40, end 36, 26.5 to 51.5 m) are leftovers: `PD_556x45mmNATO` and `PD_65x48mm` carry the
  same four numbers. The in-game description ("excels at long range lethality") fits a curve
  with no falloff; nothing in the files marks it as a placeholder. The M250 is the one other site
  weapon with a flat health curve (26.05). Community reports of 8 December 2026 (relayed by the
  operator) say the Mk 1 Mod 0 has no damage falloff in game, like the M250; not measured by us.
- **Recovery-time exponent.** SVDM 1.1 and M39 EMR 1.0 became 0.75, the value the Mk 1 Mod 0
  ships with (decrease factor 16 on all three). SVK-8.6 stays at 1.333; LMR27, GRT-CPS and VSSM
  at 0.5555.
- **Protection index field.** `<W>_WB` `Field_58d70acb.Field_9ba8b76b` equals the site's
  `protectionIndex` on all 69 weapons (Mk 1 Mod 0: 3). The bullet material is the top 12 bits of
  `Field_c7584f55.Field_48288193` (69 of 69).
- **Built on the Mk 24.** Three things point to it:
  - **File comparison.** `MRGGS_WB` differs from `MRGGA_WB` on 56 of 1,414 scalar leaves (rates, reload times, velocity, protection index, the zeroing distance, one repeated flag). The comparison was run against the Mk 24 and the six other DMRs only, not the whole roster.
  - **Assault-rifle values it shares with the Mk 24 and no other DMR.** Dispersion block `Field_f40a1d28` 0 / 0 / 0, as on 37 weapons; the other DMRs store 5.0 / 4 / 1 (DecreasePerSecond and the two uniform-dispersion counts, L4117 names). `MaxAmmoCountInWeapon` 61, the 60-round rifles' value, with magazines of 10, 15 and 20. A single-distance zeroing block where the other DMRs store a bracket.
  - **Names.** The asset names are `MRGGA` (Mk 24) and `MRGGS` (Mk 1 Mod 0), and the in-game description calls it the "Sniper companion to the Mk 24".
- **Zeroing: a single 75 m distance, matching neither its class nor the Mk 24.**
  - **Stored.** `Field_410f6aa8` [75], minimum and maximum -1, RangeFindingInAdsOnly false, delay 0.01.
  - **Mk 24.** The same single-distance shape with [100], the assault-rifle value. So the shape is shared with the Mk 24, and the 75 is one of the 56 changed leaves, not something kept from it.
  - **Other DMRs.** The six other DMRs and the seven bolt-action rifles store the bracket: [100, 200, 300, 400, 500], minimum 100, maximum 1000, RangeFindingInAdsOnly true, delay 0.4.
  - **Roster rule.** On the other 68 weapons the list follows the class without exception: [75] on the 10 carbines, [100] on the 12 assault rifles and 11 LMGs, [60] on the 11 SMGs, 7 sidearms and 4 shotguns, the bracket on 6 DMRs and 7 sniper rifles. The Mk 1 Mod 0 is the only weapon whose list is another class's.
  - **Where the value lives.** The 13 bracket weapons link named `Shot.Zeroing` records; the Mk 1 Mod 0's block, like the other single-distance blocks, has no such link, so the 75 is written in its own weapon file.
  - **In game.** Zeroing is stuck at 75 m (operator's clan report, 8 December 2026). The site locks it to 75 m (`fixedZero`); site bug list entry #34.
  - **Suspected cause.** Two parts, with different confidence.
    - **No bracket: probably a leftover of the Mk 24 conversion.** All five zeroing fields are in the single-distance shape, and the same file keeps two other assault-rifle leftovers that do not suit a 10-round DMR (the dispersion block and the 61-round cap). The DMR zeroing setup looks like a step that was not done.
    - **The 75: unexplained.** It is not the Mk 24's 100, so something set it. Either the designers chose a fixed carbine-length zero for this gun, or the block was filled from a carbine's values. The files do not say which; no earlier build of this weapon exists to compare.
- **Suppression-receive value 0.05**, the value of 52 weapons; five other DMRs, the sniper rifles and the shotguns store 0.2 (VSSM 0; names by layout, L4116).
- **Shot-interval field.** `Field_440ed7fa` is 0.067 s (four 1/60 s frames) against 60 / 257.142 = 0.233 s; on the other semi-automatic and automatic weapons it equals 60 / rate (RPK-74M 0.1 against 0.088; manual actions 0.4). The Mk 24 stores 0.1. The field has no known consumer (L4094), so this is an outlier, not a fire-rate claim.
- **Other roster values.** Sway archetype 3 (as M39 EMR, SVDM, Mk 24). No class-trait package. Magazine count field `Field_4614adfe` 13 for the 10-round, 11 for the 15-round, 8 for the 20-round (M39 EMR base 7). Hip recoil amount exponent -2 where the other DMRs store -3 (on the site).
- **Stored but not offered:** Hollow Point and Match ammunition branches (`U_PRG_MRGGS_AMO_HollowPoint`, `U_PRG_MRGGS_AMO_Match`) have no record in `Equipment_MRGGS`.
