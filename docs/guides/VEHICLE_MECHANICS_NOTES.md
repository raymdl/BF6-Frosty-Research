# Vehicle mechanics notes

> **Reconciled later on 29 November 2026 (lead L4126):** lock-on resistance for the IFV and the anti-air vehicle is the settings-table value 0.6 (EA's patch notes state 40% locking resistance); for helicopters 0.7 is likely but EA gives no figure. Tank boost and speed caps were read later the same day and are in the record page.

A short reader aid on what the vehicle logic graphs showed. It is not a set of per-vehicle cards. Written 29 November
2026 against game version 2.1.2.5.

## How far to trust it

The main point: the vehicle graphs are thin. They hold switching and activation rules and say which effect is applied.
Most durations, cooldowns and multipliers are rows in the game's central registry, read by native code, so the graph
often shows the rule but not the number. Everything here is stored logic. None of it is checked in game. Where a
meaning is marked assumed, the source guessed it from a name.

Of the vehicle files captured, 24 of 84 per-vehicle gameplay graphs and about 42 of 90 shared ability graphs were
read, plus a second pass.

Records: L4106, L4107, L4110.

## Regeneration and repair exhaustion

- **Regeneration delay.** A timer runs for 12 s on tanks and IFVs (9.5 s with Field Maintenance), then the
  regeneration effect starts. Firing a weapon resets the timer while a switch is on (stored true).
- **Repair exhaustion.** Repairing the same vehicle again and again wears the repair rate down. A counter adds the
  repaired health as a share of maximum health times 100, capped at 500. Levels at 80, 295, 395 and 495 select
  repair-rate multipliers 1.4, 0.9, 0.8, 0.7 and 0.6 (read as repair multipliers from the name). The counter
  recovers by 6 every 0.25 s.
- **Emergency Repair.** Applies an extra-heal effect with payload 0.0, 70.0 and 2.0. It never reads the registry
  value of 50.
- **Check.** Damage a tank to half and wait: regeneration starts after 12 s (9.5 s with Field Maintenance) and
  restarts when you fire. Emergency repair gives 50 or 70 health.

## Mobility hit

- **Rule.** Damage of at least 0.5 of maximum health (assumed) within 3 s applies the mobility-damage effect for 5
  s. It clears at full health.
- **Check.** Lose half a vehicle's health within 3 s: a 5 s mobility hit.

## Turret cookoff

- **Rule.** At damage state 1 a random whole number from 1 to just below 20 is drawn. Below 14 the turret cooks off
  at once. From 14 to 18 it cooks off after 2 s. At 19 nothing happens.

## Flares by aircraft

The main point: flares differ by aircraft, so an earlier line that all aircraft take 1.8 s holds only for the UH-60.

- **UH-60.** 12 salvos at 400 per minute, 1.8 s in total (0.15 s apart).
- **MH-47.** 3 at 200 per minute, 0.9 s. That the 3 is a salvo count is read by comparison with the UH-60.
- **Shared graph.** A lock begun within 2.75 s of the press is shaken through the signature-removal effect. After
  launch the effect lasts 2.75 minus the smaller of two lock times.
- **Kill switch.** Removal of tracer darts by countermeasures is stored false.
- **Enhanced Loading.** Switches off while a countermeasure is active.
- **Check.** Time the flare launch in a Chinook and a Black Hawk: 0.9 s against 1.8 s. Count 12 flares per press.

## Smoke

- **Effect.** Smoke applies the hide-from-lock-on effect (the same class as the flare effect), a locking-jammer
  effect and strips laser paint.
- **Smoke Screen.** Lays volumes only while moving: one per 0.5 s, at least 1 m apart, 5 m behind.
- **Passenger launcher.** Fires 4 grenades per press.

## Active protection (interception is native)

The main point: no graph shows what is intercepted, in what arc or at what radius.

- **MBT Active Protection.** The ability body only applies a state-time effect, and only when a saturation kill
  switch (stored false) is on. The registry says active 5.0 s and recharge 32 s. The ability file itself says 4.0 and
  32.
- **Missile warning and kill system.** It samples a bone position on a 20-tick cadence and tests no projectile. The
  registry says active 3.6 s and recharge 20 s.
- **Mobile Trophy.** Does charge accounting only: 3 charges, one per 10 s, a friendly soldier within 13.5 m, only at
  damage state 0.
- **Not known.** What gets intercepted, in what arc and radius, is in no graph or asset.

## Lock-on resistance

The main point: the passive effects store 0.8 in their own file, but import a registry row of a different value.

- **Registry rows.** IFV 0.6, AA 0.6, attack and scout helicopter 0.7. The effect files store 0.8.
- **Which applies.** By the "registry over own value" pattern seen elsewhere, the registry value is the likely live
  one. This is unconfirmed.
- **What the number means.** If the value divides the lock speed, 0.6 makes a lock take 1.67 times as long and 0.8
  makes it take 1.25 times as long. An in-game lock-time comparison would decide.
- **Switching.** Anti-spotting and anti-lock-on passives switch off while laser painted or hit, and return 10 s
  later. Helicopter anti-lock passives need speed above 32 (attack) or 27.5 (scout), re-evaluated once a second.
- **Radar.** Seen on air radar within 0.6 of 700 m, and on ground radar within 0.5.

## Phalanx

- **Bursts.** 3.0 s bursts with a 1.0 s cooldown; a cut burst lasts about 2.0 s. Rotation 270; aim escalation 13 s.
- **Target search.** One frame in four, with a default maximum range of 300.0 in the prefab. A hostile is flagged as a
  target for 8 s (20 s under spawn-camp protection).
- **Weapon.** 20 mm, rate 1200 (burst 550), muzzle speed 1100, damage 10, falloff 250 to 600 m.
- **HIMARS rockets.** Engaged only if a switch is on, and it is stored false.
- **What is missing.** The logic that decides what it engages sits in three child graphs (target finding and
  validating, missile targets, and firing control). They are not in the build catalog, so they cannot be captured.

## HIMARS spotting

- **Rule.** Firing spots the vehicle, with a spot duration of 9999. The spot clears when the vehicle is more than 50
  m from the spot position, checked every 2 s.
- **Check.** After firing a HIMARS rocket, the spot should last until you move 50 m.
- **Main graph.** The HIMARS main graph is locomotion only.

## MQ-9

- **Overwatch.** 60 s on station, 10 s retarget, 100 m orbit by the hard-coded branch. An unidentified upgrade
  (tweaks registered only in the battle-royale registry) switches these to 45 s, 45 s and 250 m. It ends below 0.3
  health.
- **Check.** MQ-9 on station 60 s.

## Cluster munitions

- **CBU-105.** Opens about 190 m up and drops 2 sets of 5 BLU-108 canisters 0.1 s apart. Each canister pops at 30
  to 50 m and releases 4 skeets. Each skeet scans an 11 degree cone to 33 to 55 m for enemy targets.
- **Gator mines, Rockeye and ATACMS bomblets.** 13 each, in rings of 1, 4 and 8.

## Missile and bomb graphs

- **Hold no guidance.** The AIM-54, AIM-120, RBS-70 and torpedo graphs are 1 to 2 kB stubs that spawn a child
  projectile. No seeker cone, lock time, turn rate, fuse or arming value is in them. Those sit in the projectile files
  and the locking-controller graphs.

## Vehicle mouse sensitivity

The main point: the vehicle sensitivity graph is a clamp times a coefficient.

- **Rule.** Mouse output is the vehicle mouse option (0.3) times the seat category's option times a coefficient,
  clamped to 0 to 3.0. Joystick output has no coefficient.
- **Coefficient.** 1.0 for plane pilot, helicopter pilot and insertion transport when not in freelook. 0.05 for
  turret, tank, transport and jet, and in freelook.
- **Only this graph.** The soldier graph is read only by remote-control gadgets. The zoom rule is native.

## Other constants

- **F-16 airstrike.** 7 Mk 82 releases 0.05 s apart.
- **Mortar airburst.** 15 m sphere with 0.5 s arming.
- **Bunker buster.** Keeps 0.75 of its speed through a surface.
- **Illumination flare.** Spot height 175 m.
- **Jet aim assist.** Angles 5 and 3, maximum influence 0.9.
- **Carrier Strike SSM.** Battery reload 15 s over 6 hardpoints.
- **Range finders.** A 1,000 m ray every fifth frame; the display shows at least 40 m and is capped by the HUD
  maximum.
- **Passives.** Durability and Enhanced Loading only toggle flag effects; the 0.85 damage
  multiplier and the reload multipliers are not read in any graph.
- **Other.** Threat detection: 4 s passive spot, 10 s active spot, mark buffer 5 s. Explosives detection pulse 1.5 s
  over 30 m. Seismic scanner: radius 36, pulse 3 s, spot 2 s, x1.35 with Satellite Uplink. Below-radar altitude under
  25 (helicopter) and 50 (jet). Boat ramp deploys below speed 9 and depth 2.5. Vehicle abandon 5 s (15 s when
  destroyed). Passenger damage 2 when an air vehicle is destroyed at 25 m or higher.
- **Per-vehicle templates.** The Bradley and CV90 control blocks differ in one constant (45.0 against 45.5); the
  Leopard differs in 16. The parameters are unnamed, so the SimplifiedTank question stays open.

## What is not in the files

- Active protection interception: what, arc, radius.
- Phalanx target logic (three child graphs not in the catalog).
- Missile guidance values (in the projectile and locking-controller files, not in these graphs).
- Entry, exit, seat-switch, flip, stuck, water-damage and resupply values: no graph holds them.
- Aim schematics (20 bodies) hold only channel plumbing: no traverse limits, stabilisation or zoom values.
- The ability numbers that are registry rows read natively.
- The ammo-toggle logic child (eight identical bodies; the child is not in the catalog) and the shared repair graph.
- Which lock-on resistance value applies, and what range or arc the Phalanx and Active Protection use.
- The HIMARS main graph, the B-1 and the AAV7A1 graphs are locomotion only.

Records: L4106, L4107, L4110, L4112.
