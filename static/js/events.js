/* Filters for the AI events list (/events/).
   Without JavaScript every entry shows with its dates. With it:
   - past events and closed calls are hidden (by the reader's own date, so the page
     stays right between builds), unless "Show past events and closed calls" is ticked;
   - search, kind, country, topic, free, community-run, online and Linda's groups filter the rows;
   - the filters are kept in the address, so a filtered view can be shared.
   Nothing is fetched: the rows are already on the page. */
(function () {
  'use strict';
  var app = document.getElementById('ev-app');
  if (!app) return;
  var form = app.querySelector('.ev-filters');
  if (!form) return;
  var count = form.querySelector('.ev-count');
  var sections = Array.prototype.slice.call(app.querySelectorAll('[data-ev-sec]'));

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  var d = new Date();
  var today = d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());

  Array.prototype.forEach.call(app.querySelectorAll('[data-ev]'), function (row) {
    var mode = row.getAttribute('data-mode');
    var date = mode === 'cfp' ? row.getAttribute('data-closes') : row.getAttribute('data-end');
    if (!date || date >= today) return;
    row.setAttribute('data-over', '');
    var tags = row.querySelector('.ev-tags');
    if (!tags) return;
    var badge = document.createElement('span');
    badge.className = 'ev-badge ev-badge--over';
    badge.textContent = mode === 'cfp' ? 'Closed' : 'Past';
    tags.appendChild(badge);
  });

  var keys = ['q', 'kind', 'country', 'topic', 'free', 'community', 'online', 'linda', 'past'];
  function value(name) {
    var el = form.elements[name];
    return el.type === 'checkbox' ? el.checked : el.value;
  }

  var params = new URLSearchParams(window.location.search);
  keys.forEach(function (k) {
    var el = form.elements[k];
    if (!el || !params.has(k)) return;
    if (el.type === 'checkbox') el.checked = params.get(k) === '1';
    else el.value = params.get(k);
  });

  function apply(keepAddress) {
    var q = value('q').trim().toLowerCase();
    var kind = value('kind');
    var country = value('country');
    var topic = value('topic');
    var free = value('free');
    var community = value('community');
    var online = value('online');
    var linda = value('linda');
    var past = value('past');
    var shown = {};
    sections.forEach(function (sec) {
      var on = !kind || kind === sec.getAttribute('data-ev-sec');
      var n = 0;
      sec.hidden = !on;
      Array.prototype.forEach.call(sec.querySelectorAll('[data-ev]'), function (row) {
        var ds = row.dataset;
        var ok = on &&
          (past || !row.hasAttribute('data-over')) &&
          (!country || ds.country === country) &&
          (!topic || (' ' + ds.topics + ' ').indexOf(' ' + topic + ' ') > -1) &&
          (!free || ds.cost === 'free') &&
          (!community || ds.org === 'community') &&
          (!online || ds.att === 'online' || ds.att === 'hybrid') &&
          (!linda || ds.linda === '1') &&
          (!q || ds.text.indexOf(q) > -1);
        row.hidden = !ok;
        if (ok) { n += 1; shown[ds.id] = true; }
      });
      var empty = sec.querySelector('.ev-empty');
      if (empty) empty.hidden = !on || n > 0;
    });
    // An event with an open call shows twice (as a call and as an event): count it once.
    var total = Object.keys(shown).length;
    count.textContent = total + (total === 1 ? ' entry' : ' entries');
    if (keepAddress) return;
    var out = new URLSearchParams();
    keys.forEach(function (k) {
      var v = value(k);
      if (v === true) out.set(k, '1');
      else if (v && v !== false) out.set(k, v);
    });
    var qs = out.toString();
    window.history.replaceState(null, '', window.location.pathname + (qs ? '?' + qs : '') + window.location.hash);
  }

  form.hidden = false;
  form.addEventListener('input', function () { apply(false); });
  form.addEventListener('change', function () { apply(false); });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  apply(true);
})();
