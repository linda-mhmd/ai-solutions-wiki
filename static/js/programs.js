/* Filters for the community programs list (/community-programs/).
   Without JavaScript every entry shows with its status. With it:
   - ended programs are hidden unless "Show ended programs" is ticked;
   - search, kind, status, topic, "for" and free filter the rows;
   - the filters are kept in the address, so a filtered view can be shared;
   - the counts in the hero are filters too: one status at a time, a second click shows everything;
   - a topic on a row is a filter too: one click shows only that topic, a second click shows all.
   Nothing is fetched: the rows are already on the page. */
(function () {
  'use strict';
  var app = document.getElementById('pg-app');
  if (!app) return;
  var form = app.querySelector('.ev-filters');
  if (!form) return;
  var count = form.querySelector('.ev-count');
  var sections = Array.prototype.slice.call(app.querySelectorAll('[data-pg-sec]'));
  var keys = ['q', 'kind', 'status', 'topic', 'for', 'free', 'ended'];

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

  function has(list, v) { return (' ' + list + ' ').indexOf(' ' + v + ' ') > -1; }

  function apply(keepAddress) {
    var q = value('q').trim().toLowerCase();
    var kind = value('kind');
    var status = value('status');
    var topic = value('topic');
    var who = value('for');
    var free = value('free');
    var ended = value('ended') || status === 'ended';
    var total = 0, hiddenEnded = 0;
    sections.forEach(function (sec) {
      var on = !kind || kind === sec.getAttribute('data-pg-sec');
      var n = 0;
      Array.prototype.forEach.call(sec.querySelectorAll('[data-pg]'), function (row) {
        var ds = row.dataset;
        var pass = on &&
          (!status || ds.status === status) &&
          (!topic || has(ds.topics, topic)) &&
          (!who || has(ds['for'], who)) &&
          (!free || ds.cost === 'free') &&
          (!q || ds.text.indexOf(q) > -1);
        var ok = pass && (ended || ds.status !== 'ended');
        row.hidden = !ok;
        if (ok) n += 1;
        else if (pass) hiddenEnded += 1;
      });
      sec.hidden = !on || n === 0;
      var h = sec.querySelector('h2[id]');
      var link = h && app.querySelector('.ev-aside a[href="#' + h.id + '"]');
      if (link) link.parentNode.hidden = sec.hidden;
      total += n;
    });
    count.textContent = total + (total === 1 ? ' program shown' : ' programs shown') +
      (hiddenEnded ? ', ' + hiddenEnded + ' ended ' + (hiddenEnded === 1 ? 'program' : 'programs') + ' hidden' : '');
    markChips(status);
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

  var chips = Array.prototype.slice.call(document.querySelectorAll('[data-pg-status]'));
  function markChips(status) {
    chips.forEach(function (c) {
      var on = c.getAttribute('data-pg-status') === status;
      c.classList.toggle('is-active', on);
      if (on) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current');
    });
  }
  // Bring the filters into view when they are off screen, so the reader sees the list change.
  function reveal() {
    var top = form.getBoundingClientRect().top;
    if (top < 0 || top > window.innerHeight * 0.6) form.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  chips.forEach(function (c) {
    c.addEventListener('click', function (e) {
      e.preventDefault();
      var s = c.getAttribute('data-pg-status');
      form.elements.status.value = form.elements.status.value === s ? '' : s;
      apply(false);
      reveal();
    });
  });

  // A topic on a row filters by that topic; a second click on the same topic shows all.
  app.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-pg-topic]') : null;
    if (!t) return;
    e.preventDefault();
    var k = t.getAttribute('data-pg-topic');
    form.elements.topic.value = form.elements.topic.value === k ? '' : k;
    apply(false);
    reveal();
  });

  form.hidden = false;
  form.addEventListener('input', function () { apply(false); });
  form.addEventListener('change', function () { apply(false); });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  apply(true);
})();
