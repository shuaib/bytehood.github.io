#!/usr/bin/env python3
"""Builds the Swingbell guides at /swingbell/guides/ from the content below.

Run it from anywhere: python3 _tools/build_guides.py
It writes swingbell/guides/index.html and one folder per guide, and prints the sitemap entries.
Jekyll skips folders starting with an underscore, so this script is not published.
"""
import html
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "swingbell" / "guides"
BASE = "https://bytehood.com"
STORE = "https://apps.apple.com/app/id6846719602"
UPDATED = "2026-12-24"
UPDATED_TEXT = "24 December 2026"

GUIDES = []


def guide(slug, title, description, kind, minutes, body, faq=()):
    GUIDES.append(dict(slug=slug, title=title, description=description, kind=kind,
                       minutes=minutes, body=body.strip(), faq=list(faq)))


# ---------------------------------------------------------------------------
# Kettlebell guides
# ---------------------------------------------------------------------------

guide(
    "10000-kettlebell-swing-challenge",
    "The 10,000 Kettlebell Swing Challenge: The Complete Guide",
    "What the 10,000 kettlebell swing challenge is, how the classic plan works, how to schedule your 20 workouts, what weight to use and how to recover.",
    "Kettlebell guide", 8,
    """
<p class="intro">Ten thousand swings sounds like a lot. Broken into short, steady workouts, it becomes one of the simplest strength challenges you can do with a single kettlebell. Here's how it works and how to get through it.</p>

<h2>What is the 10,000 swing challenge?</h2>
<p>The challenge was popularised by strength coach Dan John. The idea is simple: complete 10,000 kettlebell swings over roughly four weeks. In the classic version that means <strong>20 workouts of 500 swings</strong>, usually four or five days a week.</p>
<p>People take it on because it is easy to understand, needs almost no equipment, and works the whole back of the body: glutes, hamstrings and back, plus grip and core. Many people also use it to build the habit of training regularly.</p>

<h2>How a 500-swing workout is structured</h2>
<p>Nobody swings 500 in a row. The classic approach breaks each workout into a repeating ladder of small sets, with rest between them. A common pattern is:</p>
<ol>
  <li><strong>10 swings</strong>, rest</li>
  <li><strong>15 swings</strong>, rest</li>
  <li><strong>25 swings</strong>, rest</li>
  <li><strong>50 swings</strong>, rest</li>
</ol>
<p>That is 100 swings per round. Do five rounds and you have 500. The original plan also adds a light strength move during the rests, such as a goblet squat, press or chin-up, but many people simply rest and keep the challenge to swings alone.</p>

<h2>A sample four-week schedule</h2>
<p>Most people choose a schedule like one of these:</p>
<table>
  <thead><tr><th>Days a week</th><th>Swings per workout</th><th>Workouts</th><th>About how long</th></tr></thead>
  <tbody>
    <tr><td>5</td><td>500</td><td>20</td><td>4 weeks</td></tr>
    <tr><td>4</td><td>500</td><td>20</td><td>5 weeks</td></tr>
    <tr><td>3</td><td>300</td><td>34</td><td>about 11 weeks</td></tr>
  </tbody>
</table>
<p>There is no prize for rushing. If 500 swings a session is too much right now, a smaller workout on a longer timeline is still 10,000 swings.</p>

<h2>What weight should you use?</h2>
<p>Choose a kettlebell you can swing with good form for a set of 25 to 50, while feeling challenged by the end of the workout. A figure often quoted for the classic challenge is 24 kg for men and 16 kg for women, but that assumes experience. If you're new to swings, start lighter. There's more on choosing in our <a href="/swingbell/guides/what-size-kettlebell/">kettlebell weight guide</a>.</p>

<h2>Recovery: what to expect</h2>
<ul>
  <li><strong>Your hands.</strong> Calluses can tear with high volume. Keep them filed down, use chalk if your grip slips, and stop a set if the skin starts to sting.</li>
  <li><strong>Your hamstrings and glutes.</strong> Expect soreness in the first week. It usually eases as your body adapts.</li>
  <li><strong>Sleep and food.</strong> Twenty workouts in a month is real training volume. Eat enough and sleep well.</li>
  <li><strong>Rest days.</strong> Take them. Missing a day is not failing the challenge; the total still counts.</li>
</ul>

<h2>How to keep count without losing your mind</h2>
<p>The hardest part of the challenge isn't the swings, it's the counting. Five rounds, four sets each, twenty workouts: it's easy to lose track of which set you're on, how long you've rested and how many you have left in total.</p>
<p>That is what <a href="/swingbell/">Swingbell</a> was built for. It shows you exactly how many swings to do next in big numbers, starts your rest timer when you tap, and keeps a running total towards 10,000 with a finish date that adjusts if you miss a day. See <a href="/swingbell/guides/track-10000-swings-with-swingbell/">how to track the challenge with Swingbell</a>.</p>

<h2>Before you start</h2>
<p>Learn the swing properly first. A good hip hinge protects your back over thousands of repetitions. Our <a href="/swingbell/guides/how-to-do-a-kettlebell-swing/">step-by-step swing guide</a> and <a href="/swingbell/guides/kettlebell-swing-mistakes/">common mistakes</a> are worth reading before day one. If you have a heart, back or other health condition, talk to a doctor first.</p>
""",
    faq=[
        ("How long does the 10,000 swing challenge take?", "The classic plan takes about four weeks: 20 workouts of 500 swings, five days a week. Training four days a week takes about five weeks, and smaller workouts take longer. The total is what matters."),
        ("How many swings a day is the 10,000 swing challenge?", "Usually 500 per workout, done as five rounds of 10, 15, 25 and 50 swings with rest in between. You don't swing every day: rest days are part of the plan."),
        ("Can beginners do the 10,000 swing challenge?", "Yes, if they learn the swing first and choose a lighter kettlebell and smaller workouts, such as 200 or 300 swings. It simply takes longer."),
        ("Do I have to do it in 30 days?", "No. The four-week version is the classic one, but 10,000 swings over six or ten weeks is still 10,000 swings. Missing a day doesn't reset anything."),
    ],
)

guide(
    "how-to-do-a-kettlebell-swing",
    "How to Do a Kettlebell Swing: Step-by-Step Form Guide",
    "Learn the two-handed kettlebell swing step by step: the setup, the hike, the hip snap and the float, with cues for safe and powerful swings.",
    "Kettlebell guide", 6,
    """
<p class="intro">The kettlebell swing is a hip hinge, not a squat and not a front raise. Your hips do the work; your arms are just ropes. Get this right and you can swing thousands of times safely.</p>

<h2>What you need</h2>
<p>A kettlebell, flat ground with space in front and behind you, and flat shoes or bare feet. Squishy running shoes make it harder to stay balanced.</p>

<h2>1. Set up</h2>
<ul>
  <li>Stand with your feet a little wider than your hips.</li>
  <li>Place the kettlebell on the floor about a foot (30 cm) in front of you.</li>
  <li>Push your hips back, keeping your back flat and your shins nearly vertical, and grab the handle with both hands.</li>
  <li>Tilt the bell towards you so the handle points at you. Your shoulders should be above your hips, and your hips above your knees.</li>
</ul>

<h2>2. Hike the bell back</h2>
<p>Like a football snap, hike the kettlebell back between your legs, high up near your groin. Your forearms should touch your inner thighs. This loads your hamstrings and glutes like a spring.</p>

<h2>3. Snap your hips forward</h2>
<p>Drive your hips forward hard and stand up tall. Squeeze your glutes and brace your stomach at the top, as if you were about to be punched. This snap is what sends the bell forward.</p>

<h2>4. Let the bell float</h2>
<p>The bell should rise to about chest height on its own momentum. Don't lift it with your shoulders. At the top, your body forms a straight line from heels to head: knees straight, hips fully open, ribs down.</p>

<h2>5. Hinge as it falls</h2>
<p>Let the bell drop. Wait until your forearms are about to touch your hips, then push your hips back and let the bell travel back between your legs. Then snap again. That's one swing.</p>

<h2>6. Park it safely</h2>
<p>To finish a set, let the bell swing back one last time, then guide it forward and set it on the floor in front of you in the same position you started. Don't stop it dead in front of your knees with a rounded back.</p>

<h2>Breathing</h2>
<p>A simple rhythm works: breathe in sharply through your nose as the bell goes back, and exhale forcefully at the top as your glutes lock out.</p>

<h2>Cues to remember</h2>
<ul>
  <li><strong>"Hips back, not down."</strong> It's a hinge, not a squat.</li>
  <li><strong>"Arms are ropes."</strong> The hips throw the bell; the arms hold on.</li>
  <li><strong>"Stand tall like a plank."</strong> Finish every rep fully upright.</li>
  <li><strong>"Attack the zipper."</strong> Hike the bell high between your legs, not down by your knees.</li>
</ul>

<h2>Practise with short sets</h2>
<p>Start with sets of 10 and rest until you feel fresh. Quality beats quantity. When you're ready to build volume, a guided plan helps: <a href="/swingbell/">Swingbell</a> gives you sets of 10, 15, 25 and 50 with a rest timer between them, so you can focus on form instead of counting. Next, read about <a href="/swingbell/guides/kettlebell-swing-mistakes/">the most common swing mistakes</a>.</p>
""",
    faq=[
        ("How high should a kettlebell swing go?", "In the Russian-style swing, to about chest or shoulder height, driven by the hips. Higher isn't better unless you're deliberately doing an American swing overhead."),
        ("Should I feel kettlebell swings in my lower back?", "You should feel them mostly in your glutes and hamstrings. If your lower back aches, your hips are probably not doing enough work, or you're squatting or leaning back at the top. Lower the weight and work on the hinge."),
        ("Should I squat when I swing?", "No. The swing is a hip hinge: your hips go back and your knees bend only a little. Squatting turns it into a different, less effective movement."),
    ],
)

guide(
    "what-size-kettlebell",
    "What Size Kettlebell Should I Get? A Simple Weight Guide",
    "How to choose your first kettlebell for swings: starting weights in kg and lb for beginners and experienced lifters, and when to move up.",
    "Kettlebell guide", 5,
    """
<p class="intro">The right kettlebell is one you can swing with perfect form for a set of 15 to 25, and which still feels like work by the end of the workout. Here's how to pick one.</p>

<h2>Common starting points for swings</h2>
<p>These are general starting points for the two-handed swing, not rules. Your strength, experience and body all matter.</p>
<table>
  <thead><tr><th></th><th>New to kettlebells</th><th>Some training experience</th><th>Strong and experienced</th></tr></thead>
  <tbody>
    <tr><td>Many women</td><td>8–12 kg (18–26 lb)</td><td>12–16 kg (26–35 lb)</td><td>20–24 kg (44–53 lb)</td></tr>
    <tr><td>Many men</td><td>12–16 kg (26–35 lb)</td><td>16–24 kg (35–53 lb)</td><td>28–32 kg (62–70 lb)</td></tr>
  </tbody>
</table>
<p>The swing is a powerful hip movement, so most people can swing more than they could press overhead. If you'll mostly use the bell for swings, it's usually worth choosing the heavier end of your range once your form is solid.</p>

<h2>Signs your kettlebell is too heavy</h2>
<ul>
  <li>You lift with your shoulders instead of snapping your hips.</li>
  <li>Your back rounds as the bell travels between your legs.</li>
  <li>You can't finish a set of 10 standing fully upright.</li>
  <li>Your grip fails long before your legs and hips are tired.</li>
</ul>

<h2>Signs it's too light</h2>
<ul>
  <li>Sets of 50 feel easy and your heart rate barely rises.</li>
  <li>The bell floats far above shoulder height without effort.</li>
  <li>You finish a 500-swing workout feeling like you could do it again.</li>
</ul>

<h2>For the 10,000 swing challenge</h2>
<p>A figure often quoted for the classic <a href="/swingbell/guides/10000-kettlebell-swing-challenge/">10,000 swing challenge</a> is 24 kg for men and 16 kg for women. That's a target for people who already swing well. Ten thousand reps with a bell that's slightly too light is far better than ten thousand with one that's too heavy.</p>

<h2>Kilograms or pounds?</h2>
<p>Kettlebells are often sold in kilograms even in the US, in steps of 4 kg: 8, 12, 16, 20, 24, 28, 32. Pound sets usually go up in 5 lb steps. Either works. <a href="/swingbell/">Swingbell</a> lets you log any weight in kilograms or pounds, and you can change bells between sets if you own more than one.</p>

<h2>Moving up</h2>
<p>When sets of 25 feel crisp with your current bell and you finish workouts with energy to spare, it's time to go up one size. If the jump feels too big, use the heavier bell for your shorter sets (10 and 15) and the lighter one for longer sets.</p>
""",
    faq=[
        ("What size kettlebell should a beginner buy?", "For swings, many beginners start around 8–12 kg (18–26 lb) for women and 12–16 kg (26–35 lb) for men. Choose a weight you can swing for 15 to 25 reps with good form."),
        ("Is a 16 kg kettlebell good for swings?", "For many people, yes. 16 kg (35 lb) is a common starting weight for men and a common target weight for women doing swings."),
        ("Is it better to go too light or too heavy?", "Too light. You can always do more swings with a lighter bell, but a bell that's too heavy breaks down your form and raises the risk of injury."),
    ],
)

guide(
    "kettlebell-swing-mistakes",
    "7 Common Kettlebell Swing Mistakes (and How to Fix Them)",
    "The most common kettlebell swing mistakes, from squatting and lifting with the arms to leaning back, and simple fixes for each.",
    "Kettlebell guide", 5,
    """
<p class="intro">Most swing problems come from the same few habits. Fix these and your swings will feel stronger and your back will thank you.</p>

<h2>1. Squatting instead of hinging</h2>
<p><strong>What it looks like:</strong> knees bend a lot and travel forward, and the bell swings low by the knees.</p>
<p><strong>Fix:</strong> push your hips back towards the wall behind you, as if closing a car door with your bottom. Keep your shins close to vertical. Practise hip hinges without a bell first.</p>

<h2>2. Lifting with your arms</h2>
<p><strong>What it looks like:</strong> shoulders shrug and arms raise the bell, like a front raise.</p>
<p><strong>Fix:</strong> think "arms are ropes". Relax your shoulders and let the hip snap send the bell up. If you can't get it to float, the bell may be too light for your hips to feel, or your snap isn't sharp enough.</p>

<h2>3. Leaning back at the top</h2>
<p><strong>What it looks like:</strong> the lower back arches and the shoulders fall behind the hips at the top of the swing.</p>
<p><strong>Fix:</strong> finish like a standing plank: squeeze your glutes, brace your stomach and keep your ribs down. Your body should be a straight line from heels to head.</p>

<h2>4. Hiking the bell too low</h2>
<p><strong>What it looks like:</strong> the bell travels down by the knees on the backswing.</p>
<p><strong>Fix:</strong> keep the bell high between your thighs, close to your groin. Wait for your forearms to reach your hips before you hinge.</p>

<h2>5. Hinging too early</h2>
<p><strong>What it looks like:</strong> the hips go back while the bell is still floating in front of you, so your back has to catch it.</p>
<p><strong>Fix:</strong> stay tall and let the bell come to you. Hinge only when your arms connect with your body.</p>

<h2>6. Rounding your back</h2>
<p><strong>What it looks like:</strong> the spine curves, especially when starting or parking the bell.</p>
<p><strong>Fix:</strong> keep your chest proud and your back flat, and start and finish each set with the bell on the floor in front of you, not directly under you.</p>

<h2>7. Doing too much, too soon</h2>
<p><strong>What it looks like:</strong> form falls apart in the last sets of a workout, or your hands tear.</p>
<p><strong>Fix:</strong> stop a set when form slips, not when you're exhausted. Rest longer between sets. Shorter sets of 10 and 15 are a great place to practise. A rest timer such as the one in <a href="/swingbell/">Swingbell</a> makes it easy to rest properly instead of guessing.</p>

<h2>Film yourself</h2>
<p>The quickest way to spot these mistakes is to record a set from the side with your phone. Compare it with the steps in our <a href="/swingbell/guides/how-to-do-a-kettlebell-swing/">swing form guide</a>.</p>
""",
    faq=[
        ("Why do kettlebell swings hurt my lower back?", "Usually because the hips aren't doing the work: squatting, hinging too early, rounding the back or leaning back at the top. Lower the weight, practise the hinge and finish each swing standing tall like a plank."),
        ("Why do my forearms get tired so quickly?", "Grip fatigue is normal with high-rep swings. If your forearms give out long before your hips, the bell may be too heavy, or you may be squeezing harder than you need to. Shorter sets help."),
    ],
)

guide(
    "kettlebell-swing-benefits",
    "Kettlebell Swing Benefits: What Muscles Do Swings Work?",
    "Which muscles kettlebell swings work, why swings are popular for strength and conditioning, and how many to do.",
    "Kettlebell guide", 4,
    """
<p class="intro">Few exercises give you as much for as little equipment as the kettlebell swing. One bell, a few square metres of floor and ten minutes is enough for a hard workout.</p>

<h2>Muscles worked</h2>
<ul>
  <li><strong>Glutes</strong>: the main engine of every swing, driving the hip snap.</li>
  <li><strong>Hamstrings</strong>: loaded like a spring on the backswing.</li>
  <li><strong>Back</strong>: the muscles along your spine hold your back flat throughout.</li>
  <li><strong>Core</strong>: your abs brace at the top of every rep.</li>
  <li><strong>Grip and forearms</strong>: holding the bell through hundreds of reps.</li>
  <li><strong>Shoulders and upper back</strong>: they keep the bell connected, without lifting it.</li>
</ul>

<h2>Why people love swings</h2>
<ul>
  <li><strong>Strength and conditioning in one.</strong> Swings build the back of your body while getting your heart rate up.</li>
  <li><strong>Good for posture.</strong> They strengthen the muscles many of us neglect from sitting all day.</li>
  <li><strong>Low impact.</strong> No jumping or running, so they're easy on the knees for most people.</li>
  <li><strong>Simple and time-efficient.</strong> One movement and one bell, done almost anywhere.</li>
</ul>

<h2>How many swings should you do?</h2>
<p>If you're new, start with a few sets of 10 to 15, two or three times a week, focusing on form. As you get stronger, total workouts of 100 to 300 swings are common. The <a href="/swingbell/guides/10000-kettlebell-swing-challenge/">10,000 swing challenge</a>, at 500 per workout, is a popular way to push volume for a month once your technique is solid.</p>

<h2>Make it a habit</h2>
<p>Like any training, swings work best when you do them consistently. A plan with a clear target helps: <a href="/swingbell/">Swingbell</a> tells you how many to do today, times your rest and shows your progress towards 10,000 swings, so all you have to do is show up.</p>
""",
    faq=[
        ("What muscles do kettlebell swings work?", "Mainly the glutes and hamstrings, along with the back muscles, core, grip and forearms. The shoulders help keep the bell connected but shouldn't lift it."),
        ("Are kettlebell swings cardio or strength?", "Both. Swings strengthen the back of the body and, done in sets with short rests, raise your heart rate like conditioning work."),
    ],
)

guide(
    "russian-vs-american-kettlebell-swing",
    "Russian vs American Kettlebell Swing: What's the Difference?",
    "The Russian swing stops at chest height; the American swing goes overhead. Here's how they differ and which to use for the 10,000 swing challenge.",
    "Kettlebell guide", 4,
    """
<p class="intro">There are two popular versions of the two-handed kettlebell swing. They look similar at the bottom and very different at the top.</p>

<h2>The Russian swing</h2>
<p>The bell rises to about chest or shoulder height, driven by a sharp hip snap, then falls back. It's the swing taught in most kettlebell schools and the one used in the classic <a href="/swingbell/guides/10000-kettlebell-swing-challenge/">10,000 swing challenge</a>.</p>
<ul>
  <li>Focuses on the hips, glutes and hamstrings</li>
  <li>Allows heavier bells</li>
  <li>Easier on the shoulders and lower back</li>
</ul>

<h2>The American swing</h2>
<p>The bell travels all the way overhead until it points at the ceiling. It's common in CrossFit-style workouts.</p>
<ul>
  <li>Longer range of motion, so more work per rep</li>
  <li>Requires good shoulder mobility overhead</li>
  <li>Usually done with a lighter bell</li>
  <li>Easier to lose form at the top by arching the back</li>
</ul>

<h2>Which should you do?</h2>
<p>For most people, and for high-volume challenges, the <strong>Russian swing</strong> is the better choice. It's simpler to learn, lets you use a heavier bell, and is kinder to your shoulders over thousands of reps. If you want to learn it properly, follow our <a href="/swingbell/guides/how-to-do-a-kettlebell-swing/">step-by-step swing guide</a>.</p>
<p>Whichever swing you choose, <a href="/swingbell/">Swingbell</a> counts them the same way: do the set, tap, rest.</p>
""",
    faq=[
        ("Is the American or Russian kettlebell swing better?", "For most people the Russian swing is the better default: it's easier on the shoulders, lets you use a heavier bell and suits high-volume training. The American swing has a longer range of motion but needs good overhead mobility."),
    ],
)

guide(
    "rest-between-kettlebell-sets",
    "How Long to Rest Between Kettlebell Swing Sets",
    "How much rest to take between sets of kettlebell swings, why rest matters for form, and how a rest timer keeps your workouts on track.",
    "Kettlebell guide", 4,
    """
<p class="intro">Rest is part of the workout. The right amount keeps every set crisp; too little and your form falls apart, too much and the session drags on.</p>

<h2>A simple rule of thumb</h2>
<p>Rest until your breathing is mostly back under control and you feel ready to do a set with perfect form. For many people that means:</p>
<ul>
  <li><strong>Short sets of 10–15:</strong> around 30 to 45 seconds</li>
  <li><strong>Sets of 25:</strong> around 45 to 60 seconds</li>
  <li><strong>Sets of 50:</strong> 60 to 90 seconds or more</li>
</ul>
<p>These are starting points. Heavier bells, hot rooms and the last rounds of a long workout all need more rest.</p>

<h2>Why it matters for the 10,000 swing challenge</h2>
<p>A 500-swing workout has around 20 sets. Rest a little too little each time and the fatigue adds up, until the last rounds are sloppy. Rest too long and a workout that could take 25 minutes takes an hour. Consistent rest keeps each workout predictable.</p>

<h2>Use a rest timer</h2>
<p>Counting seconds in your head while you catch your breath is surprisingly hard. In <a href="/swingbell/">Swingbell</a>, rest starts by itself as soon as you tap to log a set, and you get an alert when it's time to go again. Need longer? Add 15 seconds. Feeling good? Skip the rest and go. With Pro you can also set your own rest length.</p>
<p>On Apple Watch, your watch taps your wrist when rest is over, so you don't need to look at your phone at all. See <a href="/swingbell/guides/swingbell-apple-watch/">using Swingbell on Apple Watch</a>.</p>
""",
    faq=[
        ("How long should I rest between kettlebell swing sets?", "Rest until your breathing has settled and you're ready for a set with good form: often 30 to 45 seconds after short sets and 60 to 90 seconds after sets of 50."),
    ],
)

# ---------------------------------------------------------------------------
# Swingbell tutorials
# ---------------------------------------------------------------------------

guide(
    "track-10000-swings-with-swingbell",
    "How to Track the 10,000 Swing Challenge with Swingbell",
    "A walkthrough of Swingbell for iPhone: setting up your challenge, running a guided workout, logging sets with one tap, the rest timer and your finish date.",
    "Swingbell tutorial", 5,
    """
<p class="intro">Swingbell turns the <a href="/swingbell/guides/10000-kettlebell-swing-challenge/">10,000 swing challenge</a> into short guided workouts. Here's how to go from installing the app to finishing your first workout.</p>

<figure class="shot"><img src="/swingbell/img/home.webp" alt="Swingbell home screen showing progress towards 10,000 swings and today's workout." width="660" height="1434" loading="lazy"></figure>

<h2>1. Set up your challenge</h2>
<p>When you first open Swingbell, a short setup asks how many <strong>days a week</strong> you want to train and how many <strong>swings per workout</strong> you want to do. It then shows the date you'll finish. You can change these later in Settings.</p>
<p>There's no account to create. Your workouts are stored on your iPhone and sync through your own iCloud.</p>

<h2>2. Pick your kettlebell</h2>
<p>On the home screen, choose the kettlebell you're using today. Common weights are shown as buttons; tap <strong>Other</strong> for any weight, in kilograms or pounds. Then tap <strong>Start workout</strong>.</p>

<h2>3. Swing, then tap</h2>
<p>The workout screen shows one big number: how many swings to do in this set. Swingbell builds each workout from sets of 10, 15, 25 and 50. Do the set, then <strong>tap anywhere</strong> on the screen to log it.</p>
<p>Did a few more or fewer? Use the <strong>minus and plus</strong> buttons to correct the count. Logged a set by mistake? Tap undo. You can also switch kettlebell weight between sets from the top of the screen.</p>

<figure class="shot"><img src="/swingbell/img/set.webp" alt="Swingbell set screen showing 50 swings, then tap." width="660" height="1434" loading="lazy"></figure>

<h2>4. Rest</h2>
<p>As soon as you log a set, the rest timer starts. You'll get an alert when it's time to go again, along with the size of the next set. Tap <strong>Add 15 seconds</strong> if you need longer, or <strong>Skip rest</strong> if you're ready.</p>

<h2>5. See what you did</h2>
<p>At the end of the workout, Swingbell shows the swings you did, the total weight you moved, your challenge total and your updated finish date. You can share it with a friend.</p>

<h2>Missed a day?</h2>
<p>Nothing resets. Your finish date simply moves to fit. Pick up where you left off next time.</p>

<h2>Free and Pro</h2>
<p>Your first 1,000 swings are free, with guided workouts, the rest timer and the Apple Watch app. <strong>Swingbell Pro</strong> is a single one-time payment that unlocks unlimited swings, your training calendar and charts, freeform workouts, reminders, widgets and more. There's no subscription.</p>
""",
    faq=[
        ("Does Swingbell count my swings for me?", "On iPhone, you do the number shown and tap to log the set. On Apple Watch, Pro adds swing counting from your wrist movement, in beta, which you can correct with the Digital Crown."),
        ("Can I change my plan after I start?", "Yes. You can change your training days and swings per workout in Settings, and your finish date updates."),
    ],
)

guide(
    "swingbell-apple-watch",
    "Using Swingbell on Apple Watch: Workouts From Your Wrist",
    "How to run Swingbell workouts on Apple Watch: starting a workout, logging sets, rest alerts on your wrist, choosing a weight, heart rate and swing counting.",
    "Swingbell tutorial", 4,
    """
<p class="intro">Swingbell on Apple Watch lets you run a whole workout from your wrist and leave your phone in your bag. Everything you do syncs back to your iPhone.</p>

<div class="watches"><img src="/swingbell/img/watch-home.webp" alt="Swingbell on Apple Watch home screen." width="416" height="496" loading="lazy"><img src="/swingbell/img/watch-set.webp" alt="Swingbell Apple Watch set screen." width="416" height="496" loading="lazy"><img src="/swingbell/img/watch-rest.webp" alt="Swingbell Apple Watch rest timer." width="416" height="496" loading="lazy"></div>

<h2>Installing the watch app</h2>
<p>The watch app comes with Swingbell. If it isn't on your watch, open the Watch app on your iPhone, scroll to Swingbell under Available Apps, and tap Install.</p>

<h2>Start a workout</h2>
<p>Open Swingbell on your watch. You'll see your total so far and a button to start today's workout. Before you start, tap <strong>Kettlebell</strong> to choose your weight: turn the Digital Crown to pick any size.</p>

<h2>Log your sets</h2>
<p>The watch shows how many swings to do in this set. Do them, then tap to log the set. Rest starts automatically.</p>

<h2>Rest alerts on your wrist</h2>
<p>When rest is over, your watch taps your wrist, so you can put the phone down and catch your breath. Tap <strong>Skip rest</strong> if you're ready early. You can pause the workout at any time.</p>

<h2>Finish</h2>
<p>At the end, the watch shows the swings you did and your new total. The workout syncs to your iPhone, so your history and finish date stay up to date.</p>

<h2>Pro on Apple Watch</h2>
<ul>
  <li><strong>Heart rate:</strong> see your live heart rate during the workout and your average at the end.</li>
  <li><strong>Apple Health:</strong> watch workouts are saved to Apple Health.</li>
  <li><strong>Swing counting (beta):</strong> the watch counts swings from your wrist movement. Turn the Digital Crown to fix the count if it's off, then tap to log.</li>
</ul>
<p>Watch workouts count towards the same 1,000 free swings as the iPhone app.</p>
""",
    faq=[
        ("Do I need my iPhone with me to use Swingbell on Apple Watch?", "No. The watch app works without your phone nearby and syncs your workouts back to your iPhone later."),
        ("Is the Swingbell watch app free?", "Yes. Workouts on Apple Watch are free within your first 1,000 swings. Heart rate, Apple Health and swing counting are part of Pro."),
    ],
)

guide(
    "kettlebell-swing-plan-for-beginners",
    "A 10,000 Swing Plan for Beginners",
    "New to kettlebells? How to build up to the 10,000 swing challenge safely with smaller workouts, a lighter bell and a longer timeline.",
    "Kettlebell guide", 5,
    """
<p class="intro">You don't need to be experienced to swing 10,000 times. You just need a slower start, a sensible bell and a plan that fits your week.</p>

<h2>Step 1: Learn the swing</h2>
<p>Spend your first week or two learning the movement before you count anything towards 10,000. Practise the hip hinge, then sets of 10 swings with plenty of rest. Our <a href="/swingbell/guides/how-to-do-a-kettlebell-swing/">swing form guide</a> walks through every step.</p>

<h2>Step 2: Choose a manageable bell</h2>
<p>Start lighter than you think. For many beginners that's around 8–12 kg (18–26 lb) for women and 12–16 kg (26–35 lb) for men. See <a href="/swingbell/guides/what-size-kettlebell/">what size kettlebell to use</a>.</p>

<h2>Step 3: Pick a smaller workout</h2>
<p>Instead of 500 swings, start with 200 or 300 per workout, three days a week. For example:</p>
<table>
  <thead><tr><th>Plan</th><th>Swings per workout</th><th>Days a week</th><th>About how long</th></tr></thead>
  <tbody>
    <tr><td>Gentle</td><td>200</td><td>3</td><td>about 17 weeks</td></tr>
    <tr><td>Steady</td><td>300</td><td>3</td><td>about 11 weeks</td></tr>
    <tr><td>Building</td><td>300</td><td>4</td><td>about 9 weeks</td></tr>
  </tbody>
</table>
<p>Once these feel comfortable, you can raise the swings per workout or add a training day.</p>

<h2>Step 4: Rest more than you think</h2>
<p>Take full rests between sets and at least one day off between workouts at the start. Sore hamstrings in the first week are normal; sharp pain is not. If something hurts, stop.</p>

<h2>Step 5: Let an app do the counting</h2>
<p>In <a href="/swingbell/">Swingbell</a>, you choose your swings per workout and days a week during setup, and it shows the date you'll finish. Each workout is broken into small sets with a rest timer, and if you miss a day your plan simply moves. Your first 1,000 swings are free, which is plenty to see if it suits you.</p>
""",
    faq=[
        ("How many kettlebell swings should a beginner do?", "Start with a few sets of 10, two or three times a week, while you learn the movement. Then build to workouts of 200 to 300 swings before trying 500."),
    ],
)


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#0B0714;--bg2:#120B22;--ink:#F6F3FF;--body:#CFC8E6;--muted:#9D95B8;--line:rgba(255,255,255,.10);--purple:#7440E0;--lilac:#B79BFF}
html{color-scheme:dark;-webkit-text-size-adjust:100%}
body{font-family:system-ui,-apple-system,"Helvetica Neue",Helvetica,Arial,sans-serif;background:var(--bg);color:var(--body);font-size:18px;line-height:1.7}
img{display:block;max-width:100%;height:auto}
a{color:var(--lilac);text-underline-offset:3px}
.bar{border-bottom:1px solid var(--line);background:rgba(11,7,20,.8);position:sticky;top:0;z-index:5;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}
.bar .in{max-width:1100px;margin:0 auto;padding:0 24px;height:64px;display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:18px}
.brand img{width:32px;height:32px;border-radius:8px}
.pill{background:var(--ink);color:#0B0714;text-decoration:none;font-weight:700;font-size:15px;padding:8px 15px;border-radius:999px}
main{max-width:720px;margin:0 auto;padding:56px 24px 40px}
.crumbs{font-size:14px;color:var(--muted);margin-bottom:22px}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--ink)}
.kind{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--lilac);margin-bottom:14px}
h1{color:var(--ink);font-size:clamp(32px,5.4vw,50px);line-height:1.08;letter-spacing:-.035em;font-weight:800;font-stretch:125%}
.meta{color:var(--muted);font-size:15px;margin:16px 0 36px}
h2{color:var(--ink);font-size:26px;line-height:1.25;letter-spacing:-.02em;margin:48px 0 12px;font-weight:800}
p+p,ul+p,ol+p,.tablewrap+p{margin-top:16px}
.intro{font-size:21px;color:var(--ink);line-height:1.55}
ul,ol{padding-left:1.3em;margin-top:12px}
li+li{margin-top:8px}
strong{color:var(--ink)}
table{width:100%;border-collapse:collapse;margin-top:16px;font-size:16px}
th,td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--line)}
th{color:var(--ink);font-size:14px;letter-spacing:.02em}
.tablewrap{overflow-x:auto}
.shot{margin:34px auto;max-width:280px;border-radius:40px;padding:9px;background:linear-gradient(160deg,#2B2440,#0E0A18);box-shadow:0 30px 60px -25px rgba(0,0,0,.8)}
.shot img{border-radius:32px}
.watches{display:flex;gap:14px;justify-content:center;margin:34px 0}
.watches img{width:30%;max-width:170px;border-radius:26%/22%;border:7px solid #241E36}
.faq{margin-top:56px;border-top:1px solid var(--line);padding-top:8px}
.faq h3{color:var(--ink);font-size:19px;margin:26px 0 6px}
.cta{margin:64px 0 0;border:1px solid rgba(183,155,255,.3);border-radius:26px;padding:30px;display:flex;gap:22px;align-items:center;background:linear-gradient(160deg,rgba(116,64,224,.25),rgba(116,64,224,.05) 60%),var(--bg2)}
.cta img.icon{width:76px;height:76px;border-radius:18px;flex:none}
.cta h2{margin:0 0 6px;font-size:22px}
.cta p{font-size:16px;margin:0 0 14px}
.cta .badge img{height:46px;width:auto}
@media (max-width:560px){.cta{flex-direction:column;align-items:flex-start}}
.more{margin-top:56px}
.more ul{list-style:none;padding:0;display:grid;gap:10px}
.more a{display:block;padding:14px 18px;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink);font-weight:600}
.more a:hover{border-color:rgba(183,155,255,.45)}
.grid{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin-top:20px}
.grid li+li{margin:0}
.grid a{display:block;height:100%;padding:22px;border:1px solid var(--line);border-radius:20px;text-decoration:none;background:var(--bg2)}
.grid a:hover{border-color:rgba(183,155,255,.45)}
.grid .k{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--lilac)}
.grid b{display:block;color:var(--ink);font-size:19px;line-height:1.3;margin:8px 0}
.grid span.d{color:var(--muted);font-size:15px;line-height:1.5}
footer{border-top:1px solid var(--line);margin-top:72px;padding:32px 24px 48px;color:var(--muted);font-size:14px;text-align:center}
footer a{color:var(--body);text-decoration:none;margin:0 10px}
.note{margin-top:12px;color:#7D7699}
"""


def esc(s):
    return html.escape(s, quote=True)


def page(title, description, url, body, jsonld, og_type="article"):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta name="apple-itunes-app" content="app-id=6846719602">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Bytehood">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{BASE}/swingbell/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B0714">
<link rel="icon" href="/swingbell/img/icon-180.png" type="image/png">
<link rel="apple-touch-icon" href="/swingbell/img/icon-180.png">
<link rel="stylesheet" href="/swingbell/guides/guides.css">
<script type="application/ld+json">
{json.dumps(jsonld, indent=1, ensure_ascii=False)}
</script>
</head>
<body>
<header class="bar"><div class="in">
  <a class="brand" href="/swingbell/"><img src="/swingbell/img/icon-180.png" alt="" width="32" height="32">Swingbell</a>
  <a class="pill" href="{STORE}">Get the app</a>
</div></header>
{body}
<footer>
  <div><a href="/swingbell/">Swingbell</a><a href="/swingbell/guides/">Guides</a><a href="/privacy/swingbell/">Privacy</a><a href="mailto:support@bytehood.com">Support</a></div>
  <p class="note">&copy; 2026 Bytehood Ltd. These guides are general information, not medical advice. Talk to a doctor before starting if you have a heart, back or other health condition.</p>
</footer>
</body>
</html>
"""


CTA = f"""<aside class="cta">
  <img class="icon" src="/swingbell/img/icon-180.png" alt="Swingbell app icon" width="76" height="76" loading="lazy">
  <div>
    <h2>Take on 10,000 swings with Swingbell</h2>
    <p>Guided workouts, a rest timer and a finish date that moves with you. For iPhone and Apple Watch. First 1,000 swings free, no subscription.</p>
    <a class="badge" href="{STORE}"><img src="/swingbell/img/appstore-badge.svg" alt="Download on the App Store" width="138" height="46"></a>
  </div>
</aside>"""

ORG = {"@type": "Organization", "@id": f"{BASE}/#org", "name": "Bytehood Ltd", "url": f"{BASE}/"}


def wrap_tables(s):
    return s.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "guides.css").write_text(CSS.strip() + "\n")
    for g in GUIDES:
        url = f"{BASE}/swingbell/guides/{g['slug']}/"
        faq_html = ""
        if g["faq"]:
            faq_html = '<section class="faq"><h2>Questions</h2>' + "".join(
                f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in g["faq"]) + "</section>"
        others = [o for o in GUIDES if o is not g][:5]
        more = '<nav class="more" aria-label="More guides"><h2>More guides</h2><ul>' + "".join(
            f'<li><a href="/swingbell/guides/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in others) + "</ul></nav>"
        body = f"""<main>
<nav class="crumbs" aria-label="Breadcrumb"><a href="/swingbell/">Swingbell</a> &rsaquo; <a href="/swingbell/guides/">Guides</a></nav>
<article>
<span class="kind">{esc(g['kind'])}</span>
<h1>{esc(g['title'])}</h1>
<p class="meta">Updated {UPDATED_TEXT} &middot; {g['minutes']} min read</p>
{wrap_tables(g['body'])}
{faq_html}
</article>
{CTA}
{more}
</main>"""
        graph = [
            {"@type": "Article", "headline": g["title"], "description": g["description"],
             "datePublished": UPDATED, "dateModified": UPDATED, "mainEntityOfPage": url,
             "image": f"{BASE}/swingbell/img/og.jpg", "author": ORG, "publisher": ORG,
             "about": {"@id": f"{BASE}/swingbell/#app"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Swingbell", "item": f"{BASE}/swingbell/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{BASE}/swingbell/guides/"},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]},
        ]
        if g["faq"]:
            graph.append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]})
        d = OUT / g["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(g["title"] + " | Swingbell", g["description"], url, body,
                                           {"@context": "https://schema.org", "@graph": graph}))

    cards = "".join(
        f'<li><a href="/swingbell/guides/{g["slug"]}/"><span class="k">{esc(g["kind"])}</span><b>{esc(g["title"])}</b><span class="d">{esc(g["description"])}</span></a></li>'
        for g in GUIDES)
    url = f"{BASE}/swingbell/guides/"
    body = f"""<main style="max-width:1100px">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/swingbell/">Swingbell</a></nav>
<span class="kind">Guides</span>
<h1>Kettlebell swing guides</h1>
<p class="intro" style="margin-top:18px;max-width:40em">Everything you need for the 10,000 kettlebell swing challenge: swing technique, choosing a weight, rest, beginner plans, and how to get the most from Swingbell on iPhone and Apple Watch.</p>
<ul class="grid">{cards}</ul>
<div style="max-width:720px">{CTA}</div>
</main>"""
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": "Kettlebell swing guides", "url": url, "publisher": ORG},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/swingbell/guides/{g['slug']}/", "name": g["title"]}
            for i, g in enumerate(GUIDES)]}]}
    (OUT / "index.html").write_text(page("Kettlebell Swing Guides and Swingbell Tutorials", "Guides to the 10,000 kettlebell swing challenge, swing technique, choosing a kettlebell weight, rest between sets, and using the Swingbell app on iPhone and Apple Watch.", url, body, jsonld, og_type="website"))

    print("\n".join([url] + [f"{BASE}/swingbell/guides/{g['slug']}/" for g in GUIDES]))


if __name__ == "__main__":
    build()
