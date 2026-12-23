"""Article + hub copy. Written to sound like a player notes page, not a brochure."""

HUB_INTROS = {
    "survival": """
<p>Most wiped schools don't die to a fancy technique. They die because nobody chopped wood for twenty minutes and the walls never closed.</p>
<p>Survival here is the boring loop that makes everything else possible: wood, stone, tools, then a perimeter. If you're new, start with the beginner route. If you already know the opening, the gathering page is the better bookmark — it lists what each pile is actually for.</p>
<p>Don't stress mid-game benches on life one. Get the gate shut first.</p>
""",
    "schools": """
<p>Your character is temporary. The school isn't supposed to be.</p>
<p>That's the whole pitch. You either found a settlement (Town Hall placement + name are on you) or you get born into one someone else already started. Jobs, walls, and village layout decide whether the next generation has anything left to inherit.</p>
<p>If you're choosing a spot, read the Town Hall page before you commit. Pretty cliffs with no ore nearby look cool for about five minutes.</p>
""",
    "combat": """
<p>Combat in this game is half technique roll and half “did your school still have walls when the fight started.”</p>
<p>You'll train through the Powers tree, unlock hotter tools around age 25, and eventually eat a school conflict that doesn't care how rare your birth was. The tier list is a reroll helper — not a promise that S-tier wins an open village.</p>
<p>If you just want the short version: claim codes, fix a terrible sheet, then train movement nodes before you chase the big nuke.</p>
""",
    "life": """
<p>Birth → grow → maybe start a family → die → wake up on a new sheet. Clan and technique come with the birth. Traits sit on the Me tab with the reroll buttons that people click too fast.</p>
<p>Death isn't a full reset of the map. The village can stick around. Whether you land back there is a maybe, not a guarantee — the game is pretty clear about that if you actually read the prompts.</p>
<p>Codes matter most right before you lock a new life. Don't burn Gene Rerolls mid-session for no reason.</p>
""",
}


def articles():
    A = {}

    A["/survival/jujutsu-civilization-beginner-guide/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Beginner guide")],
        title="Jujutsu Civilization Beginner Guide: First Life Route",
        description="What to do on your first life in Jujutsu Civilization — wood, stone, tools, walls, and what to ignore until the school can hold.",
        h1="Jujutsu Civilization Beginner Guide",
        sections=[
            ("Join a school or make one", """
<p>If you found the school, you're stuck placing the Town Hall and naming the place. If you're born into one, skip that and go gather. Either way, don't wander off sightseeing.</p>
<p>People love decorating before they have a closed wall. Then a rival school shows up and the run is just… gone. Save the statue for later.</p>
"""),
            ("The opening everyone should run", """
<p>The game basically spells this out, but here's the order that actually works:</p>
<ol>
<li>Chop wood. It's the first named task for a reason.</li>
<li>Mine stone so you're not stuck with half a craft list.</li>
<li>Make your first tools. Bare hands are miserable.</li>
<li>Close a wall around the Town Hall before you expand.</li>
</ol>
<p>You don't need a perfect rectangle. You need something continuous that buys time when people start hitting the gate.</p>
"""),
            ("Stuff that can wait", """
<p>Specialty benches, Prison Realm projects, fancy interiors — later. Same with obsessing over combat trees while the perimeter is still open.</p>
<p>A strong technique on an undefended school is just a longer loading screen into the next life.</p>
"""),
            ("Once the walls are up", """
<p>Grab a job if the school needs hands. Learn where the ore piles sit relative to your hall. Open the Me tab so you know what clan/technique you rolled, then start poking the Powers tree.</p>
<p>Codes are for rerolls before a <em>new</em> life. Redeem them when you're about to reroll, not as a nervous habit every login.</p>
"""),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering &amp; crafting"),
            ("/schools/jujutsu-civilization-how-to-build-walls/", "How to build walls"),
            ("/codes/", "Codes"),
        ],
    )

    A["/survival/jujutsu-civilization-gathering-and-crafting/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Gathering")],
        title="Jujutsu Civilization Gathering & Crafting Guide",
        description="Wood, stone, iron, copper — where they drop in Jujutsu Civilization and what early projects actually eat them.",
        h1="Gathering and Crafting",
        sections=[
            ("What you're picking up", """
<div class="table-wrap"><table><thead><tr><th>Material</th><th>Where it comes from</th><th>What burns it early</th></tr></thead><tbody>
<tr><td>Wood</td><td>Chopping (opening task)</td><td>Tools, first wall pieces</td></tr>
<tr><td>Stone / small rock</td><td>Ore piles</td><td>Tools, early structures, some cores</td></tr>
<tr><td>Iron ore</td><td>Ore piles</td><td>Mid builds (Prison Realm pieces show up here)</td></tr>
<tr><td>Copper ore</td><td>Ore piles</td><td>Soul Work Bench cores, mid projects</td></tr>
</tbody></table></div>
<p>Numbers change with patches, so treat the table as “what category of sink,” not a spreadsheet.</p>
"""),
            ("Don't stockpile forever", """
<p>I've watched people fill inventories with ore while the wall is still a suggestion. Tools first, walls second, fancy benches third.</p>
<p>If you can't spend a material yet, gather enough for the next unlock and go fix the perimeter.</p>
"""),
            ("Benches that can wait", """
<p>Soul Work Bench and Prison Realm stuff are real sinks, just not day-one sinks. Get a school that survives a raid window, then dump copper/iron into those projects.</p>
"""),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-how-to-get-wood/", "How to get wood"),
            ("/survival/jujutsu-civilization-how-to-mine-stone/", "How to mine stone"),
        ],
    )

    A["/survival/jujutsu-civilization-how-to-get-wood/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Wood")],
        title="How to Get Wood in Jujutsu Civilization",
        description="How wood works as the first gather in Jujutsu Civilization and how much to bank before you chase ore.",
        h1="How to Get Wood",
        sections=[
            ("Why the game nags you about it", """
<p>Wood is the advertised first task. Every new school burns through it for tools and the first wall segments. If you're short on wood, everything downstream stalls in that annoying half-crafted way.</p>
"""),
            ("How I run it", """
<p>Stay close to the Town Hall until you have tools. Drop a surplus before you full-send mining — switching 100% to ore too early just means you jog back for wood mid-wall.</p>
<p>Pair trips: wood run, stone run, craft, repeat. Boring. Works.</p>
"""),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-how-to-mine-stone/", "How to mine stone"),
            ("/survival/jujutsu-civilization-beginner-guide/", "Beginner guide"),
        ],
    )

    A["/survival/jujutsu-civilization-how-to-mine-stone/"] = dict(
        nav="/survival/",
        crumbs=[("/", "Home"), ("/survival/", "Survival"), ("#", "Stone")],
        title="How to Mine Stone in Jujutsu Civilization",
        description="Mining stone and ore piles in Jujutsu Civilization for tools, walls, and later benches.",
        h1="How to Mine Stone",
        sections=[
            ("Stone is the other half of the opener", """
<p>Wood alone won't finish the craft list. Stone (and the junk that comes with ore piles — iron, copper, small rock) is what lets tools and early structures actually complete.</p>
"""),
            ("Keep the route short", """
<p>Pick piles you can hit without disappearing across the map. When a conflict starts, you want to be able to sprint home, not discover you're three biomes away with a full bag.</p>
<p>Upgrade tools when you can. Hand-mining feels like a second job.</p>
"""),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering &amp; crafting"),
            ("/schools/jujutsu-civilization-village-building/", "Village building"),
        ],
    )

    A["/schools/jujutsu-civilization-schools/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Overview")],
        title="Jujutsu Civilization Schools Explained",
        description="What a school is in Jujutsu Civilization, founding vs birth-in, and why the settlement matters more than one life.",
        h1="Schools in Jujutsu Civilization",
        sections=[
            ("The settlement is the real character", """
<p>A school holds the buildings, the jobs, the walls, the name on the map. You die. Ideally the school doesn't.</p>
<p>That's why veterans talk about “keeping the hall alive” more than they talk about one lucky duel.</p>
"""),
            ("Founded vs born-in", """
<p>Founders place the Town Hall and pick the village name. Born-in players inherit both and can start working immediately. Neither path is “correct” — founding is more setup pain, birth-in is more “hope the founders weren't trolling with the location.”</p>
"""),
            ("When other schools show up", """
<p>Conflicts hit settlements. Walls and online bodies matter. Your technique rarity matters too, just not enough to save a gap in the perimeter.</p>
"""),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-how-to-start-a-school/", "How to start a school"),
            ("/combat/jujutsu-civilization-school-conflicts/", "School conflicts"),
        ],
    )

    A["/schools/jujutsu-civilization-how-to-start-a-school/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Start")],
        title="How to Start a School in Jujutsu Civilization",
        description="Founding a school in Jujutsu Civilization — Town Hall, naming, and what to do in the first stretch after you place it.",
        h1="How to Start a School",
        sections=[
            ("Two decisions you don't get to redo easily", """
<p>Hall placement and village name. That's the founding tax. Everything else is labor.</p>
"""),
            ("Pick ground you can wall", """
<p>Nearby wood and stone beats a dramatic overlook. If you can't picture a tight wall loop, don't place there.</p>
<p>Leave room to expand later, but don't start so wide that the first ring takes forever.</p>
"""),
            ("After you place it", """
<ol>
<li>Treat the Town Hall as the rally point.</li>
<li>Wood and stone until tools exist.</li>
<li>Close a basic ring.</li>
<li>Take a job or get someone else on one.</li>
</ol>
<p>If friends are joining, say the gather order out loud once. Saves the classic “three people decorating, zero people chopping” wipe.</p>
"""),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-town-hall-placement/", "Town Hall placement"),
            ("/schools/jujutsu-civilization-how-to-build-walls/", "Build walls"),
        ],
    )

    A["/schools/jujutsu-civilization-being-born-into-a-school/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Born-in")],
        title="Being Born Into a School in Jujutsu Civilization",
        description="What it's like to spawn into an existing Jujutsu Civilization school instead of founding one.",
        h1="Being Born Into a School",
        sections=[
            ("You skip the setup headache", """
<p>Hall's already down. Name's already chosen. Your time goes into growing up, working, and figuring out the technique you rolled.</p>
"""),
            ("You're not a tourist", """
<p>Existing walls help until they don't. Raids still happen. Fill whatever the school is short on — usually materials or another body on defense — and learn your kit before you ego-challenge the next school over.</p>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
            ("/schools/jujutsu-civilization-jobs/", "Jobs"),
        ],
    )

    A["/schools/jujutsu-civilization-town-hall-placement/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Town Hall")],
        title="Town Hall Placement Guide — Jujutsu Civilization",
        description="How to place a Town Hall in Jujutsu Civilization without trapping your school in a bad corner of the map.",
        h1="Town Hall Placement",
        sections=[
            ("Everything orbits the hall", """
<p>Gather paths, wall lines, job buildings — they all reference that landmark. A bad spot makes every future decision slightly worse, which adds up fast.</p>
"""),
            ("What I look for", """
<ul>
<li>Wood and ore you can reach without a pilgrimage</li>
<li>Space for a continuous early wall</li>
<li>Approaches you can actually see</li>
<li>Room to grow without boxing yourself in</li>
</ul>
<p>If two spots are close, take the one that's uglier but tighter to resources. You can decorate later.</p>
"""),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-village-building/", "Village building"),
            ("/schools/jujutsu-civilization-how-to-start-a-school/", "Start a school"),
        ],
    )

    A["/schools/jujutsu-civilization-how-to-build-walls/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Walls")],
        title="How to Build Walls in Jujutsu Civilization",
        description="Why walls come before cosmetics in Jujutsu Civilization and how to close a ring that actually helps in a raid.",
        h1="How to Build Walls",
        sections=[
            ("Ugly walls beat pretty graves", """
<p>Rival schools pressure the gate. An open plaza with lanterns looks great in a screenshot and terrible in a conflict.</p>
"""),
            ("Practical order", """
<p>Bank wood and stone, craft tools, then close the shortest loop that still covers the Town Hall. Expand only after that ring exists.</p>
<p>Leave a known entrance. “No doors, we'll vault it” is how teammates get stuck outside during a fight.</p>
"""),
        ],
        related_links=[
            ("/survival/jujutsu-civilization-beginner-guide/", "Beginner guide"),
            ("/combat/jujutsu-civilization-school-conflicts/", "School conflicts"),
        ],
    )

    A["/schools/jujutsu-civilization-jobs/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Jobs")],
        title="Jobs in Jujutsu Civilization",
        description="How jobs fit into school life in Jujutsu Civilization and how to pick one based on what the village is missing.",
        h1="Jobs",
        sections=[
            ("Jobs are just “what am I responsible for”", """
<p>Taking a job ties your life to the school's needs — gathering, craft support, defense-adjacent work, whatever the settlement is starving for.</p>
"""),
            ("Match the shortage", """
<p>Walls late? Materials. Walls fine but fights keep going badly? Spend more time training and showing up armed. There's no prestigious job if the hall falls.</p>
"""),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-village-building/", "Village building"),
            ("/life/jujutsu-civilization-how-to-grow-up/", "How to grow up"),
        ],
    )

    A["/schools/jujutsu-civilization-village-building/"] = dict(
        nav="/schools/",
        crumbs=[("/", "Home"), ("/schools/", "Schools"), ("#", "Village")],
        title="Village Building Guide — Jujutsu Civilization",
        description="Growing a Jujutsu Civilization village from Town Hall to walls and benches without leaving raid bait everywhere.",
        h1="Village Building",
        sections=[
            ("Build in layers", """
<ol>
<li>Town Hall</li>
<li>Short gather circuit</li>
<li>Tools</li>
<li>Closed walls</li>
<li>Jobs / specialty benches</li>
</ol>
<p>Skip a layer and you feel it later — usually during someone else's raid.</p>
"""),
            ("Expansion rule that saves runs", """
<p>Don't open a new wing you can't wall the same session. Half-built districts are just invitations.</p>
"""),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-how-to-build-walls/", "Build walls"),
            ("/survival/jujutsu-civilization-gathering-and-crafting/", "Gathering &amp; crafting"),
        ],
    )

    A["/combat/jujutsu-civilization-combat-guide/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Combat")],
        title="Jujutsu Civilization Combat Guide",
        description="How fighting works in Jujutsu Civilization — birth kits, Powers training, age 25 hotbar, and school fights.",
        h1="Combat Guide",
        sections=[
            ("Where your damage actually comes from", """
<p>You inherit a cursed technique with your clan at birth. You train it in Powers. Around age 25 the hotbar abilities show up, which is when fights stop feeling like you're missing buttons.</p>
<p>Traits on the Me tab matter too — they're the multipliers people reroll for. Just don't confuse trait buttons with changing your clan line. They don't.</p>
"""),
            ("School fights aren't arena 1v1s", """
<p>Conflicts care about the settlement. Show up with walls still standing and a kit you've actually invested in. If you burned the life AFK in town square, the rarity on your birth screen won't carry you.</p>
"""),
            ("Meter management", """
<p>Watch cursed energy and health. Whiffing the big move on empty meter is a classic way to lose a gate fight you should've won. Movement nodes (Blitz / Flash Step types) are underrated for that reason — they keep you alive long enough to press the cool button.</p>
"""),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-how-to-train-cursed-techniques/", "Train techniques"),
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
        ],
    )

    A["/combat/jujutsu-civilization-cursed-techniques/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Techniques")],
        title="Cursed Techniques in Jujutsu Civilization",
        description="How cursed techniques work versus clans and traits in Jujutsu Civilization, and where the menus hide everything.",
        h1="Cursed Techniques",
        sections=[
            ("Three different things people mash together", """
<p><strong>Clan</strong> is family identity — Me tab + nameplate.<br>
<strong>Traits</strong> are personal multipliers with reroll buttons.<br>
<strong>Cursed technique</strong> is the combat kit you train under Powers.</p>
<p>They arrive together at birth. After that they live in different menus, which is why Discord advice gets messy.</p>
"""),
            ("Where to look in the UI", """
<ul>
<li>Me tab — clan, traits, multipliers, rerolls</li>
<li>Powers — Techniques and Special (movement lives under Special)</li>
<li>Hotbar — from age 25, unlocked abilities</li>
</ul>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-clans/", "Clans"),
            ("/life/jujutsu-civilization-traits/", "Traits"),
        ],
    )

    A["/combat/jujutsu-civilization-how-to-train-cursed-techniques/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Train")],
        title="How to Train Cursed Techniques — Jujutsu Civilization",
        description="Training cursed techniques in Jujutsu Civilization through the Powers tree, movement nodes, and the age 25 hotbar gate.",
        h1="How to Train Cursed Techniques",
        sections=[
            ("Powers tree first", """
<p>Dump time into Techniques for your birth kit. Then check Special → Movement. Blitz and Flash Step style nodes change how fights feel more than another unread passive.</p>
"""),
            ("Age 25 is a real gate", """
<p>Hotbar abilities unlock from 25. If you throw the life away at 18 because you got bored, you never see the kit's full kit. Plan gathering/training so you're not stuck powerless during the awkward ages.</p>
"""),
            ("Train somewhere you can retreat", """
<p>Dying with unspent progress is a double loss — fighter gone, gatherer gone. Stay near defended ground when you can.</p>
"""),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-combat-guide/", "Combat guide"),
            ("/life/jujutsu-civilization-how-to-grow-up/", "How to grow up"),
        ],
    )

    A["/combat/jujutsu-civilization-school-conflicts/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Conflicts")],
        title="School Conflicts in Jujutsu Civilization",
        description="How rival school attacks work in Jujutsu Civilization and what to have ready before the gate starts taking hits.",
        h1="School Conflicts",
        sections=[
            ("It's a settlement problem", """
<p>Don't expect clean duel etiquette. Walls, bodies online, and whether anyone trained their kit matter as much as the birth screen flex.</p>
"""),
            ("Before it starts", """
<ul>
<li>Wall ring actually closed</li>
<li>Tools and mats not sitting in a corpse across the map</li>
<li>At least one person who knows the Powers tree present</li>
<li>Town Hall as the obvious rally</li>
</ul>
<p>If your school is mid-renovation with gaps everywhere, maybe don't start something.</p>
"""),
        ],
        related_links=[
            ("/schools/jujutsu-civilization-how-to-build-walls/", "Build walls"),
            ("/combat/jujutsu-civilization-combat-guide/", "Combat guide"),
        ],
    )

    A["/combat/jujutsu-civilization-hollow-purple/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Hollow Purple")],
        title="Hollow Purple in Jujutsu Civilization",
        description="Hollow Purple in Jujutsu Civilization — when it's worth keeping and what to train before you rely on the big hit.",
        h1="Hollow Purple",
        sections=[
            ("It's a closer, not a spray button", """
<p>Hollow Purple sits in the high-burst conversation for a reason. People whiff it on empty meter constantly. Hold it for finishes and gate defense moments where the cast actually lands.</p>
"""),
            ("What to unlock around it", """
<p>Movement Specials first if you're dying before the cast. Supporting Technique nodes second. The highlight reel ability doesn't help if you're already on the floor.</p>
"""),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
            ("/combat/jujutsu-civilization-ten-shadows/", "Ten Shadows"),
        ],
    )

    A["/combat/jujutsu-civilization-ten-shadows/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Ten Shadows")],
        title="Ten Shadows in Jujutsu Civilization",
        description="Ten Shadows in Jujutsu Civilization — summon-style pressure and when the roll is worth keeping versus pure burst kits.",
        h1="Ten Shadows",
        sections=[
            ("How it plays", """
<p>More “manage a toolkit” than “one button deletes the gate.” If you like having options in a messy school fight, it's a keep. If you only enjoy nuke fantasy, compare it to Shrine / Hollow Purple before you invest the life.</p>
"""),
            ("Reroll thoughts", """
<p>There's a code literally called <span class="code-pill">10SHADOW</span> floating around — doesn't mean the technique is free power. Still train it. Still wall the school.</p>
"""),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-shrine/", "Shrine"),
            ("/codes/", "Codes"),
        ],
    )

    A["/combat/jujutsu-civilization-shrine/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Shrine")],
        title="Shrine Technique in Jujutsu Civilization",
        description="Shrine in Jujutsu Civilization — aggressive cutting pressure and when to keep the birth versus rerolling.",
        h1="Shrine",
        sections=[
            ("Play pattern", """
<p>Shrine wants decisive spacing and commits. It scales with trained nodes, so a half-trained Shrine life feels worse than people expect from the name alone.</p>
"""),
            ("Keep or reroll", """
<p>If your traits already look like a fighter sheet, keep it and train. If the rest of the Me tab is garbage, fix traits with Pick/Gene before you blame the technique.</p>
"""),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
            ("/life/jujutsu-civilization-traits/", "Traits"),
        ],
    )

    A["/combat/jujutsu-civilization-tier-list/"] = dict(
        nav="/combat/",
        crumbs=[("/", "Home"), ("/combat/", "Combat"), ("#", "Tier list")],
        title="Jujutsu Civilization Tier List: Best Techniques & Clans",
        description="A working Jujutsu Civilization tier list for cursed techniques and what to reroll toward before you start the next life.",
        h1="Jujutsu Civilization Tier List",
        sections=[
            ("How to use this list", """
<p>This is for reroll decisions, not for arguing in chat. S/A are the kits I'd stop Gene Rerolling for. B/C can still win fights — they just ask more from walls, timing, and traits.</p>
<p>Also: an S-tier birth with no perimeter still loses to a mediocre kit behind a real wall. Seen it enough times.</p>
"""),
            ("Cursed techniques", """
<div class="tier">
  <div class="tier-row"><div class="tier-label tier-s">S</div><div class="tier-body"><span class="tag">Hollow Purple</span><span class="tag">Shrine</span><span class="tag">Limitless / Gojo-line kits</span></div></div>
  <div class="tier-row"><div class="tier-label tier-a">A</div><div class="tier-body"><span class="tag">Ten Shadows</span><span class="tag">Rika-linked kits</span><span class="tag">Strong movement + burst hybrids</span></div></div>
  <div class="tier-row"><div class="tier-label tier-b">B</div><div class="tier-body"><span class="tag">Fine mid-game techniques</span><span class="tag">Defense-leaning lines</span></div></div>
  <div class="tier-row"><div class="tier-label tier-c">C</div><div class="tier-body"><span class="tag">Niche rolls</span><span class="tag">Anything you refuse to train</span></div></div>
</div>
<p style="margin-top:1rem">Patches move names around. If a new code wave drops with a balance note, take this with a grain of salt and recheck in-game.</p>
"""),
            ("Rerolls without crying", """
<p>Gene when the whole sheet is off. Pick when one trait is the problem. Read the multipliers before you click — there's no undo, and everyone learns that the hard way once.</p>
"""),
            ("After you hit a good roll", """
<p>Wall the school. Train Powers (movement early). Hit 25 for hotbar. Then worry about highlight clips.</p>
"""),
        ],
        related_links=[
            ("/codes/", "Codes"),
            ("/life/jujutsu-civilization-clans/", "Clans"),
            ("/combat/jujutsu-civilization-cursed-techniques/", "Cursed techniques"),
        ],
    )

    A["/life/jujutsu-civilization-life-cycle/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Life cycle")],
        title="Jujutsu Civilization Life Cycle Explained",
        description="Birth, growth, family, death, and rebirth in Jujutsu Civilization — how one life feeds the next.",
        h1="Life Cycle",
        sections=[
            ("The loop in plain terms", """
<p>You live, you grow up, you might start a family, you die, you birth again with a new clan/technique roll. The village can outlast you. That's the hook.</p>
"""),
            ("Where codes fit", """
<p>Gene and Pick Rerolls are for the gap <em>before</em> you commit a life. Fixing a bad sheet after you've already sunk a night into XP feels awful. Redeem codes when you're ready to roll, not as a collection habit.</p>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-what-happens-when-you-die/", "What happens when you die"),
            ("/codes/", "Codes"),
        ],
    )

    A["/life/jujutsu-civilization-what-happens-when-you-die/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Death")],
        title="What Happens When You Die in Jujutsu Civilization",
        description="What death does in Jujutsu Civilization — the life ends, the school might stay, and the next birth is a new sheet.",
        h1="What Happens When You Die",
        sections=[
            ("Your character is done", """
<p>That life ends. The school they helped build can keep going. You might birth back into it — the game frames that as possible, not promised. Don't plan your whole economy on a guaranteed homecoming.</p>
"""),
            ("New sheet rules", """
<p>Fresh clan line, fresh technique. If you've got rerolls banked from codes, this is the moment to use them — before you invest another evening.</p>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
            ("/life/jujutsu-civilization-clans/", "Clans"),
        ],
    )

    A["/life/jujutsu-civilization-how-to-grow-up/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Grow up")],
        title="How to Grow Up in Jujutsu Civilization",
        description="Growing up in Jujutsu Civilization and why age 25 matters for hotbar abilities.",
        h1="How to Grow Up",
        sections=[
            ("Age gates the hotbar", """
<p>From 25 you get the unlocked abilities on the hotbar. Until then you're playing a thinner version of the kit. Use the early ages to feed the school — wood, stone, walls — so the life isn't useless while you wait.</p>
"""),
            ("Don't idle the whole time", """
<p>Growing up isn't a cutscene. Keep the settlement supplied. A school that collapses while everyone “waits for 25” kind of misses the point.</p>
"""),
        ],
        related_links=[
            ("/combat/jujutsu-civilization-how-to-train-cursed-techniques/", "Train techniques"),
            ("/life/jujutsu-civilization-how-to-start-a-family/", "Start a family"),
        ],
    )

    A["/life/jujutsu-civilization-how-to-start-a-family/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Family")],
        title="How to Start a Family in Jujutsu Civilization",
        description="Starting a family in Jujutsu Civilization to push traits into the next generation.",
        h1="How to Start a Family",
        sections=[
            ("Why bother", """
<p>Families are how personal traits leak into later lives. A strong adult sheet matters more if something carries forward instead of dying with you.</p>
"""),
            ("Timing", """
<p>Get food/walls/job stable first. A wiped school deletes soft progress faster than a slow family start ever will.</p>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-traits/", "Traits"),
            ("/life/jujutsu-civilization-life-cycle/", "Life cycle"),
        ],
    )

    A["/life/jujutsu-civilization-traits/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Traits")],
        title="Traits & Rerolls in Jujutsu Civilization",
        description="Traits on the Me tab in Jujutsu Civilization — Gene Reroll vs Pick Reroll, and why you should read before you click.",
        h1="Traits and Rerolls",
        sections=[
            ("Me tab", """
<p>Open the character panel → Me. Traits show with the Strength / Health / Cursed Energy style multipliers. Reroll controls sit right there, which is dangerous when you're impatient.</p>
"""),
            ("Gene vs Pick", """
<p><strong>Gene / Use Reroll</strong> shuffles the broad set.<br>
<strong>Pick Reroll</strong> replaces the one trait you select.</p>
<p>Neither undoes. Read the whole list. Then click. I've seen people Pick the wrong row and instantly regret it.</p>
"""),
            ("Codes", """
<p>Active codes pay into these reroll piles. Check the <a href="/codes/">codes list</a> before you start the next life so you're not inventing shortages.</p>
"""),
        ],
        related_links=[
            ("/codes/", "Codes"),
            ("/life/jujutsu-civilization-clans/", "Clans"),
        ],
    )

    A["/life/jujutsu-civilization-clans/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Clans")],
        title="Jujutsu Civilization Clans: Where to See Yours",
        description="Where your clan shows up in Jujutsu Civilization and how it differs from traits and cursed techniques.",
        h1="Clans",
        sections=[
            ("What clan actually is", """
<p>Family identity. Me tab has a Clan field. Your nameplate shows it to other people. It is not the same thing as the trait list, and the trait reroll buttons do not rewrite your house.</p>
"""),
            ("Clan vs traits vs technique", """
<p>Traits = personal multipliers you can reroll.<br>
Clan = who your family line is.<br>
Technique = how you fight (Powers tree).</p>
<p>Birth hands you clan + technique together. After that, stop treating them like one blob.</p>
"""),
            ("Reroll trap", """
<p>Because rerolls live on the same tab as clan info, people assume they're editing the clan. They're not. Double-check what the button labels say before you spend a Pick.</p>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-gojo-clan/", "Gojo clan"),
            ("/combat/jujutsu-civilization-tier-list/", "Tier list"),
            ("/life/jujutsu-civilization-traits/", "Traits"),
        ],
    )

    A["/life/jujutsu-civilization-gojo-clan/"] = dict(
        nav="/life/",
        crumbs=[("/", "Home"), ("/life/", "Life"), ("#", "Gojo")],
        title="Gojo Clan in Jujutsu Civilization",
        description="Gojo clan in Jujutsu Civilization — why people chase it and how not to waste the life.",
        h1="Gojo Clan",
        sections=[
            ("Why it gets chased", """
<p>Name recognition plus a high-ceiling kit fantasy. On most player lists it sits in “stop rerolling” territory. That still doesn't mean you should open every fight at the gate with zero walls behind you.</p>
"""),
            ("Don't throw the life", """
<p>Wall up. Train Powers. Reach hotbar age. Then flex. Wasting a Gojo-line birth on an undefended school is a special kind of painful.</p>
"""),
        ],
        related_links=[
            ("/life/jujutsu-civilization-clans/", "Clans"),
            ("/combat/jujutsu-civilization-hollow-purple/", "Hollow Purple"),
        ],
    )

    return A
