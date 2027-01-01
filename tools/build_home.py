#!/usr/bin/env python3
"""Builds index.html for the physics-simulations repo: hero, topic chips, preview cards, search.

Run from anywhere:  python3 tools/build_home.py
To add a simulation to the menu, add a (file-name-without-.html, title, description) entry to the right topic in TOPICS below,
make sure assets/previews/<file-name>.jpg exists (python3 tools/preview.py <file-name>), then run this script."""
import html, os, re

REPO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '')  # the repository root

ICONS = {
  'forces': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8.5" y="8.5" width="7" height="7" rx="1.2"/><path d="M12 7V2.5M10 4l2-2 2 2M12 17v4.5M10 20l2 2 2-2M7 12H2.5M4 10l-2 2 2 2M17 12h4.5M20 10l2 2-2 2"/></svg>',
  'circular': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4h4M14.5 1.8L17 4l-2.5 2.2"/><circle cx="6.3" cy="17.7" r="1.6"/></svg>',
  'momentum': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="9" width="7" height="6" rx="1"/><rect x="15" y="9" width="7" height="6" rx="1"/><path d="M10.5 12h3M12 10.5l1.5 1.5-1.5 1.5"/><path d="M3 18.5h18"/></svg>',
  'energy': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 21V13h4v8M10 21V5h4v16M16 21v-11h4v11M2.5 21h19"/></svg>',
  'rotation': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M17.5 2v4.5H13"/><circle cx="12" cy="12" r="1.4"/></svg>',
  'projectile': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 20C6 6 14 4 21.5 20" stroke-dasharray="1 2.6"/><circle cx="12" cy="7.2" r="2"/><path d="M2 21h20"/></svg>',
  'oscillation': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12h3l1.4-4 2.4 8 2.4-8 2.4 8 2.4-8 1.4 4H22"/></svg>',
  'electricity': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
  'fluids': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 8c2.2-2 4.3-2 6.5 0s4.3 2 6.5 0 4.3-2 7 0M2 13c2.2-2 4.3-2 6.5 0s4.3 2 6.5 0 4.3-2 7 0M2 18c2.2-2 4.3-2 6.5 0s4.3 2 6.5 0 4.3-2 7 0"/></svg>',
  'lab': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6M10 3v6.2L4.5 19a1.6 1.6 0 0 0 1.4 2.4h12.2a1.6 1.6 0 0 0 1.4-2.4L14 9.2V3"/><path d="M7.2 15h9.6"/></svg>',
}

TOPICS = [
 ('featured', '', '', [
   ('basic-graphing-studio', 'Graphing and Linearization Studio', 'Graph your data and find the mathematical model.'),
   ('regents-physics-review', 'Regents Physics Review', 'A review set built from the practice sims: kinematics problems 3 and 8, projectile motion problems 1 and 5, Newton’s laws problems 2 and 7, and circular motion sets 2 and 8.'),
 ]),
 ('projectile', 'Motion and Projectiles', 'Motion maps, graphs and things in flight.', [
   ('motion-maps-and-graphs', 'Motion Maps and Graphs', 'Connect motion maps to position, velocity and acceleration graphs.'),
   ('boulder-run', 'Temple Graph Run', 'Pick position, velocity, acceleration or random graphs, then read them to outrun a boulder, dodge falling rocks, climb, dive for treasure and escape the jungle trees. Temple Planner is a slower puzzle on slopes and areas.'),
   ('mushing-graph-run', 'Ice Sled Graphing', 'Constant velocity on dog sleds. Read position or velocity graphs to pass polar bears, broken ice and avalanches, or draw the graph in Supply Sled to deliver supplies to igloos. Has a class leaderboard.'),
   ('kinematics-problem-solving', 'Regents Kinematics Problem Solving', 'Pull givens out of the words, list the unknowns, then solve with the reference-table formulas.'),
   ('two-cannon-projectile-lab', 'Two-Cannon Projectile Lab', 'Fire two cannons at once and compare the flights.'),
   ('projectile-problem-solving', 'Regents Projectile Problem Solving', 'Fill an x | y T-chart from the words, then solve horizontal and angled launches with the reference-table formulas.'),
   ('ballistic-cart', 'Ballistic Cart', 'Predict where a ball launched from a moving cart will land.'),
   ('feed-the-monkey', 'Feed the Monkey', 'Aim a banana launcher at a hungry monkey.'),
 ]),
 ('forces', 'Forces and Free-Body Diagrams', 'Balanced and unbalanced forces, drawn and checked.', [
   ('force-elevator', 'Newton’s Skyscraper', 'Newton’s second law in an elevator. Count the riders to find the total mass, read the motion graph, and type the cable tension that takes everyone to the right floor. Timed and Endless modes, each with a Challenge where you find the acceleration from a velocity graph. Has a class leaderboard.'),
   ('force-sled', 'Newton’s Sled Dogs', 'Newton’s second law on a dog sled. Read the acceleration from a velocity graph, then set the pulling or braking force on ice, rough snow, a downhill and an uphill. Pass other teams, hear the villagers cheer and watch for polar bears. Practice each trail, then race the Iditarod out and back over all four. It has a timer and a class leaderboard.'),
   ('free-body-diagrams-everyday-forces', 'Everyday Forces', 'Free-body diagrams for situations from daily life.'),
   ('free-body-diagrams-components', 'Components', 'Forces on slopes and at angles, split into parts.'),
   ('free-body-diagrams-pulleys', 'Pulleys', 'Connected objects and pulley systems.'),
   ('newtons-laws-problem-solving', 'Newton’s Laws Problem Solving', 'Draw the forces, write a force equation for each axis, list givens and unknowns, then solve. Mixed with misconception questions.'),
 ]),
 ('circular', 'Circular Motion and Gravity', 'What pulls an object toward the center, from spinning hammers to orbiting planets.', [
   ('circular-motion-horizontal-circles', 'Horizontal Circles', 'Circular Motion Challenge, horizontal circles only.'),
   ('circular-motion-vertical-circles', 'Vertical Circles', 'Circular Motion Challenge, vertical circles only.'),
   ('driving-around-curves', 'Driving Around Curves', 'Steer a car around a curve and find the force that turns it.'),
   ('hammer-throw-lab', 'Hammer Throw Lab', 'Investigate the circular motion of a hammer throw.'),
   ('gravity-of-orbits', 'Gravity of Orbits', 'Explore gravitational force and orbits.'),
   ('newtons-cannon', "Newton's Cannon", 'Fire faster and faster until the shot goes into orbit.'),
   ('circular-motion-gravity-cluster-practice', 'Regents Circular Motion and Gravity Cluster Practice', 'Ten Regents-style stories: velocity and acceleration in a circle, centripetal force and friction on curves, weight on other worlds and universal gravitation, with force diagrams, tap-the-diagram and misconception questions.'),
   ('circular-motion-gravity-problem-guide', 'Circular Motion & Gravity Problem Guide', 'Eight guided clusters, one tab each, from highway ramps to reaching orbit: picture the forces first, then the idea, the math and a check.'),
 ]),
 ('momentum', 'Momentum and Collisions', 'Impulse, momentum bar graphs, collisions and explosions.', [
   ('collision-carts', 'Collision Carts', 'Two-cart collisions and explosions with momentum bar graphs.'),
   ('center-of-mass', 'Center of Mass', 'Watch the center of mass of colliding carts, an exploding cannonball, and a person walking on a raft.'),
   ('momentum-challenge', 'Momentum Challenge', 'Build momentum bar graphs for twelve problems.'),
   ('alien-defense', 'Alien Defense', 'Save the base in four arcade missions. Drag up graphs to find the force that fires a shell or sends a falling bomb back up, using impulse or energy. Each mission has a class leaderboard.'),
   ('momentum-problem-practice', 'Momentum Problem Practice', 'Step-by-step conservation and impulse problems.'),
   ('momentum-impulse-problem-solving', 'Regents Momentum Problem Solving', 'List givens and unknowns, draw momentum arrows and bar graphs, then solve impulse and collision problems.'),
   ('momentum-impulse-problem-guide', 'Momentum & Impulse Problem Guide', 'Eight guided momentum clusters, one tab each: arrows and bars first, then the idea, the math and a check.'),
 ]),
 ('energy', 'Energy', 'Where the energy starts, where it goes, and what does the work.', [
   ('energy-bar-graph-challenge', 'Energy Bar Graph Challenge', 'Choose the system and build the energy bar graphs.'),
   ('energy-problem-solving', 'Regents Energy Problem Solving', 'Energy formulas and conservation of energy problems, from givens to the answer.'),
   ('energy-work-power-problem-guide', 'Energy, Work & Power Problem Guide', 'Eight guided energy clusters, one tab each: bar graphs first, then the idea, the math and a check.'),
   ('thermo-cluster-practice', 'Regents Thermodynamics Cluster Practice', 'Eight Regents-style energy stories: energy flowcharts, bar graphs, specific heat, efficiency and electrical energy.'),
 ]),
 ('rotation', 'Rotation', 'Torque, angular momentum and rotational energy.', [
   ('rotational-motion-challenge', 'Rotational Motion Challenge', 'Torque diagrams, angular momentum and rotational energy.'),
 ]),
 ('oscillation', 'Oscillations and Waves', 'Springs, simple harmonic motion and waves.', [
   ('spring-oscillators', 'Spring Oscillators', 'Horizontal and vertical springs with graphs and energy.'),
   ('ray-run', 'Light Ray Run', 'A mirrors and lenses game with two modes: steer a light ray through endless tunnels, or plan a whole route and test it. Each has a class leaderboard.'),
   ('wave-run', 'Ocean Wave Run', 'Four surfing games in one control room. Surf Run: set the amplitude and wavelength to ride over sea turtles, jellyfish and sunfish. Pause and Solve: calculate the frequency from the wave speed and wavelength. Measure It: time waves at a buoy, measure the wavelength with a ruler, and find the wave speed. Wave Breaker: send a wave to meet another one, so they add up or cancel at the surfer.'),
   ('dolphin-waves', 'Dolphin Waves', 'Two dolphin games. Dolphin Dive: echolocate hidden fish, then grab them at a crest, trough, compression or rarefaction. Around the Reef: use diffraction to send a whistle around a new reef each time, so the calf hears it and the shark stays asleep.'),
   ('violin-step-by-step', 'Violin Step by Step', 'Start in a concert hall as the orchestra gets its tuning A. Then tune a violin string and watch the wave speed change, then use speed = frequency × wavelength to find where to press for each note. Play 16 famous songs on any of the four strings, with letters or sheet music.'),
 ('violin-step-by-step-museum', 'Violin Step by Step: Museum Version', 'No math. Tune a violin string, slide a finger to find each note, play the song on any string, then use two, three and four strings together.'),
  ('violin-harmonics', 'Violin Harmonics', 'Start at the opera: why do voices and violins sound different on the same note? See the many standing waves hidden in one plucked string. Tap the nodes, measure with a ruler, calculate the wavelength and frequency of four harmonics, then mix them and change the violin’s wood to hear resonance.'),
 ('violin-harmonics-museum', 'Violin Harmonics: Museum Version', 'No calculations. Shake a violin string to find its standing waves, tap the nodes, predict the next harmonic, then mix the harmonics and change the wood.'),
  ('batwaves-hunt', 'Echo Hunter', 'Hunt bugs at night the way a bat does: time an echo to find the distance, compare your ears, use the Doppler effect, and find the silent note made by interference. Then aim, fly and catch the bug for points.'),
  ('echo-hunter-museum', 'Echo Hunter: Museum Version', 'A short bat hunt with no calculations: read an echo time off marked arcs, compare your ears, listen for the Doppler effect, find the silent note, then aim and catch the bug.'),
  ('piano-beats', 'Piano Beats', 'Look inside a grand piano and tune it by ear. Ding a tuning fork, press the key, tap constructive and destructive interference, then see and hear the beats. Turn the peg until the beats stop, then play a song.'),
 ('piano-beats-museum', 'Piano Beats: Museum Version', 'Two short cards explain wave interference and beats. Then ding a tuning fork, press the key, watch the two waves add, and turn the peg until the beats are gone.'),
  ('waves-cluster-practice', 'Regents Waves Cluster Practice', 'Seventeen Regents-style waves stories: name the phenomena, tap the diagrams, substitute into formulas and test claims.'),
 ]),
 ('electricity', 'Electricity', 'Charges, electric fields, potential difference and circuits.', [
   ('charge-run', 'Electric Charge Run', 'A one-button runner game with five tracks: flip your charge to run between plates, race the clock, balance an oil drop, curve through a magnetic field or steer with point charges.'),
   ('circuit-builder', 'Circuit Builder', 'Build circuits with batteries, resistors and bulbs, watch the current loops, fill in RVIP charts and crack mystery circuits.'),
   ('electrostatics-cluster-practice', 'Regents Electrostatics Cluster Practice', 'Ten Regents-style stories: Coulomb’s law, electric fields, W = qV, electronvolts and conservation of energy.'),
   ('current-electricity-cluster-practice', 'Regents Current Electricity Cluster Practice', 'Ten Regents-style circuit stories: Ohm’s law, power and energy, series and parallel circuits, meters and conservation of energy.'),
   ('magnetism-cluster-practice', 'Regents Magnetism Cluster Practice', 'Five Regents-style magnetism stories: field lines and compasses, currents that make fields, electromagnets and electromagnetic induction, with tap-the-diagram and misconception questions.'),
 ]),
 ('fluids', 'Fluids and Pressure', 'Buoyancy, pressure and flow.', [
   ('fluid-mechanics-challenge', 'Fluid Mechanics Challenge', 'Buoyancy free-body diagrams and Bernoulli energy bar graphs.'),
   ('pressure-and-buoyancy-lab', 'Pressure and Buoyancy Lab', 'Balloons, air molecules and the forces on them.'),
   ('bernoullis-principle', "Bernoulli's Principle", 'Watch pressure and speed change as fluid flows.'),
 ]),
 ('lab', 'Lab Investigations', 'Virtual versions of the investigation labs, plus a graphing tool.', [
   ('wheels-to-watts-virtual-lab', 'Wheels to Watts', 'Waterwheel energy conversion lab.'),
   ('thermal-tales-virtual-lab', 'Thermal Tales', 'Calorimetry and heat transfer lab.'),
   ('induction-junction-virtual-lab', 'Induction Junction', 'Circuits and electromagnetic induction lab.'),
   ('determining-coefficients-of-friction', 'Coefficients of Friction', 'Turntable, force sensor pull and tilting ramp labs.'),
   ('determining-acceleration-due-to-gravity', 'Acceleration Due to Gravity', 'Freefall and pendulum labs.'),
   ('determining-the-spring-constant', 'Determining the Spring Constant', 'Hanging spring, spring gun, launcher and oscillating spring labs.'),
   ('determining-rotational-inertia', 'Determining Rotational Inertia', 'Falling mass and pulley, rolling down an incline, and rotational impulse labs.'),
   ('determining-fluid-density-atmospheric-pressure', 'Determining Fluid Density and Atmospheric Pressure', 'Pressure probe, buoyancy and force sensor, and horizontal Venturi pipe labs.'),
 ]),
]

def flags(slug):
    src = open(REPO + slug + '.html', encoding='utf-8').read()
    low = src.lower()
    scored = ('redobox' in low) or ('half credit' in low)
    pdf = 'jspdf' in low
    return scored, pdf

nav, sections = [], []
count = 0
for tid, title, blurb, items in TOPICS:
    if tid != 'featured': nav.append(f'<a href="#{tid}"><span class="ico">{ICONS[tid]}</span>{html.escape(title)}</a>')
    cards = []
    for slug, t, d in items:
        assert os.path.exists(REPO + slug + '.html'), slug
        assert os.path.exists(REPO + 'assets/previews/' + slug + '.jpg'), slug
        scored, pdf = flags(slug)
        tags = ''
        if scored: tags += '<span class="tag scored">Scored</span>'
        if pdf: tags += '<span class="tag">PDF download</span>'
        count += 1
        cards.append(
            f'<li class="card" data-text="{html.escape((t + " " + d + " " + title).lower(), quote=True)}">'
            f'<a href="{slug}.html">'
            f'<span class="thumb"><img src="assets/previews/{slug}.jpg" alt="Preview of {html.escape(t, quote=True)}" width="720" height="450" loading="lazy"></span>'
            f'<span class="body"><span class="name">{html.escape(t)}</span><span class="desc">{html.escape(d)}</span>'
            f'<span class="tags">{tags}</span></span></a></li>')
    if tid == 'featured':
        sections.append(f'<section class="topic featured" id="featured"><ul class="grid">{"".join(cards)}</ul></section>')
        continue
    sections.append(
        f'<section class="topic" id="{tid}">'
        f'<div class="topic-head"><span class="ico big">{ICONS[tid]}</span>'
        f'<div><h2>{html.escape(title)}</h2><p>{html.escape(blurb)}</p></div></div>'
        f'<ul class="grid">{"".join(cards)}</ul></section>')

HERO_SVG = ('<img class="banner" src="assets/banner.jpg" width="1600" height="686" alt="Cartoon amusement park with a roller coaster loop. Arrows show velocity, normal force, gravity and acceleration on a rider, and the title reads Physics Simulations.">')

TEMPLATE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Physics Simulations</title>
<meta name="description" content="Interactive physics simulations for students, organized by topic.">
<meta name="theme-color" content="#155E57">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23155E57'/%3E%3Ccircle cx='16' cy='16' r='9' fill='none' stroke='white' stroke-width='2'/%3E%3Ccircle cx='23' cy='11' r='3' fill='white'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap">
<style>
:root{
  --paper:#E3EBE5; --panel:#FAFCFA; --panel-2:#F0F5F1; --ink:#1B2925; --ink-2:#53625D; --line:#C5D3C9;
  --accent:#155E57; --accent-ink:#FFFFFF; --accent-soft:#D3E7E1; --red:#C42E3A; --blue:#1F5FB4; --amber:#A86A00;
  --shadow:0 1px 2px rgba(20,40,32,.08), 0 6px 18px rgba(20,40,32,.07); --shadow-up:0 2px 4px rgba(20,40,32,.10), 0 14px 30px rgba(20,40,32,.14);
  --focus:#D18F00; color-scheme:light;
}
@media (prefers-color-scheme: dark){
  :root{
    --paper:#111916; --panel:#18221E; --panel-2:#1D2924; --ink:#E1EBE5; --ink-2:#A2B2AB; --line:#31423B;
    --accent:#5DC3B5; --accent-ink:#0D1916; --accent-soft:#1F3B35; --red:#F2646F; --blue:#6CA5F6; --amber:#F2B544;
    --shadow:0 1px 2px rgba(0,0,0,.4), 0 6px 18px rgba(0,0,0,.3); --shadow-up:0 2px 4px rgba(0,0,0,.5), 0 14px 30px rgba(0,0,0,.45);
    --focus:#F2B544; color-scheme:dark;
  }
}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:'Atkinson Hyperlegible',Verdana,'Segoe UI',system-ui,sans-serif;font-size:16px;line-height:1.5;-webkit-text-size-adjust:100%}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px;border-radius:8px}
.wrap{max-width:1180px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}

/* hero */
.hero{background:linear-gradient(180deg,var(--accent-soft),var(--paper));border-bottom:1px solid var(--line);position:relative;overflow:hidden}
.hero .wrap{padding-top:26px;padding-bottom:30px}
.banner{display:block;width:100%;height:auto;border-radius:18px;border:1px solid var(--line);box-shadow:var(--shadow);margin:0 0 26px}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
.eyebrow{display:inline-block;font-weight:700;font-size:.82rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin:0 0 10px}
h1{font-size:clamp(2.1rem,1.4rem + 3vw,3.4rem);line-height:1.05;letter-spacing:-.02em;margin:0 0 12px}
.lede{font-size:1.12rem;color:var(--ink-2);max-width:46ch;margin:0 0 22px}
.search{position:relative;max-width:440px}
.search svg{position:absolute;left:14px;top:50%;width:20px;height:20px;transform:translateY(-50%);fill:none;stroke:var(--ink-2);stroke-width:2;stroke-linecap:round;pointer-events:none}
.search input{width:100%;font:inherit;font-size:1.02rem;padding:13px 16px 13px 44px;border-radius:999px;border:1.5px solid var(--line);background:var(--panel);color:var(--ink);box-shadow:var(--shadow)}
.search input::placeholder{color:var(--ink-2);opacity:.85}

/* topic chips */
.chips{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--paper) 90%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.chips .wrap{display:flex;gap:8px;overflow-x:auto;padding-top:10px;padding-bottom:10px;scrollbar-width:thin}
.chips a{flex:none;display:inline-flex;align-items:center;gap:7px;padding:7px 14px 7px 10px;border-radius:999px;border:1.5px solid var(--line);background:var(--panel);color:var(--ink);font-weight:700;font-size:.92rem;text-decoration:none;white-space:nowrap}
.chips a:hover{border-color:var(--accent);color:var(--accent)}
.ico svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;display:block}
.chips .ico{color:var(--accent);display:inline-flex}

/* notice */
.notice{margin:26px 0 0;display:flex;gap:12px;align-items:flex-start;padding:13px 16px;border-radius:14px;border:1px solid var(--line);background:var(--panel);box-shadow:var(--shadow)}
.notice svg{flex:none;width:22px;height:22px;margin-top:2px;fill:none;stroke:var(--amber);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.notice p{margin:0}

/* topics */
main{padding-bottom:30px}
.topic{padding-top:40px;scroll-margin-top:56px}
.topic-head{display:flex;align-items:center;gap:14px;margin-bottom:16px}
.ico.big{flex:none;display:grid;place-items:center;width:50px;height:50px;border-radius:14px;background:var(--accent);color:var(--accent-ink)}
.ico.big svg{width:28px;height:28px}
h2{font-size:1.5rem;line-height:1.2;margin:0}
.topic-head p{margin:2px 0 0;color:var(--ink-2)}
.grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.card[hidden]{display:none}
.card a{display:flex;flex-direction:column;height:100%;border-radius:16px;overflow:hidden;background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);color:inherit;text-decoration:none;transition:transform .16s ease,box-shadow .16s ease,border-color .16s ease}
.card a:hover{transform:translateY(-3px);box-shadow:var(--shadow-up);border-color:var(--accent)}
.thumb{display:block;aspect-ratio:16/10;background:var(--panel-2);overflow:hidden;border-bottom:1px solid var(--line)}
.thumb img{display:block;width:100%;height:100%;object-fit:cover;object-position:top left;transition:transform .35s ease}
.card a:hover .thumb img{transform:scale(1.04)}
.body{display:flex;flex-direction:column;gap:4px;padding:13px 15px 15px;flex:1}
.name{font-weight:700;font-size:1.06rem;line-height:1.25}
.desc{color:var(--ink-2);font-size:.93rem}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:8px}
.tags:empty{display:none}
.tag{font-size:.76rem;font-weight:700;padding:2px 9px;border-radius:999px;border:1px solid var(--line);color:var(--ink-2);background:var(--panel-2)}
.tag.scored{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.empty{display:none;text-align:center;color:var(--ink-2);padding:50px 0}
.outside{padding-top:40px}
.outside h2{margin-bottom:6px}
.outside > p{margin:0 0 16px;color:var(--ink-2)}
.outside ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.outside a{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 16px;border-radius:14px;background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);color:var(--ink);text-decoration:none;font-weight:700}
.outside a:hover{border-color:var(--accent);color:var(--accent)}
.outside small{display:block;font-weight:400;color:var(--ink-2);font-size:.9rem}
.outside svg{flex:none;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.empty.show{display:block}
.featured{padding-top:28px}

footer{border-top:1px solid var(--line);color:var(--ink-2);font-size:.9rem}
footer .wrap{padding-top:22px;padding-bottom:34px;display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:space-between}

@media (max-width:820px){
  .hero .wrap{padding-top:16px;padding-bottom:22px}
  .banner{border-radius:12px;margin-bottom:18px}
}
@media (max-width:480px){ .grid{grid-template-columns:1fr} .topic-head h2{font-size:1.3rem} }
@media (prefers-reduced-motion:reduce){ html{scroll-behavior:auto} .card a,.thumb img{transition:none} }
</style>
</head>
<body>
<header class="hero">
  <div class="wrap">
    __HERO__
    <div>
      <span class="eyebrow">H·S·I Physics</span>
      <h1 class="sr-only">Physics Simulations</h1>
      <p class="lede">Pick a topic, open a simulation, and work through it. Look at the preview first to find the one you need.</p>
      <label class="search"><span class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search simulations</span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <input id="q" type="search" placeholder="Search simulations" autocomplete="off">
      </label>
    </div>
  </div>
</header>

<nav class="chips" aria-label="Topics"><div class="wrap">__NAV__</div></nav>

<main class="wrap">
  <div class="notice" role="note">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 11l5 5 5-5M5 21h14"/></svg>
    <p><strong>Download your work as a PDF before you leave a scored simulation.</strong> The badge in the top-right corner of each simulation shows whether this browser is saving your work.</p>
  </div>
  __SECTIONS__
  <p id="empty" class="empty">No simulations match your search.</p>
  <section class="outside" aria-labelledby="outside-h">
    <h2 id="outside-h">Other sites</h2>
    <p>These simulations are hosted by other teachers. They open in a new tab.</p>
    <ul>
      <li><a href="https://physicscentral.hinsdale86.org/x9/pluginfile.php/24262/mod_resource/content/3/kai-raft-center-of-mass.html" target="_blank" rel="noopener">
        <span>Kai's Raft: Center of Mass<small>Walk on a floating raft and watch the center of mass.</small></span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></li>
      <li><a href="https://physicscentral.hinsdale86.org/x9/pluginfile.php/23995/mod_resource/content/4/U2A%20FBD%20Simulator-1.html" target="_blank" rel="noopener">
        <span>U2A Free-Body Diagram Simulator<small>Build free-body diagrams, a simpler version of the Free-Body Diagram Challenge.</small></span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></li>
      <li><a href="https://physicscentral.hinsdale86.org/x9/pluginfile.php/23996/mod_resource/content/4/U2A_Newtons_Laws_Interactive%20%283%29.html#p1" target="_blank" rel="noopener">
        <span>U2A Newton's Laws Interactive<small>Learn to draw free-body diagrams and use Newton's second law.</small></span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></li>
      <li><a href="https://buildphysics.com/" target="_blank" rel="noopener">
        <span>Build Physics Sandbox<small>A free physics sandbox for building and running mechanics problems.</small></span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></li>
      <li><a href="https://physicsfigures.com/" target="_blank" rel="noopener">
        <span>Physics Figures<small>A free tool for making physics diagrams and graphs for worksheets and slides.</small></span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></li>
    </ul>
  </section>
</main>

<footer><div class="wrap"><span>H·S·I Physics Simulations</span><span>__COUNT__ simulations in __TOPICS__ topics</span><span>© 2026 H·S·I Physics. All rights reserved.</span></div></footer>

<script>
(function(){
  var q = document.getElementById('q'), cards = [].slice.call(document.querySelectorAll('.card')),
      topics = [].slice.call(document.querySelectorAll('.topic')),
      empty = document.getElementById('empty');
  function run(){
    var s = q.value.trim().toLowerCase(), any = false;
    cards.forEach(function(c){ c.hidden = !!s && c.getAttribute('data-text').indexOf(s) < 0; });
    topics.forEach(function(t){
      var vis = t.querySelectorAll('.card:not([hidden])').length > 0;
      t.hidden = !vis; var chip = document.querySelector('.chips a[href="#' + t.id + '"]'); if (chip) chip.style.display = vis ? '' : 'none'; if (vis) any = true;
    });
    empty.classList.toggle('show', !any);
  }
  q.addEventListener('input', run);
})();
</script>
</body>
</html>
'''

page = (TEMPLATE.replace('__HERO__', HERO_SVG).replace('__NAV__', ''.join(nav))
        .replace('__SECTIONS__', ''.join(sections)).replace('__COUNT__', str(count)).replace('__TOPICS__', str(len(TOPICS))))
open(REPO + 'index.html', 'w', encoding='utf-8').write(page)
print('home page written:', count, 'cards,', len(page) // 1024, 'KB')
