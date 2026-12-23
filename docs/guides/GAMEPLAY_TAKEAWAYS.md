# Gameplay takeaways from the game files

Things worth knowing in play that the site does not show. Build 2.1.3.0, written 23 December 2026. A plain summary for reading, not a research record: the linked sections hold the evidence.

**Read from game files, not tested in game**, unless a line says otherwise.

## Explosives against infantry

Splash damage drops in steps, not smoothly. Numbers are blast damage alone on a soldier with 100 health and no flak perk. A direct hit is separate.

| Explosive | Kills outright within | Still hurts a lot | Little left |
|---|---|---|---|
| M320 HE | 0.7 m | 90 to 1.5 m, 66 to 2.5 m | 32 to 3.5 m, then 13 |
| RPG-7V2 | never from splash alone | **70 all the way to 3.6 m** | 28 past 4.8 m |
| MBT LAW | never from splash alone | 80 to 2.4 m, 64 to 2.8 m | 32 past 3.2 m |
| Panzerfaust 3 | 0.6 m | 87 to 1.65 m | 43 out to 5 m |
| Stinger, IGLA | 0.6 m | 67 to 1.65 m | 33 out to 5 m |
| C-4 | 1.8 m | 80 to 2.3 m | 20 past 2.7 m |
| Frag grenade | 1 m | 80 at 3 m | 20 past 4 m |
| Mortar HE | never from one shell | 60 to 2.4 m, 50 to 4.2 m | 5 at the edge |

- **RPG splash is forgiving.** Hitting the ground within 3.6 m does as much as landing at someone's feet, so a hurt group is a good target.
- **M320 HE is the opposite.** It needs to land almost on top of someone. Past 1.5 m, expect to finish with bullets.

[Evidence](../frosty/GADGETS.md#l4142---blast-damage-steps-stored-inside-the-explosion-23-december-2026)

## M320 aiming

- Out to about 25 m, aim straight at the target. The grenade hardly drops.
- At 50 m it lands about 1 m low, at 75 m nearly 4 m low, at 100 m about 8 m low.
- It arms after about 1.3 m, so close shots still explode.

[Evidence](../frosty/GADGETS.md#l4143---underbarrel-launchers-in-play-23-december-2026)

## M26 Dragon's Breath

- 12 pellets for 60 damage in total up close, 30 at 15 m, plus burning. It finishes hurt enemies; it does not open fights.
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
