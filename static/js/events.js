/* Filters for the AI events list (/events/).
   Without JavaScript every entry shows with its dates. With it:
   - past events and closed calls are hidden (by the reader's own date, so the page
     stays right between builds), unless "Show past events and closed calls" is ticked;
   - search, kind, region, country, topic, free, community-run, online and Linda's groups filter the rows;
   - choosing a region keeps only that region's countries in the country list;
   - the filters are kept in the address, so a filtered view can be shared;
   - the counts in the hero are filters too: one kind at a time, a second click shows everything,
     and "Countries" opens the country filter;
   - a topic on a row is a filter too: one click shows only that topic, a second click shows all;
   - a group's call that is open all year stays open; once the date of its current call has
     passed, only that date is taken away.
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
    if (row.hasAttribute('data-allyear')) {
      var runs = mode === 'cfp' && row.querySelector('.ev-when .ev-time');
      if (runs) runs.parentNode.removeChild(runs);
      return;
    }
    row.setAttribute('data-over', '');
    var tags = row.querySelector('.ev-tags');
    if (!tags) return;
    var badge = document.createElement('span');
    badge.className = 'ev-badge ev-badge--over';
    badge.textContent = mode === 'cfp' ? 'Closed' : 'Past';
    tags.appendChild(badge);
  });

  var keys = ['q', 'kind', 'region', 'country', 'topic', 'free', 'community', 'online', 'linda', 'past'];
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
    var region = value('region');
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
      var h = sec.querySelector('h2[id]');
      var link = h && app.querySelector('.ev-aside a[href="#' + h.id + '"]');
      if (link) link.parentNode.hidden = !on;
      Array.prototype.forEach.call(sec.querySelectorAll('[data-ev]'), function (row) {
        var ds = row.dataset;
        var ok = on &&
          (past || !row.hasAttribute('data-over')) &&
          (!region || ds.region === region) &&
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
    markChips(kind, country);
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

  var chips = Array.prototype.slice.call(document.querySelectorAll('[data-ev-kind], [data-ev-country]'));
  function markChips(kind, country) {
    chips.forEach(function (c) {
      var on = c.hasAttribute('data-ev-kind') ? c.getAttribute('data-ev-kind') === kind : !!country;
      c.classList.toggle('is-active', on);
      if (on) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current');
    });
  }
  // Bring the filters into view when they are off screen, so the reader sees the list change.
  function reveal(smooth) {
    var top = form.getBoundingClientRect().top;
    if (top < 0 || top > window.innerHeight * 0.6) form.scrollIntoView({ behavior: smooth ? 'smooth' : 'auto', block: 'start' });
  }
  chips.forEach(function (c) {
    c.addEventListener('click', function (e) {
      e.preventDefault();
      if (c.hasAttribute('data-ev-kind')) {
        var k = c.getAttribute('data-ev-kind');
        form.elements.kind.value = form.elements.kind.value === k ? '' : k;
        apply(false);
        reveal(true);
        return;
      }
      var sel = form.elements.country;
      reveal(false);
      sel.focus({ preventScroll: true });
      if (sel.showPicker) { try { sel.showPicker(); } catch (err) { /* focus is enough */ } }
    });
  });

  // A topic on a row filters by that topic; a second click on the same topic shows all.
  app.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-ev-topic]') : null;
    if (!t) return;
    e.preventDefault();
    var k = t.getAttribute('data-ev-topic');
    form.elements.topic.value = form.elements.topic.value === k ? '' : k;
    apply(false);
    reveal(true);
  });

  // A region keeps only its own countries in the country list (optgroups carry the region).
  function fitCountries() {
    var region = value('region');
    var sel = form.elements.country;
    Array.prototype.forEach.call(sel.querySelectorAll('optgroup'), function (g) {
      var on = !region || g.label === region;
      g.hidden = !on;
      g.disabled = !on;
    });
    var opt = sel.options[sel.selectedIndex];
    if (opt && opt.parentNode.tagName === 'OPTGROUP' && opt.parentNode.disabled) sel.value = '';
  }
  form.elements.region.addEventListener('change', fitCountries);
  fitCountries();

  form.hidden = false;
  form.addEventListener('input', function () { apply(false); });
  form.addEventListener('change', function () { apply(false); });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  apply(true);
})();
