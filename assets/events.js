/* Top Shelf lead tracking. Sends Google Analytics the actions that matter, so pages are judged by leads and not only visits:
   generate_lead  the CRM confirmed the contact form or a chat lead (contact.js and concierge.js call tsTrack)
   book_call      the CRM confirmed a booked call (booking.js calls tsTrack)
   click_to_call  a tap on any phone number, including ones the chat writes in later
   cta_click      a tap on a link to the contact or booking page
   Taylor OS reads these names. Only the page and its trade are sent, never what a visitor typed. */
(function () {
  var KEY = 'ts_trade';
  // the last trade page viewed, so a lead sent from the contact page still belongs to that trade
  function trade() {
    var t = (document.body && document.body.dataset.trade) || '';
    try {
      if (t) sessionStorage.setItem(KEY, t);
      else t = sessionStorage.getItem(KEY) || '';
    } catch (e) {}
    return t;
  }
  function ev(name) {
    try {
      if (window.gtag) gtag('event', name, { trade: trade() });
    } catch (e) {}
  }
  window.tsTrack = ev;
  trade();
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]'), h = a ? a.getAttribute('href') : '';
    if (/^(tel|sms):/i.test(h)) ev('click_to_call');
    else if (/^(https:\/\/www\.topshelfsolutions\.io)?\/?(contact|booking)(\.html)?([?#]|$)/i.test(h)) ev('cta_click');
  }, true);
})();
