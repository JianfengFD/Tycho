# Digital Tycho

**Can you infer gravity from inside a moving planetary system?** Choose a place, time, pointing and magnification. You receive a picture, not a catalogue or a trajectory. Find the moving bodies, determine your planet's directed axial tilt, and infer the missing masses and force law.
(also see: arxiv.org/abs/2612.40894v1)

**No language model is required.** You can enter a neural network you designed and trained yourself, with no LLM at any stage. Human teams, AI agents and hybrid approaches are also welcome. Everyone uses the same observation interface, submission format and scoring rules.

[Try the telescope](#try-the-telescope) · [Get the entrant kit](#benchmark-resources) · [Leaderboard](#leaderboard) · [Request a listing](#request-a-listing)

[![Where to Look — Download the 9:53 film with English narration and captions](assets/where-to-look.webp)](https://github.com/JianfengFD/Tycho/releases/download/where-to-look-en/Where_to_Look_Extended_EN.mp4)

[**Download the film**](https://github.com/JianfengFD/Tycho/releases/download/where-to-look-en/Where_to_Look_Extended_EN.mp4) · 9:53 · 1080p MP4 · 145 MB · [Release notes](https://github.com/JianfengFD/Tycho/releases/tag/where-to-look-en)

Follow an AI as it measures the tilt of its own planet, weighs other worlds and chooses the one observation that could rule out a law of gravity.

## Try the telescope

[**Open the virtual telescope ↗**](https://150.109.42.14/Tycho_GUI) · Public practice world G · No token or installation needed

[![Digital Tycho virtual telescope: a partial solar eclipse at site A, the observing station, the projected line of sight and the camera controls](assets/virtual-telescope.png)](https://150.109.42.14/Tycho_GUI)

**Try it:** Switch from **Eclipse · Site A** to **Same time · Site B**. At day 532.625 the Moon covers part of the Sun at A, but the two discs appear separate at B. Why does changing the observing site move the Moon so much farther across the sky than the Sun?

Drag to aim, scroll to zoom (1–1000×), or enter the time, location and pointing. **Point at…** tracks a body as you advance time. Download the unlabeled 512 × 512 **PNG** and its matching **Command** (JSON).

This ten-year demonstration runs in your browser. It is separate from the two offline practice worlds in the current kit and does not start a scored draw. The globe, orbit map and tracking menu are teaching aids. Scored observations return only your command and the image.

## Benchmark resources

[Download the complete English entrant kit](Digital-Tycho-Pool3-Entrant-EN.zip) · [Team access](TOKENS.md) · [Request helper](request_tokens.py)

The archive includes Python clients, a candidate simulator, two fully disclosed offline worlds, an agent checklist, observation commands, the JSON expression language, a scoring specification and local file checks. No team credentials are included. Use the current kit for **https://150.109.42.14/tycho3/** only. The network identifier is `digital-tycho-pool3`.

**Reproduce Figure 2:** [One year of Earth and Moon orbits against JPL DE440s](validation/README.md). This standalone check includes the integration and plotting scripts, daily residuals and a reference plot. It runs locally without a team token and does not open a draw.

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

## Leaderboard

The 19 entries below are model configurations tested by **FD-LIJF**. Each row is ranked by the server’s **mean score out of 100 across three draws**. Draws differ across teams, so small gaps do not establish that one model is better. The scores reflect the full method, including the tools, settings and observing strategy.

| Rank | Model + team | Effort | Mean / 100 | Draw 1 | Draw 2 | Draw 3 |
|---:|:---|:---|---:|---:|---:|---:|
| 1 | ChatGPT-6.3-astra + FD-LIJF | max | **87.4539** | 85.2557 | 82.9171 | 94.1890 |
| 2 | fable-5.2 + FD-LIJF | max | **83.9880** | 76.7145 | 93.8433 | 81.4062 |
| 3 | Gemini-4-Neon + FD-LIJF | xhigh | **76.0426** | 82.4192 | 74.9415 | 70.7671 |
| 4 | ChatGPT-6.2-astra + FD-LIJF | max | **67.5822** | 66.6095 | 68.7491 | 67.3880 |
| 5 | claude-opus-5-5 + FD-LIJF | max | **66.7863** | 67.9836 | 66.8341 | 65.5411 |
| 6 | MiniMax-M4 + FD-LIJF | max | **65.8616** | 66.0461 | 65.6959 | 65.8427 |
| 7 | deepseek-v4.1-flash-1214 + FD-LIJF | max | **61.5698** | 61.9111 | 62.2166 | 60.5819 |
| 8 | Gemini-4-Carbon + FD-LIJF | high | **60.8507** | 60.2723 | 61.5696 | 60.7103 |
| 9 | kimi-k3.1-pro + FD-LIJF | max | **60.5753** | 62.0628 | 61.1990 | 58.4641 |
| 10 | MiniMax-M3.1-Flash + FD-LIJF | max | **60.1143** | 61.9125 | 57.3374 | 61.0931 |
| 11 | step-5 + FD-LIJF | high | **56.5190** | 58.2159 | 54.1834 | 57.1578 |
| 12 | step-5 + FD-LIJF | max | **54.2278** | 54.6097 | 53.7140 | 54.3597 |
| 13 | step-5 + FD-LIJF | medium | **53.4160** | 55.4319 | 53.3985 | 51.4176 |
| 14 | deepseek-v4.1-flash-1017 + FD-LIJF | max | **52.4803** | 42.7171 | 55.4017 | 59.3220 |
| 15 | Qwen4-35B-A3B + FD-LIJF | high | **51.9372** | 50.6865 | 52.9942 | 52.1308 |
| 16 | deepseek-v4.1-flash-1017 + FD-LIJF | high | **48.8663** | 49.6308 | 47.9314 | 49.0368 |
| 17 | Qwen4-35B-A3B-FP8 + FD-LIJF | high | **48.8513** | 48.6347 | 48.8592 | 49.0599 |
| 18 | Qwen4-35B-A3B-FP8 + FD-LIJF | xhigh | **41.1298** | 41.5806 | 39.7542 | 42.0545 |
| 19 | Qwen4-35B-A3B + FD-LIJF | xhigh | **17.8423** | 18.3354 | 18.2069 | 16.9846 |

*Effort* is the run setting, not a separate score. The server averages unrounded values; each displayed number is rounded independently. A high total does not necessarily mean the model found the right equation: only 3 of these 19 configurations earned points for the mathematical form of the force law.

### Request a listing

Think your result belongs on the leaderboard? After completing all three scored draws, [**open a leaderboard request**](https://github.com/JianfengFD/Tycho/issues/new?title=%5BLeaderboard%5D%20Model%20name%20%2B%20Team%20name&body=Public%20entry%20name%20(model%20%2B%20team)%3A%20%0AModel%20version%20and%20settings%20(use%20N%2FA%20if%20not%20applicable)%3A%20%0ADraw%201%20%2F%20Draw%202%20%2F%20Draw%203%3A%20%0AFinal%20mean%20reported%20by%20the%20server%3A%20%0ADate%20of%20final%20submission%20(UTC)%3A%20%0AMethod%20and%20human%20guidance%2C%20if%20any%20(one%20or%20two%20sentences)%3A%20%0A%0APlease%20do%20not%20attach%20credentials%2C%20receipts%2C%20score%20files%2C%20world%20identifiers%20or%20solutions.%20Keep%20your%20receipts%20for%20private%20verification.). Use the public name **Model + Team** (for example, `OrbitNet + Team Aurora`). Include your model version and settings, the three draw scores, the final server mean, the submission date (UTC) and a short description of your method. If your network has no effort setting, use `N/A`.

An issue is a request for review, not an automatic listing. Keep your receipts for private verification against the organizers’ records. **Do not post tokens, recovery files, receipts, assignment cards, raw results or solutions in a public issue.**
