#!/usr/bin/env node
/**
 * Tell Bing (through IndexNow) which pages a push has added or changed.
 *
 * Run by .github/workflows/indexnow.yml after each push to main. It is separate from
 * the Cloudflare build, so a failure here can never stop the site from deploying.
 *
 *   node scripts/indexnow.mjs <old-lastmod.json> <changed-files.txt>
 *   DRY_RUN=1 shows what would be sent without sending it.
 *
 * KEY is public by design: it must match the name and contents of public/<KEY>.txt,
 * which is how Bing checks that the message comes from this site. Never delete that file.
 */
import { readFileSync } from 'node:fs';

const KEY = '63730924e49e987a0a7e56fcdf7aa6ba';
const HOST = 'heritagejoiners.co.uk';
const SITE = `https://${HOST}`;
const ENDPOINT = 'https://api.indexnow.org/indexnow';
const POLL_MS = Number(process.env.POLL_MS ?? 30_000);
const MAX_WAIT_MS = Number(process.env.MAX_WAIT_MS ?? 20 * 60_000);
const SAME_DAY_WAIT_MS = Number(process.env.SAME_DAY_WAIT_MS ?? 5 * 60_000);

const [oldMapFile, changedFilesFile] = process.argv.slice(2);
if (!oldMapFile || !changedFilesFile) {
  console.error('Usage: node scripts/indexnow.mjs <old-lastmod.json> <changed-files.txt>');
  process.exit(1);
}
const oldMap = JSON.parse(readFileSync(oldMapFile, 'utf8'));
const newMap = JSON.parse(readFileSync('src/data/lastmod.json', 'utf8'));
const sleep = (ms) => new Promise((done) => setTimeout(done, ms));

// Same file -> URL rules as scripts/update-lastmod.mjs.
const routeFor = (file) => {
  const post = file.match(/^src\/content\/blog\/(.+)\.md$/);
  if (post) return '/blog/' + post[1];
  const page = file.match(/^src\/pages\/(.+)\.astro$/);
  if (!page || page[1].includes('[')) return null;
  return page[1] === 'index' ? '/' : '/' + page[1].replace(/\/index$/, '');
};

// Pages whose date moved, plus pages edited again on a day they were already dated.
const dated = Object.keys(newMap).filter((route) => newMap[route] !== oldMap[route]);
const edited = readFileSync(changedFilesFile, 'utf8').split('\n').map((f) => routeFor(f.trim()));
const routes = [...new Set([...dated, ...edited])].filter((route) => route && newMap[route]);
if (!routes.length) {
  console.log('No pages changed, nothing to send.');
  process.exit(0);
}

// The live sitemap, as route -> date. The noindex pages are not in it, so they are never sent.
async function liveSitemap() {
  const res = await fetch(`${SITE}/sitemap-0.xml?t=${Date.now()}`, { cache: 'no-store' });
  if (!res.ok) throw new Error(`sitemap returned ${res.status}`);
  const live = new Map();
  for (const [, entry] of (await res.text()).matchAll(/<url>(.*?)<\/url>/gs)) {
    const loc = entry.match(/<loc>(.*?)<\/loc>/)?.[1];
    if (!loc) continue;
    const route = new URL(loc).pathname.replace(/(.)\/$/, '$1');
    live.set(route, entry.match(/<lastmod>(.*?)<\/lastmod>/)?.[1].slice(0, 10) ?? null);
  }
  return live;
}

// Wait until the new version is live: the sitemap then carries the new dates.
const NOINDEX = new Set(['/404', '/privacy-policy', '/facebook-data-deletion']);
const waitFor = dated.filter((route) => !NOINDEX.has(route));
if (!waitFor.length) await sleep(SAME_DAY_WAIT_MS); // no date moved, so there is nothing to watch for
const deadline = Date.now() + MAX_WAIT_MS;
let live;
for (;;) {
  let pending = waitFor;
  try {
    live = await liveSitemap();
    pending = waitFor.filter((route) => (live.get(route) ?? '') < newMap[route]);
    if (!pending.length) break;
    console.log(`Not live yet: ${pending.join(', ')}`);
  } catch (err) {
    console.log(`Could not read the live sitemap: ${err.message}`);
  }
  if (Date.now() >= deadline) {
    console.error('Gave up waiting for the new version to go live. Nothing was sent.');
    process.exit(1);
  }
  await sleep(POLL_MS);
}

const urlList = routes.filter((route) => live.has(route)).map((route) => SITE + (route === '/' ? '/' : route));
if (!urlList.length) {
  console.log('Only pages that are kept out of search changed, nothing to send.');
  process.exit(0);
}
console.log(`Pages to send (${urlList.length}):\n  ${urlList.join('\n  ')}`);
if (process.env.DRY_RUN) process.exit(0);

const res = await fetch(ENDPOINT, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `${SITE}/${KEY}.txt`, urlList }),
});
// 200 = received, 202 = received while the key is still being checked.
if (res.status !== 200 && res.status !== 202) {
  console.error(`IndexNow refused the request: ${res.status} ${await res.text()}`);
  process.exit(1);
}
console.log(`Sent. IndexNow answered ${res.status}.`);
