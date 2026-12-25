# Soldier and perk mechanics overview

A plain-English reader aid for the soldier, the four classes and their perks. It says what the game's own files
store, which of the game's descriptions they agree with, and what could not be found. It is a summary, not a
record. Written 29 November 2026 against game version 2.1.2.5.


> **Update, later on 29 November 2026:** two items below marked open are now settled by a follow-up read. **Quick Plating:** the plating numbers are 1.76 with the perk and 2.34 without, about 25% faster, matching the game text; the 1.5 seen earlier is only a limit on another value. **Overheat Control:** the perk's own graph applies 0.9 to vehicle weapons (the text's 10%) and 0.5 to stationary weapons. The four disagreements in section C1 were re-read and all stand. Forty perks have no ability file in this build, so nothing can be read for them. Ping durations were also found: an enemy ping lasts 15 s, about 9.9 s on a target with the Stealth perk.

## Part A. How far to trust it

The main point: almost everything here is read from files, not seen in a match.

- **"Stored logic".** The game keeps rules in compiled logic graphs and in tables of named settings. Reading them
  tells us what the files say should happen. It does not show what happens in a match. Some rules are not in any
  file at all because they run in native code (see Part E).
- **Two things confirmed in game by the owner (29 November 2026).**
  - A revive by a Support restores 100 health. A revive by any other class restores 50.
  - When the attacker has Confirmed Kill, the victim cannot be revived. That settles that the perk belongs to the
    attacker, not the victim.
- **Everything else is stored logic only.** None of it is checked in game.
- **How sure a number is.** A number is "named" when a settings row name tells us what it is. It is "assumed" when
  we guessed from the game text or the layout. "Name match only" means a row exists with a fitting name but no file
  or graph reads it, so its role is a guess. The cards say which applies where the records say so.
- **Units.** The files rarely state a unit. A bare number has no confirmed unit. Where a unit is written, the
  record gave it.
- **Not covered.** Battle royale, contracts, XP and single-player logic were mostly not read. Where a number comes
  only from those, the card says so.

Records: L4091, L4108, L4119.

## Part B. The four classes

The main point: the class files hold no health, regeneration, movement, spotting or damage numbers. A class is
defined by five things: a spotting ability, a revive type, the class ability, one class-specific ability and a
weapon trait. The numbers sit in the trait's effect on the weapon files and in the perks.

Every class gets, in this order: Spotting; a revive ability; the class ability; one class-specific ability; the
class weapon trait. Each class also has three loadout presets, each with seven equipment slots, and two training
paths stored as ordered perk lists. No unlock levels are stored. The primary slot lists every weapon category for
every class.

The link from class to trait to weapon is stored end to end for Assault, Support and Engineer. For Recon, the
weapon-side rechamber numbers were found separately. That the trait switches on at run time is still inferred. The
weapon limit is stored as membership: the trait key sits in the files of the signature weapons only.

| Class | Revive | Class-specific ability (game name) | Weapon trait (game text) | Without the trait, with it |
|---|---|---|---|---|
| Assault | squad revive | Mission Focused: a stored 3.5, unit unknown | Faster draw times and fire sooner when exiting a sprint with Assault Rifles | sprint recovery 166.7 to 133.3 ms; deploy 533.3 to 466.7 ms; holster 200.0 to 166.7 ms |
| Engineer | squad revive | Mechanized Infantry: tested in the vehicle seat-lock graph (seat lock 5 against 0) | Improved hip-fire control when using SMGs | hip spread 1.804 to 1.352 standing, 2.255 to 1.69 moving |
| Support | team revive | Field Sustainment (the Health Pack Interact ability): leads to the Medical Triage graph | Faster transition to ADS and no sprint speed penalty when carrying LMGs | ADS one tier faster (for example 433.3 to 366.7 ms on seven of them); the LMG x0.95 sprint penalty is skipped |
| Recon | squad revive | Aim-Spot (the Recon Sniper base): tested in the aim-spotting gate, imports the breath-hold effect | Reduced weapon sway, faster rechambering, and improved breath control with Sniper Rifles | sway x2.25 to x1.0 (the penalty is cancelled, x0.4444); rechamber speed up by the per-weapon numbers below |

- **Trait weapons.** Assault: 12 assault rifles in the weapon census, 13 assault-rifle files in the kit check (the
  two counts are not reconciled). Engineer: 11 SMGs. Support: 11 LMGs. Recon: 7 bolt-action rifles.
- **Recon rechamber speed (without, with).** Mini Scout 0.931 to 1.034; ELR-40 0.825 to 0.9; Interdictor 1.0 to
  1.143; PSR 0.9 to 1.0; L115 1.03 to 1.15; SV-98 0.9 to 1.0; M2010 ESR 1.029 to 1.143. Ratios run 1.09 to 1.14.
  The Mini Scout figures agree with an earlier timing receipt (47.1 to 51.4 RPM).
- **Breath control.** The Recon kit links to a breath-hold effect that holds only a token and flags, no number.
- **Mechanized Infantry text.** Take less explosives damage near friendly vehicles and stop hostiles occupying them
  when the crew leaves. No explosives-damage number is recorded for it.
- **No UI join.** The only link between the class menu text and the gameplay files is that the menu name equals the
  file name.

Records: L4115, L4118.

## Part C. Perks and traits, one card each

The main point: of 102 perk entries, 14 match their game text, 33 say less than the files hold, 4 disagree, and
49 have no stored effect that could be read. Two entries have no game text at all. About 36 of the 49 were searched
only by an automatic search, and several of their ability files are missing from the game catalog.

How to read a card: **Game says** is the in-game text. **Files store** is what the data holds. **Verdict** is one
of: matches, says less than the files, disagrees, nothing found, no game text.

Training path names are the in-game names in list order: Assault has Frontliner and Breacher, Engineer has
Anti-Armor and Combat Engineer, Recon has Sniper and Spec Ops, Support has Combat Medic and Fire Support. The files
store the paths as path 1 and path 2 and no join to the names, so the pairing is by list order (the weapon census
uses the same pairing).

### C1. Where the game text and the files disagree

1. **Quick Recovery.** Text: regeneration starts 50% faster and heals 50% more. Files: the wait falls from 5 to 2.5
   (half) and the rate rises from 10 to 30 per second (three times, or four times if it adds to the base). Neither
   figure is 50%.
2. **Restock Allies.** Text: revives take 1.7 s. Files: 2.2 minus 0.7 gives 1.5 s.
3. **Adrenaline Rush.** Text: 2 s of adrenaline effects. Files: the stored spawn-adrenaline duration is 5.0.
4. **Defense-Focused.** Text: tracking extended by 5 s. Files: 3.0 s. The two extra intercepts match.

Smaller mismatches:

- **Confirmed Kill** is narrower than its text. The text says sniper rifles. The files act on bolt-action rifles
  only, with a head-zone flag. This one is confirmed in game for the effect itself.
- **Unrelenting Reload.** The text says 15% faster. The shotgun and launcher package stores 1.15, which matches.
  Each of the five underbarrel launcher packages stores 1.1, so the underbarrel launchers get less than the text
  says. This is open between two readings of different files.
- **Quick Plating.** One reading found 1.76 against 2.34 in the armor graph (ratio 0.752, about 25% faster, as the
  text says, battle royale only). The perk-by-perk pass found no number. Different files were read; not reconciled.
- **Overheat Control.** The gadget half (heat x0.5) is stored. The vehicle half (x0.9) is marked assumed.
- **Gas mask Fumigator** is a gadget item, not a perk. Its +20% is only in the battle royale branch (see the gadget
  additions).

### C2. Class base traits

Covered in Part B: Mission Focused, Mechanized Infantry, Field Sustainment, Aim-Spot and the four weapon traits.

- **Mission Focused.** Game says: nearby squadmates make faster objective progress, and in redeploy modes a quicker
  in-combat cooldown. Files store: the same regeneration payload as Low Profile (delay 3.5 against a baseline 5).
  No objective-speed number found. Verdict: says less than the files. The 3.5 is read as a delay by one lead and
  called "unit unknown" by another.
- **Field Sustainment.** Game says: distribute health packs to teammates who interact with you. Files store: it
  imports the Medical Triage feature and graph, no own number. Verdict: nothing found. The Medical Triage cone is
  15 degrees, out to 50 m.

### C3. Assault, path 1 (Frontliner)

- **Adrenaline Rush.** Game says: squadmates deploying on you gain the Adrenaline Injector effects for 2 s; also on
  your Deploy Beacon. Files store: suppression cleared (-100), explosive damage x0.8, duration 5. Verdict:
  disagrees (see C1).
- **Soft Landing.** Game says: reduced impact from falling or jumping from heights. Files store: fall quantity
  x0.85 and the landing slowdown removed. Verdict: says less than the files. That the scaled quantity is damage is
  inferred from setting names.
- **Quick Recovery.** See C1. Files store rate 30, delay 2.5, amount 0. Verdict: disagrees.
- **Rally Squad (capstone, shared with path 2).** Game says: you and nearby squad members gain a temporary
  adrenaline effect, extended by kills. Files store: the adrenaline package for 8 s (suppression cleared, flak
  0.8, debuffs removed) and a 10.0 constant read as a 10 m squad radius. The pairing of this ability to the menu
  name is a candidate only. Verdict: says less than the files.

### C4. Assault, path 2 (Breacher)

- **Extra Grenades.** Game says: carry one more grenade. Files store: an extra count of 1. Verdict: matches (the
  role of the field is assumed).
- **Agile Shooter.** Game says: reduced movement speed penalty when firing while moving. Files store: the x0.8
  firing movement factor is removed when held (3.5 against 2.8 m/s). Verdict: says less than the files. It
  removes the penalty, it does not reduce it.
- **Unrelenting Reload.** Game says: 15% faster reload for the Incendiary-Round Shotgun and the Grenade and
  Breaching Projectile Launchers. Files store: 1.15 on the gadget reload package, 1.1 on each underbarrel package.
  Verdict: matches on 1.15, with the underbarrel gap in C1.
- **Rally Squad.** See C3.

### C5. Engineer, path 1 (Anti-Armor)

- **Extra Rockets.** Game says: two more rockets. Files store: an extra count of 2 (role assumed). Verdict:
  matches.
- **Launcher Proficiency.** Game says: 15% faster launcher reload. Files store: 1.15. Verdict: matches.
- **Devastating Impact.** Game says: damaging enemy vehicles cuts their repair effectiveness by 25% for 10 s. Files
  store: a 10 s application. The 25% is not found. The repair-tool rows 30 and 45 under Anti-Repair belong to the
  repair tool. Verdict: says less than the files in one direction: the 10 s is stored, the 25% is not.
- **Thermal Overdrive.** Game says: Repair Tool fixes with +50% efficiency for 10 s. Files store: repair 40 against
  60 per second (x1.5), and 30 against 45 under Anti-Repair; the graph applies it for 10 s. Verdict: matches.

### C6. Engineer, path 2 (Combat Engineer)

- **Gadget Fortification.** Game says: repairing a friendly gadget permanently raises its maximum health. Files
  store: 20 (role assumed, field known only by hash). Verdict: says less than the files.
- **Overheat Control.** Game says: heat buildup 50% slower on gadgets and 10% slower on vehicle weapons. Files
  store: 0.5 for gadgets and 0.9 for vehicles (both marked assumed). Verdict: matches.
- **Mine Detection.** Game says: spot mines within 30 m, in a vehicle or on foot. Files store: a graph that ticks
  every 2 s and sweeps a radius of 30. Whether it works in a vehicle was not checked in the graph. Verdict: matches.
- **Thermal Overdrive.** See C5.

### C7. Recon, path 1 (Sniper)

- **Enhanced Perception.** Game says: Auto-Spotting with 33% more distance, 10% wider angle, quicker and lasting
  3 s longer. Files store: range x1.33, angle x1.1, spot time 0.25 s against 0.5 s, duration +3 s. Verdict:
  matches. "Quicker" is exactly half.
- **Target Acquired.** Game says: damaging enemies spots them in the world and on the minimap. Files store:
  8 s. Verdict: says less than the files.
- **Confirmed Kill.** Game says: enemy soldiers you kill with sniper rifle headshots cannot be revived. Files
  store: for a Recon with a bolt-action rifle and the perk, a headshot-flagged kill sets "killed" and "skip
  downed" on the victim, so there is no downed state. A suppression row of 0.25 sits beside it by name only.
  Verdict: says less than the files, and narrower than the text. Confirmed in game for the effect.
- **UAV Overwatch (capstone, shared with path 2).** Game says: call in a UAV that shadows you in a 100 m radius and
  spots enemies for 60 s. Files store: nothing found. The ability file is not in the catalog. Verdict: nothing
  found.

### C8. Recon, path 2 (Spec Ops)

- **Silent Movement.** Game text: none found under this name. Files store: a selector only. The damage-received
  graph applies a "silence" effect with parameter 5 (the effect file is not in the collection). Verdict: no game
  text.
- **Gadget Awareness.** Game says: spot nearby enemy gadgets, inactive while sprinting. Files store: a graph that
  ticks every 5 s while not sprinting, sweeps a 15 m sphere and spots enemy gadgets for 5 s (unit of the radius
  assumed). Verdict: says less than the files.
- **Low Profile.** Game says: going prone clears your in-combat state 1.5 s faster and cuts spotted duration 33%.
  Files store: only while prone, spot delay 1.2, spot duration factor 0.667, and a regeneration effect with delay
  3.5 (5 minus 3.5 is exactly 1.5). The spot delay of 1.2 is not in the text. Verdict: matches.
- **UAV Overwatch.** See C7.

### C9. Support, path 1 (Combat Medic)

- **Urgent Aid.** Game says: drag downed soldiers 20% faster and revive them 2.5 s quicker. Files store: revive
  2.2 against 4.72 (the 2.5 is the gap, 2.52), drag x1.2. A stored 0.5 reduction is read by no graph. Verdict:
  matches.
- **Revive Recovery (unnamed ability on this slot).** Game text: not matched by name. The nearest text says
  reviving triggers passive regeneration and incoming damage halts it for 1 s. Files store: post-revive
  regeneration delay 0 and duration 0, so no window by default. Verdict: nothing found.
- **Defense-Focused.** Game says: defensive gadgets +25% resupply rate; GPDIS and MP-APS intercept two more
  projectiles and tracking is extended by 5 s; Deployable Cover takes 10% less damage. Files store: +2 intercepts,
  3.0 s extension, a shield factor of 1.111 (about 10% less damage), and a 0.75 resupply value of assumed role.
  Verdict: disagrees on the time (see C1).
- **Restock Allies (capstone, shared with path 2).** Game says: resupply and heal nearby friends for 10 s, and
  revives take 1.7 s. Files store: 10 s duration (assumed), medic crate heal 20 (assumed), revive reduction 0.7 so
  2.2 minus 0.7 gives 1.5. Verdict: disagrees on the revive time.

### C10. Support, path 2 (Fire Support)

- **Logistics Expert.** Game says: faster ammo resupply with the Supply Bag. Files store: two values of 1.5 (role
  assumed) and a mortar reload row of 0.835. Verdict: says less than the files.
- **Explosives Resistant.** Game says: 25% less incoming explosive splash damage while prone or shooting from
  mounted positions. Files store: every 1.0 s while prone, mounted or on a bipod, an x0.75 effect for 1.1 s;
  crouching does not qualify. The stored effect is an explosive flag, not a splash flag. Verdict: matches.
- **Steady Aim.** Game says: improved weapons control when shooting from mounted positions. Files store: while
  mounted, recoil amount exponent +3 and direction variation exponent -2, on all 68 weapons. Verdict: says less
  than the files.
- **Restock Allies.** See C9.

### C11. Perks outside the class paths (not on any listed training path)

These have no stored position in a class path. The in-game name is given where one was matched.

**Damage resistance**
- **Flak.** Game says: explosive damage resistance up 33%. Files store: x0.67. Matches.
- **Infantry Support.** Game says: improved survivability near friendly vehicles. Files store: radius 10 and
  suppression resistance 0.75 by name only; nothing reads them. Says less than the files.
- **Heavy Flak.** Game says: extreme explosive resistance on a key press. Files store: no ability file. The nearest
  numbers are Giga Shield x0.5 and the adrenaline x0.8, by name only. Nothing found.

**Healing and regeneration**
- **Combat High.** Game says: heal from eliminations with small arms or melee. Files store: each elimination within
  5 s of the last raises a stack (0 to 5); the six heal entries run 5, 6, 7, 8, 9, 10. Says less than the files.
- **Hemostatic Smoke.** Game says: smoke launcher speeds revival to 2.2 s for all classes, 12.5 health per second
  after 2.5 s, and slows downed bleed-out. Files store: rate 12.5, delay 2.5, revive 2.2, and a bleed-out factor
  of 4 that the text never states. Matches.
- **Resilient.** Game text: none found. Files store: regeneration 30 per second after 2.5 s (the same payload as
  Quick Recovery), re-applied once a second, and the downed bleed-out shortened by x0.5. No game text.

**Spotting**
- **Revealing Shot.** Game says: damaging enemies marks them for the whole team. Files store: 15 s, by name only.
  Says less than the files.
- **Target Tagging.** Game says: enemies you damage are briefly revealed. Files store: 2.0 s, by name only. Says
  less than the files.
- **Tracking Pulse.** Game says: downing an enemy spots others within 25 m for 5 s. Files store: 25 and 5, with the
  minimap marker on and the world marker off (the text does not say so). Matches.
- **Bloodhound.** Game says: nearby injured enemies are spotted for you. Files store: radius 15, health threshold
  0.75 (assumed), duration 1; by name only. Says less than the files.
- **Ruthless.** Game says: downing enemies briefly improves sprinting and reveals survivors. Files store: radius 15,
  duration 8; no sprint number found. Says less than the files.
- **Stealth.** Game says: resistance to enemy spotting. Files store: spotted duration x0.66. The id is unidentified;
  the reading is inferred. Says less than the files.
- **Stealth Tactics and Concealed Rescue** (share one internal name). Game says: reduced sound when crouched or
  prone; deploy smoke by pinging downed allies, and improved sprinting. Files store, by name only: cooldown 40
  (30 in the capstone), a sprint duration of 8, and some slowdown and speedup values. Says less than the files.
- **Mark Target.** Game says: vehicles you damage or spot are easier to lock on to. Files store: an effect with
  1.34 of unknown role, and a 15 s mark. Says less than the files.
- **Intel Gadget Upgrade.** Game says: Intel gadgets recharge faster and spot more. Files store: radius x1.5 for
  sensors and proximity grenades, and 0.75 of assumed role. Says less than the files.
- **Gadget Awareness (Pathfinder text), Bombardier, Covert Operator.** The first shares the Recon card above.
  Bombardier (drone payloads) and Covert Operator (spotting resistance while using the drone): nothing found.

**Movement**
- **Evasion Training.** Game says: improved sprint speed under heavy enemy fire. Files store: x1.1 above suppression
  0.75, by name only. Says less than the files.
- **Improvisor.** Game says: enhanced sprinting and sabotage distance near enemy vehicles. Files store: x1.1 and a
  radius of 25, by name only. Says less than the files.
- **Swift Triage.** Game text: none. Files store: a 1.0 s sprint boost after a revive when suppression reaches
  0.75, with an empty effect file. No game text.

**Weapons**
- **Know the Weakness.** Game says: a key press temporarily raises rocket damage. Files store: 1.2 (assumed
  damage multiplier); no duration found. Says less than the files.
- **Indirect Fire.** Game says: mortars fire faster, Airburst Launchers carry more ammo. Files store: 0.75 on mortar
  reload; the ammo bonus is not found. Says less than the files.
- **Weapon Swap.** Game says: primary and secondary swap faster. Files store: only the key; the speed-up is a deploy
  step on 65 weapons, and no kit or path lists the perk. Nothing found.
- **Extra Adrenaline.** Game says: an extra Adrenaline Injector charge. Files store: a magazine count of 6 with the
  base unknown. Says less than the files.

**Revive**
- **Swift Recovery.** Game says: revives restore full health. Files store: a revive-health rank of 0 against 6, so
  100 against 50. Which perk carries the upgrade test is inference only (id unresolved). Says less than the files.
  Compare the confirmed class rule in Part D.

**Suppression**
- **Hardened.** Game says: reduced suppression taken. Files store: 0.75, plus 0.75 and 0.25 on neighbouring rows;
  nothing reads any of them, so the role is assumed. Says less than the files.
- **Hardened (the gas and visual version).** Game says: resistance to visual impairment effects. Files store: a
  selector only. Nothing found.

**Gadgets**
- **Stockpile.** Game says: class gadget resupply rate rises 10% per improvement and resets on death. Files store:
  a stack of 0 to 4 and five time multipliers 0.9, 0.8, 0.7, 0.6, 0.5 (assumed roles). Says less than the files.
- **Quick Plating.** Game says: armor replating 25% faster. Files store: see C1. Nothing found in the perk pass.
- **Mortar Support.** Game says: designate a location for a mortar strike. Files store: fire delay 3, 2 volleys of
  2 shells, dispersion radius 8, ranging delay 1.5. Says less than the files.
- **Cluster Munitions, Loitering Munition.** Nothing found (a feature only, and a selector only).
- **Pilferer.** Game says: victims of melee kills drop helpful items. Files store: a drop table keyed on class and
  stance, no number. Says less than the files.

**Vehicles**
- **Vehicle Regeneration.** Game says: occupying a vehicle starts regenerating it above critical damage. Files
  store: a graph that ticks every 2 s, no health number. Nothing found.
- **Mobility-Kill Warhead.** Game says: Aim-Guided Launcher hits immobilize vehicles for 5 s. Files store: a
  selector only. Nothing found.

**Nothing found (no ability file in the 2.1.2.5 catalog, searched automatically only).** Active Resupply,
Self-Revive, Ammo Interact Plus, the +1 Gadget Ammo family (M320 HE, Javelin, Drone, M320 Smoke), Grenadier (two
versions), Combat Stimulant, Revive Recovery as Crate Heal Plus, Enhanced Mortars, Cloud Cover, Prototype
Explosives, Expert Saboteur, Sapper, Masterkey, Heated, Enhanced Targeting, Fire Support (two entries), Awareness,
Intel Report, Momentum, Rocket Scavenger, Painter, Breacher, Supply Line, Equipment Recharge, Explosive Drone, Insight
(a battle royale perk) and Cluster Munitions. A further 25 of the 75 perk folders hold no ability asset at all
(Giga Shield, Supercharge, Intel Upgrade, Mark Target and others).

**Named from what they gate (no hash proof).** Intel Gadget Upgrade (radius x1.5), Giga Shield, Supercharge (5 s
after a defibrillator revive), Mark Target (15 s), Improved Jammer (radius x2.0), Improvisor, Triage and Swift
Recovery (revive health rank 0). Nine ids tested in graphs match no ability or file in any 2.1.2.5 raw file. 18 ids
stay unresolved.

**Perk checks in graphs.** 159 test sites in 51 graph bodies, 68 distinct ids; 50 resolve to an ability, 18 do
not. 91 of 102 perk texts have no graph test; 13 of those have their own ability graph.

Records: L4091, L4108, L4113, L4115, L4118, L4119.

## Part D. Soldier rules

### D1. Spotting

The main point: aim spotting needs time, and its range grows with zoom.

- **Aim spotting (Recon's Aim-Spot).** The spotting cone is 7.5 times a zoom factor, where the factor is the zoom
  field of view divided by 55 (the cone also grows x1.1 with Enhanced Perception). Zoomed range is 100 m only at
  field of view 55 and grows with magnification (200 m at 27.5). Hipfire spotting range is 10, but the switch for
  it is stored false. Time to spot is 0.5 s (0.25 s with the perk). The mark lasts 5 s (+3 with the perk).
- **Suppression pulls the range in.** Being suppressed pulls the spotter's range toward 75 m.
- **Crouch and prone.** Target factors of x2 for crouching and x4 for prone sit beside the time constant. How they
  combine is assumed.
- **Spot on firing.** Firing spots for 0.4 s. The weapon's range is combined with a tag that only the "unspottable"
  effects carry (gas, hallucination, underwater). Low Profile and suppressor factors are not applied here.
- **Spot on suppression.** Above suppression level 0.5, the suppressor is spotted for 5 s and gets a secretly-guided
  lock effect (parameter 5), unless a switch (stored false) turns it off.
- **Other spotting values.** The "need healing" request fires below 0.4 health; reviver spotting reaches 200 m;
  pinging from vehicles is stored off. The flashlight spotting effect has no graph consumer.
- **Thermal signature.** Speed from 0 to 6 maps onto a minimum by stance (0.5 standing, 0.25 crouched, 0.1 prone)
  and a maximum of 1 on land, 0.6 in water, 0.4 underwater, 0.1 downed; smoothed at 0.25.

Records: L4095, L4121.

### D2. Suppression

The main point: the bullet's suppression amount depends on the cartridge. What suppression does to you is mostly
native code, and one weapon, the VSSM, takes no penalty.

**What one bullet deals (amount, by cartridge).** Read from all 95 projectile files. A label for the field is a
fit to layout and value, not a stored name.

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

- **Distance.** The projectile files hold a minimum distance of 12 and a maximum of 100 on nearly all (70 on .416
  and .375, 25 on 4.6x30), and two multipliers 0.1 and 1.0 (2.0 on .416 and .375). Read as: a bullet passing
  within 12 m gives its full amount, beyond 100 m a tenth.
- **Ammo types and attachments.** Only shotgun slugs change the amount. Subsonic, hollow point, frangible,
  tungsten, polymer, ballistic tip, supersonic and Match ammo use the default projectile's values. No attachment
  modifier can target these fields, so no attachment changes suppression.
- **Conditional ranking (amount times rate of fire, default ammo; per second).** TR-7, M277 and Z84M 180; M250
  169; M417 A2 and M121 A2 164; most assault rifles 138 to 150; bolt-action rifles 9 to 30; shotguns 3 to 12 (DB-12
  192 if every pellet counts). This holds only if the field is read as a suppression amount.

**What being suppressed does to you.**
- **Weapon spread penalty.** At level 0.9 or above, the receiver's minimum spread rises and the zoomed spread
  widens. The stored set: zoomed minimum angle 0.05 on 51 weapons and 0.2 on 16; hip minimum 0.5; maximum 1.0;
  zoomed exponent offset -0.67; relative penalties 0.1, 0.1 and 0.2.
- **The 16 weapons with 0.2.** M39 EMR, SVDM, SVK-8.6, LMR27, GRT-CPS, ELR-40, Interdictor, L115, M2010 ESR, PSR,
  SV-98, Mini Scout, M87A1, M1014, KS-18K and DB-12.
- **VSSM exception.** The VSSM stores zero penalties and a threshold of 1.0. Launchers store 2.0 to 3.0. The
  railgun, payload drone, laser designator and MQ-9 store none. Seven gun-sway values are zeroed on the VSSM that
  every other weapon sets (unchanged since 1.4.3.5).
- **Suppression sway is off.** The graph switch is stored so that suppression sway is off, which fits the site
  showing sway only as attachment chips. The spread penalty above is a separate mechanic in the weapon's own data.
- **Spotting.** Suppression pulls your aim-spot range toward 75 m and, above 0.5, spots the suppressor (D1).
- **Swift Triage.** A 1.0 s sprint boost when suppression reaches 0.75.
- **Cleansing.** The Adrenaline Shot and Giga Shield effects clear suppression (entry -100).
- **Presentation.** The screen graph for suppression holds one 0.05 threshold.
- **Perks.** Hardened (0.75, 0.75, 0.25), Infantry Support 0.75 and Confirmed Kill 0.25 sit in rows that no graph or
  data file reads, so their role is assumed.

**What is not known.** Who writes the suppression level, how fast it rises and decays, and how the resistance perks
scale it are not stored in any file read. Eight settings have no graph consumer (for example 0.75 and 0.25
resistance rows). Field names for the penalty set are tentative: the engine type list's member order is not layout
order, and its hashes are not the file hashes.

Records: L4099, L4111, L4116.

### D3. Healing and regeneration

The main point: the rates are stored, but when regeneration starts and how it is switched is not in any graph.

- **Baseline.** The soldier rows hold regeneration rate 10, delay 5, amount 0.
- **Regeneration timing is not in any graph.** No graph imports the delay, rate or amount rows. Graphs only apply
  or remove regeneration effects.
- **Quick Recovery and Resilient.** 30 per second after 2.5 s (the same payload).
- **Low Profile and Mission Focused.** Delay 3.5 against a baseline of 5.
- **Hemostatic Smoke.** 12.5 per second after 2.5 s.
- **Combat High.** 5 to 10 by stack, within a 5 s window.
- **Medic effects.** The medic crate heal and the Medical Triage heal both store 20 per second (roles assumed).
- **After a revive.** Post-revive regeneration delay and duration are both stored 0.
- **Damage resistance.** Flak x0.67 explosive damage; Explosives Resistant x0.75; adrenaline flak x0.8.
- **Cold.** The freeze mechanic needs a winter-mode map flag, and whether any multiplayer map turns it on is not
  established. Cold rises per second by 2.5 standing still, 1.7 moving, 1.2 sprinting and 12 in water, out of 100;
  regeneration is blocked from 2.5; damage is 5 every 4 s at full cold with health of 35 or more.
- **Breath and drowning.** Underwater breath time is 12.0 s. Drowning progress falls by elapsed time divided by the
  diving breath time; the breath reset time is 1.0 s. Scoped breath hold (duration, cooldown, sway factor) and
  flinch are in no graph.

Records: L4095, L4099, L4103, L4119.

### D4. Revive and bleed-out

The main point: revive time depends on the perk, revive health depends on the class, and the bleed-out table that
older notes quoted is switched off in the stored defaults.

- **Revive health (confirmed in game).** Support 100, other classes 50. The files give seven restored-health
  entries (100, 90, 80, 75, 70, 60, 50) and a rank per class: Support 0, the other three 6. Rank 0 restores 100,
  rank 6 restores 50. The role of the upgrade test that picks rank 0 is assumed.
- **Revive time (team revive, used by Support).** With Urgent Aid or Swift Triage: 2.2 s, less 0.7 s inside an
  Active Medic aura (1.5 s), never below 0.1. Without them: 4.72 s. Moving does not change the time.
- **Squad revive (the other classes).** 2.2 s with the perk, 4.72 s without, and no Active Medic reduction. Which
  graph serves which target is assumed.
- **Hemostatic Smoke.** Revive 2.2 s for all classes; downed drain is divided by 4 again inside the smoke.
- **Revive blocks.** Jumping blocks the revive for 2 s. Water deeper than 1.1 m aborts it. A start buffer of 0.4 s.
- **Reviver search and dragging.** Search radius 50 m. The dragger can only move backward. Drag is x1.2 with Urgent
  Aid or Swift Triage.
- **Bleed-out rate.** The older table (1.6667, 2.2222, 3.3333, 1.1111) is reached only when a switch is on, and it
  is stored false. On stored defaults the rate is 1.5 crawling or 6.7 downed (state meanings inferred from the
  names), 100 underwater and 200 while customizing. The drain is divided by 4 while a revive request is pending.
- **Other values.** Crawling immunity 3; skip-downed hold 1 s; Resilient halves the downed time (x0.5); Confirmed
  Kill sets skip-downed on the victim.
- **Revive reach.** Whether a Support revive reaches teammates outside the squad is not tested.
- **Defibrillator.** Its own tier rule is in the gadget additions.

Records: L4091, L4099, L4103, L4119, L4121.

### D5. Falling and the landing roll

The main point: a roll lowers fall damage by two steps, and holding ADS refuses it.

- **Fall quantity.** (height squared divided by 32) times a team multiplier, from a minimum height of 3.0. Soft
  Landing multiplies it by 0.85.
- **Damage steps.** Six damage entries by fall class: 0, 25, 50, 75, 100 and 999.
- **Slowdown after a damaging fall.** Speed factor by fall class 0.75, 0.6, 0.45, 0.225, 0 and 0, for 0.25, 0.45,
  0.6, 1.0, 1.25 and 1.25 s. With Soft Landing the factor is 1. What reads this channel is unread.
- **The roll.** A roll needs: alive, a roll requested, one of the listed movement actions, not zooming, the water
  surface more than 0.4 away, and either a downward speed inside a stored window (no faster than -21) or a
  horizontal speed above 12. The stage integer is joined by register flow (assumed).
- **Result.** A roll lowers the damage entry by two classes: a 50-damage fall costs 0 and a 75-damage fall 25.
  Holding ADS refuses the roll.

Records: L4095, L4099.

### D6. Movement and stance

- **Firing slowdown.** A x0.8 firing movement factor applies unless Agile Shooter is held (3.5 against 2.8 m/s).
- **Jump landing penalty.** On landing from a jump, a scale falls by 9 per unit time to a floor of 0.5 and recovers
  at 0.5 per second on the ground. The jump graph multiplies air acceleration by it. No jump-fatigue counter
  exists. The part that would apply it to ground speed was not captured.
- **Prone input block.** Any stance change involving prone blocks stance input for 0.95 s. A spam meter adds 0.3 per
  stand or crouch change and 0.4 per other change; what it drives, and whether it decays, is not found. The
  per-weapon stance-change spread penalties (6 degrees over 0.9 s) have no trigger in this graph.
- **Prone stick remap.** Forward input above 0.2 maps to (t + 0.3) / 1.3, backward to (t - 0.8) / 1.8, strafe to
  (s plus or minus 0.7) / 1.7.
- **Mounting limits.** Yaw window plus or minus 75 degrees; look-down limit -30 degrees when the edge distance is
  under 1.2 and -20 otherwise; look-up 25 degrees. Mount aim breakout is on. The mount graph holds no movement,
  ADS, lowering or lean number. Peek and lean exist only as channels. Mount delays of 0, 0.5 and 1.0 s are an
  unverified carry-over.
- **Mounted ADS reload.** Allowed except with canted iron sights or a canted red dot (tag mapping assumed).
- **Traversal.** Zipline 6.5 (fast 12.5), minimum attach 0.5 s; hanging rope 10; launcher zipline 15. Swimming 3.33
  and sprint 7.65 sit in a graph named legacy.
- **Low Profile and Stance Flak triggers.** See Part C.
- **Crosshair.** Radius is tan(spread x k / 2) divided by tan(field of view / 2), so the hip gap follows the
  spread value and shrinks with a wider field of view.

Records: L4095, L4103, L4113, L4121.

### D7. Melee reach

The main point: reach is 2.5 m, longer when moving.

- **Reach.** 2.5 m, plus 0.3 m when the speed is 2 or more. Cone 25 degrees plus 5. A second-chance pass at 2 m.
- **Takedowns** sit behind a switch stored false; how the graph uses it is unresolved.
- **Unchanged.** The melee graph on 2.1.2.5 equals the 1.4.3.0 one in every float constant.

Records: L4103, L4121.

### D8. What blocks firing or aiming

- **Fire block.** Fire is refused when you are sprinting (and not already firing, and not in action 23), if you are
  not carrying the Compact Handstop ability. It is also refused when disallowed, when health state is not normal,
  while reloading, during a door barge, or after a canceled hold. The Compact Handstop is the site's "Fire while
  Sprinting" utility; it is not a built-in weapon trait. Nineteen weapons have its branch; fourteen also have the
  attachment record and the site offers it on those fourteen. EF88, BROD 3, VSSM, M4A1 and SG 553R have the branch
  only, so nothing is offered there.
- **Door barge.** Fire, zoom and reload are blocked for 0.7 s.
- **Concussion.** Zoom is blocked after a concussion grenade until a remaining value falls below 40, counted in
  ticks, not seconds.
- **Zoom block.** Also set in action 6 unless the weapon type is 1 or 5, by a disallow-zoom flag, and while attaching
  to a zipline or rope.
- **Parachute.** Fire, zoom or a weapon change during actions 8 or 14 latches a combat request.
- **Ladder.** Auto-grab needs stance 0 or 1, not zooming, and a 75 degree facing cone. The interact path has no zoom
  test. A hold table by approach speed (35, 25, 13, 10, 5) is stored, unit unverified.
- **Not in any graph.** ADS, reload, bipod, lean, peek, mount, weapon swap and stamina gating beyond those flags are
  native code.

Records: L4095, L4099, L4105.

### D9. Aim assist and sensitivity

- **Aim assist is not per weapon.** All 70 weapon bodies point to one shared object; all 49 aiming controllers
  (every optic) point to the no-assist object. Which wins at run time is not stored. The assist differs from the
  no-assist object in eight values and two flags. Strength options run 0 to 1, default 1.0. The game text says snap
  zoom is not active in multiplayer. Each file exists in two versions; the first is treated as multiplayer.
- **Sensitivity defaults.** Mouse 0.015 on a range of 0 to 0.15; joystick 1.75; Uniform aiming true with
  coefficient 1.78; base and per-zoom sliders 1.0 (0.1 to 2.0).
- **Hipfire formula.** Degrees per count equals K times (stored option plus 0.001), with K of about 2.3147. K itself is
  not stored; it is worked out from the 360-degree distances in the game's settings panel.
- **Zoom (ADS) rule.** Not in any compiled graph. The sensitivity graph only clamps the option. Soldier mouse
  output is clamped to 0 to 0.15 and joystick to 0.25 to 4.0.
- **Stick curve.** Standard polynomial 0.2, 0, 0.45, 0, 0.35; acceleration option default 0.7.

Records: L4101, L4112.

## Part E. Things that turned out not to be in the files

The main point: these were all looked for and are native code, or absent from the catalog, so the files cannot
answer them.

- Suppression build-up, decay and delay; who writes the level; how resistance perks scale it.
- Regeneration start and rate timing (only the effects are applied by graphs).
- Scoped breath hold (duration, cooldown, sway factor) and flinch.
- ADS, fire, reload, bipod, lean, peek, mount, weapon swap and stamina gating beyond the fire-block and zoom-block
  flags.
- The zoom (ADS) sensitivity rule and which aim assist object wins at run time.
- What the stance spam meter drives, and whether it decays; the trigger of the per-weapon stance-change spread
  penalties.
- The part of the jump landing penalty that reaches ground speed; the reader of the fall slowdown channel.
- Whether class traits switch on at run time (stored, not shown).
- What reads the default-mode shot interval (see Part G).
- The effect of 25 perk ability files and 49 perk entries with no stored effect; 18 unresolved perk ids.
- Class health, regeneration, movement, spotting and damage numbers (the kits hold none).
- 56 multiplayer gameplay graphs remain unread, ranked in a master table. 240 of 1,268 bodies were read; 693 are
  presentation and 42 are empty. Five 128-byte bodies hold nothing.
- Input filters (25 graphs), the hold-breath, damage-received and bolt-action and shotgun presentation graphs, and
  swimming and ladder graphs hold no timers or weapon limits (enum routing only).
- The owner of Weapon Swap.

Records: L4095, L4099, L4101, L4103, L4112, L4115, L4121.

## Part F. Checks you can do in game without recording

The prediction is what the stored logic gives. Each is a check, not a known result.

1. **Revive time with and without Urgent Aid.** About 2.2 s against 4.72 s. Inside an Active Medic aura, 1.5 s (the
   text says 1.7).
2. **Soft Landing.** The same drop with and without it: 15% less damage, and no landing slowdown.
3. **Landing roll.** Drop about 10 m, no ADS, with a roll: 0 damage against 50. The same drop holding ADS: 50.
4. **Ladder.** Walk into a ladder holding ADS: no auto-grab.
5. **Prone input block.** Go prone and press stance keys: ignored for about 0.95 s.
6. **Jump landing.** Jump again at once after landing against 1.5 s later: weaker, never below half.
7. **Mounted look-down.** At a cover edge the stop is about -30 degrees.
8. **Assault trait.** M433 sprint recovery as Assault against as Support: 133 against 167 ms; deploy 467 against 533
   ms.
9. **Recon trait.** Scope sway on a bolt-action as Recon against another class: x1.0 against x2.25.
10. **Support trait.** LMG ADS time as Support against another class (for example 366.7 against 433.3 ms on seven
    of them).
11. **Engineer trait.** SMG hip spread as Engineer against another class: 1.352 against 1.804 standing.
12. **Quick Recovery.** Regeneration starts after 2.5 s with it against 5 s without.
13. **Adrenaline Rush.** Spawn adrenaline lasts 5 s, not 2.
14. **Bleed-out.** Time a bleed-out with and without a revive request: ratio 4.
15. **Revive block.** Jump while reviving: blocked for 2 s.
16. **Melee reach.** A target at 2.6 m standing still: miss. While sprinting: hit out to 2.8 m.
17. **Support revive reach.** Whether a Support revive reaches teammates outside the squad.
18. **Suppression build-up.** A stationary observer takes equal-rate fire from a 5.56 rifle, a 7.62x51 rifle and a
    9 mm PDW. Time to the full indicator should follow 10 : 15 : 8.
19. **Suppression breakpoints.** Passes at 3 m, 30 m and 110 m for the 12 m and 100 m limits.
20. **VSSM exception.** Compare group size under suppressing fire of an SVDM or M39 EMR with a VSSM: the VSSM
    should not widen.
21. **Hipfire sensitivity.** At sensitivity 15 and 800 DPI, hipfire is 40.3 cm per 360 degrees. At 4x with Uniform
    aiming off the candidates predict 161.2 cm (1 divided by magnification), 80.6 cm (square root) and 129.0 cm
    (tangent rule). The ratio to hip is 0.25, 0.5 and 0.3125 respectively.
22. **Unrelenting Reload.** Launcher reload with and without the Breacher path: 1.1 against 15%.

Records: L4091, L4099, L4103, L4112, L4115, L4116, L4118, L4119, L4121.

## Part G. Weapon findings from the same sweep

Short notes on weapon items the same records covered. They are not soldier rules.

- **Shot interval.** A stored field equals the rate of the default fire mode rounded up to whole 60 Hz frames, or 24
  frames (0.4 s) for manual-action weapons. It fits 66 of 67 site weapons (the vz. 61 stores 4 where the rule gives
  5). What reads it is unknown. Test: click the M39 EMR (14 frames) faster than 0.234 s; a cap shows as about 4.3
  shots per second.
- **Sway archetypes.** Per-weapon base sway is one of five multiplier pairs (1.0905 and 0.8409 on 7 LMGs; 1.0443
  and 0.9170; 1.0 and 1.0; 0.9576 and 1.0905; 0.9170 and 1.1892 on 11 SMGs and 7 sidearms). The first reads as
  amplitude and the second as frequency (inference). Iron sights x0.6667; the sniper penalty x2.25.
- **Shotgun pellets.** The uniform-dispersion flag is true on the four shotguns only (angle 1.0 on M87A1 and M1014,
  0.8 on KS-18K, 1.2 on DB-12), pellets 16. The site's random scatter gives the same distribution, so no displayed
  number changes. Wall test at 10 m: exactly 4 pellets within 4.4 cm on M87A1 or M1014 (DB-12: 8 within 10.5 cm).
- **Switched-off options.** 37 weapon options are stored switched off on site weapons (for example Subsonic
  Frangible on 15 weapons); 307 are absent from equipment lists with the switch false.
- **NSW4 20 Rnd Fast.** The sway-side binding is missing in the stored weapon file; the stat panel is unaffected.
- **Unoffered.** The L115 5 Rnd Fast Mag and the DB-12 Dual Shot are stored but in no equipment list. Dual Shot is
  read as two discharges per pull with capacity and reserve halved (name fit only).
- **Interdictor.** Alone stores -0.0254 and -0.0762 m recoil position offsets (one and three inches).

Records: L4094, L4096, L4097, L4102, L4120.
