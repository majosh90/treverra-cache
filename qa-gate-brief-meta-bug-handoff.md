# Handoff: QA gate script validates against a hardcoded Porto fixture, not the real brief

**Found:** 2026-06-02, during the first end-to-end pipeline run on the Dublin post.
**Component:** `post-qa-reviewer` skill → `scripts/qa_programmatic_gate_v2.py`
**Severity:** High (silent false-confirmations on every non-Porto post; one visible false-fail).
**Status:** Not fixed (installed skill is read-only in the Cowork sandbox). This note is for the skill maintainer.

## Symptom

Running the programmatic gate on the Dublin draft, check **6.12 (destinations primary-first)** reported:

```
"6.12 Destinations primary-first": fail
evidence: brief primary: 'OPO'; frontmatter destinations: ['DUB']
findings: destinations[0]='DUB' but brief primary='OPO' ...
         brief's related_destinations missing from frontmatter: ['LIS'] ...
         frontmatter contains destinations not in brief: ['DUB']
```

`OPO`/`LIS` are Porto values. The Dublin draft is correct (`destinations[0] = DUB`, matching the real brief's `destination_iata: DUB`). So 6.12 is a **false positive**.

## Root cause

The gate is invoked with the draft path only:

```
python3 scripts/qa_programmatic_gate_v2.py <draft_path>
```

It never receives the brief. The `__main__` block hardcodes a Porto fixture and passes it to the gate:

```python
# ~line 1882
porto_brief_meta = {
    ...
    "forbidden_phrases": BRIEF_FORBIDDEN_PHRASES,   # Porto: "underrated", "off the beaten path", "designed by Eiffel"
    "destination_iata": "OPO",
    "related_destinations": ["LIS"],
    ...
}
draft_path = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/qa-test/porto_draft_v2.md"
results = run_programmatic_gate(draft_path, porto_brief_meta)
```

`BRIEF_FORBIDDEN_PHRASES` (~line 118) carries the same hardcoded comment: *"In production these come from parsing the brief; hardcoded here for the test."* The test fixture was never replaced with real brief parsing.

The check function itself is fine — `check_6_12_destinations_primary_first(frontmatter, brief_meta)` is correctly parameterized. Only the CLI driver is wrong.

## Scope — 6.12 is the visible tip; four more checks are silently affected

Because `run_programmatic_gate` pulls all brief-derived values from the Porto fixture, these checks validate the wrong contract on any non-Porto post:

| Check | Fixture value used | Risk on non-Porto posts |
|---|---|---|
| 6.12 destinations primary-first | `destination_iata: "OPO"`, `related: ["LIS"]` | **Visible false-fail** whenever primary ≠ OPO |
| 4.7 brief-forbidden phrases | Porto phrases ("underrated", "designed by Eiffel"…) | **Silent miss** — never checks the post's own brief notes-for-drafter; Dublin passed only because the Porto phrases happened to be absent |
| 4.1 length floor | Porto fixture floor (1800) | Silent false-confirm if a post's real floor differs (1400 listicles, 1200 promote) |
| 4.9 FlightCTA expected count | Porto fixture count | Silent false-confirm/fail if the post's CTA count differs |
| 4.11 multi-destination required | Porto fixture flag | Silent miss on real multi-destination listicles |

On the Dublin post these four happened to pass coincidentally (floor 1800 matches; one entry CTA matches; not multi-dest; Porto phrases absent), so only 6.12 surfaced. A post with a different floor, CTA count, or its own forbidden phrases would get a false result with no signal.

## Proposed fix

Make the gate parse the real brief instead of using the fixture. The check functions need no changes.

1. **Add a `--brief` argument** (and keep `--draft`/positional draft for back-compat):

   ```python
   import argparse, yaml

   def parse_brief_meta(brief_path):
       raw = open(brief_path, encoding="utf-8").read()
       m = re.search(r"```ya?ml\s*(.*?)```", raw, re.DOTALL)   # brief's fenced YAML block
       b = yaml.safe_load(m.group(1))
       notes = extract_notes_forbidden_phrases(raw)            # parse "Notes for drafter" bullets
       return {
           "pipeline_stage": "publish-ready",
           "post_type": b.get("post_type"),
           "sub_shape": b.get("sub_shape"),
           "length_floor": b.get("length_floor"),
           "forbidden_phrases": notes,
           "destination_iata": b.get("destination_iata"),
           "related_destinations": b.get("related_destinations") or [],
           "expected_flight_cta_count": derive_cta_count(b),   # from sections list / flight_cta_onward
           "multi_destination_required": bool(b.get("multi_destination_caveat_required")),
           "hub_anchor": b.get("hub_anchor"),                  # satellite
           "sibling_brief_slug": b.get("sibling_brief_slug"),
           "sibling_status": b.get("sibling_status"),
       }
   ```

2. **In `__main__`,** build `brief_meta` from `--brief` when supplied; fall back to `porto_brief_meta` only for the bundled self-test (and rename it `SELFTEST_BRIEF_META` to make that explicit).

3. **Update `post-qa-reviewer/SKILL.md` Step 4** invocation to pass the brief:

   ```
   python3 scripts/qa_programmatic_gate_v2.py --draft <draft_path> --brief <brief_path>
   ```

   (The SKILL already reads the brief in Step 2; the gate just needs the same path.)

4. **`forbidden_phrases` derivation:** the brief's forbidden phrases live in its "Notes for drafter" / editorial constraints, not in the YAML block. Parse those bullets, or have brief-builder emit a `forbidden_phrases:` list into the brief YAML so the gate can read it directly (cleaner — recommend this).

## Interim workaround (until fixed)

When running the gate on any non-Porto post, **treat checks 6.12, 4.7, 4.1, 4.9, and 4.11 as unreliable** and verify them manually against the real brief:
- 6.12: compare `frontmatter.destinations[0]` to the brief's `destination_iata` by hand.
- 4.7: grep the draft for the brief's actual notes-for-drafter forbidden phrases.
- 4.1 / 4.9 / 4.11: confirm the fixture's floor / CTA count / multi-dest flag happen to match this post's brief.

For the Dublin post this was done: 6.12 passes against the real brief (`DUB` = `DUB`); 4.7 Porto phrases are genuinely absent; floor/CTA/multi-dest coincidentally matched.
