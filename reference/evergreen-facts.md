# Evergreen facts — cross-destination reference

> **Purpose.** Slow-moving facts that `destination-researcher` re-derived (and re-flagged) on *every* European run — FX rates, ETIAS status, the Schengen roster. The skill's §4 (Factual anchors) and §10/§11 should **read this file instead of searching** for these, then move on. Caching them here saves ~3–4 searches per European run and — more importantly — keeps the numbers *consistent across dossiers* (Dublin, Paris, Brussels, and Valencia each independently produced the contested "ETIAS €7 vs €20" flag; this file settles it once).
>
> **Last refreshed:** 2026-06-07 · **Refresh cadence:** monthly (scheduled task `refresh-evergreen-facts`, 1st of month).
> **Staleness guard:** if today is **>40 days** after the Last-refreshed date above, treat every figure here as stale — re-verify against the cited sources before relying on it, and surface a `warning` in the dossier's §11. FX rates in particular drift; the ETIAS launch date is moving and should be re-checked near any fall-2026 trip.
> **Scope note:** these are *defaults for North-America-origin travelers to Europe.* Non-European destinations and non-USD origins still need their own §4 research.

---

## 1. Currency / FX (USD origin)

Rates are point-in-time and for rough traveler conversion only — always frame as "≈" and dated, never as a live/guaranteed rate.

| Pair | Rate (2026-06-07) | Rule of thumb | 2026 range (context) |
|---|---|---|---|
| **USD → EUR** | 1 USD ≈ **€0.86** (1 EUR ≈ $1.16) | a €30 dinner ≈ $35 | 2026 avg ≈ €0.855; band €0.832–€0.873 |
| **USD → GBP** | 1 USD ≈ **£0.745** (1 GBP ≈ $1.34) | a £30 dinner ≈ $40 | 2026 avg ≈ £0.742; band ~£0.74–£0.75 |

**Sources:** ECB reference rate (EUR/USD ≈ 1.16, 2026-06-05 fixing) / exchange-rates.org / poundsterlinglive (USD-EUR and USD-GBP 2026 histories), checked 2026-06-07. Use the ECB reference rate as the citable anchor in dossiers.

## 2. ETIAS (visa-exempt travel authorization for Europe)

The recurring flag this file exists to settle. **As of June 2026:**

- **Status:** NOT yet live. Launch scheduled for **Q4 2026** (Oct–Dec); the exact date within Q4 is unannounced. The EU has committed to **≥6 months' advance notice** before it becomes mandatory, with a transitional grace period after launch.
- **Fee:** **€20** — *confirmed, up from the previously-stated €7.* (The €7-vs-€20 ambiguity that older dossiers flagged is resolved: cite **€20**.) **Free** for travelers **under 18 or over 70** (authorization still required, just no fee).
- **What it is:** a pre-travel online authorization for visa-exempt nationals (incl. US passport holders) entering the **30 ETIAS/Schengen-zone European countries** for short stays. Applied for online, auto-processed in most cases (often minutes), digitally linked to the passport. **Validity:** 3 years or until the passport expires, whichever comes first; multi-entry.
- **Editorial handling:** for any post that could publish before the date firms up, hedge — "ETIAS is expected in late 2026; check the official site (travel-europe.europa.eu/etias) before your trip." Do **not** quote a specific launch day.

**Source:** EU official — travel-europe.europa.eu/en/etias; corroborated by Fragomen and multiple ETIAS-tracker sites (€20 fee + Q4 2026), checked 2026-06-07.

## 3. Schengen area (entry rules backdrop)

**29 member countries (2026):** Austria, Belgium, Bulgaria, Croatia, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, Switzerland.

- **Non-EU Schengen members:** Iceland, Norway, Switzerland, Liechtenstein (the rest are EU).
- **Recent additions:** Croatia (2023); **Bulgaria & Romania** — air/sea borders opened 31 Mar 2024, **land borders 1 Jan 2025** → now fully in.
- **EU states NOT in Schengen:** **Ireland** (opt-out to keep the Common Travel Area with the UK; runs its own visa policy) and **Cyprus** (still out as of June 2026; technically ready and EU-backed for accession — May 2026 Commission report — but final Council approval pending and 2026 entry uncertain).
- **The 90/180 rule (US passports):** visa-free short stays up to **90 days within any 180-day period** across the Schengen zone; passport must be valid ≥3 months beyond planned departure.

**Gateway-relevant callouts the skill should reuse:**
- **Ireland is non-Schengen** → time in Ireland does *not* count against the Schengen 90/180 clock, and **ETIAS does not apply to entering Ireland** (only to onward Schengen legs). The UK is likewise outside Schengen (and uses its own ETA scheme — research separately if a UK destination).
- A traveler combining Ireland/UK with the continent crosses an external Schengen border — worth a line in any such itinerary.

**Source:** European Commission (home-affairs.ec.europa.eu/policies/schengen) + Schengen Area overview; Cyprus status per Commission May 2026 Schengen report coverage, checked 2026-06-07.

---

## How the skill uses this file

1. **§4 Factual anchors:** pull the USD/EUR (or USD/GBP) rate and the visa/Schengen context from here; cite the anchor sources above with the *Last-refreshed* date. Skip the FX/ETIAS/Schengen searches.
2. **§10/§11:** if the staleness guard has tripped (>40 days), flag it; otherwise no ETIAS/FX conflict reconciliation is needed — this file is the single source.
3. Anything destination-specific (a city's own currency quirks, a country outside this file's scope) is still live research.
