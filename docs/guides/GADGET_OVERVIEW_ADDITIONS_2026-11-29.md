# Gadget overview additions (29 November 2026)

> **Reconciled later on 29 November 2026 (lead L4126):** the laser designator's second ray is 650 (primary 750); the Sniper Decoy fires fake shots every 1.5 to 6 s (the 0.5 to 2.5 s figure belongs to a throwable Decoy that is in no loadout); the EOD bot's repair range is 3.2; the AT mine's 1.8 and 2.0 are two different stored values (an ability "active" value and the arming value); Overheat Control is 0.9 on vehicle weapons and 0.5 on stationary ones; the defibrillator's full-charge case is still undecided. Where a line below says otherwise, this box wins.

Replacement and added lines for the existing gadget guide. Each section below is keyed by the card's heading in
that guide. Lines marked **Replace** swap out a line or item on the card. Lines marked **Add** go under "How it
works". Lines marked **Remove from Not known yet** answer an open item. All readings are stored logic from graph
bodies captured on 29 November 2026 (game version 2.1.2.5); none is checked in game.

## What changed in our understanding

- **Thermobaric.** The live graph is the tunable one: fire 2.5 s and concussion 1.0 s, radius 1.0. The hard-coded
  3.0 s and 2.5 s graph belongs to a single-player enemy projectile. The old 4.0 s fire duration is in neither.
  There is no vehicle thermobaric.
- **Concussion.** The three rings are confirmed (3.5 s within 5 m, 2.5 s within 7, 1.5 s within 9). The aiming
  block compares remaining ticks with 40, not seconds.
- **AT mine.** It arms 2.0 s after placement. The PTKM-1R arms after 1.5 s and has a perk branch that narrows its
  scan.
- **Claymore.** The formula is complete: 50 against a standing target, 100 against a sprinter.
- **Defibrillator.** Revive health runs 50 to 100 by charge tier. A tap revives for 50, a full charge for 100
  (both seen in game by the operator on 29 November 2026).
- **Repair rates.** Repair Tool 40, or 60 with Active Repair. EOD bot 40, or 75. Under Anti-Repair on the target,
  30 and 45. The "anti-repair" rows reduce repair on a friendly vehicle; they are not damage.
- **Proximity sensor.** It spots a vehicle only if the vehicle is moving faster than 0.5. Parked vehicles are
  dropped.
- **Breaching dart.** Drill depth up to 0.4 m, drill time 2.0 s, stun 0.5 s later.
- **Perimeter Defense.** The perk adds 3.0 s, not the 5 s the text says. Intercepts 3 plus 2 match.
- **Launchers.** The launcher graphs hold no lock rules; those stay in the locking-controller objects.
- **Nine empty graphs.** Nine projectile bodies (C-4, supply crate and pouch, AT mine, Claymore and others) hold no
  logic, so their rules are not in any graph.
- **Reading rules.** Kill switches are read raw: a graph that wants the off case uses a NOT. Team filter mode 1 is
  the owner's team and 2 is other teams.

Records: L4104, L4105, L4109, L4114.

## Healing, supply and revive

### Defibrillator
- **Replace** "Charge time is 1.0 for a full charge, with a floor of 0.3": the graph also stores a charge time of
  0.3 s. Progress below 0.40 gives tier 0. Tiers then step at 0.52, 0.64, 0.76 and 0.88, and a full charge is the
  top.
- **Replace** the two six-value lines: both the revive effect and the enemy damage effect hold exactly six entries,
  50, 60, 70, 80, 90, 100, with no clamp field. A tap revives for 50 and a full charge for 100.
- **Add** The full-charge index is 6, one past the end of six entries. Only "use the last entry" fits a full charge
  reviving at all. A revive-rank multiplier row exists, but no graph reads it.
- **Add** A perk (unresolved) changes one parameter from 2.0 to 5.0.
- **Remove from Not known yet** "Which health value is used for which charge level" and "Whether the revive entry
  list starts counting at 0 or 1": the list is read as starting at tier 0.
- **Still open** What the full-charge index resolves to. How these charge tiers fit with the class rule (Support
  100, other classes 50, confirmed in game) is not settled.
- **Check** Tap-revive against a full-charge revive: 50 against 100 health.

### Supply Pouch
- **Add** The effect lasts 10.1 s (15.1 s with a perk that is unresolved), with a 1 s tick.
- **Check** Healing continues about 10 s after leaving the pouch.

### Supply Crate / Supply Bag
- **Add** Ammo crate tick 5 s. Supply crate parachute cut 0.35 above ground, or after 6.0 s below 20.

### Repair Tool
- **Replace** "Unit of the per-second rows" in Not known yet: the repair-effect file has 16 entries, each bound to a
  named per-second row. A 0.1 s tick refreshes the repair effect, so the rate is per second.
- **Replace** the rate line: Repair Tool 40 per second, 60 with Active Repair. Under Anti-Repair on the target,
  30 and 45. The "anti-repair" rows are reduced repair on a friendly vehicle, not damage.
- **Add** Against an enemy vehicle a separate effect applies 12.5 (rank 3) in the initial-damage slot. Whether every
  tick re-triggers it is not stored. The repair tool's own parameters are 0.1 (damage) and 0.25 (repair). Per tick
  or per second is not settled for these two.
- **Add** The shared repair graph (`SimEx_Generic_Repair`) was in no capture.
- **Remove from Not known yet** "Which row is the damage against enemy vehicles": answered, 12.5 at rank 3.
- **Check** 10 s of repair on a friendly tank adds 400 health (600 with Active Repair).

### Restock Allies / ActiveMedic
- **Replace** "No source value for the 1.7-second revive": the revive reduction is 0.7, so the stored revive is 2.2
  minus 0.7, which is 1.5 s. The text's 1.7 does not match. The reduction applies only on the team revive; the squad
  revive has none.
- **Add** The effect duration of 10 is assumed from the field, not proved.

### Hemostatic smoke upgrade
- **Replace** "its value is not given": the bleed-out multiplier row is 4. The downed drain is divided by 4 again
  inside the smoke (on top of the division by 4 while a revive request is pending).
- **Add** The revive time 2.2 is the Support time. The text says "for all classes".

### Squad revive
- **Replace** the 11-entry health list line: the revive-health table read in the graph holds seven entries, 100, 90,
  80, 75, 70, 60, 50. A rank per class picks the entry: Support rank 0, the other three classes rank 6. Rank 0
  restores 100 and rank 6 restores 50. Confirmed in game by the owner: Support 100, others 50.
- **Replace** the revive time lines: the squad graph gives 2.2 s with the perk and 4.72 s without, and no Active
  Medic reduction. The team graph (Support) subtracts 0.7 inside an Active Medic aura, with a floor of 0.1.
- **Replace** the bleed-out line: the older drain table (1.6667, 2.2222, 3.3333, 1.1111) is behind a switch stored
  false. On stored defaults the rate is 1.5 crawling or 6.7 downed (meanings inferred from names), 100 underwater and
  200 while customizing. Divided by 4 while a revive request is pending.
- **Add** Jumping blocks a revive for 2 s. Water deeper than 1.1 m aborts it. Moving does not change the time. The
  reviver search radius is 50 m.
- **Remove from Not known yet** "How the time reduction combines with the total" and "Where the 1.7 fits": see
  Restock Allies.

## Protection, concealment, detection and jamming

### MP-APS
- **Replace** "What starts the lifetime timer" and the recharge question: the graph reads 5 s alive (+3 with
  Perimeter Defense), ends at 3 intercepts (+2), and recharges in 20 s.
- **Add** Perimeter Defense text says tracking is extended by 5 s. The stored extension is 3.0 s, so the text and the
  files disagree on the time. The intercept counts match (3 plus 2).
- **Add** The radius and what it intercepts are not in this graph.
- **Check** Perimeter Defense lasts 8 s with the perk, not 10.

### Hardware Suppression System / Lancet
- **Add** (final sweep) The Lancet locks within 15 degrees at zoom level 1 and 5.2 at level 2 (90 from the hip),
  with a full track in 0.25 s. Line of sight is required.

### Soft Armor and Ceramic Armor
- **Add** The ceramic armor graph multiplies the plating stat by 1.76 with the Pointman perk and 2.34 without: a
  ratio of 0.752, about 25% faster, as the text says. Battle royale only. A later perk pass found no number for
  Quick Plating in other files; the two readings are not reconciled.

### Gas Mask
- **Replace** "Whether the default set is what standard multiplayer actually uses": the multiplayer values are reserve
  40, drain 1.0 (only in gas), recharge 3.0, usable again at 20.
- **Add** The Fumigator 1.2 multipliers are only in the battle-royale branch, so the text's +20% is not applied in
  the multiplayer branch.
- **Check** In gas with Fumigator the mask lasts 40 s, not 48.

### T-UGS
- **Add** Radius 15 m (x1.5 with the Intel upgrade), spot 2.0 s. Health 40, regenerating 2 per second after 5 s.
  It spots vehicles and gadgets (both switches true). Its rule for moving, sprinting or crouched soldiers is not
  decoded.

### Proximity Grenade / MTN-55
- **Replace** "It is unclear whether moving vehicles are kept or removed": vehicles in the sphere are spotted only when
  moving faster than 0.5, whatever the soldier threshold of 4.0. Parked vehicles are dropped. This rests on two
  assumed set operations.
- **Replace** "multiplied by 1.5": radius 7.0 becomes 10.5 with the Intel upgrade. Spot 2.0 s.
- **Check** Throw it beside a parked and a slowly moving tank: only the moving one is spotted.

### Signal Jammer
- **Add** Radius 21 m. The jammed state is re-applied with a 2.1 s parameter, so it clears about 2 s
  after leaving.
- **Add** The handheld jammer's self-use is 15 s (the record does not say which card it belongs to).

### Laser Designator / PLD
- **Add** Lock time 1.2 s on both locking controllers. Ray 750 m primary, 650 m secondary. Release 1.0 s, new-target
  hold 1.5 s.
- **Add** A painted vehicle is spotted at paint start when a switch is on (stored true; polarity assumed),
  otherwise at half the lock.
- **Add** Painting grants the LaserPainted lock type. 48 raw files list it (Javelin, Stinger, IGLA, MBT LAW, mortar
  shells, about 20 vehicles), so those can lock a painted target (inferred from list membership).
- **Add** Enhanced Perception adds 3 s to the soldier 5 s, vehicle 30 s and gadget 20 s spot durations, with range
  x1.33 and angle x1.1.
- **Note** The old card says the two locking-controller copies both had a ray of 750. The secondary reads 650 here.
- **Check** A PLD-painted tank is spotted at once.

### Tracer Dart Gun
- **Add** A tracer dart grants the same LaserPainted tag. Interact within 4 m removes an attached dart. An
  explosion removes tracer darts in its radius. A kill switch for removal by countermeasures is stored false.

### Decoy
- **Add** It hides scope glint for friendlies within 5 m.
- **Replace** "A separate fake effect fires at a random interval of 1.5 to 6": the new reading is fake shots every 0.5
  to 2.5 s. The two ranges differ and are not reconciled.
- **Check** A teammate within 5 m of a Sniper Decoy has no scope glint.

### Smoke Grenade
- **Add** Smoke puts out fire gadgets (0.5 s tick).

### Flashbang Grenade
- **Replace** "the six blind-time numbers": durations confirmed (3.5, 2.5, 1.5, 1.0, 0.6, 0.2 s, plus 0.2), ranges 6
  and 12 m, angles 60 and 90. Screen intensity by rank 1.0, 0.8, 0.6, 0.3, 0.2, 0.1.
- **Add** The breaching dart's stun flash reuses this rule with its own rows.

### Concussion Grenade
- **Replace** "units are unconfirmed" for the rings: confirmed, 3.5 s within 5 m, 2.5 s within 7, 1.5 s within 9.
- **Add** The block on aiming compares remaining ticks with 40, not seconds.

## Deployables, launchers and underbarrels

### EOD Bot
- **Replace** the repair line: repair 40, 75 with Active Repair; under Anti-Repair 30 and 45.
- **Add** The 120 s lifetime stops draining while it is arming an objective. Arm distance 3.0; repair range falls
  back to 4.0 (the old card says 3.2; not reconciled). Arming speed is x2 (final sweep).
- **Remove from Not known yet** "Which condition makes the lifetime countdown run": it stops while arming an
  objective.

### Payload drone
- **Replace** "No current multiplayer payload setup has been identified": the TRV-150 payload drone has maximum
  velocity 6.0 and minimum height 1.0, in rows from the free-to-play registry (multiplayer use not shown). Speed is
  x0.85, 0.75 or 0.7 with one, two or three attached projectiles.

### Recon drone
- **Replace** "Battery or flight time": battery drain is x7 per attached explosive, about 11.4 s of flight with one.
- **Add** Maximum range 350 m with signal glitch from 300 m. Out-of-bounds timer 3.0 s. Spotting 60 or 160 m by zoom
  level, with the Enhanced Perception factors.
- **Add** Drone health 30, lifetime 80 s, removed when its owner is dead or downed.
- **Add** Top speed 8.5, slowed to 0.85, 0.75 or 0.70 with one, two or three stuck items. The record names it
  only "Drone".

### Night vision / NVG
- **Replace** "No depletion equation is known": reserve 51, drain 1.0 per second, recharge 11 per second, usable
  again at 20. Each extra goggle pickup adds 15 (cap 75) and drains first at 0.5 per second.
- **Check** NVG shuts off after about 51 s.

### Spawn Beacon
- **Add** Not in any graph: mobile respawn placement rules, spawn delay and maximum deployed.

### M320 Thermobaric
- **Replace** the fire effect and removed-settings lines: the player projectile references the tunable graph, fire
  2.5 s and concussion 1.0 s, radius 1.0. The 4.0 in the old card is in neither graph.
- **Remove from Not known yet** "What replaced the removed duration and concussion settings": the tunable graph
  holds them.

### Drill Launcher / Breaching Dart
- **Add** It drills a surface thinner than 0.4 m (up to 10 surfaces, 0.1 m apart), taking 2.0 s, then stuns after
  0.5 s. Surface angle threshold about 58 degrees. The gas dart hard-codes its 0.5 s.
- **Check** On a thin wall, it drills through about 2.0 s after sticking.

### Incendiary Grenade
- **Add** Fire radius 2.2 against the grenade radius 1.7; exit burn 4.0 s; update every 0.25 s. The old
  card quotes an exit-fire effect with interval 0.2; the two are not reconciled.

### Claymore
- **Replace** the formula line: Range 15, base damage 2, pellet count 700, pellet limit 25, stance factors 1.19
  standing and 0.79 crouched, armour 0.67, rounded to 5, and a sprint modifier of 2 for a sprinting target.
- **Add** Result: 50 against a standing target and 100 against a sprinter (35 and 65 with armour). No range falloff
  in this graph.
- **Remove from Not known yet** "Base damage, pellet count and pellet limit".
- **Check** 50 at 1 m standing and 100 sprinting.

### AT Mine
- **Add** It arms 2.0 s after placement. (The old card's "ability active time 1.8" is a separate value.)
- **Check** Drive over a fresh AT mine within 2 s: no detonation.

### PTKM-1R
- **Replace** "Trigger radius, timing and damage": it arms 1.5 s after placement. Without the perk (unresolved) the
  scan uses a half-angle of 180, range 50 and minimum range 5. With the perk the half-angle is 90 and the range 75
  (maximum range x1.5). Scan every 0.1 s; vehicles slower than 4.5 are ignored.
- **Add** Its civilian-vehicle dispersion runs 4 to 12 over speeds 10 to 30.

### M4 SLAM
- **Add** The placement ray is 2.5 m.

### Mortar call-in
(The same lines go on the "Call-in strike munitions" card.)
- **Add** Nine call-in ability ids are mapped. A call-in is removed 0.3 s after use. Artillery 18 shells 0.57 s apart
  over 45 m; smoke 6 shells over 50 m (rows registered in the battle-royale registry, multiplayer use not shown).
- **Add** Air-drop landing rule 20 m, 0.35 m, 6 s.

### UAV drone
- **Add** Destroying a UAV call-in starts a 3.0 s ramp before the ability is removed.

### Adrenaline Shot
- **Add** Flak 0.8, suppression cleared and debuffs removed, each for 8 s.

### Giga Shield (no card)
- **Add** (final sweep) It applies explosive-damage and suppression-cleanse effects with parameter 1.333.

Records: L4104, L4105, L4109, L4114, L4121.
