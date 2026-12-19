#!/usr/bin/env python3
import json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ss_play

def state():
    return ss_play.state()

def act(a, why='play'):
    try:
        return ss_play.act(a, why)
    except Exception as e:
        return {'ok': False, 'error': str(e)}

def summary(s=None, maxlen=5000):
    s = s or state()
    out = {}
    for k in ('screen', 'position', 'bag', 'team', 'money', 'badges', 'play_time',
              'field', 'message', 'event', 'prompt', 'people', 'people_off_screen', 'exits',
              'items', 'objects', 'blocked_by'):
        if s.get(k) not in (None, [], {}, ''):
            out[k] = s[k]
    return json.dumps(out, ensure_ascii=False, indent=1)[:maxlen]

def advance_all(maxn=60):
    """Advance dialogue/animation until a decision or overworld. Returns final state."""
    for i in range(maxn):
        s = state(); scr = s.get('screen', {}); k = scr.get('kind', '')
        if k.startswith('dialogue') or k.startswith('press_to_continue'):
            r = act({'type': 'advance_dialogue'}, 'advance dialogue')
            if not r.get('ok', False) and 'error' in r:
                return state(), r
        elif scr.get('awaiting') == 'animation':
            time.sleep(0.6)
        else:
            return s, None
    return state(), {'ok': False, 'error': 'advance_all max'}

def show(s=None):
    s = s or state()
    print(summary(s))

def go(target, why='go'):
    r = act({'type': 'go_to', 'target': target}, why)
    print(json.dumps({k: r.get(k) for k in ('ok','detail','error','messages_since_last_call','position','screen') if r.get(k) is not None}, ensure_ascii=False)[:2500])
    return r

def interact(target, why='interact'):
    r = act({'type': 'interact', 'target': target}, why)
    print(json.dumps({k: r.get(k) for k in ('ok','detail','error','messages_since_last_call','screen','position') if r.get(k) is not None}, ensure_ascii=False)[:2500])
    return r

def choose(entry, why='choose'):
    r = act({'type': 'choose', 'entry': entry}, why)
    print(json.dumps({k: r.get(k) for k in ('ok','detail','error','messages_since_last_call','screen','position') if r.get(k) is not None}, ensure_ascii=False)[:2500])
    return r

def autoscene(maxn=60):
    s, r = advance_all(maxn)
    if r: print('ADVANCE_ERR', json.dumps(r, ensure_ascii=False)[:1500])
    show(s)
    return s

def best_move_from_state(s):
    """Return (move_id, label, power) for active battler's best damaging move."""
    b = s.get('battle') or {}
    battlers = b.get('battlers') or []
    active = None
    for bt in battlers:
        if bt.get('position') == 'ally_left':
            active = bt; break
    if active is None:
        active = next((bt for bt in battlers if str(bt.get('position','')).startswith('ally')), None)
    if not active:
        return None
    best = None
    for m in active.get('moves', []):
        mid = m.split()[0]
        mm = re.search(r'power\s+(\d+)', m)
        power = int(mm.group(1)) if mm else 0
        if power > 0:
            pp = re.search(r'(\d+)/(\d+)$', m)
            if pp and int(pp.group(1)) == 0:
                continue
            if best is None or power > best[2]:
                best = (mid, m, power)
    return best

def auto_battle(max_turns=40, run_if_low=True, verbose=True):
    """Fight a battle using strongest damaging move until overworld or non-battle decision."""
    turns = 0
    while turns < max_turns:
        s = state(); scr = s.get('screen', {}); k = scr.get('kind', '')
        if k == 'battle_command':
            b = s.get('battle') or {}
            kind = b.get('kind')
            # active hp check
            battlers = b.get('battlers', [])
            active = next((x for x in battlers if x.get('position')=='ally_left'), None)
            hp_txt = active.get('hp','') if active else ''
            low = False
            if active and hp_txt and '/' in hp_txt:
                try:
                    a,bv = hp_txt.split('/'); low = int(a) <= max(1, int(bv)//4)
                except Exception: pass
            if run_if_low and low and kind == 'wild':
                # use a Potion if we have one, else run
                bag = s.get('bag') or {}
                if 'Potion x' in json.dumps(bag):
                    item = 'item:17' if 'item:17' in json.dumps(bag) else None
                    if item:
                        r = act({'type':'use_item','item':item,'target':active.get('id')} , 'heal active')
                        if verbose: print('HEAL', json.dumps(r,ensure_ascii=False)[:600])
                        turns += 1; continue
                r = act({'type':'run'}, 'run from wild')
                if verbose: print('RUN', json.dumps(r,ensure_ascii=False)[:800])
                turns += 1; continue
            bm = best_move_from_state(s)
            if not bm:
                # try first move listed
                if active and active.get('moves'):
                    bm = (active['moves'][0].split()[0], active['moves'][0], 0)
                else:
                    if verbose: print('NO_MOVE', json.dumps(b,ensure_ascii=False)[:1200]); return s
            r = act({'type':'attack','move':bm[0]}, 'attack')
            turns += 1
            if verbose:
                msgs = r.get('messages_since_last_call') or []
                print('TURN', turns, bm[0], '|', ' / '.join(msgs[-4:])[:300])
            if not r.get('ok', True) and 'error' in r:
                print('BATTLE_ERR', json.dumps(r,ensure_ascii=False)[:1200]); return state()
            continue
        elif k.startswith('dialogue') or k.startswith('press_to_continue'):
            r = act({'type':'advance_dialogue'}, 'advance')
            if not r.get('ok', False) and 'error' in r:
                print('DIALOG_ERR', json.dumps(r,ensure_ascii=False)[:1200]); return state()
        elif scr.get('awaiting') == 'animation':
            time.sleep(0.5)
        else:
            return s
    return state()

def travel(target, why='travel', avoid_tall_grass=False, max_battles=20, extra=None):
    """go_to target, auto-fighting wilds / advancing scenes, retry until target reached."""
    for attempt in range(max_battles+3):
        a = {'type':'go_to','target':target}
        if avoid_tall_grass: a['avoid_tall_grass'] = True
        if extra: a.update(extra)
        r = act(a, why)
        ok = r.get('ok', False)
        scr = r.get('screen', {}) or {}
        k = scr.get('kind','')
        if not ok:
            err = r.get('error')
            if isinstance(err, dict):
                print('TRAVEL_INTERRUPT', err.get('code'), (err.get('message') or '')[:300])
            else:
                print('TRAVEL_ERR', str(err)[:300])
        # advance any dialogue/menu until decision
        s = state(); k = s.get('screen',{}).get('kind','')
        if k == 'battle_command':
            auto_battle(verbose=True)
            continue
        if k.startswith('dialogue') or k.startswith('press_to_continue'):
            s, e = advance_all(30)
            if e: print('ADV_ERR', json.dumps(e,ensure_ascii=False)[:800])
        s = state(); pos = s.get('position') or {}
        print('AT', pos.get('map'), pos.get('x'), pos.get('y'), 'screen', s.get('screen',{}).get('kind'))
        if s.get('screen',{}).get('kind') != 'overworld':
            return s
        # if target looks like a map name and we're there, stop
        if isinstance(target, str) and target in str(pos.get('map','')):
            return s
        # if go_to succeeded cleanly and target was warp/person/item/sign/exit/etc., likely done
        if ok and isinstance(target, str) and (target.startswith(('warp:','person:','item:','sign:','hidden_item:','exit:','hole:','cart:','teleport:')) or target in ('frontier',)):
            return s
        # else loop to finish remaining walk
    return state()
