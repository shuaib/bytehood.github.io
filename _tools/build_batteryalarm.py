#!/usr/bin/env python3
"""Builds the Battery Alarm site at /batteryalarm/ from the content below.

Run it from anywhere: python3 _tools/build_batteryalarm.py
It writes batteryalarm/index.html, batteryalarm/guides/index.html, one folder
per guide and batteryalarm/guides/guides.css, and prints the sitemap URLs.
Images live in batteryalarm/img/ and are not touched by this script.
Jekyll skips folders starting with an underscore, so this script is not published.
"""
import html
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
ROOT = SITE / "batteryalarm"
OUT = ROOT / "guides"
BASE = "https://bytehood.com"
APP_URL = f"{BASE}/batteryalarm/"
STORE = "https://apps.apple.com/app/id6472619156"
APP_ID = "6472619156"
UPDATED = "2026-12-24"
UPDATED_TEXT = "24 December 2026"

GUIDES = []


def guide(slug, title, description, kind, minutes, body, faq=(), steps=None):
    """steps: optional (name, [step text, ...]) for HowTo structured data."""
    GUIDES.append(dict(slug=slug, title=title, description=description, kind=kind,
                       minutes=minutes, body=body.strip(), faq=list(faq), steps=steps))


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------------------
# Battery guides
# ---------------------------------------------------------------------------

guide(
    "stop-iphone-charging-at-80",
    "How to Stop Your iPhone Charging at 80%",
    "Four ways to keep your iPhone at or below 80%: Apple's built-in charge limit, Optimized Battery Charging, a charge alarm, and a smart plug. Which iPhones support which, and how to set each up.",
    "Battery guide", 6,
    """
<p class="intro">Stopping at 80% is the simplest habit that slows battery wear. How you do it depends on your iPhone model. Here are the four options, from built-in to fully hands-off.</p>

<h2>Why 80%?</h2>
<p>Lithium-ion batteries wear faster when they sit at a high charge, especially when they're warm. The last 20% is where cells are under the most stress. Stopping at around 80% gives up a little runtime each day in exchange for a battery that holds more of its capacity over the years. We explain the science in <a href="/batteryalarm/guides/is-charging-to-100-bad/">Is charging your iPhone to 100% bad?</a></p>

<h2>1. Apple's 80% limit (iPhone 15 and later)</h2>
<p>iPhone 15 and newer models can stop charging by themselves.</p>
<ol>
<li>Open <strong>Settings</strong> and tap <strong>Battery</strong>.</li>
<li>Tap <strong>Charging</strong>.</li>
<li>Choose the <strong>80% limit</strong>. On newer versions of iOS you can pick a limit between 80% and 100%.</li>
</ol>
<p>With the limit on, iPhone may still occasionally charge to 100% to keep its battery percentage accurate. That's expected.</p>

<h2>2. Optimized Battery Charging (all recent iPhones)</h2>
<p>On iPhone 14 and earlier, go to <strong>Settings &gt; Battery &gt; Battery Health &amp; Charging</strong> and make sure <strong>Optimized Battery Charging</strong> is on. iPhone learns your routine and holds at 80% overnight, finishing the charge shortly before you usually unplug.</p>
<p>It only kicks in when your iPhone is confident about your routine, typically for overnight charging in the same place. It won't stop at 80% during a quick top-up in the afternoon.</p>

<h2>3. A charge alarm (any iPhone, any limit)</h2>
<p>A charge alarm doesn't stop the charger. It tells you, loudly, when to unplug. This works on every iPhone, for any level you choose, at any time of day, and it doesn't depend on iPhone learning your routine.</p>
<p><a href="/batteryalarm/">Battery Alarm</a> does exactly this: set your limit (80% is a good start), plug in, and it rings when you get there. Pro can even start the alarm by itself every time you plug in, so you never forget to set it.</p>

<h2>4. A smart plug and an automation</h2>
<p>For a fully hands-off setup, plug your charger into a smart plug and use a Shortcuts automation to turn the plug off when your battery reaches a level. It works, but it needs extra hardware and some setup, and the automation can be unreliable if your phone is locked.</p>

<h2>Which should you use?</h2>
<table>
<tr><th>Option</th><th>iPhones</th><th>Any limit?</th><th>Daytime charging?</th></tr>
<tr><td>Apple's charge limit</td><td>iPhone 15 and later</td><td>80–100%</td><td>Yes</td></tr>
<tr><td>Optimized Battery Charging</td><td>All recent</td><td>80% only</td><td>Rarely</td></tr>
<tr><td>Battery Alarm</td><td>All</td><td>Any level</td><td>Yes</td></tr>
<tr><td>Smart plug</td><td>All</td><td>Any level</td><td>Yes, with setup</td></tr>
</table>
<p>If you have an iPhone 15 or later, turn on the built-in limit. On older iPhones, or if you want a different limit, or charge during the day, a charge alarm is the simplest option.</p>
""",
    faq=[
        ("Can every iPhone stop charging at 80% by itself?", "No. Only iPhone 15 and later have a built-in charge limit, in Settings > Battery > Charging. Older iPhones have Optimized Battery Charging, which holds at 80% overnight once it learns your routine, but not during daytime charging."),
        ("Is 80% the best limit?", "80% is a good balance between battery life today and battery health over the years. Going lower, such as 70%, reduces wear a little more but leaves you with less charge for the day."),
        ("Does a charge alarm stop the charger?", "No. iPhone doesn't let apps control charging. A charge alarm like Battery Alarm tells you when your battery reaches your limit, so you can unplug."),
    ],
    steps=("Set Apple's 80% charge limit on iPhone 15 or later", [
        "Open Settings and tap Battery.",
        "Tap Charging.",
        "Choose the 80% limit, or pick a limit between 80% and 100% on newer iOS versions.",
    ]),
)

guide(
    "is-charging-to-100-bad",
    "Is Charging Your iPhone to 100% Bad?",
    "What actually wears out an iPhone battery: high charge, heat and full cycles. Whether charging to 100% is harmful, how much difference stopping at 80% makes, and when it doesn't matter.",
    "Battery guide", 6,
    """
<p class="intro">Charging to 100% won't damage your iPhone today. But keeping it at 100%, often and for long periods, does make the battery age faster. Here's what's going on and how much it matters.</p>

<h2>What wears out a lithium-ion battery</h2>
<p>Every battery slowly loses capacity. Three things speed that up:</p>
<ul>
<li><strong>High state of charge.</strong> A cell at 100% is under more chemical stress than one at 50–80%. The longer it sits full, the faster it ages.</li>
<li><strong>Heat.</strong> Warmth speeds up the reactions that wear the battery. A full battery that is also warm ages fastest of all.</li>
<li><strong>Cycles.</strong> Each full charge cycle (using 100% of capacity, even across several days) causes a little wear.</li>
</ul>

<h2>So is 100% bad?</h2>
<p>A full charge now and then is fine. What adds up is the everyday pattern: plugging in at night, reaching 100% in a couple of hours, then sitting full and warm on the charger until morning. That's many hours a day at the top of the charge range.</p>
<p>Stopping at around 80% avoids most of that. You'll still get through a typical day, and the battery spends far less time in its most stressful state.</p>

<h2>How much difference does it make?</h2>
<p>It depends on your phone, your climate and how you use it, so nobody can promise an exact number. Apple designs iPhone batteries to keep 80% of their original capacity after 500 full cycles (1,000 cycles for iPhone 15 and later) under normal conditions. Avoiding long periods at 100% and avoiding heat help your battery stay on the better side of that curve.</p>

<h2>When charging to 100% makes sense</h2>
<ul>
<li>Before a long day, a flight or a trip when you need every bit of battery.</li>
<li>If you're about to sell or trade in the phone soon anyway.</li>
<li>Occasionally, so iPhone can calibrate its battery percentage.</li>
</ul>
<p>Charge limits are a habit, not a rule. If you need 100% today, charge to 100%.</p>

<h2>Simple habits that help</h2>
<ol>
<li>Unplug around 80% for everyday charging.</li>
<li>Don't leave your iPhone charging in a hot place, like a car or under a pillow.</li>
<li>Avoid running it right down to 0% when you can.</li>
<li>Take off thick cases if your phone gets hot while charging.</li>
</ol>
<p>Our guide to <a href="/batteryalarm/guides/stop-iphone-charging-at-80/">stopping your iPhone at 80%</a> covers every way to do the first one.</p>
""",
    faq=[
        ("Does charging to 100% damage my iPhone?", "Not immediately. But keeping the battery at 100% for long periods, especially when it's warm, makes it lose capacity faster over time."),
        ("Is it OK to charge my iPhone to 100% sometimes?", "Yes. Charging to 100% when you need the extra battery is fine. What matters is not sitting at 100% for hours every day."),
        ("Is charging overnight bad for an iPhone?", "Overnight charging means hours at 100% unless something stops it. Optimized Battery Charging, Apple's charge limit on iPhone 15 and later, or unplugging at around 80% all reduce that."),
    ],
)

guide(
    "20-80-battery-rule",
    "The 20–80% Battery Rule, Explained",
    "What the 20–80 rule is, why keeping a lithium-ion battery between 20% and 80% reduces wear, whether it's worth the effort, and an easy way to follow it on iPhone.",
    "Battery guide", 5,
    """
<p class="intro">The 20–80 rule says: keep your battery between 20% and 80% most of the time. It's one of the easiest ways to slow down battery ageing on a phone you plan to keep for years.</p>

<h2>Why the extremes matter</h2>
<p>A lithium-ion battery is least stressed in the middle of its charge range. Near 100%, the cell is under high voltage, which speeds up the chemical wear inside. Near 0%, deep discharges also stress the cell, and running completely flat can trigger iPhone's protective shutdown.</p>
<p>Staying between 20% and 80% keeps the battery in its comfortable middle.</p>

<h2>Is it worth it?</h2>
<p>If you change phones every year, probably not much. If you keep your iPhone for three years or more, or plan to sell it, a healthier battery means better runtime, fewer slowdowns from peak performance management and a better resale value.</p>

<h2>How to follow it without thinking</h2>
<ul>
<li><strong>The top end:</strong> stop at 80%. iPhone 15 and later can do this automatically in Settings &gt; Battery &gt; Charging. On any iPhone, <a href="/batteryalarm/">Battery Alarm</a> rings when you reach your limit.</li>
<li><strong>The bottom end:</strong> plug in when you notice you're around 20%. iPhone's Low Power Mode prompt at 20% is a handy reminder.</li>
</ul>

<h2>Don't be strict about it</h2>
<p>The rule is a guideline. Charging to 100% before a long day, or dropping to 10% now and then, won't ruin your battery. It's the daily average that counts.</p>
""",
    faq=[
        ("What is the 20–80 battery rule?", "It's a habit of keeping a lithium-ion battery between about 20% and 80% charge most of the time, because the extremes cause more wear."),
        ("Does the 20–80 rule work for iPhone?", "Yes. iPhone uses a lithium-ion battery, and Apple's own Optimized Battery Charging and 80% limit follow the same idea at the top end."),
    ],
)

guide(
    "80-limit-vs-optimized-battery-charging",
    "iPhone 80% Limit vs Optimized Battery Charging",
    "The difference between Apple's 80% charge limit and Optimized Battery Charging, which iPhones have each, when each one actually stops at 80%, and which to choose.",
    "Battery guide", 5,
    """
<p class="intro">Both settings aim to keep your iPhone from sitting at 100%. They work in very different ways.</p>

<h2>Optimized Battery Charging</h2>
<p>Available on all recent iPhones. iPhone learns when you usually unplug, charges to 80%, then waits and finishes the last 20% just before you need it. Find it in <strong>Settings &gt; Battery &gt; Battery Health &amp; Charging</strong> on older models, or <strong>Settings &gt; Battery &gt; Charging</strong> on iPhone 15 and later.</p>
<ul>
<li>Only kicks in when iPhone predicts a long charge, usually overnight at a familiar place.</li>
<li>Still ends at 100%, just later.</li>
<li>Does nothing for irregular schedules or daytime charging.</li>
</ul>

<h2>The 80% limit</h2>
<p>Only on iPhone 15 and later. iPhone stops at 80% every time, wherever and whenever you charge. Newer versions of iOS let you pick a limit between 80% and 100%.</p>
<ul>
<li>Works for every charge, not just overnight.</li>
<li>You start every day at 80%, so you have a bit less battery.</li>
<li>iPhone may occasionally charge to 100% to recalibrate.</li>
</ul>

<h2>Side by side</h2>
<table>
<tr><th></th><th>Optimized Charging</th><th>80% limit</th></tr>
<tr><td>iPhones</td><td>All recent</td><td>iPhone 15 and later</td></tr>
<tr><td>Stops at</td><td>80%, then finishes to 100%</td><td>Your limit, every time</td></tr>
<tr><td>Daytime charging</td><td>Rarely helps</td><td>Always</td></tr>
<tr><td>Choose the level</td><td>No</td><td>80–100% on newer iOS</td></tr>
</table>

<h2>Which to choose</h2>
<p>If you have an iPhone 15 or later and 80% gets you through the day, use the limit. Otherwise keep Optimized Battery Charging on. On older iPhones, if you want your phone to stop at 80% for every charge, use a charge alarm such as <a href="/batteryalarm/">Battery Alarm</a> to tell you when to unplug.</p>
""",
    faq=[
        ("Which is better, Optimized Battery Charging or the 80% limit?", "The 80% limit protects the battery more, because it applies to every charge. Optimized Battery Charging only delays the last 20% when iPhone predicts a long charge, and it still ends at 100%."),
        ("Why doesn't Optimized Battery Charging stop at 80%?", "It's designed to finish charging before you unplug. It only waits at 80% when iPhone has learned your routine, usually for overnight charging at home."),
    ],
)

guide(
    "charging-iphone-overnight",
    "Is It Bad to Charge Your iPhone Overnight?",
    "What happens when you charge an iPhone overnight, why hours at 100% add up, and four ways to charge overnight without wearing out your battery faster.",
    "Battery guide", 5,
    """
<p class="intro">Charging overnight is safe: iPhone stops drawing power once it's full. The issue is battery wear, because an overnight charge usually means many hours sitting at 100%.</p>

<h2>What actually happens overnight</h2>
<p>A typical iPhone reaches 100% within two hours. If you plug in at 11pm and unplug at 7am, your battery spends roughly six hours full, topping itself up as it drifts. Do that every night, and it's thousands of hours a year at the most stressful charge level, often while warm under a pillow or in a case.</p>

<h2>Four ways to charge overnight more gently</h2>
<ol>
<li><strong>Keep Optimized Battery Charging on.</strong> Once iPhone learns your routine, it holds at 80% and finishes just before you wake up.</li>
<li><strong>Use the 80% limit</strong> on iPhone 15 and later, in Settings &gt; Battery &gt; Charging.</li>
<li><strong>Charge before bed instead.</strong> Plug in while you get ready and unplug at 80% before you sleep. <a href="/batteryalarm/">Battery Alarm</a> rings when you get there, so you don't have to keep checking.</li>
<li><strong>Keep it cool.</strong> Charge on a hard surface, not on the bed, and away from radiators.</li>
</ol>

<h2>Is it a fire risk?</h2>
<p>With a genuine or certified charger and an undamaged phone, overnight charging is designed to be safe. Don't charge under pillows or bedding, and stop using any cable or charger that's damaged or gets unusually hot.</p>
""",
    faq=[
        ("Will charging overnight overcharge my iPhone?", "No. iPhone stops charging at 100%. But staying at 100% for hours each night does wear the battery faster over time."),
        ("Should I turn on Optimized Battery Charging for overnight charging?", "Yes. It's designed for overnight charging: iPhone waits at 80% and finishes shortly before your usual wake-up time."),
    ],
)

guide(
    "iphone-battery-health",
    "iPhone Battery Health Explained",
    "How to check your iPhone's battery health and cycle count, what Maximum Capacity means, what's normal for your phone's age, and when to replace the battery.",
    "Battery guide", 6,
    """
<p class="intro">Battery Health tells you how much your battery has worn compared with when it was new. Here's how to read it and what to do about it.</p>

<h2>How to check it</h2>
<ol>
<li>Open <strong>Settings &gt; Battery</strong>.</li>
<li>Tap <strong>Battery Health</strong> (or <strong>Battery Health &amp; Charging</strong> on older iOS versions).</li>
</ol>
<p>On iPhone 15 and later, <strong>Settings &gt; General &gt; About</strong> also shows the cycle count, manufacture date and first use date.</p>

<h2>What the numbers mean</h2>
<ul>
<li><strong>Maximum Capacity</strong>: how much charge the battery holds compared with new. 90% means a full charge lasts about 90% as long as it did on day one.</li>
<li><strong>Cycle count</strong>: how many full charge cycles the battery has done. Charging from 50% to 100% twice counts as one cycle.</li>
<li><strong>Peak Performance Capability</strong>: whether iPhone is limiting performance to prevent unexpected shutdowns on a worn battery.</li>
</ul>

<h2>What's normal</h2>
<p>Apple designs iPhone batteries to keep 80% of their original capacity at 500 full cycles, or 1,000 cycles for iPhone 15 and later, under normal conditions. Most people do roughly one cycle a day, so it's normal to see the high 80s or low 90s after a year or two. Heat and long periods at 100% push it down faster.</p>

<h2>When to replace the battery</h2>
<p>Consider a replacement when Maximum Capacity drops below 80%, iPhone says the battery is significantly degraded, or your phone shuts down unexpectedly. A new battery restores full runtime and performance, and is far cheaper than a new phone.</p>

<h2>How to keep it higher for longer</h2>
<ul>
<li>Stop everyday charging around 80% (<a href="/batteryalarm/guides/stop-iphone-charging-at-80/">here's how</a>).</li>
<li>Keep your iPhone out of heat while it charges.</li>
<li>Avoid regularly running it down to 0%.</li>
</ul>
""",
    faq=[
        ("What is a good battery health percentage for an iPhone?", "Above 80% Maximum Capacity is considered normal. New phones start at 100% and typically drop a few percent a year depending on use and heat."),
        ("Can battery health go back up?", "No. Maximum Capacity reflects permanent wear. A battery replacement is the only way to get it back to 100%. Good habits slow the decline."),
        ("Where do I find my iPhone's cycle count?", "On iPhone 15 and later, in Settings > General > About, and in Settings > Battery > Battery Health."),
    ],
)

guide(
    "heat-and-iphone-battery",
    "How Heat Damages Your iPhone Battery",
    "Why heat is the biggest enemy of an iPhone battery, Apple's recommended temperatures, and practical ways to keep your phone cool while charging and using it.",
    "Battery guide", 4,
    """
<p class="intro">If there's one thing worse for a battery than sitting at 100%, it's sitting at 100% while hot. Heat speeds up the chemical reactions that permanently reduce capacity.</p>

<h2>Apple's temperature guidance</h2>
<p>Apple says iPhone works best between 0 °C and 35 °C (32 °F to 95 °F) ambient temperature, and that the ideal comfort zone is 16 °C to 22 °C (62 °F to 72 °F). Charging or storing a phone above 35 °C can permanently damage battery capacity.</p>

<h2>Common ways phones get hot</h2>
<ul>
<li>Charging under a pillow or on the bed.</li>
<li>Leaving the phone in a car or in direct sunlight.</li>
<li>Gaming, navigation or video calls while charging.</li>
<li>Thick or insulated cases during charging.</li>
<li>Fast charging in an already warm room.</li>
</ul>

<h2>How to keep it cool</h2>
<ol>
<li>Charge on a hard, open surface like a desk or nightstand.</li>
<li>Remove a thick case if the phone gets warm while charging.</li>
<li>Avoid heavy use while plugged in.</li>
<li>Never leave your phone in a hot car.</li>
<li>Unplug once you reach your target, so the battery isn't held full and warm. <a href="/batteryalarm/">Battery Alarm</a> can remind you.</li>
</ol>
<p>If your iPhone shows a temperature warning, unplug it, stop using it and move it somewhere cooler until it recovers.</p>
""",
    faq=[
        ("What temperature is bad for an iPhone battery?", "Apple says ambient temperatures above 35 °C (95 °F) can permanently damage battery capacity, especially while charging."),
        ("Does a case make my iPhone hotter when charging?", "Some thick or insulated cases can trap heat. If your phone gets warm while charging, take the case off."),
    ],
)

guide(
    "fast-charging-battery-health",
    "Does Fast Charging Damage Your iPhone Battery?",
    "How iPhone fast charging works, why it slows down after about 50–80%, whether fast or wireless charging causes more wear, and how to charge in the healthiest way.",
    "Battery guide", 4,
    """
<p class="intro">Fast charging is designed to be safe for your iPhone. The real factors are heat and how long the battery sits full, not the charger's speed on its own.</p>

<h2>How iPhone fast charging works</h2>
<p>With a USB-C power adapter of about 20W or more, iPhone can charge to around 50% in roughly 30 minutes. It charges fastest when the battery is low, then slows down as it fills, and trickles the last stretch to protect the cell. That's why the first half is quick and the last 20% takes so long.</p>

<h2>Does it cause more wear?</h2>
<p>iPhone manages charging speed to protect the battery, so fast charging itself isn't a problem. Faster charging can create more heat, though, and heat is what wears batteries. If your phone gets hot while fast charging, a slower charger or a cooler spot helps.</p>

<h2>What about wireless and MagSafe?</h2>
<p>Wireless charging is convenient but less efficient, so more energy is lost as heat. It's fine to use. Just keep the phone and charger in an open, cool spot and take off thick cases.</p>

<h2>The healthiest way to charge</h2>
<ul>
<li>Use a good charger and cable.</li>
<li>Keep the phone cool while charging.</li>
<li>Unplug around 80% for everyday use. Conveniently, that's before the slow trickle phase, so you save time too.</li>
</ul>
""",
    faq=[
        ("Is fast charging bad for an iPhone?", "No. iPhone controls how fast it charges to protect the battery. Keep it cool, because heat is what causes wear."),
        ("Why does my iPhone charge slowly after 80%?", "iPhone deliberately slows charging as the battery fills, to reduce stress on the cell. The last 20% always takes longer."),
    ],
)

guide(
    "make-iphone-battery-last-longer",
    "How to Make Your iPhone Battery Last Longer",
    "Practical settings and habits to get more hours out of each charge and more years out of your iPhone battery, from screen brightness to charge limits.",
    "Battery guide", 6,
    """
<p class="intro">There are two kinds of battery life: how long a charge lasts today, and how long the battery stays healthy over the years. Here's how to improve both.</p>

<h2>More hours from each charge</h2>
<ul>
<li><strong>Turn on Auto-Brightness</strong> in Settings &gt; Accessibility &gt; Display &amp; Text Size. The screen is often the biggest power user.</li>
<li><strong>Use Dark Mode</strong> on iPhones with OLED displays.</li>
<li><strong>Check Settings &gt; Battery</strong> to see which apps use the most power, and limit the worst offenders.</li>
<li><strong>Turn off Background App Refresh</strong> for apps that don't need it, in Settings &gt; General.</li>
<li><strong>Review Location Services</strong> and set rarely used apps to "While Using" or "Never".</li>
<li><strong>Use Low Power Mode</strong> when you need to stretch a charge.</li>
<li><strong>Weak signal drains power.</strong> Use Wi-Fi where you can, and Airplane Mode in places with no coverage.</li>
</ul>

<h2>More years from your battery</h2>
<ul>
<li><strong>Stop at 80%</strong> for everyday charging. See <a href="/batteryalarm/guides/stop-iphone-charging-at-80/">how to stop your iPhone charging at 80%</a>.</li>
<li><strong>Keep it cool</strong>, especially while charging.</li>
<li><strong>Avoid running to 0%</strong> regularly.</li>
<li><strong>Keep iOS up to date</strong>, as updates often include battery improvements.</li>
<li><strong>Store at around 50%</strong> if you won't use the phone for a while.</li>
</ul>

<h2>Things that don't help</h2>
<p>Force-quitting apps from the app switcher usually doesn't save battery and can even use more, because apps have to relaunch from scratch. Battery "calibration" rituals aren't needed on modern iPhones either.</p>
""",
    faq=[
        ("Does closing apps save battery on iPhone?", "Usually not. iOS manages background apps efficiently, and relaunching apps from scratch can use more power. Close an app only if it's misbehaving."),
        ("What drains iPhone battery the most?", "Usually the screen, weak mobile signal, location services and apps running in the background. Settings > Battery shows which apps use the most."),
    ],
)

# ---------------------------------------------------------------------------
# App guides
# ---------------------------------------------------------------------------

guide(
    "set-up-battery-alarm",
    "How to Set Up Battery Alarm",
    "Get started with Battery Alarm: choose your charge limit, pick an alarm sound, set the alarm and make sure you hear it. Takes under a minute.",
    "App guide", 3,
    """
<p class="intro">Battery Alarm rings when your iPhone reaches the charge level you choose, so you know exactly when to unplug. Here's how to set it up.</p>

<div class="shot"><img src="/batteryalarm/img/home.webp" alt="Battery Alarm home screen showing 70% current charge and a charge limit slider set to 80%." width="660" height="1380" loading="lazy"></div>

<h2>1. Choose your charge limit</h2>
<p>Drag the <strong>Charge Limit</strong> slider, or tap one of the quick buttons (20%, 40%, 60% or 80%). 80% is a good everyday limit for battery health.</p>

<h2>2. Pick a sound</h2>
<p>Tap <strong>Alert Sound</strong> to choose from the built-in alarm sounds. With Pro you can also use iOS system sounds or any sound file of your own.</p>

<h2>3. Plug in and tap Set Alarm</h2>
<p>Plug in your charger and tap <strong>Set Alarm</strong>. The alarm screen shows your current charge and the level it will ring at.</p>

<h2>4. Leave Battery Alarm running</h2>
<p>You can lock your phone or switch to other apps. Just don't swipe Battery Alarm away in the app switcher, because the alarm needs the app running to ring.</p>

<h2>5. Unplug when it rings</h2>
<p>When your battery hits the limit, the alarm rings. Unplug your phone and the alarm stops by itself, or tap to stop it.</p>

<h2>Make sure you hear it</h2>
<ul>
<li>The alarm plays at your <strong>media volume</strong>. Turn it up with the volume buttons. Battery Alarm warns you on the alarm screen if the volume is low.</li>
<li>iPhone reports battery level to apps in small steps, so the alarm may ring a moment after the status bar shows your limit.</li>
</ul>
<p>Tired of setting it every time? With Pro, Battery Alarm can <a href="/batteryalarm/guides/auto-start-battery-alarm/">start automatically whenever you plug in</a>.</p>
""",
    faq=[
        ("Does Battery Alarm work when my iPhone is locked?", "Yes. Set the alarm, then lock your phone or use other apps. Just don't swipe Battery Alarm away in the app switcher."),
        ("Why is the alarm quiet?", "The alarm plays at your media volume, which apps can't raise. Turn the volume up with the side buttons before you walk away."),
        ("Can Battery Alarm stop my iPhone from charging?", "No. iPhone doesn't allow apps to control charging. Battery Alarm tells you when to unplug."),
    ],
    steps=("Set a charge alarm with Battery Alarm", [
        "Choose your charge limit with the slider or a quick button, such as 80%.",
        "Tap Alert Sound and pick an alarm sound.",
        "Plug in your charger and tap Set Alarm.",
        "Leave Battery Alarm running in the background; don't swipe it away.",
        "Unplug when the alarm rings; unplugging stops the alarm.",
    ]),
)

guide(
    "auto-start-battery-alarm",
    "Start Battery Alarm Automatically When You Plug In",
    "Set up a Shortcuts automation so Battery Alarm opens and sets your charge alarm every time you connect a charger. Step-by-step for iOS 17 and later.",
    "App guide", 4,
    """
<p class="intro">The most common reason for overcharging is simply forgetting to set the alarm. With Battery Alarm Pro and a one-time Shortcuts automation, the alarm sets itself every time you plug in.</p>

<h2>What you need</h2>
<ul>
<li>Battery Alarm Pro.</li>
<li>The Shortcuts app (built into iOS).</li>
</ul>

<h2>Set it up (newer iOS versions)</h2>
<ol>
<li>In Battery Alarm, go to <strong>Settings &gt; Auto-Start</strong> and tap <strong>Open Shortcuts</strong>, then tap <strong>Edit</strong> at the top right.</li>
<li>Tap <strong>Automation</strong>, then choose <strong>Charger</strong>.</li>
<li>Search for <strong>Battery Alarm</strong> and tap <strong>Start Charge Alarm</strong>.</li>
<li>Tap <strong>&lsaquo;</strong> to save. That's it.</li>
</ol>

<h2>Set it up (Shortcuts Automation tab)</h2>
<ol>
<li>Open the <strong>Shortcuts</strong> app, go to the <strong>Automation</strong> tab and tap <strong>+</strong>.</li>
<li>Choose <strong>Charger</strong>, tick <strong>Is Connected</strong> and <strong>Run Immediately</strong>, then tap <strong>Next</strong>.</li>
<li>Tap <strong>New Blank Automation</strong>, add the <strong>Start Charge Alarm</strong> action from Battery Alarm, and tap <strong>Done</strong>.</li>
</ol>

<h2>What happens next</h2>
<p>Every time you connect a charger, Battery Alarm opens and sets your alarm at your saved charge limit. It opens because the alarm needs the app running, just as when you set it yourself. Unplug when it rings.</p>

<h2>Tips</h2>
<ul>
<li>Make sure <strong>Run Immediately</strong> is on, otherwise iOS asks for confirmation every time.</li>
<li>Change your limit in Battery Alarm whenever you like. The automation always uses the current one.</li>
<li>To stop auto-start, delete the automation in the Shortcuts app.</li>
</ul>
""",
    faq=[
        ("Can Battery Alarm start by itself when I plug in?", "Yes, with Battery Alarm Pro. Create a Shortcuts automation for when the charger is connected that runs Battery Alarm's Start Charge Alarm action."),
        ("Why does Battery Alarm open when I plug in?", "The alarm needs the app running to ring, so the automation opens Battery Alarm and sets the alarm. You can lock your phone afterwards."),
    ],
    steps=("Start Battery Alarm automatically when you plug in", [
        "Open the Shortcuts app, go to the Automation tab and tap +.",
        "Choose Charger, tick Is Connected and Run Immediately, then tap Next.",
        "Tap New Blank Automation, add the Start Charge Alarm action from Battery Alarm, and tap Done.",
    ]),
)

guide(
    "iphone-battery-on-apple-watch",
    "See Your iPhone Battery on Your Apple Watch",
    "Apple Watch doesn't show your iPhone's battery level by default. Here's how to see it on your watch face with Battery Alarm's complication, and set the alarm from your wrist.",
    "App guide", 3,
    """
<p class="intro">Your iPhone can show your Apple Watch battery, but not the other way round. Battery Alarm adds your iPhone's charge to your watch face and lets you set the alarm from your wrist.</p>

<div class="watches">
<img src="/batteryalarm/img/watch-1.webp" alt="Apple Watch showing the iPhone battery at 50% with an 80% target." width="416" height="496" loading="lazy">
<img src="/batteryalarm/img/watch-2.webp" alt="Battery Alarm complication on an Apple Watch face." width="416" height="496" loading="lazy">
<img src="/batteryalarm/img/watch-3.webp" alt="Setting the Battery Alarm charge limit on Apple Watch." width="416" height="496" loading="lazy">
</div>

<h2>Add the complication</h2>
<ol>
<li>Install Battery Alarm on your iPhone. The watch app installs with it (or from the App Store on your watch).</li>
<li>On your watch, touch and hold the watch face, then tap <strong>Edit</strong>.</li>
<li>Swipe to the complications screen, tap a slot and choose <strong>Battery Alarm</strong>.</li>
</ol>
<p>Your iPhone's battery percentage now shows on your watch face.</p>

<h2>Set the alarm from your wrist</h2>
<p>Open Battery Alarm on your Apple Watch to see your iPhone's charge, adjust the charge limit with the Digital Crown, and set or cancel the alarm. Handy when your phone is charging across the room.</p>

<h2>Why the number can lag</h2>
<p>Watch faces update on a schedule set by watchOS, and iPhone reports its battery level in small steps. The complication may be a little behind your iPhone's status bar.</p>
""",
    faq=[
        ("Can I see my iPhone battery on my Apple Watch?", "Not with Apple's built-in features. Battery Alarm adds a complication that shows your iPhone's battery percentage on your watch face."),
        ("Can I set Battery Alarm from my Apple Watch?", "Yes. The Battery Alarm watch app shows your iPhone's charge, lets you change the limit with the Digital Crown, and set or cancel the alarm."),
    ],
)

guide(
    "lock-screen-and-widgets",
    "Battery Alarm Widgets and Lock Screen Live Activity",
    "Add Battery Alarm's Home Screen widget to see your target and arm the alarm without opening the app, and turn on the Live Activity to follow your charge on the Lock Screen.",
    "App guide", 3,
    """
<p class="intro">Battery Alarm puts your charge limit on your Home Screen and, with Pro, your live charge on your Lock Screen.</p>

<div class="shot"><img src="/batteryalarm/img/widget.webp" alt="Battery Alarm Home Screen widget showing an 80% target charge level with decrease and increase buttons." width="660" height="1380" loading="lazy"></div>

<h2>Add the Home Screen widget</h2>
<ol>
<li>Touch and hold an empty area of your Home Screen until the apps jiggle.</li>
<li>Tap <strong>Edit</strong>, then <strong>Add Widget</strong>.</li>
<li>Search for <strong>Battery Alarm</strong>, pick a size and tap <strong>Add Widget</strong>.</li>
</ol>
<p>The widget shows your target charge level. You can raise or lower it with the buttons, without opening the app.</p>

<h2>Turn on the Lock Screen Live Activity (Pro)</h2>
<p>The Live Activity shows your charge on the Lock Screen and in the Dynamic Island while the alarm is set, including an estimate of when you'll reach your limit.</p>
<ol>
<li>Set the alarm in Battery Alarm.</li>
<li>On the alarm screen, turn on the <strong>Lock Screen</strong> switch.</li>
</ol>
<p>Battery Alarm remembers your choice for next time. Live Activities need iOS 16.2 or later on iPhone; they aren't available on iPad. If the switch is missing, check that Live Activities are allowed for Battery Alarm in Settings.</p>

<h2>Charge time estimate</h2>
<p>With Pro, the alarm screen estimates when you'll reach your limit. It measures your charging speed once the battery has gone up a few percent, so it can take a few minutes to appear. After a few charges, Battery Alarm uses your history to estimate straight away.</p>
""",
    faq=[
        ("Does Battery Alarm have a widget?", "Yes. Battery Alarm has Home Screen widgets that show your target charge level and let you adjust it without opening the app."),
        ("Why does the charge estimate say Estimating?", "Battery Alarm measures your charging speed from how quickly the level rises. iPhone reports battery level in steps, so it needs the battery to go up a few percent first."),
    ],
)

guide(
    "battery-alarm-not-ringing",
    "Battery Alarm Not Ringing? How to Fix It",
    "If Battery Alarm didn't ring or was too quiet, check these common causes: media volume, the app being swiped away, Bluetooth audio, and battery level steps.",
    "App guide", 4,
    """
<p class="intro">Almost every missed alarm comes down to one of a few simple things. Work through this list.</p>

<h2>1. The media volume is low</h2>
<p>Battery Alarm plays at your media volume, not the ringer volume, and iOS doesn't let apps turn it up. Press the volume up button before you walk away. The alarm screen shows a warning when the volume is low.</p>

<h2>2. The app was swiped away</h2>
<p>If you close Battery Alarm from the app switcher, iOS stops it and the alarm can't ring. Locking your phone or switching apps is fine; swiping it away isn't. With Pro's <a href="/batteryalarm/guides/auto-start-battery-alarm/">auto-start</a>, the alarm sets itself again every time you plug in.</p>

<h2>3. Audio went to headphones or a speaker</h2>
<p>If AirPods or a Bluetooth speaker are connected, the alarm plays there. Disconnect them, or keep them nearby.</p>

<h2>4. It rang a moment later than expected</h2>
<p>iPhone reports battery level to apps in steps, so Battery Alarm may see the new level shortly after your status bar does. The alarm rings as soon as iOS reports your limit.</p>

<h2>5. You were already above your limit</h2>
<p>If your battery was already above the limit when you set the alarm, raise the limit or let the battery drain a little first.</p>

<h2>Still not working?</h2>
<p>Update Battery Alarm to the latest version from the App Store and restart your iPhone. If it still doesn't ring, email <a href="mailto:support@bytehood.com">support@bytehood.com</a> with your iPhone model and iOS version.</p>
""",
    faq=[
        ("Why didn't Battery Alarm ring?", "The most common reasons are low media volume, the app being swiped away in the app switcher, or audio going to connected headphones."),
        ("Does Battery Alarm work in silent mode?", "The alarm plays at your media volume. Make sure the media volume is up with the side buttons; the alarm screen warns you when it's low."),
    ],
)


# ---------------------------------------------------------------------------
# Shared page parts
# ---------------------------------------------------------------------------

CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#0B111E;--bg2:#111A2C;--ink:#F5F7FB;--body:#C5CDDC;--muted:#8E99AE;--line:rgba(255,255,255,.09);--amber:#FFB300;--amber2:#FFCC4D}
html{color-scheme:dark;-webkit-text-size-adjust:100%}
body{font-family:system-ui,-apple-system,"Helvetica Neue",Helvetica,Arial,sans-serif;background:var(--bg);color:var(--body);font-size:18px;line-height:1.7}
img{display:block;max-width:100%;height:auto}
a{color:var(--amber2);text-underline-offset:3px}
.bar{border-bottom:1px solid var(--line);background:rgba(11,17,30,.82);position:sticky;top:0;z-index:5;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}
.bar .in{max-width:1100px;margin:0 auto;padding:0 24px;height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:18px}
.brand img{width:32px;height:32px;border-radius:8px}
.navr{display:flex;align-items:center;gap:20px}
.navlink{color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}
.pill{background:var(--amber);color:#0B111E;text-decoration:none;font-weight:700;font-size:15px;padding:8px 15px;border-radius:999px;white-space:nowrap}
main{max-width:720px;margin:0 auto;padding:56px 24px 40px}
.crumbs{font-size:14px;color:var(--muted);margin-bottom:22px}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--ink)}
.kind{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--amber);margin-bottom:14px}
h1{color:var(--ink);font-size:clamp(32px,5.4vw,50px);line-height:1.08;letter-spacing:-.035em;font-weight:800}
.meta{color:var(--muted);font-size:15px;margin:16px 0 36px}
h2{color:var(--ink);font-size:26px;line-height:1.25;letter-spacing:-.02em;margin:48px 0 12px;font-weight:800}
p+p,ul+p,ol+p,.tablewrap+p{margin-top:16px}
.intro{font-size:21px;color:var(--ink);line-height:1.55}
ul,ol{padding-left:1.3em;margin-top:12px}
li+li{margin-top:8px}
strong{color:var(--ink)}
table{width:100%;border-collapse:collapse;margin-top:16px;font-size:16px}
th,td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--ink);font-size:14px;letter-spacing:.02em}
.tablewrap{overflow-x:auto}
.shot{margin:34px auto;max-width:280px;border-radius:40px;padding:9px;background:linear-gradient(160deg,#28324A,#0D1320);box-shadow:0 30px 60px -25px rgba(0,0,0,.8)}
.shot img{border-radius:32px}
.watches{display:flex;gap:14px;justify-content:center;margin:34px 0}
.watches img{width:30%;max-width:170px;border-radius:26%/22%;border:7px solid #1E2638}
.faq{margin-top:56px;border-top:1px solid var(--line);padding-top:8px}
.faq h3{color:var(--ink);font-size:19px;margin:26px 0 6px}
.cta{margin:64px 0 0;border:1px solid rgba(255,179,0,.3);border-radius:26px;padding:30px;display:flex;gap:22px;align-items:center;background:linear-gradient(160deg,rgba(255,179,0,.16),rgba(255,179,0,.03) 60%),var(--bg2)}
.cta img.icon{width:76px;height:76px;border-radius:18px;flex:none}
.cta h2{margin:0 0 6px;font-size:22px}
.cta p{font-size:16px;margin:0 0 14px}
.cta .badge img{height:46px;width:auto}
@media (max-width:560px){.cta{flex-direction:column;align-items:flex-start}.navlink{display:none}}
.more{margin-top:56px}
.more ul{list-style:none;padding:0;display:grid;gap:10px}
.more a{display:block;padding:14px 18px;border:1px solid var(--line);border-radius:14px;text-decoration:none;color:var(--ink);font-weight:600}
.more a:hover{border-color:rgba(255,179,0,.45)}
.grid{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin-top:20px}
.grid li+li{margin:0}
.grid a{display:block;height:100%;padding:22px;border:1px solid var(--line);border-radius:20px;text-decoration:none;background:var(--bg2)}
.grid a:hover{border-color:rgba(255,179,0,.45)}
.grid .k{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--amber)}
.grid b{display:block;color:var(--ink);font-size:19px;line-height:1.3;margin:8px 0}
.grid span.d{color:var(--muted);font-size:15px;line-height:1.5}
.sec{margin-top:48px}
.sec h2{margin-top:0}
footer{border-top:1px solid var(--line);margin-top:72px;padding:32px 24px 48px;color:var(--muted);font-size:14px;text-align:center}
footer a{color:var(--body);text-decoration:none;margin:0 10px}
.note{margin-top:12px;color:#6F7A90}
"""

ORG = {"@type": "Organization", "@id": f"{BASE}/#org", "name": "Bytehood Ltd", "url": f"{BASE}/", "email": "support@bytehood.com"}

APP_LD = {
    "@type": "MobileApplication",
    "@id": f"{APP_URL}#app",
    "name": "Battery Alarm",
    "alternateName": ["Battery Phone Guard + Widget", "Battery Alarm: Charge Limit Alarm"],
    "description": "An iPhone app that rings when your battery reaches the charge level you choose, such as 80%, so you can unplug and keep your battery healthy. Includes Home Screen widgets, an Apple Watch app and complication showing your iPhone battery, and Pro features: automatic start when you plug in, a Lock Screen Live Activity, a charge time estimate and charging history.",
    "operatingSystem": "iOS 15 or later, watchOS",
    "applicationCategory": "UtilitiesApplication",
    "url": APP_URL,
    "downloadUrl": STORE,
    "installUrl": STORE,
    "image": f"{BASE}/batteryalarm/img/icon-512.jpg",
    "screenshot": [f"{BASE}/batteryalarm/img/{n}.webp" for n in ("home", "alarm", "widget", "sounds")],
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
               "description": "Free to download. Battery Alarm Pro is available as a monthly or yearly subscription, or a one-time lifetime purchase."},
    "inLanguage": ["en", "de", "es", "es-MX", "fr", "it", "ja", "ko", "nl", "pl", "pt-BR", "ru", "sv", "tr", "zh-Hans", "zh-Hant"],
    "publisher": {"@id": f"{BASE}/#org"},
}

CTA = f"""<aside class="cta">
  <img class="icon" src="/batteryalarm/img/icon-180.png" alt="Battery Alarm app icon" width="76" height="76" loading="lazy">
  <div>
    <h2>Unplug at the right moment with Battery Alarm</h2>
    <p>Choose your limit, plug in, and get a loud alarm when your iPhone gets there. Widgets, Apple Watch and auto-start. Free to download.</p>
    <a class="badge" href="{STORE}"><img src="/batteryalarm/img/appstore-badge.svg" alt="Download on the App Store" width="138" height="46"></a>
  </div>
</aside>"""

FOOTER = """<footer>
  <div><a href="/batteryalarm/">Battery Alarm</a><a href="/batteryalarm/guides/">Guides</a><a href="/app-store-privacy-policy.html">Privacy</a><a href="/battery-alarm.html">Terms</a><a href="mailto:support@bytehood.com">Support</a></div>
  <p class="note">&copy; 2026 <a href="/" style="margin:0">Bytehood Ltd</a>. Apple, iPhone, Apple Watch and iOS are trademarks of Apple Inc. Battery Alarm is not affiliated with Apple.</p>
</footer>"""


def head(title, description, url, jsonld, og_type="article", extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Bytehood">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{BASE}/batteryalarm/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Battery Alarm: unplug at 80% and keep your iPhone battery healthy.">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@shuaibkhanx">
<meta name="theme-color" content="#0B111E">
<link rel="icon" href="/batteryalarm/img/icon-180.png" type="image/png">
<link rel="apple-touch-icon" href="/batteryalarm/img/icon-180.png">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
{extra}<script type="application/ld+json">
{json.dumps(jsonld, indent=1, ensure_ascii=False)}
</script>
</head>"""


def bar():
    return f"""<header class="bar"><div class="in">
  <a class="brand" href="/batteryalarm/"><img src="/batteryalarm/img/icon-180.png" alt="" width="32" height="32">Battery Alarm</a>
  <div class="navr"><a class="navlink" href="/batteryalarm/guides/">Guides</a><a class="pill" href="{STORE}">Get the app</a></div>
</div></header>"""


def wrap_tables(s):
    return s.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


# ---------------------------------------------------------------------------
# App page
# ---------------------------------------------------------------------------

APP_FAQ = [
    ("What does Battery Alarm do?", "Battery Alarm rings when your iPhone's battery reaches the level you choose, such as 80%, so you know when to unplug. Stopping around 80% instead of 100% reduces battery wear over time."),
    ("Can Battery Alarm stop my iPhone from charging?", "No app can stop iPhone charging; iOS doesn't allow it. Battery Alarm tells you, loudly, when to unplug. On iPhone 15 and later you can also use Apple's built-in charge limit in Settings > Battery > Charging."),
    ("Does the alarm work when my phone is locked?", "Yes. Set the alarm, then lock your phone or use other apps. Keep Battery Alarm open in the background; don't swipe it away in the app switcher."),
    ("Can it start automatically when I plug in?", "Yes, with Pro. A one-time Shortcuts automation opens Battery Alarm and sets the alarm every time you connect a charger."),
    ("Can I see my iPhone battery on my Apple Watch?", "Yes. Battery Alarm includes an Apple Watch app and a watch face complication that shows your iPhone's battery percentage, and you can set the alarm from your wrist."),
    ("Is Battery Alarm free?", "Yes, it's free to download with the charge alarm, built-in sounds, widgets and the Apple Watch app. Pro adds auto-start, the Lock Screen Live Activity, charge time estimates, charging history, premium and custom sounds, and removes ads. Pro is available monthly, yearly or as a one-time purchase."),
    ("Do I need an account?", "No. There's no sign-up. Your settings and charging history stay on your device."),
]


def app_page():
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for i, (q, a) in enumerate(APP_FAQ))
    featured = ["stop-iphone-charging-at-80", "is-charging-to-100-bad", "set-up-battery-alarm", "auto-start-battery-alarm"]
    by_slug = {g["slug"]: g for g in GUIDES}
    cards = "".join(
        f'<li><a href="/batteryalarm/guides/{s}/"><b>{esc(by_slug[s]["title"])}</b><span>{esc(by_slug[s]["description"].split(". ")[0])}.</span></a></li>'
        for s in featured)
    jsonld = {"@context": "https://schema.org", "@graph": [
        APP_LD, ORG,
        {"@type": "WebPage", "@id": APP_URL, "url": APP_URL, "name": "Battery Alarm for iPhone",
         "about": {"@id": f"{APP_URL}#app"}, "publisher": {"@id": f"{BASE}/#org"}, "dateModified": UPDATED},
        faq_ld(APP_FAQ)]}
    title = "Battery Alarm: iPhone Charge Limit Alarm at 80% | Battery Health"
    desc = "Battery Alarm rings when your iPhone reaches 80%, or any level you choose, so you unplug on time and keep your battery healthy. Auto-start when you plug in, widgets, Lock Screen and Apple Watch. Free."
    return head(title, desc, APP_URL, jsonld, og_type="website",
                extra='<link rel="preload" as="image" href="/batteryalarm/img/alarm.webp" fetchpriority="high">\n<script>document.documentElement.classList.add(\'js\')</script>\n') + f"""
<!-- System fonts only, so reading this page sends nothing to a font service. No analytics. -->
<style>
  *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
  :root{{--bg:#0B111E;--bg2:#111A2C;--ink:#F5F7FB;--body:#C5CDDC;--muted:#8E99AE;--line:rgba(255,255,255,.09);--amber:#FFB300;--amber2:#FFCC4D;--navy:#0E1729}}
  html{{color-scheme:dark;-webkit-text-size-adjust:100%;scroll-behavior:smooth}}
  body{{font-family:system-ui,-apple-system,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif;background:var(--bg);color:var(--body);font-size:18px;line-height:1.6;overflow-x:hidden}}
  img{{display:block;max-width:100%;height:auto}}
  a{{color:var(--amber2);text-underline-offset:3px}}
  .wrap{{max-width:1160px;margin:0 auto;padding:0 24px}}
  h1,h2,h3{{color:var(--ink);font-weight:800;letter-spacing:-.035em;line-height:1.04}}
  h2{{font-size:clamp(34px,5.2vw,58px)}}
  h3{{font-size:22px;letter-spacing:-.02em;line-height:1.2}}
  .eyebrow{{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--amber);margin-bottom:16px}}
  .lede{{font-size:clamp(18px,2vw,21px);max-width:34em}}

  nav{{position:fixed;inset:0 0 auto 0;z-index:20;transition:background .3s,border-color .3s;border-bottom:1px solid transparent}}
  nav.scrolled{{background:rgba(11,17,30,.75);-webkit-backdrop-filter:saturate(160%) blur(18px);backdrop-filter:saturate(160%) blur(18px);border-color:var(--line)}}
  nav .wrap{{display:flex;align-items:center;justify-content:space-between;height:68px}}
  .brand{{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:19px;letter-spacing:-.02em}}
  .brand img{{width:34px;height:34px;border-radius:9px}}
  .navr{{display:flex;align-items:center;gap:22px}}
  .navlink{{color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}}
  .pill{{display:inline-flex;align-items:center;background:var(--amber);color:#0B111E;text-decoration:none;font-weight:700;font-size:15px;padding:9px 16px;border-radius:999px;transition:transform .15s}}
  .pill:hover{{transform:translateY(-1px)}}

  .hero{{position:relative;padding:150px 0 90px;overflow:hidden;isolation:isolate}}
  .hero::before{{content:"";position:absolute;inset:-20% -10% auto auto;width:900px;height:900px;background:radial-gradient(closest-side,rgba(255,179,0,.22),transparent 70%);z-index:-1}}
  .hero .wrap{{display:grid;grid-template-columns:1.1fr .9fr;gap:56px;align-items:center}}
  .hero h1{{font-size:clamp(44px,6vw,82px);margin-bottom:22px}}
  .hero h1 span{{color:var(--amber)}}
  .cta{{display:flex;flex-wrap:wrap;align-items:center;gap:18px 22px;margin-top:34px}}
  .badge img{{height:56px;width:auto}}
  .cta small{{color:var(--muted);font-size:15px;line-height:1.4}}
  .hero .stage{{position:relative;display:flex;justify-content:center}}
  .ring{{position:absolute;width:min(520px,95%);aspect-ratio:1;border-radius:50%;top:50%;left:50%;transform:translate(-50%,-50%);
    background:conic-gradient(var(--amber) 0 80%,rgba(255,255,255,.07) 80% 100%);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 14px),#000 calc(100% - 13px));mask:radial-gradient(farthest-side,transparent calc(100% - 14px),#000 calc(100% - 13px));opacity:.55;z-index:-1}}
  @media (max-width:900px){{.hero{{padding:120px 0 64px}}.hero .wrap{{grid-template-columns:1fr;gap:56px}}.hero .stage{{order:2}}}}

  .phone{{position:relative;border-radius:46px;padding:10px;background:linear-gradient(160deg,#2A3550,#0C1220);box-shadow:0 40px 80px -30px rgba(0,0,0,.85),0 0 0 1px rgba(255,255,255,.08) inset}}
  .phone img{{border-radius:37px;width:100%;aspect-ratio:660/1380;object-fit:cover}}
  .hero .phone{{width:min(330px,78vw)}}

  .facts{{border-block:1px solid var(--line);background:var(--bg2)}}
  .facts ul{{list-style:none;display:grid;grid-template-columns:repeat(4,1fr)}}
  .facts li{{padding:28px 20px;text-align:center;border-left:1px solid var(--line)}}
  .facts li:first-child{{border-left:0}}
  .facts b{{display:block;color:var(--ink);font-size:clamp(26px,3.2vw,38px);font-weight:800;letter-spacing:-.03em;line-height:1.1}}
  .facts span{{font-size:15px;color:var(--muted)}}
  @media (max-width:720px){{.facts ul{{grid-template-columns:1fr 1fr}}.facts li:nth-child(3){{border-left:0}}.facts li:nth-child(n+3){{border-top:1px solid var(--line)}}}}

  section{{padding:120px 0}}
  @media (max-width:720px){{section{{padding:84px 0}}}}
  .head{{max-width:760px;margin-bottom:64px}}
  .head .lede{{margin-top:18px}}
  .steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}}
  .step .phone{{max-width:290px;margin:0 auto 30px}}
  .step .num{{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;font-weight:800;font-size:15px;color:#0B111E;background:var(--amber);margin-bottom:14px}}
  .step p{{margin-top:8px}}
  .step:nth-child(2) .phone{{box-shadow:0 40px 90px -30px rgba(255,179,0,.45),0 0 0 1px rgba(255,255,255,.08) inset}}
  @media (max-width:900px){{.steps{{grid-template-columns:1fr;gap:72px;max-width:420px;margin:0 auto}}}}

  .band{{background:radial-gradient(1000px 520px at 75% 45%,rgba(255,179,0,.14),transparent 70%),var(--bg2);border-block:1px solid var(--line);overflow:hidden}}
  .split{{display:grid;grid-template-columns:1fr 1.05fr;gap:64px;align-items:center}}
  .split>*{{min-width:0}}
  .ticks{{list-style:none;margin-top:28px;display:grid;gap:14px}}
  .ticks li{{position:relative;padding-left:34px}}
  .ticks li::before{{content:"";position:absolute;left:0;top:3px;width:22px;height:22px;border-radius:50%;background:var(--amber) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230B111E' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4 8-9'/%3E%3C/svg%3E") center/14px no-repeat}}
  .tag{{display:inline-block;margin-left:6px;font-size:11px;font-weight:800;letter-spacing:.08em;color:#0B111E;background:var(--amber);border-radius:6px;padding:1px 6px;vertical-align:2px}}
  .flow{{counter-reset:s;list-style:none;display:grid;gap:14px;margin-top:28px}}
  .flow li{{counter-increment:s;display:flex;gap:16px;align-items:flex-start;padding:18px 20px;border:1px solid var(--line);border-radius:18px;background:rgba(255,255,255,.02)}}
  .flow li::before{{content:counter(s);flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:rgba(255,179,0,.15);color:var(--amber);font-weight:800;font-size:15px}}
  .watches{{display:flex;gap:22px;justify-content:center;align-items:center}}
  .wface{{width:clamp(120px,14vw,180px);border-radius:28%/24%;padding:8px;background:linear-gradient(160deg,#323C55,#0F1522);box-shadow:0 30px 60px -20px rgba(0,0,0,.8),0 0 0 1px rgba(255,255,255,.1) inset}}
  .wface img{{border-radius:24%/20%;aspect-ratio:416/496;object-fit:cover;width:100%}}
  .wface.big{{width:clamp(150px,18vw,230px);transform:translateY(-22px)}}
  .duo{{display:flex;gap:28px;justify-content:center}}
  .duo .phone{{width:min(46%,280px)}}
  .duo .phone:last-child{{transform:translateY(48px)}}
  @media (max-width:900px){{.split{{grid-template-columns:1fr;gap:56px}}.split .media{{order:-1}}.wface{{width:27vw;padding:6px}}.wface.big{{width:34vw;transform:translateY(-12px)}}}}

  .science{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}}
  .science div{{padding:28px;border:1px solid var(--line);border-radius:24px;background:var(--bg2)}}
  .science b{{display:block;color:var(--amber);font-size:40px;font-weight:800;letter-spacing:-.03em;line-height:1}}
  .science h3{{margin:14px 0 8px}}
  .science p{{font-size:16px}}
  @media (max-width:900px){{.science{{grid-template-columns:1fr}}}}

  .plans{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}
  .plan{{border:1px solid var(--line);border-radius:28px;padding:36px;background:var(--bg2)}}
  .plan.pro{{background:linear-gradient(160deg,rgba(255,179,0,.18),rgba(255,179,0,.03) 60%),var(--bg2);border-color:rgba(255,179,0,.35)}}
  .plan h3{{font-size:28px}}
  .plan .sub{{color:var(--muted);margin:6px 0 22px;font-size:16px}}
  .plan.pro .sub{{color:var(--amber2)}}
  .plan ul{{list-style:none;display:grid;gap:12px}}
  .plan li{{padding-left:28px;position:relative}}
  .plan li::before{{content:"";position:absolute;left:0;top:.55em;width:14px;height:8px;border-left:2.5px solid var(--amber);border-bottom:2.5px solid var(--amber);transform:rotate(-45deg)}}
  @media (max-width:820px){{.plans{{grid-template-columns:1fr}}}}

  .faq{{max-width:820px}}
  details{{border-top:1px solid var(--line)}}
  details:last-child{{border-bottom:1px solid var(--line)}}
  summary{{list-style:none;cursor:pointer;padding:24px 44px 24px 0;position:relative;color:var(--ink);font-weight:700;font-size:20px;letter-spacing:-.01em}}
  summary::-webkit-details-marker{{display:none}}
  summary::after{{content:"";position:absolute;right:6px;top:50%;width:12px;height:12px;border-right:2.5px solid var(--amber);border-bottom:2.5px solid var(--amber);transform:translateY(-70%) rotate(45deg);transition:transform .2s}}
  details[open] summary::after{{transform:translateY(-30%) rotate(225deg)}}
  details p{{padding:0 0 26px;max-width:40em}}

  .gl{{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}}
  .gl a{{display:block;height:100%;padding:22px;border:1px solid var(--line);border-radius:20px;background:var(--bg2);text-decoration:none;transition:border-color .2s}}
  .gl a:hover{{border-color:rgba(255,179,0,.45)}}
  .gl b{{display:block;color:var(--ink);font-size:18px;line-height:1.3;margin-bottom:8px}}
  .gl span{{color:var(--muted);font-size:15px;line-height:1.5}}

  .final{{text-align:center;position:relative;overflow:hidden;isolation:isolate}}
  .final::before{{content:"";position:absolute;inset:auto 0 -40% 0;height:120%;background:radial-gradient(700px 360px at 50% 70%,rgba(255,179,0,.22),transparent 70%);z-index:-1}}
  .final .icon{{width:112px;height:112px;border-radius:26px;margin:0 auto 30px;box-shadow:0 30px 60px -20px rgba(255,179,0,.55)}}
  .final .lede{{margin:18px auto 0}}
  .final .cta{{justify-content:center}}

  footer{{border-top:1px solid var(--line);padding:40px 0 56px;color:var(--muted);font-size:15px}}
  footer .wrap{{display:flex;flex-wrap:wrap;gap:12px 28px;justify-content:space-between}}
  footer a{{color:var(--body);text-decoration:none;margin-right:22px}}
  footer a:hover{{color:var(--ink)}}
  .note{{flex-basis:100%;font-size:14px;color:#6F7A90}}

  .js .reveal{{opacity:0;transform:translateY(28px);transition:opacity .8s ease,transform .8s cubic-bezier(.2,.7,.2,1)}}
  .js .reveal.in{{opacity:1;transform:none}}
  @media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}.js .reveal{{opacity:1;transform:none;transition:none}}}}
  @media (max-width:560px){{.navlink{{display:none}}}}
</style>
<body>

<nav id="top">
  <div class="wrap">
    <a class="brand" href="/batteryalarm/"><img src="/batteryalarm/img/icon-180.png" alt="" width="34" height="34">Battery Alarm</a>
    <div class="navr"><a class="navlink" href="#how">How it works</a><a class="navlink" href="/batteryalarm/guides/">Guides</a><a class="pill" href="{STORE}">Get the app</a></div>
  </div>
</nav>

<main>
  <header class="hero">
    <div class="wrap">
      <div>
        <span class="eyebrow">Charge limit alarm for iPhone</span>
        <h1>Unplug at 80%.<br><span>Keep your battery healthy.</span></h1>
        <p class="lede">Battery Alarm rings the moment your iPhone reaches the charge level you choose. Stop sitting at 100% for hours, and keep more of your battery&rsquo;s capacity for years.</p>
        <div class="cta">
          <a class="badge" href="{STORE}"><img src="/batteryalarm/img/appstore-badge.svg" alt="Download on the App Store" width="168" height="56"></a>
          <small>Free to download.<br>iPhone, iPad &amp; Apple Watch.</small>
        </div>
      </div>
      <div class="stage">
        <div class="ring" aria-hidden="true"></div>
        <div class="phone"><img src="/batteryalarm/img/alarm.webp" alt="Battery Alarm charging screen showing 70% current charge with the alarm set to ring at 80%." width="660" height="1380" fetchpriority="high"></div>
      </div>
    </div>
  </header>

  <div class="facts">
    <ul class="wrap">
      <li><b>80%</b><span>the sweet spot</span></li>
      <li><b>1 tap</b><span>to set the alarm</span></li>
      <li><b>Auto</b><span>starts when you plug in</span></li>
      <li><b>16</b><span>languages</span></li>
    </ul>
  </div>

  <section id="how">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">How it works</span>
        <h2>Set it. Plug in. Walk away.</h2>
        <p class="lede">No more checking your phone every few minutes. Battery Alarm watches the charge for you and rings when it&rsquo;s time to unplug.</p>
      </div>
      <div class="steps">
        <div class="step reveal">
          <div class="phone"><img src="/batteryalarm/img/home.webp" alt="Battery Alarm home screen with a charge limit slider set to 80% and quick buttons for 20, 40, 60 and 80 percent." width="660" height="1380" loading="lazy"></div>
          <span class="num">1</span>
          <h3>Choose your limit</h3>
          <p>Slide to any level, or tap 80% for everyday battery care.</p>
        </div>
        <div class="step reveal">
          <div class="phone"><img src="/batteryalarm/img/alarm.webp" alt="Alarm active screen showing the current charge and the level the alarm will ring at." width="660" height="1380" loading="lazy"></div>
          <span class="num">2</span>
          <h3>Plug in and set the alarm</h3>
          <p>Lock your phone or use other apps. Battery Alarm keeps watch in the background.</p>
        </div>
        <div class="step reveal">
          <div class="phone"><img src="/batteryalarm/img/sounds.webp" alt="Alert sound picker with built-in alarm sounds, iOS system sounds and custom sounds." width="660" height="1380" loading="lazy"></div>
          <span class="num">3</span>
          <h3>Hear it, unplug</h3>
          <p>A loud alarm in the sound you choose. Unplug and it stops by itself.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="band" id="auto-start">
    <div class="wrap split">
      <div class="reveal">
        <span class="eyebrow">Auto-start <span class="tag">PRO</span></span>
        <h2>Never forget to set it again.</h2>
        <p class="lede" style="margin-top:18px">Set up a Shortcuts automation once. From then on, Battery Alarm opens and sets your alarm every time you connect a charger.</p>
        <ol class="flow">
          <li>Open Shortcuts and create an Automation for Charger, Is Connected.</li>
          <li>Add Battery Alarm&rsquo;s &ldquo;Start Charge Alarm&rdquo; action.</li>
          <li>Plug in. The alarm sets itself, every time.</li>
        </ol>
        <p style="margin-top:22px"><a href="/batteryalarm/guides/auto-start-battery-alarm/">Step-by-step auto-start guide &rarr;</a></p>
      </div>
      <div class="media reveal">
        <div class="duo">
          <div class="phone"><img src="/batteryalarm/img/home.webp" alt="Battery Alarm home screen with a card that says never forget to set the alarm." width="660" height="1380" loading="lazy"></div>
          <div class="phone"><img src="/batteryalarm/img/alarm.webp" alt="The alarm set automatically after plugging in." width="660" height="1380" loading="lazy"></div>
        </div>
      </div>
    </div>
  </section>

  <section id="watch">
    <div class="wrap split">
      <div class="media watches reveal">
        <div class="wface"><img src="/batteryalarm/img/watch-1.webp" alt="Apple Watch showing iPhone battery at 50% charging to 80%." width="416" height="496" loading="lazy"></div>
        <div class="wface big"><img src="/batteryalarm/img/watch-2.webp" alt="Battery Alarm complication showing iPhone battery on an Apple Watch face." width="416" height="496" loading="lazy"></div>
        <div class="wface"><img src="/batteryalarm/img/watch-3.webp" alt="Setting the charge limit from Apple Watch with the Digital Crown." width="416" height="496" loading="lazy"></div>
      </div>
      <div class="reveal">
        <span class="eyebrow">Apple Watch, widgets &amp; Lock Screen</span>
        <h2>Your iPhone&rsquo;s charge, everywhere.</h2>
        <p class="lede" style="margin-top:18px">See your iPhone battery on your watch face, which Apple doesn&rsquo;t offer on its own. Check your target from the Home Screen, and follow the charge live on your Lock Screen.</p>
        <ul class="ticks">
          <li>Apple Watch complication with your iPhone&rsquo;s battery %</li>
          <li>Set the alarm and limit from your wrist</li>
          <li>Home Screen widgets in three sizes</li>
          <li>Live charge on your Lock Screen and Dynamic Island <span class="tag">PRO</span></li>
          <li>Time to your limit, plus charging history <span class="tag">PRO</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="band" id="why-80">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Why 80%</span>
        <h2>The last 20% does the most damage.</h2>
        <p class="lede">Lithium-ion batteries age fastest when they sit full and warm. Most phones charge overnight and then wait at 100% for hours. Stopping earlier is the easiest way to slow that down.</p>
      </div>
      <div class="science reveal">
        <div><b>100%</b><h3>High charge stresses cells</h3><p>A battery held at full charge is under more chemical stress than one in the middle of its range. <a href="/batteryalarm/guides/is-charging-to-100-bad/">Read more</a></p></div>
        <div><b>35&nbsp;&deg;C</b><h3>Heat makes it worse</h3><p>Apple warns that temperatures above 35&nbsp;&deg;C can permanently reduce battery capacity. <a href="/batteryalarm/guides/heat-and-iphone-battery/">Read more</a></p></div>
        <div><b>20&ndash;80</b><h3>Stay in the middle</h3><p>Keeping your battery between 20% and 80% most of the time reduces wear on a phone you plan to keep. <a href="/batteryalarm/guides/20-80-battery-rule/">Read more</a></p></div>
      </div>
    </div>
  </section>

  <section id="pricing">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Pricing</span>
        <h2>Free to start. Pro when you want more.</h2>
        <p class="lede">The charge alarm is free. Pro unlocks the hands-free extras and removes ads. Pay monthly, yearly, or once for life.</p>
      </div>
      <div class="plans">
        <div class="plan reveal">
          <h3>Free</h3>
          <p class="sub">Everything you need to unplug on time</p>
          <ul>
            <li>Charge alarm at any level you choose</li>
            <li>Built-in alarm sounds</li>
            <li>Home Screen widgets</li>
            <li>Apple Watch app and complication</li>
            <li>Low-volume warning so you don&rsquo;t miss it</li>
          </ul>
        </div>
        <div class="plan pro reveal">
          <h3>Pro</h3>
          <p class="sub">Monthly, yearly or one-time lifetime</p>
          <ul>
            <li>Starts by itself when you plug in</li>
            <li>Live charge on your Lock Screen</li>
            <li>See when it hits your limit, plus charging history</li>
            <li>iOS system sounds and your own custom sounds</li>
            <li>No ads</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section id="faq" style="padding-top:40px">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Questions</span>
        <h2>Battery Alarm, answered.</h2>
      </div>
      <div class="faq reveal">{faq_html}</div>
    </div>
  </section>

  <section id="guides" style="padding-top:40px">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Guides</span>
        <h2>Look after your battery.</h2>
        <p class="lede">Practical guides to charging, battery health and getting the most from Battery Alarm. <a href="/batteryalarm/guides/">See all {len(GUIDES)} guides</a>.</p>
      </div>
      <ul class="gl reveal">{cards}</ul>
    </div>
  </section>

  <section class="final">
    <div class="wrap reveal">
      <img class="icon" src="/batteryalarm/img/icon-512.jpg" alt="Battery Alarm app icon" width="112" height="112" loading="lazy">
      <h2>Stop overcharging tonight.</h2>
      <p class="lede">Choose your limit, plug in, and let Battery Alarm tell you when. Free on the App Store.</p>
      <div class="cta">
        <a class="badge" href="{STORE}"><img src="/batteryalarm/img/appstore-badge.svg" alt="Download on the App Store" width="168" height="56" loading="lazy"></a>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div>&copy; 2026 <a href="/">Bytehood Ltd</a></div>
    <div><a href="/batteryalarm/guides/">Guides</a><a href="/app-store-privacy-policy.html">Privacy</a><a href="/battery-alarm.html">Terms</a><a href="mailto:support@bytehood.com">Support</a><a href="{STORE}">App Store</a></div>
    <p class="note">Battery Alarm can&rsquo;t stop your iPhone from charging; it tells you when to unplug. Apple, iPhone, iPad, Apple Watch and iOS are trademarks of Apple Inc. Battery Alarm is not affiliated with Apple.</p>
  </div>
</footer>

<script>
  const nav = document.getElementById('top');
  const onScroll = () => nav.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScroll, {{ passive: true }}); onScroll();
  const io = new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}), {{ rootMargin: '0px 0px -8% 0px' }});
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
</script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "guides.css").write_text(CSS.strip() + "\n")
    page = app_page()
    # The page's own <style> belongs in <head>.
    page = page.replace("</head>\n<!-- System fonts", "<!-- System fonts", 1).replace("</style>\n<body>", "</style>\n</head>\n<body>", 1)
    (ROOT / "index.html").write_text(page)

    battery = [g for g in GUIDES if g["kind"] == "Battery guide"]
    app = [g for g in GUIDES if g["kind"] == "App guide"]
    for g in GUIDES:
        url = f"{BASE}/batteryalarm/guides/{g['slug']}/"
        faq_html = ""
        if g["faq"]:
            faq_html = '<section class="faq"><h2>Questions</h2>' + "".join(
                f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in g["faq"]) + "</section>"
        same = battery if g in battery else app
        other = app if g in battery else battery
        related = ([o for o in same if o is not g][:3] + other[:2])
        more = '<nav class="more" aria-label="More guides"><h2>More guides</h2><ul>' + "".join(
            f'<li><a href="/batteryalarm/guides/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in related) + "</ul></nav>"
        body = f"""<main>
<nav class="crumbs" aria-label="Breadcrumb"><a href="/batteryalarm/">Battery Alarm</a> &rsaquo; <a href="/batteryalarm/guides/">Guides</a></nav>
<article>
<span class="kind">{esc(g['kind'])}</span>
<h1>{esc(g['title'])}</h1>
<p class="meta">Updated <time datetime="{UPDATED}">{UPDATED_TEXT}</time> &middot; {g['minutes']} min read &middot; By Bytehood</p>
{wrap_tables(g['body'])}
{faq_html}
</article>
{CTA}
{more}
</main>"""
        graph = [
            {"@type": "Article", "headline": g["title"], "description": g["description"],
             "datePublished": UPDATED, "dateModified": UPDATED, "mainEntityOfPage": url,
             "image": f"{BASE}/batteryalarm/img/og.jpg", "author": ORG, "publisher": ORG,
             "inLanguage": "en", "about": {"@id": f"{APP_URL}#app"} if g["kind"] == "App guide" else "iPhone battery health"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Battery Alarm", "item": APP_URL},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{BASE}/batteryalarm/guides/"},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]},
        ]
        if g["faq"]:
            graph.append(faq_ld(g["faq"]))
        if g["steps"]:
            name, steps = g["steps"]
            graph.append({"@type": "HowTo", "name": name, "step": [
                {"@type": "HowToStep", "position": i + 1, "text": s} for i, s in enumerate(steps)]})
        d = OUT / g["slug"]
        d.mkdir(exist_ok=True)
        page = head(g["title"] + " | Battery Alarm", g["description"], url,
                    {"@context": "https://schema.org", "@graph": graph}) + f"""
<link rel="stylesheet" href="/batteryalarm/guides/guides.css">
<body>
{bar()}
{body}
{FOOTER}
</body>
</html>
"""
        # The stylesheet link belongs in <head>; move it there.
        page = page.replace("</head>\n<link rel=\"stylesheet\" href=\"/batteryalarm/guides/guides.css\">",
                            "<link rel=\"stylesheet\" href=\"/batteryalarm/guides/guides.css\">\n</head>")
        (d / "index.html").write_text(page)

    def cards(gs):
        return "".join(
            f'<li><a href="/batteryalarm/guides/{g["slug"]}/"><span class="k">{esc(g["kind"])}</span><b>{esc(g["title"])}</b><span class="d">{esc(g["description"])}</span></a></li>'
            for g in gs)
    url = f"{BASE}/batteryalarm/guides/"
    body = f"""<main style="max-width:1100px">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/batteryalarm/">Battery Alarm</a></nav>
<span class="kind">Guides</span>
<h1>iPhone battery guides</h1>
<p class="intro" style="margin-top:18px;max-width:40em">How to charge your iPhone without wearing out the battery: charge limits, the 20–80 rule, heat, overnight and fast charging, battery health, and how to get the most from Battery Alarm.</p>
<div class="sec"><h2>Battery health and charging</h2><ul class="grid">{cards(battery)}</ul></div>
<div class="sec"><h2>Using Battery Alarm</h2><ul class="grid">{cards(app)}</ul></div>
<div style="max-width:720px">{CTA}</div>
</main>"""
    jsonld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": "iPhone battery guides", "url": url, "publisher": ORG, "about": {"@id": f"{APP_URL}#app"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Battery Alarm", "item": APP_URL},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": url}]},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/batteryalarm/guides/{g['slug']}/", "name": g["title"]}
            for i, g in enumerate(GUIDES)]}]}
    page = head("iPhone Battery Health and Charging Guides | Battery Alarm",
                "Guides to iPhone battery health: how to stop charging at 80%, whether charging to 100% is bad, the 20–80 rule, heat, overnight and fast charging, plus Battery Alarm how-tos.",
                url, jsonld, og_type="website").replace(
        "</head>", '<link rel="stylesheet" href="/batteryalarm/guides/guides.css">\n</head>') + f"""
<body>
{bar()}
{body}
{FOOTER}
</body>
</html>
"""
    (OUT / "index.html").write_text(page)

    print("\n".join([APP_URL, url] + [f"{BASE}/batteryalarm/guides/{g['slug']}/" for g in GUIDES]))


if __name__ == "__main__":
    build()
