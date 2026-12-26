/* Booking widget, talks to the Top Shelf CRM booking API.
   Local dev (served by the CRM on localhost) uses the same origin; the live
   site uses the production CRM (CORS for the site lives in the CRM's cors.php).
   Availability is grouped by day, each with a YYYY-MM-DD `key` in the calendar's
   timezone, so the month grid is built from server keys, never from browser-
   timezone parsing that could shift a day. The visitor is only ever told they're
   booked when the server actually confirms it. */
(function () {
  var CRM = (location.hostname === 'localhost' || location.hostname === '127.0.0.1')
    ? location.origin
    : 'https://top-shelf-production.up.railway.app';

  var HELP = 'Please call or text <a href="tel:+14698333033" style="color:var(--acc-hi)">(469)&nbsp;833-3033</a> and we&rsquo;ll get you booked.';
  var CONSENT = 'Yes, text me. By checking this box, I agree to receive SMS text messages from Top Shelf Business Solutions (follow-ups about my request, appointment reminders, account updates, and occasional offers) at the number provided. Message frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of purchase. See our <a href="privacy.html">Privacy Policy</a>, <a href="terms.html">Terms</a> and <a href="privacy.html#sms-terms">SMS Terms</a>.';
  var DOW = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa'];
  var el = document.getElementById('bk-widget');

  var cal = null, days = [], byKey = {}, view = null, selectedKey = null, slot = null;

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }
  function monthIdx(k) { var p = k.split('-'); return (+p[0]) * 12 + (+p[1] - 1); }

  function stateHTML(icon, title, body) {
    return '<div class="bk-state">' + icon + '<h3>' + title + '</h3><p>' + body + '</p></div>';
  }

  function load() {
    fetch(CRM + '/api/booking/slots', { headers: { 'Accept': 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (!d || !d.ok || !d.days || !d.days.length) {
          el.innerHTML = stateHTML('', 'No open times right now', 'We&rsquo;re booked up at the moment. ' + HELP);
          return;
        }
        cal = d.calendar; days = d.days;
        byKey = {}; days.forEach(function (x) { byKey[x.key] = x; });
        var p = days[0].key.split('-'); view = { y: +p[0], m: +p[1] };
        renderCalendar();
      })
      .catch(function () {
        el.innerHTML = stateHTML('', 'We couldn&rsquo;t load the calendar', 'Something went wrong on our end. ' + HELP);
      });
  }

  function header() {
    return '<div class="bk-cal-name">' + esc(cal.name) + '</div>' +
           '<div class="bk-cal-meta">' + cal.duration_minutes + '-minute call &middot; times in ' + esc(cal.timezone) + '</div>' +
           '<div class="bk-divider"></div>';
  }

  function renderCalendar() {
    var first = monthIdx(days[0].key), last = monthIdx(days[days.length - 1].key);
    var cur = view.y * 12 + (view.m - 1);
    var canPrev = cur > first, canNext = cur < last;
    var label = new Date(view.y, view.m - 1, 1).toLocaleDateString(undefined, { month: 'long', year: 'numeric' });
    var daysIn = new Date(view.y, view.m, 0).getDate();
    var lead = new Date(view.y, view.m - 1, 1).getDay();

    var cells = '';
    for (var i = 0; i < lead; i++) cells += '<div></div>';
    for (var dd = 1; dd <= daysIn; dd++) {
      var key = view.y + '-' + pad(view.m) + '-' + pad(dd);
      cells += byKey[key]
        ? '<div class="bk-day is-open" role="button" tabindex="0" data-day="' + key + '">' + dd + '</div>'
        : '<div class="bk-day is-closed">' + dd + '</div>';
    }

    el.innerHTML = header() +
      '<div class="bk-head">' +
        '<button class="bk-nav-btn" data-nav="-1" ' + (canPrev ? '' : 'disabled') + ' aria-label="Previous month"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg></button>' +
        '<div class="bk-month">' + label + '</div>' +
        '<button class="bk-nav-btn" data-nav="1" ' + (canNext ? '' : 'disabled') + ' aria-label="Next month"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg></button>' +
      '</div>' +
      '<div class="bk-dow">' + DOW.map(function (d) { return '<span>' + d + '</span>'; }).join('') + '</div>' +
      '<div class="bk-grid">' + cells + '</div>' +
      '<p class="bk-hint">Highlighted dates have openings.</p>';
  }

  function renderTimes() {
    var day = byKey[selectedKey];
    var times = day.slots.map(function (s) {
      return '<button class="bk-time" data-time="' + esc(s.iso) + '" data-label="' + esc(s.label) + '">' + esc(s.label) + '</button>';
    }).join('');
    el.innerHTML = header() +
      '<div class="bk-head" style="margin-bottom:1.1rem">' +
        '<div><div style="font-family:var(--body);font-weight:500;color:var(--text);font-size:.92rem">' + esc(day.date) + '</div>' +
        '<div style="font-size:.78rem;color:var(--muted)">Choose a time</div></div>' +
        '<button class="bk-back" data-back="cal"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg> Back</button>' +
      '</div>' +
      '<div class="bk-times">' + times + '</div>';
  }

  function renderForm() {
    el.innerHTML = header() +
      '<div class="bk-selected"><span>' + esc(byKey[selectedKey].date) + ' &middot; ' + esc(slot.label) + '</span>' +
        '<button class="bk-change" data-back="times">change</button></div>' +
      '<form id="bk-form" autocomplete="on">' +
        '<div class="bk-field"><input name="first_name" placeholder="Your name" required></div>' +
        '<div class="bk-field"><input name="email" type="email" placeholder="Email"></div>' +
        '<div class="bk-field"><input name="phone" type="tel" placeholder="Phone"></div>' +
        '<div class="bk-consent"><input type="checkbox" id="bk-sms" name="sms_consent" value="yes"><label for="bk-sms">' + CONSENT + '</label></div>' +
        '<button type="submit" class="btn btn-main bk-submit">Confirm booking <span class="arr">&rarr;</span></button>' +
        '<p class="bk-msg" id="bk-msg" role="alert"></p>' +
        '<p style="font-size:.74rem;color:var(--muted);text-align:center;margin-top:.2rem">Your number is used to confirm your call, and for texts only if you tick the box.</p>' +
      '</form>';
  }

  function submit(form) {
    var msg = document.getElementById('bk-msg');
    var btn = form.querySelector('button[type="submit"]');
    var email = form.email.value.trim(), phone = form.phone.value.trim();
    msg.className = 'bk-msg';
    if (!email && !phone) { msg.className = 'bk-msg err'; msg.textContent = 'Add an email or phone so we can confirm.'; return; }
    btn.disabled = true; var label = btn.innerHTML; btn.textContent = 'Booking…';

    fetch(CRM + '/api/booking', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({ first_name: form.first_name.value.trim(), email: email, phone: phone, slot: slot.iso, sms_consent: form.sms_consent.checked })
    })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (d) {
        if (d && d.ok) {
          if (window.tsTrack) window.tsTrack('book_call');
          el.innerHTML = stateHTML(
            '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M8 12.5 11 15.5 16 9"/></svg>',
            'You&rsquo;re booked',
            (d.when ? '<strong style="color:var(--text)">' + esc(d.when) + '</strong><br>' : '') + 'We&rsquo;ll be in touch to confirm. You can close this page.'
          );
          return;
        }
        btn.disabled = false; btn.innerHTML = label;
        msg.className = 'bk-msg err'; msg.innerHTML = 'That time didn&rsquo;t go through. ' + HELP;
      })
      .catch(function () {
        btn.disabled = false; btn.innerHTML = label;
        msg.className = 'bk-msg err'; msg.innerHTML = 'We couldn&rsquo;t reach our server. ' + HELP;
      });
  }

  // Event delegation for the whole widget.
  el.addEventListener('click', function (e) {
    var day = e.target.closest('[data-day]');
    if (day) { selectedKey = day.getAttribute('data-day'); renderTimes(); return; }
    var t = e.target.closest('[data-time]');
    if (t) { slot = { iso: t.getAttribute('data-time'), label: t.getAttribute('data-label') }; renderForm(); return; }
    var nav = e.target.closest('[data-nav]');
    if (nav && !nav.disabled) {
      var idx = view.y * 12 + (view.m - 1) + (+nav.getAttribute('data-nav'));
      view = { y: Math.floor(idx / 12), m: (idx % 12) + 1 }; renderCalendar(); return;
    }
    var back = e.target.closest('[data-back]');
    if (back) { if (back.getAttribute('data-back') === 'cal') { selectedKey = null; renderCalendar(); } else { slot = null; renderTimes(); } }
  });
  el.addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.key === ' ') && e.target.closest('[data-day]')) { e.preventDefault(); e.target.click(); }
  });
  el.addEventListener('submit', function (e) { e.preventDefault(); submit(e.target); });

  load();
})();
