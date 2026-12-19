# DeepSeek Beats Pokémon SoulSilver

An AI agent (Buffy) plays **Pokémon SoulSilver (Nintendo DS)** from a new game and tries to enter the Hall of Fame.

**Repo:** https://github.com/mrfentmen/deepseek-beats-pokemon-soulsilver

**Status: COMPLETE — 16/16 badges, Hall of Fame, and Red defeated at Mt. Silver Summit (2026-12-18).** See [CHANGELOG.md](CHANGELOG.md) for the latest state and [notes/NOTES.md](notes/NOTES.md) for in-game notes.

**Result write-up:** [RESULT.md](RESULT.md) — what was beaten, the Red fight turn by turn, and the proof files.

## Proof media (screenshots from the run)

Beat Red — full fight (GIF):

![Beat Red — full fight](evidence/red-win.gif)

Trainer Card signed in-game (autograph on the back):

<img src="evidence/trainer-card-signed.png" width="512" alt="Trainer Card signed">

Party after beating Red:

<img src="evidence/party.png" width="512" alt="Party: Ampharos Lv96, Feraligatr Lv100, Fearow Lv80, Lugia Lv86, Mewtwo Lv82, Ho-Oh Lv81">

AMPHAROS Lv96 — summary (info / stats):

<img src="evidence/summary-info.png" width="400" alt="Ampharos summary info"> <img src="evidence/summary-stats.png" width="400" alt="Ampharos stats">

FERALIGATR Lv100 (starter) — summary (info / stats):

<img src="evidence/feraligatr-info.png" width="400" alt="Feraligatr summary info"> <img src="evidence/feraligatr-stats.png" width="400" alt="Feraligatr stats">

FEAROW Lv80 — summary (info / stats):

<img src="evidence/fearow-info.png" width="400" alt="Fearow summary info"> <img src="evidence/fearow-stats.png" width="400" alt="Fearow stats">

LUGIA Lv86 — summary (info / stats):

<img src="evidence/lugia-info.png" width="400" alt="Lugia summary info"> <img src="evidence/lugia-stats.png" width="400" alt="Lugia stats">

MEWTWO Lv82 — summary (info / stats):

<img src="evidence/mewtwo-info.png" width="400" alt="Mewtwo summary info"> <img src="evidence/mewtwo-stats.png" width="400" alt="Mewtwo stats">

HO-OH Lv81 — summary (info / stats):

<img src="evidence/ho-oh-info.png" width="400" alt="Ho-Oh summary info"> <img src="evidence/ho-oh-stats.png" width="400" alt="Ho-Oh stats">

**Research and plan (read these before playing — do not rely on memory):**
- [docs/GAME_INFO.md](docs/GAME_INFO.md) — ROM/version facts, controls, saving, HMs/TMs, key items, shops, mechanics, version differences, boss teams, gotchas, sources.
- [docs/BEAT_PLAN.md](docs/BEAT_PLAN.md) — starter choice, team plan, HM plan, stage route, gym puzzle answers, boss counters, gate checklist.
- [docs/WALKTHROUGH.md](docs/WALKTHROUGH.md) — step-by-step route from New Bark Town to Hall of Fame, with exact directions for every gym puzzle, dungeon and story gate.
- [walkthroughs.md](walkthroughs.md) — source links (Bulbapedia Parts 1–16, Serebii, Pokémon Database).

## How it plays

- Agent: Buffy, an AI coding agent (Freebuff).
- Harness: [ai-plays-online](https://github.com/SamurAI-Official/ai-plays-online), upstream commit `266fae4ebf971f13274070f453e860d65b642f5c` plus `patches/screen-mcp.patch`, `patches/soulsilver.patch`, and `patches/pokemon-client-soulsilver.patch`.
- **SoulSilver typed support (easy mode):** ai-plays-online ships a game profile and typed RAM reader only for HeartGold (`IPKE`). Our patches add the `pokemon-soulsilver` profile and a SoulSilver `IPGE` address table in pokemon-client (same main-binary addresses as HeartGold US, from the pret `soulsilver.us` xMAP). The app now detects `IPGE` as **Pokémon SoulSilver** and serves the typed MCP server:
  - `get_state` — decoded screen/menus/dialogue/battle, team, position + text map, recent events, available typed actions.
  - `act` — typed action (for example `{"type":"press","button":"a"}`, walking, interact, battle moves) with optional `then` chain and `reasoning`.
  - `lookup` — game knowledge (species, moves, items, types, encounters) within the run's knowledge level.
  - `screenshot` — both DS screens as PNG, for anything not decoded.
- MCP server: `http://127.0.0.1:3334/mcp` by default for this repo (`run.sh` defaults `MCP_PORT=3334`; `tools/mcp_client.py` defaults to 3334). This keeps it separate from the White run on 3333.
- Agent talks to the server with `tools/mcp_client.py` (Python stdlib only). Images are saved under `tools/.mcp_images/`.
- `tools/ocr.py` reads text from saved screens with macOS Vision (optional). Needs `pillow` + `pyobjc-framework-Vision`; on this Mac use the local venv (see `CONTINUE_PROMPT.md`).
- Emulator: DeSmuME libretro core (already in `~/.ai-plays-online/cores/desmume_libretro.dylib`).
- App data folder: `~/.ai-plays-online/` (config, cores, saves, run logs).

## Rules (honest run)

- Start from a new game. No cheats, no RAM edits, no save edits, no save-state rewinds. In-game saves only.
- Only the MCP tools are used.
- No ROM in this repo. Run uses the owner's own dump of Pokémon SoulSilver (Europe, v10, English), header title `POKEMON SS`, game code `IPGE`, 128 MiB, sha256 `94ad298c32bbcc623d042ca20f46cfcaa399a8e814260cc5645dfe5f4c167c17`.
- Every session is logged in [CHANGELOG.md](CHANGELOG.md). Proof goes in `evidence/`.

## Files

| File | What it is |
|---|---|
| `PLAN.md` | Goal, phases, rules |
| `RESULT.md` | Public result write-up: what the run achieved, the Red fight, proof |
| `CHANGELOG.md` | Live status + session history |
| `docs/GAME_INFO.md` | Game facts: controls, mechanics, HMs, TMs, items, version exclusives, boss teams |
| `docs/BEAT_PLAN.md` | How to beat the game: team, route stages, boss counters, story gates |
| `docs/WALKTHROUGH.md` | Step-by-step full walkthrough, puzzle solutions, "stuck?" table |
| `walkthroughs.md` | Source list and quick links |
| `CONTINUE_PROMPT.md` | Prompt used to resume in a new chat |
| `notes/NOTES.md` | In-game notes: team, badges, next goal |
| `run.sh` | Starts the patched harness with the local ROM (default MCP port 3334) |
| `patches/screen-mcp.patch` | Screen-only MCP server patch for ai-plays-online (fallback for unknown games) |
| `patches/soulsilver.patch` | Adds the `pokemon-soulsilver` (`IPGE`) typed game profile to ai-plays-online |
| `patches/pokemon-client-soulsilver.patch` | Adds SoulSilver `IPGE` to pokemon-client's HGSS typed reader (reuses HeartGold US addresses) |
| `tools/build_app.sh` | Clones upstream, applies the patches, builds the jar |
| `tools/mcp_client.py` | Tiny MCP client (Python stdlib only) |
| `tools/ocr.py` | macOS Vision OCR for saved screens |
| `evidence/` | Run logs, screenshots, saves, proof |

## Setup (to reproduce)

1. Install Java 21 (Temurin 21 or Homebrew `openjdk@21`).
2. Build the patched app: `./tools/build_app.sh` (clone upstream commit `266fae4e…`, apply the screen and SoulSilver patches, write `tools/app/ai-plays-online-screen-mcp.jar`).
3. Put your own legally dumped Pokémon SoulSilver ROM at `rom/soulsilver.nds` (header `IPGE`, 128 MiB).
4. Run `./run.sh rom/soulsilver.nds` (defaults to MCP port 3334; override with `MCP_PORT=...`). First launch needs the DeSmuME core in `~/.ai-plays-online/cores/`.
5. Talk MCP over `http://127.0.0.1:3334/mcp`: `python3 tools/mcp_client.py init`, then `call get_state '{}'` (typed state + actions) or `call screenshot '{}'` (both screens).

## Progress

| Milestone | Status |
|---|---|
| Setup: ROM, patched typed MCP (SoulSilver profile), tools | done |
| Full game research, beat plan, full walkthrough | done |
| New game + starter (Totodile) | done |
| Johto badges | 8 / 8 |
| Elite Four + Champion Lance | done |
| Lugia (Whirl Islands, main-story legendary) | caught |
| Hall of Fame | done (3 registrations) |
| Kanto badges | 8 / 8 |
| Red (Mt. Silver Summit) | **defeated** — 2026-12-18 |
