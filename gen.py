import json,os,html as H
D="https://screenresetkids.com"; BUY="https://buy.stripe.com/00w4gz8vtcL295n8EkbV600"; LM="2026-12-18"; NL=chr(10)
NAV=[("/","Home"),("/guide.html","The guide"),("/articles/","Articles"),("/faq.html","FAQ")]

def head(title,desc,path,ld=None,dark=True):
    desc=H.escape(desc,quote=True); title=H.escape(title,quote=False)
    j="".join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in (ld or []))
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{D}{path}">
<meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#0E1B28">
<meta property="og:type" content="website"><meta property="og:site_name" content="7-Day Screen Reset for Kids"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{D}{path}">
<meta name="twitter:card" content="summary"><link rel="stylesheet" href="/styles.css">{j}</head><body>
<a class="skip" href="#main">Skip to content</a>'''

def header(cur):
    AC=' aria-current="page"'
    links="".join('<a href="'+h+'"'+(AC if h==cur else "")+'>'+t+'</a>' for h,t in NAV)
    return f'''<header class="hd{" dark" if cur!="/" else ""}"><div class="wrap"><a class="logo" href="/"><i></i>7-Day Screen Reset</a>
<input type="checkbox" id="nt" class="nav-t" aria-label="Open menu"><label for="nt" class="burger" aria-hidden="true"><span></span><span></span><span></span></label>
<nav class="nav" aria-label="Main">{links}<a class="cta" href="{BUY}">Get the guide</a></nav></div></header>'''

FOOT=f'''<footer class="ft"><div class="wrap"><div class="cols"><div><h4>7-Day Screen Reset for Kids</h4><p>A gentle plan for parents of children ages 6 to 10, with the exact words for the hard moments.</p></div>
<div><h4>Explore</h4><a href="/guide.html">The guide</a><a href="/articles/">Articles</a><a href="/faq.html">FAQ</a></div>
<div><h4>Legal</h4><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms of sale</a><a href="/legal.html">Seller information</a></div></div>
<p class="fine">This guide is general parenting information and is not medical or psychological advice. If you are worried about your child's health, behavior or development, please talk with your pediatrician or another qualified professional.</p></div></footer>
<div class="sticky" id="sticky"><a class="btn" href="{BUY}">Get the guide</a></div><script src="/site.js" defer></script><script defer src="/_vercel/insights/script.js"></script></body></html>'''

def page(path,title,desc,body,cur,ld=None):
    return head(title,desc,path,ld)+header(cur)+'<main id="main">'+body+'</main>'+FOOT

def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":D+u} for i,(n,u) in enumerate(items)]}

LAMP='''<svg class="scene" viewBox="0 0 600 460" role="img" aria-label="A mother and child reading a book on a sofa by lamplight on a quiet evening">
<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1C3247"/><stop offset="1" stop-color="#2A4560"/></linearGradient>
<radialGradient id="g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFC978" stop-opacity=".95"/><stop offset=".5" stop-color="#F2B35E" stop-opacity=".35"/><stop offset="1" stop-color="#F2B35E" stop-opacity="0"/></radialGradient></defs>
<rect width="600" height="460" fill="url(#w)"/>
<rect x="46" y="48" width="150" height="190" rx="8" fill="#0E1B28"/><rect x="46" y="48" width="150" height="190" rx="8" fill="none" stroke="#3B5A76" stroke-width="7"/><line x1="121" y1="48" x2="121" y2="238" stroke="#3B5A76" stroke-width="5"/><line x1="46" y1="143" x2="196" y2="143" stroke="#3B5A76" stroke-width="5"/>
<circle class="star" cx="76" cy="84" r="2.4" fill="#fff"/><circle class="star" cx="150" cy="70" r="2" fill="#fff"/><circle class="star" cx="98" cy="188" r="2.2" fill="#fff"/><circle class="star" cx="168" cy="196" r="1.8" fill="#fff"/><circle class="star" cx="150" cy="110" r="1.6" fill="#fff"/>
<circle cx="168" cy="96" r="16" fill="#FFF0C8"/><circle cx="175" cy="91" r="14" fill="#0E1B28"/>
<g class="glow"><circle cx="500" cy="190" r="230" fill="url(#g)"/></g>
<rect x="496" y="150" width="8" height="230" fill="#6B523F"/><path d="M466 150 L534 150 L520 104 L480 104 Z" fill="#FFD28A"/><ellipse cx="500" cy="382" rx="34" ry="7" fill="#6B523F"/>
<ellipse cx="300" cy="420" rx="270" ry="26" fill="#0E1B28" opacity=".45"/>
<rect x="104" y="288" width="392" height="124" rx="32" fill="#2B4A63"/><rect x="88" y="268" width="424" height="70" rx="32" fill="#35607F"/>
<path d="M186 392 L186 322 Q186 292 220 292 L276 292 Q310 292 310 322 L310 392 Z" fill="#D98B6A"/><circle cx="248" cy="256" r="32" fill="#E5B896"/><path d="M214 256 Q210 214 252 216 Q292 218 284 262 Q278 234 254 234 Q230 234 226 268 Z" fill="#3E2A20"/>
<path d="M280 308 Q338 318 346 348" stroke="#E5B896" stroke-width="17" fill="none" stroke-linecap="round"/>
<path d="M300 392 L300 340 Q300 318 324 318 L358 318 Q382 318 382 340 L382 392 Z" fill="#9DB8A8"/><circle cx="342" cy="292" r="24" fill="#EBC4A4"/><path d="M319 292 Q315 262 344 264 Q370 266 365 296 Q361 278 344 278 Q326 278 326 300 Z" fill="#6B4630"/>
<circle cx="335" cy="296" r="2" fill="#3E2A20"/><circle cx="350" cy="296" r="2" fill="#3E2A20"/><path d="M336 304 Q342 309 348 304" stroke="#B9604F" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M282 352 L332 341 L382 352 L382 380 L332 372 L282 380 Z" fill="#FFF3DC"/><line x1="332" y1="341" x2="332" y2="372" stroke="#E2CCA8" stroke-width="2"/><path d="M294 358 L322 352 M294 366 L322 360 M342 352 L370 358 M342 360 L370 366" stroke="#D3B98F" stroke-width="2" stroke-linecap="round"/>
<rect x="548" y="344" width="32" height="44" rx="5" fill="#B9604F"/><path d="M564 344 Q542 306 556 284 Q566 316 564 344 Z M564 344 Q586 308 576 282 Q564 316 564 344 Z" fill="#6F9F86"/></svg>'''

NIGHT='''<svg class="scene" viewBox="0 0 600 340" role="img" aria-label="A child sits on the floor in the blue light of a tablet while a parent stands in the doorway">
<rect width="600" height="340" fill="#0A1520"/><rect y="270" width="600" height="70" fill="#101F2D"/><rect x="474" y="46" width="96" height="224" rx="4" fill="#070F17"/><path d="M474 270 L570 270 L570 46 L474 46 Z" fill="none" stroke="#24415A" stroke-width="3"/>
<circle cx="380" cy="228" r="150" fill="#3C8FC4" opacity=".16"/><circle cx="380" cy="228" r="80" fill="#3C8FC4" opacity=".14"/>
<path d="M506 270 L506 150 Q506 120 522 120 Q538 120 538 150 L538 270 Z" fill="#04090E"/><circle cx="522" cy="102" r="17" fill="#04090E"/>
<ellipse cx="300" cy="282" rx="160" ry="14" fill="#070F17" opacity=".7"/><path d="M256 280 Q256 238 294 238 Q332 238 332 280 Z" fill="#26475F"/><circle cx="294" cy="216" r="23" fill="#CF9F82"/><path d="M270 216 Q266 188 294 190 Q322 192 318 220 Q312 204 294 204 Q276 204 276 224 Z" fill="#3E2A20"/>
<path d="M322 262 L380 242 L404 280 L342 298 Z" fill="#D5ECFA"/><path d="M331 264 L376 249 L393 275 L346 288 Z" fill="#7CC0EC"/></svg>'''

def faqs():
    return [
("Will this work for my child?","No plan works the same way for every child, so we don't promise a specific result. The guide gives you a calm structure, the exact words to use, and a plan for the hard days (Day 4 is usually the hardest, and it has its own section). It is written for children ages 6 to 10."),
("Do I have to take screens away completely?","No. This is not a ban. On Day 1 you don't remove anything. The plan changes how screen time ends, what is available in your home, and what your child moves on to next."),
("How much screen time should a 6 to 10 year old have?","Guidelines vary, and pediatric advice for this age tends to focus on protecting sleep, movement, play and family time rather than one fixed number. On Day 6 you and your child build a simple family screen agreement that fits your household."),
("What is the 3-6-9-12 rule for screen time?","It is a framework proposed by French psychiatrist Serge Tisseron in 2008: no screens before age 3, no personal game console before 6, no unsupervised internet before 9, and social networks only after 12. Many parents use it as a reference point. This guide focuses on the practical part: how to move from where you are today to calmer screen habits."),
("What is the 7-7-7 rule?","It is a popular parenting idea: seven minutes of undivided attention with your child at three points in the day, usually morning, after school and bedtime. It is not a formal clinical method, but it is a useful reminder to be present. Day 5 of the plan is built in the same spirit."),
("What format is the guide?","It is a PDF you can download instantly after purchase. Read it on your phone, tablet or computer, or print the checklist, family agreement and emergency script card."),
("Is this a substitute for professional advice?","No. This guide is general parenting information, not medical or psychological advice. If you are worried about your child's health, behavior or development, please talk with your pediatrician or another qualified professional."),
]
FA=faqs()
def faq_html(items): return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items)

ARTS=[
("how-to-stop-screen-time-battles","How to stop screen time battles with a 7-year-old: 6 calm steps","Six calm, practical steps to end the daily screen time fight with a child aged 6 to 10: warnings, transitions, routines and exactly what to say.","The fight rarely starts when you say time's up. Six steps that make the ending calmer."),
("what-to-say-when-screen-time-ends","What to say when your child melts down after screen time: 8 scripts","Eight word-for-word scripts for the moment the tablet goes off: warnings, holding the limit, handling I hate you and reconnecting afterwards.","Word-for-word things to say when you're tired and it's 7pm."),
("3-6-9-12-rule-explained","The 3-6-9-12 rule explained for real families","What the 3-6-9-12 screen rule is, who proposed it, what it does and doesn't say, and how to use it without guilt if your child is already past a stage.","Where the rule comes from, and how to use it without guilt."),
("screen-time-reset-after-winter-break","Screen time reset after winter break: a 3-day plan for ages 6 to 10","A calm 3-day plan to bring screen time back to normal after the holidays, for parents of kids 6 to 10, with word-for-word scripts for the first hard evening.","Holiday rules slipped? Here is a gentle way back before school starts."),
("new-tablet-or-console-for-christmas-first-week-rules","New tablet or console for Christmas? The first-week rules for ages 6 to 10","What to set up before your child opens a new tablet, phone or console: parental controls, a bedtime charging spot, two clear screen windows and what to say on the first night.","Set the rules before the wrapping paper comes off. A calm first-week plan."),
("family-screen-agreement-kids-6-10","Family screen agreement for kids 6 to 10: what to put in it","What to write in a family screen agreement for a child aged 6 to 10, with example wording, a way to build it together, and how to review it after a few weeks.","Rules your child helped write are easier to follow. Here is what to include."),
]
BODY={
ARTS[0][0]:'''<p class="lead">The fight rarely starts when you say "time's up". It starts earlier, with how screen time ends. Here are six steps to try this week with a child between 6 and 10.</p>
<h2>1. Start with the feeling, not the rule</h2><p>Before any limit, say what you see: "It's hard to stop when you're in the middle of something." Children this age cooperate more when they feel understood first. You are not giving in. You are making the limit easier to hear.</p>
<h2>2. Give a warning, and make it concrete</h2><p>"Ten minutes, then five, then done." A visible timer helps, because then the timer ends the session and you don't have to. Announce the warning before the last minute, not during it.</p>
<h2>3. Replace the ending, don't just remove the screen</h2><p>Going from something very stimulating to nothing is hard at any age. Have the next thing ready: a snack, a card game, a walk, helping you cook. A real option beats a bribe.</p>
<h2>4. Make the moment predictable</h2><p>Same time, same place, same routine. "After dinner we do screens, then bath, then book." Kids relax when they know what comes next, and fewer decisions means fewer arguments.</p>
<h2>5. Hold the limit calmly when the storm comes</h2><p>Use short sentences and no lecture: "I know that's hard. Screen time is done for now. I'm right here." Don't negotiate in the middle of a meltdown. Staying calm is the whole job in that minute.</p>
<h2>6. Reconnect afterwards</h2><p>When the storm has passed, offer a hug, a snack or a few quiet minutes together. Repairing the moment matters more than handling it perfectly.</p>
<p>You will not do all six every night. Pick one, try it for three evenings, then add the next.</p>''',
ARTS[1][0]:'''<p class="lead">When a child is melting down, long explanations don't land. Short, warm sentences do. Here are eight you can say almost word for word.</p>
<h2>Before it ends</h2><div class="say">"Ten more minutes, then we turn it off together. I'll set the timer."</div>
<h2>When the feelings arrive</h2><div class="say">"I can see you're really upset right now. That feeling is okay. I'm not going anywhere."</div>
<h2>Holding the limit</h2><div class="say">"The screen time is done for now. I know that's hard to hear. I'm not changing that."</div>
<h2>When they ask for five more minutes</h2><div class="say">"I hear that you want more. The answer is still no for tonight. Tomorrow we'll have our time again."</div>
<h2>Offering something real</h2><div class="say">"When you're ready, I'm going to make popcorn and we could watch one episode together on the big screen. Your choice of show."</div>
<h2>When you hear "I hate you"</h2><div class="say">"You're really angry. I'm still here, and I still love you."</div>
<h2>Reconnecting afterwards</h2><div class="say">"Hey. That was a hard moment. I'm glad it's over. Want to do something together?"</div>
<h2>For you</h2><div class="say">"My job right now is to stay calm, not to win."</div>
<p>Say it once, quietly, then stop talking. The pause does more work than another sentence. Your child is not defying you in that moment. They are overwhelmed and still learning how to switch gears.</p>''',
ARTS[2][0]:'''<p class="lead">If you have searched for screen time rules, you have probably met the 3-6-9-12 rule. Here is where it comes from and how to use it without guilt.</p>
<h2>What the rule says</h2><p>French psychiatrist Serge Tisseron proposed it in 2008 as a simple set of landmarks: no screens before age 3, no personal game console before 6, no unsupervised internet before 9, and social networks only after 12.</p>
<h2>What it is, and what it is not</h2><p>It is a framework to think with, not a medical rule or a law. Pediatric guidance for school-age children tends to focus less on fixed ages and more on protecting sleep, movement, play and family time. Treat the numbers as a reference point and your own child as the real guide.</p>
<h2>What if your child is already past a stage?</h2><p>Most parents of 6 to 10 year olds are. That is normal, and it is not too late. The useful question is not "what did we miss?" but "what can we change this week?"</p>
<h2>How to use it with a 6 to 10 year old</h2><ul><li>Keep devices in shared spaces, and out of bedrooms at night.</li><li>Stay close when your child is online. Watch or play together sometimes.</li><li>Decide together on a few clear times that are screen-free, like meals and the hour before bed.</li><li>Plan what comes after screens, so the ending isn't a cliff.</li></ul>
<p>The framework tells you where to aim. It doesn't tell you how to get there on a tired Tuesday evening. That is what a step-by-step plan is for.</p>'''}

BODY["screen-time-reset-after-winter-break"]='''<p class="lead">School is out, the days have no shape, and the tablet has quietly become part of every hour. If that is your house this week, nothing has gone wrong. Here is a gentle 3-day plan to bring screen time back to normal before school starts again.</p>
<h2>Why holidays loosen everything</h2><p>Without school there is no built-in routine, and parents are tired and often working or hosting. Screens fill the gaps because they are easy. Many families notice the same thing: screen time creeps up over the break, and the first evenings back to routine are the hardest. That is a normal pattern, not a failure.</p>
<h2>Before day 1: pick the date and say it out loud</h2><p>Choose the day you want normal rules back, ideally the weekend before school. Start the reset three days earlier. Tell your child at a calm moment, not in the middle of a game: "On Friday we start our school-week routine again. For the next three days we will get ready for it together."</p>
<h2>Day 1: agree on two screen windows</h2><p>Do not remove everything on the first day. Decide together on two clear windows, for example one in the afternoon and one after dinner, and write them where everyone can see. Devices charge outside the bedroom overnight. A visible timer helps, because then the timer ends the session and you do not have to.</p>
<div class="say">"Starting today, screens are for after lunch and after dinner. I will set the timer, and we turn it off together."</div>
<h2>Day 2: fill the gap before it appears</h2><p>The hard part is not the rule, it is the empty space afterwards. Make a short list with your child of things to do when the screen goes off: a card game, drawing, helping cook, a walk, building something. Pick one for the first window and do it together. A real option beats a bribe.</p>
<div class="say">"When the timer ends we are going outside for ten minutes, then you choose a game."</div>
<h2>Day 3: bring back the school-night rhythm</h2><p>Move bedtime and wake-up back toward school times, and keep screens off for the last stretch before bed. Rehearse the morning too: clothes, breakfast, bag. Tell your child what tomorrow looks like so nothing feels like a surprise.</p>
<h2>When the first evening goes badly</h2><p>It may. Say the limit once, kindly, then stop explaining. Acknowledge the feeling, hold the limit, and reconnect afterwards.</p>
<div class="say">"I know it is hard to stop. The screen is done for now. I am right here."</div>
<p>If it still ends in tears, that does not mean the plan failed. Keep the same time, the same place and the same words tomorrow. Predictable beats perfect.</p>
<h2>Keep it going</h2><p>After the three days, review with your child what worked and what felt hard, and adjust one thing. If you want a longer plan with a full set of scripts, a guide for the hard days and a family screen agreement to fill in together, the 7-Day Screen Reset covers that step by step.</p>'''

BODY["new-tablet-or-console-for-christmas-first-week-rules"]='''<p class="lead">A new tablet, phone or console is exciting, and the first days decide a lot about how it fits into your home. The good news: you can set the rules before your child unwraps it, and a few small choices make the first week much calmer.</p>
<h2>Before it is unwrapped: five minutes of setup</h2><p>If you can, switch the device on and set it up yourself first. The American Academy of Pediatrics suggests a few things for new devices: turn on parental controls that fit your child's age, use the built-in nighttime restrictions (Apple calls it Downtime) so the device does not get in the way of sleep, set time limits and reminders with the tools already on the device or an app like Google Family Link, and review each app's privacy settings together.</p>
<p>Common Sense Media adds a point that works well with this age group: let your child help with setup. The article notes kids often solve tech problems faster, and setup is a natural moment to talk about how the device will be used.</p>
<h2>Decide where it sleeps</h2><p>Pick the charging spot now, ideally outside the bedroom, and show your child. It is much easier to start with this rule than to introduce it after a month of bedroom use.</p>
<div class="say">"This is where the tablet lives at night. It charges here, and in the morning it is waiting for you."</div>
<h2>Day 1: say the plan before the excitement peaks</h2><p>Children this age can hear a plan if it is short and comes before the fun starts. Name two things: when the device is used, and how it ends.</p>
<div class="say">"You can play after lunch and after dinner. I will set the timer, and we turn it off together. Tonight is a special day, so we can play a bit longer, and then we go back to our normal plan tomorrow."</div>
<p>Notice that this gives the first day some room. Most children cannot put down something brand new, so a small exception on day one is kinder than a fight over it.</p>
<h2>Days 2 to 4: keep the same windows</h2><p>This is where it gets hard. The newness is still strong, and so is the pushback. Keep the same two windows, the same timer, the same words. Predictable matters more than perfect.</p>
<ul><li>Give a warning: "Ten minutes, then five, then done."</li><li>Have the next thing ready: a snack, a card game, ten minutes outside.</li><li>Do not negotiate in the middle of a meltdown. Say it once, kindly, and stay close.</li></ul>
<div class="say">"I know it is hard to stop something this fun. The screen is done for now. I am right here."</div>
<h2>Make the family share the rules</h2><p>Common Sense Media suggests applying the same limits to the adults and keeping a device-free dinner, for example by putting phones and tablets in a basket until the dishes are done. Children notice when the rule is for everyone. It also keeps the new device from feeling like a punishment.</p>
<h2>Play it together once</h2><p>Spend ten minutes in the first few days playing or exploring with your child. You learn what they are actually doing on it, and it is easier to talk about limits with someone you have just had fun with. Browsing the app store together, rather than leaving them to it, is a good way to start.</p>
<h2>Check in after a week</h2><p>At the end of the first week, ask two questions at a calm moment: "What is going well? What feels hard?" Change one thing, not five. The AAP also recommends checking in regularly rather than setting rules once and leaving them.</p>
<h2>If it is already out of hand</h2><p>If the device has been in use for days and the evenings are already difficult, nothing is lost. Pick one window to tighten first, usually the one before bed, and build from there. A three-day reset after the holidays is covered in our <a href="/articles/screen-time-reset-after-winter-break.html">winter break plan</a>.</p>
<p>This is general guidance and not medical advice. Every child and family is different, and no plan works the same way for everyone.</p>
<p>If you would like the whole sequence laid out day by day, with word-for-word scripts for the hard moments and a family agreement to fill in with your child, the <a href="/guide.html">7-Day Screen Reset</a> covers it.</p>
<p class="disc">Sources read for this article: <a href="https://www.healthychildren.org/English/family-life/Media/Pages/tech-gift-guide-tips-for-parents-introducing-new-technology-at-home.aspx">AAP, HealthyChildren.org: tech gift guide</a>; <a href="https://www.commonsensemedia.org/blog/how-plugged-in-families-can-have-a-device-freeish-holiday">Common Sense Media: device-free(ish) holiday</a>.</p>'''

BODY["family-screen-agreement-kids-6-10"]='''<p class="lead">A family screen agreement is a short, written set of rules that your child helps to create. It is not a magic fix, but many parents find that children aged 6 to 10 push back less on rules they helped make. Here is what to put in one and how to build it in about twenty minutes.</p>
<h2>Why write it down at all</h2><p>When a rule only lives in your head, it changes with your mood, and children feel that. A written agreement, stuck on the fridge, becomes the thing everyone points at, so you do not have to be the bad guy at 7pm. The American Academy of Pediatrics offers a free Family Media Plan tool for the same reason: it is a way to set the priorities that matter to your family and to revisit them as your child grows.</p>
<h2>What to put in it: six simple parts</h2>
<h3>1. Screen-free times and places</h3><p>The AAP's guidance on family media plans gives common examples: the dinner table, homework time, and the time before bed. Choose two or three, not ten.</p>
<div class="say">"Dinner is screen-free for everyone, including me. Devices sleep in the kitchen, not in bedrooms."</div>
<h3>2. When screens are allowed</h3><p>Name the windows, such as after school for 30 minutes and after dinner. Your numbers will depend on your child and your home. There is no single magic figure, and current pediatric guidance puts more weight on quality, context and conversation than on a fixed number of minutes.</p>
<h3>3. How it ends</h3><p>Write the ending into the agreement: a timer, a warning, and what comes next. "When the timer rings we turn it off together, then we do something else." Agreeing on this when everyone is calm is the whole point.</p>
<h3>4. What is okay to watch and play</h3><p>The AAP suggests choosing apps and shows that teach, inspire creativity or connect people, avoiding age-inappropriate content, and turning off autoplay and notifications, which are designed to keep children watching. Ask your child to pick a few favourites they are allowed to use.</p>
<h3>5. What parents promise</h3><p>Include one or two promises from you, for example no phone at dinner and putting your device away when your child talks to you. Children take rules more seriously when adults follow them too.</p>
<h3>6. When you will look at it again</h3><p>Pick a date, usually in two to four weeks, to review. The AAP recommends revisiting a plan at the start of a school year or during breaks and updating it as your child grows.</p>
<h2>How to build it with your child</h2><ol><li>Choose a calm moment, not right after a screen fight. A weekend morning works well.</li><li>Start with a question: "What do you like most about your screen time? What would make evenings better for all of us?"</li><li>Let your child suggest one or two rules. They are often stricter than you expect.</li><li>Write it in plain words, short and positive: "We eat together without screens", not "No screens at dinner or else".</li><li>Everyone signs it, including you. Put it where everyone sees it.</li></ol>
<h2>What if they break it</h2><p>Expect it. Treat the first weeks as practice. Point to the paper, not to your child: "Let us check what we wrote." Say it once, calmly, and keep the same words the next day. If one rule keeps failing, change the rule at the review, rather than adding punishments.</p>
<div class="say">"Our agreement says screens go off at the timer. I know it is hard. Let us look at it together, and tomorrow we try again."</div>
<h2>A short starter you can copy</h2><ul><li>Screens are for after school and after dinner, with a timer.</li><li>Dinner and bedtime are screen-free for the whole family.</li><li>Devices sleep in the kitchen.</li><li>When the timer ends, we turn it off together and do something else.</li><li>We look at this agreement again on [date].</li></ul>
<p>This is general parenting information, not medical advice. Adjust it to your child and your home.</p>
<p>The 7-Day Screen Reset includes a printable Family Screen Agreement and builds it on Day 6, after the earlier days have made the new routine feel normal. You can see everything in the <a href="/guide.html">guide</a>.</p>
<p class="disc">Sources read for this article: <a href="https://www.healthychildren.org/English/family-life/media/Pages/How-to-Make-a-Family-Media-Use-Plan.aspx">AAP, HealthyChildren.org: How to Make a Family Media Use Plan</a>; <a href="https://www.healthychildren.org/English/family-life/Media/Pages/helping-kids-thrive-in-a-digital-world-AAP-Policy-Explained.aspx">AAP policy explained</a>.</p>'''

def article(slug,title,desc,blurb):
    path=f"/articles/{slug}.html"
    ld=[{"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"datePublished":LM,"dateModified":LM,"mainEntityOfPage":D+path,"author":{"@type":"Organization","name":"7-Day Screen Reset for Kids"},"publisher":{"@type":"Organization","name":"7-Day Screen Reset for Kids","url":D}},crumbs([("Home","/"),("Articles","/articles/"),(title,path)])]
    body=f'''<div class="page-h"><div class="wrap narrow"><div class="crumbs"><a href="/">Home</a> / <a href="/articles/">Articles</a></div><h1 style="font-size:clamp(32px,6vw,52px)">{title}</h1><p>{blurb}</p></div></div>
<section class="inner"><div class="wrap narrow prose">{BODY[slug]}
<div class="cta-box"><h3>Want the whole plan?</h3><p>The 7-Day Screen Reset gives you one clear step a day, word-for-word scripts, and a plan for the hard days.</p><a class="btn" href="/guide.html">See what's inside</a></div>
<p class="disc">General parenting information, not medical or psychological advice. If you have concerns about your child's health, behavior or development, speak with a qualified professional.</p></div></section>'''
    return path,page(path,title+" | 7-Day Screen Reset",desc,body,"/articles/",ld)

files={}
# HOME
home_ld=[{"@context":"https://schema.org","@type":"WebSite","name":"7-Day Screen Reset for Kids","url":D+"/"},{"@context":"https://schema.org","@type":"Organization","name":"7-Day Screen Reset for Kids","url":D+"/"}]
def mk(lst): return "".join(f'<a class="card" href="/articles/{s}.html"><h3>{t}</h3><p>{b}</p><span class="more">Read the article</span></a>' for s,t,d,b in lst)
cards=mk(ARTS[::-1][:3]); cards_all=mk(ARTS[::-1])
SCENE='''<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D0C10"/><stop offset=".42" stop-color="#6B2A2A"/><stop offset=".7" stop-color="#D4663A"/><stop offset="1" stop-color="#F6B36A"/></linearGradient><radialGradient id="sg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE2B0" stop-opacity=".95"/><stop offset=".4" stop-color="#F2A65A" stop-opacity=".4"/><stop offset="1" stop-color="#F2A65A" stop-opacity="0"/></radialGradient></defs>
<rect width="1600" height="900" fill="url(#sk)"/>
<circle class="star" cx="180" cy="110" r="2.4" fill="#fff"/><circle class="star" cx="420" cy="70" r="1.8" fill="#fff"/><circle class="star" cx="760" cy="130" r="2" fill="#fff"/><circle class="star" cx="1180" cy="90" r="2.2" fill="#fff"/><circle class="star" cx="1420" cy="160" r="1.8" fill="#fff"/><circle class="star" cx="620" cy="60" r="1.6" fill="#fff"/>
<g class="sun"><circle cx="900" cy="600" r="420" fill="url(#sg)"/><circle cx="900" cy="600" r="104" fill="#FFE0AE"/></g>
<path d="M0 640 Q300 560 620 636 T1220 616 T1600 596 V900 H0Z" fill="#6A2E28" opacity=".9"/>
<path d="M0 724 Q420 640 820 724 T1600 692 V900 H0Z" fill="#3E1B18"/>
<path d="M0 810 Q520 744 1020 810 T1600 786 V900 H0Z" fill="#1E0E0C"/>
<g><rect x="676" y="716" width="104" height="58" fill="#150A08"/><polygon points="662,718 728,672 794,718" fill="#150A08"/><rect class="lampwin" x="708" y="738" width="20" height="22" fill="#FFC978"/><circle class="lampwin" cx="718" cy="749" r="46" fill="url(#sg)"/></g>
</svg>'''
home=f'''<section class="panel hero"><div class="bg">{SCENE}</div><div class="wrap"><h1><span class="ln"><span>Dinner is ready.</span></span><span class="ln"><span>You have called five times.</span></span><span class="ln"><span>They still do not look up.</span></span></h1>
<p class="lead">You know what comes next. You say "tablet off", and the evening falls apart. If this is your house too, you are not alone, and you are not doing it wrong.</p>
<div class="acts"><a class="btn" href="#problem">Read the story</a></div></div><a class="scroll" href="#problem" aria-label="Scroll down"></a></section>
<section class="panel p2" id="problem"><div class="bg"><video autoplay muted loop playsinline preload="metadata" poster="/media/evening-poster.jpg" aria-hidden="true"><source src="/media/evening.mp4" type="video/mp4"></video></div><div class="wrap"><p class="kicker">Sound familiar?</p><h2>You know this evening.</h2>
<ul class="quotes"><li>You call their name five times. They do not even look up.</li><li>"Five more minutes" becomes an hour, and you are the one who has to end it.</li><li>The tablet goes off and the screaming starts. Every single time.</li><li>Afterwards you feel worn out and guilty, and wonder if you are doing something wrong.</li></ul>
<p class="pull">You are not doing it wrong. Your child does not need another rule. They need a gentle reset.</p></div></section>
<section class="panel p3"><div class="wrap"><p class="kicker">The plan</p><h2>Seven days. One clear step each.</h2>
<ol class="days"><li><b>The Honest Conversation</b><span>Start together, without blame.</span></li><li><b>The Environment Shift</b><span>Make real life easier to reach than the screen.</span></li><li><b>The Replacement Ritual</b><span>One simple routine for the hardest time of day.</span></li><li><b>The Hard Day</b><span>Hold steady with warmth when pushback peaks.</span></li><li><b>Reconnection Day</b><span>Rebuild the closeness that screens crowd out.</span></li><li><b>Giving Them Ownership</b><span>Create your family screen agreement together.</span></li><li><b>The New Normal</b><span>Celebrate, and keep it going.</span></li></ol></div></section>
<section class="panel p4"><div class="bg"><img src="/media/boy-window.jpg" alt="A boy stands by a sunlit window looking at a phone" width="726" height="487" loading="lazy"></div><div class="wrap two"><div><p class="kicker">A story from inside the guide</p><h2>The night everything cracked</h2>
<p>A Tuesday in October. Camila had just finished a long shift. Her daughter Sofia, eight, had been on the tablet for almost three hours.</p>
<p>"Sofia. Dinner. Now." Then a full, raw scream, like something was being torn away from her. Camila gave the tablet back. They ate dinner in silence.</p>
<p>Later, she cried at the kitchen table. Not because her daughter had been cruel, but because she did not recognise her family.</p>
<p>Three weeks later, Sofia was outside with the neighbours' kids at 5pm, completely unprompted.</p>
<p class="note">An illustrative family story from the guide, not a customer review.</p></div>
<div><p class="kicker">Two scripts from Day 4</p><div class="say">"I can see you are really upset right now. That feeling is okay. I am not going anywhere."</div><div class="say">"The screen time is done for now. I know that is hard to hear. I am not changing that."</div></div></div></section>
<section class="panel p5"><div class="wrap"><p class="kicker">From the journal</p><h2>Calm, practical reading</h2><div class="cards" style="margin-top:30px">{cards}</div></div></section>
<section class="panel p6"><div class="bg"><img src="/media/family.jpg" alt="A mother, father and daughter lying on the floor, smiling" width="900" height="1012" loading="lazy"></div><div class="wrap narrow" style="text-align:center"><p class="kicker">7-Day Screen Reset for Kids</p><h2>Start tonight.</h2><div class="price">$9.99</div><p style="margin:0 auto 26px">One-time payment. Instant PDF download. Plus 3 printable bonus pages.</p><a class="btn" href="{BUY}">Get the guide</a><p style="margin:26px auto 0"><a href="/faq.html">Questions? Read the FAQ</a></p></div></section>'''
files["index.html"]=page("/","Reduce Screen Time for Kids: 7-Day Screen Reset (Ages 6–10)","A gentle 7-day plan to end screen time battles with kids ages 6–10. Exact scripts, a meltdown guide and printable tools. Instant PDF download, $9.99.",home,"/",home_ld)

# GUIDE
prod={"@context":"https://schema.org","@type":"Product","name":"7-Day Screen Reset for Kids (Ages 6–10)","description":"A gentle, day-by-day PDF plan for parents of children ages 6–10 to reduce screen time battles, with word-for-word scripts, a meltdown guide and printable tools.","brand":{"@type":"Brand","name":"7-Day Screen Reset for Kids"},"offers":{"@type":"Offer","url":D+"/guide.html","price":"9.99","priceCurrency":"USD","availability":"https://schema.org/InStock"}}
guide=f'''<div class="page-h"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / The guide</div><h1 style="font-size:clamp(34px,6.4vw,58px)">The 7-Day Screen Reset for Kids</h1><p class="lead">A calm, day-by-day plan for children ages 6 to 10. A 33-page PDF you read in an evening and use for a week.</p><a class="btn" href="{BUY}">Get the guide, $9.99</a></div></div>
<section class="inner"><div class="wrap"><img class="photo" src="/media/child-phone.jpg" alt="A child holding a phone with both hands" width="720" height="877" loading="lazy"></div></section>\n<section class="inner"><div class="wrap two"><div><p class="kicker">Everything you get</p><h2>What's inside</h2><ul class="list"><li><b>The 7-day plan.</b> Each day has an objective, what not to do, what to do step by step, and one action for today.</li><li><b>Word-for-word scripts.</b> The exact things to say, so you're not improvising when you're exhausted.</li><li><b>The meltdown guide.</b> What to do, what to avoid, and calming words when a tantrum hits.</li><li><b>Plain-language explanations.</b> Why kids react this way, without jargon.</li><li><b>Common mistakes for each day.</b> Spot them before they cost you a good evening.</li><li><b>A long-term strategy.</b> How to keep the calm, and what to do if old habits creep back.</li></ul></div>
<div><p class="kicker">Included free</p><h2>Three printable bonus pages</h2><ul class="list"><li><b>Emergency Script Card.</b> One page of calming words for the hardest moments.</li><li><b>Family Screen Agreement.</b> Fill in and sign together with your child.</li><li><b>7-Day Checklist.</b> Tick off each day and see your progress.</li></ul></div></div></section>
<section class="inner dark"><div class="wrap"><div class="sec-h"><p class="kicker">The seven days</p><h2>One clear step each day</h2></div><ol class="days"><li><b>The Honest Conversation</b><span>Start together, without blame.</span></li><li><b>The Environment Shift</b><span>Make real life easier to reach than the screen.</span></li><li><b>The Replacement Ritual</b><span>One simple routine for the hardest time of day.</span></li><li><b>The Hard Day</b><span>Hold steady with warmth when pushback peaks.</span></li><li><b>Reconnection Day</b><span>Rebuild the closeness that screens crowd out.</span></li><li><b>Giving Them Ownership</b><span>Create your family screen agreement together.</span></li><li><b>The New Normal</b><span>Celebrate, and keep it going.</span></li></ol></div></section>
<section class="inner"><div class="wrap two"><div><h2>Who it's for</h2><ul class="list"><li>Parents of children ages 6 to 10.</li><li>Families with daily fights when the tablet, phone or console goes off.</li><li>Parents who want a calm plan, not a ban.</li></ul></div><div><h2>Who it's not for</h2><ul class="list"><li>Parents looking for medical or psychological treatment. This is general parenting information.</li><li>Anyone who wants a guaranteed result. No plan works the same way for every child.</li></ul></div></div></section>
<section class="inner dark"><div class="wrap narrow"><div class="offer"><p style="margin:0;color:#C3D0DB">7-Day Screen Reset for Kids</p><div class="price">$9.99</div><p style="margin:0 auto 22px;color:#C3D0DB">One-time payment. Instant PDF download. No subscription.</p><a class="btn" href="{BUY}">Get the guide</a></div></div></section>'''
files["guide.html"]=page("/guide.html","The 7-Day Screen Reset for Kids: What's Inside | Ages 6–10","See what's inside the 7-Day Screen Reset for Kids: a 33-page PDF with a day-by-day plan, word-for-word scripts, a meltdown guide and 3 printable bonus pages. $9.99.",guide,"/guide.html",[prod,crumbs([("Home","/"),("The guide","/guide.html")])])

# FAQ
fld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FA]}
files["faq.html"]=page("/faq.html","Screen Time for Kids: Your Questions Answered | 7-Day Screen Reset","Answers to common questions about screen time for kids ages 6–10: how much is right, the 3-6-9-12 rule, the 7-7-7 rule, and how the guide works.",f'''<div class="page-h"><div class="wrap narrow"><div class="crumbs"><a href="/">Home</a> / FAQ</div><h1 style="font-size:clamp(34px,6vw,54px)">Questions parents ask</h1></div></div><section class="inner"><div class="wrap narrow">{faq_html(FA)}<p style="margin-top:34px"><a class="btn" href="{BUY}">Get the guide, $9.99</a></p></div></section>''',"/faq.html",[fld,crumbs([("Home","/"),("FAQ","/faq.html")])])

# ARTICLES
files["articles/index.html"]=page("/articles/","Articles on Screen Time for Kids | 7-Day Screen Reset","Calm, practical articles for parents of kids ages 6–10: how to stop screen time battles, what to say when the tablet goes off, and the 3-6-9-12 rule.",f'''<div class="page-h"><div class="wrap"><div class="crumbs"><a href="/">Home</a> / Articles</div><h1 style="font-size:clamp(34px,6vw,54px)">Articles</h1><p class="lead">Calm, practical reading for parents of children ages 6 to 10.</p></div></div><section class="inner"><div class="wrap"><div class="cards">{cards_all}</div></div></section>''',"/articles/",[crumbs([("Home","/"),("Articles","/articles/")])])
for a in ARTS:
    p,h=article(*a); files[p.lstrip("/")]=h

# LEGAL (templates, user must fill)
def legal(path,title,inner):
    return page(path,title+" | 7-Day Screen Reset","",f'<div class="page-h"><div class="wrap narrow"><h1 style="font-size:clamp(32px,6vw,48px)">{title}</h1></div></div><section class="inner"><div class="wrap narrow prose">{inner}</div></section>',"")
files["privacy.html"]=legal("/privacy.html","Privacy Policy",'<p class="todo"><b>Template:</b> fill in every [BRACKETED] item, delete this box, and have the text checked by a qualified person before relying on it.</p><p>Last updated: [DATE]</p><h2>Who is responsible</h2><p>[SELLER / COMPANY NAME], [ADDRESS], [COUNTRY]. Contact: [EMAIL].</p><h2>What this website collects</h2><p>This website does not use accounts, contact forms or advertising cookies. We use Vercel Web Analytics to count page views and visitors. It is designed to work without cookies and does not track you across other websites. [CHECK THIS WORDING AGAINST VERCEL DOCUMENTATION BEFORE RELYING ON IT.] Like any website, our hosting provider (Vercel Inc.) processes technical data such as your IP address and browser type in server logs so the site can be delivered and kept secure.</p><h2>Purchases</h2><p>When you buy, the payment is handled by Stripe. They collect the data needed to process your payment and deliver the download (such as name, email and payment details). We receive the information needed to fulfil your order, such as your email address and purchase details. We do not see or store your full card details.</p><h2>Why we use your data</h2><p>To deliver your purchase, provide support, meet legal and tax obligations, and keep the website secure. [ADD ANY EMAIL MARKETING PURPOSE ONLY IF YOU REALLY SEND IT, WITH A WAY TO UNSUBSCRIBE.]</p><h2>Your rights</h2><p>Depending on where you live, you may have the right to access, correct or delete your personal data, to object to or restrict processing, and to complain to your data protection authority. Contact us at [EMAIL].</p>')
files["terms.html"]=legal("/terms.html","Terms of Sale",'<p class="todo"><b>Template:</b> fill in every [BRACKETED] item, delete this box, and have the text checked by a qualified person before relying on it.</p><p>Last updated: [DATE]</p><h2>The product</h2><p>"7-Day Screen Reset for Kids (Ages 6–10)" is a digital guide delivered as a PDF download, including printable bonus pages. It is delivered electronically right after payment.</p><h2>Personal use</h2><p>Your purchase gives you a personal, non-transferable licence to use the guide within your own household. Please do not copy, resell, share or publish it.</p><h2>Refunds and withdrawal</h2><p>[WRITE YOUR REFUND POLICY HERE. For digital downloads in the EU, the legal right of withdrawal can end once you agree to immediate delivery. Check with a qualified person what applies to you.]</p><h2>Not professional advice</h2><p>The guide is general parenting information. It is not medical, psychological or other professional advice and does not replace it.</p><h2>No guaranteed results</h2><p>Every child and family is different. We do not guarantee any specific outcome.</p><h2>Contact</h2><p>[EMAIL]</p>')
files["legal.html"]=legal("/legal.html","Seller Information",'<p class="todo"><b>Template:</b> fill in the details of the entity that actually receives the payments, then delete this box. Check with an accountant or lawyer what must appear here.</p><p>[LEGAL NAME OF SELLER / COMPANY]<br>[STREET AND NUMBER]<br>[POSTCODE, CITY, COUNTRY]<br>Email: [EMAIL]<br>[COMPANY REGISTRATION NUMBER, IF ANY]<br>[VAT ID, IF ANY]</p>')
files["404.html"]=page("/404.html","Page not found | 7-Day Screen Reset","",'<div class="page-h"><div class="wrap narrow"><h1>That page is not here</h1><p class="lead">Try the home page or the articles.</p><a class="btn" href="/">Go home</a></div></div>',"")
for f in ("privacy.html","terms.html","legal.html","404.html"):
    files[f]=files[f].replace('<meta name="robots" content="index,follow,max-image-preview:large">','<meta name="robots" content="noindex,follow">') if f=="404.html" else files[f]
urls=["/","/guide.html","/faq.html","/articles/"]+[f"/articles/{a[0]}.html" for a in ARTS]+["/privacy.html","/terms.html","/legal.html"]
files["sitemap.xml"]='<?xml version="1.0" encoding="UTF-8"?>'+NL+'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{D}{u}</loc><lastmod>{LM}</lastmod></url>" for u in urls)+"</urlset>"+NL
files["robots.txt"]="User-agent: *"+NL+"Allow: /"+NL+NL+"Sitemap: "+D+"/sitemap.xml"+NL
import shutil
if os.path.isdir("media"): shutil.copytree("media",os.path.join("dist","media"),dirs_exist_ok=True)
os.makedirs("dist",exist_ok=True)
for k,v in files.items():
    k=os.path.join("dist",k); os.makedirs(os.path.dirname(k),exist_ok=True); open(k,"w",encoding="utf-8").write(v)
for f in ("styles.css","site.js"): shutil.copy(f,os.path.join("dist",f))
print({k:len(v) for k,v in files.items()})
