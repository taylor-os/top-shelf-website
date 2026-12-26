/* More sample companies, same rules as trades.js */
(()=>{const mk=window.MK,AU=window.MKAU;
/* the reminder and on-my-way counts match the day on screen */
const add=(slug,o)=>{const n=c=>o.jobs.filter(j=>c.includes(j.split('|')[5])).length;
 mk(slug,{...o,auto:AU(...o.au,'Review request|When the bill is paid|4 this week').map(s=>s.replace('9 went out',n('avb')+' went out').replace('1 today',n('av')+' today').replace('2 sent Mon','1 sent Mon'))})};

add('garage',{label:'Garage doors',biz:'Oak & Iron Garage Doors',who:'Lyle Hatcher',office:'Connie Strickland',mark:'home',week:38,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0104',
 staff:['Dusty Malone|Lead tech','Mateo Arriaga|Repair tech','Grady Benning|Door installer'],
 jobs:['0|7.5|1.5|Angela Tran|Broken spring, door shut|a|Rowlett','0|9.5|1.5|Hugh Lindqvist|Opener hums, door stays put|b|Garland','0|11.5|1|Nadine Crowe|Yearly tune-up|b|Garland','0|13|1.5|Lakeside Storage|Two roll-ups, tune-up|b|Rowlett','1|8|1.5|Joyce Pettit|Door off track, left side|v|Wylie','1|10|1|Faisal Siddiqui|Frayed cable, right side|b|Sachse','1|11.5|1.5|Marlene Goff|New belt-drive opener|b|Wylie','1|13.5|1|Cody Ashcraft|Keypad and two remotes|b|Murphy','2|7|4|Stephen Weir|New 16x7 insulated door|a|Rockwall','2|12|3|Monica Stroh|New 9x7 door, one bay|b|Heath'],
 call:{name:'Raquel Ponce',num:'(972) 555-0147',when:'8:26 PM',short:'Loud bang, now the door will not open',note:'Heard a loud bang in the garage and now the door only lifts a few inches. Double door, two cars inside. House is in Heath. Wants a call before 8.',reply:'Hi Raquel, it’s Connie at Oak & Iron. That sounds like a broken spring. Dusty can be there at 3:15 today. Please don’t run the opener until then.'},
 text:{name:'Stephen Weir',in:'Can you haul off the old door too?'},
 est:['Gordon Faber|Two 9x7 doors, two options · followed up Mon|b:Sent|$3,240.00','Lakeside Storage|Springs on six roll-ups · sent Mon|b:Sent|$2,160.00','Adrienne Kubiak|Opener and keypad · sent Sun|b:Sent|$645.00'],
 won:['Stephen Weir|16x7 insulated door|g:Approved|$2,480.00','Monica Stroh|9x7 door|g:Approved|$1,390.00'],
 lines:['Two 9x7 doors, insulated|$2,340.00','Springs, tracks, rollers|$420.00','Labor and haul-off|$480.00','Option 1, raised panel|$3,240.00|total','Option 2, with windows|$3,780.00|total'],
 inv:['Phil Overstreet|Two torsion springs|a:Reminder sent|$465.00','Lakeside Storage|Roll-up door cable|a:Due today|$285.00','Bettina Rusk|Rollers and hinges|a:Reminder sent|$238.00','Warren Tully|Two torsion springs|g:Paid by card|$465.00','Ilene Marsden|Cable and drum reset|g:Paid by text|$245.00','Reggie Fontaine|16x7 door, windows|g:Paid by card|$2,690.00','Kathleen Ott|Tune-up|g:Paid by text|$119.00'],
 tomorrow:['|Dwayne Stubbs|Bottom seal, door sensors||8:00 AM','|Elise Novak|Single door, broken spring||9:30 AM'],
 record:['Door|16x7 steel, 2009','Opener|LiftMaster, belt drive','Springs|Pair, .250 x 2 x 32','Last visit|March, new rollers','Address|214 Fieldstone Dr, Wylie'],
 history:['#wrench-screwdriver|New rollers|Mateo, March','#banknotes|Paid $228.00 by text|March'],
 rev:['Warren Tully|5|Mon|Dusty showed me the snapped spring, gave me the price, and had my truck out before lunch.','Ilene Marsden|5|Sun|The cable had jumped the drum. Mateo reset it and checked the other side while he was there.'],
 au:['a visit','tech']});

add('cleaning',{label:'Cleaning',biz:'Bright Corner Cleaning',who:'Yvette Sandoval',office:'Pam Kirkland',mark:'sparkles',word:'clean',jobs_label:'Cleans',icon:'home-modern',week:44,hours:'Mon to Fri, 8 AM to 6 PM',num:'(214) 555-0108',
 staff:['Nela Fuentes|With Joyce Tobin','Odessa Grimes|With Karina Lutz','Minerva Shultz|With Andy Cobb'],
 jobs:['0|8|2.5|Harriet Boone|Every 2 weeks, 4 bed|a|Richardson','0|11|2|Tamsin Healy|Weekly, 3 bed|b|Richardson','0|13.5|2.5|Gerald Nance|First clean, deep|b|Addison','1|8.5|2|Colette Abernathy|Every 2 weeks, 3 bed|v|Dallas','1|11|2|Vikram Bhatt|Every 4 weeks, 3 bed|b|Dallas','1|13.5|3|Stonebridge Rentals|Move-out, empty 2 bed|b|Addison','2|13|3|Lorna Fitch|Move-out, oven and fridge|b|Carrollton','2|17.5|2|Halvorsen CPA|Office, after they close|b|Addison','2|20|1.5|Kidwell Ortho|Office, floors and trash|b|Carrollton'],
 call:{name:'Josie Whitlow',num:'(214) 555-0170',when:'6:52 PM',at:'8:14 AM',short:'Wants a clean every other week',note:'Three bedrooms and two baths in Richardson. Wants a clean every other week, and the first one before her parents visit on the 15th. Two friendly dogs. Text is fine.',reply:'Hi Josie, it’s Pam at Bright Corner. Nela and Joyce have Thursday at 1 open for a first clean. It takes them about 3 hours. Want it?'},
 text:{name:'Harriet Boone',in:'Please skip the guest room today'},
 est:['Tisdale Insurance|Office, 3 nights a week · followed up Mon|b:Sent|$1,358.54','Lindy Ferrell|Move-out, 3 bed · sent Mon|b:Sent|$454.65','Desmond Crewe|First clean, 4 bed · sent Sun|b:Sent|$373.46'],
 won:['Lorna Fitch|Move-out, oven and fridge|g:Approved|$411.35','Gerald Nance|First clean, deep|g:Approved|$368.05'],
 lines:['13 nights, 3,000 sq ft|$1,170.00','Restroom supplies|$85.00','Tax, 8.25%|$103.54','Total for the month|$1,358.54|total'],
 inv:['Kidwell Ortho|November cleaning|a:Reminder sent|$692.80','Stonebridge Rentals|Move-out, unit 6|a:Due today|$335.58','Rhoda Kemp|Every 2 weeks, 3 bed|a:Reminder sent|$178.61','Elliott Farris|Every 2 weeks, 3 bed|g:Paid by card|$178.61','Delphine Orr|Move-in, 2 bed|g:Paid by text|$313.93','Halvorsen CPA|November cleaning|g:Paid by card|$606.20','Tamsin Healy|Weekly, 3 bed|g:Paid by card|$156.96'],
 tomorrow:['|Ines Bertrand|Every 2 weeks, 3 bed||8:00 AM','|Dorian Tew|Move-in, empty house||12:30 PM'],
 record:['Door code|4471, front door','Alarm|0926, panel by the coat rack','Pets|Cat, keep the study shut','Skip|Office desk, upstairs bath','Address|618 Larkmoor Ln, Dallas'],
 history:['#check-circle|Checklist done, 14 of 14|Odessa, 2 weeks ago','#banknotes|Paid $178.61 by card|2 weeks ago'],
 rev:['Elliott Farris|5|Mon|It is Nela and Joyce every time, and they remember to leave the nursery door closed.','Halvorsen CPA|5|Sun|We come in to clean desks and empty bins. I have not had to chase anyone once.'],
 au:['a clean','team lead']});
/* two people per team, and the offices are cleaned after they close */
{const s=window.TRY.cleaning.s,d=s.Schedule.b[0].sched;d.from=8;d.to=22;s.Today.k[0]='Cleans today|9|3 teams of two';s.Team.sub=s.Team.sub.replace('5 people','8 people');
 s.Team.l[0].rows.splice(2,3,...['Nela Fuentes|Team lead, homes','Joyce Tobin|With Nela','Odessa Grimes|Team lead, homes','Karina Lutz|With Odessa','Minerva Shultz|Team lead, offices at night','Andy Cobb|With Minerva'].map(r=>`@|${r}|n:Own cleans`))}

add('painting',{label:'Painting',biz:'Foxglove Painting',who:'Maeve Tolliver',office:'Stuart Lamb',mark:'squares-2x2',icon:'clipboard-document-list',week:17,hours:'Mon to Fri, 7 AM to 5 PM',num:'(817) 555-0196',
 staff:['Ramon Escobedo|Interior lead','Tilda Brock|Cabinets and trim','Jarrod Finch|Exterior lead'],
 jobs:['0|7.5|4|Beatrice Renshaw|Living room, second coat|a|Grapevine','0|12.5|2.5|Arjun Mehta|Nursery, two coats|b|Coppell','1|8|4.5|Claudia Voigt|Cabinets, day 3 of 5|v|Southlake','1|13|2|Neal Underwood|Stair rail and trim|b|Southlake','2|7|5|Patty Ridgway|Exterior trim, day 2 of 3|a|Keller','2|13|1.5|Blair Cutshaw|Brick test patch, 3 colors|b|Colleyville'],
 call:{name:'Sabrina Loomis',num:'(817) 555-0195',when:'5:48 PM',short:'Oak cabinets, wants them white',note:'Oak kitchen cabinets in Colleyville, 28 doors and 9 drawers. Wants them painted white. Asked how long the kitchen would be out of use. Mornings are best.',reply:'Hi Sabrina, Stuart at Foxglove. Maeve can come count doors and bring white samples Thursday at 9. Does that work?'},
 text:{name:'Arjun Mehta',in:'Is eggshell right for a nursery?'},
 est:['Geoffrey Lund|Exterior, two options · followed up Mon|b:Sent|$8,450.00','Winifred Oakley|Three bedrooms · sent Mon|b:Sent|$2,340.00','Carver St Bakery|Dining room · sent Sun|b:Sent|$1,980.00'],
 won:['Claudia Voigt|Cabinets, 31 doors|g:Approved|$5,400.00','Patty Ridgway|Exterior trim|g:Approved|$3,150.00'],
 lines:['Wash, scrape and caulk|$1,650.00','Siding, two coats|$4,900.00','Trim, doors, shutters|$1,900.00','Option 1, same color|$8,450.00|total','Option 2, new color|$9,700.00|total','Deposit, option 1|$2,535.00'],
 inv:['Lionel Frazee|Entry and hallway|a:Reminder sent|$1,180.00','Judith Amsler|Two bedrooms, balance|a:Due today|$1,092.00','Carver St Bakery|Restroom walls|a:Reminder sent|$640.00','Emmett Sayles|Dining room, two coats|g:Paid by card|$890.00','Corinne Blount|Cabinets, balance|g:Paid by text|$3,360.00','Rosalind Peake|Front door, shutters|g:Paid by card|$725.00','Milton Crane|Ceiling stain, one room|g:Paid by text|$340.00'],
 tomorrow:['|Patty Ridgway|Exterior trim, day 3 of 3||7:00 AM','|Claudia Voigt|Cabinets, day 4 of 5||8:00 AM'],
 record:['Cabinets|Alabaster, satin','Island|Naval, satin','Walls|Not in this job','Deposit|$1,620.00, paid','Address|77 Wren Hollow, Southlake'],
 history:['#photo|11 photos, doors numbered|Tilda, Friday','#document-check|Estimate approved, signed|2 weeks ago'],
 rev:['Emmett Sayles|5|Mon|Ramon put three samples on the wall and told us to look at them at night before we picked.','Corinne Blount|5|Sun|Every door went back on the right cabinet. You would never guess they were oak.'],
 au:['a job','painter']});

add('pest',{label:'Pest control',biz:'Sentry Oak Pest Control',who:'Clint Farraday',office:'Noreen Vickery',mark:'shield-check',word:'visit',jobs_label:'Visits',icon:'map-pin',week:58,hours:'Mon to Fri, 7 AM to 5 PM',num:'(214) 555-0129',
 staff:['Dell Hutchins|Service tech','Anjali Rao|Service tech','Wyatt Loe|Termites, rodents'],
 jobs:['0|7.5|1|Loretta Chism|Quarterly service|a|Duncanville','0|9|1|Barry Okonkwo|Ants along the kitchen sink|b|Duncanville','0|10.5|1|Estella Rangel|Quarterly service|b|DeSoto','0|12.5|1|Magnolia Court Apts|Roaches, units 4 and 6|b|DeSoto','0|14|1|Vernon Tibbs|Quarterly service|b|Cedar Hill','1|8|1|Kirsten Dahl|Roaches, follow-up visit|v|Cedar Hill','1|9.5|1|Morris Feeney|Quarterly service|b|Cedar Hill','1|11|1|Tanya Goforth|Quarterly service|b|Mansfield','1|13|1.5|Smokewood BBQ|Monthly kitchen service|b|Mansfield','2|7.5|2|Roland Baptiste|Mice in attic, set traps|a|Grand Prairie','2|10|1.5|Cynthia Boudreaux|Termite inspection|b|Grand Prairie','2|12.5|2|Leroy Stamps|Seal gaps, check traps|b|Duncanville'],
 call:{name:'Thelma Sharpe',num:'(214) 555-0149',when:'7:19 PM',short:'Scratching in the attic at night',note:'Hears scratching over the bedroom most nights, for about a week. One-story house in DeSoto. Has a cat. Wants someone to look this week, any day after 2.',reply:'Hi Thelma, Noreen at Sentry Oak. Wyatt can check the attic tomorrow at 2:30. He’ll need about an hour and someone home. Does that work?'},
 text:{name:'Estella Rangel',in:'Back gate is open, dog is inside'},
 est:['Alton Graves|Termite treatment, two options · followed up Mon|b:Sent|$1,623.75','Magnolia Court Apts|Roach service, 12 units · sent Mon|b:Sent|$974.25','Ophelia Banning|Seal attic gaps · sent Sun|b:Sent|$568.31'],
 won:['Leroy Stamps|Rodent sealing and traps|g:Approved|$519.60','Barry Okonkwo|Ants, first visit|g:Approved|$162.38'],
 lines:['Trench and treat, 180 ft|$1,260.00','Drill garage slab|$240.00','Tax, 8.25%|$123.75','Option 1, liquid|$1,623.75|total','Option 2, bait stations|$1,407.25|total'],
 inv:['Clyde Harbin|Quarterly service|a:Reminder sent|$119.08','Magnolia Court Apts|Roaches, unit 2|a:Due today|$151.55','Fern Delacroix|Fire ants, front yard|a:Reminder sent|$135.31','Ned Cavanaugh|Quarterly service|g:Paid by card|$119.08','Judy Penn|Roaches, kitchen|g:Paid by text|$178.61','Harlan Brewer|Mice, traps, two checks|g:Paid by card|$346.40','Smokewood BBQ|November service|g:Paid by card|$102.84'],
 tomorrow:['|Isaac Womack|Quarterly service||8:00 AM','|Bettye Lyons|Spiders in the garage||10:30 AM'],
 record:['Gate|Left side, code 3307','Pets|Two dogs, in the den','Last visit|2 weeks ago, gel bait','Look at|Under the dishwasher','Address|45 Cobble Ct, Cedar Hill'],
 history:['#wrench-screwdriver|Roaches, first visit|Anjali, 2 weeks ago','#photo|2 photos, behind the stove|2 weeks ago'],
 rev:['Ned Cavanaugh|5|Mon|Dell remembers the gate, the dog, and where the ants got in last spring.','Harlan Brewer|5|Sun|Wyatt showed me a photo of the gap by the AC line, sealed it, then came back twice to check the traps.'],
 au:['a visit','tech']});

add('tree',{label:'Tree service',biz:'Longbranch Tree Care',who:'Russ Kimball',office:'Deb Lanier',mark:'scissors',icon:'clipboard-document-list',week:23,hours:'Mon to Sat, 7 AM to 5 PM',num:'(940) 555-0105',
 staff:['Cash Tilley|Climber, crew lead','Lorenzo Vidal|Bucket truck lead','Skip Dorsey|Stump grinder'],
 jobs:['0|7.5|4|Eugene Radley|Remove dead post oak, 40 ft|a|Argyle','0|12.5|2.5|Paloma Stiles|Trim two live oaks off roof|b|Argyle','1|8|2|Wendy Haskell|Storm limb on the fence|v|Flower Mound','1|10.5|3|Timber Hollow HOA|Trim 6 trees by the pool|b|Flower Mound','1|14|1|Arlene Moody|Take down a dead pear|b|Highland Village','2|8.5|1.5|Curt Beasley|Grind 3 stumps, 20 in|b|Corinth','2|10.5|1|Jean Shoemake|Grind 1 stump by the gate|b|Corinth','2|13|1.5|Eugene Radley|Grind the post oak stump|b|Argyle'],
 call:{name:'Quentin Ashe',num:'(940) 555-0197',when:'6:20 PM',short:'Big limb hanging over the roof',note:'Red oak limb hanging over the back of the house in Corinth. Not touching the roof yet. One story, wide side gate. Mornings are best, before 10.',reply:'Hi Quentin, Deb at Longbranch. Russ can come look at that limb and price it at 9 this morning. Will you be home?'},
 text:{name:'Paloma Stiles',in:'Can you leave the chips for my beds?'},
 est:['Bernard Choate|Two pecans and stumps · followed up Mon|b:Sent|$3,572.25','Timber Hollow HOA|Entry oaks, 9 trees · sent Mon|b:Sent|$2,652.13','Maxine Truitt|Trim one red oak · sent Sun|b:Sent|$519.60'],
 won:['Eugene Radley|Post oak and stump|g:Approved|$1,786.13','Wendy Haskell|Storm limb, fence line|g:Approved|$454.65'],
 lines:['Remove two pecans, 50 ft|$2,600.00','Stumps, 28 in and 32 in|$360.00','Haul off wood and chips|$340.00','Tax, 8.25%|$272.25','Total|$3,572.25|total'],
 inv:['Dewey Spradlin|Three crape myrtles|a:Reminder sent|$308.51','Timber Hollow HOA|Pond side cleanup|a:Due today|$822.70','Alice Nettles|One stump, 24 in|a:Reminder sent|$162.38','Irving Teague|Hackberry, 35 ft|g:Paid by card|$1,190.75','Rochelle Kent|Limbs off the gutters|g:Paid by text|$422.18','Floyd Easley|Two stumps, side yard|g:Paid by text|$238.15','Blanche Corley|Thin one cedar elm|g:Paid by card|$378.88'],
 tomorrow:['|Homer Lockett|Remove a leaning ash||7:30 AM','|Blue Heron Stables|Fence row, day 1 of 2||8:00 AM'],
 record:['Crew|3 people, bucket truck','Chipper|On the street, not the drive','Gate|Right side, 48 in wide','Wires|Power line behind fence','Address|30 Dove Run, Flower Mound'],
 history:['#photo|3 photos of the limb|Monday','#document-check|Estimate approved by text|Monday'],
 rev:['Irving Teague|5|Mon|Cash lowered every piece on a rope. No dents in the yard, and the chips were gone by 2.','Rochelle Kent|5|Sun|Lorenzo told me the second tree did not need cutting. I only paid for the one.'],
 au:['a job','crew lead']});

add('wash',{label:'Exterior cleaning',biz:'Clear Creek Exterior',who:'Bridget Naylor',office:'Cal Tripp',mark:'home-modern',icon:'clipboard-document-list',week:41,hours:'Mon to Fri, 7 AM to 5 PM',num:'(817) 555-0107',
 staff:['Ezra Boswell|House washing','Shea Donnelly|Concrete, decks','Nico Paredes|Window cleaning'],
 jobs:['0|7.5|2.5|Roberta Quill|House wash, 2,600 sq ft|a|Arlington','0|11|2|Silas Keeton|House wash, north side green|b|Arlington','1|8|2|Gail Pomeroy|Driveway, 900 sq ft|v|Bedford','1|10.5|2.5|Dominic Rhyne|Deck wash, 340 sq ft|b|Bedford','1|13.5|1.5|Tidewater Coffee|Patio and walk, 600 sq ft|b|Hurst','2|7|1|Copper Kettle Cafe|Storefront glass, 14 panes|a|Arlington','2|8.5|1|Bluebell Boutique|Storefront glass, 10 panes|b|Arlington','2|10|1|Ledbetter Realty|Storefront glass, 18 panes|b|Arlington','2|12|2.5|Phyllis Garrow|Windows in and out, 26 panes|b|Mansfield'],
 call:{name:'Marjorie Beal',num:'(817) 555-0154',when:'5:36 PM',short:'Driveway and front windows',note:'Driveway with a rust stain, plus the front windows, 12 panes, two of them upstairs. House is in Hurst. Has family coming on the 19th and wants it done before then.',reply:'Hi Marjorie, Cal at Clear Creek. Friday at 9, Shea can do the driveway while Nico does the windows. Would that suit you?'},
 text:{name:'Phyllis Garrow',in:'Screens are off, by the back door'},
 est:['Hollowbrook HOA|Walks, clubhouse, glass · followed up Mon|b:Sent|$1,632.41','Rex Halloway|Driveway and pool deck · sent Mon|b:Sent|$368.05','Juno Nail Bar|Storefront glass, 12 panes · sent Sun|b:Sent|$51.96'],
 won:['Dominic Rhyne|Deck wash, 340 sq ft|g:Approved|$220.83','Roberta Quill|House wash, 2,600 sq ft|g:Approved|$422.18'],
 lines:['Walks, 6,400 sq ft|$896.00','Clubhouse, 2,800 sq ft|$420.00','Windows, 32 panes|$192.00','Tax, 8.25%|$124.41','Total|$1,632.41|total'],
 inv:['Copper Kettle Cafe|Glass, 2 visits|a:Reminder sent|$121.24','Everett Lyle|Driveway, 1,100 sq ft|a:Due today|$238.15','Nan Colquitt|Fence wash, 120 ft|a:Reminder sent|$259.80','Terence Moyer|House, 2,200 sq ft|g:Paid by card|$357.23','Luanne Birch|Patio, 480 sq ft|g:Paid by text|$129.90','Oren Castle|Windows, 22 panes|g:Paid by text|$190.52','Bluebell Boutique|Glass, 2 visits|g:Paid by card|$86.60'],
 tomorrow:['|Wilma Gentry|House wash, one story||8:30 AM','|Stella Rourke|Outside glass, 18 panes||10:00 AM'],
 record:['Driveway|900 sq ft, oil by garage','Water|Spigot on the right side','Plants|Rinse the roses first','Last visit|A year ago, same job','Address|12 Millrace Ln, Bedford'],
 history:['#photo|Before and after, 4 photos|Shea, last December','#banknotes|Paid $194.85 by card|Last December'],
 rev:['Terence Moyer|5|Mon|Ezra covered the outlets and wet my wife’s roses down first. The brick looks new.','Oren Castle|5|Sun|Nico counted the panes, gave me one number, and that was the number on the bill.'],
 au:['a job','tech']});

add('junk',{label:'Junk removal',biz:'Haul & Holler',who:'Otis Pickard',office:'Marcy Dunlap',mark:'truck',word:'pickup',jobs_label:'Pickups',icon:'truck',week:36,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0115',
 staff:['Boone Tackett|Truck 1','Esme Carrillo|Truck 2','Rudy Hargis|Truck 3'],
 jobs:['0|8|2|Ada Merriweather|Garage cleanout, full load|a|Irving','0|11|1|Hal Ostrander|Sofa, mattress, quarter load|b|Irving','0|13.5|1.5|Maple Row Rentals|Unit cleanout, half load|b|Irving','1|8.5|1|Gretchen Volk|Fridge, washer, quarter load|v|Carrollton','1|10|1.5|Keene Remodeling|Drywall, trim, half load|b|Farmers Branch','1|12.5|2|Sylvia Monk|Shed, fence wood, half load|b|Carrollton','2|8|4|Nettie Alford|Estate, day 1 of 2|a|Coppell','2|13|1.5|Kip Sandberg|Hot tub, cut and haul|b|Coppell'],
 call:{name:'Renaldo Fitts',num:'(972) 555-0128',when:'7:04 AM',at:'7:41 AM',short:'Wants a couch gone by 1 today',note:'Sectional couch and a broken treadmill in a first-floor apartment in Irving. The new couch comes at 1 today. Can text photos.',reply:'Hi Renaldo, Marcy at Haul & Holler. Boone can be there at 12:15 today. That’s a quarter load, $149 plus tax. Want us to come?'},
 text:{name:'Nettie Alford',in:'Please leave the piano. The rest goes.'},
 est:['Barton Mill Storage|Six units, three loads · followed up Mon|b:Sent|$1,642.15','Keene Remodeling|Kitchen tear-out, full load · sent Mon|b:Sent|$518.52','Viola Sprague|Attic, half load · sent Sun|b:Sent|$312.84'],
 won:['Nettie Alford|Estate, two full loads|g:Approved|$1,037.04','Sylvia Monk|Shed and fence, half load|g:Approved|$312.84'],
 lines:['Full loads, 3 at $479|$1,437.00','Old tires, 8 at $10|$80.00','Tax, 8.25%|$125.15','Total|$1,642.15|total'],
 inv:['Keene Remodeling|Drywall, half load|a:Reminder sent|$312.84','Maple Row Rentals|Unit 12, full load|a:Due today|$518.52','Hubert Lyman|Swing set, quarter|a:Reminder sent|$161.29','Cordelia Nye|Garage, full load|g:Paid by card|$518.52','Ambrose Kline|Treadmill, quarter|g:Paid by text|$161.29','Ruthie Vann|Estate, two full loads|g:Paid by card|$1,037.04','Preston Yoder|Couch, same day|g:Paid by text|$161.29'],
 tomorrow:['|Nettie Alford|Estate, day 2 of 2||8:00 AM','|Elwood Shipp|Brush pile, half load||1:00 PM'],
 record:['Items|Fridge, washer, 2 chairs','Where|Garage, no stairs','Load|Quarter, $149 plus tax','Parking|Alley side, truck fits','Address|9 Pebble Way, Carrollton'],
 history:['#photo|3 photos she texted|Monday','#chat-bubble-left|Price sent, she said yes|Monday'],
 rev:['Cordelia Nye|5|Mon|I texted a photo of the garage and got a price by the load. Boone swept the floor after.','Ruthie Vann|5|Sun|They cleared out my aunt’s house with care and set aside a box of photos they found.'],
 au:['a pickup','crew lead']});
})();
