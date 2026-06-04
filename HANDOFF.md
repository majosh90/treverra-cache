# Treverra — Project Handoff

> Living state doc. The first thing any new thread should read. Update the "Current state" and "Start here" sections at the end of a working session so the next thread picks up cleanly.
> **Last updated:** 2026-06-01 (structure reorg).

> **⚠️ Structure reorg (2026-06-01).** Folders standardized to the canonical layout: `skills/` (one current skill per subfolder), `outputs/` (per-destination `outputs/<City>/`), `tools/import-post/` (the importer, moved from `Import-Post/`), `reference/` (templates, dossier format, design docs), `data/db-export/`. Three skills had path refs updated and were reinstalled: **post-import, post-publish-flow, kiwi-cache-enricher** (`Import-Post/` → `tools/import-post/`, `Outputs/` → `outputs/`). The importer needs `npm install` + its `.env` in `tools/import-post/`. **Historical session logs below predate the reorg** — old `Import-Post/`, `drafts/`, `skills-rebuild/`, `Outputs/<City>/` references now map to the canonical folders above.

## What this project is

Treverra is a travel-blog **post-generation pipeline**: research a destination → plan posts → brief → draft → polish images → QA → import to the database as a draft → admin publishes. Output is SEO-oriented "gateway" travel posts (a city framed as a cheap way into a region) plus satellite day/weekend excursion posts.

**Folder:** `/Users/jma/Documents/Claude/Treverra`

## Pipeline (skills, in order)

`destination-researcher` (hubs) or `satellite-researcher` (towns near a hub) → `editorial-planner` → `post-brief-builder` → `post-drafter` → `post-polisher` → `post-qa-reviewer` → `post-import`. The `post-publish-flow` skill orchestrates QA + import. `kiwi-cache-enricher` fills the flight-price cache. All skills survived the reset and are installed.

## Where things live

- `reference/treverra_content_templates_v2.1.md` — the rules document every skill consults. **Reconstructed after the reset — spot-check against published posts.**
- `reference/research/destination_research_dossier_template.md` — dossier input format.
- `outputs/<City>/` — **the per-destination working-folder convention** (dossier + brief + polished draft + QA report together). E.g. `outputs/Porto/`. Create one per destination as you work.
- `data/db-export/posts/*.md` — the 8 published posts, exported verbatim from the database.
- `tools/import-post/import-post.js` — the importer. `package.json`, `.env.example`, README alongside; run `npm install` once and keep `.env` here.
- `skills/` — the current pipeline skills (one per subfolder), including the 3 project-rebuilt ones (post-import, post-publish-flow, kiwi-cache-enricher).

## Database (Supabase)

- `treverra-dev` — ACTIVE, project ref `cxqcdjbuxetwecztmkxe`. The only target the import skill writes to. 8 posts live here.
- `treverra-prod` — INACTIVE, ref `nzbykztosjmemkosgokq`. Prod imports are manual from Terminal; reactivate before use.

## Connectors this project uses

Supabase (treverra-dev), Google Drive (backups), Kiwi.com (flight cache via `kiwi-cache-enricher`). Pre-approve these once so threads don't stall on permissions.

## Current state (2026-05-30, end of verification thread)

Restored from Supabase + Drive after a factory reset. Environment verified end-to-end:
- **Importer:** ✓ runnable. `npm install` done; `.env` created with the dev service-role key + `IMPORT_CREATED_BY`. A dry-run smoke test passed all 7 validation steps, connected to `treverra-dev`, validated OPO against `airports`, and ran the slug check (found the live Porto post) — no writes. (`.env` is git-ignored and excluded from the Drive backup.)
- **Templates:** ✓ spot-checked against all 8 posts. Length floors and FAQ counts all consistent; body contract (no `# H1`, no `## FAQ`, paired shortcodes) holds. One drift fixed: `world-class` downgraded from hard cliché ban to "allowed at most once per post" (matched two published itineraries). Note: DB exports carry only stored columns — the full §13 draft frontmatter contract can only be checked against a polished draft, not the exports.
- **Skills:** ✓ the installed `post-import` / `post-publish-flow` / `kiwi-cache-enricher` already point at the new `/Users/jma/Documents/Claude/Treverra/` path with zero stale refs. The corrected versions are live.

Month-end Drive backup scheduled.

## Current state (2026-06-02, Dublin research)

Started the first real end-to-end run on a new destination: **Dublin**. `destination-researcher` produced `outputs/Dublin/dublin_research_dossier.md` (all 11 sections; ~5,700 words). IATA inferred as DUB (unambiguous). Verified clean against templates v2.1 hard rules: cliché filter clear, honest-pricing phrasing clear, "world-class" down to one allowed use. Distinctive Dublin angles surfaced: (a) US Preclearance + Aer Lingus one-stop-into-Europe as the gateway payoff, and (b) Ireland is non-Schengen so **ETIAS does not apply to entering Ireland** (only to onward Schengen legs) — both queued as treverra-promote-eligible angles in §11. Open verification items live in §11 (USD/EUR rate not freshly sourced; Dublin city-proper population; a few attraction prices; Killarney rail frequency; Holyhead ferry fares). Templates v2.1 looked consistent this run — no drift flagged.

Then ran `editorial-planner` on the dossier → `outputs/Dublin/dublin_cards.md`: **8 cards** (2 itineraries, 3 single-dest listicles, 1 multi-dest listicle stub, 1 definitional + 1 comparative treverra-promote), normal range, no count flags. Cards 06/07/08 carry dossier dependencies (more gateway dossiers / concept dossier / London dossier) — Porto dossier already partially unblocks 06/07. Two promote angles (Aer Lingus+preclearance hub, ETIAS-Ireland-exception) held in the not-commission-ready appendix. Cards default `direction_status: skill_drafted` — **awaiting reviewer approval before brief-builder.**

Card 01 approved and run through `post-brief-builder` → `outputs/Dublin/3-days-in-dublin-gateway-itinerary_brief.md` (gateway-primer-itinerary, 1800 floor, 6 FAQs seeded). Onward leg is rail (Galway/Cork/Belfast) so `flight_cta_onward: null` — one entry FlightCTA only. Brief `direction_status: skill_drafted` — awaiting reviewer approval before drafter. Brief carries the dossier §11 verification items forward as warnings.

Brief approved (with a light-touch Europe aside added to the onward section) and run through `post-drafter` → `outputs/Dublin/3-days-in-dublin-gateway-itinerary_draft.md` + `_drafter_metadata.md` sidecar. Body prose 1,824 words (clears 1,800 floor; Quick-reference blocks excluded). Verified clean: cliché filter, honest-pricing, Rule A pipeline vocab, no body H1/FAQ/hero, one paired entry FlightCTA (`to="DUB"`), no onward CTA (rail leg), 3 section-break image markers + hero marker in frontmatter, 6 frontmatter FAQs. Draft still has image markers unresolved (hero + 3 body) and needs polishing.

Ran `post-polisher` → `outputs/Dublin/3-days-in-dublin-gateway-itinerary_draft_polished.md`. Hero marker resolved to frontmatter slots (url/og/alt/caption/credit, all TODO/TBD); 3 body markers → paired `<Figure>` tags (width=normal, src=TODO, credit="Photo: TBD"). Pre-polish fix: Day 1 section-break image was repointed from the Long Room (duplicated the hero) to Merrion Square Georgian doorways (§9 Required #4), matching Day 1 prose. All polisher hard rules pass; body prose byte-identical. Image URLs/credits still empty (hero + 3 body + og).

Ran `treverra-image-sourcer` (FIRST USE) — image slots in the polished draft are now filled: hero + og (Hanna May/Unsplash, Trinity Long Room), Day 1 doors (Ben Prater/Pexels), Day 2 Kilmainham (Estella/Pexels), Day 3 Howth (Sylvia Szekely/Unsplash). Zero TODO/Photo:TBD remain. Picks made by Josh from a generated contact sheet (`outputs/Dublin/dublin_image_options.html`).

### treverra-image-sourcer — first-run issues (Josh asked to log these)
1. **No API keys in the Cowork sandbox.** Script looks in env vars, `.env` beside script (read-only, ships keyless), and canonical `/Users/jma/Documents/Claude/cowork/toolbox/treverra-image-sourcer/.env` — the last is OUTSIDE the mounted `Treverra` folder so the sandbox can't read it. Workaround used: pass keys inline as env vars (script checks `process.env` first), session-only, not saved. Fix idea: keep a copy of the `.env` inside the mounted Treverra tree, or document the env-var path for Cowork runs.
2. **Auto-query over-specifies → Unsplash returns 0.** The query builder prepends the city AND keeps city tokens from alt text (duplicate "dublin") plus narrow words ("oak"), so Unsplash returned nothing for all 4 slots and every candidate was Pexels. Re-querying with clean terms ("Trinity College Long Room Dublin", etc.) returned balanced Unsplash+Pexels. Fix idea: dedupe the city token, trim query length, add a `--query` override.
3. **Pexels returns HTTP 200 to a dummy key** in a reachability probe; script only checks `r.ok`, so a bad Pexels key surfaces as empty results, not a clear auth error. Minor.
4. **Thumbnails can't render in the visualize widget** (CSP allowlist excludes images.unsplash.com / images.pexels.com). Worked around with a standalone HTML contact sheet via present_files — not a skill bug, a Cowork constraint to remember for the picking step.
5. **Stale polisher report after fill.** After `--apply` filled the real slots, the polisher report HTML comment still said `hero_image_url="TODO"` / `Photo: TBD` in its action list — a naive QA grep for those strings would false-positive. Manually updated the comment. Fix idea: image-sourcer (or polisher) should refresh/strip the report's action items post-fill, or QA should ignore HTML comments.

Ran `post-qa-reviewer` → `outputs/Dublin/3-days-in-dublin-gateway-itinerary_qa_report.md`. Gate flagged check 4.4 (Day 3 = 21 / Practical notes = 24 words below the 25-word answer-block floor) + a 6.12 false positive. **Admin review (Josh, 2026-06-02): accepted the short openers as an editorial choice** → 4.4 overridden to pass. **Revised verdict: pass-with-warnings.** One open warning (5.5): verify the §11-flagged Book of Kells / Guinness prices before publish.

**QA gate script bug — written up for handoff:** `qa-gate-brief-meta-bug-handoff.md` (project root). `qa_programmatic_gate_v2.py` is run with the draft path only and uses a hardcoded Porto fixture (`OPO`/`LIS`, Porto forbidden phrases, fixture floor/CTA/multi-dest) instead of parsing the real brief — so checks 6.12, 4.7, 4.1, 4.9, 4.11 validate against Porto. 6.12 false-failed visibly; the others passed coincidentally on Dublin. Fix: add a `--brief` arg + parse the brief into `brief_meta` (full patch in the note). Verified manually: 6.12 passes against the real brief (`DUB`).

Ran `post-import` → landed in **treverra-dev** as a draft. Dry-run first (7/7 validation, no slug conflict), then real write. **Post ID `2c4a9c59-808c-4d41-9b99-f38422a2dd8a`**, slug `3-days-in-dublin-gateway-itinerary`, status draft, action: inserted new post. Admin link `/admin/posts/2c4a9c59-808c-4d41-9b99-f38422a2dd8a`. **This completes the first full end-to-end run of the rebuilt pipeline** (research → planner → brief → drafter → polisher → image-sourcer → QA → import).

## Current state (2026-06-02, Paris/ORY research)

Ran `destination-researcher` for **Paris, anchored to Orly (ORY)** per Josh's instruction → `outputs/Paris/paris_research_dossier.md` (all 11 sections; ~6,070 words). IATA supplied (ORY), so no inference/multi-airport abort. Verified clean against templates v2.1 hard rules: cliché filter clear, honest-pricing phrasings clear, no `world-class`/`breathtaking`.

Distinctive (and deliberately *narrow*) gateway thesis: **Paris is the famous/expensive city, not a value gateway — so the argument is airport-level, not city-level.** It rests on three current, well-sourced facts: (a) **Air France ended all Orly flights on 29 March 2026** and **Transavia took over**, making ORY structurally a low-cost hub (cheap onward to southern France / Iberia / Morocco — Nice/Toulouse from €38); (b) **French Bee** flies low-cost transatlantic NYC(EWR)/SFO straight into ORY (one-ways seen from ~$233, Apr 2026); (c) **Metro Line 14** runs ORY→Châtelet in ~25 min (opened June 2024), closer than CDG. Three treverra-promote angles queued in §11 (French Bee low-cost long-haul; Orly-as-onward-hub via Transavia; sub-€30 French rail/Ouigo).

Open verification items in §10/§11: **ETIAS fee is contested (€7 vs €20 — flag a `warning`)**; USD/EUR rate not freshly pulled (`warning`); several load-bearing facts are recent/fast-moving (Air France exit, Line 14, Notre-Dame Dec-2024 reopening) — frame "as of 2026". Not first-in-cluster — Porto/Dublin dossiers exist and the Porto dossier already lists Paris as an onward hop, so reciprocal links noted in §8. Templates v2.1 looked consistent — no drift flagged.

Then ran `editorial-planner` on the dossier → `outputs/Paris/paris_cards.md`: **8 cards** (2 itineraries, 3 single-dest listicles, 1 multi-dest listicle stub, 1 comparative + 1 definitional treverra-promote), normal range, no count flag. Distinctive set leans on the airport-level thesis — Card 04 ("6 reasons to fly Orly not CDG", listicle) and Card 07 ("Orly vs CDG", comparative promote) are the standouts but argue **adjacent theses** → planner-level `warning` flag 1 recommends the reviewer divide labor or collapse before commissioning both. Other flags: §1/§7 section-load imbalance (local-grain §3 anchors under-used by the promote cards); strategic concept-dossier opportunity (Card 08 + appendix angles). Card 05 (day trips) carries a `warning` — dossier supports ~3 day trips, not a full 5. Card 06 (multi-dest stub) needs Porto/Dublin posts published first. Three promote angles (French Bee low-cost long-haul, Orly-onward-hub via Transavia, French-rail decoding) held in the not-commission-ready appendix, mirroring dossier §11. Cards default `direction_status: skill_drafted` — **awaiting reviewer approval before `post-brief-builder`.**

Approved **Cards 01 and 07** (status flipped to `reviewer_approved` in `paris_cards.md`) and ran each through `post-brief-builder` → `post-drafter`:

- **Card 01 — `3-days-in-paris-via-orly`** (gateway-primer-itinerary). Brief + `_draft.md` + `_drafter_metadata.md`. Body ~1,847 words (clears 1,800 floor). One entry FlightCTA `to="ORY"`; onward leg south is **rail-primary (TGV from central Paris) → `flight_cta_onward: null`**, so a single CTA (mirrors the Dublin pattern). Hero marker in frontmatter + 3 section-break body markers; 6 FAQs. Verified clean: cliché filter, honest-pricing, Rule A pipeline vocab, paired FlightCTA, no body H1/FAQ. Day flow: D1 Orly arrival + Île de la Cité/Marais; D2 d'Orsay + Canal St-Martin/Belleville + view-with-tower; D3 Versailles (or Montmartre+Marmottan) then point south.
- **Card 07 — `orly-vs-cdg-value-trip`** (treverra-promote, comparative). Brief + `_draft.md` + `_drafter_metadata.md`. Body ~1,825 words (clears 1,800 floor). Symmetric Orly/CDG case → concrete recommendation (Orly for the value traveler whose route serves it; CDG for route choice / specific nonstops / premium). One paired `<FlightCTA to="ORY">` after the recommendation (flagged in sidecar — promote CTA placement isn't fixed in templates; QA tolerance noted). High citation density per the promote rule. 6 FAQs. Self-contained — no peer dossier needed (both sides argued from the Paris dossier).

Both drafts carry the dossier's open warnings forward (ETIAS fee €7-vs-€20 hedged, not quoted; USD/EUR rate kept out of conversion math; fast-moving facts framed "as of 2026"). Cards 02–06 and 08 remain `skill_drafted` in `paris_cards.md`.

Then ran `post-polisher` on both → `_draft_polished.md` for each. Card 01: hero marker resolved to frontmatter slots (url/og/alt/caption/credit, all TODO/Photo:TBD), 3 body markers → paired `<Figure>` tags (width=normal, src=TODO, credit="Photo: TBD"); §9 anchoring — Day 1→Required #2 (Seine/Île de la Cité), Day 2→Required #3 (Canal St-Martin), Day 3 (Versailles) no §9 match, caption from depiction. Card 07 (promote): hero resolved; **0 body figures** (no body markers emitted). All polisher hard rules pass on both — no `[IMAGE:` left, no marker fields in frontmatter, 5 hero slots each, paired Figures only, **body prose byte-identical to the drafts** (verified programmatically), FlightCTAs intact. Polisher report comment carries the §9 avoid-list as a reviewer reminder. **Image URLs/credits still empty (hero + 3 body on Card 01; hero on Card 07).**

Then ran `treverra-image-sourcer` on both polished drafts — image slots are now filled (Josh picked from generated contact sheets). **Card 01:** hero+og = Louis Paulin/Unsplash (Paris metro, the Orly Line 14 concept), Day 1 = Léonard Cotte/Unsplash (Seine/Île de la Cité), Day 2 = Alejandro Aznar/Pexels (Canal Saint-Martin), Day 3 = Tharun Thejus/Unsplash (Versailles). **Card 07:** hero+og = Louis Paulin/Unsplash (same metro shot Josh chose). Zero TODO/Photo:TBD remain outside comments on either; polisher reports reconciled to "all filled." Unsplash download endpoints pinged per terms on apply. Contact sheets + candidate JSON kept in `outputs/Paris/` (`card01_image-candidates.html`, `card07_image-candidates.html`, `.card0{1,7}_candidates.json`).

**image-sourcer env fix confirmed working:** the Dublin issue #1 (no API keys in sandbox) is resolved — a keyed `.env` now lives *inside* the mounted tree at `skills/treverra-image-sourcer/.env`, sourced inline (keys never printed). Dublin issue #2 (auto-query over-specifies → mangled terms like "roport") still present but candidates came back usable; re-queried the hero with clean terms (`--query --slot hero`). Minor tooling note: the script writes a fixed `_image-candidates.html`, so running two drafts in the same folder collides — copied each to a draft-specific name as a workaround.

Then ran `post-qa-reviewer` on both image-filled drafts → `_qa_report.md` for each. **Both verdicts: pass-with-warnings (0 fails).**

First gate pass surfaced mechanical fails, all corrected by admin and re-run clean (draft + brief kept in sync):
- **Card 01:** 4.12 `sub_shape: null` → `standard` (itinerary sub_shape must be non-empty); 4.4 "Practical notes" opener expanded 20→39 words; restored the 7th FAQ (safety) to match the brief's faqs_seed (6.5). Final: 0 fails, **1 warning** (5.5 — Rue des Rosiers falafel detail not in dossier).
- **Card 07:** 4.4 — four H2 openers ("The two Paris airports," "The case for Orly," "What we recommend," "Practical notes") expanded to 30–40 words. Final: 0 fails, **2 warnings** (5.5 — CDG general-aviation facts like "France's busiest"/SkyTeam/US-city list not dossier-traceable; 6.10 — primary keyword "orly vs cdg" not verbatim in title/opening, only in slug+meta).

**QA-gate bug note (Dublin handoff) does NOT bite this run:** the installed `qa_programmatic_gate_v2.py` supports and parses `--brief`; ran both with `--brief` and confirmed it checked the real Paris brief (ORY, real forbidden phrases, real floor) — no Porto-fixture fallback. The Dublin bug was running *without* `--brief`.

Both pass the `post-publish-flow` gate threshold (0 fails AND <3 warnings).

Then ran `post-import` (Josh approved) → **both landed in `treverra-dev` as drafts.** Two-pass each (dry-run, then `--yes` real write); 7/7 validation, no slug conflicts, both `inserted new post`:
- **Card 01** `3-days-in-paris-via-orly` → Post ID **`beea5a80-cddc-43c5-9d70-43ee0c363a67`**, status draft. Admin: `/admin/posts/beea5a80-cddc-43c5-9d70-43ee0c363a67`.
- **Card 07** `orly-vs-cdg-value-trip` → Post ID **`f9d98367-0983-439b-a9f4-d866b12c6dd1`**, status draft. Admin: `/admin/posts/f9d98367-0983-439b-a9f4-d866b12c6dd1`.

**This completes a two-post end-to-end run for Paris/ORY** (research → planner → brief → drafter → polisher → image-sourcer → QA → import), the first multi-card run of the rebuilt pipeline. The importer (`tools/import-post/`) was confirmed working from the sandbox: `node_modules` + `.env` present in the mounted tree, network to treverra-dev reachable, JWT-redaction pass applied to all relayed output.

## Open gaps — start here (Paris)

1. **Admin: review both Paris drafts in `/admin/posts/{id}` and Publish when ready.** Before publishing, resolve the open QA warnings (in the `_qa_report.md` files): (a) Card 07's CDG general-aviation facts (France's-busiest / SkyTeam / US-city list / three terminals) — accurate but not dossier-sourced; (b) Card 01's "Rue des Rosiers falafel" detail (not in dossier); (c) the §11 items carried through both posts — ETIAS fee (hedged, never quoted), USD/EUR rate, dated 2026 fares; (d) confirm the chosen images render. Prod stays a manual Terminal import — never automate.
2. **Card 07 SEO nit (6.10):** primary keyword "orly vs cdg" appears only in slug + meta, not verbatim in the title/opening (title spells out "Orly vs. Charles de Gaulle"). Optional admin tweak.
3. **Cards 02–06 and 08** in `paris_cards.md` remain `skill_drafted` if you want to run more through the pipeline (Card 04 reasons-listicle overlaps Card 07 — see planner flag 1; Card 05 day-trips needs 2 more day trips researched; Card 06 multi-dest needs Porto/Dublin posts published first).

## Open gaps — start here

1. **Admin: verify §11 prices, then Publish.** Before clicking Publish on the Dublin draft in `/admin/posts/2c4a9c59-...`, confirm the Book of Kells (~€18–26) and Guinness Storehouse (€26–36) prices (the open QA 5.5 warning) and eyeball the chosen images render well. Prod is still a manual Terminal import — never automated.
2. **Hand off the QA-gate bug** (`qa-gate-brief-meta-bug-handoff.md`) to the skill maintainer; until fixed, treat gate checks 6.12/4.7/4.1/4.9/4.11 as needing a manual cross-check against the real brief on non-Porto posts.
3. **First-run skill notes captured** above (treverra-image-sourcer keys/query issues; QA-gate hardcoded-fixture bug) — fold into skill fixes when convenient.
4. **More Dublin posts available:** cards 02–08 in `outputs/Dublin/dublin_cards.md` remain `skill_drafted` if you want to run another through the pipeline.
2. **Other Dublin cards (02–08) remain `skill_drafted`** in `dublin_cards.md` — approve and brief as desired. Cards 06/07 partially unblocked by the existing Porto dossier; 08 needs a London dossier.
2. **Use the `outputs/<City>/` layout** as you go — keep each destination's dossier + brief + polished draft + QA report together. `outputs/Porto/` already exists from the reorg; create others on first use.
3. *(Deferred)* The restored Porto draft (now `outputs/Porto/3-days-porto-portugal-starter_draft_v2.md`) is a pre-frontmatter Drive export (`# H1` + `[IMAGE: hero]` markers, no YAML). It would need a drafter/polish pass before it could import — not blocking new work.
4. *(Optional/background)* `import_script_design_handoff_v2.md` was not recovered; not required to run the pipeline.

## Conventions & gotchas

- Import targets **dev only**; prod is a manual Terminal step that forces a project-name retype.
- Drafts must carry the frontmatter contract (`slug, title, meta_description, post_type, sub_shape, length_floor, destinations, tags, faqs, hero_image_marker`); the importer and QA both enforce it.
- FAQs live in frontmatter, never as a body `## FAQ`. No body `# H1`.
- Satellite posts use a hub-targeted FlightCTA (`to={hub_iata}`) and the Type-4 voice anchor, not the gateway hook.
- `node_modules/` and `.env` are excluded from the Drive backup (the latter holds secrets).
