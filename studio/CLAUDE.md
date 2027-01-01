# What If…? video studio — handover for Claude Code

You are continuing a running project. Read this whole file before doing anything.
The owner usually just says things like **"next video"**, **"next 10"**, **"create another 20"**. That means: write,
render, check and schedule that many new videos, start to finish, without asking questions. Work on your own,
check your own results, fix problems, then tell them in a few lines what's done.

---

## 1. What the series is (the point)

- **"What If…?"** — short, funny, *genuinely educational* science explainers in vertical video
  (TikTok + YouTube Shorts, account `@what.if21539`, YouTube channel UCqLRP-Rfg4diyHUzrsUf43w).
- Goal: grow the account. Every video should teach 3–5 real, correct facts in about 45–60 seconds and be fun
  enough that people watch to the end and want the next one.
- Star: **the pink blob** (round, pink, googly eyes, little antenna). It's the mascot and appears in every video.
  Side gag: **a yellow rubber duck** appears in the last scene of every video (easter egg).
- Narrator: a friendly **Geordie (Newcastle / North East England)** voice. Not posh. Local jokes are a big part of it.
- Each video ends by teasing the next one: **"Next time: what if …? Stay curious, pet."** (see §4).

## 2. What every video must be (the owner's standing rules)

- **9:16 vertical, 1080×1920, 30 fps, MP4**, roughly 45–60 s, exported small (~15–40 MB) — `tools/render.sh` does this.
- **3D, not 2D.** Built with our own C ray tracer (realistic lighting, shadows, depth of field). Keep it looking high quality.
- **Exhilarating and fun**: explained in a fun way, with funny easter eggs — the blob falling over, getting squashed,
  shivering, sweating, a duck cameo, a hedge sneaking up, etc. At least one physical gag per video.
- **Narration**: Kokoro voice **`bm_daniel`** (free, local). NEVER use `am_puck` (owner hated it). Owner rejected ElevenLabs.
- **Geordie flavour**: "Howay!" opener, "pet", "mint", "proper", "canny", "nowt", "wor", "bairn" etc. Local references
  (Newcastle, the Tyne, Whitley Bay, Northumberland, the Toon, Sunderland rivalry, cheesy chips, Greggs-style jokes
  without naming brands as sponsors). Light swearing is allowed where it's funny ("good luck finding the fucking
  fridge") — keep it rare (0–1 per video).
- **Animated captions** (word-by-word, bottom) + **big title text** per scene (top) + **background music** ducked under the voice + small SFX.
- Facts must be **correct**. If unsure, check (web search) or leave it out. Round numbers honestly ("about", "~").
- No real people's likeness, no copyrighted characters, no brand logos.
- Professional finish: smooth camera drift, crossfades, nothing cut off at the frame edges, captions readable.
- Never pretend something was rendered/tested/posted when it wasn't. Don't sign up for paid services without asking.

### How words are said (pronunciation) — IMPORTANT
Kokoro mispronounces some Geordie words, so `engine/voice_tpl.py` has a `SAYMAP` that rewrites words before speaking:
- **"Howay" must be said "How-A"** (like the letter A), NOT "haway". → `'Howay': 'How-A'`
- `'geet' → 'gheet'`, `'Enceladus' → 'En-sell-a-dus'`
- Add any new fixes to `SAYMAP` (the *spoken* text changes; captions still show the real word).
- Write numbers as words when the voice could misread them ("four hundred and thirty degrees", "about forty minutes").
- Keep sentences short — one idea per line; each scene = 2 short lines.

## 3. Folder layout

```
CLAUDE.md            this file
tools/               one-command scripts (setup, voice, mix, stills, render, sheet, new_video)
engine/              renderer + shared code
  wi2.c -> wirt2     C ray tracer (compiled by tools/build_renderer.sh). wi.c/wirt = old engine for v1–v15
  base2.py           scene engine: objects E()/BX(), blob(), duck(), camera, captions, DOF, rendering
  common_head.py     standard header every scenes.py exec()s (lighting presets, stand(), title(), end_cards(), street_set(), tray_of_chips())
  shared.py          animal & object props (trex, sauropod, ant, frog, snail, satellite, room, sofa, tv, pint_glass, dog, cat, dolphin, bee, flower, elephant, cow, deer)
  props.py           house_t, street, car, wings, goggles, scarf, tree_r, river, town, gull, airliner, pedal_plane, island
  kit6.py            mars_ground, thermo, rover, clock, sunball, snowfall, earth (+ light presets SPL/MARS/COLD/NIGHT)
  sea_inc.py         fish, school, seabed, reef, seagrass, shark (underwater)
  voice_tpl.py       Kokoro TTS (SAYMAP lives here)
  mix_tpl.py, make_music.py, audio_level.py   music bed + ducking + SFX + loudness
  models/            kokoro.onnx + voices.bin (downloaded by setup)
videos/vNN/          one folder per video: title.txt, script.json, scenes.py, sfx.py, props.py, meta.json
                     + the FINISHED video "<Title>.mp4" (all 75 are included, from the 'What If videos part 1-4' zips)
                     (+ generated while working: a*.wav, aud.wav, v0..v6.mp4)
VIDEOS.md            table of every video: title, post number, scheduled times, posted/scheduled status
posting/             queue.json (every post + time + status), add.py, ready.py, metricool.py, mark.py
```

## 4. The "next video" chain

- Videos are numbered. **Last made: v134 "What If You Lived on Enceladus". Next new video = v135.**
- v134 already teases v135 — **"What If You Swallowed a Spider"** (also in `posting/next_topic.txt`; `engine/batch8.py` has a
  teaser-only V[135] entry for the end card — define the real v135 in the next batch file, which overrides it).
- Every script's last line teases the NEXT video's title: `"Next time: what if <next topic>? Stay curious, pet."`
  and the last scene's `end_cards(cr, t, st[1], "WHAT IF …", "…?")` shows the same title on screen.
  So when making a batch, decide all the titles first, then chain them: v76 teases v77, v77 teases v78, …
- The **last video of a batch** ends with "And that's another twenty/ten. Stay curious, pet." instead (see videos/v75).
- **Don't repeat a topic.** All 75 done so far:
  Humans Hibernate; Fell Through the Earth; Earth Had Rings; All the Ice Melted; Gravity Off 5 Seconds; Breathe Underwater;
  Dinosaurs Never Died Out; Humans Could Fly; Lived on the Moon; Shrank to Ant Size; Stop Time; Earth Had No Moon;
  Never Stopped Raining; Oceans Dried Up; Teleport; Invisible; Internet Went Down; Talk to Animals; Earth Twice as Big;
  Lived on Venus; Lift to Space; Fell Into Jupiter; Bees Disappeared; Never Slept; Aliens Visited; Earth Was Flat;
  Speed of Light; Asteroid Hit Earth; Every Volcano Erupted; Oxygen Doubled; 100 Metres Tall; Humans Had Tails;
  Mosquitoes Extinct; Live Forever; Last Person on Earth; Sun Went Out; Lived in Space; Sharks Disappeared; Read Minds;
  Gravity Doubled; Humans Ran on Sunlight; Had a Clone; Two Suns; Another Ice Age; Cats Ruled the World; Lived Underground;
  Lived on Titan; Ocean Was Fresh Water; Bottom of the Ocean; No Atmosphere; Time Travel; Everyone Jumped at Once;
  Ran as Fast as a Car; Always Daytime; No Trees; Lived on Mars; Earth Stopped Spinning; Fell Into a Black Hole;
  Spiders the Size of Dogs; Lived on Mercury; No Electricity; See in the Dark; Massive Solar Flare; North Pole;
  Moon Was Closer; Plants Could Walk; Snowed Every Day; Superhuman Strength; Lived on a Comet; Two Moons;
  Whales Could Fly; Clouds Were Solid; Hear Everything; Earth Was a Cube; Lived on Pluto.
  v76–v125: Neptune; Bananas Extinct; Earth Hollow; Octopus; No Friction; Space Without a Suit; Tea Disappeared;
  Inside a Volcano; Smell Like a Dog; Mammoths Came Back; Fell Into Saturn; Ice Sank; Sahara; Run on Water; Sun Blue;
  Chocolate Disappeared; Climbed Everest; Tardigrade; Europa; No Lightning; Four Arms; Wolves Back to Britain;
  Jumped From Edge of Space; Gold Common as Rock; Lost Magnetic Field; Echolocate; Io; Sand Disappeared; Penguin;
  Sea Was Honey; Neutron Star; No Plastic; Chameleon Tongue; No Clouds; Ceres; T. rex Met a Chicken; Continents Joined;
  Shouted in Space; Cheese Disappeared; Regrow Body Parts; Earth Closer to Sun; Skyscraper Trees; Core Went Cold;
  See Ultraviolet; Rogue Planet; Amazon; Earth Tiny; No Tilt; Sun Twice as Big; Shrank to an Atom.
  v126–v134 (engine/batch8.py): Lived on Uranus; Sloths Ruled the World; Coffee Disappeared; Mountains Twice as Tall;
  No Bones; Fell Into the Sun; Seagulls Were Huge; Lived Inside a Glacier; Lived on Enceladus.
- Unused ideas to pick from: You Swallowed a Spider (myth — next, already teased); Humans Had Gills
  (careful: Breathe Underwater done); Gravity Was Sideways; Insects Vanished (careful: bees/mosquitoes done).

## 5. Making a video (step by step)

**New style since v76 (use this):** each video folder has `body.py` (just `scene()` + `overlay()`), and `scenes.py` is
`engine/hdr7.txt` + `body.py` + `engine/tail7.txt` glued together. `engine/kit7.py` has ~70 ready props (banana, octopus,
mammoth, penguin, tardigrade, chameleon, volcano, low-poly mountain, gas giant `gas()`, `sun7()`, `atom()`, `core_cut()`,
`field_lines()`, `redwood()`, …) plus helpers: `hero()` (blob facing camera), `floater()` (floating astronaut blob),
`duck7()`, `tt()`/`two()` (auto-fitting titles) and `head7()` which draws the scene-0 title and the scene-6 end cards
automatically from `engine/batch7.py` (titles, scripts, hooks, hashtags of v76–v125). For a new batch, make a
`batch8.py` the same way and point kit7 at it. Renderer has a new material 19 (tinted gas-giant bands).
Older v1–v75 use the style below.

Use **videos/v75** (or any of v56–v75) as the template — copy its files and adapt.

1. `bash tools/new_video.sh 76 "What If You Lived on Neptune"` → creates `videos/v76/` with `title.txt`, `props.py`.
2. Write `videos/v76/script.json`: **7 scenes, 2 lines each** (list of 7 lists of 2 strings):
   - scene 0 = "Howay! What if …?" + funny hook
   - scenes 1–4 = one real fact each, with a joke line
   - scene 5 = "Mad fact: …" (the most surprising true fact)
   - scene 6 = one-line wrap-up + "Next time: what if …? Stay curious, pet."
3. `bash tools/voice.sh v76` → a0–a6.wav + meta.json (timings used by captions/animation).
4. Write `videos/v76/scenes.py` (copy v75's). Structure: `scene(i, t)` builds the 3D objects for scene i at time t and
   returns camera/lighting; `overlay(i, t, cr)` draws the big titles with `ttext()`, `title()` (scene 0),
   `end_cards()` (scene 6) and always `words_caption(cr, t, i)`.
   Scene 0 must use `title(cr, t, st, "WHAT IF …", "…?")`; scene 6 must include the duck and `end_cards(...)` with the NEXT title.
5. **Check stills before rendering**: `bash tools/stills.sh v76` → `videos/v76/sheet.jpg`. LOOK at it. Fix framing.
6. Write `videos/v76/sfx.py` (small sound effects: `put(time, tone(f0, f1, dur, amp, decay))`, `quack(t)`, `ding(t)`;
   times via `starts[i]` = scene start, `L(i, k)` = start of line k in scene i). Copy from v75 and adapt.
7. `bash tools/mix.sh v76 96 calm-pad` (bpm 90–112; moods: playful-keys, bright-pluck, calm-pad, pulse-drive).
8. `bash tools/render.sh v76` (or several: `bash tools/render_all.sh v76 v77 v78`). Takes ~10–40 min per video depending on CPU.
   Long batches: run in the background with `nohup bash tools/render_all.sh v76 v77 ... > render.log 2>&1 &`.
9. `bash tools/sheet.sh v76` → `/tmp/cs_v76.jpg` (7 frames of the FINISHED video). Look at it; re-render a bad scene
   by deleting `videos/v76/vN.mp4` and running render.sh again (it skips finished scenes).
10. Schedule it (§6).

### Hard-won lessons (avoid these mistakes)
- **Framing**: the blob sitting too close to the camera ends up low and hidden behind the captions. Keep it ~2–3 units
  in front of the camera (`stand(x, z)` with z ≈ 2–3, camera z ≈ -2.6 to -3.4), x between -0.5 and 0.5. Aim the camera
  target lower (smaller y) to lift subjects up the screen.
- Light faces from the front: in space use `SPL` (light from -300,150,-250). Backlight = dark faces.
- A camera inside a closed box room is dark and grainy — build rooms as open slabs (floor + back wall, no ceiling).
- Max ~600 objects per frame (crowds: ≤18 blobs; ~300 tiny spheres fine).
- Missing font glyphs (don't use): → ✓ ✗ ≫ ₂. These work: × ≈ £ ° ~.
- `sauropod()` returns (objects, head); `car()` y must be 0; `helmet()` returns ONE object → `o.append(helmet(...))`.
- mat numbers: 1 earth, 3 glass, 4 rock/matte, 7 black, 8 ground (aux 1 snow, 2 farmland), 12 brick, 13 glossy,
  15 cloud, 16 sea, 17 lunar, 18 Jupiter. `emit=` makes things glow. Sky modes: 0 space, 1.2/1.4 haze, 3 day,
  3.1 overcast, 3.2 high altitude, 3.3 sunset, 4 night, 5/7 underwater.
- Large titles longer than ~18 characters overflow — split over two lines or shorten.
- Things far away in haze (sky 1.x) fade out; bring them closer.

## 6. Auto-posting (TikTok + YouTube Shorts via Metricool)

How it works: finished MP4s are pushed to the **public GitHub repo `sonnycoglan0-ui/what-if-videos`** (folder `videos/`),
then Metricool is told to publish from the raw GitHub URL at a scheduled time. Metricool copies the file and posts
automatically to both TikTok (`what.if21539`) and YouTube. Metricool brand **blogId 9332795**, timezone Europe/London.

**Schedule: 3 videos a day** (chosen from Metricool's best-time data + US East evening + UK peaks):
- TikTok: **10:00, 18:00, 23:00** UK time
- YouTube Shorts: **12:00, 16:00, 22:00** (paired with the TikTok slots 10↔12, 18↔16, 23↔22)
- `posting/add.py` picks the next free slot automatically.
- **Currently scheduled up to post #119 = 5 Feb 2027 10:00.** Next post #120 → 5 Feb 18:00.
- Status of every video is in VIDEOS.md / posting/queue.json ("posted" = live, "scheduled" = waiting in Metricool,
  "queued" = not yet sent to Metricool). Post #1 (v22 Jupiter) went live 27 Dec 2026; #2–#119 are scheduled 28 Dec – 5 Feb.
  v1–v15 were made before auto-posting existed and were never scheduled by us (the owner may have posted some by hand).
- To check what's really live, list Metricool's scheduled/published posts (Metricool tool "get scheduled posts" / brand
  posts) and update queue.json statuses.

Captions: `"<Title>? <short funny hook + 1 emoji>\n\n#tag1 #tag2 #tag3 #learnontiktok #whatif"` (5 hashtags, topic-specific first).
YouTube title: `"<Title>? #shorts"`. AI-generated content labels are switched ON (TikTok isAigc, YouTube isAiGeneratedContent).

Steps after a video is rendered and checked:
1. `python3 posting/add.py v76 "Hook line 🌊" "#neptune #space #planets #learnontiktok #whatif"` (adds to queue.json)
2. `python3 posting/ready.py ../what-if-videos` → copies new MP4s into the video-repo clone, commits, pushes,
   and writes `posting/pending.json` (the exact arguments for each scheduling call — 2 per video).
3. For each entry in pending.json call the Metricool tool **create scheduled post** with `args`
   (shortcut used for v76–v125: `../what-if-videos/posting/sched7.py` builds the same payloads; it can be run inside the Composio
   workbench straight from the repo's raw URL with `posting/pending7.json`)
   (blogId, date, info). Via Composio the tool is `METRICOOL_MCP_CREATE_SCHEDULED_POST` (toolkit `metricool_mcp`).
4. `python3 posting/mark.py 61` once both TikTok + YouTube calls succeeded.

Notes: the raw URL must be live (push first). TikTok's direct API can't be used (app unaudited → private posts only),
so always go through Metricool. In summer (BST) change `+00:00` to `+01:00` in posting/metricool.py.

## 7. First-time setup on a new computer (do this for the owner)

1. Needs Linux, macOS, or **Windows with WSL (Ubuntu)** — run Claude Code inside WSL on Windows.
2. `bash tools/setup.sh` (installs ffmpeg/gcc/python libs into `.venv`, downloads the free Kokoro voice model, compiles the renderer).
3. Test: `bash tools/stills.sh v75` and look at `videos/v75/sheet.jpg`.
4. Clone the video repo next to this folder: `git clone https://github.com/sonnycoglan0-ui/what-if-videos ../what-if-videos`
   (it's large, ~1.5 GB; for speed use `git clone --filter=blob:none ...`). Pushing needs the owner's GitHub login
   (`gh auth login` or a git credential).
5. Connect Metricool so you can schedule: either add Composio as an MCP server in Claude Code
   (`claude mcp add --transport http composio <the owner's Composio MCP URL>` — the owner gets the URL from their Composio dashboard)
   with the Metricool toolkit connected, or add Metricool's own MCP server. Check with `/mcp`.
6. Music uses `engine/make_music.py` (local, free). Voices are local and free. Nothing here costs money.
