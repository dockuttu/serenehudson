# hudson_copy.py — post-build, idempotent, HUDSON REPO ONLY.
# Replaces the shared "template" wording on Hudson's most-searched treatment pages with copy written
# for the Hudson office, so these pages are no longer near-copies of the Barboursville versions
# (Search Console, Dec 2026: Hudson ranked on pages 3-5 for searches that did not include our name).
# It swaps text inside the existing page structure only: hero line, intro, card and step descriptions,
# the "why choose" paragraph and FAQ answers, adds Hudson FAQs, and rebuilds the FAQ schema to match.
# Card/step titles, prices, aftercare and every injected block are left alone.
# None in a list = keep the existing text for that slot. Run right after local_sections.py.
import html as H, json, os, re, sys
BASE = sys.argv[1] if len(sys.argv) > 1 else "bundle/site"
PRICING = '<a href="/pricing/">Hudson pricing page</a>'

COPY = {
"botox": {
 "hero": "Softer forehead lines, frown lines and crow's feet, planned by the two physicians who own this practice. $10 per unit at our downtown Hudson office, and often done the same day as your consultation.",
 "h2": "A lighter touch, planned by a physician",
 "lead": "Most people who walk into our Hudson office for Botox tell us the same thing: they want to look rested, and they do not want anyone to be able to tell. That is the standard we plan to.",
 "para": "Your visit starts with Dr. Shweta Arora or Dr. Robin Arora watching how your face moves when you talk, frown and raise your brows. Strong muscles get more units, weaker ones get fewer, and areas that hold your brows up are treated carefully so nothing drops. If it is your first time we would rather start low and add a few units at your two-week check than overdo it on day one. We carry Botox, Dysport, Xeomin and Daxxify, and we will tell you plainly which one we would pick for you and why.",
 "cards": [
  "Usually 10 to 20 units. We balance this area with the frown lines so your brows stay where they are.",
  "The vertical lines between the brows. One of the most reliable areas, usually 15 to 25 units.",
  "The lines at the outer corners of the eyes when you smile. Often 6 to 12 units a side.",
  "A few units placed under the tail of the brow to open the eyes slightly. Subtle by design.",
  "Small-dose treatments: lines on the bridge of the nose, or a lip flip that shows a little more upper lip.",
  "For clenching, grinding and a square jawline. Higher doses, with results that build over several weeks.",
 ],
 "steps": [
  "About 20 minutes. We look at how your face moves, talk through price by unit count, and you decide. No obligation to treat.",
  "Ten to fifteen minutes with a very fine needle. Most people go straight back to work or errands in Hudson afterward.",
  "You will start to notice it in 3 to 5 days and see the full effect at two weeks, when we are glad to look at it with you.",
  "Most patients return every 3 to 4 months. Your unit counts are on file, so repeat visits are quick.",
 ],
 "why": "Serene Hudson is a small physician-owned office, not a chain. Dr. Shweta Arora and Dr. Robin Arora plan your treatment, your dosing is recorded visit to visit, and the price is the published $10 per unit with no membership required. We are an Allergan Platinum partner, so your All&#275; points and coupons apply here.",
 "faq": {
  "How long does Botox last?": "About three to four months for most people. Heavier muscles such as the frown lines or the jaw can wear off a little sooner at first and tend to hold longer with regular treatment.",
  "Does it hurt?": "It feels like a few quick pinches. We use a very fine needle and the injecting part takes a few minutes. Ice is available if you bruise easily.",
  "When will I see results?": "Softening starts in 3 to 5 days. Judge the result at two weeks, not before.",
  "Is there any downtime?": "No real downtime. Stay upright for a few hours, skip the gym until tomorrow, and do not rub the area. Small bumps at the injection points settle within the hour.",
  "Who performs the treatment?": "Botox at our Hudson office is performed or supervised by Dr. Shweta Arora, MD and Dr. Robin Arora, MD.",
 },
 "faq_add": [
  ("How much does Botox cost in Hudson?", "Botox is $10 per unit at Serene Med Spa in Hudson. A typical forehead, frown-line and crow's-feet visit uses 40 to 60 units, so most people spend $400 to $600. We count the units with you before we start. See the " + PRICING + " for Dysport, Xeomin and Daxxify."),
  ("Can I get Botox the same day as my consultation?", "Usually, yes. If you are a good candidate we can treat during the same visit, so one trip to Hudson covers both."),
  ("How many units will I need?", "It depends on muscle strength, not age. As a guide: frown lines 15 to 25 units, forehead 10 to 20, crow's feet 12 to 24 in total. Men often need more. You get an exact count and price before any injection."),
  ("I'm coming from Akron, Stow or Twinsburg. Is it worth the drive?", "We are in downtown Hudson on Route 303 with free parking at the door: about 12 minutes from Stow and Twinsburg, 15 from Cuyahoga Falls and 25 from downtown Akron. A Botox visit takes under half an hour."),
 ],
},

"fillers": {
 "hero": "Cheeks, lips, jawline, chin and under-eyes, treated with hyaluronic-acid filler from $500 a syringe at our downtown Hudson office. Planned by physicians, with a conservative hand.",
 "h2": "The right amount, in the right place",
 "lead": "Filler goes wrong in two ways: too much product, or product in the wrong spot. Our approach in Hudson is built to avoid both.",
 "para": "Dr. Shweta Arora or Dr. Robin Arora starts by working out where your face has actually lost support. Tired-looking under-eyes are often a cheek problem, and deep smile lines often improve more from a syringe placed higher up than from filling the line itself. We tell you how many syringes we think you need, what that costs, and what one syringe will and will not do. Many Hudson patients start with one area and build over two visits. Hyaluronic-acid filler can be dissolved, which is one reason we prefer it.",
 "cards": [
  "Shape, border and soft volume. Half-syringe ($300) and full-syringe ($500) options.",
  "Restores the support that lifts the mid-face. Often the single most useful syringe.",
  "For hollows and shadows in the right candidate. We are selective here and will say so if it is not for you.",
  "Adds definition to the lower face and balances the profile.",
  "Softens the folds from nose to mouth and the lines at the corners of the mouth.",
  "Replaces lost volume on the backs of the hands so veins and tendons show less.",
 ],
 "steps": [
  "We look at your face at rest and in motion, agree on priorities, and give you a syringe count and price.",
  "30 to 45 minutes with numbing. Most filler also contains lidocaine, so it gets more comfortable as we go.",
  "You see the change before you leave. Swelling settles over one to two weeks, which is when to judge it.",
  "Six months to more than a year depending on the product and the area. Lips fade first; cheeks and chin last longest.",
 ],
 "why": "Filler at Serene Hudson is performed or supervised by Dr. Shweta Arora and Dr. Robin Arora in a small, physician-owned office. We keep a record of the product and amount used in each area, we see you again if anything feels uneven, and we would rather under-fill and add than overdo it. We also see patients who had filler placed elsewhere and want a second opinion.",
 "faq": {
  "How long do fillers last?": "Six months to more than a year. Areas that move a lot, like lips, fade sooner. Cheeks, chin and jawline usually last longest.",
 },
 "faq_rest": [
  "Yes. We plan for balance and start conservatively. You can always add more at a follow-up; our aim is that friends notice you look well, not that you had something done.",
  "Most people go back to normal activity the same day. Expect some swelling for two to five days and possibly a bruise. Plan filler at least two weeks before an event.",
  "Yes. Hyaluronic-acid fillers can be dissolved with an enzyme if you are unhappy with a result or need a correction. Filler reversal is listed on our pricing page.",
  "Filler at our Hudson office is performed or supervised by Dr. Shweta Arora, MD and Dr. Robin Arora, MD.",
 ],
 "faq_add": [
  ("How much does filler cost in Hudson?", "Dermal filler starts at $500 per syringe at Serene Med Spa in Hudson, and a half syringe for lips is $300. Most first visits use one or two syringes. See the " + PRICING + "."),
  ("How many syringes will I need?", "One syringe is one millilitre, about a fifth of a teaspoon. Lips usually take a half or one syringe, cheeks one to two, and a chin or jawline two or more. We give you a number before we start."),
  ("I had filler somewhere else and I'm not happy. Can you help?", "Yes. Book a consultation at our Hudson office. We will look at what was placed and where, and talk through whether to wait, adjust or dissolve it."),
  ("Can I have filler and Botox in the same visit?", "Yes, and many patients do. If you are a good candidate both can be done the same day as your consultation."),
 ],
},

"lip-filler": {
 "hero": "Shape and soft volume that still looks like your lips. Half syringe $300, full syringe $500 at our downtown Hudson office.",
 "h2": "Your lips, a little more of them",
 "lead": "The request we hear most in Hudson is some version of &ldquo;I want them fuller, but I don't want filler lips.&rdquo; That is exactly how we treat.",
 "para": "Good lip filler is mostly about shape: the border, the cupid's bow, and the balance between upper and lower lip. Volume comes second. Dr. Shweta Arora or Dr. Robin Arora will look at your lips from the front and the side, ask what you like about them, and suggest a half or a full syringe. A half syringe suits a first visit, thin lips, or a touch-up. A full syringe gives a clearer change. We use hyaluronic-acid filler, which is temporary and can be dissolved.",
 "cards": [
  "A gradual increase in fullness. A half syringe is often enough for a first visit.",
  "A sharper border and cupid's bow, which makes lipstick sit better.",
  "Balances lips that are uneven side to side or top to bottom.",
  "Softens the fine vertical lines above the upper lip.",
  "Filler holds water, so lips look smoother and less dry.",
  "A few units of wrinkle relaxer that show more of the upper lip. Can be done alone or with filler.",
 ],
 "steps": [
  "We agree on shape and size and choose a half or full syringe. Bring a photo of your own lips from a few years ago if it helps.",
  "Numbing cream first, then about 15 minutes of careful placement. The whole visit takes about half an hour.",
  "Lips look their biggest the next morning. Swelling settles over 2 to 5 days and the final shape shows at two weeks.",
  "Lip filler usually lasts six to nine months. A half-syringe top-up keeps the shape.",
 ],
 "why": "Lips are the area where a heavy hand shows most. At Serene Hudson, lip filler is performed or supervised by Dr. Shweta Arora and Dr. Robin Arora, we start smaller than you might expect, and we would rather see you back in two weeks to add a little than send you home overfilled. Photos of our own patients are in the gallery.",
 "faq": {
  "Will my lips look overdone?": "Not if we can help it. We start with a small amount, respect your natural shape, and add only if you want more at your follow-up.",
  "How long does it last?": "Six to nine months for most people. Lips move constantly, so filler fades sooner here than in the cheeks or chin.",
 },
 "faq_rest": [
  "We apply numbing cream first and the filler itself contains lidocaine. Most patients describe pressure and a few sharp pinches.",
  "Yes. Hyaluronic-acid filler can be dissolved with an enzyme if you do not like the result.",
  "Expect swelling for 2 to 5 days and possibly a small bruise. Book at least two weeks ahead of a wedding, reunion or photos.",
 ],
 "faq_add": [
  ("How much is lip filler in Hudson?", "At Serene Med Spa in Hudson a half syringe (0.5 mL) is $300 and a full syringe (1 mL) is $500. See the " + PRICING + "."),
  ("Should I get a half syringe or a full syringe?", "A half syringe gives a subtle change and suits a first visit or a top-up. A full syringe gives more shape and volume. We will recommend one after looking at your lips, and you choose."),
  ("Can I get lip filler the same day as my consultation?", "Usually, yes. If you are a good candidate we can treat in the same visit, so one drive to Hudson covers both."),
 ],
},

"kybella": {
 "hero": "A series of small injections that permanently reduces the fat under the chin. $600 per vial at our downtown Hudson office, with a physician deciding whether it is the right choice for you.",
 "h2": "A smaller double chin without surgery",
 "lead": "Kybella is deoxycholic acid, a substance your body already uses to break down fat. Injected under the chin, it destroys fat cells there, and your body clears them over the following weeks.",
 "para": "At our Hudson office the first step is an honest look at whether Kybella suits you. It works well for a moderate pocket of fat with reasonably firm skin. If the fullness is mostly loose skin, or there is a lot of fat, a skin-tightening treatment or a surgical referral will serve you better and we will say so. If you are a candidate, Dr. Shweta Arora or Dr. Robin Arora marks the area, numbs it, and places a grid of small injections. Most patients need two to four sessions about six weeks apart.",
 "cards": [
  "FDA-approved for fat under the chin. That is the only area we treat with it.",
  "Treated fat cells are gone for good. A stable weight keeps the result.",
  "No incisions and no anesthesia. You drive yourself home.",
  "Usually two to four visits, about six weeks apart.",
  "Planned and injected with attention to the nerves and structures of the lower face.",
  "Often paired with a tightening treatment when the skin is also loose.",
 ],
 "steps": [
  "We feel and measure the fat under the chin, check your skin, and tell you how many vials and sessions to expect.",
  "About 20 minutes. The area is iced and numbed, then treated with a grid of small injections.",
  "Swelling under the chin is expected and can last one to two weeks. Many Hudson patients book for a Thursday or Friday.",
  "We reassess at six weeks. Results build with each session and are lasting once you reach your goal.",
 ],
 "why": "Kybella rewards careful selection more than almost any other injectable. At Serene Hudson a physician examines you first, tells you whether it will work, and gives you a realistic number of sessions and a total cost before you commit to the first one.",
 "faq_rest": [
  "Yes. The fat cells it destroys do not come back. Significant weight gain can enlarge the fat cells that remain, so a steady weight protects your result.",
  "Two to four sessions for most people, spaced about six weeks apart. We estimate your number at the consultation.",
  "Swelling is the main one and it is noticeable: plan for one to two weeks, most of it in the first few days. Numbness, firmness and bruising are common and temporary.",
  "It stings and burns for several minutes after the injections. Ice and numbing help, and it eases quickly.",
  "Adults with a moderate amount of fat under the chin and skin that still springs back. We will tell you at the consultation if another option suits you better.",
 ],
 "faq_add": [
  ("How much does Kybella cost in Hudson?", "Kybella is $600 per vial at Serene Med Spa in Hudson. Many patients need one to two vials per session. You get a per-session and total estimate at your consultation. See the " + PRICING + "."),
  ("How long should I plan to be swollen?", "Most of the swelling comes in the first three to five days and it can take up to two weeks to settle. A scarf or a high collar hides it; many patients simply plan the session before a quiet weekend."),
  ("What if my problem is loose skin, not fat?", "Then Kybella is not the answer. Our Hudson office also offers radiofrequency skin tightening, and we will point you to the treatment that fits what we see."),
 ],
},

"morpheus8": {
 "hero": "Radiofrequency microneedling for jawline and neck laxity, acne scars and texture. $600 per session at our downtown Hudson office, with depth and energy set for your skin.",
 "h2": "Tighter skin and smoother texture, built over a series",
 "lead": "Morpheus8 sends radiofrequency heat through tiny needles into the deeper layers of the skin. The heat prompts your skin to make new collagen over the next few months.",
 "para": "At our Hudson office the settings are chosen for the problem in front of us. Acne scars on the cheeks, a softening jawline and crepey skin on the neck each call for different depths and energy, and one face often gets more than one setting. We use InMode's newer Burst handpieces, which deliver heat at several depths in a single pass. Numbing cream goes on about 45 minutes before treatment, so plan around 90 minutes in total. Most patients do three sessions, four to six weeks apart.",
 "cards": [
  "Mild to moderate looseness along the jawline, under the chin and on the neck.",
  "Fine lines, crepey skin and rough texture, including around the eyes and mouth.",
  "Rolling and boxcar scars improve gradually across a series of sessions.",
  "Pores look smaller and tone more even as collagen rebuilds.",
  "Abdomen, upper arms, knees and other areas where skin has loosened.",
  "Skin that looks healthier at six months than it did on the day of treatment.",
 ],
 "steps": [
  "We examine your skin, agree on goals, and apply numbing cream. Allow about 45 minutes for it to work.",
  "30 to 60 minutes depending on the area. It feels like heat and pressure. Depth is adjusted zone by zone.",
  "Redness and mild swelling for one to three days, then a few days of dryness. Many Hudson patients treat on a Thursday or Friday.",
  "Early change at about a month, with collagen still building for three to six months after your last session.",
 ],
 "why": "Radiofrequency microneedling is safe in careful hands and unforgiving in careless ones. At Serene Hudson, Morpheus8 is performed or supervised by Dr. Shweta Arora and Dr. Robin Arora, settings are recorded for every zone at every visit, and we will tell you if your degree of laxity needs something stronger than Morpheus8 can deliver.",
 "faq_rest": [
  "It combines microneedling with radiofrequency heat. The heat triggers new collagen and elastin, which tightens skin and improves scars, pores and texture over the following months.",
  "Three sessions, four to six weeks apart, is the usual plan. Deeper acne scarring can need more. One maintenance session a year holds the result.",
  "One to three days of redness and swelling, like a sunburn, followed by a few days of dry or rough skin. Avoid makeup for at least 24 hours.",
  "Skin often looks tighter at about a month. The real change comes at three to six months as collagen matures.",
  "Radiofrequency does not target pigment, so Morpheus8 can be used across a wide range of skin tones. We adjust settings for deeper skin tones and confirm it is right for you at the consultation.",
 ],
 "faq_add": [
  ("How much does Morpheus8 cost in Hudson?", "Morpheus8 is $600 per session at Serene Med Spa in Hudson. Most plans are three sessions. Monthly payment plans are available through Cherry and CareCredit. See the " + PRICING + "."),
  ("Does Morpheus8 hurt?", "With numbing cream most patients rate it as tolerable: heat, pressure and brief sharp moments over bony areas. Ask us about added comfort options if you are anxious about it."),
  ("Morpheus8 or a laser: which do I need?", "Morpheus8 is strongest for laxity and scars. Brown spots, redness and surface sun damage respond better to light and laser treatments, which our Hudson office also offers. Many patients benefit from both, and we will tell you which to do first."),
 ],
},

"weight-loss": {
 "hero": "A physician-run program at our downtown Hudson office: a medical evaluation, a plan you can live with, and GLP-1 medication when it is appropriate. Visits are $149 a month.",
 "h2": "Weight loss treated as medical care",
 "lead": "If you have lost weight before and watched it return, the problem was probably not effort. Appetite, hormones, sleep, medications and muscle mass all push on the scale, and a good program looks at each of them.",
 "para": "At Serene Hudson, your first visit is a medical one. Dr. Robin Arora or Dr. Shweta Arora reviews your history, current medications and recent labs, and measures your body composition so we know how much of your weight is muscle and how much is fat. From there you get a plan: nutrition you can keep up, a protein and strength target to protect muscle, and prescription GLP-1 medication when it is medically appropriate for you. Prescriptions go to your own pharmacy. We check in monthly, in the office or by telehealth.",
 "cards": [
  "History, medications, blood pressure and labs reviewed by a physician before anything is prescribed.",
  None,
  "Realistic eating guidance with a protein target, built around your schedule and your household.",
  "Monthly visits to review progress, side effects and dose. In person in Hudson or by video.",
  "Message the practice between visits. Your questions go to the clinicians who know your plan.",
  "Body-composition scans to track muscle, with B-12 and IV options when they make sense for you.",
 ],
 "steps": [
  "A medical visit: history, medications, labs and a body-composition scan. You will know whether medication is an option for you.",
  "A written plan covering food, activity, and medication if prescribed, with a clear starting dose and schedule.",
  "Monthly follow-up to adjust the dose, manage side effects, and make sure you are losing fat and keeping muscle.",
  "A plan for holding your weight once you reach your goal, including how and when medication may be reduced.",
 ],
 "why": "Dr. Robin Arora is board-certified in internal medicine and nephrology, so your blood pressure, kidney function and other medications are part of the plan from the first visit. You are seen by a physician-led team in a small office in Hudson, the monthly fee is published, and nothing is prescribed without an evaluation.",
 "faq_rest": [
  "A program run by a physician that treats weight as a medical condition. It combines an evaluation, nutrition and activity guidance, monitoring, and prescription medication when appropriate.",
  "Yes, when they are medically appropriate for you. Eligibility is decided at a medical visit, and prescriptions are sent to your pharmacy.",
  "Yes. Your plan is written and monitored by Dr. Robin Arora and Dr. Shweta Arora, with monthly check-ins.",
  "Book a consultation at our Hudson office or by telehealth. Bring a list of your medications and any labs from the past year.",
  "It varies from person to person. We set a realistic target with you at the first visit and track fat and muscle separately so the number on the scale is not the only measure.",
 ],
 "faq_add": [
  ("How much does the weight loss program cost in Hudson?", "Medical weight loss visits are $149 a month at Serene Med Spa in Hudson. The fee covers your medical visit and monitoring. Medication is billed separately by your pharmacy and may be covered by insurance. See the " + PRICING + "."),
  ("Do I have to come to Hudson every month?", "No. After your first evaluation, follow-up visits can be done by telehealth anywhere in Ohio. Many patients come in every few months for a body-composition scan."),
  ("How do you keep me from losing muscle?", "We measure body composition, set a daily protein target, and ask you to do some resistance exercise each week. If scans show muscle dropping, we slow the pace or adjust the plan."),
 ],
},

"laser-hair-removal": {
 "hero": "Lasting hair reduction for face, underarms, bikini, legs and back. Sessions from $49 at our downtown Hudson office, with settings matched to your skin tone.",
 "h2": "Less shaving, fewer ingrown hairs",
 "lead": "Laser light is absorbed by the pigment in the hair and heats the follicle so it stops producing hair. Each session treats the hairs that are actively growing, which is why it takes a series.",
 "para": "Our Hudson office uses InMode's DiolazeXL diode laser and Fusion handpieces, which lets us treat fair, medium and deeper skin tones with the right wavelength and a cooled tip. Before your first session we check your skin type, hair colour and any medications that make skin light-sensitive. Dark, coarse hair responds best. Blonde, grey and red hair does not respond well, and we will tell you that before you pay for anything. Most areas need six sessions, four to eight weeks apart.",
 "cards": [
  "Full, upper or lower legs. Lower legs take about 30 minutes.",
  "Ten minutes a session, and usually the first area where patients notice the difference.",
  "Bikini line or Brazilian, with a cooled tip for comfort. Helps with ingrown hairs.",
  "Upper lip, chin, sideburns or full face. We check for hormonal causes when facial hair is new.",
  "Back, shoulders and chest. Popular with men, and treated in one visit.",
  "Forearms, upper arms, hands and underarms can be combined in a visit.",
 ],
 "steps": [
  "We confirm your skin type and hair colour, review medications and recent sun, and give you a price per area.",
  "Shave the day before. The cooled tip glides over the skin with a quick snap at each pulse. Small areas take minutes.",
  "Treated hairs shed over one to three weeks. You return every four to eight weeks, depending on the area.",
  "After a full series most people keep the result with an occasional touch-up session.",
 ],
 "why": "The risk with laser hair removal is the wrong setting on the wrong skin. At Serene Hudson, treatment is performed or supervised by Dr. Shweta Arora and Dr. Robin Arora, every patient is skin-typed first, and we have separate wavelengths for lighter and deeper skin tones. Prices for every area are published.",
 "faq_rest": [
  "Six sessions for most areas, spaced four to eight weeks apart. Hormonal areas such as the chin can need more.",
  "Most people describe a quick snap and warmth. The cooled tip helps, and sensitive areas are over in a few minutes.",
  "It is long-lasting reduction. Most patients see a large, durable drop in hair after a series and come in once or twice a year for a touch-up.",
  "Almost any area: upper lip, chin, underarms, bikini, legs, arms, back, chest and shoulders.",
  "Shave the area the day before. Do not wax, pluck or thread for four weeks before, and avoid tanning and self-tanner for two weeks.",
 ],
 "faq_add": [
  ("How much is laser hair removal in Hudson?", "At Serene Med Spa in Hudson a single session is $49 for the upper lip, $75 for underarms, $89 for a Brazilian and $199 for full legs or a full back. Package prices for each area are on the " + PRICING + "."),
  ("Does it work on darker skin tones?", "Yes. Our Fusion Dark handpiece uses a wavelength chosen for coarse hair on deeper skin tones. We confirm your skin type first and start with conservative settings."),
  ("Will it work on blonde, grey or red hair?", "Usually not well. The laser needs pigment in the hair to work. We check at your consultation and tell you honestly if you are unlikely to see a result."),
 ],
},

"laser-tattoo-removal": {
 "hero": "Fade a tattoo for a cover-up or remove it completely with a picosecond laser. Sessions from $125 at our downtown Hudson office, priced by size, with every sixth session free.",
 "h2": "Removal priced by size, quoted on the spot",
 "lead": "A picosecond laser fires pulses so short that ink breaks into fine particles. Your immune system carries those particles away over the following weeks, and the tattoo fades between sessions.",
 "para": "At our Hudson office you will know the price before you sit down. We measure the tattoo, tell you which size band it falls in, and estimate how many sessions it is likely to need. Black ink on the upper body in someone who does not smoke clears fastest. Greens, blues and layered cover-ups take longer, and tattoos on hands, feet and ankles are slower because circulation there is weaker. Sessions are spaced six to eight weeks apart so your body has time to clear the ink.",
 "cards": [
  "Clear a tattoo completely, or lighten it enough for a new piece to go over it.",
  "Black responds best. Blues and greens are slower, and we will tell you what to expect for your colours.",
  None,
  "Six to eight weeks between sessions. Going sooner does not speed it up.",
  None,
  "Written aftercare each time, and a number to text if a blister or anything else worries you.",
 ],
 "steps": [
  "We measure the tattoo, look at the colours and your skin type, and give you a per-session price and a session estimate.",
  "Numbing and cooling first. The laser part takes a few minutes for a small tattoo and feels like a hot rubber-band snap.",
  "Redness, swelling and sometimes blistering for a few days. Keep it covered and out of the sun while it heals.",
  "You return every six to eight weeks. Fading continues between visits, so each session starts from a lighter tattoo.",
 ],
 "why": "Tattoo removal goes well when the laser, the settings and the spacing suit your skin and your ink. At Serene Hudson it is performed or supervised by Dr. Shweta Arora and Dr. Robin Arora, prices are published by size, the consultation costs nothing, and we will not promise complete removal when a colour is unlikely to clear.",
 "faq": {
  "How many sessions will it take?": "Small black tattoos can clear in four to six sessions. Larger, multi-colour or professionally layered tattoos often take eight or more. We give you an estimate at your consultation and update it as we see how your ink responds.",
  "Can all colors be removed?": "Black and dark blue respond best. Green and light blue are slower, and yellow and white may only partly fade. We look at your specific ink before quoting.",
  "Will it leave a scar?": "Scarring is uncommon when sessions are properly spaced and aftercare is followed. Picking at blisters or scabs is the main cause, so we go through healing with you each time.",
 },
 "faq_add": [
  ("Can I fade a tattoo for a cover-up instead of removing it?", "Yes. Two to four sessions is often enough to lighten a tattoo so a new design can go over it. Tell us what your artist needs and we will plan around it."),
  ("Can I start the same day as my consultation in Hudson?", "Usually, yes. If your skin is not tanned and you are a good candidate, we can do your first session at the same visit."),
  ("How far apart are sessions?", "Six to eight weeks. Your body needs that time to clear the broken-down ink, and treating sooner raises the risk of irritation without improving the result."),
 ],
},

"hormone-optimization": {
 "hero": "Lab-guided hormone care for women and men at our downtown Hudson office. A physician reviews your blood work and your symptoms together before recommending anything.",
 "h2": "Test first, then decide",
 "lead": "Tiredness, poor sleep, weight gain, low mood and low libido have many possible causes. Hormones are one of them. Thyroid disease, anemia, low iron and low vitamin D are others, and they need different treatment.",
 "para": "That is why hormone care at Serene Hudson begins with blood work, drawn through Labcorp, and a visit with Dr. Robin Arora or Dr. Shweta Arora. We go through your results line by line and tell you what is normal, what is not, and whether hormone therapy is likely to help. Sometimes the answer is treatment. Sometimes it is a thyroid problem to hand to your primary doctor, or nothing at all. If you start therapy, we repeat labs after treatment and adjust the dose to your numbers and how you feel.",
 "cards": [
  "Fatigue that sleep does not fix is one of the most common reasons patients come to our Hudson office.",
  "Irritability, low mood and brain fog, especially around perimenopause and menopause.",
  "Trouble falling asleep, waking at 3 a.m., and night sweats.",
  "Weight that has shifted to the middle despite the same habits.",
  "Lower desire, vaginal dryness, or erectile changes.",
  "A baseline panel before treatment and follow-up labs afterward, every time.",
 ],
 "steps": [
  "A consultation and a baseline lab panel through Labcorp. Lab fees are explained before anything is ordered.",
  "A results visit. Your physician explains each number and recommends treatment only if it fits your labs and symptoms.",
  "Follow-up labs after treatment, with dose changes based on your results and how you feel.",
  "Ongoing visits in Hudson or by telehealth, with safety labs at the intervals guidelines recommend.",
 ],
 "why": "Dr. Robin Arora is board-certified in internal medicine and nephrology, and reads your kidney, liver, blood-count and thyroid results alongside your hormone levels. At Serene Hudson you get your numbers explained in plain language, and you will be told if hormone therapy is not the right answer for you.",
 "faq": {
  "How do I know if hormone optimization is right for me?": "You cannot know from symptoms alone, and neither can we. It takes a consultation and blood work. Your physician then tells you whether your results support treatment.",
  "How soon will I feel a difference?": "Many patients notice better sleep and energy within a few weeks, with the full effect taking a month or two. We check in and repeat labs so the dose can be adjusted.",
  "What results can I expect?": "It depends on what your labs show and what is causing your symptoms. Your physician will give you a realistic picture at your results visit before you decide.",
 },
 "faq_add": [
  ("Do you treat women in perimenopause and menopause in Hudson?", "Yes. Hot flashes, night sweats, sleep changes, mood changes and low libido are among the most common reasons women come to our Hudson office. Care starts with a visit and a baseline lab panel."),
  ("Can I do follow-up visits by telehealth?", "Yes. After your first evaluation, many follow-up visits can be done by video anywhere in Ohio. Lab draws are done at a Labcorp near you."),
  ("How much does hormone therapy cost in Hudson?", "Treatment prices are published on the " + PRICING + ". Lab fees are separate, are usually billed by Labcorp, and are reviewed with you before anything is ordered. The consultation is complimentary."),
 ],
},

"testosterone-therapy-men": {
 "hero": "For men with low energy, low drive and slow recovery. Two morning blood tests and a physician visit at our downtown Hudson office come first, and treatment follows only if your numbers confirm low testosterone.",
 "h2": "Confirm it with labs, then treat it properly",
 "lead": "Low testosterone is a diagnosis made from blood tests and symptoms together. Urology guidelines call for two early-morning testosterone levels before starting treatment, and that is how we do it in Hudson.",
 "para": "Your first step at Serene Hudson is a lab panel through Labcorp: total and free testosterone, estradiol, PSA, blood count, metabolic panel and thyroid. Dr. Robin Arora then reviews the results with you. If your levels are low and therapy is appropriate, bioidentical testosterone pellets are dosed to your labs and placed under the skin of the upper hip in a short office visit. Pellets release a steady amount for four to six months, so there are no weekly injections and no daily gel. If your testosterone is normal, we look for the real cause of how you feel.",
 "cards": [
  "Tired by mid-afternoon, and workouts that take longer to recover from than they used to.",
  "Lower desire, fewer morning erections, or erections that are less reliable.",
  "More fat around the middle and muscle that is harder to keep.",
  "Short temper, flat mood, poor focus and less motivation.",
  "Light, broken sleep. We also ask about sleep apnea, which can lower testosterone.",
  "On weekly injections and tired of the highs and lows? Pellets keep levels steadier.",
 ],
 "steps": [
  "A physician visit and morning lab work to confirm low testosterone and rule out thyroid, sleep and medication causes.",
  "Pellets dosed to your labs and placed under the skin of the upper hip in about five minutes with local anesthetic.",
  "Energy, sleep and mood usually improve in two to four weeks. Libido, strength and body composition follow over two to three months.",
  "Labs are rechecked, including blood count and PSA, and pellets are repeated every four to six months.",
 ],
 "why": "Dr. Robin Arora is board-certified in internal medicine and nephrology. He reads your kidney, liver, blood-count and prostate labs alongside your hormones and doses accordingly. Our Hudson office publishes its prices, the consultation is complimentary, and you will not be started on testosterone if your labs do not support it.",
 "faq_add": [
  ("I'm near Akron or Cleveland. Do I need to come to Hudson for every visit?", "You come to our Hudson office for pellet placement every four to six months. Lab draws are done at a Labcorp near you, and results visits can be done by telehealth."),
  ("Will testosterone therapy affect my fertility?", "It can lower sperm production. If you are planning children, tell us at your first visit. There are ways to support your body's own production, and for some men testosterone is not the right choice."),
  ("What if my testosterone comes back normal?", "Then we do not prescribe it. We go through the rest of your panel, including thyroid, blood count and vitamin D, and talk about sleep, weight and medications, which are common causes of the same symptoms."),
 ],
},
}

# ---------------------------------------------------------------------------------------------
def curl(s):
    """Typographic apostrophes in text, leaving HTML tags untouched."""
    parts = re.split(r"(<[^>]+>)", s)
    return "".join(p if p.startswith("<") else p.replace("'", "&rsquo;") for p in parts)

def plain(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", s))).strip()

def apply(slug, c, s):
    warn = []
    # hero
    s, n = re.subn(r"(<h1>.*?</h1>\s*<p>)(.*?)(</p>)", lambda m: m.group(1) + curl(c["hero"]) + m.group(3), s, count=1, flags=re.S)
    if not n: warn.append("hero")
    # intro
    def intro(m):
        return "<h2>%s</h2>%s<p class=\"lead\">%s</p>%s<p>%s</p>" % (curl(c["h2"]), m.group(1), curl(c["lead"]), m.group(2), curl(c["para"]))
    s, n = re.subn(r"<h2>[^<]*</h2>(\s*)<p class=\"lead\">.*?</p>(\s*)<p>.*?</p>", intro, s, count=1, flags=re.S)
    if not n: warn.append("intro")
    # cards (first grid after the intro) and steps
    i = s.find('<p class="lead">'); g = s.find('<div class="grid"', i); st = s.find('<div class="steps">', g); f = s.find('<section id="faq"')
    if min(i, g, st, f) < 0 or not (i < g < st < f):
        warn.append("layout"); return s, warn
    def fill(seg, pat, items, label):
        k = [0]
        def r(m):
            j = k[0]; k[0] += 1
            if j < len(items) and items[j] is not None: return m.group(1) + curl(items[j]) + m.group(3)
            return m.group(0)
        out = re.sub(pat, r, seg, flags=re.S)
        if k[0] != len(items): warn.append("%s count %d != %d" % (label, k[0], len(items)))
        return out
    seg = fill(s[g:st], r"(<div class=\"card reveal\">.*?</h3>\s*<p>)(.*?)(</p>)", c["cards"], "cards")
    s = s[:g] + seg + s[st:]
    st = s.find('<div class="steps">', g); e = s.find("</section>", st)
    seg = fill(s[st:e], r"(<div class=\"step reveal\">.*?</h3>\s*<p>)(.*?)(</p>)", c["steps"], "steps")
    s = s[:st] + seg + s[e:]
    # why
    s, n = re.subn(r"(<h2>Why choose[^<]*</h2>\s*<p>)(.*?)(</p>)", lambda m: m.group(1) + curl(c["why"]) + m.group(3), s, count=1, flags=re.S)
    if not n: warn.append("why")
    # FAQ
    f = s.find('<section id="faq"'); e = s.find("</section>", f); seg = s[f:e]
    item = re.compile(r'(<div class="faq reveal"><button>)(.*?)(<span class="plus">\+</span></button><div class="ans"><p>)(.*?)(</p></div></div>)', re.S)
    found = item.findall(seg)
    byq = {plain(q): a for q, a in c.get("faq", {}).items()}
    rest = c.get("faq_rest")
    added = {plain(curl(q)) for q, _ in c.get("faq_add", [])}
    if rest is not None and len(rest) != len([1 for x in found if plain(x[1]) not in byq and plain(x[1]) not in added]):
        # faq_rest lists answers, in order, for every existing question not named in "faq"
        warn.append("faq_rest count"); rest = None
    k = [0]
    def r(m):
        q = plain(m.group(2))
        if q in byq: return m.group(1) + m.group(2) + m.group(3) + curl(byq[q]) + m.group(5)
        if q in added: return m.group(0)
        if rest is not None:
            a = rest[k[0]]; k[0] += 1
            return m.group(1) + m.group(2) + m.group(3) + curl(a) + m.group(5)
        return m.group(0)
    seg = item.sub(r, seg)
    have = {plain(x[1]) for x in item.findall(seg)}
    extra = "".join('      <div class="faq reveal"><button>%s<span class="plus">+</span></button><div class="ans"><p>%s</p></div></div>\n' % (curl(q), curl(a))
                    for q, a in c.get("faq_add", []) if plain(curl(q)) not in have)
    if extra:
        last = [m for m in item.finditer(seg)][-1].end()
        seg = seg[:last] + "\n" + extra.rstrip("\n") + seg[last:]
    s = s[:f] + seg + s[e:]
    # FAQ schema rebuilt from what is now visible
    qa = [(plain(x[1]), plain(x[3])) for x in item.findall(seg)]
    def schema(m):
        try: d = json.loads(m.group(2))
        except Exception: return m.group(0)
        if isinstance(d, dict) and d.get("@type") == "FAQPage":
            d["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]
            return m.group(1) + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + m.group(3)
        return m.group(0)
    s2 = re.sub(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', schema, s, flags=re.S)
    if s2 == s and '"FAQPage"' not in s: warn.append("no FAQ schema")
    return s2, warn

if __name__ == "__main__":
    n = 0
    for slug, c in COPY.items():
        p = os.path.join(BASE, slug, "index.html")
        if not os.path.exists(p):
            print("hudson_copy: WARNING %s not built" % slug); continue
        s = open(p, encoding="utf-8").read()
        out, warn = apply(slug, c, s)
        if warn: print("hudson_copy: WARNING %s: %s" % (slug, "; ".join(warn)))
        if out != s:
            open(p, "w", encoding="utf-8").write(out); n += 1
    print("hudson_copy: Hudson-specific copy applied to %d page(s)" % n)
