#!/usr/bin/env node
/**
 * import-post.js — Treverra blog post importer (REBUILT 2026-05-30)
 *
 * Rebuilt from the post-import SKILL.md contract after the original was lost in a
 * factory reset. It reproduces the CLI surface, output strings, and DB behavior the
 * `post-import` and `post-publish-flow` skills parse against. Verify against a dry-run
 * before trusting it for real writes.
 *
 * Usage:
 *   node import-post.js <path-to-polished-draft.md> [--dry-run] [--yes] [--env dev|prod] [--publish-at <ISO>]
 *
 *   --dry-run      Validate + slug-check only. No DB writes. (skills always run this first)
 *   --yes          Auto-accept an existing-slug overwrite (no interactive prompt).
 *   --env          Target environment. Defaults to dev. prod requires retyping the project name.
 *   --publish-at   Optional future time to schedule publishing (also reads frontmatter
 *                  `published_at`). Bare datetimes are Argentina time, e.g. 2026-06-15T09:00.
 *                  Omit to import as a draft. Must be in the future.
 *
 * Env (.env in this directory — see .env.example):
 *   SUPABASE_DEV_URL, SUPABASE_DEV_SERVICE_ROLE_KEY
 *   SUPABASE_PROD_URL, SUPABASE_PROD_SERVICE_ROLE_KEY
 *   IMPORT_CREATED_BY   (uuid stamped into created_by on insert)
 */

'use strict';

const fs = require('fs');
const path = require('path');
const readline = require('readline');

require('dotenv').config({ path: path.join(__dirname, '.env') });

let yaml, createClient;
try {
  yaml = require('js-yaml');
  ({ createClient } = require('@supabase/supabase-js'));
} catch (e) {
  console.error('✗ Reading file: missing dependencies. Run `npm install` in ' + __dirname);
  process.exit(1);
}

// ---- Project refs (dev is the only skill-driven target) --------------------
const PROJECTS = {
  dev: { ref: 'cxqcdjbuxetwecztmkxe', name: 'treverra-dev' },
  prod: { ref: 'nzbykztosjmemkosgokq', name: 'treverra-prod' },
};

const KNOWN_POST_TYPES = [
  'gateway-primer-itinerary',
  'gateway-primer-listicle',
  'treverra-promote',
  'satellite-day-card',
  'satellite-weekend-card',
];

const REQUIRED_FRONTMATTER = ['slug', 'title', 'meta_description', 'post_type', 'length_floor', 'destinations'];

// ---- JWT redaction (defense in depth; skill also redacts) ------------------
const JWT_RE = /eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+/g;
const redact = (s) => String(s).replace(JWT_RE, '[REDACTED-JWT]');
const out = (s = '') => process.stdout.write(redact(s) + '\n');
const fail = (s) => { process.stderr.write(redact(s) + '\n'); };

// ---- Arg parsing -----------------------------------------------------------
function parseArgs(argv) {
  const args = { file: null, dryRun: false, yes: false, env: 'dev', publishAt: null };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dry-run') args.dryRun = true;
    else if (a === '--yes') args.yes = true;
    else if (a === '--env') args.env = (argv[++i] || '').toLowerCase();
    else if (a.startsWith('--env=')) args.env = a.slice('--env='.length).toLowerCase();
    else if (a === '--publish-at') args.publishAt = argv[++i] || '';
    else if (a.startsWith('--publish-at=')) args.publishAt = a.slice('--publish-at='.length);
    else if (!a.startsWith('--') && !args.file) args.file = a;
  }
  return args;
}

// Resolve an optional scheduled-publish time. Precedence: --publish-at flag,
// then frontmatter `published_at`. A bare datetime with no timezone (e.g.
// "2026-06-15T09:00") is interpreted as Argentina time (UTC-3, the scheduling
// timezone); an explicit offset or Z is honored as-is. Must be in the future —
// omit it to import as a draft, or use the admin Publish button to go live now.
function resolvePublishAt(cliVal, fmVal) {
  const raw = (cliVal ?? fmVal ?? '').toString().trim();
  if (!raw) return { iso: null };
  const bareLocal = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?$/.test(raw);
  const d = new Date(bareLocal ? `${raw}-03:00` : raw);
  if (Number.isNaN(d.getTime())) {
    return {
      error: `Invalid --publish-at value "${raw}". Use ISO 8601 — e.g. 2026-06-15T09:00 (Argentina) or 2026-06-15T12:00:00Z.`,
    };
  }
  if (d.getTime() <= Date.now()) {
    return {
      error: `--publish-at must be in the future (got ${d.toISOString()}). Omit it to import as a draft, or use the admin Publish button to go live now.`,
    };
  }
  return { iso: d.toISOString() };
}

// ---- Frontmatter parsing ---------------------------------------------------
function splitFrontmatter(raw) {
  // Expect a leading YAML block delimited by --- ... ---
  if (!raw.startsWith('---')) return { fm: null, body: raw };
  const end = raw.indexOf('\n---', 3);
  if (end === -1) return { fm: null, body: raw };
  const fmText = raw.slice(3, end).replace(/^\n/, '');
  let body = raw.slice(end + 4);
  body = body.replace(/^\r?\n/, '');
  let fm;
  try {
    fm = yaml.load(fmText) || {};
  } catch (e) {
    return { fm: undefined, body, fmError: e.message };
  }
  return { fm, body };
}

function wordCount(s) {
  return (s.trim().match(/\S+/g) || []).length;
}

// Strip pipeline-report HTML comments (e.g. the POLISHER REPORT block) from the body.
// These are working notes for the admin reviewer; they must not land in body_markdown
// or count toward the length floor. Non-report HTML comments are left untouched.
function stripPipelineReports(body) {
  let stripped = 0;
  const result = body.replace(/<!--[\s\S]*?-->[ \t]*\r?\n?/g, (m) => {
    if (/POLISHER REPORT/i.test(m)) { stripped++; return ''; }
    return m;
  });
  return { body: stripped ? result.replace(/^\s+/, '') : body, stripped };
}

// ---- Async prompt ----------------------------------------------------------
function prompt(question) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((resolve) => rl.question(question, (ans) => { rl.close(); resolve(ans); }));
}

// ---- Main ------------------------------------------------------------------
async function main() {
  const args = parseArgs(process.argv.slice(2));

  if (!args.file) {
    fail('✗ Reading file: no draft path provided. Usage: node import-post.js <path> [--dry-run] [--yes] [--env dev|prod]');
    process.exit(1);
  }
  if (!['dev', 'prod'].includes(args.env)) {
    fail(`✗ Reading file: unknown --env "${args.env}". Use dev or prod.`);
    process.exit(1);
  }

  // ---- Validation step 1: Reading file ----
  const draftPath = path.resolve(args.file);
  let raw;
  try {
    raw = fs.readFileSync(draftPath, 'utf8');
  } catch (e) {
    fail(`✗ Reading file failed: ${e.message}`);
    process.exit(1);
  }

  // ---- Validation step 2: Frontmatter present & parseable ----
  const { fm, body: rawBody, fmError } = splitFrontmatter(raw);
  const { body, stripped: reportsStripped } = stripPipelineReports(rawBody);
  if (fm === null) {
    fail('✗ Frontmatter missing: draft must begin with a YAML frontmatter block delimited by ---.');
    process.exit(1);
  }
  if (fm === undefined) {
    fail(`✗ Frontmatter unparseable: ${fmError}`);
    process.exit(1);
  }

  // ---- Validation step 3: Required fields present ----
  const missing = REQUIRED_FRONTMATTER.filter((k) => fm[k] === undefined || fm[k] === null || fm[k] === '');
  if (missing.length) {
    fail(`✗ Validation step 3 (required fields) failed: missing frontmatter field(s): ${missing.join(', ')}`);
    process.exit(1);
  }

  // ---- Validation step 4: slug & post_type shape ----
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(String(fm.slug))) {
    fail(`✗ Validation step 4 (slug format) failed: "${fm.slug}" is not a kebab-case slug.`);
    process.exit(1);
  }
  if (!KNOWN_POST_TYPES.includes(String(fm.post_type))) {
    fail(`✗ Validation step 4 (post_type) failed: "${fm.post_type}" is not one of ${KNOWN_POST_TYPES.join(', ')}.`);
    process.exit(1);
  }

  // ---- Validation step 5: body length floor ----
  const floor = Number(fm.length_floor) || 0;
  const words = wordCount(body);
  if (words < floor) {
    fail(`✗ Validation step 5 (length floor) failed: body has ${words} words, below length_floor ${floor}.`);
    process.exit(1);
  }

  // ---- Validation step 6: faqs / tags shape ----
  let faqs = fm.faqs ?? null;
  if (faqs !== null && !Array.isArray(faqs)) {
    fail('✗ Validation step 6 (faqs shape) failed: faqs must be a list of {question, answer} objects.');
    process.exit(1);
  }
  let tags = fm.tags ?? [];
  if (!Array.isArray(tags)) {
    fail('✗ Validation step 6 (tags shape) failed: tags must be a list.');
    process.exit(1);
  }

  // Normalize destinations -> list of IATA codes (uppercase)
  const destinations = (Array.isArray(fm.destinations) ? fm.destinations : [fm.destinations])
    .map((d) => (typeof d === 'string' ? d : (d && (d.iata || d.iata_code))) || '')
    .map((s) => String(s).trim().toUpperCase())
    .filter(Boolean);
  if (!destinations.length) {
    fail('✗ Validation step 7 (destinations valid) failed: no IATA codes found in destinations.');
    process.exit(1);
  }

  // ---- Connect to Supabase ----
  const proj = PROJECTS[args.env];
  const url = process.env[args.env === 'prod' ? 'SUPABASE_PROD_URL' : 'SUPABASE_DEV_URL'];
  const key = process.env[args.env === 'prod' ? 'SUPABASE_PROD_SERVICE_ROLE_KEY' : 'SUPABASE_DEV_SERVICE_ROLE_KEY'];
  if (!url || !key) {
    fail(`✗ Reading file: missing ${args.env.toUpperCase()} Supabase credentials in .env (see .env.example).`);
    process.exit(1);
  }
  const supabase = createClient(url, key, { auth: { persistSession: false } });

  // ---- prod confirmation gate (interactive, never bypassed by --yes) ----
  if (args.env === 'prod' && !args.dryRun) {
    out(`You are about to write to PROD (${proj.name}).`);
    const typed = await prompt(`Retype the project name "${proj.name}" to proceed: `);
    if (typed.trim() !== proj.name) {
      fail('✗ Prod confirmation failed: project name mismatch. Aborting.');
      process.exit(1);
    }
  }

  // ---- Validation step 7: destinations valid against airports table ----
  const { data: airportRows, error: airportErr } = await supabase
    .from('airports')
    .select('iata_code')
    .in('iata_code', destinations);
  if (airportErr) {
    fail(`✗ Validation step 7 (destinations valid) failed: ${airportErr.message}`);
    process.exit(1);
  }
  const knownIatas = new Set((airportRows || []).map((r) => r.iata_code));
  const unknown = destinations.filter((d) => !knownIatas.has(d));
  if (unknown.length) {
    fail(`✗ Validation step 7 (destinations valid) failed: unknown IATA(s): ${unknown.join(', ')}`);
    process.exit(1);
  }

  if (reportsStripped) {
    out(`Note: stripped ${reportsStripped} pipeline-report comment(s) (POLISHER REPORT) from the body before import.`);
  }
  out('Validation: ✓ all 7 steps passed.');

  // ---- Slug check ----
  const { data: existing, error: slugErr } = await supabase
    .from('posts')
    .select('id, published_at')
    .eq('slug', fm.slug)
    .maybeSingle();
  if (slugErr) {
    fail(`✗ Slug check failed: ${slugErr.message}`);
    process.exit(1);
  }

  if (existing) {
    out(`Slug check: existing post found (id=${existing.id}) for slug "${fm.slug}".`);
  } else {
    out(`Slug check: no existing post for slug "${fm.slug}".`);
  }

  // ---- Resolve optional scheduled publish time ----
  const pub = resolvePublishAt(args.publishAt, fm.published_at);
  if (pub.error) {
    fail(`✗ ${pub.error}`);
    process.exit(1);
  }
  const publishAt = pub.iso; // ISO string (future) or null
  if (publishAt) out(`Publish-at: ${publishAt} (will publish automatically; hidden until then)`);

  // ---- Dry run stops here ----
  if (args.dryRun) {
    out('✓ Dry run — no DB writes performed.');
    process.exit(0);
  }

  // ---- Interactive overwrite gate (skipped with --yes) ----
  if (existing && !args.yes) {
    const ans = await prompt('Update existing post? [y/N] ');
    if (!/^y(es)?$/i.test(ans.trim())) {
      out('Import cancelled — slug conflict not overwritten.');
      process.exit(0);
    }
  }

  // ---- Build the posts row ----
  const now = new Date().toISOString();
  const postRow = {
    slug: fm.slug,
    title: fm.title,
    body_markdown: body,
    hero_image_url: fm.hero_image_url ?? null,
    hero_image_alt: fm.hero_image_alt ?? null,
    meta_description: fm.meta_description,
    og_image_url: fm.og_image_url ?? fm.hero_image_url ?? null,
    tags,
    faqs,
    updated_at: now,
  };

  let postId;
  let action;
  try {
    if (existing) {
      // Preserve id, created_at, created_by, and (unless --publish-at is given)
      // the existing published_at on update.
      const updateRow = publishAt ? { ...postRow, published_at: publishAt } : postRow;
      const { error } = await supabase.from('posts').update(updateRow).eq('id', existing.id);
      if (error) throw new Error(`UPDATE posts failed: ${error.message}`);
      postId = existing.id;
      action = 'updated existing post';
    } else {
      const insertRow = {
        ...postRow,
        created_at: now,
        created_by: process.env.IMPORT_CREATED_BY || null,
        // No --publish-at → lands as a draft; admin clicks Publish or Schedule.
        // With --publish-at → scheduled; goes live automatically at that time.
        published_at: publishAt,
      };
      const { data, error } = await supabase.from('posts').insert(insertRow).select('id').single();
      if (error) throw new Error(`INSERT posts failed: ${error.message}`);
      postId = data.id;
      action = 'inserted new post';
    }
  } catch (e) {
    fail(`✗ Import failed: ${e.message}`);
    process.exit(1);
  }

  // ---- Reconcile post_destinations (delete-then-insert) ----
  try {
    const { error: delErr } = await supabase.from('post_destinations').delete().eq('post_id', postId);
    if (delErr) {
      out('✗ Reconcile post_destinations: delete step failed.');
      out('');
      out(`PARTIAL WRITE: the posts row succeeded but post_destinations did not fully apply.`);
      out(`Post ID: ${postId}`);
      out(`Destinations not deleted: ${destinations.join(', ')}`);
      out('Recovery: re-run this script (it is safe to repeat — posts UPDATE is idempotent and destinations are reconciled).');
      process.exit(1);
    }
    // Stagger created_at by 1s in frontmatter order: the site derives the PRIMARY
    // destination as the first row ordered by created_at ASC (derivePrimaryDestination.ts).
    // A single batch insert would give every row the same timestamp and break the tie
    // arbitrarily (the Naples-tagged-as-Rome bug, 2026-06-07).
    const destBase = Date.now();
    const rows = destinations.map((iata, i) => ({
      post_id: postId,
      iata_code: iata,
      created_at: new Date(destBase + i * 1000).toISOString(),
    }));
    const { error: insErr } = await supabase.from('post_destinations').insert(rows);
    if (insErr) {
      out(`✗ INSERT post_destinations failed (iatas=${destinations.join(',')}): ${insErr.message}`);
      out('');
      out('PARTIAL WRITE: the posts row succeeded but post_destinations did not fully apply.');
      out(`Post ID: ${postId}`);
      out(`Destinations not inserted: ${destinations.join(', ')}`);
      out('Recovery: re-run this script (it is safe to repeat — posts UPDATE is idempotent and destinations are reconciled).');
      process.exit(1);
    }
  } catch (e) {
    out(`✗ ${e.message}`);
    out('');
    out('PARTIAL WRITE: the posts row succeeded but post_destinations did not fully apply.');
    out(`Post ID: ${postId}`);
    out(`Destinations not inserted: ${destinations.join(', ')}`);
    out('Recovery: re-run this script (it is safe to repeat).');
    process.exit(1);
  }

  // ---- Success ----
  out('✓ Import complete.');
  out(`Post ID: ${postId}`);
  out(`Slug: ${fm.slug}`);
  out(`Status: ${publishAt ? `scheduled for ${publishAt}` : 'draft'}`);
  out(`Action: ${action}`);
  out(
    publishAt
      ? `Next: review at /admin/posts/${postId} — it will publish automatically at the scheduled time.`
      : `Next: review and click Publish (or Schedule) at /admin/posts/${postId}`,
  );
  process.exit(0);
}

main().catch((e) => {
  fail(`✗ Import failed: ${e && e.message ? e.message : e}`);
  process.exit(1);
});
