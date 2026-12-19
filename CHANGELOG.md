# Pokémon SoulSilver Challenge — Changelog

Read this file first in any new chat. It says where we are and what comes next.

**Rule: after every work session or big step, add an entry at the TOP of the log and
update "Current status" below.** Keep it short: date, done, next. In-game notes
(team, places, badges, goals) live in `notes/NOTES.md`.

## Current status (updated 2026-12-18)

- **Phase:** **COMPLETE** — **16/16 badges** (8 Johto + 8 Kanto), **Hall of Fame registered** (first Champion run, the E4 rematch, and the Red win → credits). **Red defeated at Mt. Silver Summit** (2026-12-18). Saved at New Bark Town (New Bark Player House 2F) after the credits. Team Lv 80–100 (AMPHAROS 96, FERALIGATR 100, FEAROW 80, LUGIA 86, MEWTWO 82, HO-OH 81), ₽217,085, play time 163:30.
- **ROM:** `rom/soulsilver.nds` — header title `POKEMON SS`, game code `IPGE`, 134,217,728 bytes (128 MiB),
  sha256 `94ad298c32bbcc623d042ca20f46cfcaa399a8e814260cc5645dfe5f4c167c17` (same as the user's
  `~/Downloads/4840 - Pokemon - SoulSilver Version (v10) (E).nds`). Not in git.
- **Tools:** Java 21 (`/opt/homebrew/opt/openjdk@21/bin/java`); patched ai-plays-online jar in `tools/app/`
  (upstream `266fae4e…` + `patches/screen-mcp.patch`, `patches/soulsilver.patch`,
  `patches/pokemon-client-soulsilver.patch`); MCP client `tools/mcp_client.py`; OCR `tools/ocr.py`.
  `run.sh` defaults to `MCP_PORT=3334`, `tools/mcp_client.py` defaults to `http://127.0.0.1:3334/mcp`.
  (The White harness process on port 3333 belongs to the White repo — do not touch it.)
- **Harness fact:** SoulSilver `IPGE` now runs as **Pokémon SoulSilver (TYPED)** via the `pokemon-soulsilver`
  profile and SoulSilver address table (same ARM9/overlay addresses as HeartGold US, from the pret `soulsilver.us`
  xMAP). MCP tools: `get_state` (typed state, team, map, actions), `act` (typed action), `lookup`, `screenshot`.
  Verified on boot: app log `Pokémon SoulSilver (TYPED) on DeSmuME`; `get_state` returns typed JSON. The app now
  ships `walkthroughs/pokemon-soulsilver.json` (12 chapters): its `hgss:lugia` chapter covers the Tidal Bell, Whirl
  Islands path and Lugia Lv45/Master Ball, and the typed story table uses SoulSilver's flags for `IPGE`.
- **Game:** saved in `~/.ai-plays-online/saves/`; harness on port 3334 (`./run.sh rom/soulsilver.nds`).
  Team: AMPHAROS Lv96, FERALIGATR Lv100, FEAROW Lv80, LUGIA Lv86, MEWTWO Lv82, HO-OH Lv81. Money ₽217,085.
  Bag medicine: Full Heal x5, Hyper Potion x91. Play time 163:30.
- **Next step:** none — the run is complete (16/16 badges, Hall of Fame, Red beaten). Optional extras if the user
  wants them: Steven (Vermilion), Battle Frontier, gym-leader rematches.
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
| `patches/screen-mcp.patch` | Screen MCP server patch for ai-plays-online (fallback for unknown games) |
| `patches/soulsilver.patch` | Adds the `pokemon-soulsilver` (`IPGE`) typed game profile and its shipped walkthrough to ai-plays-online |
| `patches/pokemon-client-soulsilver.patch` | Adds SoulSilver `IPGE` to pokemon-client's HGSS typed reader (reuses HeartGold US addresses; adds SoulSilver story steps) |
| `tools/` | MCP client, OCR, build script |

App data folder (outside project): `~/.ai-plays-online/` — cores, saves, run logs.

## Log (newest first)

### 2026-12-18 — Team info-page screenshots
- Captured summary INFO pages for the rest of the team in-game: `evidence/feraligatr-info.png`,
  `evidence/fearow-info.png`, `evidence/lugia-info.png`, `evidence/mewtwo-info.png`, `evidence/ho-oh-info.png`.
- README proof media: each non-Ampharos party member now shows summary info + stats.

### 2026-12-18 — Trainer Card signed; team stats screenshots
- Signed the Trainer Card in-game: drew "B" on the signature pad → DONE → YES. The card back now shows the
  autograph. Proof: `evidence/trainer-card-signed.png`.
- README proof media: dropped the edge-on badge shots (`trainer-card-1.png`, `trainer-card-2.png`) and added
  stats-page screenshots for the rest of the team: `fearow-stats.png`, `lugia-stats.png`, `mewtwo-stats.png`,
  `ho-oh-stats.png`.

### 2026-12-18 — RED DEFEATED (run complete)
- **Grind:** E4 rematch loop + Mt. Silver wild training → team Lv 80–100: AMPHAROS 96, FERALIGATR 100, LUGIA 86,
  MEWTWO 82, HO-OH 81, FEAROW 80. Taught LUGIA Dragon Pulse (TM59, over Roost), MEWTWO Rock Climb (HM08, over
  Shock Wave); bought Hyper Potions + Full Heals in bulk.
- **Red attempt #1** (AMPHAROS lead, same night): lost — reached Blastoise (68/251) before HO-OH fell; blacked out
  → New Bark Town. Policy fix: heal at <50% HP, switch only to a bench mon at ≥45% HP.
- **Red attempt #2 — WIN** at Mt. Silver Summit (items only, no revives), log `evidence/2026-12-18-red-beaten.log`:
  AMPHAROS L96 beat Pikachu L88 (Thunderbolt) → FERALIGATR L100 beat Snorlax L82 (Waterfall + Hyper Potion) →
  LUGIA L85 beat Venusaur L84 (Aeroblast; Full Heal for poison, Red used a Full Restore) → AMPHAROS L96 beat
  Lapras L80 (Thunderbolt; LUGIA → Lv 86 on the exp) → AMPHAROS L96 beat Blastoise L84 (Thunderbolt) →
  FERALIGATR L100 beat Charizard L84 (Waterfall). Prize ₽33,600 (some sent to Mom) → money ₽217,085.
- Credits → THE END → title → `continue_game` → saved at New Bark Town (Player House 2F) 6,6. Play time 163:30.
  Team at save: AMPHAROS 96, FERALIGATR 100, FEAROW 80, LUGIA 86, MEWTWO 82, HO-OH 81 — all full HP.

### 2026-12-18 — E4 rematch → Hall of Fame (team Lv 74–88)
- **Gap fill (2026-12-16 → 2026-12-18):** whole game played — Johto 8 badges, Kimono Girls, Lugia, Victory Road,
  Elite Four + Lance → first Hall of Fame; then Kanto 8 badges (Blue rematch included). Red attempts on Mt. Silver
  Summit lost (blacked out; team was Lv 62–83).
- **E4 rematch (one run, item healing only):** Will (Bronzong/Gardevoir/Jynx/Grumpig, L58–61), Koga (Skuntank/
  Toxicroak/Venomoth/Swalot, L60–63), Bruno (Hitmontop/Hitmonlee/Hitmonchan/Machamp/Lucario, L61–64), Karen (Weavile/
  Honchkrow/Spiritomb/Houndoom/Umbreon/Absol, L62–64), Champion Lance (Salamence/Gyarados/Garchomp/Dragonite/
  Altaria/Charizard, L68–75) — all beaten in one run.
- FERALIGATR 86 → 88 (lead); money ₽45,485 → ₽67,985; team at HOF: FERALIGATR 88, AMPHAROS 82, LUGIA 76, MEWTWO 76,
  HO-OH 74, FEAROW 76 → game saved at registration → continue → New Bark Town (Player House 2F), saved again.
- Next: restock, level the laggards to ~Lv 82 via E4 / gym-leader rematches, then Rock Climb → Mt. Silver → Red.

### 2026-12-16 — Add missing SoulSilver walkthrough + version-aware story steps
- Added `src/main/resources/walkthroughs/pokemon-soulsilver.json` (12 chapters, shipped in `patches/soulsilver.patch`):
  same route as HeartGold except `hgss:lugia` replaces `hgss:ho_oh` (Tidal Bell, Whirl Islands path, Lugia Lv45 and
  the Master Ball).
- `HgssStoryTable` now uses `StoryInfo.soulSilver` (set for `IPGE` in `HgssReader`) to switch the Kimono Girls' reward
  to the Tidal Bell and the Bell Tower/Ho-Oh steps to `johto:whirl_islands`/`johto:lugia`, reading SoulSilver flags
  `0x104`/`0x10B`/`0x109`; HeartGold's path is unchanged. Refreshed `patches/pokemon-client-soulsilver.patch`.
- Focused tests passed (`WalkthroughCatalogTest`, `HgssStoryTableTest`); rebuilt jar and confirmed it contains
  `walkthroughs/pokemon-soulsilver.json` alongside HeartGold's.

### 2026-12-16 — SoulSilver typed "easy mode": profile + RAM reader
- Added `patches/soulsilver.patch` (`pokemon-soulsilver` profile for `IPGE`, typed agent) and
  `patches/pokemon-client-soulsilver.patch` (`HgssVersion.SOULSILVER_US = IPGE` reusing HeartGold US addresses;
  enabled text/fly map/field notices/party bag/keyboard-PC/shop/world map headers for `IPGE`).
- Verified addresses against both dumps: Europe v10 (project ROM) and USA dump have identical ARM9 (SHA1
  `bebb1673…`) and overlays; only header/logo bytes and 512 bytes of FAT file 391 differ (unused by the reader).
- `tools/build_app.sh` applies both patches; rebuilt jar; targeted tests in `/tmp/ai-plays-check` passed
  (`GameCatalogTest`, `HgssWorldFormatsTest`).
- Live boot check on port 3334: app detected `Pokémon SoulSilver (TYPED) on DeSmuME`; `get_state` returned typed
  JSON (`intro:loading`, typed actions). Test process stopped. Docs updated for the typed workflow.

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
