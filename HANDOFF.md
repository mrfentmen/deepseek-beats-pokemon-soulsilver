# Agent handoff — fast SoulSilver run

Read this first when taking over the game. It explains how the run is moving fast and where things stand.

## TL;DR — why it is fast

1. **In-game speed options are set** via the typed harness action `set_options` (not an emulator hack):
   - `text_speed = fast`
   - `battle_scene = off` (no battle animations)
   - `battle_style = set` (no switch prompt after KOs)
   - Exact MCP call: `python3 tools/mcp_client.py call act '{"action":{"type":"set_options","text_speed":"fast","battle_scene":"off","battle_style":"set"},"reasoning":"fast options"}'`
   - Verify in `get_state.actions`: the `set_options` entry shows `fast = now`, `off = now`, `set = now`.
   - Re-check/re-apply after a new game or `soft_reset`; it persists in the save.
2. **Typed MCP, not screenshots/OCR/button mashing**: the patched `ai-plays-online` exposes RAM-read state and high-level actions on port **3334** (`pokemon-soulsilver` / `IPGE` profile). Use `go_to` (A* pathfinding, auto-run, warps/field moves/puzzles), `interact`, `attack`, `choose`, `advance_dialogue`, `save_game`.
3. **Python driver loops** handle the boring parts: settle dialogues/yes-no/move-learning prompts, auto-battle with type-aware move choice, Potion use, switching to Croconaw, and retrying `go_to` after an `INTERRUPTED` result.
4. **No fast-forward key, no frame-limit change, no speed patch** is active. Speed comes from the above.

## Harness / connection

- Repo: `/Users/test/Desktop/pokemon-soulsilver`
- Start (if not already running):
  ```bash
  cd /Users/test/Desktop/pokemon-soulsilver
  ./run.sh rom/soulsilver.nds > /tmp/ss_harness.log 2>&1 &
  ```
- MCP URL: `http://127.0.0.1:3334/mcp` (do **not** touch the White harness on port 3333).
- Tools available: `get_state`, `act`, `lookup`, `screenshot`.
- The app is a Java process: `ai-plays-online-screen-mcp.jar`; check with `ps ax | grep ai-plays-online-screen-mcp`.
- `tools/mcp_client.py` handles session init/re-init; CLI:
  ```bash
  python3 tools/mcp_client.py tools
  python3 tools/mcp_client.py call get_state '{}'
  python3 tools/mcp_client.py call act '{"type":"go_to","x":41,"y":55}'
  ```
- MCP requests are slow enough that scripts use `signal.alarm(...)`; keep a deadline and print state after each step.

## Helper scripts (repo copies in `tools/agent/`; live copies also in `/tmp/`)

- `tools/agent/ss_play.py` — thin client over `tools/mcp_client.py`:
  - `state()` → parsed `get_state` dict
  - `act(action_dict, why)` → parsed `act` JSON
  - `python3 tools/agent/ss_play.py state` for a compact dump
- `tools/agent/bot.py` — convenience helpers:
  - `state()`, `act(a, why)`, `summary(s)`, `show(s)`, `go(target, why)`, `interact(target, why)`, `choose(entry, why)`, `advance_all(maxn)`
- `tools/agent/game.py` — battle/story loops:
  - `settle(maxn=30)` — advances dialogue / `press_to_continue` / yes-no / move-learning / battle-replace prompts, returning at overworld, `battle_command`, or an unknown prompt.
    - Yes-no prompts default to `option:yes`.
    - Movement learning: accepts `WANT_MOVES`, gives up bad moves, forgets `FORGET_PREF` (Harden/Growl/Leer/etc.) first.
    - Unknown menu with `keep` chooses keep.
  - `auto_battle(deadline, switch_to='CROCONAW', max_turns=28, heal_pct=0.42)` — fights until overworld/deadline:
    - Scores moves with `power × STAB × type effectiveness` (`TYPE_CHART` in file), still handles double battles.
    - Switches to Croconaw when another mon is active (unless fainted).
    - Uses Potion (`item:17`) below 42% HP.
    - Handles `party:battle_replace_fainted`, `party:battle_switch`, `move_select`, etc.
  - `go_map(target, deadline, avoid=True, switch_to='TOTODILE')` — `go_to` named map/warp/person target with retry and auto-battle if wild/trainer interrupts.
  - `save()` — `save_game` if overworld; `summary()` prints position/team/bag/badges.
- Use from repo root:
  ```python
  import sys; sys.path.insert(0, 'tools/agent')
  import bot, game, time
  s = bot.state()
  ```
  `ss_play.py` resolves `../` to find `tools/mcp_client.py`, so repo-local copies work without `/tmp`.

## Standard play loop (works right now)

```python
import sys, json, time, signal
signal.alarm(75)
sys.path.insert(0, 'tools/agent')
import bot, game

s = game.settle(25)          # clear dialogue/phone call, stop at overworld/battle
for i in range(6):
    s = bot.state()
    k = (s.get('screen') or {}).get('kind')
    if k == 'battle_command':
        s = game.auto_battle(time.monotonic() + 35)
        continue
    if k != 'overworld':
        s = game.settle(25)
        continue
    r = bot.act({'type': 'go_to', 'x': X, 'y': Y, 'avoid_tall_grass': True},
                'Walk to X,Y')
    print(json.dumps({k: r.get(k) for k in ('ok','detail','error','messages_since_last_call','position','screen') if r.get(k) is not None}, ensure_ascii=False)[:1200])
    if (r.get('position') or {}).get('x') == X and (r.get('position') or {}).get('y') == Y:
        break
```

Key `go_to` facts from the typed tool:
- Accepts `x`/`y` (absolute map coords), or `target`: `person:N`, `item:N`, `sign:N`, `hidden_item:N`, `warp:N`, `hole:N`, `cart:N`, `teleport:N`, `exit:north|south|east|west`, a map name, or `frontier`.
- Runs by default; `avoid_tall_grass: true` takes a detour to skip wild-Pokémon tiles.
- Auto-solves warps/stairs/holes/map edges, Surf/Cut/Strength/Rock Smash/Whirlpool/etc. if party has move + badge, and movement puzzles unless state says otherwise.
- Stops on script/scene triggers, trainers, wild battles, phone calls. `ok:false` with `error.code == "INTERRUPTED"` is normal — inspect `screen.kind`, settle/fight, then call `go_to` again.
- `interact` walks adjacent, faces the target, presses A. If you must talk from a specific side (Farfetch'd), first `go_to` the exact tile, then call `interact` while standing adjacent (verify position/facing in the result).

Battle/state facts:
- `screen.kind`: `overworld`, `battle_command`, `dialogue:field`, `dialogue:...`, `press_to_continue`, `yes_no`, `move_select`, `party:battle_replace_fainted`, `party:battle_switch`, etc.
- `state['battle']['battlers']` entries have `position` (`ally_left`, `foe_left`, ...), `hp` as `"cur/max"`, `types` as `"Water"`/`"Water/Ice"`, `moves` as strings with `power N` and PP at end.
- `state['team']` entries have `name`, `level`, `hp`, `types`, `moves`.
- `state['bag']` has item strings like `item:17 Potion x5`; `item:17` is Potion.
- `state['position']` gives `map` and absolute `x`,`y`,`facing`.
- Save with `bot.act({'type':'save_game'})` only while `screen.kind == 'overworld'`; expect `saved` in result.
- Phone call: state can remain `overworld` with `screen.incoming_call`; `advance_dialogue` answers/reads it, walking ignores it.

If the process dies:
```bash
cd /Users/test/Desktop/pokemon-soulsilver
./run.sh rom/soulsilver.nds > /tmp/ss_harness.log 2>&1 &
# wait until port 3334 answers
python3 tools/mcp_client.py init
```
Save file is in `~/.ai-plays-online/saves/`; don't delete it.

## Current run state (updated live — check `get_state` before trusting)

- Date: 2026-12-18
- **Badges: 16/16** — 8 Johto (Zephyr, Hive, Plain, Fog, Storm, Mineral, Glacier, Rising) + 8 Kanto (Boulder, Cascade, Thunder, Rainbow, Soul, Marsh, Volcano, Earth). Play time 163:30.
- **Hall of Fame: registered thrice** — first Champion run, the E4 rematch, and the Red win (credits: THE END → title → `continue_game`).
- **RED DEFEATED (2026-12-18)** at Mt. Silver Summit — win log `evidence/2026-12-18-red-beaten.log`, save backup `evidence/soulsilver-red-beaten.dsv`.
- **Location: New Bark Town (New Bark Player House 2F) 6,6**, saved after the credits.
- Team: AMPHAROS Lv96 (Discharge/Strength/Thunderbolt/Thunder Wave), FERALIGATR Lv100 (Hydro Pump/Waterfall/Surf/Ice Fang, Amulet Coin), FEAROW Lv80 (Peck/Fly/Aerial Ace/Thief, Everstone), LUGIA Lv86 (Extrasensory/Shadow Ball/Dragon Pulse/Aeroblast), MEWTWO Lv82 (Psychic/Water Pulse/Rock Climb/Poison Jab), HO-OH Lv81 (Sacred Fire/Punishment/AncientPower/Flamethrower, Sacred Ash).
- Bag medicine: Full Heal x5, Hyper Potion x91; Choice Specs. Money ₽217,085.
- Run complete — nothing left on the main mission. Optional extras: Steven (Vermilion), Battle Frontier, gym rematches.

## Known quirks / don't lose time on these

- `go_to` returning `ok:false` + `INTERRUPTED` is expected for any wild/trainer/script. Always read `screen.kind`; don't blindly retry while a battle/dialogue is open.
- `interact` chooses its own adjacent side if not already adjacent. For side-sensitive puzzles, first `go_to` the exact approach tile, then `interact`.
- `state['actions']` lists only *currently valid* targets (people/items/etc.). Use it to discover exact ids/coords before acting.
- `puzzle.herds` does **not** expose `blind_spot`/`plan` in this run (walkthrough-only); solve with the rules in `HgssIlexFarfetchd.kt`: `twigs` `active` + bird `at`/`facing`; or read the source file under `tools/app/ai-plays-online-src/client/pokemon-client/.../games/hgss/HgssIlexFarfetchd.kt`.
- Move-learning `yes_no` can have different entries; `game.settle()` already handles `option:forget` / `option:keep` / `option:give_up`.
- `set_options` is the speed switch: **fast text / battle scene off / battle style set**. Re-check it if the game ever feels slow again (responses/animations).
- Saving: overworld only. Save after every caught bird, badge, HM, or area transition — don't rely on emulator save states.
- Don't run `tools/build_app.sh` while the game is mid-battle unless needed; rebuild only if changing patches. Current jar matches the repo patches and includes the typed SoulSilver reader.
