/* Top Shelf website assistant. Chat shell, scripted fallback, lead capture and the AI hand-over.
   The CRM answers each turn when it can; the scripted replies below are the fallback. */

/* ===== Pure pieces (no DOM; node tests require these) ===== */
// Clear intent only: a question that merely contains "book" or "yes" does not start the details flow.
function chatWantsCapture(text) {
  var t = String(text || '');
  if (/\b(don'?t|do not|never|stop)\b[^.?!]*\bcall me\b/i.test(t)) return false;
  return /\b(call me|contact me|get (a|an|my) demo|sign me up|request a call)\b/i.test(t);
}

// The CRM's API: the production CRM on the live site, the page's own origin on localhost so a local run never posts a real lead.
function chatCrmUrl(path, loc) {
  var local = loc && (loc.hostname === 'localhost' || loc.hostname === '127.0.0.1');
  return (local ? loc.origin : 'https://top-shelf-production.up.railway.app') + path;
}

// A 2xx counts only when the body is JSON with ok truthy. Anything else is { ok: false }.
function chatReadReply(r) {
  if (!r || !r.ok) return Promise.resolve({ ok: false });
  return r.json().then(function (d) { return d && typeof d === 'object' ? d : { ok: false }; }, function () { return { ok: false }; });
}

// Phone field only: digits and phone punctuation, 10 to 15 digits. Returns digits (plus a leading +), or ''.
function chatCleanPhone(text) {
  var t = String(text || '').trim();
  if (!/^\+?[\d\s\-().]+$/.test(t)) return '';
  var d = t.replace(/\D/g, '');
  if (d.length < 10 || d.length > 15) return '';
  return (t.charAt(0) === '+' ? '+' : '') + d;
}

function chatLeadPayload(lead, href) {
  var payload = { name: lead.name, business: lead.business, need: lead.need, page: String(href || '').slice(0, 300), source: 'website-chat' };
  if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.contact)) payload.email = lead.contact; else payload.phone = lead.contact;
  payload.sms_consent = lead.sms === true;
  return payload;
}

if (typeof module === 'object' && module.exports) module.exports = { wantsCapture: chatWantsCapture, readReply: chatReadReply, cleanPhone: chatCleanPhone, leadPayload: chatLeadPayload, crmUrl: chatCrmUrl };

if (typeof document !== 'undefined') {

/* ===== Shell (markup + open/close) ===== */
(function () {
  if (document.getElementById('tsChatFab')) return;
  var fab = document.createElement('button');
  fab.className = 'tsc-fab'; fab.id = 'tsChatFab'; fab.type = 'button'; fab.setAttribute('aria-label', 'Chat with Top Shelf');
  fab.innerHTML = '<svg viewBox="0 0 24 24" width="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.38 8.38 0 0 1-8.5 8.5 8.5 8.5 0 0 1-3.8-.9L3 21l1.9-5.7A8.5 8.5 0 1 1 21 11.5z"/></svg>';
  var panel = document.createElement('section');
  panel.className = 'tsc-panel'; panel.id = 'tsChatPanel'; panel.setAttribute('aria-label', 'Top Shelf assistant');
  panel.innerHTML =
    '<div class="tsc-head"><div class="tsc-av"><svg viewBox="0 0 24 24" width="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 2 3 7l9 5 9-5-9-5zM3 12l9 5 9-5M3 17l9 5 9-5"/></svg></div>'
    + '<div><b>Top Shelf AI Assistant</b><span>Replies instantly</span></div>'
    + '<button type="button" aria-label="Close chat">&times;</button></div>'
    + '<div class="tsc-body" aria-live="polite"></div>'
    + '<div class="tsc-quick"></div>'
    + '<form class="tsc-foot"><input type="text" placeholder="Ask about Top Shelf" aria-label="Message" autocomplete="off"><button type="submit">Send</button></form>';
  document.body.appendChild(fab); document.body.appendChild(panel);

  var greeted = false;
  var api = {
    open: function () {
      panel.classList.add('open'); fab.style.display = 'none';
      if (!greeted && window.__tsChatGreet) { greeted = true; window.__tsChatGreet(); }
      setTimeout(function () { var i = panel.querySelector('.tsc-foot input'); if (i) i.focus(); }, 250);
    },
    close: function () {
      panel.classList.remove('open'); fab.style.display = 'grid'; fab.focus();
      if (window.__tsChatCancelCapture) window.__tsChatCancelCapture(); // closing the panel ends a half-finished details flow
    }
  };
  fab.addEventListener('click', api.open);
  panel.querySelector('.tsc-head button').addEventListener('click', api.close);
  panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') api.close(); });
  document.querySelectorAll('[data-open-chat]').forEach(function (el) {
    el.addEventListener('click', function (e) { e.preventDefault(); api.open(); });
  });
  window.__tsChat = api;
})();

/* ===== Retrieval engine: scripted replies ===== */
(function () {
  var panel = document.getElementById('tsChatPanel');
  if (!panel) return;
  var body = panel.querySelector('.tsc-body');
  var quick = panel.querySelector('.tsc-quick');
  var form = panel.querySelector('.tsc-foot');
  var input = form.querySelector('input');

  // Text is lower-cased and stripped to words, so short keys are padded (' hi ') to match whole words only.
  function score(text, keywords) {
    var t = ' ' + text.toLowerCase().replace(/[^a-z0-9$]+/g, ' ') + ' ', s = 0;
    keywords.forEach(function (k) { if (t.indexOf(k) !== -1) s += k.length; });
    return s;
  }

  var PHONE_PRICE = "Top Shelf Phone is $99 a month per line for your whole team, with 1,000 talk minutes, 2,000 texts and 250 AI receptionist minutes included. Past that it's 2.5¢ a talk minute, 1.5¢ a text and 10¢ an AI minute. Without the AI receptionist, the line includes 2,000 talk minutes for the same $99. It's part of the CRM app, so there's no second app to download and nothing to copy over.";

  // cap: true starts the details flow right after the reply.
  var INTENTS = [
    { k: [' hello ', ' hi ', ' hey ', ' help ', ' start '], a: "Hi, I'm the Top Shelf AI assistant. I can walk you through the Top Shelf CRM, Top Shelf Phone, LedgerPro and our $499 websites. What kind of business do you run?" },
    { k: ['price', 'pricing', 'cost', 'how much', 'quote', ' rate ', ' fee ', 'afford', 'budget', 'plans'],
      a: "The Top Shelf CRM is $99 a month for 1 to 10 users and $199 a month for 11 to 25. For 26 or more users, or more than one location, call us for pricing. " + PHONE_PRICE
        + " The phone is an add-on that's only sold with the CRM. One number can have several extensions, and each new number is another $99 a month. LedgerPro is $50 a month, and it only works as a CRM add-on. A website is $499 one time, on its own or with the CRM. The CRM and phone have no setup fee and no contract. Want us to call you and send a demo?" },
    { k: ['who are you', 'what is top shelf', ' about ', 'why you', 'why top shelf', 'trust'],
      a: "Top Shelf Business Solutions builds the Top Shelf CRM, Top Shelf Phone, LedgerPro and websites for local businesses. The CRM books jobs, sends invoices by text and asks for reviews, all in one app." },
    { k: ['how does it work', 'how it works', 'process', 'get started', 'next step', 'what happens'],
      a: "You send a short request, we call you, and then we send you a demo of the CRM working on the kind of jobs you do. The CRM and phone have no setup fee and no contract. Want to leave your details?" },
    { k: ['contact', 'talk to', 'speak', 'human', 'call me', 'call back', 'callback'], cap: true,
      a: "Leave your name and a number or email, and we'll call you back. This chat stays with me, so I'll just take your details." },
    { k: ['services', 'what do you offer', 'what do you do', 'offerings', 'products', 'everything'],
      a: "Four things. The Top Shelf CRM books jobs, runs a dispatch board, sends estimates and invoices by text, takes card payments and asks for reviews. Top Shelf Phone adds business phone lines to the CRM. LedgerPro adds bookkeeping for CRM customers. And there's a $499 website, on its own or with the CRM. Which one should I tell you more about?" },
    { k: ['phone', 'receptionist', 'answering', 'answer calls', 'missed call', 'extension', 'number', 'telnyx', 'booking'],
      a: PHONE_PRICE + " It's an add-on that's only sold with the CRM. AI call answering comes only with the phone line, and AI booking also works from the chat on your website. One number can have several extensions, and each new number is another $99 a month." },
    { k: ['ledgerpro', 'ledger', 'bookkeeping', 'quickbooks', 'accounting', 'tax', 'books'],
      a: "LedgerPro is $50 a month, and it only works as an add-on to the CRM. It isn't tax advice, and there's no QuickBooks sync. The feed from the CRM is being built." },
    { k: ['website', 'web site', 'domain', 'hosting', 'redesign', 'own it', 'upkeep'],
      a: "A Top Shelf website is $499 one time. You can get it on its own or with the CRM. You own it, and you pay the upkeep." }
  ];

  function findAnswer(text) {
    var best = null, bs = 0;
    INTENTS.forEach(function (it) { var s = score(text, it.k); if (s > bs) { bs = s; best = it; } });
    if (!best) return { a: "I'm not sure about that one. Want to leave your details? We'll call you back and send a demo of the CRM.", cap: false };
    return { a: best.a, cap: !!best.cap };
  }

  function el(html, cls) { var d = document.createElement('div'); d.className = cls; d.innerHTML = html; body.appendChild(d); body.scrollTop = body.scrollHeight; return d; }
  function botTyping() { return el('<div class="tsc-typing"><span></span><span></span><span></span></div>', 'tsc-msg tsc-msg--bot'); }
  function botReply(html, delay) { var t = botTyping(); setTimeout(function () { t.innerHTML = html; body.scrollTop = body.scrollHeight; }, delay || 650); }
  function userMsg(text) { el(escapeHtml(text), 'tsc-msg tsc-msg--user'); }
  function escapeHtml(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  window.__tsChatBotReply = botReply; window.__tsChatUserMsg = userMsg; window.__tsChatEscape = escapeHtml;
  window.__tsChatTyping = botTyping;

  window.__tsChatDefaultQuick = ['What does it cost?', 'What do you offer?', 'Request a call'];
  window.__tsChatGreet = function () {
    botReply("Hi, I'm the Top Shelf AI assistant. Ask me about the CRM, Top Shelf Phone, LedgerPro or a website, or leave your details and we'll call you back.", 400);
    setQuick(window.__tsChatDefaultQuick);
  };

  function setQuick(items) {
    quick.innerHTML = '';
    items.forEach(function (label) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = label;
      b.addEventListener('click', function () { handle(label); });
      quick.appendChild(b);
    });
  }
  window.__tsChatSetQuick = setQuick;

  window.__tsChatRespond = function (text) {
    var res = findAnswer(text);
    botReply(res.a, 700);
    return res; // { a, cap }
  };

  function handle(text) {
    if (!text || !text.trim()) return;
    userMsg(text);
    (window.__tsChatHandle || window.__tsChatRespond)(text);
  }
  window.__tsChatHandleInput = handle;

  form.addEventListener('submit', function (e) { e.preventDefault(); var v = input.value; input.value = ''; handle(v); });
})();

/* ===== Lead capture + AI hand-over ===== */
(function () {
  if (!window.__tsChatRespond) return;
  var panel = document.getElementById('tsChatPanel');
  var LEAD_ENDPOINT = chatCrmUrl('/api/website-lead', location);
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var sending = false;

  var lead = { active: false, step: 0, name: '', business: '', contact: '', need: '', sms: false };

  function ask(q, delay) { window.__tsChatBotReply(q, delay || 450); }

  function start(need) {
    lead = { active: true, step: 1, name: '', business: '', contact: '', need: need || '', sms: false };
    window.__tsChatSetQuick(['Never mind']);
    ask("Sure. What's your name?");
  }
  window.__tsChatStartCapture = start;

  // Leaves the scripted details flow and brings back the starter replies.
  function cancel() {
    if (!lead.active) return;
    lead = { active: false, step: 0, name: '', business: '', contact: '', need: '', sms: false };
    window.__tsChatSetQuick(window.__tsChatDefaultQuick);
  }
  window.__tsChatCancelCapture = cancel;

  /* The success line only fires on an actual 2xx with a JSON body. If we can't deliver,
     we say so and hand over the phone number, so a failed send never reads as success. */
  function submit() {
    if (sending) return; // a second send while the POST is in flight does nothing
    sending = true;
    var payload = chatLeadPayload(lead, location.href);

    fetch(LEAD_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
      .then(chatReadReply)
      .then(function (d) {
        if (!d || !d.ok) throw new Error('bad');
        sending = false;
        if (window.tsTrack) window.tsTrack('generate_lead'); // confirmed chat lead
        ask("You're all set, " + window.__tsChatEscape(lead.name.split(' ')[0]) + ". We'll call you shortly to set up your demo. Prefer email? <a href='mailto:contact@topshelfsolutions.io'>contact@topshelfsolutions.io</a>", 500);
        lead.active = false;
      })
      .catch(function () {
        sending = false;
        ask("That didn't send, and I don't want your request to get lost. Call or text <a href='tel:+14698333033'>(469) 833-3033</a>, or email <a href='mailto:contact@topshelfsolutions.io'>contact@topshelfsolutions.io</a>, and we'll pick it up right away.", 500);
        lead.active = false;
      });
  }

  // Same 10DLC wording as the Contact form. A ticked box is a yes, an unticked box is a no.
  var CONSENT_HTML =
    '<label class="tsc-consent"><input type="checkbox" name="sms_consent"><span>Yes, text me. By checking this box, I agree to receive SMS text messages from Top Shelf Business Solutions (follow-ups about my request, appointment reminders, account updates, and occasional offers) at the number provided. Message frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of purchase. See our <a href="privacy.html">Privacy Policy</a>, <a href="terms.html">Terms</a> and <a href="privacy.html#sms-terms">SMS Terms</a>.</span></label>'
    + '<button type="button" class="tsc-go">Continue</button>';

  function askNeed() { ask("Anything specific you want to fix or grow? You can say 'not sure'."); }

  panel.addEventListener('click', function (e) {
    var go = e.target.closest && e.target.closest('.tsc-go');
    if (!go || lead.step !== 31) return;
    var box = go.parentNode.querySelector('input[name=sms_consent]');
    lead.sms = !!(box && box.checked);
    box.disabled = true; go.disabled = true;
    lead.step = 4;
    window.__tsChatUserMsg(lead.sms ? 'Yes, text me' : 'No texts, thanks');
    askNeed();
  });

  function step(text) {
    if (/^\s*never\s*mind\b/i.test(text)) { cancel(); ask("No problem. Ask me anything else about Top Shelf."); return; }
    if (lead.step === 1) { lead.name = text.trim(); lead.step = 2; ask("Thanks, " + window.__tsChatEscape(lead.name.split(' ')[0]) + ". What's your business or trade?"); return; }
    if (lead.step === 2) { lead.business = text.trim(); lead.step = 3; ask("Got it. What's the best email or phone number to reach you?"); return; }
    if (lead.step === 3) {
      var em = text.trim(), ph = EMAIL_RE.test(em) ? '' : chatCleanPhone(text);
      if (!EMAIL_RE.test(em) && !ph) { ask("That doesn't look like an email or a phone number on its own. Could you send just one so we can reach you?"); return; }
      lead.contact = ph || em;
      if (!ph) { lead.step = 4; askNeed(); return; }
      lead.step = 31; ask(CONSENT_HTML, 450); return;
    }
    if (lead.step === 31) { ask("Tick the box above if you're OK with texts, then press Continue."); return; }
    if (lead.step === 4) { if (!lead.need) lead.need = text.trim(); lead.step = 0; submit(); return; }
  }

  // The scripted flow: keyword answers + step-by-step capture. It is the fallback
  // for when the AI assistant below can't be reached.
  function scripted(text) {
    var res = window.__tsChatRespond(text); // renders the answer
    if (res && (res.cap || chatWantsCapture(text))) { setTimeout(function () { if (!lead.active) start(text); }, 1500); }
  }

  /* AI assistant: the CRM answers each turn from the whole conversation and saves
     the lead itself once the visitor confirms their details. Any failure switches
     this visit to the scripted flow, so the widget never goes dead. */
  var CHAT_ENDPOINT = chatCrmUrl('/api/website-chat', location);
  var turns = [], aiDown = false, captured = false;

  window.__tsChatHandle = function (text) {
    if (lead.active) { step(text); return; }
    if (aiDown) { scripted(text); return; }

    window.__tsChatSetQuick([]);
    turns.push({ role: 'user', content: text.slice(0, 1000) });
    var bubble = window.__tsChatTyping();

    fetch(CHAT_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: turns.slice(-40), page: location.href.slice(0, 300), captured: captured }) })
      .then(function (r) { if (!r.ok) throw new Error('bad'); return r.json(); })
      .then(function (d) {
        if (!d || typeof d.reply !== 'string') throw new Error('bad');
        turns.push({ role: 'assistant', content: d.reply.slice(0, 1000) });
        bubble.innerHTML = window.__tsChatEscape(d.reply).replace(/\n/g, '<br>')
          .replace(/topshelfsolutions\.io\/booking/g, '<a href="booking.html">topshelfsolutions.io/booking</a>');
        bubble.parentNode.scrollTop = bubble.parentNode.scrollHeight;
        if (d.captured && !captured && window.tsTrack) window.tsTrack('generate_lead'); // confirmed chat lead
        captured = !!d.captured;
      })
      .catch(function () {
        aiDown = true;
        bubble.remove();
        scripted(text);
      });
  };
})();

}
