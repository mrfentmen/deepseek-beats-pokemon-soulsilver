#!/usr/bin/env python3
"""Bounded helpers for SoulSilver: settle dialogues, walk, auto-battle. Callers set a deadline/alarm."""
import json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot

WANT_MOVES = ('Rock Throw', 'Ice Fang', 'ThunderShock', 'Thunder Shock', 'Thunderbolt', 'Discharge',
              'Crunch', 'Aqua Tail', 'Hydro Pump', 'Ice Beam', 'Waterfall', 'Surf', 'Fly', 'Strength',
              'Cut', 'Whirlpool', 'Dragon Pulse', 'Flamethrower', 'Fire Blast', 'Sludge Bomb',
              'Earthquake', 'Rock Slide', 'Aerial Ace', 'Shadow Ball', 'Psychic')
FORGET_PREF = ('Harden', 'Screech', 'Leer', 'Growl', 'Tail Whip', 'Rage', 'Bind', 'Growth',
               'Scary Face', 'Sand-Attack', 'String Shot', 'Charm', 'Tackle', 'Splash')
TYPE_CHART = {
    'Normal': {'Rock': .5, 'Steel': .5, 'Ghost': 0},
    'Fire': {'Fire': .5, 'Water': .5, 'Grass': 2, 'Ice': 2, 'Bug': 2, 'Rock': .5, 'Dragon': .5, 'Steel': 2},
    'Water': {'Fire': 2, 'Water': .5, 'Grass': .5, 'Ground': 2, 'Rock': 2, 'Dragon': .5},
    'Electric': {'Water': 2, 'Electric': .5, 'Grass': .5, 'Ground': 0, 'Flying': 2, 'Dragon': .5},
    'Grass': {'Fire': .5, 'Water': 2, 'Grass': .5, 'Poison': .5, 'Ground': 2, 'Flying': .5, 'Bug': .5, 'Rock': 2, 'Dragon': .5, 'Steel': .5},
    'Ice': {'Fire': .5, 'Water': .5, 'Grass': 2, 'Ice': .5, 'Ground': 2, 'Flying': 2, 'Dragon': 2, 'Steel': .5},
    'Fighting': {'Normal': 2, 'Ice': 2, 'Poison': .5, 'Flying': .5, 'Psychic': .5, 'Bug': .5, 'Rock': 2, 'Ghost': 0, 'Dark': 2, 'Steel': 2},
    'Poison': {'Grass': 2, 'Poison': .5, 'Ground': .5, 'Rock': .5, 'Ghost': .5, 'Steel': 0},
    'Ground': {'Fire': 2, 'Electric': 2, 'Grass': .5, 'Poison': 2, 'Flying': 0, 'Bug': .5, 'Rock': 2, 'Steel': 2},
    'Flying': {'Electric': .5, 'Grass': 2, 'Fighting': 2, 'Bug': 2, 'Rock': .5, 'Steel': .5},
    'Psychic': {'Fighting': 2, 'Poison': 2, 'Psychic': .5, 'Dark': 0, 'Steel': .5},
    'Bug': {'Fire': .5, 'Grass': 2, 'Fighting': .5, 'Poison': .5, 'Flying': .5, 'Psychic': 2, 'Ghost': .5, 'Dark': 2, 'Steel': .5},
    'Rock': {'Fire': 2, 'Ice': 2, 'Fighting': .5, 'Ground': .5, 'Flying': 2, 'Bug': 2, 'Steel': .5},
    'Ghost': {'Normal': 0, 'Psychic': 2, 'Ghost': 2, 'Dark': .5, 'Steel': .5},
    'Dragon': {'Dragon': 2, 'Steel': .5},
    'Dark': {'Fighting': .5, 'Psychic': 2, 'Ghost': 2, 'Dark': .5, 'Steel': .5},
    'Steel': {'Fire': .5, 'Water': .5, 'Electric': .5, 'Ice': 2, 'Rock': 2, 'Steel': .5},
}

def wp(d): return json.dumps({k:d.get(k) for k in ('ok','detail','error','position','screen') if d.get(k) is not None}, ensure_ascii=False)[:500]

def parse_hp(x):
    try:
        a,b = x.split('/'); return int(a), int(b)
    except Exception:
        return None, None

def mon_by_name(s, nm):
    for m in (s.get('team') or []):
        if m.get('name','').upper() == nm.upper() or str(m.get('species','')).upper() == nm.upper():
            return m
    return None

def potions(s):
    m = re.search(r'item:17 Potion x(\d+)', str((s.get('bag') or {}).get('medicine','')))
    return int(m.group(1)) if m else 0

def battlers(s):
    bs = (s.get('battle') or {}).get('battlers') or []
    return next((x for x in bs if x.get('position') == 'foe_left'), None), next((x for x in bs if x.get('position') == 'ally_left'), None)

def settle(maxn=30, log=True):
    """Advance dialogue/animations/common prompts. Stops at overworld, battle_command, or unknown prompt."""
    for _ in range(maxn):
        s = bot.state(); sc = s.get('screen') or {}; k = sc.get('kind',''); aw = sc.get('awaiting')
        if k == 'evolution':
            r = bot.act({'type':'wait','until':'change'}, 'advance evolution')
            if log: print(' EVOLVE', wp(r), flush=True)
        elif k.startswith('dialogue') or k.startswith('press_to_continue'):
            r = bot.act({'type':'advance_dialogue'}, 'advance dialogue')
            if r.get('ok') is False and 'error' in r:
                if log: print('ADV_ERR', str(r.get('error'))[:160], flush=True)
        elif k == 'yes_no':
            info = sc.get('learning') or {}
            q = str(sc.get('question',''))
            nm = str(info.get('new_move',''))
            ents = sc.get('entries') or []
            ids = [e.get('id') for e in ents]
            labels = {e.get('id'): str(e.get('label','')) for e in ents}
            if info:
                if any(want in nm for want in WANT_MOVES):
                    if log: print('WANT_MOVE', nm, 'for', info.get('name'), flush=True)
                    if 'option:forget' in ids:
                        r = bot.act({'type':'choose','entry':'option:forget'}, 'Forget a move to learn '+nm)
                        if log: print(' LEARN_FORGET', wp(r), flush=True)
                        continue
                    if 'option:yes' in ids:
                        r = bot.act({'type':'choose','entry':'option:yes'}, 'Learn '+nm)
                        if log: print(' LEARN_YES', wp(r), flush=True)
                        continue
                    return s
                if 'option:give_up' in ids:
                    r = bot.act({'type':'choose','entry':'option:give_up'}, 'Give up on new move')
                    if log: print(' SKIP give_up', wp(r), flush=True)
                elif 'option:keep' in ids and ('forget another move' in q.lower() or 'KEEP OLD MOVES' in labels.get('option:keep','')):
                    r = bot.act({'type':'choose','entry':'option:keep'}, 'Keep old moves')
                    if log: print(' SKIP keep_old', wp(r), flush=True)
                else:
                    return s
            else:
                pick = 'option:yes' if 'option:yes' in ids else ('option:no' if 'option:no' in ids else None)
                if pick:
                    r = bot.act({'type':'choose','entry':pick}, 'Answer prompt')
                    if log: print(' YESNO', pick, wp(r), flush=True)
                else:
                    return s
        elif k.startswith('move_select'):
            ents = sc.get('entries') or []
            cands = [e for e in ents if str(e.get('id','')).startswith('move:') and 'new:' not in str(e.get('label','')).lower()]
            pick = None
            for pref in FORGET_PREF:
                for e in cands:
                    if pref in str(e.get('label','')):
                        pick = e; break
                if pick: break
            if not pick and cands: pick = cands[0]
            if pick:
                r = bot.act({'type':'choose','entry':pick['id']}, 'Forget '+str(pick.get('label','')))
                if log: print(' FORGET', pick.get('label'), wp(r), flush=True)
            else:
                return s
        elif k == 'context_menu' and any('forget' in str(e.get('id','')).lower() or 'forget' in str(e.get('label','')).lower() for e in (sc.get('entries') or [])):
            ents = sc.get('entries') or []
            pick = next((e for e in ents if 'forget' in str(e.get('id','')).lower()), ents[0])
            r = bot.act({'type':'choose','entry':pick['id']}, 'Confirm forgetting move')
            if log: print(' CONFIRM_FORGET', wp(r), flush=True)
        elif aw == 'animation':
            time.sleep(0.3)
        elif sc.get('entries') and not k.startswith('battle'):
            ents = sc.get('entries') or []
            keep = next((e.get('id') for e in ents if 'keep' in str(e.get('id','')).lower() or 'keep' in str(e.get('label','')).lower()), None)
            if keep:
                r = bot.act({'type':'choose','entry':keep}, 'Keep battling')
                if log: print(' KEEP', wp(r), flush=True)
            else:
                return s
        else:
            return s
    return bot.state()

def pp_left(m):
    mm = re.search(r'(\d+)/(\d+)', m)
    return int(mm.group(1)) if mm else 0

def move_type(m):
    mm = re.search(r'\(([A-Za-z]+),', m)
    return mm.group(1).capitalize() if mm else ''

def score_move(m, ally, foe):
    if pp_left(m) <= 0: return -1
    pm = re.search(r'power (\d+)', m)
    if not pm: return 0
    power = int(pm.group(1))
    mt = move_type(m)
    atypes = [x.strip().capitalize() for x in str((ally or {}).get('types','')).split('/') if x.strip()]
    stab = 1.5 if mt in atypes else 1.0
    eff = 1.0
    for ft in [x.strip().capitalize() for x in str((foe or {}).get('types','')).split('/') if x.strip()]:
        eff *= TYPE_CHART.get(mt, {}).get(ft, 1.0)
    return power * stab * eff

def pick_move(ally, foe):
    moves = ally.get('moves') or []
    best = None
    for m in moves:
        sc = score_move(m, ally, foe)
        if sc > 0 and (best is None or sc > best[0]): best = (sc, m)
    if best: return best[1].split()[0]
    for m in moves:
        if pp_left(m) > 0: return m.split()[0]
    return None

def auto_battle(deadline, switch_to='TOTODILE', max_turns=28, heal_pct=0.42, log=True):
    """Fight wild/trainer battles until overworld or deadline. Switches active non-main mon to main for safety."""
    turns = 0
    s0 = bot.state()
    if switch_to and not mon_by_name(s0, switch_to):
        for nm in ('CROCONAW', 'FERALIGATR', 'TOTODILE'):
            if mon_by_name(s0, nm):
                switch_to = nm; break
    while turns < max_turns and time.monotonic() < deadline:
        s = bot.state(); sc = s.get('screen') or {}; k = sc.get('kind','')
        if k == 'overworld':
            return s
        if k == 'party:battle_replace_fainted':
            ents = [e for e in (sc.get('entries') or []) if e.get('selectable', True) and str(e.get('id','')).startswith('mon:')]
            def lvl(e):
                mm = re.search(r'Lv(\d+)', str(e.get('label','')))
                return (1 if 'Rocky' in str(e.get('label','')) else 0, int(mm.group(1)) if mm else 0)
            if ents:
                pick = max(ents, key=lvl)
                r = bot.act({'type':'choose','entry':pick['id']}, 'Send in '+str(pick.get('label','')))
                if log: print('  REPLACE', pick.get('label'), wp(r), flush=True)
                s = settle(20); turns += 1; continue
            return s
        if k == 'party:battle_switch':
            ents = [e for e in (sc.get('entries') or []) if e.get('selectable', True) and str(e.get('id','')).startswith('mon:')]
            pick = None
            for e in ents:
                if str(e.get('label','')).upper().startswith((switch_to or '').upper()): pick = e; break
            if not pick and ents: pick = ents[0]
            if pick:
                r = bot.act({'type':'choose','entry':pick['id']}, 'Send in '+str(pick.get('label','')))
                if log: print('  SEND', pick.get('label'), wp(r), flush=True)
                s = settle(20); continue
            return s
        if k == 'battle_command':
            b = s.get('battle') or {}
            bs = b.get('battlers') or []
            is_double = bool(b.get('double')) or str(sc.get('choosing','')).startswith('ally_') and sum(1 for x in bs if str(x.get('position','')).startswith('ally_') and (parse_hp(x.get('hp',''))[0] or 0) > 0) > 1
            if is_double:
                ch = sc.get('choosing')
                ally = next((x for x in bs if x.get('position') == ch), None)
                if not ally or (parse_hp(ally.get('hp',''))[0] or 0) <= 0:
                    ally = next((x for x in bs if str(x.get('position','')).startswith('ally_') and (parse_hp(x.get('hp',''))[0] or 0) > 0), None)
                foes = [x for x in bs if str(x.get('position','')).startswith('foe_') and (parse_hp(x.get('hp',''))[0] or 0) > 0]
                foes.sort(key=lambda x: parse_hp(x.get('hp',''))[0] or 9999)
                foe = foes[0] if foes else None
            else:
                foe, ally = battlers(s)
            if not ally:
                if log: print('NO_ALLY', flush=True)
                return s
            acur, amx = parse_hp(ally.get('hp',''))
            pct = (acur/amx) if acur is not None and amx else 1
            kind = b.get('kind')
            if log: print(f' T {ally.get("name")} {ally.get("hp")} vs {(foe or {}).get("name")} {(foe or {}).get("hp")} [{kind}]' + (' DOUBLE' if is_double else ''), flush=True)
            if (not is_double) and switch_to and ally.get('name','').upper() != switch_to.upper():
                main = mon_by_name(s, switch_to)
                if main and (mon_by_name(s, switch_to).get('hp','').split('/')[0] != '0'):
                    r = bot.act({'type':'switch','pokemon':main.get('id')}, f'Switch {ally.get("name")} out for {switch_to}')
                    if log: print('  SWITCH', wp(r), flush=True)
                    s = settle(20); turns += 1; continue
            if pct <= heal_pct and potions(s) > 0 and ally.get('name','').upper() == (switch_to or '').upper():
                r = bot.act({'type':'use_item','item':'item:17','target':ally.get('id')}, 'Potion main')
                if log: print('  POTION', wp(r), flush=True)
                s = settle(20); turns += 1; continue
            mv = pick_move(ally, foe)
            if not mv:
                if log: print('NO_MOVE', json.dumps(ally, ensure_ascii=False)[:500], flush=True)
                return s
            atk = {'type':'attack','move':mv}
            if is_double and foe: atk['target'] = foe.get('position')
            r = bot.act(atk, f'Attack {mv}' + (f' {foe.get("position")}' if is_double and foe else ''))
            if log: print('  ATK', mv, '->', ' / '.join((r.get('messages_since_last_call') or [])[-4:])[:300], flush=True)
            if r.get('ok') is False and 'error' in r:
                if log: print('  ATK_ERR', json.dumps(r.get('error'), ensure_ascii=False)[:400], flush=True)
                return bot.state()
            s = settle(28); turns += 1; continue
        if k.startswith('dialogue') or k.startswith('press_to_continue') or (s.get('screen') or {}).get('awaiting') == 'animation':
            s = settle(20); continue
        # unknown prompt: return for caller
        return s
    return bot.state()

def go_map(target, deadline, avoid=True, switch_to='TOTODILE', max_attempts=8, log=True):
    """Walk to a target (map/warp/person) with bounded retries, auto-battling interruptions."""
    tries = 0
    while tries < max_attempts and time.monotonic() < deadline:
        tries += 1
        a = {'type':'go_to','target':target}
        if avoid: a['avoid_tall_grass'] = True
        r = bot.act(a, f'Go to {target}')
        if log: print('GO', target, wp(r), flush=True)
        err = r.get('error') if isinstance(r.get('error'), dict) else {}
        if r.get('ok') is False and err.get('code') != 'INTERRUPTED':
            return bot.state()
        s = settle(28)
        k = (s.get('screen') or {}).get('kind','')
        if k == 'battle_command':
            s = auto_battle(deadline, switch_to=switch_to)
            k = (s.get('screen') or {}).get('kind','')
            if k == 'overworld': return s
            return s
        if k == 'overworld':
            if r.get('ok'):
                return s
            # interrupted (sight/scene) but now overworld: retry unless no time
            if time.monotonic() >= deadline: return s
            continue
        return s
    return bot.state()

def save(log=True):
    s = bot.state()
    if (s.get('screen') or {}).get('kind') != 'overworld':
        if log: print('SAVE_SKIP screen', (s.get('screen') or {}).get('kind'), flush=True)
        return s
    r = bot.act({'type':'save_game'}, 'Save progress')
    if log: print('SAVE', wp(r), flush=True)
    return bot.state()

def summary(s=None):
    s = s or bot.state()
    print('POS', json.dumps(s.get('position'), ensure_ascii=False), 'SCREEN', (s.get('screen') or {}).get('kind'), flush=True)
    print('TEAM', json.dumps([(m.get('name'), m.get('level'), m.get('hp')) for m in (s.get('team') or [])], ensure_ascii=False), flush=True)
    print('BAG', json.dumps(s.get('bag'))[:500], 'MONEY', s.get('money'), 'BADGES', s.get('badges'), flush=True)
