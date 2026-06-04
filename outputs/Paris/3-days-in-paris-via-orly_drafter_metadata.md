# Drafter metadata — 3-days-in-paris-via-orly

- *Brief consulted:* `outputs/Paris/3-days-in-paris-via-orly_brief.md`
- *Dossier consulted:* `outputs/Paris/paris_research_dossier.md`
- *Templates consulted:* `treverra_content_templates_v2.1.md`
- *Drafter version:* `post-drafter v1.2`
- *Drafted:* `2026-06-02`
- *Drafter-flagged concerns:*

1. **ETIAS fee deliberately not quoted.** The dossier flagged the fee as contested (€7 vs €20) and the brief asked drafter to hedge. The ETIAS FAQ and body avoid committing to a figure or a date and point readers to the official EU site. Reviewer should confirm this hedge is acceptable rather than wanting a specific number at publish.
2. **Currency figure omitted from body.** The dossier's USD/EUR rate wasn't freshly pulled (§11 warning), so the draft keeps currency mentions to euro fares only and avoids USD-conversion math beyond the transatlantic fares (which are quoted in USD as searched). No conversion claims to verify.
3. **Pricing is point-in-time.** French Bee (~$233, Apr 2026), Transavia (€38/€45), TGV/Ouigo (€19+), and the round-trip bands are all dated snapshots framed with "from"/"recent" language. All will age — standard for this content, flagged for the admin's pre-publish check.
4. **Onward leg is rail-primary → single FlightCTA.** Per the brief, the onward south leg is framed rail-first (TGV from central Paris), so there is one entry CTA (`to="ORY"`) and no onward CTA, consistent with `flight_cta_onward: null`. The Transavia-from-Orly flight option is mentioned but not given a CTA the reader would act on mid-trip.
5. **"sub_shape: null" matches the brief.** Per templates §1, the itinerary sub-shape is "standard (null)"; drafter used `null` to agree with the brief YAML. If QA expects the literal `standard`, this is a brief/draft convention call, not a content error.
