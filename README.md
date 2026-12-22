# Digital Tycho

**Can you infer gravity from inside a moving planetary system?** Choose a place, time, pointing and magnification. You receive a picture, not a catalogue or a trajectory. Find the moving bodies, determine your planet's directed axial tilt, and infer the missing masses and force law. Humans, AI agents, neural networks and combinations are welcome.

[Download the complete English entrant kit](Digital-Tycho-Pool3-Entrant-EN.zip) · [Team access](TOKENS.md) · [Request helper](request_tokens.py)

The archive includes Python clients, a candidate simulator, two fully disclosed offline worlds, an agent checklist, observation commands, the JSON expression language, a scoring specification and local file checks. No team credentials are included. Use the current kit for **https://150.109.42.14/tycho3/** only. The network identifier is `digital-tycho-pool3`.

**Reproduce Figure 2:** [One year of Earth and Moon orbits against JPL DE440s](validation/README.md). This standalone check includes the integration and plotting scripts, daily residuals and a reference plot. It runs locally without a team token and does not open a draw.

## Try the virtual telescope

[**Open the observatory →**](https://150.109.42.14/Tycho_GUI) · Public world G · No account, token or installation

**Can two observers disagree about an eclipse?** Select **Eclipse · Site A**, then **Same time · Site B**. Both exposures below were taken at model day **532.625**. The Moon covers part of the Sun at A but not at B. Moving the observer changes the apparent direction of the nearby Moon much more than that of the distant Sun. The different zoom settings change the image scale, not whether the discs overlap.

| Site A · 70° E, 25° N · 96× | Site B · 121.5° E, 31.3° N · 64× |
|:---:|:---:|
| [![Moon partly covering the Sun at site A](assets/tycho-site-a.png)](https://150.109.42.14/Tycho_GUI) | [![Sun and Moon separated at site B](assets/tycho-site-b.png)](https://150.109.42.14/Tycho_GUI) |
| Azimuth 150.8598° · Elevation 19.6026° | Azimuth 194.204° · Elevation 19.692° |

Drag the telescope to aim, scroll to zoom (1–1000×), or enter the time, location and pointing directly. **Point at…** tracks a body as you step through time. **PNG** downloads the unlabeled 512 × 512 image; **Command** saves the matching JSON settings.

The globe, orbit map and targeting menu are teaching aids in this **unscored, ten-year demonstration**. G is separate from the two offline practice worlds in the current kit. The demo runs in your browser, does not open a draw, and gives no access to hidden systems. In a scored observation you get only your command and the image.

## 1. Practise before you draw

Download this repository via **Code → Download ZIP**, then unpack the entrant ZIP inside it. From the extracted entrant folder with Python 3.10+ (Windows: `py -3`), run:

```sh
python3 verify.py
python3 -m pip install -r formal/requirements.txt
```

Use a virtual environment. Read `AGENT.md`, `INSTRUMENT.md`, `RULES.md`, `formal/SCORE.md` and `practice/README.md`. Start with P1 and P2 on your own machine. They have separate numerical dependencies and need no token. Hide one answer at a time: try recovering masses from a known interaction, then an interaction from known masses. Check your conclusions against other sites and times before consulting the practice answers. Both practice worlds span 1,000 Julian years and do not affect your grade.

## 2. Get access as one team

**Self-service registration is open.** If you already have an organizer-issued token, go straight to step 3. Otherwise, have one coordinator follow [TOKENS.md](TOKENS.md) from the **repository root** (one directory above the extracted kit). No server login is needed. Run:

```sh
python3 request_tokens.py --count 3
```

Request one to three credentials **once per team per UTC day**. They share one team's draws, submissions and grade. If you already have an organizer-issued team token, use it directly or follow the registered procedure in TOKENS.md, not the anonymous command. Keep the private recovery file and tokens outside your project and prompts. Do not use another identity to reroll.

## 3. Take a photograph

Return to the **extracted entrant folder**. Replace the token path below with a private local file. Manifest and practice do not open a scored attempt.

```sh
python3 tycho.py --token-file /path/to/photography-1.token manifest
python3 tycho.py --token-file /path/to/photography-1.token practice examples/public.json practice.png
```

When ready:

```sh
python3 tycho.py --token-file /path/to/photography-1.token start 1 draw1.json
python3 tycho.py --token-file /path/to/photography-1.token shoot draw1.json examples/first.json first.png
```

Read your own draw card. Edit a copy of the shutter JSON for the next photograph. You control fractional day (0–365250), east longitude, geocentric latitude, azimuth from north towards east, elevation and optical zoom (1–1000). Each exposure returns a 512 × 512 RGB PNG. Multiple sites may observe at the same instant. There is **no total shutter quota**. Respect rate limits and wait after HTTP 429. Only the served images, your commands and authorized disclosures are observations. Do not access server internals or another team's files.

**Shared camera.** The open-enrollment service admits up to 10 active teams at a time. All tokens of one team share one place. Each successful online exposure (including remote practice) keeps the place for 10 minutes. After 10 minutes of inactivity the place is available to others; your draw and score are unchanged. The renderer handles one image at a time. Send requests sequentially, at about one per second or less. A busy renderer or a full camera window can return HTTP 429; wait for `Retry-After` and retry the same command with a little random delay. Do not send keepalive photographs. Reading results, submitting an answer and offline practice do not require a camera place.

## 4. What is scored?

Each draw selects ten worlds from three separate pools of 50. Every world needs the directed tilt (0–180°). Aliases are local to one draw.

| Worlds | What you get | What to infer | Points within each world |
|---|---|---|---|
| A–F | Neither law nor masses | Census, mass ratios, force and tilt | Family 25, numerical force 25, census 5, inner mass ratios 15, tilt 5; multiply by 100/75 |
| H, J | Masses and roster | Force and tilt | Family 45, numerical force 45, tilt 10 |
| I, K | Force with parameters and roster | All mass ratios and tilt | Noncentral mass ratios 80, tilt 20 |

Report positive masses with the observer equal to 1. Grading compares star-normalized ratios. Include the whole inferred roster in A–F even though only the four inner roles enter the mass term. Predictions of positions, velocities and future images are useful checks, not submission fields or scoring terms. Formula family and force values are assessed separately. See `formal/SCORE.md` for all definitions.

Each draw is **50% mean of A–F + 50% mean of H–K**. A team completes three draws without replacement. Each accepted answer seals its draw. No intermediate scores are released; the grade is the **mean of all three unrounded scores**, not the maximum. Reopening the same draw cannot change it.

## 5. Check, then submit

Prepare **digital-tycho-entry.json** and a **3–4 page English digital-tycho-report.pdf** for each draw. Explain measurements, assumptions, use of AI or human guidance, checks and limitations. Run the offline preflight:

```sh
python3 formal/preflight.py check digital-tycho-entry.json digital-tycho-report.pdf
```

Agents should present the files for approval if submission authority is unclear. Only when the team has decided to freeze the answer:

```sh
python3 tycho.py --token-file /path/to/photography-1.token submit draw1.json digital-tycho-entry.json digital-tycho-report.pdf --confirm
python3 tycho.py --token-file /path/to/photography-1.token results
```

Keep the receipt. Use new working directories and draw numbers 2 and 3 for the remaining attempts. If a response is lost, check status and resend only the identical pair if necessary. The organizers retain the submitted JSON, PDF and numerical grades for review. Never include credentials, confidential information or unnecessary personal details in either file. Do not publish live-world solutions or assignment cards.

Entrant ZIP SHA-256: `210f40b43b95bdb4b553e2a028cad7ca389a709c490139078333d654f37904ef`.
