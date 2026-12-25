/* Top Shelf website assistant. Chat shell, scripted fallback, lead capture and the AI hand-over.
   The CRM answers each turn when it can; the scripted replies below are the fallback. */

/* ===== Pure pieces (no DOM; node tests require these) ===== */
// "Don't text me": they are telling us how not to reach them.
var CHAT_REFUSE = /^\W*((please|pls|just|no|ok|and|but|yes)[\s,]+)*(don'?t|do not|never|stop) (ever )?(call|text|contact|email|messag)(e|ing)?( me| us)?\b/i;
var CHAT_INSTEAD = /\b(call|text|email|phone)\b(?!s)/i;
function chatDeclines(text) {
  var t = String(text || '').replace(/[\u2018\u2019]/g, "'"), m = CHAT_REFUSE.exec(t);
  return !!m && (/ (me|us)$/i.test(m[0]) || /^[\s.!]*$/.test(t.slice(m[0].length))) && !/\?|\b(when|if|before|after|until|during|customers?|clients?|leads)\b/i.test(t) && !CHAT_INSTEAD.test(t.slice(m[0].length));
}
// A plain no, said to us rather than about something.
function chatIsNo(text) {
  return /^\W*(no|nope|nah|no,? (thanks?|thank you|thx)|not (now|today|interested|yet)|i'?m (good|not interested|all set|just looking)|just looking|not interested|maybe later|(please )?stop|(please )?leave me alone|go away|unsubscribe|bye|goodbye)[\s.,!]*(thanks?|thank you|bye|please|for now|right now)?[\s.!]*$/i.test(String(text || '').replace(/[\u2018\u2019]/g, "'"));
}
// "stop", "not interested": done with us. A plain "no" may only be the answer to the last question.
function chatLeaves(text) {
  return /^\W*(please )?(stop|(i'?m )?(not interested|just looking)|never ?mind|forget it|leave me alone|go away|unsubscribe|bye|goodbye)[\s.,!]*(thanks?|thank you|bye|please|for now|right now)?[\s.!]*$/i.test(String(text || '').replace(/[\u2018\u2019]/g, "'"));
}

// Clear intent only: a question that merely contains "book" or "yes" does not start the details flow.
function chatWantsCapture(text) {
  var t = String(text || '');
  if (chatDeclines(t)) return false;
  // "don't call me, text me" is a yes with a preference
  var no = CHAT_REFUSE.exec(t.replace(/[\u2018\u2019]/g, "'"));
  // "can you text me when a job is done?" asks what it does
  if (/\b(me|us) (when|if|whenever|every time|once)\b/i.test(t)) return false;
  if (no) return CHAT_INSTEAD.test(t.slice(no[0].length)) && !/\?|\b(when|if|customers?|clients?)\b/i.test(t);
  return /^\W*((yes|ok|okay|sure|hi|hey|please|just|can|could|will|would|you|someone|have|somebody)[\s,]+)*(call|text|contact|email|phone|ring) (me|us)\b(?!.*\b(when|if|every|after|reminders?)\b)/i.test(t)
    || /\b(you|you guys|someone|somebody|them|they|a person|your team) (to |can |could |should |please |just )*(call|text|contact) me\b|\b(get (a|an|my) demo|sign (me|us) up|request a call|(want|like|get|need) (a |to get a |to schedule a )?(call ?back|demo|call or text)|give me a (call|ring|text|shout)|(book|schedule|set up) (a|my) (call|demo)|(talk|speak) (to|with) (a |some ?)(real |live )?(human|person|one|body|rep)|someone reach out)\b/i.test(t)
    // "I want the CRM", "I need a website", "how do I sign up": ready to buy
    || /^\W*(i|we)('?d| would)? ?(want|need|like|would like) (to (buy|sign up|get started|start|get|order) ?(it|this|the|a|an|your|one|with)?|the|your|an?)( new| your| the)?( crm| website| phone line| ledgerpro| top shelf| one)?\W*$/i.test(t) && /buy|sign up|start|crm|website|phone line|ledgerpro|top shelf/i.test(t)
    || /^\W*(how (do|can) (i|we) )?(get started|start|sign up|buy( it| this)?|please call)\W*$/i.test(t);
}

// What the chat knows comes from the live website: it reads the questions and answers on /faq.html each time it is opened.
// [{ q, a }] -> the page as question/answer turns the AI can read (the CRM takes up to 1000 characters a message).
function chatSiteTurns(faq) {
  var out = [], buf = '';
  function flush() { if (buf) out.push({ role: 'user', content: 'What does your website say today? Go by this, it is newer than your notes.' }, { role: 'assistant', content: buf.trim() }); buf = ''; }
  // what the chat is for, in front of the facts
  out.push({ role: 'user', content: "How this chat works: your job is to get the visitor to leave their details for a call or text back, not to answer everything. Only answer questions about Top Shelf Business Solutions and its products, in one or two short sentences, using only what the website says. For anything else, do not answer it: give one short, dry, sarcastic line that is never mean and never about the visitor, then bring them back. No jokes about health, danger or loss. End every reply with one question that moves them toward a call or text back. If the website doesn't cover it, say the team will go over it on the call and offer the call or text back. If the visitor gives more than one phone number, ask which one is best to reach them at: that one is their phone number, and the other goes with what they need." }, { role: 'assistant', content: 'Got it. What does the website say today?' });
  (faq || []).forEach(function (f) {
    var s = (f.q + ' ' + f.a).slice(0, 990) + '\n';
    if (buf.length + s.length > 1000) flush();
    buf += s;
  });
  flush();
  return out;
}

// The website answer that fits a question, or null when nothing fits well.
var CHAT_STOP = ' the and you your are for with can does how what when who why will its our have has get this that from about they them there much many any all not but use would could should want need ';
function chatWords(s) {
  return (String(s || '').toLowerCase().replace(/[\u2018\u2019']/g, '').match(/[a-z0-9]{2,}/g) || [])
    .filter(function (w) { return (w.length > 2 || w === 'ai') && CHAT_STOP.indexOf(' ' + w + ' ') < 0; })
    .map(function (w) { return w.length > 3 ? w.replace(/(ing|ed|es|s|e)$/, '') : w; });
}
// Which of our products a text names. An FAQ answer about one product never answers a question about another.
function chatProducts(s) {
  s = String(s || '').toLowerCase();
  return [['crm', /\bcrm\b/], ['phone', /\bphone (line|system|service)|\bphones?\b|\bnumber\b/], ['website', /\bweb ?sites?\b/], ['ledger', /ledger|bookkeeping/]]
    .filter(function (p) { return p[1].test(s); }).map(function (p) { return p[0]; });
}
function chatFaqMatch(text, faq) {
  var ask = chatWords(text).filter(function (w, i, a) { return a.indexOf(w) === i; }), best = null, bs = 0, named = chatProducts(text);
  // "I need a website" is not a question, so a yes or no answer would be nonsense
  // "What does the CRM do?" is not "Do I need the CRM?": our own answer about that product fits better
  if (/^\W*(what('?s| is| are| does| do| can)?|how (do|does|would|will)|tell me about) (the |your |a )?(top shelf )?(crm|phones?( (line|system|service)s?)?|ledger ?pro|web ?sites?)( do| work| like| about)?\W*$/i.test(text)) return null;
  if (!ask.length || (/^\W*(i|we|i'?m|we'?re|my|our)\b/i.test(text) && !/\?/.test(text))) return null;
  var has = function (p) { return named.indexOf(p) >= 0; };
  (faq || []).forEach(function (f) {
    var fp = chatProducts(f.q), ap = chatProducts(f.a);
    if (!fp.every(has) || (named.length && !fp.length && ap.length && !ap.some(has))) return;
    var q = chatWords(f.q), a = chatWords(f.a), s = 0, inQ = 0;
    ask.forEach(function (w) { if (q.indexOf(w) >= 0) { s += 1; inQ++; } else if (a.indexOf(w) >= 0) s += 0.4; });
    s = s / ask.length + inQ / (q.length || 1) * 0.5;
    if (s >= 1 && inQ / ask.length >= 0.5 && inQ / q.length >= 0.5 && s > bs) { bs = s; best = f; }
  });
  return best;
}

// Off topic: a short sarcastic line, then back to business. The WHOLE message has to be one of these; anything
// less certain goes to the AI, so a buyer who mentions a pizza shop, a girlfriend or a dog is never joked at.
var CHAT_JOKES = [
  [/^((what|how)('?s| is| will)?( the)? (weather|forecast|temperature)\b.{0,30}|(is it|will it|is it going to)( going to)? (rain(ing)?|snow(ing)?|hot|cold|sunny)( (today|tomorrow|tonight|outside|out|there|this week(end)?|in [a-z ]{3,15}))*)$/, "I can run a dispatch board, but I can't see out a window."],
  [/^(what (should|can|do) i (eat|cook|make|have)( for)?( breakfast| lunch| dinner| tonight)*|what'?s for (breakfast|lunch|dinner)|(where'?s |what'?s )?(the )?(best|good) (pizza|tacos?|burgers?|bbq|sushi|coffee|food|place to eat)( place| spot| joint)?( near me| around here| in [a-z ]{3,20})?|(give me |got |do you have )?(a |any |your )?recipes? for (?!success).{2,30}|how (do i|to|do you) (cook|bake|grill) (?!up\b).{2,30})$/, "I've never eaten a thing in my life, so any cooking tips from me would be brave."],
  [/^(who (won(?!')|is winning|will win|'?s winning|do you think will win)\b.{0,40}|(did|will) the [a-z]+ win( .{0,25})?|(what'?s|what is) the score\b.{0,25})$/, "The only score I keep is who paid their invoice."],
  [/^((can|could|will) you |please |do you )?(tell|got|know|give|have|say)( me)?( an?| any| some| another| me)*( good| funny| dad| dirty)* (jokes?|something funny)( please)?$|^make me laugh( please)?$|^(another|one more)( joke| one)?$/, "Sure. A customer said, \"The check's in the mail.\" That's the whole joke."],
  [/^(will|would|can|do) (you|u) (want to )?(marry|date|go out with|love|like) me|^(i love you|love you|are you single|are you hot|you'?re (hot|cute|sexy)|do you have a (girlfriend|boyfriend|wife|husband)|be my (girlfriend|boyfriend|valentine))$/, "I'm flattered, but I'm already committed to somebody's calendar."],
  [/^(who (should i vote for|is the president|'?s the president|did you vote for|will win the election)|(do you like|what do you think (of|about)|are you (for|a)) (trump|biden|politics|religion|god|democrats?|republicans?|congress|the president)|is (god|jesus) real|do you believe in god)$/, "I stay out of that one. I stick to invoices, where people get just as heated."],
  [/^((can|could|will) you |please )?((write|sing|make|tell)( me)?( an?| my| us)? (short |funny |love )*(poem|song|rap|essay|haiku|love letter|bedtime story|story$)\b.{0,40}|(do|help me with|help with) my (math |science |history )?homework)( please)?$/, "My best writing so far is \"your tech is on the way.\" Short, but people love it."],
  [/^(should i (buy|sell) .{0,15}(bitcoin|crypto|stocks?|gold)\b.{0,15}|(what'?s|what is|how much is|how'?s) (the price of )?(bitcoin|the stock market)\b.{0,20}|(what are |give me |pick )?(the |my |some )?(winning )?(lottery|lotto|powerball) numbers.{0,15}|how (do i|can i|to) get rich( quick)?)$/, "If I knew that, I'd be a chat bot on a yacht."],
  [/^(what('?s| is) the meaning of life|why are we here|do you (dream|sleep|eat|get tired|have feelings|get bored)|are you (conscious|sentient|alive))$/, "I've thought about it for a full millisecond, and it's getting paid on time."],
  [/^((what'?s|what is) your favou?rite (movie|song|band|show|color|colour|food|team|game|book)|(do you (like|know)|have you (seen|heard)( of)?) (taylor swift|movies|music|netflix|star wars|minecraft|fortnite)|what (movie|show) should i watch\b.{0,15})$/, "I've seen zero movies and heard zero songs, so naturally I have strong opinions."],
  [/^((what('?s| is) )?(the )?capital of .{2,25}|(what('?s| is) )?\d+ ?([-+x*\/]|plus|minus|times|divided by) ?\d+|what colou?r is the sky|why is the sky blue|how tall is .{2,25}|how far( away)? is the (moon|sun)|who (invented|discovered|painted) (?!this|it\b).{2,30}|who (is|was) (elon musk|albert einstein|george washington|taylor swift|beyonce|lebron( james)?|the king of .{3,20})|what('?s| is) the square root of \d+|are (aliens|ghosts) real|is the earth flat)$/, "Great trivia question. Terrible thing to ask a bot that sells business software."],
  [/^((you|u|this bot|this chat( ?bot)?) ?('?re|are|r|is)? ?(all |just |so |really |very |an? |kind of )*(sucks?|stupid|dumb|idiot|moron|useless|terrible|trash|garbage|annoying|worthless)( bot| robot)?|(shut up|screw you|f+[u*]+c*k* (you|off|u)|bite me|go to hell|wtf|stfu|i hate you)( bot| robot)?|stupid (bot|robot))$/, "Fair. A printer once called me worse."],
  [/^((i'?m |i am )?(so )?bored|entertain me|what time is it( (now|right now|there))?|what day is it( today)?|(what'?s|read me) my horoscope|do you have (any )?(pets?|hobbies|friends|kids)|(do you like |cats or )(dogs|cats)( or (dogs|cats))?)$/, "I'd love to help, but I was built for work and I have no hobbies."]
];
var CHAT_NUDGES = ['Now, about your business: what do you do, and who answers the phone while you do it?', "Let's get back to making you money. Want us to call or text you about Top Shelf?", "Leave your name and number, and a real person will call or text you. They're funnier than I am. Want to do that?"];
var CHAT_FAMILY = '(mom|mother|dad|father|wife|husband|son|daughter|kid|child|baby|brother|sister|grandma|grandpa|grandmother|grandfather|friend|best friend|aunt|uncle|partner|boyfriend|girlfriend|dog|cat)';
var CHAT_CRISIS = /\b(suicid\w*|kill(ing)? my ?self|kms|end(ing)? my (own )?life|take my (own )?life|(hurt(ing)?|cut(ting)?|harm(ing)?) my ?self|self.?harm|wish i (was|were) dead|better off dead|no (reason|point) (to live|in living)|(nobody|no one) would (miss me|care if i died))\b|\bi'?m? ?(just |really |am )?(want|going|ready|wanna) (to )?die\b(?! laughing)|\bi (really |just )?(don'?t|do not|dont) (want to|wanna) (live|be alive|exist|be here)( any ?more)?[\s.!]*$|\b(end(ing)? it all|(can'?t|cannot|cant) go on|(don'?t|dont|do not) see the point)( any ?more| like this)?[\s.!]*$/;
// words that make it a buyer talking about work, whatever else is in the sentence
var CHAT_WORK = /\b(passed (down|along|me|us|your|this|it)|bleeding (cash|money)|appointments?|crm|phones?|calls?|invoic\w*|estimates?|quotes?|schedul\w*|customers?|clients?|jobs|(a|the|every|each|per) job|leads|reviews|office|work (van|truck)|using (this|it)|software|apps?|paperwork|books|quickbooks|jobber|spreadsheets?|website|texts?|booked|compan(y|ies)|business|computers?)\b|\b(sick|tired) of\b|\bdead (set|line|tired)\b|\bhits? (the|send|up)\b|\bdying to\b|\bhopeless (with|at)\b|\bfired up\b|\bon fire (this|right|lately|with)\b/;
var CHAT_HARD = new RegExp('\\b(my|our) (\\w+ )?' + CHAT_FAMILY + "('?s| is| has| was| just| have| got| going to| gonna)* ?(\\w+ )?(died|dying|dead|die|passed( away)?|sick|ill|cancer|hits? me|hits|beats? me|hurts? me|killed|missing|in the hospital|(in|had) an accident)\\b"
  + "|\\b(is|will) my (\\w+ )?" + CHAT_FAMILY + ' (going to |gonna )?(die|be ok(ay)?|make it)\\b'
  + "|\\b(my|our) (house|home|apartment) (just )?(burned|burnt|flooded|got robbed|was robbed)"
  + "|^\\W*(i'?m|i am|im|i feel|i'?ve been|feeling) (\\w+ ){0,2}(depressed|suicidal|hopeless|heartbroken|in the hospital|being abused|grieving|dying)\\b"
  + "|^\\W*i (just )?(lost my (job|mom|dad|wife|husband|son|daughter|baby|house|home|dog|cat)|got (fired|laid off)|was (fired|laid off|assaulted|raped|abused)|have cancer|got divorced)\\b"
  + "|\\bi feel (so )?hopeless\\b|\\bmy (wife|husband) (just )?left me\\b|\\bwe lost our (baby|son|daughter|home|house)\\b|\\b(death|passing) in (the|my|our) family\\b|^\\W*(i|we) (was|were|got) in an? (\\w+ )?(accident|wreck)\\b|\\bthere was a shooting\\b|\\b(my|our) \\w+ is on fire\\b|^\\W*(we|i|there'?s)( \\w+)? a gas leak\\b"
  + "|\\b(having|had) an? (heart attack|stroke|seizure|panic attack|miscarriage)\\b|\\bi can'?t breathe\\b|\\bi overdosed\\b|\\bi'?m bleeding\\b|\\bchest pains?\\b");
// { a: reply, plain: true when it is not a joke }, or null when it isn't clearly off topic. n = off-topic answers so far.
function chatOffTopic(text, n) {
  var t = String(text || '').toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/\s+/g, ' ').trim(), bare = t.replace(/[?.!,\s]+$/, '').replace(/^(hey|hi|ok|so|lol|haha|well|and|but)[\s,]+/, '');
  if (CHAT_CRISIS.test(t)) return { a: "I'm only a business chat bot, and this matters more than anything I can help with. Please call or text 988 right now. Someone is there day and night.", plain: true, stop: true, crisis: true };
  if (CHAT_HARD.test(t) && !CHAT_WORK.test(t)) return { a: "I'm really sorry. I'm only a business chat bot, so please reach out to someone close to you or someone who can help in person. Top Shelf can wait.", plain: true, stop: true };
  if (/\b(my|our|the) (\w+ )?(phones?|phone line|line|crm|website|site|app|account|login|calls|texts) (\w+ )?(is|are|isn'?t|aren'?t|won'?t|stopped|went|keeps?|not)\b.*\b(down|broken|not working|working|load|crash\w*|ring\w*|open|locked)\b|\b(can'?t|cannot) (log ?in|sign ?in|get into my (account|crm|app))\b|\b(i'?m|i am) (already )?a(n existing| current)? (customer|client)\b/.test(t) && !/\b(when|if|what happens)\b/.test(t))
    return { a: "If you're already a Top Shelf customer, call or text us at <a href='tel:+14698333033'>(469) 833-3033</a> and we'll look at it with you. If you're not one yet, want us to call or text you about switching?", plain: true };
  if (/^(are you|am i (talking|chatting) (to|with)|is this) (just )?(an? )?(real |actual |live )?(human|person|robot|bot|ai|chat ?bot|real)$/.test(bare)) return { a: "Yes, I'm an AI. No lunch breaks, no sick days, and no small talk about the weekend. A real person will call or text you back if you leave your details. Want to do that?", plain: true };
  if (/\b(this|your|crm|top shelf|app|phone line)\b/.test(bare) && !/^(this (bot|chat)|what('?s| is) your fav)/.test(bare)) return null;
  var hit = CHAT_JOKES.filter(function (j) { return j[0].test(bare); })[0];
  return hit ? { a: (n && !/printer/.test(hit[1]) ? 'Still not a Top Shelf question, but I respect the effort. ' : '') + hit[1] + ' ' + CHAT_NUDGES[(n || 0) % 3] } : null;
}

// a plain yes to our offer
function chatIsYes(text) {
  return /^\s*(yes|yeah|yea|yep|yup|ya|sure|ok|okay|please|definitely|absolutely|sounds good|go ahead|why not|let['\u2019]?s do it)\b(?!.*\b(how|what|when|where|why|who|does|can|but|not|stop|leave|don['\u2019]?t)\b)[^?]{0,24}$/i.test(String(text || ''));
}

// Does an AI reply agree with the website? Every price and allowance in it must be on the site (or a sum of our prices, or a
// number the visitor typed), on the right product, and the old phone wording is out.
function chatAgrees(reply, faq, theirs) {
  var clean = function (s) { return String(s || '').toLowerCase().replace(/(\d),(?=\d{3})/g, '$1').replace(/ ?cents?\b/g, '\u00a2').replace(/\$?(\d+(\.\d+)?) ?(dollars|bucks|usd)\b/g, '$$$1'); };
  var t = clean(reply), site = clean((faq || []).map(function (f) { return f.a; }).join(' ')), own = clean(theirs), sums = [];
  t = t.replace(/\b(no|not|isn'?t|aren'?t|without|don'?t (have|offer|do))( an?| any)?( [a-z]+)? (discounts?|unlimited)\b/g, ' ');
  // claims the website doesn't make
  var claims = t.split(/[.!?](?!\d)|\n/).some(function (s) {
    if (/\b(no|not|never|doesn'?t|don'?t|won'?t|isn'?t|can'?t|only|unless|free)\b/.test(s)) return false;
    return /quickbooks/.test(s) && /\b(syncs?|integrates?|connects?|works with)\b/.test(s) || /\b(ai|receptionist|it)\b.*\b(transfers?|patch(es)?|puts? (you|them|callers?|the caller|the call) through)\b/.test(s) || /set ?-?up/.test(s) && /\$\d/.test(s);
  });
  if (claims) return false;
  if (/usage (up to|of up to|worth)|up to \$?99|\$99 (of|in|worth of) (phone )?usage|overages?\b|unlimited|discount|\d ?(%|percent) off|(first|one|two|\d+) (month|week|day)s? (is |are )?free|free (month|trial)/.test(t)) return false;
  [99, 199].forEach(function (c) { [0, 99, 198].forEach(function (p) { [0, 50].forEach(function (l) { [0, 499].forEach(function (w) { sums.push(c + p + l + w); }); }); }); });
  // one product in a sentence with one price: it has to be that product's price
  var wrong = t.split(/[.!?](?!\d)|\n/).some(function (s) {
    var p = chatProducts(s.replace(/\bnumber\b/g, '')), d = s.match(/\$\d+(\.\d+)?/g) || [];
    if (p.length !== 1 || d.length !== 1 || /\b(users|people|employees|crm|plan)\b/.test(s) && p[0] !== 'crm' && sums.indexOf(+d[0].slice(1)) >= 0 || own.indexOf(d[0].slice(1)) >= 0) return false;
    return ({ ledger: ['$50'], website: ['$499'], phone: ['$99'], crm: ['$99', '$199'] })[p[0]].indexOf(d[0]) < 0 && !/total|together|plus|altogether/.test(s);
  });
  if (wrong) return false;
  var nums = t.match(/\$\d+(\.\d+)?|\d+(\.\d+)?\u00a2|\d+ (more |talk |ai |receptionist |phone |call |free )*(minutes|texts)/g) || [];
  return nums.every(function (n) {
    var v = n.match(/\$?\d+(\.\d+)?\u00a2?/)[0], unit = /minutes|texts/.exec(n), at = v.replace(/[$.]/g, '\\$&'), kind = unit && (/ talk /.test(n) ? ' talk' : / (ai|receptionist) /.test(n) ? ' ai' : '');
    if (new RegExp('(^|[^\\d.])' + v.replace(/[$\u00a2]/g, '').replace('.', '\\.') + '(?!\\d)').test(own)) return true;
    if (v.charAt(0) === '$' && sums.indexOf(+v.slice(1)) >= 0) return true;
    return new RegExp('(^|[^\\d.$])' + at + (kind || '') + (unit ? ' ([a-z]+ ){0,3}' + unit[0] : '(?![\\d\u00a2]|\\.\\d)')).test(site);
  });
}

// "I'm Joe" and "my name is Joe" are Joe
function chatCleanName(text) {
  var n = String(text || '').trim().replace(/^((hi|hey|hello|yes|sure|ok)[\s,!.]+)*(i['\u2019]?m|i am|my name['\u2019]?s|my name is|name['\u2019]?s|this is|it['\u2019]?s|call me)\s+/i, '').replace(/[.!,\s]+$/, '');
  return n || String(text || '').trim();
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

// A phone number or email inside a longer message ("call me at 940-555-0100").
function chatFindContact(text) { return chatPhones(text)[0] || chatEmail(text); }
function chatEmail(text) {
  var e = String(text || '').match(/[^\s@,;:<>()]+@[^\s@,;:<>()]+\.[a-z]{2,}/i);
  return e ? e[0].replace(/\.$/, '') : '';
}
// Every phone number in a message, each once, leaving out our own.
var CHAT_PHONE = /(?:\+?1[\s.\-]*)?\(?\d{3}\)?[\s.\-]*\d{3}[\s.\-]*\d{4}(?!\d)/g;
function chatPhones(text) {
  var t = String(text || ''), whole = chatCleanPhone(t), out = [];
  (whole ? [whole] : t.match(CHAT_PHONE) || []).forEach(function (n) {
    var p = chatCleanPhone(n);
    if (p && !chatHasPhone(out, p) && !chatHasPhone(['4698333033'], p)) out.push(p);
  });
  return out;
}
function chatHasPhone(list, p) { return list.some(function (o) { return o.slice(-10) === p.slice(-10); }); }
function chatShowPhone(p) {
  var m = /^\+?1?(\d{3})(\d{3})(\d{4})$/.exec(p);
  return m ? '(' + m[1] + ') ' + m[2] + '-' + m[3] : p;
}
// What they call each number ("my cell is 940...", "972... is the office"): { last ten digits: their word }.
var CHAT_LABEL = 'cell|mobile|work|office|shop|business|store|home|house|landline';
var CHAT_KINDS = [/\b(cell|mobile)\b/, /\b(work|office|shop|business|store)\b/, /\b(home|house|landline)\b/];
function chatLabels(text) {
  var t = String(text || '').toLowerCase(), nums = t.match(CHAT_PHONE) || [], parts = t.split(CHAT_PHONE), out = {};
  var before = new RegExp('\\b(' + CHAT_LABEL + ')( ?phone| number| line)?( is| at)?\\W*$'), after = new RegExp("^\\W*(is |that'?s )?(my |the |our )?(" + CHAT_LABEL + ')\\b');
  var ahead = before.test(parts[0]);
  nums.forEach(function (n, i) { var m = ahead ? before.exec(parts[i]) : after.exec(parts[i + 1]); if (m) out[n.replace(/\D/g, '').slice(-10)] = ahead ? m[1] : m[3]; });
  return out;
}
// "Which number is best?": the one of theirs an answer means, or '' when it isn't clear or points at two of them.
function chatPickPhone(text, phones, labels) {
  var t = String(text || '').toLowerCase().replace(/[\u2018\u2019]/g, "'"), said = chatPhones(t), d = (t.match(/\d{3,}/) || [''])[0], hit;
  // "972-555-0122, don't call before 9" says nothing against the number, "972-555-0122 is dead" does
  var near = t.replace(new RegExp('\\b(not|instead of|rather than)( the)? ' + CHAT_PHONE.source, 'g'), '');
  if (chatPhones(near).length === 1) { said = chatPhones(near); near = near.replace(new RegExp('(' + CHAT_PHONE.source + '[^,.;]*)[^]*$'), '$1'); }
  var no = /\b(not|isn'?t|don'?t|doesn'?t|except|never|no longer|dead|disconnected|wrong|broken)\b/.test(near.replace(/\b(doesn'?t|don'?t) (matter|care|mind)\b/g, ''));
  if (said.length || d) {
    hit = phones.filter(function (p) { p = p.slice(-10); return said.length ? chatHasPhone(said, p) : p.slice(0, d.length) === d || p.slice(-d.length) === d; });
  } else {
    // "both work", "any time" and "try it first" don't point at a number
    var w = t.replace(/\b(both|either|any|all|they|will|would|should)( \w+){0,2} works?\b/g, '$1');
    var bare = t.replace(/\b(number|option|please|the)\b|\W/g, '');
    hit = phones.filter(function (p, i) {
      var last = i === phones.length - 1, l = (labels || {})[p.slice(-10)];
      return i === 0 && /\b(the|my) (1st|first)\b|\b(1st|first) (one|number|phone)\b|\b(original|old)\b|\bformer\b/.test(w) || i === 0 && /^(1|one|1st|first)$/.test(bare)
        || i === 1 && (/\b(second|2nd)\b/.test(w) || /^(2|two)$/.test(bare) || phones.length === 2 && /\bother\b/.test(w))
        || i === 2 && (/\b(third|3rd)\b/.test(w) || /^(3|three)$/.test(bare))
        || last && /\b(last|new|newer|newest|latest|latter|this one|that one)\b/.test(w)
        || !!l && CHAT_KINDS.some(function (k) { return k.test(l) && k.test(w); });
    });
    if (!hit.length && /\b(either|both|whichever|no preference|(doesn'?t|don'?t) (matter|care|mind))\b|\bany\b(?! ?(time|day|hour))/.test(t)) return phones[0];
  }
  return hit.length === 1 && !no ? hit[0] : '';
}
// Nothing in the message but which number to use: "use the office one instead", "can you call the second one?". "We use the other guys" is chat.
function chatOnlyPicks(text) {
  var t = String(text || '').toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(CHAT_PHONE, ' ');
  return !/\b(can|do|should) i\b|\bnew (phone )?(line|phone)\b/.test(t) && (t.match(/[a-z0-9']+/g) || []).every(function (w) {
    return new RegExp("^(i|i'd|i'll|can|could|would|will|you|please|use|call|text|try|reach|contact|switch|change|make|want|like|prefer|me|my|the|a|to|on|at|for|and|is|it|it's|that|that's|this|be|one|number|phone|line|main|instead|actually|rather|better|best|easier|good|ok|okay|fine|sorry|no|oh|wait|yes|yeah|hey|hi|so|ones?|first|second|third|1st|2nd|3rd|other|new|newer|old|last|latest|former|latter|now|then|thanks|\\d{3,}|" + CHAT_LABEL + ')$').test(w);
  });
}
// A name or business typed along with numbers or an email, without them: "Jane, call me at 940-555-0100" is "Jane", "940-555-0100 or 972-555-0122" is ''.
var CHAT_FILLER = new RegExp("^(and|or|at|on|to|is|it|it'?s|that'?s|are|a|my|the|our|you|can|please|just|call|text|reach|email|contact|me|us|numbers?|phones?|best|use|try|either|both|here|here'?s|this|also|thanks|thank|hi|hey|hello|yes|ok|sure|personal|direct|main|line|two|go|get|i|have|" + CHAT_LABEL + ')$', 'i');
function chatWithoutContact(text) {
  var t = String(text || '').trim(), e = chatEmail(t), bits = t.replace(CHAT_PHONE, '\u0001').replace(e || '\u0001', '\u0001').split('\u0001');
  if (bits.length < 2) return t;
  var words = function (c) { return c.split(/[^\w'\u2019&.\u00c0-\u024f-]+/).filter(function (x) { return /[a-z0-9]/i.test(x); }); };
  var junk = function (c) { return words(c).every(function (x) { return CHAT_FILLER.test(x); }); };
  var parts = bits[0].split(/[,;\n]/), end = parts.pop();
  // the words that lead up to the number ("Jane Owner, my cell is"), but not the end of a name ("Smith Auto Shop", "Jane Best")
  var ends = function (w) {
    var x = w[w.length - 1], own = w.length > 1 && !CHAT_FILLER.test(w[w.length - 2]);
    return CHAT_FILLER.test(x) && !(own && (/^(shop|store|house|business)$/i.test(x) || /^[A-Z]/.test(x) && !/^(cell|mobile|I)$/i.test(x)));
  };
  for (var w = words(end); w.length && ends(w); w = words(end)) end = end.slice(0, end.lastIndexOf(w[w.length - 1]));
  var name = parts.concat(end).filter(function (c) { return !junk(c); }).map(function (c) { return c.trim(); }).join(', ');
  // or the name comes after it ("940-555-0100, this is Jane")
  var tail = chatCleanName(bits[bits.length - 1].split(/[,;.\n]/).filter(function (c) { return /[a-z]/i.test(c); })[0] || '');
  if (!name && words(tail).length < 5 && !words(tail).some(function (x) { return CHAT_FILLER.test(x) || /^(after|before|morning|evening|afternoon|any|anytime|between)s?$/i.test(x); })) name = tail;
  return name.replace(/\s+/g, ' ').replace(/^[\s,;:.\-\/&(\u2013\u2014]+|[\s,;:\-\/&(\u2013\u2014]+$/g, '').replace(/^ask for /i, '');
}

// Questions the site answers itself, word for word: our prices, what a phone line includes, and going without the AI.
// Anything about cards, quotes, cancelling, setup or their customers is not one of these, even with a price word in it.
function chatInstant(text) {
  var t = String(text || '').toLowerCase().replace(/[\u2018\u2019]/g, "'");
  if (/\b(don'?t (want|like|need|use)|do not (want|like|need)|without|no|not want|hate|dislike|skip|turn off)\b(?! (idea|extra|charge))( \w+){0,2} (ai|a\.i\.|robots?)\b|\bturn (the |your )?ai( receptionist)? off\b/.test(t)) return 'noai';
  if (/\b(cards?|process\w*|cancel\w*|set ?up|save|refund\w*|quot\w+|estimat\w+|invoic\w+|install\w*|customers?|clients?|rate us|deposits?|go up|going up|quo|nextiva|ringcentral)\b/.test(t)) return '';
  if (/\b[1-9]\d+ (people|users|employees|guys|techs|agents|stylists|staff)\b/.test(t) && !/\b(phone|line|call|text)/.test(t)) return 'price';
  if (/\b(monthly (fee|cost|price|charge)|which plan|best plan)\b/.test(t) && /\?|^(is|are|what|how|which|do)\b/.test(t)) return 'price';
  if (/\b(price|prices|pricing|how much (is|are|do|does|for|would|will)|what (does|do|would|will) .{0,30}cost|what'?s? (is )?the cost|your cost|monthly cost|how many (talk |ai )?(minutes|texts) (do|are|come|does)|(more|extra|over on|run out of|use up) (my )?(talk |ai )?(minutes|texts)|go over (my|the|on)|overages?)\b/.test(t)) return 'price';
  return '';
}

// During the details questions: is this a question for us rather than an answer? "Will Smith" and "Can Do Plumbing" are answers.
function chatIsQuestion(text) {
  var t = String(text || '').trim();
  return /\?\s*$/.test(t) || /^(how|what|when|where|why|who)(['\u2019]s)? (is|are|do|does|did|much|many|long|about|if|happens|kind|can|would|will|the|your|it)\b/i.test(t)
    || /^(can|could|do|does|is|are|will) (i|you|we|this|the|my|they|there)\b|^(can|could|does|is|will) it\b/i.test(t);
}

function chatLeadPayload(lead, href) {
  var others = (lead.phones || []).filter(function (p) { return p !== lead.contact; });
  var show = function (p) { var l = (lead.labels || {})[p.slice(-10)]; return chatShowPhone(p) + (l ? ' (' + l + ')' : ''); };
  // The numbers come first: our own alert shows only the start of the note. The CRM takes 1000 characters.
  var top = others.length ? (lead.back === 'Email' ? 'Number: ' : 'Best number: ') + show(lead.contact) + '. Other number' + (others.length > 1 ? 's' : '') + ': ' + others.map(show).join(', ') + '\n' : '', back = lead.back ? lead.back + ' back' : '';
  var need = (top + [String(lead.need || '').slice(0, 980 - top.length - back.length), back].filter(Boolean).join('\n')).trim();
  var payload = { name: lead.name, business: lead.business, need: need, page: String(href || '').slice(0, 300), source: 'website-chat' };
  if (lead.email) payload.email = lead.email;
  if (lead.contact) payload.phone = lead.contact; // the best one: their main number
  if (others.length) payload.other_phones = others.slice(0, 5);
  payload.sms_consent = lead.sms === true;
  return payload;
}

if (typeof module === 'object' && module.exports) module.exports = { onlyPicks: chatOnlyPicks, wantsCapture: chatWantsCapture, readReply: chatReadReply, cleanPhone: chatCleanPhone, findContact: chatFindContact, instant: chatInstant, offTopic: chatOffTopic, isYes: chatIsYes, isNo: chatIsNo, leaves: chatLeaves, declines: chatDeclines, cleanName: chatCleanName, siteTurns: chatSiteTurns, faqMatch: chatFaqMatch, agrees: chatAgrees, isQuestion: chatIsQuestion, leadPayload: chatLeadPayload, phones: chatPhones, pickPhone: chatPickPhone, labels: chatLabels, showPhone: chatShowPhone, withoutContact: chatWithoutContact, crmUrl: chatCrmUrl };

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
    lead: function (need) {
      greeted = true; api.open();
      if (window.__tsChatStartCapture) window.__tsChatStartCapture(need || '');
    },
    open: function () {
      panel.classList.add('open'); fab.style.display = 'none';
      if (!greeted && window.__tsChatGreet) { greeted = true; window.__tsChatGreet(); }
      if (window.__tsChatReadSite) window.__tsChatReadSite();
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

  // Every answer ends by offering a call or text back. cap: true starts the details questions right after the reply.
  var INTENTS = [
    { k: [' hello ', ' hi ', ' hey ', ' help ', ' start '], a: "Hi, I'm the Top Shelf AI assistant. Ask me anything about the CRM, the phone line, LedgerPro or a website. What kind of business do you run?" },
    { now: 'price', k: ['price', 'pricing', 'cost', 'talk minutes', 'more texts', 'more minutes', ' overage', 'how much is', 'how much are', 'how much for', 'how much do', 'afford', 'budget', ' plans '],
      a: "The Top Shelf CRM is $99 a month for 1 to 10 people and $199 a month for 11 to 25. For 26 or more, or more than one location, call us for pricing. You can add:<br><br>Phone line: $99 a month for the whole team, with 1,000 talk minutes, 2,000 texts and 250 AI receptionist minutes, then 2.5¢ a talk minute, 1.5¢ a text and 10¢ an AI minute. Without the AI, it's 2,000 talk minutes.<br>LedgerPro bookkeeping: $50 a month.<br>Website: $499 one time, with or without the CRM.<br><br>No setup fee and no contract. How big is your team? We can call or text you with your exact total." },
    { now: 'noai', k: [],
      a: "That's your choice. Leave the AI receptionist off, and the line includes 2,000 talk minutes and 2,000 texts a month for the same $99. Calls you miss can go to voicemail, and each one is written out for you. Want us to call or text you and go over how you'd like calls handled?" },
    { k: ['who are you ', 'what is top shelf', 'about you ', 'about top shelf', 'about your company', 'why you ', 'why top shelf', 'trust', 'located', 'where are you'],
      a: "Top Shelf Business Solutions is in Dallas-Fort Worth, Texas. We build the Top Shelf CRM, a phone line that lives inside it, LedgerPro bookkeeping and websites for local businesses. What kind of business do you run? We can call or text you with how it would fit." },
    { k: ['how does it work', 'how it works', 'the process', 'your process', 'get started', 'next step', 'what happens', 'setup', 'set up', 'sign up'],
      a: "We call you, go over how you work, then send you a demo. If you like it, we set it all up and bring your customer list over. There's no setup fee and no contract. Want to leave your name and number so we can call or text you?" },
    { k: ['contact you', 'contact me', 'talk to a', 'talk to some', 'speak to', 'speak with', 'real person', ' human ', 'call me', 'text me', 'call back', 'callback', 'my details', 'my info', ' demo '], cap: true,
      a: "Happy to set that up. I'll take a few details, and we'll call or text you back." },
    { w: 4, k: ['credit card', 'debit card', ' card ', ' cards ', 'processing', 'helcim', 'processor'],
      a: "Customers pay by card from a text link or at the job. Card payments run through Helcim, or through your own processor if it can be ported in. We give you the card rates when you ask. Want us to call or text you with them?" },
    { w: 3, k: ['quote', 'estimate', 'proposal'],
      a: "Yes. You text the estimate, and the customer looks it over and approves it from their phone. If they don't answer, a follow-up goes out on its own. How do you send estimates now? We can call or text you and show you how it works." },
    { w: 3, k: ['review', 'rate us', ' stars ', 'google rating'],
      a: "When a job is finalized, the CRM texts your review link to the customer, so everyone gets asked. You can reply to your reviews in the app too. How do you ask for reviews now? We can call or text you and show you." },
    { w: 3, k: ['missed call', 'miss a call', 'missed a call', 'miss calls', 'text back when', 'get a text back'],
      a: "If a call slips by, the caller gets a text from your business right away. With a phone line, the AI receptionist can also answer, take their details and book the job on your calendar. How many calls do you think you miss in a week? We can call or text you and go over it." },
    { k: ['crm', 'services', 'what do you offer', 'what do you do', 'what does it do', 'features', 'offerings', 'products', 'everything', 'schedule', 'dispatch', 'calendar', 'invoice', 'payment', 'reminder', 'follow up', ' track', 'pipeline'],
      a: "The CRM runs your day in one app: online booking, a dispatch board, estimates customers approve by text, invoices by text, card payments, on-my-way texts, reminders and review requests. It works on a phone, a tablet or a computer. You can add a phone line, bookkeeping or a website. Which part takes up the most of your time now? We can call or text you and show you how it handles that." },
    { k: ['phone', 'receptionist', 'answering', 'answer calls', 'missed call', 'extension', 'voicemail', 'number', 'second app', ' port ', ' quo ', 'nextiva', 'ringcentral', 'competitor', 'compare', 'a customer from', 'text customers', 'call customers'],
      a: "The best part is that it's already inside your CRM. There's no second app to download, nothing to copy from one app to the other. Your team calls and texts customers right from the app, and your calls, texts and alerts are all in one place. " + PHONE_PRICE.replace(" It's part of the CRM app, so there's no second app to download and nothing to copy over.", "") + " Keep your number or get a new one. Want us to call or text you and walk you through it?" },
    { w: 3.5, k: ['industry', 'industries', 'my business', 'salon', 'realtor', 'real estate', 'plumb', 'hvac', 'roof', 'dealer', 'car lot', 'detailing', 'detailer', 'repair shop', 'restaurant', 'dentist', 'medical', ' vet ', 'gym', 'lawyer', 'retail'],
      a: "Yes, we can fit it to how you work. We change the layout and screens for your industry, or build a custom CRM for it, at the same price. You can try a sample for 12 kinds of business on the <a href='crm.html'>CRM page</a>. Want us to call or text you about setting one up for yours?" },
    { k: ['contract', 'cancel', 'month to month', 'commit', 'my data', 'export'],
      a: "There's no contract. It's month to month, with 30 days' notice if you leave, and you can take your data with you for free. What else would you want to know before trying it? We can also call or text you and answer everything at once." },
    { k: ['ledgerpro', 'ledger', 'bookkeeping', 'quickbooks', 'accounting', ' tax ', 'books', 'receipt', 'mileage'],
      a: "LedgerPro is bookkeeping you add to the CRM for $50 a month. Your CRM payments and invoices go into your books through the CRM feed, and your accountant gets a read-only login. It isn't tax advice, and it doesn't sync with QuickBooks. What do you use for your books now? We can call or text you and compare." },
    { k: ['website', 'web site', 'domain', 'hosting', 'redesign', 'own it', 'upkeep', 'chatbot'],
      a: "A Top Shelf website is $499 one time, with or without the CRM. It's a custom design that works on any phone, built so Google can read it, with a contact and booking form. You own it and pay its upkeep directly. Do you have a website now? Leave your details and we'll call or text you about it." }
  ];

  function findAnswer(text) {
    var best = null, bs = 0, hit = chatInstant(text);
    if (hit) { best = INTENTS.filter(function (it) { return it.now === hit; })[0]; return { a: best.a, cap: false, now: true }; }
    var f = chatFaqMatch(text, window.__tsChatFaq);
    if (f && !chatWantsCapture(text)) return { a: escapeHtml(f.a) + ' Want us to call or text you and go over it?', cap: false, site: true };
    INTENTS.forEach(function (it) { var s = score(text, it.k) * (it.w || 1); if (s > bs) { bs = s; best = it; } });
    if (!best) return { a: "I don't want to guess on that one. Leave your name and number, and we'll call or text you back with the answer. Want to do that?", cap: false, none: true };
    return { a: best.a, cap: !!best.cap };
  }

  function el(html, cls) { var d = document.createElement('div'); d.className = cls; d.innerHTML = html; body.appendChild(d); body.scrollTop = body.scrollHeight; return d; }
  function botTyping() { return el('<div class="tsc-typing"><span></span><span></span><span></span></div>', 'tsc-msg tsc-msg--bot'); }
  // a long answer shows from its first line, not its last
  function showFrom(t) { body.scrollTop = body.scrollHeight; var over = body.getBoundingClientRect().top + 10 - t.getBoundingClientRect().top; if (over > 0) body.scrollTop -= over; }
  window.__tsChatShowFrom = showFrom;
  function botReply(html, delay) { var t = botTyping(); setTimeout(function () { t.innerHTML = html; showFrom(t); }, delay || 650); }
  function userMsg(text) { el(escapeHtml(text), 'tsc-msg tsc-msg--user'); }
  function escapeHtml(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  window.__tsChatBotReply = botReply; window.__tsChatUserMsg = userMsg; window.__tsChatEscape = escapeHtml;
  window.__tsChatTyping = botTyping;

  window.__tsChatDefaultQuick = ['Get a call or text back', 'What does it cost?', 'What does the CRM do?', 'How does the phone line work?'];
  window.__tsChatGreet = function () {
    botReply("Hi, I'm the Top Shelf AI assistant. Ask me anything about the CRM, the phone line, LedgerPro or a website. What kind of business do you run?", 400);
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

  window.__tsChatFind = findAnswer;
  window.__tsChatRespond = function (text) {
    var res = findAnswer(text);
    botReply(res.a, 700);
    return res; // { a, cap }
  };

  function handle(text) {
    if (!text || !text.trim()) return;
    userMsg(text);
    if (text === window.__tsChatDefaultQuick[0]) { window.__tsChatStartCapture(''); return; }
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
  var sending = false, waiting = '';

  // phones: every number they gave; labels: what they call them; contact: the best one; mail: they'd rather have an email; asked: the number the texting box was about; done: they've said what they need
  function blank(more) { return Object.assign({ active: false, step: 0, name: '', business: '', phones: [], labels: {}, contact: '', picked: 0, mail: false, email: '', need: '', asked: '', sms: false, back: '', done: false }, more); }
  var lead = blank();

  function ask(q, delay) { window.__tsChatBotReply(q, delay || 450); }

  function start(need) {
    lead = blank({ active: true, step: 1, need: need || '' });
    take(need);
    window.__tsChatSetQuick(['Never mind']);
    ask("Great, I just need a few details. What's your name?");
  }
  window.__tsChatStartCapture = start;

  // Leaves the scripted details flow and brings back the starter replies.
  function cancel() {
    if (!lead.active) return;
    lead = blank();
    window.__tsChatSetQuick(window.__tsChatDefaultQuick);
  }
  window.__tsChatCancelCapture = cancel;

  /* The success line only fires on an actual 2xx with a JSON body. If we can't deliver,
     we say so and hand over the phone number, so a failed send never reads as success. */
  var saved = null; // who we already have, for when they add another number
  function submit() {
    if (sending) return; // a second send while the POST is in flight does nothing
    sending = true; lead.step = 0; window.__tsChatSetQuick([]);
    var payload = chatLeadPayload(lead, location.href), again = !!saved, more = lead.phones.length > 1;

    fetch(LEAD_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
      .then(chatReadReply)
      .then(function (d) {
        if (!d || !d.ok) throw new Error('bad');
        sending = false;
        if (!again && window.tsTrack) window.tsTrack('generate_lead'); // confirmed chat lead
        ask("You're all set, " + window.__tsChatEscape(lead.name.split(' ')[0]) + ". " + (!lead.contact ? "We'll be in touch." : lead.back === 'Email' ? "We'll email you back." : "We'll " + (lead.back === 'Text' ? 'text' : 'call') + " you " + (more ? 'at ' + chatShowPhone(lead.contact) + ' first, and keep your other number' + (lead.phones.length > 2 ? 's' : '') + ' on file.' : 'back.')) + (lead.back === 'Email' ? ' Our address is' : ' Prefer email?') + " <a href='mailto:contact@topshelfsolutions.io'>contact@topshelfsolutions.io</a>", 500);
        lead.active = false; captured = true; saved = lead; // the AI knows not to ask for their details again
        next();
      })
      .catch(function () {
        sending = false;
        ask("That didn't send, and I don't want your request to get lost. Call or text <a href='tel:+14698333033'>(469) 833-3033</a>, or email <a href='mailto:contact@topshelfsolutions.io'>contact@topshelfsolutions.io</a>, and we'll pick it up right away.", 500);
        lead.active = false;
        next();
      });
  }
  // what they typed while their details were on the way
  function next() { var t = waiting.trim(); waiting = ''; if (t) window.__tsChatHandle(t); }

  // Same 10DLC wording as the Contact form. A ticked box is a yes, an unticked box is a no.
  var CONSENT_HTML =
    '<label class="tsc-consent"><input type="checkbox" name="sms_consent"><span>Yes, text me. By checking this box, I agree to receive SMS text messages from Top Shelf Business Solutions (follow-ups about my request, appointment reminders, account updates, and occasional offers) at the number provided. Message frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of purchase. See our <a href="privacy.html">Privacy Policy</a>, <a href="terms.html">Terms</a> and <a href="privacy.html#sms-terms">SMS Terms</a>.</span></label>'
    + '<button type="button" class="tsc-go">Continue</button>';

  // Keeps any phone numbers and email in a message. Says whether there was a new one.
  function take(text) {
    var more = chatPhones(text).filter(function (p) { return !chatHasPhone(lead.phones, p); }), e = chatEmail(text), isNew = more.length > 0 || (!!e && e !== lead.email);
    lead.phones = lead.phones.concat(more); Object.assign(lead.labels, chatLabels(text)); if (e) lead.email = e;
    return isNew;
  }
  // They point at another number we already have ("use the office one instead"): that one is the best one now, or we ask when it isn't clear.
  function switched(text) {
    var known = chatPhones(text).some(function (p) { return chatHasPhone(lead.phones, p) && !chatHasPhone([lead.contact], p); });
    var best = known || /\b(use|call|text|try|reach|better|best|switch|instead|actually|rather|prefer)\b/i.test(text) && chatOnlyPicks(text) ? chatPickPhone(text, lead.phones, lead.labels) : '';
    if (!known && (!best || best === lead.contact)) return false;
    if (best) { lead.contact = best; lead.picked = lead.phones.length; } else lead.picked = 0;
    return true;
  }
  // The next thing we still need to know: which number is best, may we text it, a call or a text, what it's about. Then it's sent.
  function reach() {
    window.__tsChatSetQuick(['Never mind']);
    if (lead.phones.length > 1 && lead.picked !== lead.phones.length) { lead.step = 33; askBest(BEST); return; }
    if (lead.phones.length === 1) lead.contact = lead.phones[0];
    if (lead.contact && lead.back !== 'Email' && lead.asked !== lead.contact) {
      // an earlier box was about another number
      panel.querySelectorAll('.tsc-go, .tsc-consent input').forEach(function (b) { b.disabled = true; });
      lead.sms = false; lead.back = ''; lead.step = 31;
      ask((lead.phones.length > 1 ? 'Is it OK to text ' + chatShowPhone(lead.contact) + '?' : '') + CONSENT_HTML, 450); return;
    }
    // a text back is only offered to someone who just agreed to texts
    if (lead.sms && !lead.back) { lead.step = 35; window.__tsChatSetQuick(['Call me back', 'Text me back', 'Never mind']); ask("Would you rather get a call or a text back?"); return; }
    if (!lead.done) { lead.step = 4; askNeed(); return; }
    submit();
  }
  var BEST = 'Which number is best to reach you at?';
  function askBest(q, delay) { window.__tsChatSetQuick(lead.phones.map(chatShowPhone).concat('Never mind')); ask(q, delay); }

  function askNeed() { ask("Last one: what would you like help with, and when is a good time to reach you? You can say 'not sure'."); }

  panel.addEventListener('click', function (e) {
    var go = e.target.closest && e.target.closest('.tsc-go');
    if (!go || lead.step !== 31) return;
    var box = go.parentNode.querySelector('input[name=sms_consent]');
    lead.sms = !!(box && box.checked); lead.asked = lead.contact;
    box.disabled = true; go.disabled = true;
    window.__tsChatUserMsg(lead.sms ? 'Yes, text me' : 'No texts, thanks');
    reach();
  });

  function step(text) {
    if (lead.step === 0) { // their details are on the way
      var now = chatOffTopic(text, 0); if (now && now.crisis) ask(now.a); else waiting += ' ' + text;
      return;
    }
    if (/^\s*never\s*mind\b/i.test(text)) { cancel(); ask("No problem. Ask me anything else about Top Shelf."); return; }
    // somebody in trouble is not a lead: stop asking
    var hard = chatOffTopic(text, 0);
    if (hard && (hard.crisis || (hard.stop && lead.step < 4))) { cancel(); ask(hard.a); return; }
    var again = ['', "Now, what's your name?", "And what's your business or trade?", "What's the best email or phone number to reach you?"][lead.step], has = chatFindContact(text);
    // a question is not a name: answer it, then ask again
    if ((lead.step < 4 || lead.step === 33) && chatIsQuestion(text) && !has && !(lead.step === 33 && chatOnlyPicks(text) && chatPickPhone(text, lead.phones, lead.labels))) {
      var side = chatOffTopic(text, 0);
      if (side && side.plain) window.__tsChatBotReply(side.a, 700);
      else if (window.__tsChatFind(text).none && !/^\W*why\b/i.test(text)) { lead.need = [lead.need, 'Asked: ' + text.trim()].filter(Boolean).join('\n'); window.__tsChatBotReply("I don't want to guess on that one, so I'll pass it along and we'll answer it when we talk.", 700); }
      else if (lead.step === 33 && window.__tsChatFind(text).none) window.__tsChatBotReply("So we try the right one first. We'll keep the other one on file, and go over anything else when we talk.", 700); else window.__tsChatRespond(text);
      if (lead.step === 33) askBest(BEST, 1100); else ask(again, 1100);
      return;
    }
    // a number typed along with (or in place of) their name or business
    if (lead.step < 3 && has) {
      take(text); var rest = chatIsQuestion(text) ? '' : chatWithoutContact(text);
      if (!/[a-z]{2}/i.test(rest)) { ask('Thanks, got that. ' + again); return; }
      text = rest;
    }
    if (lead.step === 1) { lead.name = chatCleanName(text); lead.step = 2; ask("Thanks, " + window.__tsChatEscape(lead.name.split(' ')[0]) + ". What's your business or trade?"); return; }
    if (lead.step === 2) { lead.business = text.trim(); lead.step = 3; if (lead.phones.length || lead.email) { reach(); return; } ask("Got it. What's the best email or phone number to reach you?"); return; }
    if (lead.step === 3) { take(text); if (lead.phones.length || lead.email) reach(); else ask("That doesn't look like a full email or phone number. Could you check it and send it again?"); return; }
    if (lead.step === 33) {
      take(text);
      var best = chatPickPhone(text, lead.phones, lead.labels);
      // "just email me"
      if (!best && (lead.mail && lead.email || /\be-?mail\b|@/i.test(text))) {
        lead.mail = true;
        if (!lead.email) { ask("Sure. What's your email address?"); return; }
        best = lead.phones[0]; lead.back = 'Email'; lead.sms = false;
      }
      if (!best) { askBest('Which one is best? Tap it, or type the number.'); return; }
      lead.contact = best; lead.picked = lead.phones.length; reach(); return;
    }
    var more = take(text);
    if (lead.step === 31) { if (more || switched(text)) reach(); else ask("Tick the box above if you're OK with texts, then press Continue."); return; }
    if (lead.step === 35 && !more && switched(text)) { reach(); return; }
    if (lead.step === 35) { if (/(don['\u2019]?t|do not|not?|stop)\s+(send\s+|want\s+)?(me\s+)?(a\s+|any\s+)?text/i.test(text)) lead.sms = false; // they changed their mind about texts
      lead.back = !lead.sms ? 'Call' : /text/i.test(text) && !/(don['\u2019]?t|not?)\s+(a\s+)?text/i.test(text) ? 'Text' : 'Call'; reach(); return; }
    if (lead.step === 4 && !more && !has && switched(text)) { reach(); return; }
    if (lead.step === 4) { lead.need = [lead.need, text.trim()].filter(Boolean).join('\n'); lead.done = true; if (chatFindContact(text) && !more && switched(text)) lead.picked = 0; reach(); return; }
  }

  // The scripted flow: keyword answers + step-by-step capture. It is the fallback
  // for when the AI assistant below can't be reached.
  // what they asked for goes on the lead
  function needOf(text) { return chatFindContact(text) || CHAT_REFUSE.test(text.replace(/[\u2018\u2019]/g, "'")) || /crm|website|phone line|ledger/i.test(text) ? text.trim() : ''; }
  // the replies that are the same with or without the AI: [text, off topic?], or null
  // Another number or email from someone we already have: same person, nothing asked twice.
  function another(text) {
    if (!captured) return false;
    var had = saved || fromTurns(), typed = chatFindContact(text);
    lead = blank({ active: true, name: had.name, business: had.business, contact: had.contact, asked: had.asked, sms: had.sms, back: had.back === 'Email' ? '' : had.back, email: had.email, need: 'Another way to reach them', done: true, labels: Object.assign({}, had.labels),
      phones: had.contact ? [had.contact].concat(had.phones.filter(function (p) { return p !== had.contact; })) : [], picked: had.phones.length });
    var wont = CHAT_REFUSE.test(text.replace(/[\u2018\u2019]/g, "'"));
    if (!take(text) && (wont || !switched(text))) { lead = blank(); if (typed) window.__tsChatBotReply(wont ? WONT : ALLSET, 700); return !!typed; }
    if (lead.name) reach(); else { lead.step = 1; ask("Thanks, got that. What's your name?"); }
    return true;
  }
  // The AI took their details: their name and numbers, read back from the conversation.
  function fromTurns() {
    var had = blank(), user = turns.filter(function (t) { return t.role === 'user'; }).map(function (t) { return t.content; });
    turns.forEach(function (t, i) {
      if (t.role === 'assistant' && turns[i + 1] && /\bname\b[^.!]*\?/i.test(t.content) && !/\b(business|company)( |'s )name\b/i.test(t.content)) {
        var n = chatCleanName(chatWithoutContact(turns[i + 1].content));
        if (!had.name && /[a-z]{2}/i.test(n) && n.split(' ').length < 5 && !chatIsYes(n) && !chatIsNo(n) && !chatIsQuestion(n)) had.name = n;
      }
    });
    user.forEach(function (t) { Object.assign(had.labels, chatLabels(t)); });
    had.phones = chatPhones(user.join(' , ')); had.email = chatEmail(user.join(' , '));
    // the one the AI read back to them last is the one it saved
    var back = chatPhones(turns.filter(function (t) { return t.role === 'assistant'; }).map(function (t) { return t.content; }).reverse().join(' , '))[0];
    had.contact = back && had.phones.filter(function (p) { return chatHasPhone([p], back); })[0] || had.phones[0] || '';
    return had;
  }
  function fixed(text) {
    var off = chatOffTopic(text, jokes);
    if (off) { if (!off.plain) jokes++; return off.a; }
    if (chatDeclines(text) && !chatFindContact(text)) return WONT;
    if (captured && !chatFindContact(text) && chatWantsCapture(text)) return "You're all set, we have your details. If there's a better number to reach you at, type it here.";
    if (captured && (chatIsYes(text) || /^\W*(thanks?|thank you|thx|great|perfect|cool)\b.{0,20}$/i.test(text))) return ALLSET;
    return null;
  }
  // The scripted flow: answers from the site + step-by-step capture. It is the fallback
  // for when the AI assistant below can't be reached.
  function scripted(text) {
    if (another(text)) return;
    var f = fixed(text), none = window.__tsChatFind(text).none, reply = window.__tsChatBotReply;
    window.__tsChatSetQuick([window.__tsChatDefaultQuick[0]]);
    if (f) { reply(f, 700); return; }
    // a yes to our offer, a number, or asking for a call starts the details questions
    if (chatFindContact(text) || chatIsYes(text) || chatWantsCapture(text)) { start(needOf(text)); return; }
    if (chatIsNo(text) || chatLeaves(text)) { reply("No problem. I'm here if you want to know anything about Top Shelf.", 600); return; }
    // their trade, in a few words: that's a lead
    if (none && !chatIsQuestion(text) && (/^\W*(i|we|i['\u2019]?m|we['\u2019]?re|my \w+ and i)\b.*\b(run|own|do|have|start\w*|sell|fix|clean|am|are|work|bake|build|manage|teach)\b/i.test(text) || /^\W*(?!you|this|that|what|why|how|who|when|where|which|too|very|not|lol|hmm|nothing|whatever)[a-z&'-]{3,}( [a-z&'-]+){0,3}\W*$/i.test(text))) {
      reply("Good to know. We fit the CRM to how you work, at the same price. Leave your name and number, and we'll call or text you with how it would look for you. Want to do that?", 700); return;
    }
    var res = window.__tsChatRespond(text); // renders the answer
    if (res && res.cap) setTimeout(function () { if (!lead.active) start(''); }, 1500);
  }

  /* AI assistant: the CRM answers each turn from the whole conversation and saves
     the lead itself once the visitor confirms their details. Any failure switches
     this visit to the scripted flow, so the widget never goes dead. */
  var CHAT_ENDPOINT = chatCrmUrl('/api/website-chat', location);
  var WONT = "Understood, we won't. If you have a question about Top Shelf, just ask it here.";
  var ALLSET = "You're all set, we have your details. What else would you like to know about Top Shelf before we talk?";
  var turns = [], told = {}, aiDown = false, captured = false, faqReady, jokes = 0, asking = false, typed = '';

  // reads the live FAQ once a visit; the chat still works without it
  function readSite() {
    return faqReady = faqReady || fetch('/faq.html', { signal: AbortSignal.timeout ? AbortSignal.timeout(4000) : undefined }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (h) {
      var d = new DOMParser().parseFromString(h, 'text/html'), one = function (e) { return e.textContent.replace(/\s+/g, ' ').trim(); };
      window.__tsChatFaq = Array.prototype.map.call(d.querySelectorAll('details'), function (e) {
        var q = e.querySelector('summary'), s = one(q); q.remove(); return { q: s, a: one(e) };
      }).filter(function (f) { return f.q && f.a; });
    }).catch(function () { window.__tsChatFaq = []; });
  }
  window.__tsChatReadSite = readSite;

  // an answer from the site itself
  function say(text, a) {
    turns.push({ role: 'user', content: text.slice(0, 1000) }, { role: 'assistant', content: plain(a).slice(0, 1000) });
    window.__tsChatBotReply(a, 700);
    window.__tsChatSetQuick(window.__tsChatDefaultQuick);
  }
  function plain(h) { var d = document.createElement('div'); d.innerHTML = h.replace(/<br>/g, '\n'); return d.textContent; }
  function siteAndTurns() { var s = chatSiteTurns(window.__tsChatFaq).slice(0, 24); if (asking && turns.length > 40 - s.length) s = s.slice(0, 2); /* the CRM takes 40 at most: their name and number matter more than our facts */ return s.concat(turns.slice(s.length - 40)); }

  window.__tsChatHandle = function (text) {
    if (lead.active) { step(text); return; }
    if (!window.__tsChatFaq) { readSite().then(function () { window.__tsChatHandle(text); }); return; }
    if (aiDown) { scripted(text); return; }

    if (another(text)) return;
    typed += ' ' + text;
    var said = turns.length ? turns[turns.length - 1].content : '', known = window.__tsChatFind(text), off = asking && chatOffTopic(text, 0), f = asking ? off && off.crisis && off.a : fixed(text);
    if (f) { say(text, f); return; }
    // a yes to our offer, a number, or asking for a call goes straight to the details questions, unless the AI is already taking them
    var offered = /\?/.test(said) && /\b(call|text|reach|contact) (or (call|text) )?(you|back)\b|leave your (name|details)|want to do that/i.test(said);
    if (!asking && (chatFindContact(text) || (!captured && chatIsYes(text) && offered) || chatWantsCapture(text))) { start(needOf(text)); return; }
    window.__tsChatSetQuick([]);
    // the starter questions and anything about price are answered here, word for word from the site (a repeat goes to the AI)
    if (window.__tsChatDefaultQuick.indexOf(text) > 0 || (!asking && known.now && !told[known.a])) {
      told[known.a] = 1;
      say(text, known.a);
      return;
    }
    turns.push({ role: 'user', content: text.slice(0, 1000) });
    var bubble = window.__tsChatTyping();

    fetch(CHAT_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: siteAndTurns(), page: location.href.slice(0, 300), captured: captured }) })
      .then(function (r) { if (!r.ok) throw new Error('bad'); return r.json(); })
      .then(function (d) {
        if (!d || typeof d.reply !== 'string') throw new Error('bad');
        var out = d.reply;
        // the website wins: a reply with a price or allowance that isn't on it is swapped for the site's own answer
        if (!d.captured && !chatAgrees(out, window.__tsChatFaq, typed)) out = plain(!known.none ? known.a : /\$|\b(price|cost|fee|minutes|month)/i.test(out) ? window.__tsChatFind('what does it cost').a : "That's one for our team to go over with you. Want us to call or text you?");
        // a reply that just stops still offers the call or text back
        if (!asking && !d.captured && !captured && out.indexOf('?') < 0 && !chatIsNo(text) && !/\b(thanks|thank you)\b/i.test(text)) out += ' Want us to call or text you and go over it?';
        // once the AI starts taking details it finishes, until they're saved or the visitor leaves (a plain "no" answers the AI's own question)
        asking = !captured && !d.captured && !chatLeaves(text) && (asking || /\b(your|full|first|last|business|best|good|callback) (full |first |last |best |business |phone |cell |email |company |contact |good )*(name|number|email( address)?)\b[^.!]*\?|\bcan we text you at\b/i.test(out));
        turns.push({ role: 'assistant', content: out.slice(0, 1000) });
        bubble.innerHTML = window.__tsChatEscape(out).replace(/\n/g, '<br>')
          .replace(/topshelfsolutions\.io\/booking/g, '<a href="booking.html">topshelfsolutions.io/booking</a>');
        window.__tsChatShowFrom(bubble);
        if (d.captured && !captured && window.tsTrack) window.tsTrack('generate_lead'); // confirmed chat lead
        captured = captured || !!d.captured;
        window.__tsChatSetQuick(captured ? [] : [window.__tsChatDefaultQuick[0]]);
      })
      .catch(function () {
        aiDown = true;
        bubble.remove();
        // the AI dropped out while taking details: carry on here, with what they already told us
        if (asking) { asking = false; start('From the chat: ' + typed.trim().slice(0, 600)); return; }
        scripted(text);
      });
  };
})();

}
