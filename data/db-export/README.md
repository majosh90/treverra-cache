# Treverra DB Export

Database export performed on 2026-05-30 to rebuild a lost local working directory.

**Source:** the `treverra-dev` Supabase project (project_id `cxqcdjbuxetwecztmkxe`), public schema, via the Supabase MCP `execute_sql` tool.

**Note on prod:** `treverra-prod` is currently INACTIVE and could not be exported. Everything here comes from `treverra-dev` only.

## What was exported

| Table | Rows | Destination |
|---|---|---|
| `public.posts` | 8 | `posts/<slug>.md` (one Markdown file per post, YAML frontmatter + raw body) |
| `public.post_destinations` | 16 | `post_destinations.json` |
| `public.subscribers` | 2 | `subscribers.json` |
| `public.admin_emails` | 1 | `admin_emails.json` |

## Posts (8 files in `posts/`)

- `3-days-porto-portugal-starter.md`
- `3-days-madrid-spain-starter.md`
- `3-days-lisbon-stopover-itinerary.md`
- `5-days-lisbon-algarve-train-itinerary.md`
- `10-things-to-do-reykjavik-3-days.md`
- `blue-lagoon-vs-sky-lagoon-vs-local-pools.md`
- `weekend-in-evora-from-lisbon.md`
- `weekend-in-setubal-from-lisbon.md`

Each post file carries YAML frontmatter (slug, title, tags, meta_description, hero_image_url, og_image_url, published_at, updated_at, faqs as a JSON string) followed by the raw `body_markdown` document body.

## Not exported (reference / cache data)

| Table | Rows | Reason |
|---|---|---|
| `public.airports` | 436 | Reference data — not part of working-directory state |
| `public.search_cache` | 119 | Cache data — regenerated, not part of working-directory state |
