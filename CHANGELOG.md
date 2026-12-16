# Pokémon SoulSilver Challenge — Changelog

Read this file first in any new chat. It says where we are and what comes next.

**Rule: after every work session or big step, add an entry at the TOP of the log and
update "Current status" below.** Keep it short: date, done, next. In-game notes
(team, places, badges, goals) live in `notes/NOTES.md`.

## Current status (updated 2026-12-16)

- **Phase:** 1 — docs/setup complete, new game not started yet (0 badges, New Bark Town).
- **ROM:** `rom/soulsilver.nds` — header title `POKEMON SS`, game code `IPGE`, 134,217,728 bytes (128 MiB),
  sha256 `94ad298c32bbcc623d042ca20f46cfcaa399a8e814260cc5645dfe5f4c167c17` (same as the user's
  `~/Downloads/4840 - Pokemon - SoulSilver Version (v10) (E).nds`). Not in git.
- **Tools:** Java 21 (`/opt/homebrew/opt/openjdk@21/bin/java`); patched ai-plays-online jar in `tools/app/`
  (upstream `266fae4e…` + `patches/screen-mcp.patch`); MCP client `tools/mcp_client.py`; OCR `tools/ocr.py`.
  `run.sh` defaults to `MCP_PORT=3334`, `tools/mcp_client.py` defaults to `http://127.0.0.1:3334/mcp`.
  (The White harness process on port 3333 belongs to the White repo — do not touch it.)
- **Harness fact:** SoulSilver `IPGE` is not in ai-plays-online's game catalog (it only knows HeartGold `IPKE`;
  pokemon-client's typed RAM reader only has HeartGold US addresses). So the app loads it as
  `Unknown DS game (SCREEN)` and exposes the screen MCP server (`get_state`, `act`, `screenshot`). Expected.
- **Game:** not started. No save yet in `~/.ai-plays-online/saves/` for this ROM. No run process started.
- **Next step:** start the harness (`MCP_PORT=3334 ./run.sh rom/soulsilver.nds`, background), confirm MCP
  answers on `http://127.0.0.1:3334/mcp`, then play `docs/WALKTHROUGH.md` Stage 0: new game, starter **Totodile**,
  Route 29 → Cherrygrove (Running Shoes, Map Card) → Route 30 (Apricorn Box, Mystery Egg, Pokédex) →
  rival battle 1 → New Bark lab → Route 31 → Violet City (trade Onix "Rocky", Sprout Tower TM70 Flash) →
  Violet Gym (Falkner) → egg from aide → Route 32 (Mareep, Old Rod) → Union Cave → Azalea.
- **Docs to read before playing:** `docs/GAME_INFO.md`, `docs/BEAT_PLAN.md`, `docs/WALKTHROUGH.md`.

## Files

| File | What it is |
|---|---|
| `README.md` | Public repo front page |
| `PLAN.md` | Whole plan, rules, phases |
| `CONTINUE_PROMPT.md` | Prompt to paste into a new chat to continue |
| `CHANGELOG.md` | This file — status + history |
| `docs/GAME_INFO.md` | Game facts: controls, mechanics, TMs/HMs, items, exclusives, boss teams, sources |
| `docs/BEAT_PLAN.md` | How to beat the game: team plan, stage route, boss counters, story gates |
| `docs/WALKTHROUGH.md` | Full step-by-step walkthrough + puzzle solutions + "stuck?" table |
| `walkthroughs.md` | Source list and quick links |
| `notes/NOTES.md` | In-game notes: team, places, badges, next goal |
| `evidence/` | Proof: logs, screenshots, save backups |
| `run.sh` | Starts the patched app: `./run.sh rom/soulsilver.nds` (port 3334) |
| `patches/screen-mcp.patch` | Screen MCP server patch for ai-plays-online |
| `tools/` | MCP client, OCR, build script |

App data folder (outside project): `~/.ai-plays-online/` — cores, saves, run logs.

## Log (newest first)

### 2026-12-16 — Setup + full research: game info, beat plan, full walkthrough
- Copied user's SoulSilver dump to `rom/soulsilver.nds`; verified header `POKEMON SS` / `IPGE`, 128 MiB,
  sha256 `94ad298c…7c17` (matches Downloads file).
- Scaffolded repo from `pokemon-white` (patched jar, patch, build script, OCR, MCP client).
- `run.sh` now defaults to `MCP_PORT=3334` and `tools/mcp_client.py` defaults to
  `http://127.0.0.1:3334/mcp`, so the SoulSilver run does not collide with the White harness on 3333.
- Checked harness support: ai-plays-online knows only HeartGold (`IPKE`) and its typed RAM reader has only a
  HeartGold US address table (`HgssVersion.ALL = [HEARTGOLD_US]`). SoulSilver (`IPGE`) therefore runs
  screen-only through the patched screen MCP — same as White.
- Pulled and condensed Bulbapedia Walkthrough Parts 1–16 (all route steps, gym/dungeon puzzle solutions,
  rival teams, E4/Champion structure), Serebii TM/HM + gym pages (HM/TM locations, badge unlocks, gym teams),
  Pokémon Database (Johto gym leaders, Elite Four, Champion, Silver's teams), Bulbapedia Version-exclusive
  Pokémon (SoulSilver exclusives). Wrote `docs/GAME_INFO.md`, `docs/BEAT_PLAN.md`, `docs/WALKTHROUGH.md`,
  `walkthroughs.md`, `README.md`, `PLAN.md`, `CONTINUE_PROMPT.md`, `notes/NOTES.md`.
- Created public repo https://github.com/mrfentmen/deepseek-beats-pokemon-soulsilver . ROM, saves, jars ignored.
- Checked Downloads again: `Pokemon - SoulSilver Version (USA).zip` is another SoulSilver dump (`IPGE`, USA,
  sha256 `51d0f94a…2e20`) — same game, no harness benefit; `Unconfirmed 124006.crdownload` is a stalled partial
  copy of the same zip. Still waiting on a HeartGold (USA, `IPKE`) ROM for the typed reader / built-in profile.
- Next step: start the harness on port 3334 and play Stage 0 (new game → starter Totodile → Violet → Azalea).
