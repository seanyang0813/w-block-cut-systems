// DOM-contract tests only. This is not browser layout/visual QA.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { existsSync } from 'node:fs';

const html = readFileSync(new URL('./review-map.html', import.meta.url), 'utf8');
assert(Buffer.byteLength(html) < 2_000_000);
assert(!/<!doctype|<html|<head|<body|document\.currentScript|\bfetch\s*\(|XMLHttpRequest|WebSocket/i.test(html));
assert(!/\\"|\\n/.test(html), 'fragment contains escaped rather than literal markup');
const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(x => x[1]);
assert.equal(new Set(ids).size, ids.length);
const script = html.match(/<script>([\s\S]*?)<\/script>/)?.[1];
assert(script);
const detail = { textContent: '' };
const evidencePanel = { hidden: true };
const paperLink = { textContent: '', href: '' };
const reportLink = { href: '' };
const artifactLink = { hidden: false, href: '' };
const command = { textContent: '', hidden: false };
class Button {
  constructor(kind, value, label, position) {
    this.dataset = { [kind]: value }; this.label = label; this.position = position;
    this.attributes = {}; this.listeners = {};
  }
  setAttribute(key, value) { this.attributes[key] = value; }
  addEventListener(event, callback) { this.listeners[event] = callback; }
  click() { assert(this.listeners.click); this.listeners.click(); }
}
const buttons = [...html.matchAll(/<button\b([^>]*)>([\s\S]*?)<\/button>/g)].map(match => {
  const data = match[1].match(/data-(view|claim)="([^"]+)"/);
  assert(data, 'unmodeled button');
  return new Button(data[1], data[2], match[2], match.index);
});
const controls = buttons.filter(x => x.dataset.view);
const claims = buttons.filter(x => x.dataset.claim);
const panelMatches = [...html.matchAll(/<div class="review-view" data-panel="([^"]+)"([^>]*)>/g)];
const panels = panelMatches.map((match, i) => ({ dataset: { panel: match[1] },
  hidden: /hidden/.test(match[2]), start: match.index,
  end: panelMatches[i+1]?.index ?? html.indexOf('<div class="review-legend') }));
assert.equal(controls.length, 3); assert.equal(panels.length, 3);
const root = {
  querySelectorAll(selector) {
    if (selector === '[data-claim]') return claims;
    if (selector === '[data-view]') return controls;
    if (selector === '[data-panel]') return panels;
    throw new Error('unknown selector '+selector);
  },
  querySelector(selector) {
    if (selector === '[data-detail]') return detail;
    if (selector === '[data-evidence]') return evidencePanel;
    if (selector === '[data-paper]') return paperLink;
    if (selector === '[data-report]') return reportLink;
    if (selector === '[data-artifact]') return artifactLink;
    if (selector === '[data-command]') return command;
    const claim = selector.match(/^\[data-claim="([^"]+)"\]$/);
    if (claim) return claims.find(x => x.dataset.claim === claim[1]);
    const panel = selector.match(/^\[data-panel="([^"]+)"\] \[data-claim\]$/);
    if (panel) {
      const item = panels.find(x => x.dataset.panel === panel[1]);
      return claims.find(x => x.position > item.start && x.position < item.end);
    }
    throw new Error('unknown selector '+selector);
  }
};
vm.runInNewContext(script, { document: { getElementById(id) {
  assert.equal(id, 'matsumoto-review-map'); return root;
} }, location: { protocol: 'file:', pathname: fileURLToPath(new URL('./index.html', import.meta.url)) } }, { timeout: 1000 });
assert.match(detail.textContent, /Section 2 derives/);
assert.equal(evidencePanel.hidden, false);
const paperCheckpoint = JSON.parse(readFileSync(new URL('./PAPER_CHECKPOINT.json', import.meta.url)));
assert(paperCheckpoint.paper_finished_before_app_revision);
for (const [path, digest] of [['./PAPER.tex', paperCheckpoint.source_sha256],
    ['../../output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf', paperCheckpoint.pdf_sha256]]) {
  assert.equal(createHash('sha256').update(readFileSync(new URL(path, import.meta.url))).digest('hex'), digest);
}
let resourceLinks = 0;
let replayCommands = 0;
const httpTargets = new Set();
for (const claim of claims) {
  claim.click();
  assert.equal(typeof detail.textContent, 'string');
  assert(detail.textContent.length > 60);
  assert.equal(claims.filter(x => x.attributes['aria-pressed'] === 'true').length, 1);
  const target = new URL(paperLink.href, import.meta.url);
  assert(existsSync(target));
  const page = Number(target.hash.replace('#page=', ''));
  assert(page >= 1 && page <= paperCheckpoint.pages);
  assert(paperLink.textContent.includes('p. '+page));
  assert(existsSync(new URL(reportLink.href, import.meta.url)));
  for (const href of [paperLink.href, reportLink.href]) {
    const served = new URL(href, 'http://127.0.0.1:8765/review/matsumoto-relative/index.html');
    served.hash = '';
    httpTargets.add(served.href);
  }
  resourceLinks += 2;
  if (!artifactLink.hidden) {
    assert(existsSync(new URL(artifactLink.href, import.meta.url)));
    httpTargets.add(new URL(artifactLink.href, 'http://127.0.0.1:8765/review/matsumoto-relative/index.html').href);
    resourceLinks += 1;
  }
  if (!command.hidden) {
    assert.match(command.textContent, /^uv run python reports\/diagnostics\/[a-z0-9_]+\.py$/);
    assert(existsSync(new URL('../../'+command.textContent.replace('uv run python ', ''), import.meta.url)));
    replayCommands += 1;
  }
}
for (const control of controls) {
  control.click();
  assert.equal(panels.filter(x => !x.hidden).length, 1);
  assert.equal(panels.find(x => !x.hidden).dataset.panel, control.dataset.view);
}
claims.find(x => x.dataset.claim === 'parent').click();
assert.match(detail.textContent, /Only the displayed residue A is obstructed/);
claims.find(x => x.dataset.claim === 'withdrawn').click();
assert.match(detail.textContent, /^WITHDRAWN/);
// The inline host has no repository URL base. Do not expose broken links.
vm.runInNewContext(script, { document: { getElementById() { return root; } },
  location: { protocol: 'https:', pathname: '/inline-review' } }, { timeout: 1000 });
assert.equal(evidencePanel.hidden, true);
const standalone = readFileSync(new URL('./index.html', import.meta.url), 'utf8');
assert(!/<iframe|<script[^>]*\bsrc=/i.test(standalone));
assert(standalone.includes(html));
let httpChecked = 0;
if (process.argv.includes('--http')) {
  for (const href of httpTargets) {
    const response = await fetch(href, { method: 'HEAD' });
    assert.equal(response.status, 200, href);
    if (href.endsWith('.pdf')) assert.match(response.headers.get('content-type'), /application\/pdf/);
    httpChecked += 1;
  }
  const response = await fetch('http://127.0.0.1:8765/review/matsumoto-relative/index.html');
  assert.equal(await response.text(), standalone);
  const pdf = await fetch('http://127.0.0.1:8765/output/pdf/MATSUMOTO_RELATIVE_COMPARISON.pdf');
  assert.equal(createHash('sha256').update(Buffer.from(await pdf.arrayBuffer())).digest('hex'), paperCheckpoint.pdf_sha256);
}
console.log(JSON.stringify({ schema: 'matsumoto-review-app-contract/v2',
  topics_checked: controls.length, claim_occurrences_checked: claims.length,
  unique_claims_checked: new Set(claims.map(x => x.dataset.claim)).size,
  primary_interactions_update_detail: true, panel_visibility_checked: true,
  paper_checkpoint_hashes_checked: 2, paper_resource_links_checked: resourceLinks,
  replay_commands_checked: replayCommands, standalone_navigation_not_sandboxed: true,
  broken_repository_links_hidden_in_inline_host: true,
  loopback_http_resources_checked: httpChecked,
  network_requests_in_fragment: false, browser_layout_verified: false,
  scope: 'source and simulated DOM contracts only; in-app browser unavailable' }, null, 2));
