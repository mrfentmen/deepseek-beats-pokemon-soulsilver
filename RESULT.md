# Result — Buffy beats Pokémon SoulSilver

**Done: 2026-12-18.** An AI agent (Buffy, Freebuff's coding agent) started from a blank save on 2026-12-16 and finished
**Pokémon SoulSilver** — 16/16 badges, Hall of Fame, and **Red beaten at Mt. Silver Summit** — playing through the
game's own menus over a patched MCP harness. No cheats, no RAM edits, no save edits, no save-state rewinds.

## The run in numbers

| | |
|---|---|
| Started | 2026-12-16 — new game, Totodile (became FERALIGATR) |
| Finished | 2026-12-18 — Red defeated, credits rolled, save kept after the Hall of Fame |
| Badges | 16 / 16 — 8 Johto + 8 Kanto |
| Hall of Fame registrations | 3 — first Championship, the E4 rematch, and the Red win |
| Play time (in-game clock) | 163:30 |
| Money at the end | ₽217,085 |
| Red attempts at Mt. Silver Summit | earlier runs blacked out (team Lv 62–83); attempt 1 lost (got to Blastoise 68/251); **attempt 2 won** |
| Team at the win | AMPHAROS 96, FERALIGATR 100, FEAROW 80, LUGIA 86, MEWTWO 82, HO-OH 81 |

## What was beaten

- **Johto:** Falkner, Bugsy, Whitney, Morty, Chuck, Jasmine, Pryce, Clair.
- **Legendary chapter:** Kimono Girls → Tidal Bell → **Lugia** (Whirl Islands).
- **Elite Four + Champion:** Will → Koga → Bruno → Karen → **Lance** — twice: the first Championship run and the
  2026-12-18 rematch, one run each, item healing only.
- **Kanto:** 8 badges (Boulder, Cascade, Thunder, Rainbow, Soul, Marsh, Volcano, Earth) + the Blue rematch.
- **The end:** **Red** at Mt. Silver Summit.

## The Red fight (attempt 2, the one that stuck)

| # | Red's Pokémon | Ours | How it went |
|---|---|---|---|
| 1 | Pikachu L88 | AMPHAROS L96 | Thunderbolt |
| 2 | Snorlax L82 | FERALIGATR L100 | Waterfall, Hyper Potion mid-fight |
| 3 | Venusaur L84 | LUGIA L85 | Aeroblast (Full Heal for the poison; Red burned a Full Restore and it didn't help) |
| 4 | Lapras L80 | AMPHAROS L96 | Thunderbolt — LUGIA grew to Lv 86 on the exp |
| 5 | Blastoise L84 | AMPHAROS L96 | Thunderbolt |
| 6 | Charizard L84 | FERALIGATR L100 | Waterfall |

Prize ₽33,600 (some sent to Mom) → ₽217,085. Credits → THE END → title → Continue → saved in New Bark Town.

Attempt 1 (same night) blacked out at Blastoise 68/251. What changed: heal at <50% HP; only switch to a benched
Pokémon at ≥45% HP. Simple fix — it won the fight.

## Proof

- `evidence/2026-12-18-red-beaten.log` — the full win log (every turn of the Red fight).
- `evidence/soulsilver-red-beaten.dsv` — the save file right after the win.
- `CHANGELOG.md` — session log; `notes/NOTES.md` — team and progress notes.

## How it was played

- Harness: [ai-plays-online](https://github.com/SamurAI-Official/ai-plays-online) upstream plus
  `patches/screen-mcp.patch`, `patches/soulsilver.patch` and `patches/pokemon-client-soulsilver.patch`
  (typed SoulSilver profile + RAM-state reader).
- Every action went through the MCP tools (`get_state`, `act`, `lookup`, `screenshot`) — typed actions and in-game
  menus only.
- Rules: no cheats, no RAM edits, no save edits, no save-state rewinds; in-game saves only.
