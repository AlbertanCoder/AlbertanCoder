# Hands-on reference: making the helper's work physical (2026-12-09)
Adds to NOTES.md and welding_ref.md. "Seen" = YouTube frames in research/yt/sb_<id>_*.jpg.

## 1. How the best sims do it
- **PowerWash:** hold to spray and sweep. A % and the part name sit top left. Near the end a part finishes itself with a chime. "Show dirt" flashes what's left orange. The nozzle (0/15/25/40°) trades reach for coverage. The wand stays bottom right.
- **Car Mechanic Sim:** hover and the part outlines; hold to unscrew to a ratchet click. On mobile there's no walking: orbit the car, tap a part, green dots mark the bolts, and a parts tray sits along the bottom (seen, G-CiYGsAwU4).
- **House Flipper 2:** the tool is in a first-person hand. Areas still to do are outlined blue/yellow and shrink as you work (seen, KhY7ODx2Ijw). The tool wheel flags the right tool.
- **Train Sim World:** first-person cab; hover a lever and drag it. One corner dial is the whole HUD (seen, fj-93hUiSFg).
- **Job / Vacation Simulator:** the held object replaces the hand ("tomato presence"). Heat makes everything sizzle, steam and burn the same way. People stand at arm's length, and you start talking with a wave.
- **Hardspace: Shipbreaker:** the heat gauge is on the tool, and a tone warns before it overheats. A scan view recolours where to cut and what's dangerous (seen, y1WKHT6SEMU). Limited tethers per job. Mistakes are physical: fire, decompression.
- **VRTEX / AugmentedArc / Soldamatic:** green/red rings at the arc for speed, aim, arc length and angle. Each setting is scored 0-100, with playback afterwards (seen, xCbmFFPSF7o). Setting up the machine on its panel is part of the skill (seen, LvOAcn5g-bU). Lincoln says students shown more than 2 cues at once did worse.
- **Farming / Construction / truck sims:** the camera changes when you get in a vehicle. Third person or cab view is picked per vehicle. Hitching and strapping use a context key when you're close.
- **Gas Station / Thief / blacksmith sims:** each chore is a short mini-game, never a menu. Blacksmith games use a heat window and a rhythm (Frog Smith), or strike power and angle fitted to a line (Blades of Fire).

## 2. Phone sideways, touch only
- **PowerWash mobile:** two thumb sticks, a gyro button on screen, and a "scratch mode" fingertip wash. A user complaint: "can't look around without spraying". Keep looking and using the tool on separate inputs.
- **Construction Sim 4 mobile:** big left stick, a few round buttons on the right, chase camera (seen, 1Pc9G8BYI8U).
- **Truckers of Europe 3:** choose tilt, buttons or an on-screen wheel; pedals bottom right. One button cycles the camera views. Chase camera for hitching, cab view for driving (seen, Oie-0hOu8rw).
- **CoD Mobile "simple mode":** acts for you when you're in range.
- **Rules:** 44 pt buttons minimum; keep off the bottom edge and the notch.
- **Haptics:** the iPhone "switch checkbox" trick ran from iOS 17.4 to 26.4 and was closed in 26.5. Plan on no vibration.

## 3. Helper jobs as gestures
Pattern for every job: **the right thumb is the tool on the steel.** Press, drag a path, stay inside one band (where you are and how fast you move), and the result shows on the metal.
- **Buff bevels:** drag round the clock on the 30° face. Dwell and you round the land (gap trouble for Griff). Missed scale shows as porosity. Feedback: satin steel, short sparks, pitch drop.
- **Check the land:** drag a file or slide the gauge. "Penny to a nickel" shows against the edge. Too thin means Griff burns through.
- **Wire wheel the ends:** fast scrub, 25 mm inside the bore too.
- **Swab:** long push strokes of the pole swab into the bore. Snow puffs out the far end. Ice left inside means the root blows out.
- **Set skids:** carry a timber, then drag and twist it onto a ghost outline. An uneven stack makes the pipe roll or sit hi-lo.
- **Signal the sideboom:** draw the real signals. Circles with the finger up = hoist, finger down = lower, point and hold = swing, flat back-and-forth = stop, two-hand swipe = emergency stop, the other thumb held = move slowly (OSHA). Shayne reacts late and the load swings, so you stop early. A bumped bevel means re-buffing. Standing under the load = run-off.
- **Line-up clamp:** tap a hammer in rhythm to drive the wedges and crank the clamp with a circle drag. Slide a 1/16 stub into the gap: snug is good.
- **Preheat:** hold and sweep the torch 75-100 mm back. You paint the heat on: the wet ring dries and the frost melts. Hot spots go blue, and 6 o'clock stays cold. Temp stick: swipe it; chalky = not yet, wet = there.
- **Hand a rod:** on "Rod!", drag from the hip can to Griff's glove, butt first, in the window. Catch the falling stub into the can. Late means he waits; a stub left in the snow gets you docked.
- **Amps:** circle-drag the remote in 5 A clicks. Cold sputters, hot fries louder with more flame. The wrong way burns through or leaves a cold lap.
- **Grind stops and tie-ins:** drag along the stop and ease off to feather it. Wagon tracks (built, H2): add the pitch drop and the wheel glazing.
- **Ground clamp and leads:** brush a bare spot, then drag the clamp on; a dirty spot makes the arc wander. Haul the lead; it snags on skids, so flick to free it.
- **Tarps and shack:** drag a rope round a skid and give two sharp pulls. A loose tarp snaps and bends the arc flame. Tight, it goes quiet.
- **Shovel:** drag down and flick up to clear snow under 6 o'clock. Costs stamina.
- **Leapfrog:** grab the six items, coil the lead with circle drags, hold to drive 12 m, stop on the paint mark.
- **Block heater, coffee:** drag the plug in or the truck won't start. Coffee steadies cold hands.

## 4. First/third person switching
- Third person to walk, signal (you see your arms and the load) and haul leads. First person for hand work. It switches by itself when a hand job starts (like Halo, or getting into a vehicle in Farming Sim) and goes back to your choice after. A toggle button is always there.
- Blend through the head in 0.3-0.5 s, and hide the head mesh in first person. Gloved forearms and the tool are always in view, and the tool replaces the hand.
- Body: look down and you see your boots (Mirror's Edge kept the body on to put "the person" back), your breath fogs, and the hood flips.
- Third person: over the right shoulder, pulled in near the pipe. Nothing gets between the camera and you; anything in the way fades. It never turns itself while your thumb is looking, and only recentres when idle.

## Sources
Kotaku and Eurogamer (PowerWash); FuturLab Apple Arcade FAQ; owlchemylabs.com/tomatopresence; Meta "Owlchemy: Job to Vacation"; Lincoln "To Cue or Not to Cue"; Miller AugmentedArc sheet; Xbox Wire (Shipbreaker); Siliconera (blacksmith games); appgamer (Truckers of Europe 3); Activision CoD Mobile blog; OSHA 1926 Subpart CC App. A; ios-haptics README; GameSpot (Mirror's Edge). YouTube frames: cGxLYR5KvCA, G-CiYGsAwU4, 1Pc9G8BYI8U, Oie-0hOu8rw, KhY7ODx2Ijw, fj-93hUiSFg, y1WKHT6SEMU, xCbmFFPSF7o, LvOAcn5g-bU. (Transcripts now save empty, so no timestamps.)

## Top 12 things to build for a 9/10 hands-on helper sim
1. **The thumb is the tool:** one gesture (press on the steel, drag, stay in the band, the result shows on the metal) for buffing, wire wheel, torch, temp stick, swab and grinding.
2. **Automatic first/third switch:** a 0.4 s glide into first person for hand jobs and back out. Gloves and the tool always in view, plus a toggle.
3. **Real crane signals drawn on screen:** late response and load swing; stop early or re-buff a bumped bevel.
4. **Rod handoff:** drag from the hip can to Griff's glove, butt first, on his call; catch the stub.
5. **Amps by ear:** 5 A dial clicks; the arc sound and flame follow the setting.
6. **Preheat as painting heat:** the wet ring dries, the frost melts, hot spots go blue; temp stick chalky or wet.
7. **Sound for every tool under load:** pitch drop, roar, fry, tarp snap. No iPhone vibration, so sound is the touch.
8. **Phone layout:** floating left stick, right half looks, one big context button that becomes the tool trigger. Looking separate from using, nothing on the bottom edge.
9. **One live cue at the tool tip:** green/red ring, at most 2, fading as you rank up.
10. **Physical leapfrog:** pull the ground, coil the lead, carry skids, drive 12 m. Each chore under 30 s and finishes itself at about 90%.
11. **Cold body:** numb hands wobble your drags; coffee and the heater fix it; breath fog, boots in view.
12. **Weather fights:** tie the tarps and shovel under 6 o'clock; the wind shows in the flame and the arc until you fix it.
