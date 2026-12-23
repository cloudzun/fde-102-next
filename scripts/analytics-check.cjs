// Offline regression: no Google script is fetched and no analytics is sent.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const roots = process.argv.slice(2);
if (!roots.length) roots.push(path.resolve(__dirname, '..'));
for (const root of roots) {
  const source = fs.readFileSync(path.join(root, 'javascripts/analytics.js'), 'utf8');
  function boot(url, material = true, readyState = 'complete') {
    let notify;
    const scripts = [], listeners = {};
    const document = {
      title: 'Home', referrer: 'https://example.com/', readyState,
      createElement: () => ({}), head: { appendChild: s => scripts.push(s) },
      addEventListener: (name, cb) => { listeners[name] = cb; }
    };
    const context = {
      window: { location: new URL(url) }, document,
      ...(material ? { document$: { subscribe: cb => { notify = cb; cb(); } } } : {})
    };
    vm.createContext(context);
    vm.runInContext(source, context);
    return {
      context, scripts,
      views: () => (context.window.dataLayer || []).filter(x => x[0] === 'event' && x[1] === 'page_view'),
      navigate: (url, title) => { context.window.location = new URL(url); document.title = title; notify(); },
      mount: () => notify(), ready: () => listeners.DOMContentLoaded(),
      rerun: () => vm.runInContext(source, context)
    };
  }
  for (const prefix of ['fde-course', 'fde-102']) {
    const home = `https://www.cloudzun.com/${prefix}/`;
    const s = boot(home);
    assert.equal(s.views().length, 1, 'one initial page view');
    assert.equal(s.scripts.length, 1);
    assert.equal(s.scripts[0].async, true);
    assert.equal(s.scripts[0].src, 'https://www.googletagmanager.com/gtag/js?id=G-DSM77VN7ZQ');
    assert.equal(s.context.window.dataLayer[1][2].send_page_view, false);
    assert.equal(s.views()[0][2].page_referrer, 'https://example.com/');
    s.mount(); s.rerun();
    assert.equal(s.views().length, 1);
    assert.equal(s.scripts.length, 1);
    s.navigate(home + '#intro', 'Home');
    assert.equal(s.views().length, 1, 'anchor is not a new view');
    s.navigate(home + 'textbook/chapter/?utm_source=test#section', 'Chapter');
    assert.equal(s.views().length, 2);
    assert.equal(s.views()[1][2].page_title, 'Chapter');
    assert.equal(s.views()[1][2].page_location, home + 'textbook/chapter/?utm_source=test');
    assert.equal(s.views()[1][2].page_referrer, home);
    s.navigate(home, 'Home');
    assert.equal(s.views().length, 3, 'back navigation is counted');
    s.navigate(home + 'textbook/chapter/', 'Chapter');
    assert.equal(s.views().length, 4, 'forward navigation is counted');
    assert.equal(boot(home, false).views().length, 1);
    const fallback = boot(home, false, 'loading');
    assert.equal(fallback.views().length, 0);
    fallback.ready();
    assert.equal(fallback.views().length, 1);
  }
  for (const url of ['http://localhost:8000/fde-102/', 'file:///fde-102/index.html',
    'https://preview.example/fde-course/', 'https://www.cloudzun.com/other/',
    'http://www.cloudzun.com/fde-102/']) {
    const s = boot(url);
    assert.equal(s.views().length, 0, url);
    assert.equal(s.scripts.length, 0, url);
  }
  assert.equal(boot('https://cloudzun.com/fde-102/').views().length, 1);
  const config = fs.readFileSync(path.join(root, 'mkdocs.yml'), 'utf8');
  assert.equal((config.match(/- javascripts\/analytics\.js/g) || []).length, 1);
  assert.ok(!/provider:\s*google/.test(config), 'no second GA integration');
  const builtScript = path.join(root, 'site/javascripts/analytics.js');
  assert.equal(fs.readFileSync(builtScript, 'utf8'), source, 'build includes current script');
  const html = fs.readFileSync(path.join(root, 'site/index.html'), 'utf8');
  assert.equal((html.match(/src="[^"]*javascripts\/analytics\.js"/g) || []).length, 1);
  assert.ok(!html.includes('id="__analytics"'), 'no duplicate Material tracker');
  assert.ok(html.indexOf('assets/javascripts/bundle.') < html.indexOf('javascripts/analytics.js'), 'Material loads first');
  console.log(`PASS: ${root} — initial/instant/back/forward/anchors/duplicates/local/build`);
}
