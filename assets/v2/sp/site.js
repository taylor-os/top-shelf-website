/* Sample websites shown inside the web design pages: site.html#roofing and so on. Made-up businesses.
   Each part carries data-sec so the page around it can scroll to it. Links and buttons do nothing here. */
(()=>{
const L='/assets/img/library/home_services/',W='/websites/everline-home-services/assets/img/';
const D={
roofing:{n:'Highline Roofing',ph:'(469) 555-0141',nav:['Roof repair','Replacement','Storm damage','Our work'],
 h:'A roof you stop thinking about.',l:'Repairs, full replacements and storm checks for homes in Collin and Denton counties.',c:'Book a free roof check',img:L+'roofing/roofing-03-standing-seam-metal-roof.webp',
 strip:['Hail or wind damage?','We photograph every slope and text you the pictures the same day.','Get a storm check'],
 st:'What we do',s:[['Leak repair','Flashing, valleys, pipe boots and lifted shingles.','roofing/roofing-07-well-executed-chimney-step.webp'],['Full replacement','Shingle, metal and tile, with the old roof hauled away.','roofing/roofing-02-roof-mid-replacement-one.webp'],['Gutters','Seamless gutters sized for Texas downpours.','roofing/roofing-06-seamless-gutters-fascia-along.webp']],
 wt:'Roofs we’ve finished',w:['roofing/roofing-05-aerial-drone-view-looking.webp','roofing/roofing-09-clay-tile-roof-warm.webp','roofing/roofing-08-newly-installed-skylight-sitting.webp'],
 at:'Roofing in your town',a:['Frisco','McKinney','Allen','Prosper','Celina','Plano','Little Elm','Aubrey'],ft:'Tell us about your roof',f:['Name','Phone','What’s going on?']},
plumber:{n:'Copperline Plumbing',ph:'(469) 555-0127',nav:['Repairs','Water heaters','Drains','Prices'],
 h:'Water where you want it. Nowhere else.',l:'Leaks, clogs and water heaters in Plano, Allen, Frisco and McKinney.',c:'Book a plumber',img:W+'plumbing.jpg',
 strip:['The visit is $89','It comes off the bill when we do the work. You see the price before we start.','See all prices'],
 st:'Call us for',s:[['Leaks','Under sinks, behind walls and in the slab.','plumbing/plumbing-02-neatly-installed-copper-supply.webp'],['Water heaters','Tank and tankless, repaired or replaced.','plumbing/plumbing-03-tankless-water-heater-mounted.webp'],['Drains and sewer','Clogs, camera checks and line repairs.','plumbing/plumbing-08-excavation-suburban-front-lawn.webp']],
 wt:'Work from this month',w:['plumbing/plumbing-04-freshly-renovated-bathroom-chrome.webp','plumbing/plumbing-06-whole-home-water-filtration.webp','plumbing/plumbing-07-stainless-steel-kitchen-sink.webp'],
 at:'Where we work',a:['Plano','Allen','Frisco','McKinney','Prosper','Wylie'],ft:'Ask for a time',f:['Name','Phone','What’s leaking?']},
hvac:{n:'Northpoint Air',ph:'(469) 555-0118',nav:['Cooling','Heating','Tune-ups','Financing'],
 h:'Comfortable by dinner.',l:'AC and heating repair, tune-ups and new systems across North Texas.',c:'Book a visit',img:W+'hvac2.jpg',
 strip:['Fall tune-up, $129','We clean it, test it and tell you what’s wearing out. Text TUNE to book.','Book a tune-up'],
 st:'Keep it running',s:[['No cool, no heat','Same screen, any season: tell us the symptom and when you’re home.','hvac/hvac-01-outdoor-air-conditioning-condenser.webp'],['Tune-ups','Twice a year, before summer and before the first freeze.','hvac/hvac-06-pleated-air-filter-heavily.webp'],['New systems','Two or three options with the price on each.','hvac/hvac-05-ductless-mini-split-head.webp']],
 wt:'Recent installs',w:['hvac/hvac-07-rooftop-commercial-hvac-package.webp','hvac/hvac-02-high-efficiency-gas-furnace.webp','hvac/hvac-04-sleek-smart-thermostat-mounted.webp'],
 at:'Service area',a:['Plano','Frisco','Allen','McKinney','Prosper','Celina','The Colony'],ft:'What is it doing?',f:['Name','Phone','System and symptom']},
construction:{n:'Ridgeway Builders',ph:'(469) 555-0152',nav:['Projects','Services','Process','About'],
 h:'Built once. Built right.',l:'Kitchens, additions and whole-home remodels in Collin County.',c:'Start a project',img:W+'kitchen.jpg',
 strip:['Walkthrough, then a written bid','You get line items, a start date and one person to call.','See how we work'],
 st:'What we build',s:[['Kitchens and baths','Layout changes, cabinets, tile and lighting.','plumbing/plumbing-04-freshly-renovated-bathroom-chrome.webp'],['Additions','Framing to finish, permits included.','electrician/electrician-02-electrical-rough-wiring-neatly.webp'],['Outdoor living','Decks, covered patios and retaining walls.','landscaping/landscaping-06-newly-built-retaining-wall.webp']],
 wt:'Projects',w:[W+'exterior.jpg',W+'interior.jpg','landscaping/landscaping-02-newly-laid-flagstone-patio.webp'],
 at:'Where we build',a:['Allen','Plano','McKinney','Frisco','Fairview','Lucas'],ft:'Tell us about the project',f:['Name','Phone','Room, size and timing']},
plano:{n:'Juniper & Twine',ph:'(469) 555-0166',nav:['Today’s flowers','Weddings','Subscriptions','Visit'],
 h:'Flowers cut this morning.',l:'A neighborhood florist in Plano. Order by noon and we deliver today.',c:'Order flowers',img:'/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp',
 strip:['Delivery in Plano, $12','Order by noon, Monday to Saturday. Pickup is always free.','See today’s flowers'],
 st:'In the shop',s:[['Hand-tied bouquets','Three sizes, made with what came in today.','/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp|16% 66%/250%'],['Weddings','A free first visit, with samples on the table.','/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp|34% 42%/300%'],['Weekly flowers','A fresh vase at your desk or door every week.','/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp|100% 40%/270%']],
 wt:'From our bench',w:['/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp|72% 50%/220%','/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp|58% 88%/330%','/assets/img/library/food_retail/food_retail-07-florist-workbench-fresh-cut.webp|4% 38%/290%'],
 at:'We deliver to',a:['Downtown Plano','Willow Bend','Legacy','Murphy','Allen','Richardson'],ft:'Order or ask',f:['Name','Phone','Who are they for?']},
affordable:{n:'Sunday Crust',ph:'(469) 555-0104',nav:['Bread','Pastry','Cakes','Find us'],
 h:'Bread worth getting up for.',l:'Sourdough, croissants and cakes to order. Open at 6:30, until it’s gone.',c:'Order a cake',img:'/assets/img/library/food_retail/food_retail-04-bakery-display-case-filled.webp',
 strip:['Preorder for Saturday','Tell us by Thursday night and we’ll have it boxed with your name on it.','Preorder'],
 st:'On the shelf',s:[['Sourdough','Country, seeded and rye. Baked overnight.','/assets/img/library/food_retail/food_retail-04-bakery-display-case-filled.webp'],['Coffee','Espresso, drip and a very good latte.','/assets/img/library/food_retail/food_retail-02-latte-rosetta-art-ceramic.webp'],['Catering','Trays for offices and showers, two days’ notice.','/assets/img/library/food_retail/food_retail-10-elegant-catering-buffet-spread.webp']],
 wt:'Inside the shop',w:['/assets/img/library/food_retail/food_retail-01-cosy-cafe-interior-warm.webp','/assets/img/library/food_retail/food_retail-02-latte-rosetta-art-ceramic.webp','/assets/img/library/food_retail/food_retail-10-elegant-catering-buffet-spread.webp'],
 at:'Pickup and delivery',a:['Main Street shop','Saturday market','Office trays'],ft:'What are we baking?',f:['Name','Phone','Date and how many people']}};
const u=s=>s[0]==='/'?s:L+s,bg=s=>{const[p,z]=s.split('|');return`background-image:url(${u(p)})`+(z?`;background-position:${z.split('/')[0]};background-size:${z.split('/')[1]}`:'')};
function draw(){const k=location.hash.slice(1)in D?location.hash.slice(1):'plumber',d=D[k],b=`<a class="b">${d.c}</a>`,tel=`<a class="tel">${d.ph}</a>`;
document.body.className='x-'+k;document.body.innerHTML=
`<header><b class="lg">${d.n}</b><nav>${d.nav.map(x=>`<a>${x}</a>`).join('')}</nav>${tel}${b}<i class="mn"></i></header>
<section class="hero" data-sec="hero"><div class="pic" style="background-image:url(${d.img})"></div><div class="tx"><h1>${d.h}</h1><p>${d.l}</p><div class="cta">${b}<a class="b o">${d.ph}</a></div></div></section>
<section class="strip" data-sec="strip"><b>${d.strip[0]}</b><p>${d.strip[1]}</p><a>${d.strip[2]}</a></section>
<section class="svc" data-sec="services"><h2>${d.st}</h2><div class="g">${d.s.map(s=>`<article><i style="${bg(s[2])}"></i><h3>${s[0]}</h3><p>${s[1]}</p></article>`).join('')}</div></section>
<section class="wk" data-sec="work"><h2>${d.wt}</h2><div class="g">${d.w.map(s=>`<i style="${bg(s)}"></i>`).join('')}</div></section>
<section class="ar" data-sec="area"><h2>${d.at}</h2><p>${d.a.map(x=>`<a>${x}</a>`).join('')}</p></section>
<section class="fm" data-sec="form"><div><h2>${d.ft}</h2><p>Or call or text ${d.ph}.</p></div><div class="f">${d.f.map((x,i)=>`<span class="${i===2?'t':''}">${x}</span>`).join('')}${b}</div></section>
<footer><b>${d.n}</b><span>${d.ph}</span></footer>`}
draw();addEventListener('hashchange',draw);
})();
