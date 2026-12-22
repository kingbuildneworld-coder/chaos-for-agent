#!/usr/bin/env node
/**
 * English edition (/en) render checks — runs the real Worker (src/index.js)
 * against local repo files, the same way check_rendered_artifacts.mjs does.
 *
 * Checks:
 *   - /en, /en/tags, /en/search, /en/llms.txt, /en/feed.xml respond as expected
 *   - every en/articles/*.md in en/articles/index.json renders: html lang="en",
 *     self canonical, inLanguage "en", English read-aloud widget, no Chinese UI
 *     text outside <article> (the 中文 language-switch label is allowed),
 *     .md returns text/markdown
 *   - hreflang pairs are reciprocal: en article with zh_slug <-> zh article
 *   - a zh article without an English counterpart links its switch to /en
 *   - the author's Chinese name never appears in rendered English output
 *
 * Usage: node scripts/check_en_edition.mjs      exit 0 = pass, 1 = failures
 */
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join, resolve } from 'node:path';
import { tmpdir } from 'node:os';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const REPO_RAW = 'https://raw.githubusercontent.com/kingbuildneworld-coder/chaos-for-agent/main';
globalThis.fetch = async (url) => {
  const s = String(url);
  if (s.startsWith(REPO_RAW)) {
    let rel = s.slice(REPO_RAW.length).replace(/^\//, '');
    try { rel = decodeURIComponent(rel); } catch (_) {}
    const p = join(ROOT, rel);
    if (existsSync(p)) return new Response(readFileSync(p));
    return new Response('Not Found', { status: 404 });
  }
  return new Response('offline', { status: 503 });
};
const tmp = join(tmpdir(), `en-edition-check-${process.pid}.mjs`);
writeFileSync(tmp, readFileSync(join(ROOT, 'src', 'index.js'), 'utf8'));
const worker = (await import(`file://${tmp}`)).default;

async function get(path, headers = {}) {
  const r = await worker.fetch(new Request(`https://bi-chao.com${path}`, { headers }), {}, {});
  return { status: r.status, type: r.headers.get('content-type') || '', loc: r.headers.get('location') || '', text: await r.text() };
}

let failed = 0;
const ok = (cond, name, detail = '') => {
  if (!cond) failed++;
  console.log(`  ${cond ? '✓' : '✗'} ${name}${detail ? ' — ' + detail : ''}`);
};
const FORBIDDEN = '\u6bd5\u8d85';
const CJK = /[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]+/g;
function cjkOutsideArticle(html) {
  const stripped = html
    .replace(/<article>[\s\S]*?<\/article>/, '')
    .replace(/<aside class="toc-sidebar">[\s\S]*?<\/aside>/, '')
    .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/g, '')
    .replace(/<div class="related-nav">[\s\S]*?<\/div>\s*<footer>/, '<footer>')
    .replace(/<title>[\s\S]*?<\/title>/, '')
    .replace(/<meta [^>]*>/g, '')
    .replace(/<body [^>]*>/, '')
    .replace(/>中文(版)?<\/a>/g, '></a>');
  return stripped.match(CJK) || [];
}

const enIndexPath = join(ROOT, 'en', 'articles', 'index.json');
const enArticles = existsSync(enIndexPath) ? JSON.parse(readFileSync(enIndexPath, 'utf8')) : [];
console.log(`English articles in index: ${enArticles.length}`);

// ---- list pages
{
  const r = await get('/en');
  ok(r.status === 200 && /<html lang="en">/.test(r.text), '/en renders with html lang="en"');
  ok(r.text.includes('hreflang="zh-CN" href="https://bi-chao.com/"') && r.text.includes('hreflang="en" href="https://bi-chao.com/en"'), '/en has hreflang pair with /');
  ok(cjkOutsideArticle(r.text.replace(/<main[\s\S]*<\/main>/, '')).length === 0, '/en chrome has no Chinese UI text', cjkOutsideArticle(r.text).slice(0, 3).join(' '));
  ok(/>Listen<\/button>/.test(r.text) && r.text.includes("'en-US'"), '/en gets the English read-aloud widget');
  const zh = await get('/');
  ok(zh.text.includes('hreflang="en" href="https://bi-chao.com/en"') && zh.text.includes('href="/en" hreflang="en"'), '/ links to /en (hreflang + switch)');
  ok(/>朗读<\/button>/.test(zh.text), '/ keeps the Chinese read-aloud widget');
  const slash = await get('/en/');
  ok(slash.status === 301 && slash.loc === 'https://bi-chao.com/en', '/en/ redirects to /en');
  const tags = await get('/en/tags');
  ok(tags.status === 200 && /<html lang="en">/.test(tags.text), '/en/tags renders');
  const s = await get('/en/search?q=bank&format=json');
  let js = null; try { js = JSON.parse(s.text); } catch (_) {}
  ok(js && Array.isArray(js.results) && js.results.every(x => x.url.startsWith('https://bi-chao.com/en/articles/')), '/en/search JSON returns /en URLs only');
  const llms = await get('/en/llms.txt');
  ok(llms.status === 200 && llms.text.startsWith('# chaos-for-agent — English edition'), '/en/llms.txt renders');
  const nf = await get('/en/does-not-exist');
  ok(nf.status === 404 && /<html lang="en">/.test(nf.text), '/en/* unknown path → English 404');
  const sm = await get('/en/sitemap.xml');
  ok(sm.status === 301, '/en/sitemap.xml redirects to the shared sitemap');
}

// ---- articles
const zhIndex = JSON.parse(readFileSync(join(ROOT, 'articles', 'index.json'), 'utf8'));
for (const a of enArticles) {
  const url = `https://bi-chao.com/en/articles/${a.slug}`;
  const r = await get(`/en/articles/${a.slug}`);
  console.log(`- ${a.slug}`);
  ok(r.status === 200, 'renders 200', String(r.status));
  ok(/<html lang="en">/.test(r.text), 'html lang="en"');
  ok(r.text.includes(`<link rel="canonical" href="${url}">`), 'self-referencing canonical');
  ok(/"inLanguage": "en"/.test(r.text) && !/translationOfWork|workTranslation/.test(r.text), 'JSON-LD inLanguage en, no translation properties');
  ok(!r.text.includes(FORBIDDEN), "author's Chinese name absent");
  const cjk = cjkOutsideArticle(r.text);
  ok(cjk.length === 0, 'no Chinese UI text outside the article body', cjk.slice(0, 5).join(' '));
  ok(/>Listen<\/button>/.test(r.text), 'English read-aloud button');
  if (a.zh_slug) {
    const zhUrl = `https://bi-chao.com/articles/${a.zh_slug}`;
    ok(r.text.includes(`hreflang="zh-CN" href="${zhUrl}"`) && r.text.includes(`hreflang="x-default" href="${zhUrl}"`), 'hreflang zh-CN + x-default → zh article');
    ok(r.text.includes(`href="/articles/${a.zh_slug}" hreflang="zh-CN"`), 'language switch → zh article');
    const zh = await get(`/articles/${a.zh_slug}`);
    ok(zh.text.includes(`hreflang="en" href="${url}"`) && zh.text.includes(`href="/en/articles/${a.slug}" hreflang="en"`), 'zh article links back (hreflang + switch)');
  } else {
    ok(!r.text.includes('hreflang="x-default"'), 'no hreflang pair without zh_slug');
  }
  const md = await get(`/en/articles/${a.slug}.md`);
  ok(md.status === 200 && md.type.startsWith('text/markdown'), '.md returns text/markdown');
}

// ---- a zh article without an English counterpart
{
  const paired = new Set(enArticles.map(a => a.zh_slug).filter(Boolean));
  const lone = zhIndex.find(a => !paired.has(a.slug));
  if (lone) {
    const r = await get(`/articles/${lone.slug}`);
    ok(r.text.includes('href="/en" hreflang="en"') && !r.text.includes('hreflang="x-default"'), `zh article without counterpart (${lone.slug}) switches to /en, no hreflang pair`);
  }
}

console.log(failed ? `\n❌ ${failed} check(s) failed` : '\n✅ English edition checks passed');
process.exit(failed ? 1 : 0);
