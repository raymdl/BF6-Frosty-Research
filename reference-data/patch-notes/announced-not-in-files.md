# Announced changes the files did not show

EA's patch notes and the game files are sometimes one update apart, in either direction, and the later side does not
repeat it. So an announced weapon, attachment or soldier change that is not found in the files is kept here until it
is, and every update's change lists are searched for it. `scripts/frosty-update-record.py` reads this table: it lists
the hits in the update record and fails the record's check while a waiting line with a hit has not been looked at, or a
note line called "nothing stored" is missing here. Vehicle and gadget lines are not kept here: updates set them aside.

- **Announced:** the update whose notes said it, and the line or checklist row.
- **Stored now:** what the files hold instead.
- **Watch:** a pattern (Python regular expression, `\|` for "or") searched in the rows left to judge, the changed game
  logic and every other changed file, used by the site or not. Name the files or packages the change could land in.
- **Checked:** the last update in which a hit was looked at.
- **Status:** `waiting`; `arrived <update> <row>` (the files changed later); `early <update> <row>` (the files had
  changed before the note); `closed: <reason>`.

| Announced | EA said | Stored now | Watch | Checked | Status |
|---|---|---|---|---|---|
| 2.1.1.0 E2 | M39 EMR recoil decrease time exponent 0.75 to 1.1 | 1.0 in 2.1.1.0, then 0.75 | `GS_M39EMR` | 2.1.3.0 | closed: the 2.1.3.0 recoil change replaced it |
| 2.1.2.0 W7 | SVDM and M39 EMR recoil recovery tuned | Unchanged in 2.1.2.0; recoil amount and decrease exponent changed in 2.1.3.0, whose notes do not mention it | `GS_(SVDM\|M39EMR)` | 2.1.3.0 | arrived 2.1.3.0 C5, C6 |
| 2.1.2.0 A4 | Mk 24 Frangible cost corrected | Cost 20; every other weapon 15 | `MRGGA_AMO_Frangible` | 2.1.3.0 | waiting |
| 2.1.2.0 T12 | Mk 24 Underslung Mount ammunition count and reload animation | The Mk 24's launcher files, the launcher's own file and the registry rows hold no ammunition or reload change; no Mk 24 or launcher animation file changed. The shared reload tables (`1P.Wep.Stand.Reload*.CDB`) did change and are not decoded | `MRGGA.*(UBL\|UGL)\|WB_M320\|M320.*Reload` | 2.1.3.0 | waiting |
| 2.1.3.0 L23 | Aiming offset for non-Recon classes only on bolt-action sniper rifles, not DMRs | The stored penalty is on the bolt-action rifles only in every build since 1.4.2.5; no aiming value changed in the soldier, class or camera files | `SwayPenalty\|ReconTrait\|HoldBreath` | 2.1.3.0 | waiting |
| 2.1.3.0 L30 | PA-SL 2.50x no longer zooms underbarrel launchers | No value changed in the scope, launcher or zoom-button files; only two icon indexes of the scope | `PAC25\|WB_M320\|PrimaryFire_M320\|InputFilter_WeaponHas` | 2.1.3.0 | waiting |
| 2.1.3.0 L31 | L115 QD Grip Pod now has its accuracy penalty when moving while aiming | The penalty is there since 2.1.2.0, whose notes do not mention it | `L115A3` | 2.1.3.0 | early 2.1.2.0 U18 |
| 2.1.3.0 L33 | L115 Classic and QD Grip Pods no longer share mobility stats | They differ since the QD Grip Pod got that penalty in 2.1.2.0 | `L115A3` | 2.1.3.0 | early 2.1.2.0 U18 |
| 2.1.3.0 L37 | Slim Angled Grip has its intended modifiers on sniper rifles, except the M2010 ESR | Right since 2.1.2.0 on the six other sniper rifles (they selected the Full Angled package before) | `FastBOLT02` | 2.1.3.0 | early 2.1.2.0, resolved bug 1 |
| 2.1.3.0 L42 | NSW4 Single-Port Brake with some underbarrels no longer sets precision to 0 | One recoil step since 2.1.2.0; the 2.1.1.0 files also bound the sniper brake package (six more steps), as on the RSPR | `GS_Devgru` | 2.1.3.0 | early 2.1.2.0, same cause as resolved bug 19 |
| 2.1.3.0 L44 | Barrels show their player-facing names | The five NSW4 names were right in 2.1.2.5 already | `AD_Devgru_BRL` | 2.1.3.0 | early 2.1.2.5 |
