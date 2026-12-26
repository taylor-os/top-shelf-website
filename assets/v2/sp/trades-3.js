/* More sample companies, same rules as trades.js */
(()=>{const mk=window.MK,AU=window.MKAU,T=window.TRY,RR='Review request|When the bill is paid|5 this week';

mk('moving',{label:'Moving',biz:'Two Ladders Moving',who:'Lonnie Baptiste',office:'Faye Dillard',mark:'archive-box',word:'move',jobs_label:'Moves',icon:'truck',week:23,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0110',
 staff:['Emmett Rusk|Crew lead','Jamal Whitby|Crew lead','Stella Quan|Packing lead'],
 jobs:['0|7|4|Kendra Lyle|2-bed apartment, 3 movers|a|Richardson','0|12|3|Samir Haddad|1-bed, 2 movers, elevator|b|Addison','1|7.5|5|The Fontaine Family|3-bed house, 4 movers|v|Flower Mound','1|13.5|1.5|Nadia Perez|Piano, down one flight|b|Coppell','2|8|3|Gwen Sato|Packing, kitchen and office|b|Carrollton','2|12|2|Wendell Krause|Boxes into a storage unit|b|Lewisville'],
 call:{name:'Marguerite Odom',num:'(972) 555-0198',when:'7:48 PM',short:'Moving in two weeks, wants a price',note:'Moving from a second-floor apartment in Irving to a house in Grapevine, Saturday after next. Two bedrooms, no elevator. Free after 9 AM.',reply:'Hi Marguerite, it’s Faye at Two Ladders. That Saturday is open. 3 movers are $175 an hour. Can Lonnie call you at 10?'},
 text:{name:'Gwen Sato',in:'Bring 10 more dish boxes?'},
 est:['Harold Nyberg|Plano to Tulsa, 6,200 lb · followed up Mon|b:Sent|$4,216.00','Colette Barrow|3-bed house, 4 movers · sent Mon|b:Sent|$1,420.00','Lakeline Dental|Office move, 3 movers · sent Sun|b:Sent|$1,150.00'],
 won:['The Fontaine Family|3-bed house, 4 movers|g:Approved|$1,200.00','Gwen Sato|Packing day, 2 packers|g:Approved|$480.00'],
 lines:['6,200 lb at $0.48|$2,976.00','Packing, kitchen|$540.00','Fuel|$310.00','Upright piano|$240.00','Boxes and paper|$150.00','Total|$4,216.00|total'],
 inv:['Bettina Cruz|2-bed, 3 movers, 5 hr|a:Reminder sent|$975.00','Samir Haddad|1-bed move, deposit|a:Due today|$100.00','Wendell Krause|Boxes and tape|a:Reminder sent|$86.50','Isaac Thorne|1-bed, 2 movers, 4 hr|g:Paid by card|$640.00','Priscilla Nunn|Studio, 2 movers, 3 hr|g:Paid by text|$505.00','Adele Marchetti|Piano and china cabinet|g:Paid by card|$420.00'],
 tomorrow:['|Gwen Sato|2-bed condo, 3 movers||8:00 AM','|Rosalie Stern|Storage unit to condo||9:30 AM'],
 record:['Stairs|14 steps, one turn','Elevator|None at either house','Big items|Treadmill, chest freezer','Address|2215 Tamarack Ln'],
 history:['#document-check|Estimate approved by text|Last week','#banknotes|Paid $200.00 deposit by card|Last week'],
 rev:['Adele Marchetti|5|Mon|Three movers, one staircase and a piano older than I am. Not a scratch on it.','Isaac Thorne|5|Sat|They said four hours and it was four hours. The clock started when they got to my door.'],
 auto:AU('a move','crew lead',RR)});

mk('appliance',{label:'Appliance repair',biz:'Redbird Appliance Repair',who:'Vernon Pickett',office:'Lucia Ramos',mark:'wrench-screwdriver',icon:'clipboard-document-list',week:38,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0111',
 staff:['Desmond Ivey|Refrigeration','Cassie Holt|Laundry','Walt Jimenez|Kitchen'],
 jobs:['0|7.5|1.5|Marjorie Keene|Fridge warm, freezer fine|a|Garland','0|9.5|1.5|Tomas Weller|Ice maker stopped|b|Rowlett','0|12|2|Little Acorn Preschool|Freezer fan motor|b|Mesquite','1|8|1.5|Yvonne Pate|Washer will not drain|v|Garland','1|10|1.5|Eddie Falk|Dryer runs, no heat|b|Sachse','1|12.5|1.5|Noor Rahimi|Washer bearing, part is in|b|Wylie','2|8.5|1.5|Lorna Tubbs|Oven runs 40° cool|b|Rowlett','2|10.5|1.5|Cliff Mabry|Dishwasher leaves water|b|Rockwall'],
 call:{name:'Gordon Pell',num:'(972) 555-0121',when:'8:26 PM',short:'Dishwasher leaks at the door',note:'Bosch dishwasher leaks at the bottom of the door, about 5 years old. He turned the water off under the sink. House in Garland. Mornings are best.',reply:'Hi Gordon, it’s Lucia at Redbird. Walt can be there tomorrow at 9. Can you text a photo of the tag inside the door?'},
 text:{name:'Noor Rahimi',in:'Are we still on for 12:30?'},
 est:['Sylvia Dunmore|Sub-Zero compressor · followed up Mon|b:Sent|$1,748.24','Harvest Table Cafe|Range, two igniters · sent Mon|b:Sent|$412.00','Ada Reston|Wall oven control board · sent Sun|b:Sent|$538.00'],
 won:['Noor Rahimi|Washer bearing and seal|g:Approved|$465.00','Little Acorn Preschool|Freezer fan motor|g:Approved|$328.00'],
 lines:['Compressor|$890.00','Drier and refrigerant|$185.00','Labor, 4 hr|$540.00','Tax|$133.24','Total|$1,748.24|total'],
 inv:['Phyllis Grady|Dryer heating element|a:Reminder sent|$264.00','Harvest Table Cafe|Dishwasher pump|a:Due today|$396.00','Ron Stickney|Oven thermostat|a:Reminder sent|$231.50','Dennis Kolb|Ice maker replaced|g:Paid by card|$342.00','Opal Whitmire|Fridge door gasket|g:Paid by text|$218.00','Jerome Lasker|Washer lid switch|g:Paid by text|$174.25'],
 tomorrow:['|Estelle Crane|Fridge makes a knock||10:30 AM','|Buck Renfro|Dryer belt||1:00 PM'],
 record:['Washer|LG front load','Model|WM3900HWA','Serial|908KWXT2114','Part on order|Dryer belt, due Friday','Address|1307 Peachtree Ct, Garland'],
 history:['#wrench-screwdriver|Dryer squeal, belt ordered|Cassie, Friday','#banknotes|Paid $95.00 service call by card|Friday'],
 rev:['Opal Whitmire|5|Mon|Desmond put in a $30 gasket. The last company wanted to sell me a compressor.','Jerome Lasker|5|Sat|Cassie had the switch on her truck. The washer was running again in half an hour.'],
 auto:AU('a repair','tech',RR)});

mk('flooring',{label:'Flooring',biz:'Plankwell Floors',who:'Bridget Sloane',office:'Arturo Pena',mark:'squares-2x2',icon:'clipboard-document-list',week:16,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0112',
 staff:['Mitch Garrity|Measures and sales','Ramon Solis|Install lead','Keith Vandiver|Refinishing, stairs'],
 jobs:['0|8|1|Lydia Brandt|Measure, three rooms|v|Southlake','0|10|1|Sean Dolan|Measure, stairs and hall|b|Keller','0|13|1.5|Cora Yates|Pick bath tile|b|Grapevine','1|7.5|6|Paxton Family|LVP, 940 sq ft, day 1 of 2|a|Colleyville','2|7.5|4|Irene Castellano|Oak refinish, second coat|a|Grapevine','2|12.5|2|Miles Prentiss|Stair nosing, 13 steps|b|Euless'],
 call:{name:'Winston Adair',num:'(972) 555-0122',when:'6:52 PM',short:'Wants LVP in three bedrooms',note:'Wants to pull up carpet in three bedrooms in Keller and put in LVP, about 500 square feet. Has a big dog and asked about scratches. Home after 4.',reply:'Hi Winston, it’s Arturo at Plankwell. Mitch can measure Thursday at 4:30 and bring samples. Want that time?'},
 text:{name:'Paxton Family',in:'Do the pantry last?'},
 est:['Geraldine Moss|Refinish red oak, 780 sq ft · followed up Mon|b:Sent|$4,290.00','Cora Yates|Bath tile, 64 sq ft, two options · sent Mon|b:Sent|$1,730.00','Juniper Yoga Studio|LVP, 1,200 sq ft · sent Sun|b:Sent|$6,960.00'],
 won:['Paxton Family|LVP, 940 sq ft|g:Approved|$5,640.00','Miles Prentiss|Stair nosing, 13 steps|g:Approved|$715.00'],
 lines:['Sand and stain, 780 sq ft|$3,120.00','Three coats, satin|$780.00','Shoe molding, 130 ft|$390.00','Total|$4,290.00|total','Deposit to start|$1,430.00'],
 inv:['Nolan Estrada|Kitchen tile, balance|a:Due today|$2,350.00','Dorsey Residence|Hall LVP, 210 sq ft|a:Reminder sent|$1,260.00','Miles Prentiss|Stair nosing, deposit|a:Reminder sent|$215.00','Vera Lindholm|Bedroom LVP, balance|g:Paid by text|$1,460.00','Theresa Blount|Entry tile|g:Paid by card|$1,940.00','Hank Tillery|Plank repair, kitchen|g:Paid by text|$285.00'],
 tomorrow:['|Paxton Family|LVP, day 2 of 2||7:30 AM','|Irene Castellano|Oak refinish, final coat||8:00 AM'],
 record:['Rooms|Living, hall, office','Square feet|About 600','Wants|LVP, light oak look','Address|730 Wren Hollow, Southlake'],
 history:['#phone|Call answered by AI|Friday','#chat-bubble-left|Measure time set by text|Mon'],
 rev:['Vera Lindholm|5|Mon|Mitch measured every closet, and the price never moved after that.','Hank Tillery|5|Sat|They matched one cracked plank to a ten-year-old floor. I can’t find it now.'],
 auto:AU('a measure','installer',RR)});

mk('restoration',{label:'Restoration',biz:'Harbor Dry Restoration',who:'Colin Ashworth',office:'Nadine Frey',mark:'shield-check',icon:'clipboard-document-check',week:29,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0113',
 staff:['Reggie Salcedo|Drying','Paige Linden|Moisture and mold','Amos Decker|Rebuild estimates'],
 jobs:['0|7.5|1.5|Harriet Boyle|Drying check, day 3|a|Carrollton','0|9.5|1.5|Unit 6, Briar Condos|Drying check, day 2|b|Farmers Branch','0|12|1.5|Stuart Nakamura|Dry now, pick up fans|b|Coppell','1|8|1.5|Felicia Dorn|Mold test, hall closet|v|Irving','1|10.5|1.5|Kirby Lane Dental|Readings after roof leak|b|Dallas','1|13|1|Lester Quigley|Go over test results|b|Irving','2|9|2|Judith Amaro|Kitchen rebuild estimate|b|Carrollton','2|12|1.5|Duane Pickering|Drywall and trim estimate|b|Addison'],
 call:{name:'Rosemary Tull',num:'(972) 555-0123',when:'8:05 PM',short:'Dishwasher leaked, floor is soft',note:'Dishwasher leaked over the weekend and the water is off now. Kitchen floor is soft near the pantry. House in Carrollton. She has opened a claim. Home after 2.',reply:'Hi Rosemary, it’s Nadine at Harbor Dry. Reggie can take readings at 2:30 today. Please have your claim number handy.'},
 text:{name:'Harriet Boyle',in:'Can the fans go off?'},
 est:['Gil Montero|Rebuild two rooms after a leak · followed up Mon|b:Sent|$9,860.00','Unit 6, Briar Condos|Closet rebuild · sent Mon|b:Sent|$2,140.00','Kirby Lane Dental|Ceiling and insulation · sent Sun|b:Sent|$4,975.00'],
 won:['Harriet Boyle|Dry out, 5 days|g:Approved|$3,950.00','Stuart Nakamura|Dry out, 4 days|g:Approved|$3,480.00'],
 lines:['Drywall and texture|$3,240.00','Baseboard and doors|$2,180.00','Floor, 310 sq ft|$2,790.00','Paint, two rooms|$1,650.00','Total|$9,860.00|total'],
 inv:['Duane Pickering|Dry out, deductible|a:Due today|$1,000.00','Lester Quigley|Mold test, two rooms|a:Reminder sent|$425.00','Olive Branch Church|Carpet dry out|a:Reminder sent|$2,260.00','Marion Teasdale|Dry out, 3 days|g:Paid by card|$2,870.00','Curt Baumann|Mold test, attic|g:Paid by text|$375.00','Nell Overby|Drywall patch, laundry|g:Paid by text|$690.00'],
 tomorrow:['|Harriet Boyle|Drying check, day 4||7:30 AM','|Unit 6, Briar Condos|Drying check, day 3||9:30 AM'],
 record:['Adjuster|R. Lowell','Claim number|TX-4471-208','Note, Mon|Hall 19%, closet 24%','Address|56 Harbor Oaks, Irving'],
 history:['#document-text|Moisture readings added as a note|Paige, Mon','#photo|9 photos, hall and closet|Paige, Mon'],
 rev:['Marion Teasdale|5|Mon|Reggie wrote the numbers down every day, so I could see it drying.','Nell Overby|5|Sat|My adjuster asked for photos and Harbor Dry had all of them, from the first day on.'],
 auto:AU('a visit','tech',RR)});

mk('events',{label:'Events and catering',biz:'Saffron & Slate Events',who:'Amara Linwood',office:'Joel Reddick',mark:'sparkles',word:'booking',jobs_label:'Bookings',icon:'clipboard-document-check',week:19,hours:'Office, Mon to Sat, 9 AM to 6 PM',num:'(972) 555-0114',
 staff:['Celeste Varga|Tours, weddings','Dominic Farrow|Chef, tastings','Pilar Osei|Event day lead'],
 jobs:['0|9.5|1.5|Naomi Fairchild|Wedding, seating plan|b|University Park','0|11.5|1|Blake Sutter|Tour, holding June 5|b|Richardson','0|14|1|Tessa Ingram|Wedding tour, 140 guests|b|Dallas','1|9|2.5|Pine Street Realty|Boxed lunches, 35|a|Addison','1|13|1.5|Corinne Abbott|Tasting, spring menu|b|Plano','1|15|1.5|Malik Easton|Tasting, four courses|b|Dallas','2|9|5|Bluestem Credit Union|Company lunch for 60|a|Dallas','2|15|1|Lark Photo Co.|Photographer visit, garden|b|Fort Worth'],
 call:{name:'Jocelyn Weir',num:'(972) 555-0124',when:'9:12 PM',short:'Wedding for 120 in October',note:'Wedding, about 120 guests, hoping for Saturday, October 9. Wants the room and the food from one place. Would like a tour on a weekday, after work.',reply:'Hi Jocelyn, it’s Joel at Saffron & Slate. October 9 is open, and I’m holding it for you this week. Can you tour Thursday at 5?'},
 text:{name:'Corinne Abbott',in:'Can my mom come too?'},
 est:['Everett Langley|Wedding, 130 guests, April 17 · followed up Mon|b:Sent|$19,470.00','Quarry Road Design|Spring lunch for 45 · sent Mon|b:Sent|$1,890.00','Adeline Royce|Baby shower, 30 guests · sent Sun|b:Sent|$1,680.00'],
 won:['Naomi Fairchild|Wedding, 112 guests|g:Approved|$17,250.00','Bluestem Credit Union|Company lunch for 60|g:Approved|$2,520.00'],
 lines:['Room, Saturday evening|$6,500.00','Dinner, 130 at $78|$10,140.00','Bar, 130 at $16|$2,080.00','Linens and setup|$750.00','Total|$19,470.00|total','Deposit|$5,000.00'],
 inv:['Malik Easton|Wedding, deposit|a:Due today|$4,500.00','Pine Street Realty|Boxed lunches, 35|a:Due today|$630.00','Quarry Road Design|Board dinner for 18|a:Reminder sent|$1,386.00','Lorenzo Buchanan|Anniversary dinner for 40|g:Paid by card|$3,280.00','Corinne Abbott|Wedding, deposit|g:Paid by text|$5,000.00','Bluestem Credit Union|Company lunch, deposit|g:Paid by card|$630.00'],
 tomorrow:['|Ivy Sandoval|Wedding tour, 90 guests||10:00 AM','|Garland Book Club|Lunch for 24||11:30 AM'],
 record:['Date|Saturday, January 16','Head count|112','Menu|Short rib, risotto','Final count due|Monday, January 4'],
 history:['#banknotes|Paid $3,500.00 deposit by card|August','#calendar-days|Tasting with Dominic|October'],
 rev:['Lorenzo Buchanan|5|Mon|Forty people and every plate came out hot. Dominic came out to meet my wife’s mother.','Elise Hargrove|5|Sun|Same three people for the tour, the tasting and the wedding. Nobody asked us a question twice.'],
 auto:['Booking confirmation|When a tour or tasting is booked|11 this week','Appointment reminder|9 AM the day before|6 went out Mon','Missed-call text back|To customers you know, and voicemails|2 since Mon','Estimate follow-up|3 days after sending, if not approved|1 sent Mon','Review request|When the bill is paid in full|2 this week','Unpaid invoice reminder|Once, when it’s overdue|1 sent']});

mk('mechanic',{label:'Mobile mechanic',biz:'Roadside Wrench Mobile Mechanic',who:'Gilbert Tran',office:'Monica Esparza',mark:'cog-6-tooth',week:34,hours:'Mon to Sat, 7 AM to 6 PM',num:'(972) 555-0199',
 staff:['Trey Lockhart|Brakes, batteries','Nico Delarosa|Diagnostics','Bobbi Kessler|Electrical'],
 jobs:['0|7.5|1.5|Angela Frost|Front brakes, 2018 CR-V|a|Arlington','0|9.5|1|Warren Stubbs|Battery, 2015 F-150|b|Arlington','0|11|2|Tasha Greenlee|All four brakes, office lot|b|Grand Prairie','1|8|1.5|Peter Zielinski|Check engine light, Camry|v|Mansfield','1|10|1.5|Mei Thornton|Rough idle, 2014 Altima|b|Arlington','1|12.5|1.5|Petal Row Florist|Van cranks, will not start|b|Grand Prairie','2|8.5|2|Dwight Selby|Alternator, 2016 Silverado|b|Kennedale','2|11.5|1.5|Rhonda Eakin|Window motor, driver side|b|Mansfield'],
 call:{name:'Clarence Odell',num:'(972) 555-0125',when:'6:21 PM',short:'Accord clicks, will not start',note:'2013 Accord clicks but won’t start. It’s in the lot at his office in Arlington, third row. He can leave the key at the front desk. Afternoon is best.',reply:'Hi Clarence, it’s Monica at Roadside Wrench. Bobbi can test the battery and starter at 2 today, right in your lot. Does that work?'},
 text:{name:'Tasha Greenlee',in:'Gray RAV4, row C'},
 est:['Russell Vickery|Alternator, 2015 Tahoe · followed up Mon|b:Sent|$616.03','Petal Row Florist|Van brakes, front and rear · sent Mon|b:Sent|$742.00','Lila Farnsworth|Starter, 2012 Civic · sent Sun|b:Sent|$438.00'],
 won:['Tasha Greenlee|Brakes, all four|g:Approved|$694.00','Dwight Selby|Alternator, Silverado|g:Approved|$585.00'],
 lines:['Alternator|$318.00','Serpentine belt|$49.00','Labor, 1.75 hr|$218.75','Tax on parts|$30.28','Total|$616.03|total'],
 inv:['Kent Ashby|Battery and terminals|a:Reminder sent|$246.00','Petal Row Florist|Diagnostic, second van|a:Due today|$110.00','Maureen Stiles|Rear brakes|a:Reminder sent|$328.50','Gregory Nash|Starter, 2011 Ranger|g:Paid by card|$412.00','Yolanda Crisp|Front brakes|g:Paid by text|$365.00','Stan Urbanek|Battery, 2019 Malibu|g:Paid by text|$229.00'],
 tomorrow:['|Ed Hollowell|Battery keeps dying||8:00 AM','|Paula Dietz|Brake squeal, 2020 Rogue||10:00 AM'],
 record:['Vehicle|2017 Toyota Camry','Mileage|104,300','Last work|Front brakes, June','Parked|Driveway, left side','Address|418 Saddle Creek, Mansfield'],
 history:['#wrench-screwdriver|Front brakes and rotors|Trey, June','#banknotes|Paid $385.00 by text|June'],
 rev:['Yolanda Crisp|5|Mon|Trey did my brakes in the parking lot while I was in a meeting, then showed me the old pads.','Stan Urbanek|5|Sat|It was only the battery. The other place wanted to tow the car first.'],
 auto:AU('a visit','mechanic',RR)});

mk('pets',{label:'Pet grooming and training',biz:'Maple & Mutt',who:'Juliet Moreau',office:'Casey Ito',mark:'heart',word:'appointment',jobs_label:'Appointments',icon:'scissors',week:58,hours:'Mon to Sat, 8 AM to 5 PM',num:'(972) 555-0116',
 staff:['Wren Halpern|Groomer','Silas Boyd|Groomer','Gia Lombard|Trainer'],
 jobs:['0|8|1.5|Tanya Birch|Biscuit, doodle cut|a|Plano','0|10|1.5|Preston Cho|Mochi, bath and trim|b|Allen','0|12.5|1|Holly Renner|Duke, bath and nails|b|Plano','1|8|1|Franklin Udell|Pepper, bath|a|Plano','1|9.5|.5|Suki Barnard|Olive, nail trim|b|Murphy','1|10.5|2|Nathan Crowe|Bear, doodle cut|b|Richardson','1|13|1|Deb Stanhope|Ziggy, first puppy trim|b|Plano','2|8.5|1|Elaine Prather|Scout, puppy lesson at home|v|Allen','2|10.5|1|Kofi Mensah|Juno, leash lesson at home|b|Plano','2|13|1|Rita Coburn|Gus, puppy lesson at the shop|b|Plano'],
 call:{name:'Melinda Garza',num:'(972) 555-0126',when:'7:36 PM',short:'New customer, doodle cut',note:'Goldendoodle named Walter, 2 years old, about 60 pounds. Matted behind the ears and nervous with dryers. New customer in Plano. Weekdays after 3.',reply:'Hi Melinda, it’s Casey at Maple & Mutt. Wren can see Walter Thursday at 3:15. Please bring his rabies record. Does that work?'},
 text:{name:'Preston Cho',in:'Keep her tail fluffy?'},
 est:['Bridge St. Rescue|8 foster dogs, bath and nails · followed up Mon|b:Sent|$440.00','Kofi Mensah|6 lessons at home · sent Mon|b:Sent|$480.00','Winnie Calloway|4 puppy lessons at the shop · sent Sun|b:Sent|$260.00'],
 won:['Rita Coburn|4 puppy lessons at the shop|g:Approved|$260.00','Nathan Crowe|Bear, dematting and cut|g:Approved|$165.00'],
 lines:['8 baths at $45|$360.00','8 nail trims at $10|$80.00','Total|$440.00|total'],
 inv:['Holly Renner|Duke, bath and nails|a:Due today|$65.00','Suki Barnard|Olive, full groom|a:Reminder sent|$95.00','Ira Feldman|Rosie, two home lessons|a:Reminder sent|$170.00','Denny Albright|Cooper, doodle cut|g:Paid by card|$135.00','Claudia Wynn|Poppy, bath and trim|g:Paid by text|$85.00','Marv Hensley|Tank, nail trim|g:Paid by card|$20.00'],
 tomorrow:['|Ira Feldman|Rosie, lesson at home||9:00 AM','|Gretchen Low|Murphy, doodle cut||10:00 AM'],
 record:['Dog|Scout, 5 months','Breed|Mini Aussie','Coat|Medium, double','Temper|Sweet, shy with men','Vaccine note|Rabies, November 12'],
 history:['#photo|Photo from the first lesson|Gia, last week','#banknotes|Paid $85.00 by text|Last week'],
 rev:['Denny Albright|5|Mon|Cooper usually shakes at the groomer. Wren sat on the floor with him first.','Claudia Wynn|5|Sat|They texted when Poppy was ready. No bows, just like I asked.'],
 auto:AU('an appointment','trainer',RR)});

/* phrases that only suit a crew with trucks, reworded here */
const chip=(s,o,n)=>{for(const k in s)typeof s[k]==='string'?s[k]=s[k].replace(o,n):s[k]&&typeof s[k]==='object'&&chip(s[k],o,n)};
/* the person asked about matches the person who did the work */
const asked=(k,...r)=>T[k].s.Reviews.r[0].rows=r.map(x=>`|${x}|b:Sent`);
asked('appliance','Dennis Kolb|Desmond','Opal Whitmire|Desmond','Jerome Lasker|Cassie');
asked('mechanic','Gregory Nash|Bobbi','Yolanda Crisp|Trey','Stan Urbanek|Trey');
asked('pets','Denny Albright|Wren','Claudia Wynn|Silas','Marv Hensley|Silas');
chip(T.flooring.s.Schedule,' 1 jobs',' 1 job');
let s=T.moving.s;
s.Today.k[0]='Moves today|6|3 trucks out';
s.Team.sub='<b>5 people sign in</b> · your plan covers 1 to 10';

s=T.events.s;
s.Today.k[0]='Bookings today|8|3 people on today';
Object.assign(s.Schedule.b[0].sched,{from:9,to:17});
s.Bookings.sub='2 under way · 6 scheduled';
chip(s,'a:Working','a:Under way');
s.Customers.sub='Everyone you’ve hosted or fed, in one list';
s.Reviews.r[0].rows=['|Lorenzo Buchanan|Pilar|g:Left 5 stars','|Elise Hargrove|Celeste|g:Left 5 stars','|Hugo Lattimer|Pilar|b:Sent'];
s.Settings.r[0].set[2]='Event team|Their own bookings';

s=T.pets.s;
s.Today.k[0]='Appointments|10|3 people on today';
s.Today.sub='<b>10 dogs today</b> · 3 things need you';
s.Appointments.sub='2 here now · 1 on the way · 7 scheduled';
chip(s,'a:Working','a:Here now');
s.Customers.sub='Every owner and dog, in one list';
s.Automations.b[0].tog[0]='Appointment confirmation|When an appointment is booked|14 this week';
s.Settings.r[0].set[2]='Groomers and trainer|Their own appointments';
})();
