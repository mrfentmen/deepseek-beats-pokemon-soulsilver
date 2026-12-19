# Pokémon SoulSilver — AI Challenge Plan

Goal: beat Pokémon SoulSilver (Europe, v10, English; code `IPGE`) from a new game. Enter the Hall of Fame.
Keep proof so the run can be published.

Detailed docs:
- `docs/GAME_INFO.md` — game facts: controls, mechanics, HMs/TMs, items, version exclusives, boss teams, gotchas, sources.
- `docs/BEAT_PLAN.md` — starter, team plan, HM plan, stage route, gym puzzle answers, boss counters, gate checklist.
- `docs/WALKTHROUGH.md` — full step-by-step walkthrough from New Bark to Hall of Fame.

## Tools

- Java 21 (Homebrew `openjdk@21`).
- Harness: ai-plays-online commit `266fae4e…` + `patches/screen-mcp.patch`, `patches/soulsilver.patch`,
  `patches/pokemon-client-soulsilver.patch`. The SoulSilver profile + `IPGE` reader expose typed state/actions.
- Server: `http://127.0.0.1:3334/mcp` (`run.sh` and `tools/mcp_client.py` default to 3334; `MCP_PORT` overrides).
- Tools: `get_state` (typed state, team, map, valid actions), `act` (typed action, optional `then`, `reasoning`),
  `lookup` (game data), `screenshot` (both screens PNG).
- Data folder used by the app: `~/.ai-plays-online/` (cores, saves, runs). Optional `AI_PLAYS_ONLINE_DATA_DIR` for a separate folder.

## Rules I follow (honest proof)

- No cheats. No RAM edits. No save edits. Only buttons/touch and the MCP tools.
- No save-state rewinds to win a battle. In-game saves only.
- Everything is logged: notes, screenshots, save backups (`evidence/`).

## Win condition

**8 Johto badges → Kimono Girls (Ecruteak) → Lugia (Whirl Islands, Lv 45) → Victory Road → Elite Four (Will, Koga, Bruno, Karen) → Champion Lance → Hall of Fame + credits.**

Post-game (Kanto badges, Red, rematches, Ho-Oh in SoulSilver) is **not** part of the mission and is optional only if the user asks.

## Phases

### Phase 0 — Setup (done)
- User supplied SoulSilver ROM; copied to `rom/soulsilver.nds` (header `POKEMON SS`, code `IPGE`, 128 MiB, sha256 `94ad298c…7c17`).
- Repo scaffolded from the White repo: patched jar, run.sh (MCP port 3334), MCP client (default 3334), OCR, patches, build script.
- Research gathered (Bulbapedia Parts 1–16, Serebii TM/HM + gyms, Pokémon Database, Bulbapedia version exclusives) and written into `docs/GAME_INFO.md`, `docs/BEAT_PLAN.md`, `docs/WALKTHROUGH.md`.

### Phase 1 — Start the game
- New game, name the player (7 chars max), pick **Totodile** (best movepool, Ice Fang for Lance, Surf/Waterfall in one slot; rival gets Chikorita line).
- Follow `docs/WALKTHROUGH.md` Stage 0.

### Phase 2 — Johto (8 badges)
Order: Falkner (Violet, Zephyr) → Bugsy (Azalea, Hive) → Whitney (Goldenrod, Plain) → Morty (Ecruteak, Fog) → Chuck (Cianwood, Storm) → Jasmine (Olivine, Mineral) → Pryce (Mahogany, Glacier) → Clair (Blackthorn, Rising).
Team target: Feraligatr, Fearow, Machoke (traded Machop), Espeon (Bill's Eevee), Ampharos (Mareep), Lapras (Fri, Union Cave B2F) or Red Gyarados fallback; HM helper (Sentret/Furret).
See `docs/BEAT_PLAN.md` for the full team, HM plan, gym puzzle answers and stage gates.

### Phase 3 — Legendary chapter (SoulSilver-specific)
- After 8 badges: Elm's lab → **Master Ball**; Ecruteak Dance Theater → beat 5 Kimono Girls → **Tidal Bell**; Radio Tower Director already gave **Silver Wing** during the Rocket takeover.
- Whirl Islands (enter from the northeast island, Route 41) with Surf + Whirlpool (+ Strength for exploration, Flash recommended): **Lugia Lv 45** — use Master Ball.

### Phase 4 — League
- New Bark Town → Surf east Route 27 → Tohjo Falls (Waterfall) → Route 26 (rest house heals) → Reception Gate (checks 8 badges) → Victory Road (Strength puzzles, final rival battle) → Indigo Plateau (Pokémon Center + Mart).
- Elite Four run in one go, no healing between battles except items: Will → Koga → Bruno → Karen → Lance → Hall of Fame.

### Phase 5 — Proof pack
- `evidence/`: ROM hash, MCP/app version, milestone log, screenshots, final save backup, copy of run logs.
- Short result write-up for publishing.

### Play loop rules for MCP
- Each turn: `get_state` → decide → `act` with a typed action from `get_state.actions` (or raw press as fallback) → check result.
- Use `then` chains for walking/interact when safe; one step at a time for dialogue/menus.
- Save in-game often (START → SAVE or touch SAVE icon; confirm). Copy `~/.ai-plays-online/saves/` save to `evidence/` after each badge. Check the actual save filename after the first save (`white.dsv` was used by the White repo).
- Keep `notes/NOTES.md` and `CHANGELOG.md` current.
