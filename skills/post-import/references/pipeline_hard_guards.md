# Pipeline hard guards

These guards apply to any skill that writes to Supabase or invokes the import script. Both `post-import` and `post-publish-flow` carry a copy of this file in their `references/` folder.

## Prod refusal

The pipeline targets **dev only**. Dev project: `cxqcdjbuxetwecztmkxe`. Refuse any invocation that signals prod via env var, flag, project ID, or path. Use this exact refusal text:

> This skill is dev-only. Prod imports remain a manual operation, run from a Terminal session against the prod project. Refusing this invocation.

Do not weaken or paraphrase the refusal. Do not log secrets or service-role keys.

## Path confinement

Only operate on draft files inside `/Treverra/`. Reject paths outside that root (`/etc/`, `/Users/.../Documents/Other/`, etc.) before any read or write. The check is a literal string-prefix test on the absolute path.

## File-shape gate

When a skill consumes a polished draft as input, the draft MUST have:
- YAML frontmatter delimited by `---` at the top
- Required keys: `slug`, `title`, `meta_description`, `post_type`, `length_floor`, `destinations`, `tags`, `faqs`
- Hero fields resolved (polished mode): `hero_image_url`, `hero_image_alt`, `hero_image_caption`, `hero_image_credit`

Reject any draft missing the required keys with: "Polished draft is missing required frontmatter keys: {keys}. Run the polisher and confirm image URLs are filled before importing."
