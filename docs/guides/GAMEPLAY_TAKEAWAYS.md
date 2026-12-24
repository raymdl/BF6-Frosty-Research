# Gameplay takeaways from the game files

Things worth knowing in play that the site does not show. Build 2.1.3.0, written 23 December 2026. A plain summary for reading, not a research record: the linked sections hold the evidence.

**Read from game files, not tested in game**, unless a line says otherwise.

## Explosives against infantry

Splash damage drops in steps, not smoothly. Numbers are blast damage alone on a soldier with 100 health and no flak perk. A direct hit is separate.

**The RPG, M320 HE, frag and C-4 rows are corrected from tests on bots (24 December 2026):** their splash is 1.56 times the file value. The other rows are file values and are probably too low in the same way. If so, the MBT LAW kills to 2.4 m or slightly more, and the Panzerfaust 3, Stinger and IGLA to 1.65 m.

| Explosive | Kills outright within | Still hurts a lot | Little left |
|---|---|---|---|
| M320 HE | about 2.5 m | 51 to 3.5 m | 20 out to 5 m |
| RPG-7V2 | **about 3.6 m** | 88 to 4.2 m, 66 to 4.8 m | 44 to 5.4 m, 22 to 6 m |
| MBT LAW | never from splash alone | 80 to 2.4 m, 64 to 2.8 m | 32 past 3.2 m |
| Panzerfaust 3 | 0.6 m | 87 to 1.65 m | 43 out to 5 m |
| Stinger, IGLA | 0.6 m | 67 to 1.65 m | 33 out to 5 m |
| C-4 | **about 2.3 m** | 63 to 2.7 m | 31 out to 3 m |
| Frag grenade | **about 3 m** | 62 to 4 m | 31 out to 5 m |
| Mortar HE | never from one shell | 60 to 2.4 m, 50 to 4.2 m | 5 at the edge |

- **RPG splash is forgiving.** Hitting the ground within about 3.6 m kills from full health.
- **M320 HE needs to land closer.** Past about 2.5 m, expect to finish with bullets.
- **A frag that doesn't kill still leaves them nearly dead.** One within 4 m leaves about 38 health; within 5 m, about 69.
- The distances come from the files; the damage numbers were seen in game.

[Evidence](../frosty/GADGETS.md#l4142---blast-damage-steps-stored-inside-the-explosion-23-december-2026)

## Destroying tanks and IFVs

**Tanks have 1200 health. IFVs and the Gepard have 1000** (measured, 24 December 2026).

**A dead-square rear hit does a quarter more.** Within about 4 degrees of square it does 2.5 times the body damage; up to about 35 degrees off it does 2 times; past that there is no bonus.

| Weapon | Rear, dead square | Rear | Side | Turret |
|---|---|---|---|---|
| RPG-7V2 | 625 | 500 | 375 | 188 |
| M136 AT | 688 | 550 | 412 | 206 |

| Hits to kill | Rear, dead square | Rear | Side | Turret |
|---|---|---|---|---|
| Tank, RPG-7V2 | 2 | 3 | 4 | 7 |
| Tank, M136 AT | 2 | 3 | 3 | 6 |
| IFV, RPG-7V2 | 2 | 2 | 3 | 6 |
| IFV, M136 AT | 2 | 2 | 3 | 5 |

- The RPG damage was seen in game. The M136 AT is worked out from the files. No repairs or active protection.
- **One side and one rear RPG never kills a tank.** It kills an IFV only if the rear hit is dead square.
- The side bonus needs a hit within about 20 degrees of square.
- The MBT LAW does 240 anywhere: 5 for an IFV or a tank.

### C-4 needed

| Target | Damage per charge | Charges |
|---|---|---|
| Tank | 350 | 4 (three leave it burning on 150) |
| IFV, Gepard, patrol boat | 350 | 3 |
| JLTV, Marauder | 350 | 3 (one charge leaves 450, two leave 100) |
| Flyer 60 | 450 | 3 (two leave 100) |
| Quad, dirt bike | 850 | 2 |
| Golf cart | 1000 | 1 |
| Jet | kills | 1 |
| Attack helicopter | 350 | 3 |
| Black Hawk (UH-60) | 350 | 5 |
| Little Bird (AH-6M) | 350 | 2 |

- Measured or confirmed in game. **After two charges a JLTV, Marauder or Flyer has only 100 health left**, so anything that does 100 finishes it.
- A charge also hurts vehicles parked next to the target: about 130 was seen.

[Evidence](../frosty/VEHICLES.md#l3341---where-the-75--100--150--200-hit-steps-are-stored-9-october-2026)

## M320 aiming

**Checked in game (24 December 2026).**

- **Aim down sights past about 25 m.** From the hip, shots stray up to about 1 degree: 0.9 m at 50 m, 1.7 m at 100 m. Aimed spread is a tenth of that.
- Lead moving targets by about 1 second at 50 m and 1.75 seconds at 100 m.
- Out to about 25 m, aim straight at the target. The grenade hardly drops.
- At 50 m it lands about 1 m low, at 75 m nearly 4 m low, at 100 m about 8 m low.
- It arms after about 1.3 m, so close shots still explode.

[Evidence](../frosty/GADGETS.md#l4143---underbarrel-launchers-in-play-23-december-2026)

## Fire

- **An incendiary grenade kills from full health in about 3.4 seconds** (measured in game, 24 December 2026), but barely hurts at first: about 40 damage in the first 2.4 seconds, then the rest within about a second. Running straight through from full health should be survivable; stopping is not.
- The M320 thermobaric's fire adds only about 17 on top of its blast.

[Evidence](../frosty/GADGETS.md#l3379---fire-damage-affectors-and-their-stages-9-october-2026)

## Launcher ammo

- **Spare rounds for launchers and the M320 come only from a supply crate.** Pouches do nothing for them, and they never refill by themselves (confirmed by the operator).

[Evidence](../frosty/GADGETS.md#l4143---underbarrel-launchers-in-play-23-december-2026)

## M26 Dragon's Breath

- 12 pellets for 60 damage in total up close, 30 at 15 m. Burning adds about 23 within 15 m and 8 out to 20 m. It finishes hurt enemies; it does not open fights.
- Pellets vanish after about 40 m.

## Winning the score modes

- **Conquest: one extra flag is worth the whole count.** At 4 flags to 3 the enemy loses 4 tickets a tick, not 1. At 3 to 3 with one neutral, nobody loses any. Taking the flag that breaks a tie matters more than adding a fifth.
- **Conquest: bleed ticks come every 2 to 8 seconds.** They slow down for a losing team that is mostly losing to flags, and speed up for one that is mostly dying.
- **Holding every flag for 60 seconds ends the round.**
- **King of the Hill pays 1 point a second**, and by the code nothing while the hill is contested, so getting one player onto it should stop the enemy scoring.
- **Domination pays about 1 point per flag every 4 seconds.** Holding two flags wins in under 7 minutes; the third saves about 2 minutes.
- **Breakthrough: spare tickets above the start are lost.** Attackers start with 200 to 275 tickets by map, and taking a sector adds 50 to 250 more but never above the start. Tickets you save carry over, but only until the total is back at the start.
- **Breakthrough's gains are small on Wake Island, Liberation Peak and Hagental Base** (+50 after the first sector), so careless deaths there hurt attackers most. Empire State is the most generous (275, then +250). [All maps](../working/BREAKTHROUGH_SECTORS_2026-10-19.md)
- **Each Breakthrough sector has a 20-minute clock.**
- **Match XP is the same in every mode:** 250 per minute played, plus 250 per minute for a win.

[Evidence](../working/GAME_MODES_2026-10-21.md#score-rules-from-the-round-graphs-l4144-23-december-2026)

## Cover

- Rock, asphalt, sandbags, cinder block and plaster walls are flagged as never letting bullets through.
- Cardboard, tarp fences, curtains, bottles and corrugated sheet are not flagged, so do not trust them as cover.
- Your weapon and ammo make no difference to this.

[Evidence](../frosty/WEAPONS.md#surfaces-flagged-as-never-penetrated-l4140-23-december-2026-2130)

## Lock-on launchers

- In 2.1.3.0 the IGLA and Stinger check line of sight out to 1,500 m, up from 750 to 1,000 m. By the name of the setting, terrain and buildings between you and a distant aircraft should now count.

[Evidence](../frosty/GADGETS.md)
