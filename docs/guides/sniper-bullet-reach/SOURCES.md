# Creator videos used as in-game checks

The Virtual Projectile channel's long-range kill videos ([channel](https://www.youtube.com/@virtualprojectile)) are
the only in-game check of the flight model at its limit. The video descriptions give the weapon, distance, date and
how the distance was measured. These are the facts we took from them; the full descriptions are on YouTube.

| Video | Shot date (build) | What the description states | Model result for that build |
|---|---|---|---|
| [Furthest headshot, 1,935 m](https://www.youtube.com/watch?v=d39o8CQdW3k) | 29 Oct 2025 (before 1.3.3.0) | M2010 ESR, 8x scope, Operation Firestorm, Conquest. 1,935 m measured from the firing position (pinged or ranged afterwards); the in-game counter showed 1,927 m because the shooter moved closer while the bullet flew. Bullets last 6 s before disappearing, so this was the most the game allowed then. After the 26 June 2026 update the limit is about 1,245 m. | 1,946 m level, 1,943 m at the same height (Extended barrel, Long-Range ammo) |
| [Former furthest headshot, 1,822 m](https://www.youtube.com/watch?v=QKCR0-jfwIg) | 26 Oct 2025 (before 1.3.3.0) | M2010 ESR, 6x scope, Operation Firestorm, Conquest. | Under the 1,946 m limit |
| [VSSM, 406 m](https://www.youtube.com/watch?v=oUNkfVGTH-4) | 26 Jul 2026 | VSSM subsonic muzzle velocity 303 m/s; six shots for the kill; the last shot arced over cover onto a target out of sight, falling almost as much as it travelled. | 303 m/s is the 1.4.2.5 file value (321 m/s from 1.4.3.0). The model's descent angle at 406 m is 4–10°, much shallower than described; not resolved. |

The 1,935 m video's description also says the furthest distance the game's counter has recorded is 2,045 m, by
another player. That counter measures shooter to target at impact, so shooter or target movement during the flight
changes it; we have not checked that shot against the model.

Notes on method from the same description, which affect how such shots are made rather than how far a bullet flies:
the range finder reads to 1,000 m, and ranging a farther target extends zeroing from 500 m to 1,000 m; aircraft
extend the map boundary, and getting in and out resets the out-of-bounds timer.

The research record for this check is lead L4136:
[receipt](../../../reference-data/provenance/frosty-2026-12-11-L4136-long-range-reach-creator-records.json) and
[WEAPONS.md](../../frosty/WEAPONS.md#long-range-reach-against-a-creators-records-l4136-11-december-2026).
