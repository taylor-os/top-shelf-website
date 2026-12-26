/* Sample companies for the standalone pages: one per trade, same screens as Everline in ../app/try-data-1.js.
   Everything is made up. Only name features the CRM has. The AI receptionist takes a message; it does not book on a call.
   jobs "person|start|hours|customer|job|tone|town"  tone: v on the way, a working, b scheduled */
(()=>{const T=window.TRY,p=s=>s.split('|'),t=h=>{const m=Math.round(h%1*60),H=Math.floor(h);return`${H%12||12}:${String(m).padStart(2,'0')} ${H<12?'AM':'PM'}`};
const CH={v:'v:On the way',a:'a:Working',b:'b:Scheduled'};
function mk(slug,o){
 const S=o.staff.map(p),J=o.jobs.map(p).sort((a,b)=>a[1]-b[1]),fn=i=>S[i][0].split(' ')[0],w=o.word||'job',W=w[0].toUpperCase()+w.slice(1),own=o.who,of=own.split(' ')[0];
 const late=J.filter(j=>j[5]!=='a'),C=o.call,E=o.est.map(p),same=E[0][0]===C.name,V=o.inv.map(p),sum=a=>'$'+a.reduce((x,r)=>x+parseFloat(r[3].replace(/[$,]/g,'')),0).toLocaleString('en-US',{minimumFractionDigits:2}),un=V.filter(r=>r[2][0]==='a'),pd=V.filter(r=>r[2][0]==='g');
 const jr=j=>`${t(+j[1])}|${j[3]}|${j[4]} · ${fn(j[0])}|${CH[j[5]]}`;
 T[slug]={label:o.label,biz:o.biz,who:own+' · Owner',theme:'everline tr-'+slug,mark:o.mark,
 nav:['-Every day','Today:home','Schedule:calendar-days',(o.jobs_label||'Jobs')+':'+(o.icon||'wrench-screwdriver'),'Customers:users','Inbox:inbox:2','-Money','Estimates:document-text','Invoices:banknotes','-Grow','Reviews:star','Automations:bolt','-Setup','Team:user-group','Settings:cog-6-tooth'],
 tabs:['Today','Schedule',o.jobs_label||'Jobs','Inbox'],
 s:{
 Today:{h:'Good morning, '+of,sub:`<b>${J.length} ${w}s today</b> · 3 things need you`,k:[`${W}s today|${J.length}|${S.length} people out`,`Booked|${o.week}|this week`,`Unpaid|${sum(un)}|${un.length} invoices|a`,`Open estimates|${E.length}|${sum(E)}`],
  l:[{t:'Next up',n:'4 of '+J.length,go:o.jobs_label||'Jobs',rows:late.slice(0,4).map(jr)}],
  r:[{t:'Needs attention',n:3,go:'Inbox',rows:[`#phone|${C.name}|${C.short}`,`#chat-bubble-left|${o.text.name}|${o.text.in}`]},{t:'Follow up',go:'Estimates',rows:[`#document-text|${E[0][0]}|${E[0][1].split(' · ')[0]} · ${E[0][3]}`]}]},
 Schedule:{sub:`Today · <b>${J.length} ${w}s</b>, none unassigned`,btn:'New '+w,b:[{sched:{staff:S.map((s,i)=>`${s[0]}|${s[1]} · ${J.filter(j=>j[0]==i).length} ${w}s`),from:7,to:15,ev:J.map(j=>[j[0],j[1],j[2],j[3],j[4],j[5]].join('|'))}}]},
 [o.jobs_label||'Jobs']:{sub:`${J.filter(j=>j[5]==='a').length} working · ${J.filter(j=>j[5]==='v').length} on the way · ${J.filter(j=>j[5]==='b').length} scheduled`,btn:'New '+w,l:[{t:'Today',n:J.length,rows:J.slice(0,7).map(jr)}],
  r:[{t:'Waiting on payment',n:un.length,go:'Invoices',rows:un.map(r=>`|${r[0]}|${r[1]}||${r[3]}`)},{t:'Tomorrow',rows:o.tomorrow}]},
 Customers:{sub:'Everyone you’ve worked for, in one list',btn:'New customer',l:[{rows:[...late.slice(0,5).map(j=>`@|${j[3]}|${j[6]} · today ${t(+j[1])}`),`@|${E[0][0]}|Estimate open|a:Estimate`,...(same?[]:[`@|${C.name}|Called ${C.when}|r:Call back`])]}],
  r:[{t:late[0][3],kv:o.record},{t:'History',rows:o.history}]},
 Inbox:{sub:'Calls and texts, one thread per customer',b:[{chat:{list:[same?`${C.name}|Mon|Estimate sent`:`${C.name}|${C.when}|AI took a message|u`,`${o.text.name}|7:10 AM|${o.text.in}|u`,`${E[same?1:0][0]}|Mon|Estimate sent`,`${pd[0][0]}|Mon|Paid ${pd[0][3]}`,`${o.rev.map(r=>r.split('|')[0]).find(n=>n!==pd[0][0])}|Sun|Left a review`],open:{n:C.name,s:C.num,m:[`call|AI receptionist answered|${C.when} · ${C.note}`,...(C.night?[`out|${C.night}`]:[]),`out|${C.reply}|${C.at||'7:32 AM'}`,...(C.more||[])]}}}]},
 Estimates:{sub:`<b>${E.length} open</b> · ${sum(E)} waiting on customers`,btn:'New estimate',l:[{t:'Waiting on customers',n:E.length,rows:E.map(r=>`@|${r[0]}|${r[1]}|${r[2]}|${r[3]}`)},{t:'Recently approved',rows:o.won.map(r=>'@|'+r)}],
  r:[{t:E[0][0],kv:o.lines},{note:'Sent by text Friday. An automatic follow-up went out Monday.'}]},
 Invoices:{sub:'Reminders go out automatically',btn:'New invoice',k:[`Unpaid|${sum(un)}|${un.length} invoices|a`,`Paid this week|${sum(pd)}|${pd.length} invoices|g`],b:[{tbl:{h:['Customer','Work','Status','Amount'],r:o.inv}}]},
 Reviews:{sub:'Ask happy customers for a Google review',btn:'Ask for a review',l:[{t:'New on Google',n:o.rev.length,rev:o.rev}],r:[{t:'Asked by text',n:4,rows:pd.slice(0,3).map((r,i)=>`|${r[0]}|${fn(i%S.length)}|b:Sent`)}]},
 Automations:{sub:'<b>6 automatic texts</b>, all on, in your words',btn:'New automation',b:[{tog:o.auto}]},
 Team:{sub:`<b>${S.length+2} people</b> · your plan covers 1 to 10`,btn:'Invite someone',l:[{rows:[`@|${own}|Owner|n:Everything`,`@|${o.office}|Office manager|n:Everything`,...S.map(s=>`@|${s[0]}|${s[1]}|n:Own ${w}s`)]}],r:[{t:`What ${fn(2)} can do`,set:[`Sees own ${w}s||on`,'Send estimates and invoices||on','Take card payments||on','Hear every call||off','Change settings||off']}]},
 Settings:{sub:'How the CRM runs for your business',l:[{t:'Business',set:['Business hours|'+o.hours,'Business number|'+o.num,'Website requests|The form on your site lands here|on','Card payments|Taken in person and by text link|on']},{t:'Texts',set:['Text wording|Every automatic text is yours to edit','Missed-call text back|Sent when nobody picks up|on']}],r:[{t:'Who sees what',set:['Owner|Everything','Office manager|Everything','Field team|Their own '+w+'s']},{t:'Security',set:['Two-step login|On for everyone|on','Your data|Yours to take, no charge']}]}
 }}}
const AU=(a,b,x)=>[`Visit confirmation|When ${a} is booked|14 this week`,'Appointment reminder|9 AM the day before|9 went out Mon',`On-my-way text|When ${/^[aeiou]/.test(b)?'an':'a'} ${b} taps On my way|1 today`,'Estimate follow-up|3 days after sending, if not approved|2 sent Mon',x,'Unpaid invoice reminder|Once, when it’s overdue|2 sent'];

mk('hvac',{label:'HVAC',biz:'Northpoint Air',who:'Marisol Vega',office:'Dana Whitlock',mark:'fire',week:31,hours:'Mon to Sat, 7 AM to 6 PM',num:'(469) 555-0118',
 staff:['Cole Barrett|Install lead','Andre Simms|Service tech','Tess Nguyen|Service tech'],
 jobs:['0|7|4|Garcia Family|Change-out, 3.5 ton heat pump|a|Frisco','0|11.5|2|Paul Whitman|Start-up check, new furnace|b|Plano','1|7.5|1.5|Joan Ellery|No heat, igniter glows then quits|v|Allen','1|9.5|2|Curtis Webb|Blower runs, no warm air|b|McKinney','1|12|2|Lakeview Dental|Rooftop unit tripping|b|Plano','2|8|1.5|Sam Okafor|Fall tune-up, two systems|b|Prosper','2|10|1.5|Renee Castillo|Thermostat reads 5° off|b|Frisco','2|12|2|Hal Jennings|Tune-up and filter change|b|Allen'],
 call:{name:'Denise Rowland',num:'(469) 555-0163',when:'9:47 PM',short:'No heat upstairs, called last night',note:'Heat pump blowing cold air upstairs since 6 PM. Two kids at home. Trane, about 9 years old. Wants the first opening.',auto:'Hi Denise, this is Northpoint Air. We have your message about the heat upstairs. Someone will reach out when the office opens at 7.',night:'Hi Denise, it’s Marisol, the owner at Northpoint. I got your message and I’m calling you now.|9:56 PM',reply:'Morning Denise, it’s Dana at Northpoint. Andre has you at 2:15 today. Does that still work?'},
 text:{name:'Sam Okafor',in:'Can you bring two 20x25 filters?'},
 est:['Lorraine Beck|3 ton system, two options · followed up Mon|b:Sent|$9,480.00','Kevin Park|Replacement AC, three options · sent Mon|b:Sent|$8,150.00','Bright Start Daycare|Mini-split, nap room · sent Sun|b:Sent|$4,320.00','Doug Pruitt|Second thermostat zone|b:Sent|$1,890.00'],
 won:['Garcia Family|3.5 ton heat pump|g:Approved|$11,200.00','Paul Whitman|80,000 BTU furnace|g:Approved|$5,640.00'],
 lines:['Option 1, 14.3 SEER2|$9,480.00','Option 2, 17 SEER2|$12,350.00','Old system haul-off|Included','Total, option 1|$9,480.00|total'],
 inv:['Karen Doyle|Condenser fan motor|a:Reminder sent|$612.00','Priya Nair|Smart thermostat install|a:Due today|$386.00','Hal Jennings|Capacitor replaced|a:Reminder sent|$249.50','Ben Whitaker|Heat pump not heating|g:Paid by card|$428.75','Hannah Cole|Duct cleaning|g:Paid by text|$549.00','Nina Castillo|Furnace igniter|g:Paid by text|$326.50'],
 tomorrow:['|Lisa Moreno|Thermostat not responding||8:00 AM','|Victor Huang|Heat pump tune-up||9:00 AM'],
 record:['System|Carrier gas furnace, 2017','Filter size|16x25x4','Last visit|April, spring tune-up','Address|902 Juniper Bend, Allen'],
 history:['#wrench-screwdriver|Spring tune-up|Andre, April','#banknotes|Paid $129.00 by text|April'],
 rev:['Ben Whitaker|5|Mon|Andre found a bad reversing valve, showed me the part and had us warm by lunch.','Hannah Cole|5|Sun|They texted when they were on the way and the invoice was on my phone before they left.'],
 auto:AU('a visit','tech','Review request|When the bill is paid|5 this week')});

mk('plumbing',{label:'Plumbing',biz:'Copperline Plumbing',who:'Gus Hanley',office:'Maria Teller',mark:'wrench',week:27,hours:'Mon to Fri, 7 AM to 5 PM',num:'(469) 555-0127',
 staff:['Ruben Ortiz|Master plumber','Kelsey Dunn|Plumber','Terrell Banks|Drain tech'],
 jobs:['0|7|2.5|Owen Fischer|Water heater leaking at the base|a|Plano','0|10|2|Megan Lowe|Tankless heater flush|b|Allen','0|12.5|2|Carla Mendez|Gas line for new range|b|McKinney','1|7.5|1.5|Pat Sullivan|Toilet runs all night|v|Frisco','1|9.5|2|Rosa Limon|Shower valve swap|b|Plano','1|12|2|Hillcrest Cafe|Grease trap line slow|b|Plano','2|8|2|Priya Raman|Kitchen drain backing up|b|Allen','2|10.5|1.5|Victor Huang|Main line camera|b|Prosper'],
 call:{name:'Teresa Adkins',num:'(469) 555-0144',when:'10:52 PM',short:'Water under the kitchen sink',note:'Water coming from under the kitchen sink. Shut the valve and it slowed to a drip. House is on Mapleleaf in Plano. Wants a call before 8.',auto:'Hi Teresa, this is Copperline Plumbing. We have your message about the leak under the sink and will call you in the morning.',reply:'Hi Teresa, it’s Maria at Copperline. Kelsey can be there at 8:30. Leave that valve off until then.'},
 text:{name:'Priya Raman',in:'Is 8:00 still good for the drain?'},
 est:['Brenda Kowalski|50 gal water heater · followed up Mon|b:Sent|$2,180.00','Doug Pruitt|Repipe, two baths · sent Mon|b:Sent|$6,900.00','Sofia Alvarez|Tankless upgrade · sent Sun|b:Sent|$4,410.00','Oakmont HOA|Six hose bibs|b:Sent|$1,320.00'],
 won:['Darnell Price|Water softener|g:Approved|$2,640.00','Rosa Limon|Shower valve|g:Approved|$585.00'],
 lines:['50 gal gas heater|$1,340.00','Expansion tank and valve|$260.00','Labor and haul-off|$448.00','Tax on parts|$132.00','Total|$2,180.00|total'],
 inv:['Terrence Hall|Disposal replaced|a:Reminder sent|$412.00','Hillcrest Cafe|Drain clearing|a:Due today|$295.00','Nina Castillo|Toilet reset, new wax ring|a:Reminder sent|$236.50','Darnell Price|Water heater, 50 gal|g:Paid by card|$2,140.00','Luis Ramirez|Slab leak locate|g:Paid by text|$385.00','Alan Whitfield|Kitchen faucet|g:Paid by text|$318.75'],
 tomorrow:['|Lisa Moreno|Hose bib froze||8:00 AM','|Grant Avery|Sewer smell, half bath||10:00 AM'],
 record:['Water heater|40 gal gas, 2014','Shut-off|Left side of garage','Last visit|August, disposal','Address|71 Quail Run, Frisco'],
 history:['#photo|4 photos, before and after|August','#banknotes|Paid $412.00 by card|August'],
 rev:['Alan Whitfield|5|Mon|Ruben walked me through two options and texted the price before touching anything.','Luis Ramirez|5|Sat|Found the slab leak in an hour. The photos made the insurance call easy.'],
 auto:AU('a job','plumber','Review request|When the bill is paid|5 this week')});

mk('electrical',{label:'Electrical',biz:'Brightpath Electric',who:'Simone Archer',office:'Neil Franks',mark:'bolt',week:24,hours:'Mon to Fri, 7 AM to 5 PM',num:'(469) 555-0136',
 staff:['Diego Marsh|Master electrician','Hannah Rowe|Journeyman','Marcus Yu|Apprentice crew'],
 jobs:['0|7|4|Whitman Residence|200 amp panel upgrade|a|McKinney','0|11.5|2|Oakmont HOA|Pool pump breaker trips|b|Allen','1|7.5|2|Leah Turner|EV charger, 60 amp circuit|v|Frisco','1|10|1.5|Joel Barnes|Half the kitchen is dead|b|Plano','1|12|2|Second Street Books|Track lighting|b|McKinney','2|8|2|Alicia Moreno|Eight recessed lights|b|Prosper','2|10.5|1.5|Grant Avery|Ceiling fan on vaulted ceiling|b|Allen','2|12.5|1.5|Chen Family|Outdoor outlets, GFCI|b|Plano'],
 call:{name:'Rick Dalton',num:'(469) 555-0171',when:'6:38 PM',short:'Buzzing sound from the panel',note:'Panel in the garage is buzzing and one breaker feels warm. House built in 1986. He turned that breaker off. Wants someone tomorrow.',auto:'Hi Rick, this is Brightpath Electric. We have your message about the panel. We open at 7 and will call you first thing.',reply:'Hi Rick, Neil at Brightpath. Diego can look at the panel at 11:30. Please leave that breaker off.'},
 text:{name:'Leah Turner',in:'Gate code is 4410 for the charger'},
 est:['Marta Quinn|Whole-house surge and panel · followed up Mon|b:Sent|$3,940.00','Kevin Park|Generator, 22 kW · sent Mon|b:Sent|$11,800.00','Second Street Books|Sign circuit · sent Sun|b:Sent|$860.00'],
 won:['Whitman Residence|200 amp panel|g:Approved|$4,150.00','Leah Turner|EV charger circuit|g:Approved|$1,275.00'],
 lines:['200 amp panel, 40 space|$1,980.00','Surge protector|$310.00','Labor and permit|$1,650.00','Total|$3,940.00|total'],
 inv:['Priya Nair|Dimmer and two outlets|a:Reminder sent|$286.00','Oakmont HOA|Clubhouse exit lights|a:Due today|$742.00','Terrence Hall|Doorbell transformer|a:Reminder sent|$168.00','Ben Whitaker|Dryer circuit|g:Paid by card|$512.00','Hannah Cole|Six can lights|g:Paid by text|$1,140.00','Nina Castillo|Dead outlet traced|g:Paid by text|$189.00'],
 tomorrow:['|Lisa Moreno|Hot tub hookup||8:00 AM','|Victor Huang|Smoke detectors, 7||1:00 PM'],
 record:['Panel|100 amp, 1994','Permit|Filed, city of Frisco','Gate code|4410','Address|3318 Sable Ridge, Frisco'],
 history:['#document-text|Estimate approved by text|Friday','#photo|Panel photos, 3|Friday'],
 rev:['Hannah Cole|5|Mon|Clear price, tidy work, and they cleaned up the drywall dust. Lights look great.','Ben Whitaker|5|Sun|Diego explained why the breaker kept tripping instead of just swapping it.'],
 auto:AU('a job','electrician','Review request|When the bill is paid|5 this week')});

mk('contractor',{label:'Contractor',biz:'Ridgeway Builders',who:'Nate Collier',office:'Joy Pender',mark:'home-modern',week:12,hours:'Mon to Fri, 7 AM to 5 PM',num:'(469) 555-0152',icon:'clipboard-document-list',
 staff:['Luis Herrera|Lead carpenter','Beth Lang|Tile and finish','Omar Reese|Siding and framing'],
 jobs:['0|7|4|Delgado Kitchen|Cabinets, day 2 of 4|a|Plano','0|11.5|3|Avery Deck|Ledger and footings|b|Allen','1|7.5|3|Quinn Bath|Shower tile|a|Frisco','1|11|2|Moreno Bath|Grout and seal|b|Plano','2|7|4|Whitman Siding|West wall, day 2 of 3|a|McKinney','2|12|2|Barnes Garage|Header repair|b|Prosper'],
 call:{name:'Carla Whitfield',num:'(469) 555-0188',when:'Dec 2, 5:51 PM',at:'Dec 3, 7:32 AM',short:'No answer on the kitchen bid yet',more:['out|Hi Carla, here’s the kitchen, priced two ways. View your estimate|Friday, 4:40 PM','out|Hi Carla, checking in on your estimate from Ridgeway Builders. Any questions?|Monday'],note:'Wants a bid on a kitchen remodel in Allen. About 180 square feet, moving one wall. Hoping to start in March. Evenings are best.',auto:'Hi Carla, this is Ridgeway Builders. We have your message about the kitchen and will call to set a walkthrough.',reply:'Hi Carla, Joy at Ridgeway. Nate can walk the kitchen Thursday at 5:30. Want that time?'},
 text:{name:'Delgado Kitchen',in:'Can we move the pendants 6 inches?'},
 est:['Carla Whitfield|Kitchen remodel, two options · followed up Mon|b:Sent|$48,600.00','Marcus Hale|Composite deck, 320 sq ft · sent Mon|b:Sent|$21,400.00','Second Street Books|Built-in shelving · sent Sun|b:Sent|$7,850.00'],
 won:['Delgado Kitchen|Remodel, phase 1|g:Approved|$36,200.00','Quinn Bath|Primary bath|g:Approved|$18,900.00'],
 lines:['Demo and haul-off|$4,200.00','Cabinets and tops|$24,800.00','Electrical and plumbing|$9,100.00','Finish and paint|$10,500.00','Option 1, move the wall|$48,600.00|total','Option 2, keep the wall|$41,300.00|total'],
 inv:['Cole Kitchen|Kitchen remodel, balance|a:Due today|$9,050.00','Hale Patio|Patio cover, balance|a:Reminder sent|$12,400.00','Ortiz Porch|Porch repair, deposit|a:Reminder sent|$1,150.00','Quinn Bath|Primary bath, deposit|g:Paid by card|$5,670.00','Moreno Bath|Bath remodel, part paid|g:Paid by text|$4,300.00','Oakmont HOA|Mailbox kiosk|g:Paid by card|$2,975.00'],
 tomorrow:['|Delgado Kitchen|Countertop template||8:00 AM','|Avery Deck|Inspection, footings||10:30 AM'],
 record:['Contract|$17,200.00','Deposit|Paid','Next visit|Today, grout and seal','Address|588 Fielding Way, Plano'],
 history:['#document-check|Estimate approved by text|Last week','#photo|12 site photos|This week'],
 rev:['Oakmont HOA|5|Mon|Finished when they said they would and sent photos every afternoon.','Chen Family|5|Sat|The change in tile was priced and approved by text the same day. No surprises at the end.'],
 auto:AU('a walkthrough','crew lead','Review request|When the bill is paid|5 this week')});

mk('solar',{label:'Solar',biz:'Sunfield Solar',who:'Iris Beaumont',office:'Theo Grant',mark:'sun',week:9,hours:'Mon to Sat, 8 AM to 6 PM',num:'(469) 555-0181',
 staff:['Wade Kim|Site surveys','Janelle Price|Design and sales','Rob Estes|Install crew'],
 jobs:['0|8|1.5|Hollis Family|Site survey, south roof|v|Prosper','0|10|1.5|Dana Reyes|Site survey, shade check|b|Celina','0|12.5|1.5|Marta Quinn|Battery wall location|b|Frisco','1|9|1|Pete Lawson|Go over the proposal|b|Allen','1|11|1|Gina Bell|Utility bill review|b|Plano','2|7|6|Whitman Residence|18 panels, day 1|a|McKinney'],
 call:{name:'Howard Lin',num:'(469) 555-0190',when:'7:20 PM',short:'Wants a quote, owns the home',note:'Owns the home in Prosper. Summer electric bill about $410. Composition roof, 6 years old. Asked about a battery. Best time is after 5.',auto:'Hi Howard, this is Sunfield Solar. We have your message and will call after 5 tomorrow to set your site survey.',reply:'Hi Howard, Theo at Sunfield. Wade can survey the roof Thursday at 10. Want that spot?'},
 text:{name:'Pete Lawson',in:'Can we add a battery to the quote?'},
 est:['Pete Lawson|9.2 kW system, two options · followed up Mon|b:Sent|$24,600.00','Gina Bell|7.4 kW system · sent Mon|b:Sent|$19,850.00'],
 won:['Whitman Residence|18 panels|g:Approved|$22,300.00'],
 lines:['23 panels, 9.2 kW|$17,900.00','Inverter and rails|$4,100.00','Permit and hookup|$2,600.00','Total|$24,600.00|total'],
 inv:['Whitman Residence|Install payment|a:Due today|$11,150.00','Hollis Family|Survey deposit|g:Paid by text|$250.00','Dana Reyes|Survey deposit|g:Paid by card|$250.00','Oakmont HOA|Panel cleaning|g:Paid by card|$680.00'],
 tomorrow:['|Whitman Residence|18 panels, day 2||7:00 AM','|Howard Lin|Site survey||10:00 AM'],
 record:['Home|Owned','Roof|Composition, 2019','Summer bill|About $380','Address|12 Larkspur Ct, Prosper'],
 history:['#phone|Call answered by AI|Last week','#document-text|Bill uploaded|Friday'],
 rev:['Oakmont HOA|5|Mon|Crew was on time and the clubhouse looks clean again.','Lena Ortiz|5|Sat|They told us which roof face was not worth paneling. Honest from the first call.'],
 auto:AU('a survey','surveyor','Review request|When the bill is paid|5 this week')});

mk('pool',{label:'Pool service',biz:'Clearwater Pool Co.',who:'Dale Mercer',office:'Kim Alvarado',mark:'beaker',word:'stop',jobs_label:'Stops',icon:'map-pin',week:86,hours:'Mon to Fri, 7 AM to 5 PM',num:'(469) 555-0159',
 staff:['Jesse Pratt|Tuesday route, north','Amber Cole|Tuesday route, east','Ty Boone|Repairs'],
 jobs:['0|7|1|Castillo Pool|Weekly clean|a|Frisco','0|8.5|1|Hollis Pool|Weekly clean|b|Prosper','0|10|1|Beck Pool|Weekly clean, low salt|b|Frisco','0|11.5|1|Avery Pool|Weekly clean|b|Celina','1|7.5|1|Oakmont HOA|Clean, test, log|v|Allen','1|9|1|Quinn Pool|Weekly clean|b|Allen','1|10.5|1|Bell Pool|Filter backwash|b|Plano','2|8|2|Whitman Pool|Pump motor, noisy|b|McKinney','2|11|2|Jennings Pool|Heater will not light|b|Allen'],
 call:{name:'Sherry Vance',num:'(469) 555-0176',when:'8:15 AM',short:'Pool turned green over the weekend',note:'Pool turned green after the storm. In-ground, about 15,000 gallons, salt system. Gate is on the left side. Not a customer yet. Wants weekly service too.',auto:'Hi Sherry, this is Clearwater Pool Co. We have your message about the green pool. Kim will text you a time this morning.',reply:'Hi Sherry, Kim at Clearwater. Ty can test and treat it today at 1:30. The dog will need to be inside.'},
 text:{name:'Beck Pool',in:'Side gate is unlocked for Jesse'},
 est:['Jennings Pool|Heater replacement · followed up Mon|b:Sent|$3,280.00','Sherry Vance|Green pool cleanup and weekly service|b:Sent|$465.00','Oakmont HOA|New cartridge filters · sent Sun|b:Sent|$1,140.00'],
 won:['Whitman Pool|Variable speed pump|g:Approved|$1,620.00','Bell Pool|Salt cell|g:Approved|$845.00'],
 lines:['Heater, 266,000 BTU|$2,460.00','Gas and water fittings|$190.00','Labor|$630.00','Total|$3,280.00|total'],
 inv:['Hollis Pool|December service|a:Reminder sent|$185.00','Avery Pool|December service|a:Due today|$185.00','Quinn Pool|Filter cartridges|a:Reminder sent|$240.00','Castillo Pool|December service|g:Paid by card|$185.00','Beck Pool|Salt, 4 bags|g:Paid by text|$62.00','Oakmont HOA|December service|g:Paid by card|$640.00'],
 tomorrow:['|Moreno Pool|Weekly clean||7:00 AM','|Park Pool|Vacuum line leak||9:30 AM'],
 record:['Pool|14,000 gal, salt','Gate|Right side, code 2219','Dog|Inside on Tuesdays','Address|40 Heron Way, Prosper'],
 history:['#photo|Water test photo|Last Tuesday','#banknotes|Paid $185.00 by card|December'],
 rev:['Castillo Pool|5|Mon|Same person every week, and a photo when it is done.','Bell Pool|5|Sat|Told me the salt cell was worn out before it quit on me.'],
 auto:AU('a stop','tech','Review request|When the bill is paid|5 this week')});

mk('property',{label:'Property management',biz:'Larkfield Property Management',who:'Renata Cole',office:'Miles Ford',mark:'building-office-2',word:'work order',jobs_label:'Work orders',icon:'clipboard-document-check',week:19,hours:'Mon to Fri, 9 AM to 5 PM',num:'(469) 555-0194',
 staff:['Hector Vela|Maintenance','Priya Shah|Turnovers','Wes Tillman|Vendors'],
 jobs:['0|7.5|2|Unit 204, Elm Court|Water heater not lighting|a|Plano','0|10|1.5|Unit 11, Birchwood|Disposal jammed|b|Allen','0|12|2|Unit 118, Elm Court|Bedroom outlet dead|b|Plano','1|8|3|Unit 7, Birchwood|Turnover, paint and clean|b|Allen','1|12|2|Unit 301, Elm Court|Move-out walk|b|Plano','2|9|2|Elm Court, building B|Roofer meets on site|b|Plano','2|12|1.5|Birchwood lot|Gate keypad vendor|b|Allen'],
 call:{name:'Unit 118, Tonya R.',num:'(469) 555-0121',when:'8:44 PM',short:'Ceiling stain is spreading',note:'Tenant in unit 118 at Elm Court. Stain on the bathroom ceiling is spreading, about the size of a plate, not dripping. Home after 4 PM. OK to enter.',auto:'Hi Tonya, this is Larkfield. We have your maintenance request for unit 118 and will text you a time in the morning.',reply:'Hi Tonya, Miles at Larkfield. Hector will check 118 and the unit above it at 4:15 today.'},
 text:{name:'Unit 204, Elm Court',in:'Hot water is back, thank you'},
 est:['Elm Court owner|Roof repair, building B · followed up Mon|b:Sent|$3,750.00','Birchwood owner|New gate keypad · sent Mon|b:Sent|$1,180.00'],
 won:['Birchwood owner|Unit 7 turnover|g:Approved|$1,420.00'],
 lines:['Flashing and decking|$2,150.00','Shingles, 3 squares|$980.00','Interior ceiling patch|$620.00','Total|$3,750.00|total'],
 inv:['Elm Court owner|November repairs|a:Due today|$864.00','Birchwood owner|Unit 7 paint|a:Reminder sent|$540.00','Elm Court owner|Lock change, 301|g:Paid by card|$165.00','Birchwood owner|Gutter cleaning|g:Paid by card|$380.00'],
 tomorrow:['|Unit 22, Birchwood|Smoke detector chirp||9:00 AM','|Unit 301, Elm Court|Turnover starts||10:00 AM'],
 record:['Tenant|Marcus D.','Lease ends|August 31','Entry|OK to enter, cat inside','Owner|Elm Court owner'],
 history:['#wrench-screwdriver|Dishwasher leak fixed|October','#chat-bubble-left|3 texts with tenant|This week'],
 rev:['Unit 7, Birchwood|5|Mon|Deposit came back fast and they answered every text.','Elm Court owner|5|Sat|I can see every repair and what it cost.'],
 auto:AU('a repair visit','tech','Review request|When the bill is paid|5 this week')});

mk('maintenance',{label:'Work orders',biz:'Tri-County Facility Services',who:'Lena Brooks',office:'Paul Ames',mark:'clipboard-document-check',word:'work order',jobs_label:'Work orders',icon:'clipboard-document-list',week:22,hours:'Mon to Fri, 6 AM to 6 PM',num:'(469) 555-0113',
 staff:['Ike Danvers|Field tech','Rosa Keane|Field tech','Dev Patel|Lead tech'],
 jobs:['0|7|2|Maple Dental|Exam room door closer|a|Allen','0|9.5|2|Second Street Books|Ballast and lamps|b|McKinney','0|12|2|Hillcrest Cafe|Walk-in door gasket|b|Plano','1|7.5|1.5|Oakmont HOA|Gate motor|v|Allen','1|10|2|Bright Start Daycare|Sink will not drain|b|Frisco','2|8|3|Lakeview Dental|Rooftop unit filters|b|Plano','2|12|2|Pecan Row Offices|Exit signs, 6|b|Plano'],
 call:{name:'Hillcrest Cafe',num:'(469) 555-0102',when:'6:12 AM',short:'Walk-in cooler door not sealing',note:'Manager says the walk-in door is not sealing and the cooler reads 44 degrees. Opens at 7. Wants someone before lunch.',auto:'Hi, this is Tri-County Facility Services. We have your request about the walk-in door and will text a time by 7.',reply:'Hi, Paul at Tri-County. Ike will be there at noon with the gasket.'},
 text:{name:'Maple Dental',in:'Door is fixed, thank you Ike'},
 est:['Pecan Row Offices|LED retrofit, 2 floors · followed up Mon|b:Sent|$8,240.00','Oakmont HOA|Gate operator · sent Mon|b:Sent|$3,460.00'],
 won:['Hillcrest Cafe|Door gasket and hinge|g:Approved|$386.00'],
 lines:['84 fixtures|$5,460.00','Lift rental|$640.00','Labor, 3 days|$2,140.00','Total|$8,240.00|total'],
 inv:['Bright Start Daycare|Playground latch|a:Reminder sent|$148.00','Lakeview Dental|Ceiling tiles|a:Due today|$312.00','Maple Dental|Faucet|g:Paid by card|$226.00','Pecan Row Offices|Lock change|g:Paid by text|$264.00','Hillcrest Cafe|Hood light|g:Paid by card|$119.00'],
 tomorrow:['|Pecan Row Offices|Carpet seam||8:00 AM','|Maple Dental|Paint touch-up||1:00 PM'],
 record:['Site contact|Front desk, Amy','Access|Side door before 7','Open work orders|1','Address|210 Commerce Dr, Allen'],
 history:['#clipboard-document-check|Work order closed|Last week','#photo|2 photos added|Today'],
 rev:['Maple Dental|5|Mon|We send a text, a person shows up, and the paperwork is done when they leave.','Pecan Row Offices|5|Fri|Every job comes with a photo. Our accountant is happy.'],
 auto:AU('a work order','tech','Review request|When the bill is paid|5 this week')});
})();
