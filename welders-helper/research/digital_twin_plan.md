# Shad's plan doc (19 Dec, OK'd): https://claude.ai/artifact/TGHDKq6dC1ybgSZjPhF7tg (plain-text copy)

# E6010 stick arc, start to finish, and how we build it
·
## What this is
A one-for-one 6010 sim is mostly a light and timing problem, not a looks problem. Get the electrical side and the arc’s real brightness right, then put a real lens in front of it, and the thin bright crescent, the dark-edged puddle and the crackle all fall out of the numbers.
Part 1 is the real thing, from strike to cooled weld, with sources linked inline. Part 2 maps each piece to a module in Welder’s Helper, in build order, with how each gets graded against through-the-lens video.
The game’s last tries scored 6 for three reasons this doc keeps coming back to:
<bold>The arc is a wide streaky splash.</bold> A real 6010 arc through a shade 10 is a small, very bright cone sitting in a crater the rod has dug. Its light should not spread across the frame.
<bold>The puddle looks blotchy with a bright rim.</bold> A real puddle is brightest right under the arc and fades smoothly outward, with a dull slag film floating on top.
<bold>Grey haze beside the rod.</bold> Real 6010 smoke is there, but through a dark lens it is lit by the arc from inside, so it shows as a faint orange-white glow close to the arc, not flat grey.
# Part 1: The real thing
## 1.1 The machine and the electrical side
A stick machine holds the current roughly steady and lets the voltage float with arc length. That one fact decides how the arc reacts to every move the welder makes.
<bold>Polarity.</bold> 6010 runs on DC electrode positive (DCEP, “reverse polarity”): the rod is +, the pipe is −. <link href='https://plymovent.rapidwelding.com/files/FLEETWELD-5P.pdf'>Lincoln’s Fleetweld 5P+ sheet</link> lists DC+ as preferred. 6010 has a sodium coating, which won’t keep an AC arc alive through the 120 zero-crossings a second; 6011 swaps in potassium to run on AC (<link href='https://www.cwbgroup.org/node/40884'>CWB Group</link>).
<bold>Constant current (CC).</bold> A stick machine has a steep, drooping volt-amp curve. <link href='https://www.twi-global.com/technical-knowledge/job-knowledge/power-source-characteristics-121'>TWI</link> gives the numbers: a ±5 V swing from arc length changes current only about ±8 A at 150 A. A MIG machine would swing about ±40 A. So when the welder lengthens the arc, voltage goes up, current dips a little, and the arc gets wider and lazier.
<bold>Voltage.</bold> Open-circuit voltage (OCV) is what the leads read with no arc, usually 60 to 80 V on a stick machine. <link href='https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142'>TWI</link> puts cellulosic rods at around 70 V, higher than rutile rods, which is why weak machines struggle to strike 6010. Once lit, <link href='https://www.millerwelds.com/resources/article-library/selecting-a-constant-current-cc-dc-welder-for-training-purposes'>Miller</link> says a normal stick arc sits about 20 V. A 6010’s hydrogen-rich arc runs a few volts higher than that (approximate: 24 to 30 V on a normal arc length).
<bold>Arc length.</bold> Rule of thumb: arc length about equal to the core wire diameter. Roughly 15 to 18 V of the arc voltage is lost at the two ends (the rod tip and the pool), and the rest scales with the gap in between, roughly 1 to 2 V per mm (approximate, standard arc physics).
<bold>Arc force (dig).</bold> When the rod gets close enough that voltage falls under about 20 V, machines with dig control push the current up to stop the rod from sticking (<link href='https://www.millerwelds.com/resources/article-library/selecting-a-constant-current-cc-dc-welder-for-training-purposes'>Miller</link>). Pipe welders turn dig up for 6010 roots because it helps punch through.
### Amps by rod size (Fleetweld 5P+, DC+)
Rod diameter | Amps (Lincoln range) | Typical pipe use
3/32 in (2.4 mm) | 50 to 85 A | Thin wall, tight roots
1/8 in (3.2 mm) | 75 to 135 A | Most root passes
5/32 in (4.0 mm) | 100 to 175 A | Hot pass, heavier roots
3/16 in (4.8 mm) | 140 to 225 A | Fill on thick wall
Source: <link href='https://plymovent.rapidwelding.com/files/FLEETWELD-5P.pdf'>Lincoln Fleetweld 5P+ data</link>.
<bold>Arc blow.</bold> On DC the arc’s own magnetic field can push it sideways when the field around it is lopsided: near the end of a joint, a corner, or the ground clamp. <link href='https://prodcd.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Welding-How-Tos/Prevent-Arc-Blow'>Lincoln</link> lists the cures: shorter arc, less current, angle the rod against the blow, weld toward a tack, move the ground. On a pipe root it shows as the arc wandering to one bevel and the puddle pulling with it.
## 1.2 Striking the arc and the plasma
The arc is a gas made electric: a column of plasma a few millimetres long, hot enough to glow white, sitting inside a cup the rod’s coating has burned into its own tip.
<bold>The strike.</bold> Scratch or tap the rod on the steel. For an instant it’s a dead short: current jumps, the contact point melts, the welder lifts, and the gap fills with ionized metal vapour and gas. Now current flows through the gas itself. A fresh 6010 strikes easily. A used rod has a coating cup and slag on its tip that has to be knocked off first.
<bold>Where the heat lands.</bold> With DCEP the rod tip is the anode (electrons slam into it) and the pipe is the cathode. In stick welding, DCEP gives deeper penetration and DCEN melts the rod faster and runs cooler on the pipe, which is why <link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln’s pipeline guide</link> suggests DC− on thin wall to avoid burn-through. On the steel side the cathode spots dance across the oxide and pool surface, which is part of why the pool edge looks lively.
<bold>Temperature.</bold> The arc gap splits into three zones: a thin, cooler layer at the rod tip, a thin layer at the pool, and the plasma column in between. The column of a stick arc is about 6,000 K at its core, against 20,000 K or more for TIG and MIG (<link href='https://www.slideshare.net/slideshow/physics-of-welding-arc/248338101'>Physics of the Welding Arc slides</link>). It is hottest on the centre line and falls off quickly toward the edge, so the bright part is narrow.
### Why it looks like a thin crescent, not a splash
<bold>The coating cup hides most of it.</bold> 6010 coating burns back slower than the core wire, leaving a sleeve 1 to 2 mm long around the arc (approximate). The arc leaves from inside that cup.
<bold>The rod is buried.</bold> On a root the rod is dragged in contact with both bevels, so the arc sits down in the joint and the keyhole. From the welder’s eye, the bevel walls and the rod hide the column.
<bold>What spills out is an edge.</bold> The visible light is where the arc and the white-hot crater lip show past the cup and the bevels: a bright arc-shaped sliver, brightest at the rod tip, gone within a few millimetres.
That is geometry plus a narrow, steep temperature profile. A wide streaky splash means the engine is spreading the light (bloom or blur that real optics don’t make) or treating the column as fat and evenly hot.
### The light itself
Band | Range | What it does
Ultraviolet | 200 to 400 nm | Welder’s flash and skin burn; the lens blocks almost all of it
Visible | 400 to 700 nm | What the eye sees through the lens
Infrared | 700 to 1,400 nm | Heat on the face; the lens cuts it too
Ranges from <link href='https://scienceinsights.org/why-is-welding-so-bright-plasma-uv-and-more/'>Science Insights</link>. The visible light is a white continuum with bright lines on top. For 6010 the sodium in the coating adds strong yellow-orange (589 nm) and the hydrogen adds red (656 nm), which is why a 6010 arc looks warmer and more orange-white than a TIG arc’s blue-white (standard spectroscopy, not measured for 6010 here).
### How bright
<bold>Against its surroundings.</bold> <link href='https://blog.xiris.com/blog/bid/266017/weld-cameras-better-than-the-human-eye'>Xiris</link> puts the arc tip at up to 10 million times brighter than the steel around it (over 140 dB). The eye handles about 1,000,000 to 1, a normal camera about 1,000 to 1.
<bold>Against the sun.</bold> Per square millimetre, a stick arc is in the same league as the sun’s disc (Xiris gives the sun about 1.5 billion cd/m²). The build session’s figure for a stick arc is about 100 million cd/m², from Okuno’s work; I could not reopen that paper today, so treat it as the game’s working number. What makes the arc so much harsher than the sun in practice is that you stare straight at it from 40 cm, it fills more of your view, and it pours out UV.
The practical point for the game: the arc must be the brightest thing in the scene by a factor of millions, and only the lens makes it viewable.
## 1.3 What the 6010 coating does
The coating is about 30% cellulose, basically wood fibre, held on with sodium silicate (<link href='https://en.wikipedia.org/wiki/Cellulose_electrode'>Wikipedia: cellulose electrode</link>). Almost everything that makes 6010 feel like 6010 comes from burning that cellulose.
What burns | What it makes | What you see and feel
Cellulose | Hydrogen, carbon monoxide, CO₂ (<link href='https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142'>TWI</link>) | A gas shield instead of a thick slag blanket; lots of smoke
Hydrogen in the arc | It splits apart in the hot core and joins back up at the pool, dumping heat there | The “punchy”, digging arc; about 70% deeper penetration than other rods at the same amps (<link href='https://en.wikipedia.org/wiki/Cellulose_electrode'>Wikipedia</link>)
Sodium silicate | Binder and arc stabilizer | Yellow-orange tint in the arc; DC only
Small mineral share (titanium, silicates, ferromanganese) | Thin slag, deoxidizers | A thin, brittle, glassy slag that needs brushing, not the peel-off shell of 7018
<bold>Penetration and the dig.</bold> The hydrogen-rich gas raises the arc’s voltage and pressure. The arc digs a crater and blows the molten metal back, which is how a 6010 keeps a keyhole open on a root.
<bold>Spatter and fume.</bold> <link href='https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142'>TWI</link> says cellulosic rods spatter more than rutile, and that the spatter is what limits how high you can turn the amps. The fume is mostly iron oxide with sodium compounds, carried up by the hot gas.
<bold>Hydrogen in the weld.</bold> Cellulosic rods leave about 30 to 45 ml of hydrogen per 100 g of weld metal (<link href='https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142'>TWI</link>), far more than low-hydrogen rods. That is why pipeline procedures want the hot pass on fast (Lincoln’s guide says within five minutes of the root) and control preheat.
<bold>Moisture.</bold> Unlike 7018, a 6010 needs some moisture in its coating to run right, so it is kept dry but not oven-baked (common pipeline practice). A baked or soaked 6010 runs rough: more spatter, harder starts, porosity.
<bold>The burn-back cup.</bold> The coating melts slower than the core, so a short sleeve sticks out past the wire. It aims the arc like a nozzle, lets the welder drag the rod on the bevels without shorting, and hides part of the arc from view.
## 1.4 Metal transfer: how the rod gets into the joint
A 6010 moves metal as a fast stream of small drops, blown across by the coating’s gas, with brief shorts when the rod is dragged tight. You never see single drops through the lens; you see a flicker, a fizz of sparks and the crackle.
<bold>How a drop forms.</bold> The core wire melts at its tip inside the coating cup. A drop grows, gets pinched off by the current’s own magnetic squeeze, and is pushed toward the pool by the gas jet and arc pressure. With cellulosic rods, gas forming inside drops can burst them, throwing spatter sideways (standard welding metallurgy; I found no 6010 high-speed study to cite today).
<bold>Shorts.</bold> When the rod is dragged on the bevels and the arc gets very short, a drop can touch the pool before it lets go. Current spikes, voltage drops near zero, the bridge snaps, and the arc relights. Each short is a sharp crack in the sound and a tiny flash.
<bold>How many, how big.</bold> Worked from Lincoln’s numbers: a 5/32 in rod burns about a rod a minute on a root (<link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln pipeline guide</link>). That is about 300 mm of 4 mm wire in 60 s, or roughly 60 mm³ of steel a second.
Drop diameter | Volume | Drops a second at 60 mm³/s
2 mm | 4.2 mm³ | about 15
1.5 mm | 1.8 mm³ | about 35
1 mm | 0.5 mm³ | about 115
Those are my estimates from the burn rate, not measurements. A real 6010 is a mix: mostly small drops at tens to a hundred-plus a second, plus some shorts and bursts.
<bold>Spatter.</bold> Some drops miss: they leave at an angle, burst, or get blown off by the gas. They fly as bright orange streaks, cool in flight, and stick to the bevel as small balls. 6010 makes more of them than most rods.
## 1.5 The puddle
The puddle is a small, shiny, moving mirror of liquid steel, hottest right under the arc and fading smoothly to the edge where it freezes. On a root it has a keyhole at its leading edge.
<bold>Size and temperature.</bold> A 5/32 in root puddle is roughly 6 to 10 mm across (approximate, about two rod diameters). Mild steel melts at about 1,500 °C (1,780 K), so the puddle’s edge is that temperature by definition. Under the arc it runs much hotter: weld-pool models of steel show surface temperatures near 2,500 K at the centre and gradients of thousands of degrees per millimetre (<link href='https://pdf.arxiv.org/pdf/1603.07124'>Kidess et al., TU Delft</link>).
<bold>What moves the liquid.</bold> Four pushes act at once:
<bold>Arc pressure and the gas jet</bold> press a dimple under the arc and shove metal backward. With 6010’s digging arc this is strong.
<bold>The current’s magnetic squeeze</bold> (Lorentz force) stirs the pool downward and inward.
<bold>Surface tension changes with temperature (Marangoni).</bold> Steel with some sulphur or oxygen pulls surface flow inward, giving a deeper, narrower pool; very clean steel flows outward and runs wide and shallow. Flow can reach about 2 m/s at the hottest spots (<link href='https://pdf.arxiv.org/pdf/1603.07124'>Kidess et al.</link>).
<bold>Gravity.</bold> On pipe it changes all around the clock: at 12 o’clock the pool sags into the joint, at 3 and 9 it wants to run down, at 6 it hangs overhead. That is why pipe welders change amps, angle and speed as they go around.
<bold>The keyhole.</bold> On an open root the arc melts through both lands and leaves a small hole at the front of the puddle, about the size of the rod core. <link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln</link>: no keyhole means no penetration; too big means lower the amps, travel faster, add drag angle or ease off pressure.
### How it looks through the lens
<bold>A mirror, not a lamp.</bold> Liquid steel is shiny. Much of what makes a puddle readable is the arc reflected in it: a hot white glint that slides as the surface ripples. Its own glow (Planck light at 1,800 to 2,500 K, at an emissivity of about 0.3 to 0.4 for liquid steel, approximate) is orange-yellow and much dimmer than the arc.
<bold>Smooth falloff.</bold> Brightest under the arc, smoothly dimmer to the edge. No bright rim. A bright rim in the game means something adds light at the boundary that real physics doesn’t.
<bold>The edge is readable.</bold> Where liquid turns solid, the surface goes from mirror to matte, so the edge shows as a change in shine more than a change in colour.
<bold>A slag film floats on top.</bold> Dull, darker patches drift back from the arc and pile at the trailing edge and the toes. With 6010 the film is thin.
<bold>The keyhole is dark.</bold> It shows as a small dark notch just ahead of the puddle, with a bright ring of melting land around it.
<bold>Behind the puddle</bold> the bead freezes in ripples, glowing dull red for a second or two, then going dark through the lens.
## 1.6 The welder’s view through each shade
Each shade number darker cuts the light about 2.7 times, and it cuts everything by the same factor. A darker lens doesn’t change how much brighter the arc is than the puddle; it pushes the dim things (the joint, the cooling bead, the smoke) below what the eye can see.
<bold>The formula.</bold> Shade number S and visible transmittance T are tied by:
So T = 10 to the power of −(3/7)(S − 1). It matches the optical density table on <link href='https://en.wikipedia.org/wiki/Welding_helmet'>Wikipedia’s welding helmet page</link> (shade 10.33 = 0.01%). Real standards define each shade as a band around that centre value.
<bold>What a lens actually passes.</bold> My numbers below: the arc at the game’s 100 million cd/m², and the puddle as Planck glow times an emissivity of 0.35 (about 700,000 cd/m² at a 2,500 K centre, 35,000 at the 1,780 K edge). For scale, a phone screen is about 500 cd/m², and below about 1 cd/m² the eye starts losing colour and detail.
Shade | Light passed | Arc seen at | Puddle centre | Puddle edge | What you see
9 | 0.037% | 37,000 | 260 | 13 | Arc, whole puddle, the bevels lit by the arc, smoke glow, some of the joint ahead
10 | 0.014% | 14,000 | 97 | 4.9 | Arc and puddle clearly, the bevel edges near the arc, keyhole dark
11 | 0.0052% | 5,200 | 36 | 1.8 | Arc and puddle; the joint ahead fades out
12 | 0.0019% | 1,900 | 13 | 0.7 | Arc and the hot middle of the puddle; edge getting hard to read
13 | 0.0007% | 720 | 5 | 0.25 | Little but the arc and the puddle’s core
All luminances in cd/m², after the lens. <link href='https://www.aws.org/magazines-and-media/welding-digest/wd-nov-2025--complete-welding-lens-shade-chart--safety-guide-for-eye-protection/'>AWS</link> recommends shade 10 to 12 for stick at 60 to 160 A; <link href='https://www.safety.duke.edu/sites/default/files/WeldFilterLens.pdf'>Duke’s guide</link> lists shade 10 for rods up to 5/32 in.
### What this means for the look
<bold>The arc always clips to white.</bold> Even at shade 13 it’s brighter than a phone screen. The eye sees it as a white-hot core with a coloured fringe.
<bold>The puddle lives in the middle of the range.</bold> At shade 10 it’s around the brightness of a dim screen, so its colour and shine read well. That is why shade 10 is the common pick for 6010.
<bold>The bevels and joint are lit by the arc,</bold> not by the shop. Steel within a few centimetres of a 100-million cd/m² source is bright, falling off with the square of the distance. That reflected light is what you see of the joint at shade 9 to 10, and it disappears first as you go darker.
<bold>The eye adapts.</bold> Behind the lens, the pupil and retina settle to the bright arc in a second or two. Anything more than about 1,000 to 10,000 times dimmer than the arc goes black.
<bold>Lens tint.</bold> Passive glass is green; most auto-darkening lenses are green or blue-green unless sold as “true colour”. The tint shifts the arc toward green-white and the puddle toward yellow-green.
## 1.7 The sound
The arc is a loudspeaker: the sound is the rate of change of the arc’s power. Every time voltage or current jumps (a drop letting go, a short, a gas burst), the hot gas expands or shrinks and makes a pressure pulse.
<bold>The physics.</bold> <link href='https://pmc.ncbi.nlm.nih.gov/articles/PMC3290464'>Cayo and Alfaro</link> model arc sound as proportional to d(V·I)/dt, the time derivative of arc voltage times current. Arc ignition gives a large sound peak, extinction a smaller one. Their spectra (MIG) peak around 2 kHz. The same model fits stick, because the source is the same: a column of gas heated and cooled by changing power.
<bold>Why 6010 crackles.</bold> Its drops, shorts and gas bursts are irregular and fast, tens to a hundred-plus events a second (section 1.4). Each is a sharp click. Packed together they make the dry, aggressive crackle, like bacon frying hard. A 7018 sounds smoother and softer because it has fewer shorts and no cellulose gas.
<bold>What changes it.</bold>
Change | Sound | Why
Arc too long | Hiss and flutter, fewer cracks | Fewer shorts, wandering column
Arc tight, rod dragged | Harder, faster crackle | More shorts
Amps up | Louder, more spatter pops | More power, bigger swings
Burning through / keyhole too big | Hollow rush, crackle thins out | Arc blowing through the root
Rod about to stick | Rapid crackle, then a thud and silence | Shorts merge into a dead short
Wet or baked rod | Uneven pops and spits | Irregular gas bursts
Pipe welders use this. A steady, even crackle on a root means the keyhole is right and the arc is tight.
<bold>Shad’s field note (his guess, Dec 19).</bold> A 6010 root should sound like bacon or eggs frying, a very steady crackle, as if it’s inside a tube. You judge a root by watching the keyhole and listening together.
<bold>Checked against sources, it holds up.</bold> <link href='https://blog.xiris.com/blog/what-does-welding-sound-like-smaw'>Xiris</link> says stick should sound like cooking bacon, and that you set amps by striking and adjusting until you hear bacon or eggs frying; overly loud means amps too high. On a 6010 root, a pipe welder on <link href='https://www.weldingtipsandtricks.com/pipe-rooting-in-6010.html'>Welding Tips and Tricks</link> pushes the rod in “until you hear a roaring coming from inside the pipe”, with a tiny keyhole behind the rod. So the tube sound is real: once the keyhole opens, part of the arc’s sound comes through the root from inside the pipe, which rings like a tube.
<bold>How the sim uses it.</bold> Sound is live feedback on arc length and keyhole, worked out from the engine, not played from a clip:
<bold>Tight arc, keyhole open:</bold> steady fry plus a low, hollow roar from inside the pipe (the inside of the pipe acting as a resonating tube, its pitch from the pipe size).
<bold>Arc too long:</bold> the crackle thins to a hiss and flutter; the roar drops away as the keyhole closes.
<bold>Too hot or keyhole too big:</bold> louder, rushier roar with the crackle thinning, a warning of burn-through.
<bold>About to stick:</bold> crackle speeds up, then a thud and silence.
Graded the same way as the picture: the player should be able to hold a good root by ear and eye together.
## 1.8 Technique on pipe: burn-off, sticking, drag and whip
A 5/32 in 6010 root on pipe runs about one rod a minute at around 130 A, going downhill, with the rod dragged on both bevels (<link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln pipeline guide</link>).
### The joint Lincoln assumes
Item | Value
Bevel | 30° each side (60° included)
Land | 1/16 in (1.6 mm), about the thickness of a penny
Root gap | 1/16 in (1.6 mm)
Root rod | 5/32 in at about 130 A to start; 1/8 in if the gap is tight
Hot pass | 5/32 or 3/16 in at 160 to 200 A, within five minutes of the root
Travel | About 12 in/min; weld length about equal to rod length used
Source: <link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln pipeline guide</link>.
<bold>Burn-off.</bold> A 14 in rod burns down to a 1.5 to 2 in stub (approximate). The higher the amps, the faster it goes and the longer the stub you throw away, because the last part overheats. Lincoln notes an overheated rod can catch fire; you drop it.
<bold>Drag (stovepipe root).</bold> The rod is held about square to the pipe and dragged in contact with both bevels, travelling downhill. The coating cup rides on the lands and sets the arc length for you. Pressure, angle and speed together size the keyhole. Lincoln’s fixes: no keyhole, add amps, push harder or slow down; keyhole too big, cut amps, speed up, add drag angle or ease off.
<bold>Whip.</bold> Mostly on uphill roots and when the puddle gets too hot: flick the rod forward along the joint a few millimetres, let the puddle cool and shrink, then bring it back to the crater. The arc stretches on the flick (voltage up, light spreads, puddle dims) and tightens on the return.
<bold>Ending a rod.</bold> A quick pull-out (“flick”) shrinks the keyhole left at the stop so the next rod ties in easier (Lincoln). Stops and restarts get ground out on high-strength pipe.
<bold>Stubbing and sticking.</bold> If the rod is pushed in too far or the amps are too low, the tip shorts to the puddle and welds itself on. The machine sits at short-circuit current, the rod glows red along its length, and you snap it free with a twist. Dig (arc force) fights this by boosting current as voltage drops.
<bold>Arc blow on pipe.</bold> Lincoln’s fix on a root is side pressure against the blow, or pointing the rod against it (riskier: it can undercut inside).
## 1.9 Cooling, colours, slag and defects
Within a second the puddle’s tail freezes into ripples; within a minute the bead goes from red to dark with a thin crust of slag, and the steel beside it shows heat colours.
<bold>Freezing.</bold> The pool freezes from its cool edges inward and backward, so grains grow toward the arc and the ripples curve back like chevrons. Each ripple marks a pulse: a whip, a change in drag pressure, a burst of drops. Even, tight ripples mean steady hands.
<bold>Glow as it cools.</bold> Using the same Planck numbers as section 1.6: steel at 1,200 K (dull red) is about 1,000 times dimmer than the 1,780 K puddle edge. So through a shade 10 the bead goes dark within a second or two of leaving the puddle, even though it’s still red-hot to the bare eye.
<bold>Heat colours.</bold> As the oxide film grows on the steel beside the bead, it shows bands, from the toe outward: grey, blue, purple, brown, straw, then clean steel (common shop knowledge: blue about 300 °C, straw about 200 °C). On a root, the inside of the pipe shows the same bands around the penetration.
<bold>Slag.</bold> 6010 slag is a thin, glassy, dark grey-brown film. It cracks off in flakes and needs a wire brush or a grinder; on pipe the root is ground before the hot pass (Lincoln).
### Defects and what causes them
Defect | What it looks like | Usual 6010 cause
Wagon tracks | Slag lines along both toes of the root, under the hot pass | Convex root not ground; hot pass too cold or late (<link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln</link>)
Undercut | A groove melted into the bevel or pipe wall at the toe, not filled | Amps too high, arc too long, wrong angle, travel too fast
Porosity | Round holes on the surface or inside | Long arc, wet or baked rod, dirty steel, arc blow pulling the gas shield away
Lack of fusion | Bead sitting on a bevel without melting into it | Cold, too fast, arc favouring one bevel, arc blow
Lack of penetration | Root not through; gap still visible inside | No keyhole: amps low, too fast, too little pressure
Burn-through / icicles | Hole or drips hanging inside the pipe | Keyhole too big: amps high, too slow, too much pressure
Stub-ins | A lump where the rod stuck | Rod pushed in too far, amps too low
Cracks at the crater | Star or line crack where a rod stopped | Stopping abruptly without filling the crater
# Part 2: How we build it into Welder’s Helper
## 2.1 The rule: a digital twin, not a painting
The game takes the real inputs (rod, machine, steel, welder, lens), runs the physics, and draws only what the physics produces. If the arc looks wrong, the fix goes into a number or an equation, never into a sprite or a hand-tuned glow.
Like your cake: you describe the flour, eggs, oven heat and time, bake it in the engine, and the jiggle comes out on its own. Here the inputs below go in, and the crescent, the puddle’s shine, the crackle and the slag come out.
## 2.2 Every input, with real values
Group | Input | Real value and unit | Drives
Rod | Class | E6010, cellulose sodium coating | Gas mix, dig, spatter, slag amount
Rod | Core wire diameter | 3.2 mm (1/8 in) or 4.0 mm (5/32 in) | Amp range, burn rate, drop size, arc width
Rod | Length | 350 mm (14 in) | Rod life, stub, overheating
Rod | Coating share of cellulose | about 30% by weight | Hydrogen in arc, penetration, smoke
Rod | Coating moisture | a few percent, not baked (approximate) | Spatter, starts, porosity
Machine | Polarity | DCEP | Heat split rod vs pipe, penetration
Machine | Set current | 75 to 135 A (1/8), about 130 A start (5/32 root) | Everything downstream
Machine | Open-circuit voltage | about 70 V | Striking, relighting after shorts
Machine | CC slope | about 1.6 A per volt (TWI: ±8 A per ±5 V) | How amps react to arc length
Machine | Dig | boost below about 20 V, 0 to 100% | Sticking, punch-through
Steel | Grade | e.g. API 5L X52 to X70 line pipe | Melting point, sulphur, how the pool flows
Steel | Pipe size and wall | e.g. NPS 6 to 12, 6 to 13 mm wall | Heat sink, burn-through risk
Steel | Bevel, land, gap | 30°, 1.6 mm, 1.6 mm | Keyhole, where the arc hides
Steel | Start temperature | −30 to +20 °C on site; preheat if the procedure says | Cooling speed, puddle size
Steel | Clock position | 12 to 6 o’clock, both sides | Which way gravity pulls the pool
Steel | Ground clamp location | anywhere on the pipe | Arc blow direction
Welder | Arc length | 2 to 6 mm | Voltage, arc width, shorts, sound
Welder | Travel speed | about 5 mm/s (12 in/min) on a root | Puddle size, keyhole, ripples
Welder | Rod angles | work and drag angle, degrees | Arc aim, keyhole, undercut
Welder | Rod pressure into joint | light to firm (game scale) | Keyhole size, sticking
Welder | Technique | drag or whip (whip distance and rhythm) | Puddle heat, ripple spacing
Welder | Hand wobble | small random motion | Realism of the bead
View | Shade number | 9 to 13 | What’s visible
View | Lens tint | green, blue-green or true colour | Colour of everything
View | Eye adaptation | settles in about a second | How fast the view adjusts after a strike
Values come from Part 1 and its sources. The few marked approximate are my estimates and should be tuned against video, not guessed at again.
## 2.3 The modules
Eight modules, each one a part of Part 1. Every module reads inputs and other modules’ numbers, and none of them draws anything the others didn’t compute.
### M1 Electrical and arc state (the foundation)
<bold>Computes, about 1,000 times a second:</bold> arc voltage from arc length (about 16 V at the ends plus 1 to 2 V per mm, approximate), current from the CC curve and dig, arc power V·I, and the arc’s state: lit, shorted, or out.
<bold>Also:</bold> heat split between rod tip and pipe, and an arc-blow push from the ground clamp position and joint ends.
<bold>Feeds:</bold> M2 (how wide and bright), M4 (burn rate, shorts), M5 (heat into the pool), M6 (sound).
<bold>Approximated:</bold> no plasma simulation. The arc is a short column with a set temperature profile scaled by current.
<bold>Checks:</bold> at 130 A set and a 3 mm arc, voltage 24 to 30 V; stretch the arc 2 mm and current dips about 3 A; push the rod in and it sticks unless dig is on.
### M2 Arc light and geometry
<bold>Computes:</bold> the arc as a narrow light source, a few millimetres long, brightest on its centre line, about 100 million cd/m² at the core. Its colour is a white continuum plus sodium yellow and hydrogen red.
<bold>The crescent comes from blocking, not drawing:</bold> the coating cup (its length from the burn-off in M4) and the bevel walls block the column from the eye’s point of view. What shows past them is the thin bright sliver.
<bold>Lights the scene:</bold> the bevels, puddle and smoke are lit by the arc with light falling off by the square of distance.
<bold>Fixes the wide streaky splash:</bold> the column stays narrow, and no light spreads beyond what M3’s lens and eye glare allow.
### M3 Lens and eye (the build session’s current step)
<bold>Computes:</bold> a physical brightness picture in cd/m² before any colour mapping. Then multiply by T for the shade (section 1.6), apply the lens tint, let the eye adapt toward the bright arc over about a second, and only then map to the screen.
<bold>The arc clips to white;</bold> the puddle sits mid-range at shade 10; the joint fades as the shade goes up, all from the same numbers.
<bold>Glare:</bold> only a small, tight glow around the arc (the eye’s own scatter), not a wide bloom. Streaks only if the lens is meant to be scratched.
<bold>Checks:</bold> shade +1 dims every pixel’s physical value by 2.7 times before the eye adapts; at shade 13 the joint ahead is black.
### M4 Metal transfer and spatter
<bold>Computes:</bold> burn-off from current and rod size, tuned so a 5/32 in rod at 130 A lasts about a minute (Lincoln). Drops of 1 to 2 mm grow and leave at tens to a hundred-plus a second, with random gas bursts. A drop that touches the pool before it leaves makes a short, which goes back into M1.
<bold>Spatter:</bold> some drops fly off as orange streaks, cool in flight, and stick to the bevel.
<bold>Approximated:</bold> drops are too small to see on screen, so they matter mostly as flicker, shorts, sound and mass added to the pool.
<bold>Checks:</bold> rod life 55 to 65 s at 130 A; event rate 30 to 150 a second.
### M5 The puddle (already strong: heat, flow, keyhole, porosity)
<bold>Add the four pushes from 1.5:</bold> arc pressure, magnetic stirring, Marangoni (its direction from the steel’s sulphur), and gravity by clock position.
<bold>Add reflection:</bold> the liquid surface mirrors the arc. This glint is the biggest missing piece of the puddle’s look.
<bold>Glow:</bold> Planck light times an emissivity that changes smoothly as metal freezes, with liquid shiny and solid matte.
<bold>Slag film:</bold> a thin layer floating on top, carried by the surface flow to the trailing edge and toes.
<bold>Fixes the blotchy pool and bright rim:</bold> smooth the temperature field; check nothing adds light at the liquid-solid boundary (an emissivity jump or an outline pass).
<bold>Checks:</bold> puddle 6 to 10 mm wide at 130 A on a root; keyhole about core size; ripples curve back toward the arc.
### M6 Sound
<bold>Computes:</bold> sound pressure from d(V·I)/dt, using M1’s and M4’s spikes at audio rate in a Web Audio worklet, filtered to the arc’s band (peak near 1 to 3 kHz), plus a soft hiss from the gas.
<bold>No recorded loops.</bold> If the pure model sounds thin, a short real 6010 recording can be used only to shape the filter, not played back.
<bold>Checks:</bold> long arc hisses; tight drag crackles harder; a stick ends in a thud and silence.
### M7 Smoke and fume
<bold>Computes:</bold> smoke made at a rate tied to burn-off, rising in a hot plume and drifting with any wind.
<bold>Lit only by the arc and the shop:</bold> smoke has no glow of its own. Through the lens it shows as a faint orange-white haze close to the arc and fades to nothing further out.
<bold>Fixes the grey haze beside the rod:</bold> grey means the smoke is lit by a flat light the lens should have cut.
**M7 build notes (19 Dec, night, before any code; the before picture: `concepts/site/out/lab/m7_smoke_before.jpg`, `tests/lab_still.py m7_smoke_before "--q=amps=90&secs=4&dist=400&fov=2.148&eyed=400"`):**
- Real references: `research/ref/lens/root/4fuSXbIuuiU_0155.jpg` (the standard root view: only a faint whitish haze along the rod, lit by the arc) and `research/ref/lens/root/-3vcGBhvxYQ_1258.jpg` (Taylor Welding, wider: the coating's flame a big torn translucent orange plume, faint bluish smoke curling beyond it).
- The engine already flies the coating's burning gas as parcels (`S.smk`: p, v, m, f unburnt fuel, T, b radius, from `S.addSmoke` at the arc's root each frame, `play/weldphys.js` step 7). Add to each parcel the iron fume boiled off that frame (`S.fume`, Langmuir, a few mg a second; as oxide about 1.38 times the iron) and the coating's soot (a stated yield of the fuel burnt, about 1%).
- Draw each parcel in `play/weldfx.js` as a camera-facing Gaussian sprite (sigma about b / 2), added light, depth-tested like the spatter: emission (1 - exp(-tau_a)) times the glow table at its T (the flame; soot's specific extinction about 8.7 m2/g, Mulholland and Croarkin 2000); scattering omega (1 - exp(-tau_e)) E p(theta) with E the arc's light (Larc times pi r^2 / d^2, as `arcLit` does) and the pool's, a Henyey-Greenstein phase (g about 0.5, stated) and fume extinction about 4 m2/g, albedo about 0.5 (stated). The total light of a thin parcel is omega kappa m E p whatever its shape. Then retire the stated fume fill (`o.fume`, `uFillE`) or work it out from the drawn smoke.
- Grade against both frames; the flame's brightness by Shad's memory of the hood.

**M7 as built (19 Dec, night):**
- Fume per parcel from the measured rate, not the pool's iron: EPA AP-42 Table 12.19-1 gives total fume per kg of electrode consumed, E6010 25.6 g, E7018 18.4 g (`fume` in each rod). At 90 A that's about 6.6 mg a second (published SMAW rates are 0.2 to 0.5 g a minute). The pool's own Langmuir iron (`S.fume`) is only about 0.04 mg a second of it; most fume boils off the tip and the drops.
- Soot is stated at 0.1% of the fuel burnt. At 1% its glow washed the frame orange. Hydrogen and CO burn almost clean, and a 6010's orange flame (the Taylor Welding frame) is most likely sodium's line from the binder. That flame is a later item.
- The shop's air is never still: `S.draft`, stated at 0.1 m/s across the joint. Entrained air brings its momentum, so the plume leans away. Without it, the eye 400 mm above the arc looks straight down the column, and the whole frame fills with forward-scattered haze.
- Drawing: each parcel is a camera-facing Gaussian ball.
  - The light falling on it is worked out at each point of its middle plane: four points down the arc's column, each judged past the rod and its cup (`rodClear`) at three depths, plus the pool's disc. The haze hugs the arc and fades as 1/d².
  - Fresh fume scatters 10% of aged fume, growing over 0.1 s.
  - The patchiness is ridged noise with its mean kept.
- Tries: 1 judged 3 (a broad tan wash, no draft, no cup shadow); 2 judged 3 (too faint, hard rod shadow in the haze).
- The fill light from the fume (`o.fume`, `uFillE`) still lights the steel. It isn't retired yet, because the pool's look was graded with it.
### M8 Slag, cooling and defects
<bold>Computes:</bold> cooling of the bead and pipe (the existing heat model), the glow fading through the lens, heat colours from each spot’s peak temperature, and a slag crust from coating used.
<bold>Defects come from engine state, not dice:</bold> undercut where the toe melted and drained; lack of fusion where a bevel face never reached melting; wagon tracks where slag stayed at the toes and the hot pass didn’t remelt it; burn-through where the keyhole grew past a limit; porosity from trapped gas (existing).
<bold>Approximated:</bold> grain growth and hydrogen cracking stay as rules, not simulation.
<bold>Progress (19 Dec, night):</bold> job 1, the bead cooling behind the arc through the lens, parked at 3 after four tries (883b9a2). Built: molten slag as a thin film (lubrication flow, rho h^3 / 3 mu, Arrhenius viscosity), wetting the hot bead, flattened by its surface tension, its top 150 to 200 K cooler than the metal under it and drawn glowing at that; the camera observer's own colours (its blue dye's deep-red leak). The judges wanted a thin dull red thread beside a small white puddle; the gap left is mostly the pool's look (M5) and the lens and exposure (M2 and M3). Next: defects from engine state, then the finished root with the hood up.
## 2.4 Build order and grading
Build from the electricity outward, because every later module reads M1’s numbers. Each step has to pass its number checks first, then the picture grade.
<bold>M1 Electrical and arc state.</bold> Number checks only; nothing new on screen yet.
<bold>M2 + M3 Arc light, lens and eye.</bold> The current step. Target: thin crescent, white core, puddle readable at shade 10, joint gone at shade 13.
<bold>M4 Metal transfer.</bold> Flicker and shorts feeding back into M1.
<bold>M5 Puddle upgrades.</bold> Reflection, the four pushes, slag film, smooth edge.
<bold>M6 Sound.</bold> From M1 and M4’s spikes.
<bold>M7 Smoke.</bold> Lit by the arc only.
<bold>M8 Slag, cooling and defects.</bold>
<bold>Full root around the pipe.</bold> 12 to 6 o’clock both sides, with amps, angle and speed changing as a real welder would.
<bold>How each step is graded (your rule).</bold> Side by side: before, after, and a real through-the-lens 6010 clip at the same shade and a similar angle. Score 0 to 10, 8 passes and gets committed, under 8 keeps working. After 4 tries under 8 it parks and comes to you. Your grade beats the agent’s both ways.
<bold>Two grading cautions.</bold>
<bold>Cameras lie a little.</bold> A phone filming through a lens sees about 1,000 to 1 of brightness range, the eye about 1,000,000 to 1 (<link href='https://blog.xiris.com/blog/bid/266017/weld-cameras-better-than-the-human-eye'>Xiris</link>). Real clips show the arc more blown out than your eye does. Grade the shape and behaviour against video, and the brightness against your own memory of the hood.
<bold>Behaviour counts as much as the still frame.</bold> Change one input (stretch the arc, speed up, tilt the rod) and the game should move the same way, by about the same amount, as a real arc does.
## 2.5 Where one-for-one is impossible in a browser
Real thing | Why the browser can’t | Close enough looks like
Plasma physics of the arc | Needs supercomputer-scale magnetohydrodynamics | A column with real temperature, size and brightness from current and arc length
100 million cd/m² | Screens top out near 300 to 1,000 cd/m² | Same ratios through the lens, clipped to white, with the eye adapting; reads as “too bright to look at”
Full 3D liquid metal flow | Too heavy for real time on a laptop | The current shallow-water pool with the four pushes and real reflection
Every drop and gas burst | Millisecond events, sub-pixel size | A drop model at 1,000 steps a second driving flicker, shorts and sound
Full spectrum | Screens show red, green, blue only | Spectrum folded to RGB, keeping the sodium and hydrogen tints
Grain growth, hydrogen cracking | Microscopic and slow | Rules driven by the engine’s temperatures and times
The laptop limits stay: one heavy job at a time, cool-down pauses when hot. The heavy maths (puddle and drops) can move to the graphics card with WebGPU later if it runs slow.
<bold>What good enough means.</bold> You put on the game at shade 10 next to a real clip and can’t tell at a glance which is which for the arc and puddle, and the arc reacts to your hands the way a real 6010 does.
## Sources
<link href='https://plymovent.rapidwelding.com/files/FLEETWELD-5P.pdf'>Lincoln Electric: Fleetweld 5P+ (E6010) data</link>
<link href='https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf'>Lincoln Electric: Welding Pressure Pipelines guide</link>
<link href='https://prodcd.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Welding-How-Tos/Prevent-Arc-Blow'>Lincoln Electric: Prevent arc blow</link>
<link href='https://www.twi-global.com/technical-knowledge/job-knowledge/power-source-characteristics-121'>TWI: Power source characteristics</link>
<link href='https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142'>TWI: Rutile vs cellulosic electrodes</link>
<link href='https://www.millerwelds.com/resources/article-library/selecting-a-constant-current-cc-dc-welder-for-training-purposes'>Miller: Selecting a CC welder</link>
<link href='https://www.cwbgroup.org/node/40884'>CWB Group: E6010 vs E6011</link>
<link href='https://en.wikipedia.org/wiki/Cellulose_electrode'>Wikipedia: Cellulose electrode</link>
<link href='https://en.wikipedia.org/wiki/Welding_helmet'>Wikipedia: Welding helmet (shade and optical density table)</link>
<link href='https://www.aws.org/magazines-and-media/welding-digest/wd-nov-2025--complete-welding-lens-shade-chart--safety-guide-for-eye-protection/'>AWS: Welding lens shade chart</link>
<link href='https://www.safety.duke.edu/sites/default/files/WeldFilterLens.pdf'>Duke University: Weld filter lens guide</link>
<link href='https://blog.xiris.com/blog/bid/266017/weld-cameras-better-than-the-human-eye'>Xiris: Weld cameras vs the human eye</link>
<link href='https://www.slideshare.net/slideshow/physics-of-welding-arc/248338101'>Physics of the welding arc (slides)</link>
<link href='https://scienceinsights.org/why-is-welding-so-bright-plasma-uv-and-more/'>Science Insights: Why welding is so bright</link>
<link href='https://pdf.arxiv.org/pdf/1603.07124'>Kidess et al., TU Delft: Marangoni-driven flow in melt pools</link>
<link href='https://pmc.ncbi.nlm.nih.gov/articles/PMC3290464'>Cayo and Alfaro: Arc sound from voltage and current</link>
The through-the-lens brightness figures in sections 1.6 and 1.9 are my own Planck calculations with an assumed liquid-steel emissivity of 0.35. The 100 million cd/m² arc figure is the build session’s, from Okuno’s work, and I did not reopen that paper. Lancaster’s The Physics of Welding is the standard deeper reference for the arc; I did not have it open for this write-up.