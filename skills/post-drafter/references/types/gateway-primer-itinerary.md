# Drafter notes — gateway-primer-itinerary


The post follows the brief's section list strictly. The hook section establishes the trip-leg framing AND the inspiration anchor (per the "Inspire before you instruct" rule above). "Why {city} as a gateway" earns the gateway designation with concrete pricing context, airport accessibility, and onward-connection options. Day-by-day sections each open with a 40-word answer block summarizing the day's shape, then 2–4 anchor recommendations per slot, formatted for mobile readability (see below). "Onward connection" is the gateway payoff and reinforces the Treverra hook.

**Mobile readability requirements for itinerary day sections.** Itinerary posts are dense with logistical detail (hours, costs, transit). Without intentional structure, this becomes a wall of text on mobile that fights both readability and editorial voice. Each day section must follow this structure:

1. **40-word answer block opener** (already required) — what the day is about and why it has the shape it does. Atmospheric where possible, not just structural.

2. **Anchor walk-through in shorter paragraphs** — 2–3 sentences each, not 5–7. Bold the named places consistently (every place name, every neighborhood, every landmark). Each anchor's prose focuses on *what makes it worth the time* — atmosphere, editorial logic, why this and not the alternative — NOT on transit details. The prose's job is to make the day feel real.

3. **Quick reference block trailing the day** — a compact, scannable subsection at the end of each day with all the operational details extracted from the prose. Format:

```markdown
**Quick reference**
- *São Bento azulejos:* Free, 24-hour access. Best before 10 a.m.
- *Clérigos Tower:* €5 Night Pass (7–11 p.m. seasonal) or €10 day. 240 spiral steps.
- *Bonfim/Cedofeita lunch:* 15–20 min walk from Aliados.
- *Bolhão Market:* Mon–Sat, 8 a.m.–8 p.m. Closed Sun. Free.
- *Dom Luís Bridge sunset:* Free, walk lower deck across, return upper deck.
```

This separates the prose's job (atmosphere, editorial logic, reasons to care) from the reference's job (logistics, when/where/how-much). Both are present. Neither is buried in the other. On mobile, the reader reads the prose for inspiration and scans the reference block for planning.

The Quick reference block is mandatory for each day section in itinerary posts. Format consistently across all three days.

**Image placement within itinerary sections.** Hero image lives in frontmatter `hero_image_marker:` — NOT in any body section. Section-break body markers (`[IMAGE: section-break Day N — ...]`) go between the day's H2 and the opening 40-word answer block (or between the answer block and the first anchor's prose, drafter's choice based on flow). Do NOT insert image markers inside the Quick reference block — the reference is for scanning; images break scanning rhythm.

FlightCTA placement (from the brief): one after "Why {city} as a gateway," one after "Onward connection" if the onward leg is a flight (otherwise null — train/bus connections don't get a CTA the user can't act on). **Both must use paired form** (`<FlightCTA from="..." to="..." ></FlightCTA>`); self-closing breaks rendering silently.

Citation density: light. Cite factual claims, not editorial ones. The Quick reference block carries most of the factual claims, which means most citations live in the reference, not the prose.
