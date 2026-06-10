"""
post-qa-reviewer programmatic gate (v1.2).
Implements Step 4 checks 4.1 through 4.12 plus Step 6 check 6.12 against a
Treverra post draft. Headless, deterministic — no LLM calls. Output is a
structured dict.

Phase G (v1.2) changes (filename retained as v2 for stability):
- New parse_frontmatter(text) helper that splits draft into (frontmatter_dict, body).
  Uses PyYAML when available; falls back to a minimal line-by-line parser if not.
- check_4_1, 4.2, 4.3, 4.4 now operate on body (post-frontmatter-strip) instead
  of full draft text. Defensive: strips any vestigial body `# H1` or body `## FAQ`
  before running prose checks.
- check_4_10 rewritten for v1.2 hero-in-frontmatter contract. Polished-mode
  checks now require frontmatter hero URL slots (hero_image_url, og_image_url,
  hero_image_alt, hero_image_caption, hero_image_credit) and FORBID body
  width="wide" figures (the hero is no longer a body figure).
- check_4_12 expanded: now a primary contract gate, not a courtesy check.
  Required keys: slug, title, meta_description, post_type, sub_shape,
  length_floor, destinations, tags, faqs. Plus mode-aware hero field check.
- New check_6_12_destinations_primary_first: enforces Issue 6 Path B contract
  (frontmatter destinations[0] must equal brief's primary destination IATA).
- get_h1_title() superseded by get_title(frontmatter, body) which reads from
  frontmatter `title` field. Old function kept as a back-compat alias.
- split_faq_section() returns (body, "") in v1.2 (no body FAQ section).
- strip_drafter_metadata() retained as a defensive no-op (legacy drafts).

Phase F changes (preserved):
- check_4_10 dual-mode detection: draft / polished / stuck / empty.
- pipeline_stage brief_meta hint disambiguates polished vs publish-ready.
- strip_polisher_report helper strips the leading HTML-comment metadata
  block emitted by post-polisher.
- strip_figure_tags / strip_images helpers.

v1.2.1 (2026-06-09) — satellite false-positive fixes (first satellite batch surfaced these):
- 4.12: `sub_shape: null` is valid for satellite-* post types (templates contract). Only
  non-satellite types require a non-empty sub_shape.
- 4.7: now audits body prose + frontmatter faqs[].answer only — NOT the title/meta_description
  (a legit title epithet like the Ripoll portal's "Bible in stone" no longer false-fails).
- _extract_notes_forbidden_phrases: proximity rule — a quoted phrase is forbidden only when an
  avoid-cue is adjacent; phrases after a replacement cue ("use X instead") and quoted prices are
  excluded. Stops the Rule-A translation table's sanctioned replacement ("is worth two days") and
  approved-but-co-located terms from being swept into the forbidden set.

Back-compat: check_4_10_image_markers, get_h1_title aliases preserved.
"""

import re
import json
import sys
from pathlib import Path

# YAML parser — pyyaml preferred for full-fidelity frontmatter parsing.
# Falls back to a minimal parser if pyyaml is unavailable.
try:
    import yaml
    _HAS_PYYAML = True
except ImportError:
    _HAS_PYYAML = False


# ============================================================
# Constants — pulled from templates v2 hard-rule lists
# ============================================================

CLICHE_PHRASES = [
    "hidden gem", "must-see", "must-visit", "must-do",
    "off the beaten path", "bucket list",
    "instagrammable", "instagram-worthy", "world-class",
]

# Additional cliché phrases forbidden ONLY on satellite post types per
# templates v2.1.1 — the off-radar score lives in the dossier, never in the
# post body. Applied by check_4_5 when post_type is a satellite type.
SATELLITE_ONLY_CLICHE_PHRASES = [
    "secret spot", "under-the-radar", "undiscovered", "well-kept secret",
]

# Pipeline vocabulary forbidden in body prose (Rule A, templates v2.1.2,
# all post types). Hard fail on any match in body or frontmatter faqs[].answer.
# These describe HOW the post was built or its structural shape — internal
# scaffolding language, not reader-facing prose.
PIPELINE_VOCAB_FORBIDDEN = [
    "load-bearing", "load bearing",
    "day frame", "day-frame",
    "weekend frame", "weekend-frame",
    "single-day frame", "single day frame",
    "two-day frame", "2-day frame", "3-day frame", "three-day frame",
    "gateway thesis",
    "editorial seed", "hook seed", "voice anchor",
]

# Pipeline vocabulary that's ambiguous — could be pipeline OR natural English.
# Warning rather than fail; let the reviewer judge.
PIPELINE_VOCAB_WARNING = [
    "the brief", "the dossier", "the template",
    "hinge", "mechanic",
]

HONEST_PRICING_FORBIDDEN = [
    "available now", "live price", "live prices",
]

# Hook vocabulary — for 4.2 and 4.3. Word-boundary, case-insensitive.
HOOK_VOCAB = [
    "gateway", "stopover", "opening leg", "trip leg",
    "connecting city", "starter", "entry", "way in", "way into",
]

# Satellite voice anchor framing tokens — for 4.2-sat. The hub name
# (passed via brief_meta) is required separately; these tokens together
# with the hub name signal the leg-of-hub framing.
SATELLITE_FRAMING_TOKENS = [
    "day trip", "weekend", "earns a day", "earns a weekend",
    "flying into",  # combined with hub name in the body
]

# Post type sets
SATELLITE_POST_TYPES = {"satellite-day-card", "satellite-weekend-card"}
NON_SATELLITE_POST_TYPES = {
    "gateway-primer-itinerary",
    "gateway-primer-listicle",
    "treverra-promote",
}
ALL_POST_TYPES = SATELLITE_POST_TYPES | NON_SATELLITE_POST_TYPES

# Brief's notes-for-drafter forbidden phrases for Porto
# (In production these come from parsing the brief; hardcoded here for the test)
BRIEF_FORBIDDEN_PHRASES = [
    "underrated",
    "off the beaten path",
    "designed by Eiffel",  # Eiffel did NOT design the bridge — Seyrig did
]


# ============================================================
# Pre-processing: strip exempt elements per Step 3
# ============================================================

def strip_image_markers(text):
    """Remove [IMAGE: ...] markers (used by check_4_10 for marker-counting)."""
    return re.sub(r"\[IMAGE:[^\]]*\]", "", text)


def strip_figure_tags(text):
    """Remove <Figure ...></Figure> blocks (multi-line)."""
    return re.sub(r"<Figure\b.*?</Figure>", "", text, flags=re.DOTALL)


def strip_images(text):
    """Remove both [IMAGE: ...] markers and <Figure>...</Figure> tags.

    Most checks (length, hook detection, cliché filter, etc.) need to strip
    all image-related placeholder content regardless of pipeline stage, so they
    call this. check_4_10 itself uses the primitives directly to count markers
    and figures separately.
    """
    return strip_figure_tags(strip_image_markers(text))


def strip_polisher_report(text):
    """Remove the polisher report HTML comment block at the top of polished drafts."""
    pattern = r"<!--\s*\n?POLISHER REPORT.*?-->\s*\n?"
    return re.sub(pattern, "", text, count=1, flags=re.DOTALL)


def strip_drafter_metadata(text):
    """Remove the *Drafter metadata* footer (legacy — drafter v1.2 writes to a sidecar instead).

    Retained as a defensive no-op for legacy drafts. v1.2 drafts have no body
    metadata footer; this strip helper is harmless against v1.2 input.
    """
    # The metadata footer follows a `---` divider and contains *Drafter metadata*
    pattern = r"\n---\s*\n+\*Drafter metadata\*.*\Z"
    return re.sub(pattern, "", text, flags=re.DOTALL)


def strip_quick_reference_blocks(text):
    """Remove **Quick reference** ... blocks (header + bulleted list until next H2 or section break)."""
    # Match the bolded header line through the trailing bullet list
    # A Quick reference block runs from `**Quick reference**` to the next H2 or end of file or `---`
    pattern = r"\*\*Quick reference\*\*\s*\n((?:- .*\n)+)"
    return re.sub(pattern, "", text)


def split_faq_section(text):
    """Return (body_before_faq, faq_section) split at any body FAQ H2.

    As of v1.2, the draft body should NOT contain a `## FAQ` section — FAQs
    live in frontmatter. This helper is defensive: if a vestigial body FAQ
    section is present (legacy draft or drafter contract violation), it
    splits it out so downstream checks don't double-count. If no body FAQ
    is found (the v1.2 expected case), returns (text, "").
    """
    # Find the FAQ H2. Allow `## FAQ` or `## Frequently asked questions`
    match = re.search(r"\n##\s+(FAQ|Frequently asked questions)\b", text, re.IGNORECASE)
    if match:
        body = text[: match.start()]
        faq = text[match.start():]
        return body, faq
    return text, ""


def strip_body_h1(text):
    """Strip any body `# H1` line defensively. Drafter v1.2 must not emit a body H1
    (title lives in frontmatter); this helper protects downstream prose checks
    from a vestigial H1. The H1 violation itself is flagged by check 6.1."""
    return re.sub(r"^#\s+.+\n", "", text, count=1, flags=re.MULTILINE)


def get_h1_title(text):
    """Legacy: extract the H1 title text from body.

    DEPRECATED in v1.2 — use get_title(frontmatter, body) instead. The v1.2
    title is in frontmatter, not body. Kept as a back-compat alias for any
    external caller that may import the old name.
    """
    match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else None


def get_title(frontmatter, body=None):
    """Extract the post title. v1.2: read from frontmatter. Falls back to body H1
    if frontmatter has no title (for legacy drafts only)."""
    if isinstance(frontmatter, dict) and frontmatter.get("title"):
        return str(frontmatter["title"]).strip()
    if body is not None:
        return get_h1_title(body)
    return None


# ============================================================
# Frontmatter parsing (v1.2)
# ============================================================

def parse_frontmatter(text):
    """Split a draft into (frontmatter_dict, body).

    If the draft has no leading `---\\n...\\n---\\n` block, returns ({}, text).

    Parsing strategy:
    - If PyYAML is available, use yaml.safe_load — full fidelity.
    - Otherwise, use a minimal line-based parser that handles:
        * key: scalar (string, int, bool, "quoted")
        * key: [a, b, c]  (inline list)
        * key:\\n  - item   (block list of scalars)
        * key:\\n  - subkey: value\\n    subkey2: value  (list of dicts — e.g., faqs)
      Yes the minimal parser is brittle. It's enough for the drafter v1.2
      contract shape; users with non-trivial YAML should install pyyaml.
    """
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}, text
    fm_text = m.group(1)
    body = text[m.end():]

    if _HAS_PYYAML:
        try:
            parsed = yaml.safe_load(fm_text) or {}
            if not isinstance(parsed, dict):
                parsed = {}
            return parsed, body
        except Exception:
            # Fall through to minimal parser
            pass

    return _minimal_yaml_parse(fm_text), body


def _minimal_yaml_parse(fm_text):
    """Minimal fallback YAML parser for drafter v1.2 frontmatter shape.
    Not a general YAML parser — handles only the patterns drafter v1.2 emits.
    """
    result = {}
    lines = fm_text.splitlines()
    i = 0

    def _unquote(s):
        s = s.strip()
        if (len(s) >= 2 and s[0] == s[-1] and s[0] in ('"', "'")):
            return s[1:-1]
        if s.lower() == "true":
            return True
        if s.lower() == "false":
            return False
        try:
            return int(s)
        except ValueError:
            return s

    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue

        # Match top-level `key: ...` or `key:`
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key = m.group(1)
        rest = m.group(2).strip()

        if rest == "":
            # Block value — could be list or nested. Scan ahead.
            block_lines = []
            j = i + 1
            while j < len(lines):
                nxt = lines[j]
                if nxt.strip() == "" or nxt.startswith(" ") or nxt.startswith("\t"):
                    block_lines.append(nxt)
                    j += 1
                else:
                    break

            # Detect list-of-dicts pattern: lines like `  - subkey: value`
            list_of_dicts = []
            list_of_scalars = []
            current_dict = None
            for bl in block_lines:
                stripped = bl.strip()
                if not stripped:
                    continue
                lm = re.match(r"^-\s+([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.+)$", stripped)
                if lm:
                    # Start of a new dict in the list
                    current_dict = {lm.group(1): _unquote(lm.group(2))}
                    list_of_dicts.append(current_dict)
                    continue
                sm = re.match(r"^-\s+(.+)$", stripped)
                if sm:
                    list_of_scalars.append(_unquote(sm.group(1)))
                    current_dict = None
                    continue
                # Continuation of current dict
                cm = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.+)$", stripped)
                if cm and current_dict is not None:
                    current_dict[cm.group(1)] = _unquote(cm.group(2))

            if list_of_dicts:
                result[key] = list_of_dicts
            elif list_of_scalars:
                result[key] = list_of_scalars
            else:
                result[key] = None
            i = j
            continue

        # Inline value
        if rest.startswith("[") and rest.endswith("]"):
            inner = rest[1:-1].strip()
            if not inner:
                result[key] = []
            else:
                items = [_unquote(p) for p in inner.split(",")]
                result[key] = items
        else:
            result[key] = _unquote(rest)
        i += 1

    return result


def get_h2_sections(body_text):
    """
    Return list of (heading, section_body) tuples for every H2 in body_text.
    Excludes any FAQ H2 (caller is expected to strip FAQ first).
    """
    pattern = re.compile(r"^##\s+(.+?)\n(.*?)(?=^##\s|\Z)", re.MULTILINE | re.DOTALL)
    return [(m.group(1).strip(), m.group(2).strip()) for m in pattern.finditer(body_text)]


def first_sentence(text):
    """Extract the first sentence of a chunk of text. Naive — splits on .!? followed by whitespace."""
    # Skip leading image markers and blank lines
    text = strip_images(text).strip()
    # Find first sentence-terminator followed by whitespace+capital, or end of paragraph
    match = re.search(r"^(.+?[.!?])(?:\s|\n|$)", text, re.DOTALL)
    return match.group(1).strip() if match else text.split("\n\n")[0].strip()


def word_count(text):
    """Count words. Strips markdown formatting characters before counting."""
    # Strip markdown bold/italic/links/em-dashes that confuse word splitting
    text = re.sub(r"[*_`]", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)  # markdown links
    return len(text.split())


# ============================================================
# Step 4 checks
# ============================================================

def check_4_1_length_floor(body_no_faq, length_floor):
    """4.1 Length floor.

    Strips image markers, figure tags, Quick reference blocks, and any
    vestigial body H1 (drafter v1.2 should not emit one but defend anyway).
    """
    # Strip image markers, figure tags, Quick reference blocks, vestigial H1, for word count
    cleaned = strip_quick_reference_blocks(
        strip_images(strip_body_h1(body_no_faq))
    )
    wc = word_count(cleaned)
    return {
        "check": "4.1 Length floor",
        "result": "pass" if wc >= length_floor else "fail",
        "evidence": f"{wc} words (floor: {length_floor}, delta: {wc - length_floor:+d})",
        "wc": wc,
    }


def check_4_2_hook_first_150(body_no_faq, post_type=None):
    """4.2 Treverra gateway hook in first 150 words (non-satellite types only).

    In v1.2 the body starts with the first paragraph of prose (no H1 line),
    so strip_body_h1 is defensive against legacy/stray H1s only.

    Returns `n/a` result when post_type is a satellite type — the satellite
    voice anchor check (4.2-sat) runs instead.
    """
    # Satellite types use the satellite voice anchor instead — skip this check.
    if post_type in SATELLITE_POST_TYPES:
        return {
            "check": "4.2 Treverra gateway hook in first 150 words",
            "result": "n/a",
            "evidence": f"skipped — satellite post type ({post_type}) uses satellite voice anchor (check 4.2-sat)",
            "matches": [],
        }

    # Strip H1 (vestigial in v1.2), image markers, and figure tags
    cleaned = strip_images(strip_body_h1(body_no_faq))
    cleaned = cleaned.strip()
    words = cleaned.split()
    first_150_text = " ".join(words[:150])

    matches = []
    for token in HOOK_VOCAB:
        if re.search(r"\b" + re.escape(token) + r"\b", first_150_text, re.IGNORECASE):
            matches.append(token)

    return {
        "check": "4.2 Treverra gateway hook in first 150 words",
        "result": "pass" if matches else "fail",
        "evidence": f"matched tokens: {matches}" if matches else "no hook vocabulary in first 150 words",
        "matches": matches,
    }


def check_4_2_sat_voice_anchor(body_no_faq, post_type=None, hub_anchor=None):
    """4.2-sat Satellite voice anchor in first 150 words (satellite types only).

    Two sub-conditions both required:
    1. Hub name (from brief.hub_anchor.name) appears in first 150 words.
    2. At least one leg-of-hub framing token appears in first 150 words.

    Returns `n/a` for non-satellite post types — check 4.2 runs instead.
    """
    if post_type not in SATELLITE_POST_TYPES:
        return {
            "check": "4.2-sat Satellite voice anchor in first 150 words",
            "result": "n/a",
            "evidence": "skipped — non-satellite post type",
            "hub_name_match": False,
            "framing_matches": [],
        }

    if not hub_anchor or not hub_anchor.get("name"):
        return {
            "check": "4.2-sat Satellite voice anchor in first 150 words",
            "result": "fail",
            "evidence": "brief.hub_anchor.name missing — cannot verify voice anchor without hub name",
            "hub_name_match": False,
            "framing_matches": [],
        }

    hub_name = hub_anchor["name"]

    cleaned = strip_images(strip_body_h1(body_no_faq))
    cleaned = cleaned.strip()
    words = cleaned.split()
    first_150_text = " ".join(words[:150])

    # Hub name presence (word-boundary, case-insensitive)
    hub_re = r"\b" + re.escape(hub_name) + r"\b"
    hub_match = bool(re.search(hub_re, first_150_text, re.IGNORECASE))

    # Framing token presence
    framing_matches = []
    for token in SATELLITE_FRAMING_TOKENS:
        if re.search(r"\b" + re.escape(token) + r"\b", first_150_text, re.IGNORECASE):
            framing_matches.append(token)

    passed = hub_match and bool(framing_matches)
    return {
        "check": "4.2-sat Satellite voice anchor in first 150 words",
        "result": "pass" if passed else "fail",
        "evidence": (
            f"hub name '{hub_name}' present: {hub_match}; "
            f"framing tokens matched: {framing_matches if framing_matches else 'none'}"
        ),
        "hub_name_match": hub_match,
        "framing_matches": framing_matches,
    }


def check_4_3_hook_reinforcement(body_no_faq, post_type=None):
    """4.3 Treverra gateway hook reinforcement in body (non-satellite types only).

    Returns `n/a` for satellite types — check 4.3-sat runs instead.
    """
    if post_type in SATELLITE_POST_TYPES:
        return {
            "check": "4.3 Treverra gateway hook reinforcement in body",
            "result": "n/a",
            "evidence": f"skipped — satellite post type ({post_type}) uses satellite voice anchor reinforcement (check 4.3-sat)",
            "match_count": 0,
        }

    cleaned = strip_images(strip_body_h1(body_no_faq))
    cleaned = cleaned.strip()
    words = cleaned.split()
    rest_text = " ".join(words[150:])

    match_locations = {}
    for token in HOOK_VOCAB:
        for m in re.finditer(r"\b" + re.escape(token) + r"\b", rest_text, re.IGNORECASE):
            match_locations.setdefault(token, 0)
            match_locations[token] += 1

    total = sum(match_locations.values())
    return {
        "check": "4.3 Treverra gateway hook reinforcement in body",
        "result": "pass" if total > 0 else "fail",
        "evidence": f"{total} matches outside first 150 words: {match_locations}" if total else "no reinforcement found",
        "match_count": total,
    }


def check_4_3_sat_voice_anchor_reinforcement(body_no_faq, post_type=None, hub_anchor=None):
    """4.3-sat Satellite voice anchor reinforcement in body's closing section.

    Looks for hub name in the post's closing-logistics section. The drafter
    convention is to title this section 'Back to {hub}' (e.g., '## Back to
    Lisbon'). The check accepts the section name pattern liberally — any H2
    whose heading text contains 'back to' OR the hub name OR 'return' counts
    as the closing section.

    Returns `n/a` for non-satellite post types.
    """
    if post_type not in SATELLITE_POST_TYPES:
        return {
            "check": "4.3-sat Satellite voice anchor reinforcement in body",
            "result": "n/a",
            "evidence": "skipped — non-satellite post type",
            "closing_section_found": False,
            "hub_name_in_closing": False,
        }

    if not hub_anchor or not hub_anchor.get("name"):
        return {
            "check": "4.3-sat Satellite voice anchor reinforcement in body",
            "result": "fail",
            "evidence": "brief.hub_anchor.name missing",
            "closing_section_found": False,
            "hub_name_in_closing": False,
        }

    hub_name = hub_anchor["name"]

    body_clean = strip_images(strip_body_h1(body_no_faq))
    sections = get_h2_sections(body_clean)

    # Find a section that matches the closing-logistics pattern.
    closing_section_body = None
    closing_section_name = None
    for heading, section_body in sections:
        heading_lc = heading.lower()
        if (
            "back to" in heading_lc
            or hub_name.lower() in heading_lc
            or "return" in heading_lc
            or "getting back" in heading_lc
        ):
            closing_section_body = section_body
            closing_section_name = heading
            break

    if closing_section_body is None:
        return {
            "check": "4.3-sat Satellite voice anchor reinforcement in body",
            "result": "fail",
            "evidence": (
                f"no closing-logistics section found (expected 'Back to {hub_name}' or "
                f"equivalent). H2 sections in body: {[h for h, _ in sections]}"
            ),
            "closing_section_found": False,
            "hub_name_in_closing": False,
        }

    hub_re = r"\b" + re.escape(hub_name) + r"\b"
    hub_in_closing = bool(re.search(hub_re, closing_section_body, re.IGNORECASE))

    return {
        "check": "4.3-sat Satellite voice anchor reinforcement in body",
        "result": "pass" if hub_in_closing else "fail",
        "evidence": (
            f"closing section: '{closing_section_name}'; hub name '{hub_name}' "
            f"present in closing section: {hub_in_closing}"
        ),
        "closing_section_found": True,
        "closing_section_name": closing_section_name,
        "hub_name_in_closing": hub_in_closing,
    }


def check_4_4_per_h2_answer_blocks(body_no_faq):
    """4.4 Per-H2 answer block (30-40 words target, 25 absolute floor).

    In v1.2, there is no body FAQ H2 (FAQs are in frontmatter). split_faq_section
    returns the full body when there's no body FAQ, which is the v1.2 expected
    case. If a stray body FAQ does exist (legacy/violation), it's already split
    out by the caller.
    """
    body_clean = strip_quick_reference_blocks(strip_images(strip_body_h1(body_no_faq)))
    sections = get_h2_sections(body_clean)
    rows = []
    overall = "pass"

    for heading, section_body in sections:
        section_body = section_body.strip()
        if not section_body:
            rows.append({"h2": heading, "wc": 0, "verdict": "fail",
                         "note": "empty section body"})
            overall = "fail"
            continue

        # Check for label-then-detail pattern: section opens with `**Word:**` style
        first_line = section_body.split("\n")[0].strip()
        if re.match(r"^\*\*[^*]+\*\*\s*:", first_line):
            rows.append({
                "h2": heading,
                "wc": word_count(first_line),
                "verdict": "fail",
                "note": "opens with bold-label pattern, not answer block",
            })
            overall = "fail"
            continue

        opener = first_sentence(section_body)
        wc = word_count(opener)

        if wc < 25:
            verdict = "fail"
            overall = "fail"
        elif wc < 30:
            verdict = "warning"
            if overall != "fail":
                overall = "warning"
        elif wc <= 50:
            verdict = "pass"
        else:
            verdict = "warning"
            if overall != "fail":
                overall = "warning"

        rows.append({"h2": heading, "wc": wc, "verdict": verdict,
                     "opener": opener[:120] + ("..." if len(opener) > 120 else "")})

    return {
        "check": "4.4 Per-H2 answer blocks",
        "result": overall,
        "evidence": f"{len(rows)} H2 sections checked",
        "per_h2": rows,
    }


def check_4_5_cliche_filter(text, post_type=None):
    """4.5 Cliché filter.

    For satellite post types (templates v2.1.1), additionally enforces the
    stricter cliché filter — satellite-only phrases (secret spot, etc.) are
    flagged as fails on satellite posts but not on hub posts.
    """
    cleaned = strip_images(strip_drafter_metadata(text))
    findings = []
    failed = False

    # Universal cliché phrases (all post types)
    for phrase in CLICHE_PHRASES:
        matches = re.findall(r"\b" + re.escape(phrase) + r"\b", cleaned, re.IGNORECASE)
        if matches:
            findings.append({"phrase": phrase, "count": len(matches), "verdict": "fail",
                             "scope": "all-types"})
            failed = True

    # Satellite-only stricter additions (templates v2.1.1)
    if post_type in SATELLITE_POST_TYPES:
        for phrase in SATELLITE_ONLY_CLICHE_PHRASES:
            matches = re.findall(r"\b" + re.escape(phrase) + r"\b", cleaned, re.IGNORECASE)
            if matches:
                findings.append({"phrase": phrase, "count": len(matches), "verdict": "fail",
                                 "scope": "satellite-only"})
                failed = True

    breathtaking_matches = re.findall(r"\bbreathtaking\b", cleaned, re.IGNORECASE)
    if len(breathtaking_matches) > 1:
        findings.append({"phrase": "breathtaking", "count": len(breathtaking_matches),
                         "verdict": "warning", "scope": "all-types"})

    return {
        "check": "4.5 Cliché filter" + (" (incl. satellite-only)" if post_type in SATELLITE_POST_TYPES else ""),
        "result": "fail" if failed else ("warning" if findings else "pass"),
        "evidence": f"{len(findings)} findings" if findings else "no forbidden phrases found",
        "findings": findings,
    }


def check_4_6_honest_pricing(text):
    """4.6 Honest pricing language."""
    cleaned = strip_images(strip_drafter_metadata(text))
    findings = []
    failed = False

    for phrase in HONEST_PRICING_FORBIDDEN:
        matches = re.findall(r"\b" + re.escape(phrase) + r"\b", cleaned, re.IGNORECASE)
        if matches:
            findings.append({"phrase": phrase, "count": len(matches), "verdict": "fail"})
            failed = True

    # $X to fly pattern
    matches = re.findall(r"\$\d+\s+to\s+fly", cleaned, re.IGNORECASE)
    if matches:
        findings.append({"phrase": "$X to fly", "count": len(matches), "verdict": "fail"})
        failed = True

    # fly for $X pattern
    matches = re.findall(r"fly\s+for\s+\$\d+", cleaned, re.IGNORECASE)
    if matches:
        findings.append({"phrase": "fly for $X", "count": len(matches), "verdict": "fail"})
        failed = True

    # current price (warning if not in caveat context — for non-multi-destination posts)
    cp_matches = re.findall(r"\bcurrent\s+price\b", cleaned, re.IGNORECASE)
    if cp_matches:
        findings.append({"phrase": "current price", "count": len(cp_matches), "verdict": "warning"})

    # guaranteed near pricing
    for m in re.finditer(r"\bguaranteed\b", cleaned, re.IGNORECASE):
        # Check 50 chars on either side for $ or pricing words
        start = max(0, m.start() - 50)
        end = min(len(cleaned), m.end() + 50)
        nearby = cleaned[start:end]
        if re.search(r"[\$€£]|\b(price|fare|flight|cost)\b", nearby, re.IGNORECASE):
            findings.append({"phrase": "guaranteed (near pricing)", "context": nearby, "verdict": "warning"})

    return {
        "check": "4.6 Honest pricing language",
        "result": "fail" if failed else ("warning" if findings else "pass"),
        "evidence": f"{len(findings)} findings" if findings else "no forbidden pricing phrases",
        "findings": findings,
    }


def check_4_7_brief_forbidden_phrases(text, brief_forbidden):
    """4.7 Forbidden phrasings from brief's notes-for-drafter."""
    cleaned = strip_images(strip_drafter_metadata(text))
    findings = []
    for phrase in brief_forbidden:
        matches = re.findall(r"\b" + re.escape(phrase) + r"\b", cleaned, re.IGNORECASE)
        if matches:
            # Find sentence excerpt for evidence
            excerpts = []
            for m in re.finditer(r"\b" + re.escape(phrase) + r"\b", cleaned, re.IGNORECASE):
                start = max(0, m.start() - 60)
                end = min(len(cleaned), m.end() + 60)
                excerpts.append(cleaned[start:end].replace("\n", " "))
            findings.append({"phrase": phrase, "count": len(matches), "excerpts": excerpts[:2]})

    return {
        "check": "4.7 Brief notes-for-drafter forbidden phrases",
        "result": "fail" if findings else "pass",
        "evidence": f"{len(findings)} forbidden phrases found" if findings else "all brief-forbidden phrases absent",
        "findings": findings,
    }


def check_4_8_source_attribution(body_no_faq):
    """4.8 Source attribution format. INFO-ONLY per v2 — surfaces candidates, never produces fail/warning."""
    cleaned = strip_quick_reference_blocks(strip_images(body_no_faq))
    # Split into sentences
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", cleaned)

    # Heuristic factual-claim signals
    factual_signals = [
        r"\$\d+",  # dollar amount
        r"€\d+",   # euro amount
        r"\d+\s*(km|miles|mile|kilometer|meters|metres|m\b)",  # distances
        r"\b\d+\s*(hour|hours|h)\b",  # durations
        r"\b\d+\s*(minute|minutes|min)\b",
        r"\b(in|since)\s+\d{4}\b",  # specific years
        r"\b\d+(st|nd|rd|th)\s+(largest|busiest|highest|oldest|cheapest)\b",
        r"\b\d+%\b",  # percentages
    ]
    factual_pattern = re.compile("|".join(factual_signals), re.IGNORECASE)

    citation_pattern = re.compile(r"\(([A-Z][^,)]+),\s*[A-Z]?[a-z]*\.?\s*\d{4}\)")

    candidates = []
    for sent in sentences:
        sent_clean = sent.strip()
        if not sent_clean or sent_clean.startswith("#") or sent_clean.startswith("-"):
            continue
        if factual_pattern.search(sent_clean):
            if not citation_pattern.search(sent_clean):
                # Strip markdown for cleaner display
                display = re.sub(r"[*_`]", "", sent_clean)
                candidates.append(display[:200])

    return {
        "check": "4.8 Source attribution format",
        "result": "info",  # ALWAYS info per v2 — never fail/warning/pass
        "evidence": f"{len(candidates)} sentences flagged as candidates for reviewer to consider (heuristic, info-only)",
        "candidates": candidates,
        "note": "Heuristic produces too many false positives for higher severity. Judgment gate 5.5 makes the call.",
    }


def check_4_9_flight_cta(text, expected_count, post_type=None, hub_anchor=None):
    """4.9 FlightCTA placement.

    For satellite post types (templates v2.1.1), additionally enforces that
    every FlightCTA's `to=` parameter equals the hub IATA (NOT the satellite
    IATA — the traveler flies into the hub; most satellites have no airport).
    """
    cleaned = strip_drafter_metadata(text)
    paired = re.findall(r"<FlightCTA[^>]*>\s*</FlightCTA>", cleaned)
    self_closing = re.findall(r"<FlightCTA[^>]*/>", cleaned)

    total = len(paired) + len(self_closing)

    # Extract `to=` attribute values from all CTAs (paired + self-closing) for
    # the satellite hub-IATA check.
    all_ctas = paired + self_closing
    to_values = []
    for cta in all_ctas:
        m = re.search(r'\bto=["\']?([A-Z]{3})["\']?', cta)
        if m:
            to_values.append(m.group(1))
        else:
            to_values.append(None)  # CTA with no to= (e.g., /search generic CTA)

    findings = []

    if total != expected_count:
        verdict = "fail"
        findings.append(f"CTA count mismatch: found {total}, expected {expected_count}")
    elif self_closing:
        verdict = "fail"  # per memory: self-closing breaks rehype-raw silently — production-breaking
        findings.append(f"{len(self_closing)} self-closing CTA(s) — production-breaking; must use paired form")
    else:
        verdict = "pass"

    # Satellite-specific hub-IATA check
    if post_type in SATELLITE_POST_TYPES:
        if not hub_anchor or not hub_anchor.get("iata"):
            verdict = "fail"
            findings.append("brief.hub_anchor.iata missing — cannot verify satellite CTA target")
        else:
            hub_iata = hub_anchor["iata"].upper()
            bad_targets = [to for to in to_values if to and to.upper() != hub_iata]
            if bad_targets:
                verdict = "fail"
                findings.append(
                    f"Satellite CTA target(s) {bad_targets} do not match hub IATA {hub_iata}. "
                    f"Satellite posts must point FlightCTA at the hub, not the satellite."
                )

    return {
        "check": "4.9 FlightCTA placement" + (" (incl. hub-IATA for satellites)" if post_type in SATELLITE_POST_TYPES else ""),
        "result": verdict,
        "evidence": (
            f"found: {len(paired)} paired + {len(self_closing)} self-closing "
            f"(expected: {expected_count}); to= values: {to_values}"
            + (f"; findings: {findings}" if findings else "")
        ),
        "paired_count": len(paired),
        "self_closing_count": len(self_closing),
        "expected": expected_count,
        "to_values": to_values,
        "findings": findings,
    }


def check_4_10_images(frontmatter, body, post_type, day_count=None, list_item_count=None, pipeline_stage="publish-ready"):
    """4.10 Image handling — v1.2 dual-mode (hero in frontmatter, body figures inline).

    The check auto-detects pipeline stage from frontmatter + body:
      Frontmatter:
        - hero_image_marker present     → draft mode (drafter v1.2 output)
        - hero_image_url present        → polished mode (polisher v1.2 output)
        - both present                  → stuck (fail)
        - neither present               → empty (depends on post_type)
      Body:
        - [IMAGE: ...] markers present  → drafter output (pre-polisher)
        - <Figure></Figure> tags present → polished output
        - both present                  → stuck (fail)
        - neither present               → empty

    Frontmatter mode and body mode must agree (both draft, both polished, both
    empty). If they don't, the inconsistency is reported as a stuck-mode failure.

    The `pipeline_stage` brief_meta hint disambiguates polished vs publish-ready
    for TODO placeholder handling.

    Backward-compat: if `frontmatter` is a string (legacy callers passed the full
    draft text as the first argument), parse it on the fly so old test harnesses
    still work.
    """
    # Back-compat: legacy callers passed full draft text as first arg
    if isinstance(frontmatter, str) and body is None:
        frontmatter, body = parse_frontmatter(frontmatter)
    elif isinstance(frontmatter, str):
        # Caller passed `text, post_type, ...` — parse text into (fm, body)
        text = frontmatter
        frontmatter, body = parse_frontmatter(text)

    body_cleaned = strip_drafter_metadata(strip_polisher_report(body or ""))
    markers = re.findall(r"\[IMAGE:[^\]]*\]", body_cleaned)
    figures_open = re.findall(r"<Figure\b", body_cleaned)
    figures_close = re.findall(r"</Figure>", body_cleaned)
    figures_self_closing = re.findall(r"<Figure\b[^>]*/>", body_cleaned)

    findings = []

    # Frontmatter mode detection
    fm_has_hero_marker = bool(frontmatter.get("hero_image_marker"))
    fm_has_hero_url = bool(frontmatter.get("hero_image_url"))
    if fm_has_hero_marker and fm_has_hero_url:
        fm_mode = "stuck"
    elif fm_has_hero_marker:
        fm_mode = "draft"
    elif fm_has_hero_url:
        fm_mode = "polished"
    else:
        fm_mode = "empty"

    # Body mode detection
    has_markers = len(markers) > 0
    has_figures = len(figures_open) > 0
    if has_markers and has_figures:
        body_mode = "stuck"
    elif has_markers:
        body_mode = "draft"
    elif has_figures:
        body_mode = "polished"
    else:
        body_mode = "empty"

    # Combined mode: if frontmatter and body disagree, that's a stuck-style inconsistency
    if fm_mode == "stuck" or body_mode == "stuck":
        detected_mode = "stuck"
    elif fm_mode == "empty" and body_mode == "empty":
        detected_mode = "empty"
    elif fm_mode == body_mode:
        detected_mode = fm_mode
    elif fm_mode == "empty":
        # No hero in frontmatter (e.g., treverra-promote without hero), but body has markers/figures
        detected_mode = body_mode
    elif body_mode == "empty":
        # Frontmatter has hero, body has no markers/figures (treverra-promote definitional)
        detected_mode = fm_mode
    else:
        # frontmatter says one mode, body says another — inconsistent
        detected_mode = "stuck"
        findings.append({
            "issue": f"frontmatter is in '{fm_mode}' mode but body is in '{body_mode}' mode — inconsistent pipeline state",
            "verdict": "fail",
        })

    # Mode-hint mismatch warning
    expected_mode = pipeline_stage if pipeline_stage in ("draft", "polished", "publish-ready") else "publish-ready"
    if detected_mode == "draft" and expected_mode != "draft":
        findings.append({
            "issue": f"pipeline_stage hint is '{expected_mode}' but content is in draft mode (frontmatter hero_image_marker / body [IMAGE:] markers present)",
            "verdict": "warning",
        })
    if detected_mode == "polished" and expected_mode == "draft":
        findings.append({
            "issue": "pipeline_stage hint is 'draft' but content is in polished mode (frontmatter hero_image_url / body <Figure> tags present)",
            "verdict": "warning",
        })

    # --- Stuck mode: hard fail ---
    if detected_mode == "stuck":
        if fm_mode == "stuck":
            findings.append({
                "issue": "frontmatter has BOTH hero_image_marker and hero_image_url — polisher partially ran",
                "verdict": "fail",
            })
        if body_mode == "stuck":
            findings.append({
                "issue": f"body has BOTH [IMAGE:] markers ({len(markers)}) and <Figure> tags ({len(figures_open)}) — polisher partially ran or human partially reverted",
                "verdict": "fail",
            })

    # --- Draft mode ---
    elif detected_mode == "draft":
        # Frontmatter hero marker check
        if post_type in ("gateway-primer-itinerary", "gateway-primer-listicle") and not fm_has_hero_marker:
            findings.append({
                "issue": f"frontmatter missing hero_image_marker (required for post_type='{post_type}')",
                "verdict": "fail",
            })

        # Body markers must NOT include a hero descriptor (hero lives in frontmatter)
        body_hero_markers = [m for m in markers if "hero" in m.lower()]
        if body_hero_markers:
            findings.append({
                "issue": f"body contains {len(body_hero_markers)} hero [IMAGE:] marker(s) — hero must live in frontmatter (drafter v1.2 contract violation)",
                "verdict": "fail",
            })

        # Body section-break / per-item count enforcement
        if post_type == "gateway-primer-itinerary":
            section_breaks = sum(1 for m in markers if "section-break" in m.lower())
            expected_section = day_count or 3
            if section_breaks < expected_section:
                findings.append({
                    "issue": f"expected {expected_section} body section-break markers (one per day), found {section_breaks}",
                    "verdict": "fail",
                })
        if post_type == "gateway-primer-listicle":
            non_hero = sum(1 for m in markers if "hero" not in m.lower())
            expected_items = list_item_count or 0
            if expected_items and non_hero < expected_items:
                findings.append({
                    "issue": f"expected {expected_items} per-item body markers, found {non_hero} non-hero markers",
                    "verdict": "fail",
                })

    # --- Polished mode ---
    elif detected_mode == "polished":
        # Frontmatter check: all hero URL slots present
        if post_type in ("gateway-primer-itinerary", "gateway-primer-listicle"):
            required_hero_keys = ["hero_image_url", "og_image_url", "hero_image_alt", "hero_image_caption", "hero_image_credit"]
            missing_hero_keys = [k for k in required_hero_keys if not frontmatter.get(k)]
            if missing_hero_keys:
                findings.append({
                    "issue": f"frontmatter missing required hero URL slot(s): {missing_hero_keys}",
                    "verdict": "fail",
                })
        # Frontmatter check: no stale marker fields
        if fm_has_hero_marker:
            findings.append({
                "issue": "frontmatter still contains hero_image_marker — polisher should have removed it after resolving",
                "verdict": "fail",
            })
        if frontmatter.get("og_image_marker"):
            findings.append({
                "issue": "frontmatter still contains og_image_marker — polisher should have removed it after resolving",
                "verdict": "fail",
            })

        # Frontmatter TODO checks (publish-ready)
        if expected_mode == "publish-ready":
            if frontmatter.get("hero_image_url") == "TODO":
                findings.append({
                    "issue": 'frontmatter hero_image_url="TODO" — admin must paste real URL before publish',
                    "verdict": "fail",
                })
            if frontmatter.get("og_image_url") == "TODO":
                findings.append({
                    "issue": 'frontmatter og_image_url="TODO" — admin must paste real URL before publish',
                    "verdict": "fail",
                })
            if frontmatter.get("hero_image_credit") == "Photo: TBD":
                findings.append({
                    "issue": 'frontmatter hero_image_credit="Photo: TBD" — replace with photographer/source before publish',
                    "verdict": "fail",
                })

        # Body figure shape checks
        if len(figures_open) != len(figures_close):
            findings.append({
                "issue": f"unbalanced figure tags: {len(figures_open)} opens vs {len(figures_close)} closes",
                "verdict": "fail",
            })
        if figures_self_closing:
            findings.append({
                "issue": f"{len(figures_self_closing)} self-closing <Figure /> tag(s) detected — will silently break rehype-raw",
                "verdict": "fail",
            })

        # Every body <Figure> has all required attributes
        figure_blocks = re.findall(r"<Figure\b(.*?)></Figure>", body_cleaned, flags=re.DOTALL)
        required_attrs = ["src=", "alt=", "caption=", "credit=", "source=", "width="]
        for i, block in enumerate(figure_blocks, start=1):
            missing = [a for a in required_attrs if a not in block]
            if missing:
                findings.append({
                    "issue": f"body figure #{i} missing attributes: {', '.join(missing)}",
                    "verdict": "fail",
                })

        # In v1.2, body figures are all width="normal". width="wide" body figures
        # are a polisher v1.2 contract violation (the hero — the only thing that
        # earned width="wide" in v1.1 — is now in frontmatter).
        widths = re.findall(r'width="([^"]*)"', body_cleaned)
        for w in widths:
            if w not in ("normal", "wide"):
                findings.append({
                    "issue": f"invalid body width value: '{w}' (must be 'normal' in v1.2)",
                    "verdict": "fail",
                })
            elif w == "wide":
                findings.append({
                    "issue": 'body figure has width="wide" — v1.2 expects all body figures to be width="normal" (hero lives in frontmatter)',
                    "verdict": "fail",
                })

        # Body figure count by post type
        if post_type == "gateway-primer-itinerary":
            normal_count = sum(1 for w in widths if w == "normal")
            expected_section = day_count or 3
            if normal_count < expected_section:
                findings.append({
                    "issue": f"expected {expected_section} body section-break figures, found {normal_count} width=\"normal\" figures",
                    "verdict": "fail",
                })
        if post_type == "gateway-primer-listicle":
            normal_count = sum(1 for w in widths if w == "normal")
            expected_items = list_item_count or 0
            if expected_items and normal_count < expected_items:
                findings.append({
                    "issue": f"expected {expected_items} per-item body figures, found {normal_count} width=\"normal\" figures",
                    "verdict": "fail",
                })

        # Body TODO checks
        src_todo_count = len(re.findall(r'src="TODO"', body_cleaned))
        credit_tbd_count = len(re.findall(r'credit="Photo: TBD"', body_cleaned))
        if expected_mode == "publish-ready":
            if src_todo_count:
                findings.append({
                    "issue": f'{src_todo_count} body src="TODO" placeholder(s) remain — admin reviewer must paste URLs before publish',
                    "verdict": "fail",
                })
            if credit_tbd_count:
                findings.append({
                    "issue": f'{credit_tbd_count} body credit="Photo: TBD" placeholder(s) remain — replace with actual photographer/source before publish',
                    "verdict": "fail",
                })
        elif expected_mode == "polished":
            if src_todo_count or credit_tbd_count:
                findings.append({
                    "issue": f"{src_todo_count} body src=TODO and {credit_tbd_count} body credit=TBD slot(s) remain (expected at polished stage; must be filled before publish)",
                    "verdict": "info",
                })

    # --- Empty mode ---
    elif detected_mode == "empty":
        if post_type == "treverra-promote":
            findings.append({
                "issue": "no frontmatter hero and no body figures present (acceptable for treverra-promote when explicitly imageless)",
                "verdict": "warning",
            })
        else:
            findings.append({
                "issue": f"no frontmatter hero and no body figures present (required for post_type='{post_type}')",
                "verdict": "fail",
            })

    # Overall verdict
    if any(f["verdict"] == "fail" for f in findings):
        overall = "fail"
    elif any(f["verdict"] == "warning" for f in findings):
        overall = "warning"
    else:
        overall = "pass"

    return {
        "check": "4.10 Image handling",
        "result": overall,
        "evidence": (
            f"mode: {detected_mode} (fm: {fm_mode}, body: {body_mode}); "
            f"body markers: {len(markers)}; body figures: {len(figures_open)} open / {len(figures_close)} close"
            + (f"; issues: {findings}" if findings else "")
        ),
        "detected_mode": detected_mode,
        "frontmatter_mode": fm_mode,
        "body_mode": body_mode,
        "pipeline_stage_hint": expected_mode,
        "marker_count": len(markers),
        "figure_count": len(figures_open),
        "findings": findings,
    }


# Back-compat alias for any external caller that may import the old name
check_4_10_image_markers = check_4_10_images


def check_4_11_multi_destination(text, multi_destination_required):
    """4.11 Multi-destination listicle constraints."""
    if not multi_destination_required:
        return {
            "check": "4.11 Multi-destination listicle constraints",
            "result": "n/a",
            "evidence": "post is not a multi-destination listicle",
        }

    cleaned = strip_drafter_metadata(text)
    first_400 = " ".join(cleaned.split()[:400])

    has_date = bool(re.search(r"(Published|Last updated|Updated):", first_400, re.IGNORECASE)) or \
        bool(re.search(r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b", first_400))

    has_caveat = bool(re.search(r"\b(cached|snapshot|point.in.time|recent searches)\b", first_400, re.IGNORECASE))

    failed = (not has_date) or (not has_caveat)

    return {
        "check": "4.11 Multi-destination listicle constraints",
        "result": "fail" if failed else "pass",
        "evidence": f"date visible: {has_date}; caveat present: {has_caveat}",
    }


def check_4_12_frontmatter_readiness(frontmatter, pipeline_stage="publish-ready"):
    """4.12 Frontmatter readiness (v1.2 — primary contract gate, not optional).

    Drafter v1.2 emits frontmatter on every post; this check is now mandatory.
    Required keys (must be present and well-shaped):
      slug, title, meta_description, post_type, sub_shape, length_floor,
      destinations, tags, faqs.

    Hero fields are mode-aware:
      draft mode      → hero_image_marker required (string)
      polished/publish-ready → hero_image_url, og_image_url, hero_image_alt,
                                hero_image_caption, hero_image_credit
                                (check 4.10 also enforces; 4.12 only checks
                                presence here for fail-fast.)

    Slug must be kebab-case. destinations must be a non-empty array.
    faqs must be a non-empty array of {question, answer} dicts.
    """
    findings = []

    if not frontmatter:
        return {
            "check": "4.12 Frontmatter readiness",
            "result": "fail",
            "evidence": "frontmatter is missing or unparseable; drafter v1.2 must emit a YAML frontmatter block at the top of the draft",
            "findings": [{"issue": "no frontmatter block detected", "verdict": "fail"}],
        }

    # Required keys
    required = ["slug", "title", "meta_description", "post_type", "length_floor", "destinations", "tags", "faqs"]
    for key in required:
        if key not in frontmatter or frontmatter[key] in (None, "", [], {}):
            findings.append({"issue": f"missing or empty required frontmatter key: '{key}'", "verdict": "fail"})
    # sub_shape: the key must be present, but its value may be null ONLY for satellite post
    # types (satellite-day-card / satellite-weekend-card carry sub_shape: null per the
    # templates frontmatter contract). For all other types it must be a non-empty string.
    _pt = str(frontmatter.get("post_type") or "")
    _is_sat = _pt.startswith("satellite-")
    if "sub_shape" not in frontmatter:
        findings.append({"issue": "missing required frontmatter key: 'sub_shape'", "verdict": "fail"})
    elif frontmatter.get("sub_shape") in (None, "", [], {}) and not _is_sat:
        findings.append({"issue": "missing or empty required frontmatter key: 'sub_shape' (non-satellite types require a value)", "verdict": "fail"})

    # Slug format
    slug_value = frontmatter.get("slug")
    if slug_value and not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", str(slug_value).strip()):
        findings.append({
            "issue": f"slug '{slug_value}' is not kebab-case (lowercase alphanumeric + hyphens only)",
            "verdict": "fail",
        })

    # destinations shape
    dests = frontmatter.get("destinations")
    if dests is not None:
        if not isinstance(dests, list) or len(dests) == 0:
            findings.append({"issue": "destinations must be a non-empty array of IATA strings", "verdict": "fail"})
        elif not all(isinstance(d, str) and d.strip() for d in dests):
            findings.append({"issue": "destinations array contains non-string or empty entries", "verdict": "fail"})

    # faqs shape
    faqs = frontmatter.get("faqs")
    if faqs is not None:
        if not isinstance(faqs, list) or len(faqs) == 0:
            findings.append({"issue": "faqs must be a non-empty array of {question, answer} objects", "verdict": "fail"})
        else:
            for i, f in enumerate(faqs, start=1):
                if not isinstance(f, dict) or not f.get("question") or not f.get("answer"):
                    findings.append({"issue": f"faqs entry #{i} missing non-empty 'question' or 'answer'", "verdict": "fail"})

    # Hero fields — mode-aware
    has_hero_marker = bool(frontmatter.get("hero_image_marker"))
    has_hero_url = bool(frontmatter.get("hero_image_url"))
    if pipeline_stage == "draft":
        if not has_hero_marker:
            findings.append({"issue": "draft mode expected but frontmatter missing 'hero_image_marker'", "verdict": "fail"})
        if not frontmatter.get("og_image_marker"):
            findings.append({"issue": "draft mode: frontmatter missing 'og_image_marker' (drafter should default to same-as-hero)", "verdict": "warning"})
    elif pipeline_stage in ("polished", "publish-ready"):
        if not has_hero_url:
            findings.append({"issue": f"{pipeline_stage} mode expected but frontmatter missing 'hero_image_url'", "verdict": "fail"})
        if not frontmatter.get("og_image_url"):
            findings.append({"issue": f"{pipeline_stage} mode: frontmatter missing 'og_image_url'", "verdict": "warning"})

    if any(f["verdict"] == "fail" for f in findings):
        overall = "fail"
    elif any(f["verdict"] == "warning" for f in findings):
        overall = "warning"
    else:
        overall = "pass"

    return {
        "check": "4.12 Frontmatter readiness",
        "result": overall,
        "evidence": f"{len(findings)} finding(s)" + (f"; issues: {findings}" if findings else ""),
        "findings": findings,
    }


# ============================================================
# Step 6 strict brief-fidelity check 6.12 (NEW in v1.2)
# ============================================================

def check_6_12_destinations_primary_first(frontmatter, brief_meta):
    """6.12 Destinations primary-first contract (NEW in v1.2 — Issue 6 Path B).

    Frontmatter destinations[0] must equal the brief's primary IATA. The blog
    template's destination badge orders by created_at ASC and takes the first
    row, so insertion order = display order = primary first.

    Args:
      frontmatter: parsed draft frontmatter dict
      brief_meta: dict containing 'destination_iata' (primary, may be None for
        some multi-destination listicles) and optionally 'related_destinations'
        (list of related IATAs).
    """
    findings = []

    fm_dests = frontmatter.get("destinations") if frontmatter else None
    primary = (brief_meta.get("destination_iata") or "").strip().upper() if brief_meta else ""
    related = [r.strip().upper() for r in (brief_meta.get("related_destinations") or []) if r]

    if not fm_dests or not isinstance(fm_dests, list) or len(fm_dests) == 0:
        # 4.12 already flagged this; surface as a cross-check here too
        return {
            "check": "6.12 Destinations primary-first",
            "result": "fail",
            "evidence": "frontmatter 'destinations' is missing or empty",
            "findings": [{"issue": "destinations missing/empty", "verdict": "fail"}],
        }

    fm_iatas = [str(d).strip().upper() for d in fm_dests]

    if not primary:
        # Multi-destination listicle where brief has no single primary
        return {
            "check": "6.12 Destinations primary-first",
            "result": "info",
            "evidence": f"brief has no single primary destination (multi-destination); frontmatter destinations: {fm_iatas}",
            "findings": [],
        }

    if fm_iatas[0] != primary:
        findings.append({
            "issue": f"frontmatter destinations[0] = '{fm_iatas[0]}' but brief primary = '{primary}' — drafter must emit primary IATA first",
            "verdict": "fail",
        })

    # Warning: brief related destinations missing from frontmatter (drafter discretion, not a fail)
    if related:
        missing_related = [r for r in related if r not in fm_iatas]
        if missing_related:
            findings.append({
                "issue": f"brief's related_destinations missing from frontmatter: {missing_related} (drafter discretion — surfaced as warning)",
                "verdict": "warning",
            })

    # Warning: frontmatter has destinations not in brief's primary+related
    extras = [d for d in fm_iatas if d != primary and d not in related]
    if extras:
        findings.append({
            "issue": f"frontmatter contains destinations not in brief: {extras}",
            "verdict": "warning",
        })

    if any(f["verdict"] == "fail" for f in findings):
        overall = "fail"
    elif any(f["verdict"] == "warning" for f in findings):
        overall = "warning"
    else:
        overall = "pass"

    return {
        "check": "6.12 Destinations primary-first",
        "result": overall,
        "evidence": f"brief primary: '{primary}'; frontmatter destinations: {fm_iatas}",
        "findings": findings,
    }


# ============================================================
# Step 4 satellite-specific checks (4.13, 4.14, 4.15)
# NEW for templates v2.1.1 satellite post types
# ============================================================

def _get_h3_headings_in_section(section_body):
    """Return a list of H3 heading strings (without '### ' prefix) inside a section body."""
    h3s = []
    for line in section_body.split("\n"):
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            h3s.append(m.group(1).strip())
    return h3s


def _find_day_n_h2s(body):
    """Return a list of (heading, body) tuples for H2 sections whose heading matches 'Day N'.

    Matches '## Day 1', '## Day 2', etc. (case-insensitive on 'day').
    """
    day_h2s = []
    for heading, section_body in get_h2_sections(body):
        if re.match(r"^(day\s+\d+\b.*|^day\s+\d+)$", heading.strip(), re.IGNORECASE):
            day_h2s.append((heading, section_body))
    return day_h2s


def _find_day_plan_h2(body):
    """Return (heading, body) for the single 'day_plan' H2 in a satellite-day-card, or None.

    The drafter's title for this section varies (e.g., 'The day plan', 'Évora in a day',
    'A day in {satellite}', 'The plan'). The heuristic looks for an H2 that:
      - Is the largest H2 by anchor count (H3s within it), AND
      - Is not a 'Day N' H2.
    Returns the H2 with the most H3s if found; otherwise None.
    """
    candidates = []
    for heading, section_body in get_h2_sections(body):
        if re.match(r"^day\s+\d+\b", heading.strip(), re.IGNORECASE):
            continue
        h3_count = len(_get_h3_headings_in_section(section_body))
        if h3_count > 0:
            candidates.append((heading, section_body, h3_count))
    if not candidates:
        return None
    # Return the H2 with the most H3s
    candidates.sort(key=lambda x: x[2], reverse=True)
    heading, section_body, _ = candidates[0]
    return (heading, section_body)


def check_4_13_satellite_anchor_count(body_no_faq, post_type=None):
    """4.13 Satellite anchor count.

    For satellite-day-card: count H3 anchors in the single day_plan H2; range 4-7.
    For satellite-weekend-card: count H3 anchors total across both Day H2s; range 8-12.

    Returns `n/a` for non-satellite types.
    """
    if post_type not in SATELLITE_POST_TYPES:
        return {
            "check": "4.13 Satellite anchor count",
            "result": "n/a",
            "evidence": "skipped — non-satellite post type",
            "h3_count": 0,
        }

    body_clean = strip_quick_reference_blocks(strip_images(strip_body_h1(body_no_faq)))

    if post_type == "satellite-day-card":
        section = _find_day_plan_h2(body_clean)
        if not section:
            return {
                "check": "4.13 Satellite anchor count (day)",
                "result": "fail",
                "evidence": "no day_plan H2 found in satellite-day-card; expected a single H2 containing 4-7 H3 anchors",
                "h3_count": 0,
            }
        heading, section_body = section
        h3s = _get_h3_headings_in_section(section_body)
        h3_count = len(h3s)
        passed = 4 <= h3_count <= 7
        return {
            "check": "4.13 Satellite anchor count (day)",
            "result": "pass" if passed else "fail",
            "evidence": f"day_plan H2 '{heading}' has {h3_count} H3 anchors (target 4-7): {h3s}",
            "h3_count": h3_count,
            "target_range": "4-7",
        }

    elif post_type == "satellite-weekend-card":
        day_h2s = _find_day_n_h2s(body_clean)
        all_h3s = []
        per_day = {}
        for heading, section_body in day_h2s:
            h3s = _get_h3_headings_in_section(section_body)
            per_day[heading] = h3s
            all_h3s.extend(h3s)
        total = len(all_h3s)
        passed = 8 <= total <= 12
        return {
            "check": "4.13 Satellite anchor count (weekend)",
            "result": "pass" if passed else "fail",
            "evidence": f"total H3 anchors across Day H2s: {total} (target 8-12); per-day: {per_day}",
            "h3_count": total,
            "target_range": "8-12",
            "per_day": per_day,
        }

    return {
        "check": "4.13 Satellite anchor count",
        "result": "fail",
        "evidence": f"unknown satellite post_type: {post_type}",
        "h3_count": 0,
    }


def check_4_14_satellite_day_cap(body_no_faq, post_type=None):
    """4.14 Satellite Day-N structural cap.

    For satellite-day-card: must have ZERO 'Day N' H2 sections (day cards use
    a single day_plan H2 instead).
    For satellite-weekend-card: must have EXACTLY 2 'Day N' H2 sections; no
    'Day 3' or higher (2-night cap is structural per templates v2.1.1).

    Returns `n/a` for non-satellite types.
    """
    if post_type not in SATELLITE_POST_TYPES:
        return {
            "check": "4.14 Satellite Day-N structural cap",
            "result": "n/a",
            "evidence": "skipped — non-satellite post type",
            "day_h2_count": 0,
        }

    body_clean = strip_images(strip_body_h1(body_no_faq))
    day_h2s = _find_day_n_h2s(body_clean)
    day_headings = [h for h, _ in day_h2s]

    # Check for Day 3+ (structural violation regardless of post_type)
    has_day_3_plus = False
    for heading in day_headings:
        m = re.match(r"^day\s+(\d+)", heading.strip(), re.IGNORECASE)
        if m and int(m.group(1)) >= 3:
            has_day_3_plus = True
            break

    if post_type == "satellite-day-card":
        passed = len(day_h2s) == 0
        return {
            "check": "4.14 Satellite Day-N cap (day card)",
            "result": "pass" if passed else "fail",
            "evidence": (
                f"found {len(day_h2s)} 'Day N' H2 sections (expected 0 for satellite-day-card; "
                f"day cards use a single day_plan H2 instead): {day_headings}"
            ),
            "day_h2_count": len(day_h2s),
            "day_h2_headings": day_headings,
        }

    elif post_type == "satellite-weekend-card":
        passed = (len(day_h2s) == 2) and (not has_day_3_plus)
        return {
            "check": "4.14 Satellite Day-N cap (weekend card)",
            "result": "pass" if passed else "fail",
            "evidence": (
                f"found {len(day_h2s)} 'Day N' H2 sections (expected exactly 2 for "
                f"satellite-weekend-card; no Day 3+); day headings: {day_headings}"
                + (" — Day 3+ detected, structural violation" if has_day_3_plus else "")
            ),
            "day_h2_count": len(day_h2s),
            "day_h2_headings": day_headings,
            "has_day_3_plus": has_day_3_plus,
        }

    return {
        "check": "4.14 Satellite Day-N cap",
        "result": "fail",
        "evidence": f"unknown satellite post_type: {post_type}",
        "day_h2_count": len(day_h2s),
    }


def check_4_15_sibling_deeplink(body_no_faq, post_type=None, sibling_brief_slug=None, sibling_status=None, hub_anchor=None):
    """4.15 Sibling deeplink resolution.

    When brief.sibling_brief_slug is populated, verify the body contains a
    markdown link of the form [...](/blog/{sibling_brief_slug}) — ideally in
    the 'Back to {hub}' closing section.

    Grading depends on brief.sibling_status:
      - 'published': missing link is `fail`
      - 'planned': missing link is `warning`; unresolved-target is `info`
      - None/null: not checked (sibling doesn't exist; drafter should omit)

    Returns `n/a` for non-satellite types OR when sibling_brief_slug is null.
    """
    if post_type not in SATELLITE_POST_TYPES:
        return {
            "check": "4.15 Sibling deeplink",
            "result": "n/a",
            "evidence": "skipped — non-satellite post type",
            "link_present": False,
        }

    if not sibling_brief_slug:
        return {
            "check": "4.15 Sibling deeplink",
            "result": "n/a",
            "evidence": "no sibling commissioned (brief.sibling_brief_slug is null)",
            "link_present": False,
        }

    body_clean = strip_images(strip_body_h1(body_no_faq))

    # Look for markdown link href ending in /blog/{sibling_brief_slug}
    href_pattern = re.escape(f"/blog/{sibling_brief_slug}")
    # Match `[any non-empty text](/blog/sibling_brief_slug)`
    link_re = re.compile(r"\[([^\]]+)\]\(" + href_pattern + r"\)")
    matches = link_re.findall(body_clean)
    link_present = bool(matches)

    # Check whether the link appears in a 'Back to {hub}' closing section
    in_closing_section = False
    closing_section_name = None
    if link_present and hub_anchor and hub_anchor.get("name"):
        hub_name = hub_anchor["name"]
        sections = get_h2_sections(body_clean)
        for heading, section_body in sections:
            heading_lc = heading.lower()
            if "back to" in heading_lc or hub_name.lower() in heading_lc or "return" in heading_lc:
                if link_re.search(section_body):
                    in_closing_section = True
                    closing_section_name = heading
                    break

    # Grade
    if sibling_status == "published":
        if link_present:
            result = "pass" if in_closing_section else "warning"
            evidence = (
                f"sibling status: published; deeplink present (text: {matches}); "
                f"in closing section: {in_closing_section}"
                + (f" ({closing_section_name})" if closing_section_name else "")
            )
        else:
            result = "fail"
            evidence = (
                f"sibling status: published — deeplink to /blog/{sibling_brief_slug} required but missing from body"
            )
    elif sibling_status == "planned":
        if link_present:
            # Deeplink present; target may not yet resolve on live site — info-only
            result = "info" if in_closing_section else "warning"
            evidence = (
                f"sibling status: planned; deeplink present (text: {matches}); "
                f"in closing section: {in_closing_section}; target may not yet resolve on live site"
            )
        else:
            result = "warning"
            evidence = (
                f"sibling status: planned — deeplink to /blog/{sibling_brief_slug} should be emitted "
                f"even though target isn't live yet"
            )
    else:
        # sibling_status missing or unrecognized
        result = "warning"
        evidence = (
            f"sibling_brief_slug populated but sibling_status missing/unrecognized: {sibling_status!r}; "
            f"deeplink presence: {link_present}"
        )

    return {
        "check": "4.15 Sibling deeplink",
        "result": result,
        "evidence": evidence,
        "link_present": link_present,
        "in_closing_section": in_closing_section,
        "closing_section_name": closing_section_name,
        "sibling_status": sibling_status,
        "sibling_brief_slug": sibling_brief_slug,
    }


# ============================================================
# Step 4.16 — Pipeline vocabulary forbidden in body prose (Rule A)
# NEW for templates v2.1.2 — all post types
# ============================================================

def check_4_16_pipeline_vocabulary(frontmatter, body_no_faq, post_type=None):
    """4.16 Pipeline vocabulary forbidden in body prose (Rule A — templates v2.1.2).

    All post types. Searches the cleaned body AND each frontmatter faqs[].answer
    string for forbidden pipeline / structural-meta vocabulary.

    Hard fail on any match of PIPELINE_VOCAB_FORBIDDEN. Warning on matches of
    PIPELINE_VOCAB_WARNING (ambiguous — let the reviewer judge). Additional
    warnings on meta-sense `framing` and `anchor`.
    """
    cleaned_body = strip_quick_reference_blocks(
        strip_images(strip_body_h1(strip_drafter_metadata(body_no_faq)))
    )

    faqs = frontmatter.get("faqs") or [] if frontmatter else []
    faq_answers = [str(f.get("answer", "")) for f in faqs if isinstance(f, dict)]
    target_text = cleaned_body + "\n\n" + "\n".join(faq_answers)

    findings = []
    failed = False

    def _collect_excerpts(phrase, text, limit=2):
        out = []
        for m in re.finditer(r"\b" + re.escape(phrase) + r"\b", text, re.IGNORECASE):
            start = max(0, m.start() - 60)
            end = min(len(text), m.end() + 60)
            out.append(text[start:end].replace("\n", " "))
            if len(out) >= limit:
                break
        return out

    # Hard fail set
    for phrase in PIPELINE_VOCAB_FORBIDDEN:
        matches = re.findall(r"\b" + re.escape(phrase) + r"\b", target_text, re.IGNORECASE)
        if matches:
            findings.append({
                "phrase": phrase,
                "count": len(matches),
                "verdict": "fail",
                "scope": "pipeline-forbidden",
                "excerpts": _collect_excerpts(phrase, target_text),
            })
            failed = True

    # Warning set
    for phrase in PIPELINE_VOCAB_WARNING:
        matches = re.findall(r"\b" + re.escape(phrase) + r"\b", target_text, re.IGNORECASE)
        if matches:
            findings.append({
                "phrase": phrase,
                "count": len(matches),
                "verdict": "warning",
                "scope": "pipeline-ambiguous",
                "excerpts": _collect_excerpts(phrase, target_text),
            })

    # `framing` in meta sense — preceded by "the", followed by is/as/for
    framing_meta_re = r"\bthe\s+framing\s+(is|as|for|of)\b|\bframe\s+this\s+as\b|\bframing\s+is\s+"
    framing_meta_matches = re.findall(framing_meta_re, target_text, re.IGNORECASE)
    if framing_meta_matches:
        # Collect excerpts via a custom finder
        excerpts = []
        for m in re.finditer(framing_meta_re, target_text, re.IGNORECASE):
            start = max(0, m.start() - 60)
            end = min(len(target_text), m.end() + 60)
            excerpts.append(target_text[start:end].replace("\n", " "))
            if len(excerpts) >= 2:
                break
        findings.append({
            "phrase": "framing (meta sense)",
            "count": len(framing_meta_matches),
            "verdict": "warning",
            "scope": "meta-sense",
            "excerpts": excerpts,
        })

    # `anchor` in meta sense — followed by count/set/slot/recommendation/s
    anchor_meta_re = r"\b(?:the\s+)?anchor(?:s)?\s+(count|set|slot|slots|recommendation|recommendations)\b"
    anchor_meta_matches = re.findall(anchor_meta_re, target_text, re.IGNORECASE)
    if anchor_meta_matches:
        excerpts = []
        for m in re.finditer(anchor_meta_re, target_text, re.IGNORECASE):
            start = max(0, m.start() - 60)
            end = min(len(target_text), m.end() + 60)
            excerpts.append(target_text[start:end].replace("\n", " "))
            if len(excerpts) >= 2:
                break
        findings.append({
            "phrase": "anchor (meta sense)",
            "count": len(anchor_meta_matches),
            "verdict": "warning",
            "scope": "meta-sense",
            "excerpts": excerpts,
        })

    result = "fail" if failed else ("warning" if findings else "pass")
    return {
        "check": "4.16 Pipeline vocabulary forbidden (Rule A)",
        "result": result,
        "evidence": f"{len(findings)} findings" if findings else "no pipeline vocabulary detected in body or FAQ answers",
        "findings": findings,
    }


# ============================================================
# Main
# ============================================================

def run_programmatic_gate(draft_path, brief_meta):
    """
    Run all programmatic checks against the draft (v1.2 + templates v2.1.1 satellite).
    brief_meta is a dict carrying values from the brief that the checks need.

    Optional brief_meta keys:
      pipeline_stage: "draft" | "polished" | "publish-ready" (default "publish-ready")
        Tells check_4_10 / check_4_12 whether placeholders ("TODO", "Photo: TBD")
        are acceptable. "polished" allows them; "publish-ready" rejects.
      post_type: str — used to dispatch satellite vs non-satellite checks.
      destination_iata: str — primary IATA, used by check_6_12.
      related_destinations: list[str] — related IATAs, used by check_6_12.

    Satellite-only brief_meta keys (required when post_type is a satellite type):
      hub_anchor: dict with 'name', 'iata', 'country' — used by checks 4.2-sat,
        4.3-sat, 4.9 (hub-IATA validation), 4.15.
      sibling_brief_slug: str or None — used by check 4.15.
      sibling_status: 'planned' | 'published' | None — used by check 4.15.

    Returns a list of check result dicts. Check 6.12 (destinations primary-first)
    is appended to this list even though it's a Step 6 brief-fidelity check —
    keeping the programmatic results aggregated in one place simplifies the
    report-emitting layer.
    """
    draft_text = Path(draft_path).read_text()

    # Parse frontmatter (v1.2 — the keystone)
    frontmatter, body = parse_frontmatter(draft_text)
    # Strip polisher report HTML comment if present
    body = strip_polisher_report(body)
    # Defensive: strip any vestigial drafter metadata footer + body FAQ section
    body_no_faq, faq = split_faq_section(strip_drafter_metadata(body))

    pipeline_stage = brief_meta.get("pipeline_stage", "publish-ready")
    post_type = brief_meta.get("post_type")
    hub_anchor = brief_meta.get("hub_anchor")  # satellite only
    sibling_brief_slug = brief_meta.get("sibling_brief_slug")  # satellite only
    sibling_status = brief_meta.get("sibling_status")  # satellite only

    results = []
    results.append(check_4_1_length_floor(body_no_faq, brief_meta["length_floor"]))

    # 4.2 / 4.2-sat dispatch by post_type
    results.append(check_4_2_hook_first_150(body_no_faq, post_type=post_type))
    results.append(check_4_2_sat_voice_anchor(body_no_faq, post_type=post_type, hub_anchor=hub_anchor))

    # 4.3 / 4.3-sat dispatch by post_type
    results.append(check_4_3_hook_reinforcement(body_no_faq, post_type=post_type))
    results.append(check_4_3_sat_voice_anchor_reinforcement(body_no_faq, post_type=post_type, hub_anchor=hub_anchor))

    results.append(check_4_4_per_h2_answer_blocks(body_no_faq))
    # 4.5/4.6/4.7 scan the full draft text (incl. frontmatter as text), since FAQ
    # answers in frontmatter should also be cliché- and pricing-clean.
    # 4.5 now takes post_type for satellite-only stricter cliché filter.
    results.append(check_4_5_cliche_filter(draft_text, post_type=post_type))
    results.append(check_4_6_honest_pricing(draft_text))
    # 4.7 audits body prose + FAQ answers only — NOT the frontmatter title/meta_description.
    # Scanning the title produced false-positives on legitimate title epithets (e.g. the Ripoll
    # portal's "Bible in stone", which lives only in the frontmatter title).
    _fm_faqs = (frontmatter.get("faqs") or []) if frontmatter else []
    _fm_faq_answers = "\n".join(str(f.get("answer", "")) for f in _fm_faqs if isinstance(f, dict))
    results.append(check_4_7_brief_forbidden_phrases(
        body_no_faq + "\n\n" + _fm_faq_answers, brief_meta["forbidden_phrases"]))
    results.append(check_4_8_source_attribution(body_no_faq))
    # 4.9 now takes post_type + hub_anchor for satellite hub-IATA check
    results.append(check_4_9_flight_cta(
        body, brief_meta["expected_flight_cta_count"],
        post_type=post_type, hub_anchor=hub_anchor,
    ))
    results.append(check_4_10_images(
        frontmatter, body,
        brief_meta["post_type"],
        day_count=brief_meta.get("day_count"),
        list_item_count=brief_meta.get("list_item_count"),
        pipeline_stage=pipeline_stage,
    ))
    results.append(check_4_11_multi_destination(body, brief_meta["multi_destination_required"]))
    results.append(check_4_12_frontmatter_readiness(frontmatter, pipeline_stage=pipeline_stage))

    # NEW satellite-specific checks (return n/a for non-satellite post types)
    results.append(check_4_13_satellite_anchor_count(body_no_faq, post_type=post_type))
    results.append(check_4_14_satellite_day_cap(body_no_faq, post_type=post_type))
    results.append(check_4_15_sibling_deeplink(
        body_no_faq, post_type=post_type,
        sibling_brief_slug=sibling_brief_slug, sibling_status=sibling_status,
        hub_anchor=hub_anchor,
    ))

    # NEW Rule A check (all post types) — pipeline vocabulary forbidden in body + FAQ answers
    results.append(check_4_16_pipeline_vocabulary(frontmatter, body_no_faq, post_type=post_type))

    # Step 6 contract: primary-first destinations (rule applies for satellites
    # because brief.destination_iata = hub IATA for satellite briefs)
    results.append(check_6_12_destinations_primary_first(frontmatter, brief_meta))

    return results


# ============================================================
# Real-brief parsing (fix: the gate parses the ACTUAL brief instead of a
# hardcoded Porto fixture). The check functions are unchanged — only the CLI
# driver and this parser are new.
# ============================================================

def _derive_cta_count(b):
    """Expected FlightCTA count from the brief: one entry CTA, plus an onward CTA
    only when flight_cta_onward is a real IATA (null/None = rail or no onward flight)."""
    if isinstance(b.get("expected_flight_cta_count"), int):
        return b["expected_flight_cta_count"]
    onward = b.get("flight_cta_onward")
    return 1 + (1 if onward not in (None, "", "null") else 0)


_AVOID_CUES = re.compile(
    r"(retire|avoid|skip|don'?t use|do not use|drop the|ban(?:ned)?|forbidden|"
    r"never (?:use|say|write)|steer (?:clear|hard) (?:of|around))", re.IGNORECASE)


# Generic words that must never be treated as a forbidden phrase on their own —
# a bare common word word-boundary-matches everywhere and would false-fail 4.7.
_GENERIC_SINGLE = {
    "it", "this", "that", "these", "those", "they", "them", "the", "a", "an",
    "is", "are", "was", "were", "be", "one", "you", "your", "do", "done", "here",
    "there", "now", "then", "some", "any", "all", "and", "or", "but", "so",
}


def _extract_notes_forbidden_phrases(raw):
    """Fallback when the brief YAML carries no `forbidden_phrases:` list — pull quoted
    phrases that sit in a sentence with an avoidance cue (retire/avoid/skip/...).
    Single-word captures must be contentful (not a generic stopword), since 4.7
    word-boundary-matches each phrase against the draft."""
    phrases = []
    # A quoted phrase is treated as forbidden ONLY when an avoid-cue sits immediately next to it
    # (just before the opening quote — "avoid 'X'", "do not use 'X'" — or just after the closing
    # quote — "'X' framing (banned)"). This proximity rule is what keeps an APPROVED term that
    # merely shares a sentence with a ban from being swept up. Example (Ripoll brief): in
    # "...draw-naming (the 'Bible in stone' portal), not ... 'off the beaten path' framing (banned)"
    # only "off the beaten path" (adjacent to "banned") is forbidden — "Bible in stone" is not.
    # Phrases after a replacement cue ("use X instead") are the sanctioned alternatives — excluded.
    replacement_cue = re.compile(r"\b(use|instead|rather than|replace with|prefer)\b", re.IGNORECASE)
    quote_re = re.compile(r"[\"“”']([^\"“”']{2,40})[\"“”']")
    for sent in re.split(r"(?<=[.;\n])", raw):
        if not _AVOID_CUES.search(sent):
            continue
        rc = replacement_cue.search(sent)
        cutoff = rc.start() if rc else len(sent)
        for m in quote_re.finditer(sent):
            if m.start() >= cutoff:
                continue  # sanctioned replacement, not a forbidden term
            before = sent[max(0, m.start() - 28):m.start()]
            after = sent[m.end():m.end() + 24]
            if not (_AVOID_CUES.search(before) or _AVOID_CUES.search(after)):
                continue  # no ban adjacent — an approved/quoted term, not a forbidden one
            q = m.group(1).strip()
            if re.search(r"[\d€$£]", q):
                continue  # prices/numbers are not forbidden vocabulary — skip quoted figures
            words = q.split()
            if not (1 <= len(words) <= 5):
                continue
            if len(words) == 1 and (q.lower() in _GENERIC_SINGLE or len(q) < 4):
                continue
            if q.lower() not in {p.lower() for p in phrases}:
                phrases.append(q)
    return phrases


def parse_brief_meta(brief_path, pipeline_stage="publish-ready"):
    """Parse a real Treverra brief (.md with a fenced ```yaml block + prose notes)
    into the brief_meta dict the checks consume. Hybrid forbidden_phrases: use the
    brief YAML's `forbidden_phrases:` if present, else parse them from the prose notes."""
    raw = Path(brief_path).read_text(encoding="utf-8")
    m = re.search(r"```ya?ml\s*\n(.*?)```", raw, re.DOTALL)
    if not m:
        raise ValueError("No fenced ```yaml block found in brief: " + str(brief_path))
    if not _HAS_PYYAML:
        raise RuntimeError("PyYAML is required to parse the brief YAML block (pip install pyyaml).")
    b = yaml.safe_load(m.group(1)) or {}

    fp = b.get("forbidden_phrases")
    if not fp:
        fp = _extract_notes_forbidden_phrases(raw)

    day = None
    dm = re.search(r"(\d+)\s*[- ]?\s*day", str(b.get("title") or ""), re.IGNORECASE)
    if dm:
        day = int(dm.group(1))

    return {
        "pipeline_stage": pipeline_stage,
        "post_type": b.get("post_type"),
        "sub_shape": b.get("sub_shape"),
        "length_floor": b.get("length_floor"),
        "expected_flight_cta_count": _derive_cta_count(b),
        "day_count": day,
        "list_item_count": b.get("list_item_count"),
        "multi_destination_required": bool(b.get("multi_destination_caveat_required")),
        "forbidden_phrases": fp or [],
        "destination_iata": b.get("destination_iata"),
        "related_destinations": b.get("related_destinations") or [],
        "hub_anchor": b.get("hub_anchor"),
        "sibling_brief_slug": b.get("sibling_brief_slug"),
        "sibling_status": b.get("sibling_status"),
    }


if __name__ == "__main__":
    import argparse

    # Bundled self-test fixture (Porto 3-day). Used ONLY when --brief is omitted.
    # This is a FIXTURE, not real brief parsing — pass --brief for any real post.
    SELFTEST_BRIEF_META = {
        "post_type": "gateway-primer-itinerary",
        "length_floor": 1800,
        "expected_flight_cta_count": 1,
        "day_count": 3,
        "multi_destination_required": False,
        "forbidden_phrases": BRIEF_FORBIDDEN_PHRASES,
        "destination_iata": "OPO",
        "related_destinations": ["LIS"],
        "pipeline_stage": "publish-ready",
    }

    ap = argparse.ArgumentParser(description="post-qa-reviewer programmatic gate")
    ap.add_argument("draft", nargs="?", help="draft path (positional, back-compat)")
    ap.add_argument("--draft", dest="draft_opt", help="draft path")
    ap.add_argument("--brief", help="real brief (.md). Omit to run the Porto self-test fixture.")
    ap.add_argument("--stage", default="publish-ready", help="pipeline_stage: publish-ready | polished")
    args = ap.parse_args()

    draft_path = args.draft_opt or args.draft
    if not draft_path:
        ap.error("a draft path is required (positional or --draft)")

    if args.brief:
        brief_meta = parse_brief_meta(args.brief, pipeline_stage=args.stage)
    else:
        brief_meta = dict(SELFTEST_BRIEF_META)
        brief_meta["pipeline_stage"] = args.stage
        sys.stderr.write("[warn] no --brief supplied; using the Porto SELF-TEST fixture. "
                         "Pass --brief <path> to QA a real post.\n")

    results = run_programmatic_gate(draft_path, brief_meta)
    print(json.dumps(results, indent=2))
