/* Publications page: type filter, search, and the detail panel (title, abstract, venue, publisher logo). */
(function () {
  function readJSON(id) {
    var el = document.getElementById(id);
    try { return JSON.parse(el ? el.textContent : 'null'); } catch (e) { return null; }
  }
  var pubs = readJSON('pub-data') || [];
  var meta = readJSON('pub-meta') || {};
  var publishers = readJSON('pub-publishers') || {};
  var logoBase = window.PUB_LOGO_BASE || '/assets/logos/publishers/';
  var byId = {};
  pubs.forEach(function (p) { byId[p.id] = p; });

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function boldName(s) { return esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>'); }
  function plain(s) { return String(s || '').replace(/\*\*/g, ''); }
  var TYPE = { journal: 'Journal article', conference: 'Conference paper', book: 'Book' };

  /* ---------- Filters and search ---------- */
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip-btn'));
  var search = document.getElementById('pub-search');
  var items = Array.prototype.slice.call(document.querySelectorAll('.pub'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('.pub-group'));
  var years = Array.prototype.slice.call(document.querySelectorAll('.year'));
  var empty = document.getElementById('pub-empty');
  var current = 'all';

  function apply() {
    var q = (search && search.value || '').trim().toLowerCase();
    var terms = q ? q.split(/\s+/) : [];
    var shown = 0;
    items.forEach(function (li) {
      var okType = current === 'all' || li.getAttribute('data-type') === current;
      var hay = li.getAttribute('data-search') || '';
      var okText = terms.every(function (t) { return hay.indexOf(t) !== -1; });
      li.hidden = !(okType && okText);
      if (!li.hidden) shown++;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector('.pub:not([hidden])'); });
    years.forEach(function (y) { y.hidden = !y.querySelector('.pub:not([hidden])'); });
    if (empty) empty.hidden = shown !== 0;
  }
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      current = c.getAttribute('data-filter');
      chips.forEach(function (o) { o.setAttribute('aria-pressed', String(o === c)); });
      apply();
    });
  });
  if (search) search.addEventListener('input', apply);

  /* ---------- Detail panel ---------- */
  var dlg = document.getElementById('pub-dialog');
  if (!dlg) return;
  var $ = function (id) { return document.getElementById(id); };
  var lastFocus = null, openId = null;

  function paperLink(p, m) {
    var doi = p.doi || (m && m.doi);
    if (doi) return 'https://doi.org/' + doi;
    if (m && m.url) return m.url;
    return 'https://scholar.google.com/scholar?q=' + encodeURIComponent('"' + p.title + '"');
  }
  function citation(p, m) {
    var authors = plain(p.authors);
    var where = p.type === 'book' ? (p.venue + (p.details ? ', ' + p.details : '')) : (p.venue + (p.details ? ', ' + p.details : ''));
    var doi = p.doi || (m && m.doi);
    return authors + (p.role === 'editor' ? ', Eds.' : '') + ', "' + p.title + '," ' + where + ', ' + p.year + '.' + (doi ? ' doi: ' + doi + '.' : '');
  }
  function flash(btn, text) {
    var old = btn.textContent; btn.textContent = text;
    setTimeout(function () { btn.textContent = old; }, 1600);
  }
  function copy(text, btn) {
    var done = function () { flash(btn, 'Copied'); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy:', text); });
    } else { window.prompt('Copy:', text); }
  }

  function open(id, push) {
    var p = byId[id]; if (!p) return;
    var m = meta[id] || {};
    var pub = publishers[p.publisher];
    var logo = $('pd-logo'), logoWrap = logo.parentNode;
    if (pub) { logo.src = logoBase + pub.logo; logo.alt = pub.name; logoWrap.hidden = false; }
    else { logo.removeAttribute('src'); logo.alt = ''; logoWrap.hidden = true; }
    $('pd-meta').textContent = (TYPE[p.type] || '') + ' · ' + p.year + (pub ? ' · ' + pub.name : '');
    $('pd-title').textContent = p.title;
    $('pd-authors').innerHTML = (p.role === 'editor' ? '<span class="pub__role">Editors:</span> ' : '') + boldName(p.authors);
    $('pd-venue').innerHTML = '<em>' + esc(p.venue) + '</em>' + (p.details ? ', ' + esc(p.details) : '');
    var award = $('pd-award');
    if (p.award) { award.hidden = false; award.textContent = p.award; } else { award.hidden = true; }
    var link = paperLink(p, m);
    var abs = $('pd-abstract');
    if (m.abstract) {
      abs.innerHTML = String(m.abstract).split(/\n{2,}/).map(function (para) { return '<p>' + esc(para) + '</p>'; }).join('');
    } else {
      abs.innerHTML = '<p class="pd__muted">The abstract is available on the publisher’s website. <a href="' + esc(link) + '" target="_blank" rel="noopener">Read it there</a>.</p>';
    }
    $('pd-link').href = link;
    $('pd-link').firstChild.textContent = (p.doi || m.doi) ? 'View paper' : 'Find paper';
    $('pd-cite').onclick = function () { copy(citation(p, m), this); };
    $('pd-share').onclick = function () { copy(location.origin + location.pathname + '#' + id, this); };
    openId = id;
    if (!dlg.open) {
      lastFocus = document.activeElement;
      if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
      document.documentElement.classList.add('no-scroll');
    }
    dlg.scrollTop = 0;
    if (push && location.hash !== '#' + id) history.pushState(null, '', '#' + id);
  }
  function close(fromHash) {
    if (!dlg.open) return;
    if (dlg.close) dlg.close(); else dlg.removeAttribute('open');
  }
  dlg.addEventListener('close', function () {
    document.documentElement.classList.remove('no-scroll');
    if (openId && location.hash === '#' + openId) history.pushState(null, '', location.pathname + location.search);
    openId = null;
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  });
  $('pd-close').addEventListener('click', function () { close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });   // click outside the card

  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('[data-open]') : null;
    if (!a) return;
    e.preventDefault();
    open(a.getAttribute('data-open'), true);
  });
  function fromHash() {
    var id = decodeURIComponent((location.hash || '').slice(1));
    if (byId[id]) open(id, false);
    else if (dlg.open && !/^y-/.test(id)) close(true);
  }
  window.addEventListener('hashchange', fromHash);
  window.addEventListener('popstate', fromHash);
  fromHash();
})();
