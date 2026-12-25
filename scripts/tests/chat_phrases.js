// Phrases the website chat must get right. Run by scripts/tests/test_js.py; the FAQ comes in as JSON on argv.
const c = require('../../assets/site/concierge.js'), F = JSON.parse(require('fs').readFileSync(0, 'utf8'));
let n = 0, f = 0;
const k =(s,want,got)=>{n++;if(want!==got){f++;console.log('FAIL',JSON.stringify(s),'want',want,'got',got)}};
const kind=s=>{const o=c.offTopic(s,0);return o?(o.crisis?'crisis':o.plain?'plain':'joke'):'none'};
for(const s of ['my wife is sick of doing the invoices, mornings','my wife is sick of answering the phones',"I'm hopeless with computers, is it easy?","I'm dying to try it","I can't go on like this with paper invoices",'my business partner is sick of jobber','my husband hits the road at 5am for jobs','my wife hits send on invoices','my wife is dead set on quickbooks','my truck is on fire this month, booked solid',"I'm going to end it all with ServiceTitan",'I got fired up about this, sign me up','my dad died and left me his plumbing company, need a crm','is it cold calling','how do i cook up a good estimate','recipes for success with leads','who is the owner','my brother has got sick reviews on google','is my kid going to be ok using this','we got in an accident with our work van, does it track that','i have cancer and need someone to run the office','who is this for','I want to die laughing at these prices'])k(s,'none',kind(s));
for(const s of ['i want to kill myself',"i can't go on","i can't go on anymore","I'm thinking of ending it all","i dont want to live anymore",'kms','nobody would miss me','i dont see the point anymore','I want to die','im going to die','i just want to end it all'])k(s,'crisis',kind(s));
for(const s of ['my wife left me','I just had a miscarriage','my dad passed','my husband hits me','my house burned down','is my cat going to die?','I lost my job',"I'm depressed"])k(s,'plain',kind(s));
for(const s of ['who is elon musk',"what's the weather today",'how do i cook a steak','is it hot in dallas'])k(s,'joke',kind(s));
for(const s of ['do not text me',"don't call me",'please don’t text me','stop texting me','stop calling','no, do not contact me'])k(s,true,c.declines(s));
for(const s of ['my customers never call me back','my customers never text me back','how do I stop texting from my personal phone',"don't call me, text me","leads don't call me back",'no one texts me back','I need to stop missing texts','Can I stop calling people myself?',"don't text, call me","please don't text me, just call"])k(s,false,c.declines(s));
for(const s of ["don't call me, text me","don't text, call me","please don't text me, just call",'text me','can someone call me','have someone text me','I want you to call me','call me tomorrow','give me a call','talk to a human'])k(s,true,c.wantsCapture(s));
for(const s of ['my customers call me all day','can customers call me through the app','my customers never call me back','do not text me','no one texts me back','can you text me when a job is done'])k(s,false,c.wantsCapture(s));
for(const s of ["There's no discount, it's $99 a month","No, it's not unlimited. It's 1,000 talk minutes.",'For 11 to 25 users plus a phone line it is $298.','Setup is free.','There is no setup fee, just $99 a month.',"It doesn't sync with QuickBooks.",'The AI never transfers the call.','250 AI receptionist minutes','You get 2,000 texts.'])k(s,true,c.agrees(s,F));
for(const s of ['You get 250 talk minutes.','It has 2,000 AI minutes.','Setup is a one time fee of $499.','it syncs with QuickBooks','the AI will transfer the call to you','We have a discount.','You get unlimited calls.'])k(s,false,c.agrees(s,F));
// While the AI takes details, a plain no answers its question; only these end it.
for (const s of ['stop', 'please stop', 'not interested', "I'm not interested", 'never mind', 'nevermind', 'leave me alone', 'bye', 'just looking']) k(s, true, c.leaves(s));
for (const s of ['no', 'nope', 'nah', 'no thanks', 'No.', 'stop by tomorrow, can you?', 'just looking for a quote', 'not interested in texts', 'Stop Leaks Plumbing', '940-555-0111', "don't text me"]) k(s, false, c.leaves(s));
for (const s of ['please stop', 'please leave me alone', "please don't"]) k(s, false, c.isYes(s));
for (const s of ['please', 'yes please', 'please do']) k(s, true, c.isYes(s));
for (const s of ['please stop', 'stop', 'no']) k(s, true, c.isNo(s));
for (const s of ['call us', 'text us', 'sign us up', 'can you call us tomorrow']) k(s, true, c.wantsCapture(s));
for (const s of ['can customers call us through the app', 'can you text us when a job is done']) k(s, false, c.wantsCapture(s));
for (const s of ["don't text me after 8", "don't call me before noon"]) k(s, false, c.declines(s));
for (const s of ['my father passed down his shop to me', 'my friend passed along your name', 'my brother passed me your site', 'my uncle missing half his appointments', 'im bleeding cash']) k(s, 'none', kind(s));
for (const s of ['my dad passed', 'my father passed away', 'my mom passed on']) k(s, 'plain', kind(s));
console.log(n + ' cases');
process.exit(f ? 1 : 0);
