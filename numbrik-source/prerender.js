// Pre-render every calculator into its static HTML (Dec 21, 2026).
// Googlebot and anyone without JavaScript used to get "Loading calculator…". This loads each built page
// in Chromium, lets app.js render the calculator with its default values and result, and writes that
// markup back into #toolBody. app.js still re-renders on load, so behaviour for visitors is unchanged.
// Usage: node prerender.js <distDir> <port>
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const dist = path.resolve(process.argv[2] || 'dist'), port = +(process.argv[3] || 8799);
const PLACEHOLDER = /<p class="loading">(?:Loading calculator…|Rechner wird geladen …)<\/p>/;
const TYPES = {'.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.ico': 'image/x-icon', '.xml': 'application/xml'};
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0].split('#')[0]);
  let f = path.join(dist, p);
  if (!f.startsWith(dist)) { res.writeHead(403); return res.end(); }
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, {'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream'});
  fs.createReadStream(f).pipe(res);
});
function walk(d, out = []) {
  for (const e of fs.readdirSync(d, {withFileTypes: true})) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p, out); else if (e.name === 'index.html') out.push(p);
  }
  return out;
}
(async () => {
  await new Promise(r => server.listen(port, r));
  const files = walk(dist).filter(f => PLACEHOLDER.test(fs.readFileSync(f, 'utf8')));
  const browser = await chromium.launch();
  const ctx = await browser.newContext({locale: 'en-US', timezoneId: 'America/New_York'});
  await ctx.route(/^(?!http:\/\/localhost)/, r => r.abort());
  const page = await ctx.newPage();
  let ok = 0, fail = [];
  for (const f of files) {
    const url = `http://localhost:${port}/` + path.relative(dist, path.dirname(f)).split(path.sep).join('/') + '/';
    try {
      await page.goto(url.replace(/\/\/$/, '/'), {waitUntil: 'load'});
      await page.waitForFunction(() => { const b = document.getElementById('toolBody'); return b && !b.querySelector('.loading') && b.children.length > 0; }, null, {timeout: 8000});
      await page.waitForTimeout(150);
      const html = await page.evaluate(() => document.getElementById('toolBody').innerHTML);
      if (!html || /Loading calculator|Rechner wird geladen/.test(html)) throw new Error('empty render');
      const src = fs.readFileSync(f, 'utf8');
      fs.writeFileSync(f, src.replace(PLACEHOLDER, () => html));
      ok++;
    } catch (e) { fail.push(path.relative(dist, f) + ': ' + e.message.split('\n')[0]); }
  }
  await browser.close(); server.close();
  console.log(`prerendered ${ok}/${files.length}`);
  if (fail.length) { console.log('FAILED:\n' + fail.join('\n')); process.exitCode = 1; }
})();
