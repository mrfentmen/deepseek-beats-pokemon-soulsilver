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
   - SoulSilver (`IPGE`) runs as `Unknown DS game (SCREEN)`: use screen MCP only (`get_state`, `act`, `screenshot`);
     there is no RAM map/typed state. Trust the screens + `docs/WALKTHROUGH.md`.
4. Play only through the MCP tools. No cheats, no RAM edits, no save edits, no save-state rewinds.
   - `python3 tools/mcp_client.py init`
   - `python3 tools/mcp_client.py call get_state '{}'` — saves both screens to `tools/.mcp_images/get_state_top.png`
     and `get_state_bottom.png`. Read the PNGs (the top screen is the world/battle, the bottom screen is menus/touch UI).
   - OCR (optional): `"/Users/test/Desktop/little-brother/neural networks/pokemon black neural network/venv/bin/python" tools/ocr.py tools/.mcp_images/get_state_top.png`
     (needs Pillow + pyobjc-framework-Vision; system python3 on this Mac lacks Vision).
   - `act` takes `{"action":"press_a"}` or `{"action":{"type":"press","button":"x","hold":8}}` or
     `{"action":{"type":"touch","x":128,"y":80}}`; optional `then` chain (max 8) and `reasoning`.
     - Dialogue: one `press_a` per `act` call and check the screen. Fast press chains can be dropped.
     - Walking: `hold_up/down/left/right` chains work; short holds for tight corners; touch the running-shoes toggle
       on the bottom screen if movement is slow.
     - Menu: START or X (HGSS uses START pause menu + touch icons such as Bag/Save on the bottom screen).
     - Battle: FIGHT then move slots; on touch screen `FIGHT` ≈ (128, 80), move slots ≈ (64, 60) / (192, 60) —
       confirm from the screenshot each time.
     - Save: START → SAVE → YES (or touch the SAVE icon), then wait until `Saving...` is gone. Copy the save from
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
