# BF6 bullet lifetime and sniper reach

How long each bullet stays in flight, how far that lets it travel, and what that means in game. Current build **2.1.3.0**, read 10–11 December 2026. From the [BF6 Weapon Analyzer](https://github.com/raymdl/BF6-Weapon-Analyzer) research (leads [L4074](../../frosty/WEAPONS.md#projectile-lifetime-against-the-damage-curve-on-2110-l4074-30-october-2026) and [L4136](../../frosty/WEAPONS.md#long-range-reach-against-a-creators-records-l4136-11-december-2026)). Written first for the creator [Virtual Projectile](https://www.youtube.com/@virtualprojectile), whose long-range records are the in-game check of these numbers.

## 1. What "lifetime" means in game

Every bullet's projectile file stores a lifetime: the number of seconds it stays in flight. When it runs out the game deletes the bullet, and a shot that hasn't hit anything yet simply doesn't register. So lifetime sets the longest possible kill distance for each weapon and loadout. Damage is not affected: past the end of a weapon's falloff range, every hit does the last damage value.

| Weapons | Lifetime |
|---|---|
| Sniper rifles (all ammo) | 6 s |
| VSSM | 7 s |
| Other DMRs | 3 s (Mk 1 Mod 0: 2 s) |
| ARs, carbines, SMGs, LMGs, pistols, slugs | 2 s |
| Shotgun pellets and flechette | 0.5 s |

For everything except snipers this never matters in practice: every bullet still reaches at least 3.5 times the distance where its damage falloff ends.

## 2. Longest possible shot on the current build

![Longest possible shot before the bullet disappears](img/chart-max-distance.png)

| Weapon / ammo | Basic barrel | Extended barrel |
|---|---:|---:|
| ELR-40 (all ammo) | 1,174 m | 1,276 m |
| M2010 ESR, Long-Range | 1,007 m | 1,090 m |
| L115, Long-Range | 998 m | 1,081 m |
| Interdictor, Long-Range | 994 m | 1,076 m |
| SV-98 / PSR, Long-Range | 966 m | 1,048 m |
| M2010 ESR / Mini Scout, other ammo | 809 m | 869 m |
| L115, other ammo | 802 m | 863 m |
| Interdictor, other ammo | 799 m | 859 m |
| SV-98 / PSR, other ammo | 779 m | 839 m |
| VSSM, Range Pen / Long-Range (7 s) | 756 m | no velocity barrel |

This is the distance a level shot covers before its lifetime runs out. Hitting a target at the same height needs a few degrees of hold-over and comes up about 4 m shorter. Long-Range ammo helps because it fires a "Match" projectile with less drag (k = 0.0025 instead of 0.0035; the ELR-40's own round is 0.002). On this build the ELR-40 with an Extended barrel is the only rifle past 1,200 m.

## 3. How this matches the in-game records

![Distance against time for the M2010 ESR on three builds](img/chart-reach-by-build.png)

We checked the model against Virtual Projectile's video descriptions ([sources](SOURCES.md)), using the values that were live when each shot was made:

- **1,935 m (M2010 ESR, 29 Oct 2025).** Before update 1.3.3.0 the M2010 fired at 800 m/s (1,000 m/s with Extended) and Match drag was half today's. With a 6 s lifetime the model's limit is about 1,946 m (1,943 m for a same-height target). That fits the shot and the ceiling the description states. Without the lifetime the same model would allow about 2,900 m, so the records are good evidence that the 6 s cut-off is real. Only the Extended barrel with Long-Range ammo gets that far in the model.
- **"~1,245 m" after the June 2026 update.** On build 2.1.1.0 the model gives 1,255–1,259 m for the M2010 (Extended, Long-Range).
- **VSSM 303 m/s** (his 406 m VSSM video). That was the file value on build 1.4.2.5; from 1.4.3.0 it is 321 m/s.

## 4. Patch history for long-range rifles

![Longest possible sniper shot, patch by patch](img/chart-reach-history.png)

| When | What changed for long range | Best reach (Extended + Long-Range) |
|---|---|---|
| Launch to June 2026 | M2010 / Mini Scout 800 m/s, SV-98 / PSR 720 m/s, L115 703 m/s\*; drag 0.0025, Match 0.001 | M2010 ~1,946 m |
| June 2026, update 1.3.3.0 | Velocities cut (M2010 / Mini Scout 760, SV-98 / PSR 680); drag +40 % (0.0035), Match drag doubled (0.002) | M2010 1,259 m |
| Update 1.4.3.0 | VSSM 303 → 321 m/s | (VSSM only) |
| Season 5, update 2.1.1.0 | ELR-40 added: 789 m/s, own round with 0.002 drag | ELR-40 1,276 m |
| 10 Nov 2026, update 2.1.2.0 | Match drag 0.002 → 0.0025 on every Match round except the ELR-40's | M2010 1,090 m; ELR-40 still 1,276 m |
| 26 Nov and 8 Dec 2026 (2.1.2.5, 2.1.3.0) | No change to sniper velocity, drag or lifetime | – |

Lifetimes (6 s for snipers, 7 s for the VSSM) are the same on every build we have.
Launch values come from EA's 1.3.3.0 patch notes; everything from 1.4.2.5 on is read from the game files.
\*EA lists the L115 at 703 → 664 m/s, but the game files hold 742 m/s from 1.4.2.5 on, so the L115's launch figure is uncertain.

## 5. The flight model (for a ballistics calculator)

Drag slows the bullet in proportion to its speed squared, `dv/dt = −k·v²`, with gravity 9.81 m/s² straight down. For a near-level shot with muzzle velocity `v0` and drag `k`:

| Quantity | Formula |
|---|---|
| Speed at distance `x` | `v(x) = v0 · e^(−k·x)` |
| Time to reach distance `x` | `t(x) = (e^(k·x) − 1) / (k·v0)` |
| Max distance for lifetime `T` | `d = ln(1 + k·v0·T) / k` |

For steep shots, integrate `dv/dt = g − k·|v|·v` as a vector; the level formulas are within a few metres at normal sniper angles.

Example: M2010 ESR, Long-Range, Extended barrel (`v0` = 950 m/s, `k` = 0.0025). The bullet takes 4.7 s to reach 1,000 m and arrives at 78 m/s. Its lifetime ends at 1,090 m.

## 6. The files

**[`data/bf6-bullet-lifetime-and-max-distance.csv`](data/bf6-bullet-lifetime-and-max-distance.csv)** has one row per weapon and ammo type (366 rows):

| Column | Meaning |
|---|---|
| Weapon, Class, Ammo | In-game names |
| Projectile file | The game file the shot uses; ammo types that share a file fly identically |
| Bullet lifetime (s) | From the game files |
| Basic barrel / Fastest barrel | The barrel each velocity column uses (fastest = Extended or Heavy Extended, +25 %) |
| Muzzle velocity (m/s) | Including ammo effects such as subsonic |
| Max distance before bullet disappears (m) | `ln(1 + k·v0·T) / k`, level flight |
| Damage falloff ends at (m) | Beyond this, damage no longer drops |
| Drag k (per m), Gravity (m/s²) | Game-file values |

**[`data/projectile-lifetime-all.csv`](data/projectile-lifetime-all.csv)** lists the lifetime for all 95 projectile files, including ones no player weapon uses.

**More data and how it was made**

| File | Contents |
|---|---|
| [`data/projectile-lifetime-2.1.3.0.json`](data/projectile-lifetime-2.1.3.0.json) | Raw TimeToLive per projectile file on 2.1.3.0 (one value per object in the file) |
| [`data/sniper-history.json`](data/sniper-history.json) | Sniper velocity, drag and lifetime per build (1.4.2.5, 2.1.1.0, 2.1.3.0), read from the game files |
| [`data/history-reach.json`](data/history-reach.json) | Best reach per rifle and period, as used in section 4 |
| [`tools/build-table.mjs`](tools/build-table.mjs) | Writes the 366-row CSV from the site's `data/` and `sim/` (`python scripts/setup-site-links.py` links them in) |
| [`tools/history-reach.py`](tools/history-reach.py) | Writes `history-reach.json` |
| [`tools/charts.mjs`](tools/charts.mjs), [`tools/chart3.mjs`](tools/chart3.mjs) | Write the SVG charts in `img/` (PNGs are headless-Chrome renders of them) |
| [`tools/read_pd_213.py`](tools/read_pd_213.py) | Reads TimeToLive from a raw 2.1.3.0 capture (needs the game files) |

## 7. How sure we are

- **Read from the game files and checked against the raw bytes:** lifetimes, drag, velocities, gravity, and which projectile each weapon and ammo fires.
- **Flight formula:** from game code posted by the community. Virtual Projectile's records are the best in-game check we have, and they fit within 0.5–1 %.
- **Before 1.3.3.0:** from EA's patch notes, not files.
- **Attachments:** barrels and ammo that change velocity are modelled as the game files state; no other attachment is known to change flight.
