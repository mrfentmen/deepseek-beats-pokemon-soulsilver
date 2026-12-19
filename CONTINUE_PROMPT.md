# Continue Prompt

Paste this into a new chat to continue the challenge:

---

Continue the Pokémon SoulSilver AI challenge. Work in `/Users/test/Desktop/pokemon-soulsilver`.

1. Load the `caveman` and `ponytail` skills first (see `AGENTS.md` in the parent folder).
2. Read `CHANGELOG.md` first. Then read `docs/GAME_INFO.md`, `docs/BEAT_PLAN.md`, `docs/WALKTHROUGH.md`, and `notes/NOTES.md`.
   Pick up at "Next step" in `CHANGELOG.md`. Do not start over. Never rely on memory for route steps — the walkthrough has every gate and puzzle.
3. If the app is not running, start it in the background:
   `cd /Users/test/Desktop/pokemon-soulsilver && ./run.sh rom/soulsilver.nds`
   - Default MCP port for this repo is **3334** (`MCP_URL=http://127.0.0.1:3334/mcp`) so it does not collide with the
     White harness on 3333 (do not kill or disturb the White process). Override with `MCP_PORT=...`.
   - If port 3334 is down, check the app log, then rebuild with `tools/build_app.sh` if the jar is missing.
   - SoulSilver (`IPGE`) runs with the **typed** MCP server (SoulSilver profile in `GameCatalog` + `IPGE`
     reader in pokemon-client, via the SoulSilver patches). `get_state` returns decoded game state (screen, menus,
     dialogue, battle, team, position, text map), recent events and the valid typed `actions`; use `act` with a
     typed action from `get_state.actions` (raw press always works as fallback), `lookup` for game data, and
     `screenshot` for both screens when needed.
4. Play only through the MCP tools. No cheats, no RAM edits, no save edits, no save-state rewinds.
   - `python3 tools/mcp_client.py init`
   - `python3 tools/mcp_client.py call get_state '{}'` — typed state JSON: decoded screen/menus/dialogue/battle,
     team, position + text map, recent events, and the valid `actions` right now.
   - `python3 tools/mcp_client.py call screenshot '{}'` — both screens as PNGs saved to
     `tools/.mcp_images/screenshot_top.png` and `screenshot_bottom.png`; use `lookup` for game data.
   - OCR (optional): `"<venv>/bin/python" tools/ocr.py tools/.mcp_images/screenshot_top.png`
     (needs Pillow + pyobjc-framework-Vision; system python3 on this Mac lacks Vision).
   - `act` takes `{"action": <typed action from get_state>, "reasoning": "..."}`; optional `then` chain (max 8).
     Raw press `{"type":"press","button":"a","hold":8}` always works as fallback.
     - Dialogue/menus: use the actions `get_state.actions` lists (menus are navigated and checked for you);
       one step at a time for dialogue/menus. Walking/interact/battle use the typed actions listed
       (e.g. interact with `person:`/`warp:` ids).
     - Save: START → SAVE → YES (or touch the SAVE icon), then wait until saving is done. Copy the save from
       `~/.ai-plays-online/saves/` to `evidence/` after each badge (check the exact filename after first save).
5. Follow `docs/BEAT_PLAN.md` and `docs/WALKTHROUGH.md` for the route, catches, team, HM/TM pickups, gym puzzle
   answers and boss counters. Stage order: 0–2 early Johto, 3 Olivine/Cianwood, 4 Mahogany/Rocket HQ, 5 Goldenrod
   Radio Tower, 6 Ice Path/Blackthorn, 7 Kimono Girls + Lugia, 8 Victory Road + Elite Four + Lance.
   Update `notes/NOTES.md` as you play.
6. When you stop for any reason (finished, paused, blocked), update `CHANGELOG.md`:
   add a new entry at the TOP of the log, update "Current status", and write the next step.
   Then tell me in one or two lines what changed and what is left.

Trust `CHANGELOG.md` for progress, not memory or this prompt.

---
