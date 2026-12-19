# Pokémon SoulSilver — Game Info & Mechanics

Facts the agent needs before and during a run: ROM identity, controls, saving, HMs/TMs, key items, shops,
version differences, boss teams, obedience, gotchas and sources.
Verified 2026-12-16 against Bulbapedia walkthrough Parts 1–16, Serebii TM/HM + Gym pages, Pokémon Database,
Bulbapedia (Version-exclusive Pokémon, Exp. Share).

## 1. ROM and version

- File: `rom/soulsilver.nds` — Pokémon SoulSilver (Europe, v10, English release, No-Intro name
  "4840 - Pokemon - SoulSilver Version (v10) (E)").
- ROM header: title `POKEMON SS`, game code `IPGE`, 134,217,728 bytes (128 MiB),
  sha256 `94ad298c32bbcc623d042ca20f46cfcaa399a8e814260cc5645dfe5f4c167c17`.
- Generation IV game, Johto + Kanto (Kanto is post-game). Remake of Gold/Silver with following Pokémon,
  Gen 4 battle mechanics (physical/special split by move), Apricorns/Kurt balls, Pokéathlon, Voltorb Flip,
  Safari Zone, 4th-gen evolutions (e.g., Gliscor, Mamoswine, Magnezone, Tangrowth, Yanmega).
- **Harness:** ai-plays-online now has the `pokemon-soulsilver` typed profile and a SoulSilver `IPGE` address table in pokemon-client (same main-binary addresses as HeartGold US, from the pret `soulsilver.us` xMAP). `get_state` gives decoded screen/menus/dialogue/battle, team, position + text map, recent events and valid typed actions; `act` runs a typed action (raw press fallback), `lookup` gives game data, `screenshot` gives both screens.

## 2. Controls & UI (DS + touch)

- D-pad: walk one tile / move cursor. A: confirm, talk, advance text. B: cancel, back out, hold for Running Shoes.
- START: pause menu (Bag, Pokémon, Pokégear, Save, Options, Trainer Card). X/Y/L/R: shortcuts / registered item.
- Touch screen in HGSS shows buttons: **Bag, Trainer Card, Save, Options** (plus Pokégear, Running Shoes toggle
  after you get them). Touch also advances dialogue and taps menu items.
- Running Shoes: from Guide Gent in Cherrygrove; hold B or toggle the sprint/running-shoes button on the touch screen.
- Following Pokémon: your lead walks behind you; talk to it for flavor. Lead Pokémon's sprite is how you see
  friendliness events (e.g. Route 27 house gift).
- **Saving:** START → SAVE → confirm YES (or touch SAVE on the bottom screen). Wait until "Saving..."/saving
  animation is gone before closing. The app writes the in-game save under `~/.ai-plays-online/saves/`
  (White used `white.dsv`; check the filename after first save).
- Dialogue: one `press_a` per `act` call. Menus: `press_a` confirm, `press_b` cancel, `hold_up/down/left/right`
  moves the cursor or walks. Touch works for bottom-screen buttons (FIGHT, moves, BAG, RUN, SAVE).
- Catching: battle → BAG → Poké Ball → target. Weaken + status (Sleep/Paralysis) helps. Ghost types can't be
  hit by Normal/Fighting; use Dark/Ghost/Ground/Psychic.

## 3. Healing, money and free stuff

- Pokémon Centers heal to full and are free; heal and save every time you reach one. PCs are also in major gates
  and some houses (Lake of Rage house, Route 26 rest stop heals without PC, Indigo Plateau lower level).
- **No Pokémon Center in New Bark Town** — heal before leaving east to Route 27/League.
- Mom (after returning from Mr. Pokémon / during the lab scene): she can **save your money** (25% of battle
  winnings); blacking out loses only unsaved money. Say yes if offered.
- Poké Marts: standard Potions, Poké Balls, Repels, Antidotes, etc. Prices are fixed.
- Goldenrod Dept. Store: 2F Great Balls/Super Potions; 3F battle items; 4F vitamins; 5F TMs + trade;
  6F rooftop vending machines (drinks) + daily raffle; B1F items (Ultra Ball, Burn Heal, Ether) behind crates.
- Goldenrod Tunnel: bargain shop (Monday 4–9 AM only), Pokémon Salon (friendship), herbal shop (weekends, bitter
  medicine lowers friendship).
- Money/grinding tip: battling all trainers on routes is the main income; do not waste money on repels early.
- **Moomoo Milk** at Moomoo Farm (Route 39): 500 each after healing the sick Miltank with 7 Oran Berries.
- Kurt (Azalea) crafts Apricorn Balls (1 day per batch); give all Apricorns of one colour at a time.

## 4. Mechanics & systems

- **Gen 4 physical/special split:** each move is physical or special on its own. Status moves don't follow types.
- **TMs are single-use** in Gen 4 (they break after use). **HMs are reusable** and cannot be forgotten except
  by the Move Deleter in Blackthorn City (south house).
- **Obedience:** your own caught Pokémon never disobey. Traded Pokémon obey only up to a level cap set by badges:
  Zephyr 20, Hive 30, Plain 40, Fog 50, Storm 60, Mineral 70, Glacier 80, Rising 100. (Traded Pokémon earn
  1.5× EXP.) Keep the traded Machop under the cap or wait for badges.
- **Badge field unlocks (HGSS):**
  - Zephyr (Falkner): TM70 Flash usable (Sprout Tower reward; "lights up caves"); HM06 Rock Smash usable.
  - Hive (Bugsy): HM01 **Cut** usable.
  - Plain (Whitney): HM04 **Strength** usable.
  - Fog (Morty): HM03 **Surf** usable.
  - Storm (Chuck): HM02 **Fly** usable.
  - Mineral (Jasmine): (no Johto field move needed for the main route; TM23).
  - Glacier (Pryce): HM05 **Whirlpool** usable.
  - Rising (Clair): HM07 **Waterfall** usable.
- **Day/night:** DS clock (emulator uses host time). Some wild Pokémon are time-specific (Hoothoot/Ledyba night/morning,
  etc.). Do not rely on time-specific catches for the core plan.
- **Friendship:** needed for Eevee → Espeon/Umbreon, and for Dowsing? No — friendship for Eevee evolution, Soothe Bell
  boosts it, vitamins/level-ups/grooming in Goldenrod Tunnel raise it. Espeon = level up with high friendship during
  **day**; Umbreon = high friendship at **night**.
- **Held items / trading:** trade evolutions impossible without a second game, so Machop → Machoke is our Fighting
  mon (Machoke is fine). Red Gyarados, Lapras, Shuckle, Eevee, Dratini, Shuckle etc. are one-per-game gifts/statics.
- **Apricorns:** 7 colours; Kurt turns them into Fast/Lure/Heavy/Level/Love/Moon/Friend Balls. Apricorn trees
  respawn daily; need Apricorn Box (Route 30 southern house).
- **Berry Pots** (Route 36, from Floria): portable berry planter.
- **Headbutt:** tutor in Ilex Forest (after Cut) teaches it; headbutt trees shake out wild Pokémon (Heracross
  in Azalea/Route 33, 42, 44 trees, etc. — optional).
- **Bug-Catching Contest:** National Park, Tues/Thurs/Sat (in-game day); optional.
- **Pokéathlon Dome:** north of National Park gate; minigames + Athlete points shop; optional, Whitney gives a Jersey.
- **Goldenrod Game Corner:** Voltorb Flip only (no slots); earn Coins, Coin Case from Mr. Game. Prizes include
  TM13 Ice Beam & TM24 Thunderbolt for 10,000 Coins each (grindy, optional) and TMs/held items.
- **Safari Zone:** opens after curing Amphy (Baoba calls); entrance west of Cianwood (Cliff Edge Gate → Routes 47/48).
  Optional side area; not needed for League.
- **Whirl Islands** (Route 41): needs Surf + Whirlpool; Strength for some boulders, Flash recommended (dark).
  Enter the **northeast island** for Lugia (see walkthrough).
- **Roaming beasts:** after the Burned Tower event, Raikou and Entei roam Johto (flee on sight). Not required for
  the League; do not waste time chasing them. Suicune appears at Cianwood beach → Route 42 → later story.

## 5. Version differences — SoulSilver exclusives

Wild/gift/fossil Pokémon exclusive to **SoulSilver** (vs HeartGold), international versions:
- **SoulSilver only:** Vulpix / Ninetales, Meowth / Persian, Kabuto / Kabutops (fossil), Ledyba / Ledian,
  Teddiursa / Ursaring, Delibird, Skarmory, Mawile, Gulpin / Swalot, Lileep / Cradily (fossil),
  Latios (event-only Enigma Stone), Groudon (post-game), Weedle line (wild; also in Bug-Catching Contest in both).
- **HeartGold only (NOT available wild in SS):** Growlithe/Arcanine, Mankey/Primeape, Omanyte/Omastar, Spinarak/Ariados,
  Gligar/Gliscor, Mantine/Mantyke, Phanpy/Donphan, Sableye, Baltoy/Claydol, Anorith/Armaldo, Latias (event), Kyogre,
  Caterpie line (Bug-Catching Contest has both).
- **Legendary story:** SoulSilver main story = **Lugia Lv 45** in the Whirl Islands (Silver Wing from Radio Tower
  Director + Tidal Bell from Kimono Girls). Ho-Oh is **post-game** in SoulSilver (Rainbow Wing). HeartGold's
  Bell Tower Ho-Oh / Clear Bell event does **not** happen in SoulSilver — skip Bell Tower.
- Gyms, Elite Four, Champion, rival teams and routes are otherwise the same as HeartGold.

## 6. Badges, gyms, TMs, obedience

| # | Leader | City | Badge | Team (Lv) | TM prize | Field unlock / obedience |
|---|---|---|---|---|---|---|
| 1 | Falkner (Flying) | Violet | Zephyr | Pidgey 9, Pidgeotto 13 | TM51 Roost | Flash usable; Rock Smash usable; obey ≤20 |
| 2 | Bugsy (Bug) | Azalea | Hive | Metapod 15, Kakuna 15, Scyther 17 | TM89 U-turn | Cut usable; obey ≤30 |
| 3 | Whitney (Normal) | Goldenrod | Plain | Clefairy 17, Miltank 19 | TM45 Attract | Strength usable; obey ≤40 |
| 4 | Morty (Ghost) | Ecruteak | Fog | Gastly 21, Haunter 21, Haunter 23, Gengar 25 | TM30 Shadow Ball | Surf usable; obey ≤50 |
| 5 | Chuck (Fighting) | Cianwood | Storm | Primeape 29, Poliwrath 31 | TM01 Focus Punch | Fly usable; obey ≤60 |
| 6 | Jasmine (Steel) | Olivine | Mineral | Magnemite 30, Magnemite 30, Steelix 35 | TM23 Iron Tail | obey ≤70 |
| 7 | Pryce (Ice) | Mahogany | Glacier | Seel 30, Dewgong 32, Piloswine 34 | TM07 Hail | Whirlpool usable; obey ≤80 |
| 8 | Clair (Dragon) | Blackthorn | Rising | Dragonair 38, Dragonair 38, Gyarados 38, Kingdra 41 | TM59 Dragon Pulse | Waterfall usable; obey ≤100 |

Gym locks to remember:
- **Goldenrod Gym is locked** until you get the **Radio Card** from the Radio Tower 1F promo quiz.
- **Ecruteak Gym is locked** until you find Morty in the Burned Tower (rival battle 3 / beast cutscene).
- **Mahogany Gym** opens only after the Team Rocket HQ is cleared (Electrode generator).
- **Blackthorn Gym** awards the badge only after the Dragon's Den shrine quiz (Clair withholds it).

## 7. HMs — where and when

| HM | Move | Where | Requirement / notes |
|---|---|---|---|
| HM01 | Cut | Ilex Forest — charcoal-maker's apprentice after returning both Farfetch'd | usable with Hive Badge; single-use TMs, reusable HM |
| HM02 | Fly | Cianwood City — Chuck's wife after beating Chuck | usable with Storm Badge |
| HM03 | Surf | Ecruteak Dance Theater — gentleman after beating the Rocket Grunt | usable with Fog Badge |
| HM04 | Strength | Route 42 — Hiker at Mt. Mortar west entrance | usable with Plain Badge |
| HM05 | Whirlpool | Team Rocket HQ (Mahogany) — Lance after disabling the generator | usable with Glacier Badge |
| HM06 | Rock Smash | Route 36 — hiker east of the Sudowoodo tree (after clearing it) | usable with Zephyr Badge |
| HM07 | Waterfall | Ice Path 1F northwest area — east edge of the third ice patch ("clumsy traveler" lets you keep it) | usable with Rising Badge |
| HM08 | Rock Climb | Post-game only: Pallet Town, Prof. Oak after 16 badges | not needed pre-League |

## 8. TMs worth knowing (location)

- **TM70 Flash** — Sprout Tower 3F, Elder Li (beat him). Usable after Zephyr Badge. Also Goldenrod Dept. Store 1000₽.
- **TM51 Roost** — Violet Gym (Falkner). Great healing move for Fearow.
- **TM89 U-turn** — Azalea Gym (Bugsy).
- **TM45 Attract** — Goldenrod Gym (Whitney). (Miltank uses it on you too.)
- **TM30 Shadow Ball** — Ecruteak Gym (Morty). Good for Espeon/Gengar-types.
- **TM01 Focus Punch** — Cianwood Gym (Chuck). Gimmicky (fails if hit while charging).
- **TM23 Iron Tail** — Olivine Gym (Jasmine). Low accuracy.
- **TM07 Hail** — Mahogany Gym (Pryce). Skip.
- **TM59 Dragon Pulse** — Blackthorn Gym (Clair). Good special Dragon move (Espeon? no, only Dragon-types / Ampharos? Dragon Pulse can be taught to many special attackers; check party compatibility).
- **TM52 Focus Blast** — Goldenrod Dept. Store 5F (special Fighting; useful for special attackers).
- **TM79 Dark Pulse** — Victory Road (before the exit, behind a Strength boulder).
- **TM40 Aerial Ace** — Mt. Mortar (optional, needs Surf/Strength route; Fearow gets it by level).
- **TM13 Ice Beam / TM24 Thunderbolt** — Goldenrod Game Corner, 10,000 Coins each (Voltorb Flip grind; optional —
  Lapras learns Ice Beam by level, Ampharos learns Thunderbolt by TM? no, by level? Ampharos gets Discharge/Thunder via level; export from Game Corner is optional).
- **TM54 False Swipe** — Blackthorn (gift, optional).

## 9. Key items & gifts timeline

- Start: Bag, Trainer Card (Mom), Pokégear (Mom), Running Shoes + Map Card (Guide Gent, Cherrygrove).
- Route 30 southern house: **Apricorn Box**. Mr. Pokémon house: **Mystery Egg**; Prof. Oak: **Pokédex**.
- New Bark Town: rival named by you; Mom's money-saving; catching demo → **5 Poké Balls** (Route 29).
- Route 31 gate: Vs. Recorder (Lyra/Ethan).
- Violet City: trade Bellsprout → **Onix "Rocky"** (house SW of PC); Sprout Tower → TM70 Flash; Violet Gym →
  **Zephyr Badge**; aide at Violet Poké Mart → **Mystery Egg** (hatches into **Togepi** with high friendship).
  Primo (PC, optional phrases) gives PC wallpapers/eggs.
- Route 32 Pokémon Center: Fisherman gives **Old Rod**.
- Azalea Town: Kurt (after Slowpoke Well) gives **Fast Ball**, crafts Apricorn Balls; Charcoal Kiln gives
  **Charcoal** (after Farfetch'd).
- Ilex Forest: **HM01 Cut**; Headbutt tutor.
- Goldenrod City: Dept. Store 5F trade Drowzee → **Machop "Dickson"**; Radio Tower 1F quiz → **Radio Card**
  (required for Goldenrod Gym); Bike Shop → free **Bicycle**; Flower Shop → **SquirtBottle**;
  Game Corner → Coin Case (Voltorb Flip); Bill's house → **Eevee Lv 5** (after meeting Bill at Ecruteak PC).
- Route 35 gate guard: **Kenya** the Spearow holding Mail (deliver to sleeping man near pond on Route 31;
  return to guard for HP Up).
- Route 36: SquirtBottle on Sudowoodo → **Berry Pots** + 3 Oran + 3 Pecha; hiker → **HM06 Rock Smash**.
- Ecruteak: SW house → **Dowsing MCHN**; Dance Theater → **HM03 Surf**; Burned Tower → rival 3 + beasts flee;
  Morty → Fog Badge; Bill at PC.
- Route 39 Moomoo Farm: feed sick Miltank 7 Oran Berries → **Seal Case** + seals; Moomoo Milk 500₽ each.
- Olivine: **Good Rod** (house south of Gym); trade Krabby (fish with Good Rod) → **Voltorb** (NE house west of pair);
  Lighthouse → **SecretPotion** quest.
- Cianwood: Pharmacy → **SecretPotion** (and herbal meds); SW house → **Shuckle**; Chuck → Storm Badge +
  **HM02 Fly** (from Chuck's wife); Eusine battle at north beach.
- Olivine: cure Amphy → Baoba calls (Safari Zone open); Jasmine → Mineral Badge.
- Route 42: Hiker → **HM04 Strength**; Mt. Mortar optional (needs Surf/Strength/Waterfall).
- Lake of Rage: **Red Gyarados Lv 30** (battle, catch or defeat) → **Red Scale** → trade to Mr. Pokémon (Route 30)
  for **Exp. Share**. Lance investigates.
- Rocket HQ (Mahogany): Petrel, passwords, **HM05 Whirlpool** from Lance, Electrode generator.
- Mahogany Gym: Pryce → Glacier Badge; Elm calls → Goldenrod.
- Goldenrod Radio Tower takeover: disguise in Tunnel photo booth → Petrel (imposter Director) → Underground
  Warehouse (rival 4, shutter puzzle) → **Card Key** from Director → Proton → Ariana → Archer →
  **Silver Wing** from Director. Optional: DJ Mary → BrightPowder.
- Ice Path: **HM07 Waterfall** (1F NW, east edge of third ice patch).
- Blackthorn: east house trade female Dragonair → **Dodrio** (optional); south house Move Deleter + Move Tutors
  (Grandma Wilma teaches Dragon-type Draco Meteor to a happy Dragon; old man teaches starter ultimate moves:
  Blast Burn/Hydro Cannon/Frenzy Plant to a happy fully-evolved starter); Gym → Clair; Dragon's Den shrine quiz →
  **Rising Badge** + TM59 Dragon Pulse; elder's gift Dratini (≤5 party; **ExtremeSpeed** if all quiz answers correct,
  else Dragon Breath) — optional.
- Elm's lab after 8 badges: **Master Ball** (use on Lugia).
- Ecruteak Dance Theater after 8 badges: beat 5 Kimono Girls → **Tidal Bell** (SS).
- Whirl Islands NE island: **Lugia Lv 45** (Master Ball).
- Route 27 east of Tohjo Falls house: item if lead Pokémon is happy enough.
- Route 26: rest-stop house heals full; Week Siblings house (optional type items).
- Indigo Plateau: Pokémon Center + Poké Mart (buy Full Restores, Revives, Full Heals, Max Repels).

## 10. Elite Four & Champion (prepare before entering — no healing between battles)

| Trainer | Team (Lv) | Type / weaknesses | Plan |
|---|---|---|---|
| Will | Xatu 40, Jynx 41, Exeggutor 41, Slowbro 41, Xatu 42 | Psychic (+ Ice/Grass/Water/Flying) | Ampharos Thunderbolt (Xatu/Slowbro), Feraligatr Crunch (Jynx, Slowbro, Exeggutor), Fearow Aerial Ace, Lapras Ice Beam (Exeggutor/Xatu) |
| Koga | Ariados 40, Venomoth 41, Muk 42, Forretress 43, Crobat 44 | Poison (+ Bug/Steel/Flying) | Espeon Psychic (Ariados, Venomoth, Muk, Crobat), Ampharos Thunderbolt (Crobat, Forretress? Electric neutral on Steel/Bug), Fire vs Forretress. Watch Toxic/Double Team |
| Bruno | Hitmontop 42, Hitmonlee 42, Hitmonchan 42, Onix 43, Machamp 46 | Fighting (+ Rock/Ground) | Espeon Psychic (all), Fearow Aerial Ace, Feraligatr Surf (Onix), Lapras Surf/Ice Beam |
| Karen | Umbreon 42, Vileplume 42, Murkrow 44, Gengar 45, Houndoom 47 | Dark (+ Grass/Poison/Flying/Ghost/Fire) | Machoke Fighting moves (Umbreon, Houndoom), Fearow Aerial Ace (Vileplume), Ampharos Thunderbolt (Murkrow), Feraligatr Crunch/Bite (Gengar), Lapras Surf (Houndoom); **do not send Espeon into Umbreon/Houndoom** (Psychic does nothing to Dark) |
| Champion Lance | Gyarados 44, Dragonite 49, Dragonite 49, Aerodactyl 48, Charizard 48, Dragonite 50 | Dragon/Flying + Water/Flying/Rock/Fire | **Ampharos Thunderbolt for Gyarados**; **Lapras Ice Beam and Feraligatr Ice Fang** for the three Dragonites; Feraligatr Surf/Lapras Surf for Aerodactyl & Charizard; bring full healing items; Ice moves are 4× on Dragonite |

Note: Elite Four team levels match Pokémon Database (Xatu 40/42, Kingdra etc. as listed). Champion Lance's
Gyarados is Lv 44, Dragonites 49/49/50, Aerodactyl 48, Charizard 48.

## 11. Rival "Silver" (our route: player chose Totodile → rival has Chikorita line)

| Battle | Where | Team (Lv) |
|---|---|---|
| 1 | Cherrygrove City (east side ambush) | Chikorita 5 |
| 2 | Azalea Town (west side, after Bugsy) | Gastly 14, Zubat 16, Bayleef 18 |
| 3 | Burned Tower 1F (before ladder) | Gastly 20, Zubat 20, Magnemite 18, Bayleef 22 |
| 4 | Goldenrod Underground (B2F Warehouse) | Golbat 32, Magnemite 30, Haunter 32, Sneasel 34, Meganium 34 |
| 5 | Victory Road (before exit) | Sneasel 36, Golbat 38, Magneton 37, Kadabra 37, Haunter 37, Meganium 40 |

Post-game rematches (Mt. Moon, Indigo Plateau) are not needed.

## 12. Gotchas / missables / don'ts

- **TMs are single-use** — do not waste TM51 Roost/Focus Blast/Ice Beam on the wrong mon; HMs reusable.
- **HM07 Waterfall** is in Ice Path 1F NW, east edge of the third ice patch; grab it on the first pass (you need
  it later for Tohjo Falls and Waterfall use).
- **HM05 Whirlpool** comes from Lance inside Rocket HQ (after the Electrode generator). Without it you cannot
  finish Dragon's Den (badge withheld) or Lugia. Do not leave HQ before talking to Lance.
- **Goldenrod Gym** needs the **Radio Card** (Radio Tower 1F promo quiz) first.
- **Whitney's Miltank:** Rollout + Milk Drink + Attract. Bring the traded **Machop** (Goldenrod Dept. Store 5F,
  for a Drowzee) or Onix; switch to a Fighting-type when Rollout starts. After winning, talk to Lass Cathy, then
  talk to Whitney again to actually receive the badge.
- **Morty's Gym:** stepping off the invisible bridge returns you to the entrance; follow the line of sight of the
  Gym Trainers. Normal/Fighting moves cannot hit Ghosts — use Bite/Crunch (Totodile) or Onix's Rock Throw.
- **Chuck's Gym:** you must press the **red button** at the top-west platform (reachable from the east side bridge)
  to stop the waterfall before you can talk to Chuck. Focus Punch fails if the user is hit while charging.
- **Pryce's Gym** is a three-room sliding-ice puzzle — follow `docs/WALKTHROUGH.md` Stage 4 step by step.
- **Clair's** badge is withheld until you enter the Dragon's Den shrine behind the Gym and answer the elder's quiz
  (Surf + Whirlpool). The quiz cannot be failed; caring answers give the later Dratini ExtremeSpeed.
- **SoulSilver legendary order:** after 8 badges → Elm lab (Master Ball) → Kimono Girls at Ecruteak Dance Theater
  → Tidal Bell → Whirl Islands NE island → Lugia Lv 45. You already have Silver Wing from the Radio Tower Director.
  Do not go to Bell Tower for Ho-Oh (post-game in SS).
- **Kimono Girls:** five consecutive battles, no Pokémon Center between. Heal + save first, stock Hyper Potions,
  Revives, Full Heals/Paralyze Heals. Each sister uses Eeveelutions (~Lv 36–38).
- **Lugia:** use the Master Ball; it is the intended use. Bring an Escape Rope to leave the Whirl Islands quickly.
- **Whirl Islands** need Surf + Whirlpool (usable after Fog/Glacier Badges; we get Whirlpool at Mahogany HQ) and
  Strength for boulders; Flash helps visibility. Enter from the **northeast island** (Route 41, east of Cianwood's route).
- **No Pokémon Center in New Bark Town:** heal before New Bark → Route 27 → Victory Road. The Route 26 rest stop
  heals you to full before the Reception Gate.
- **Elite Four gauntlet:** heal at Indigo Plateau, save, buy healing/Revive/Full Heal/Max Repel. No PC/healing
  between battles; using items in battle is allowed. If you lose, you're sent back to the last Pokémon Center.
- **Do not** wander into optional caves early (Dark Cave needs Flash/Rock Smash/Surf; Mt. Mortar needs Surf/Strength/
  Waterfall; Ruins of Alph optional; Safari Zone optional). They waste steps — the walkthrough marks optional bits.
- **Traded Pokémon disobedience:** Machop (and any trade) obey only up to badge caps (see §4). Level it alongside
  your badges.
- **Apricorn Box/Berry Pots/Pokégear:** Pick up the Apricorn Box on Route 30 (south house) if you want Kurt balls;
  optional for the core run.

## 13. Sources

- Bulbapedia — Walkthrough: Pokémon HeartGold and SoulSilver, Parts 1–16 (index:
  https://bulbapedia.bulbagarden.net/wiki/Walkthrough:Pok%C3%A9mon_HeartGold_and_SoulSilver )
- Serebii — TMs & HMs (locations): https://www.serebii.net/heartgoldsoulsilver/tmhm.shtml
- Serebii — Gym Leaders (teams, badge unlocks, TM prizes): https://www.serebii.net/heartgoldsoulsilver/gym.shtml
- Pokémon Database — Gym Leaders & Elite Four (teams/levels): https://pokemondb.net/heartgold-soulsilver/gymleaders-elitefour
- Bulbapedia — Version-exclusive Pokémon (SoulSilver list): https://bulbapedia.bulbagarden.net/wiki/Version-exclusive_Pok%C3%A9mon
- Bulbapedia — Exp. Share: https://bulbapedia.bulbagarden.net/wiki/Exp._Share
