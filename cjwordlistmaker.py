#!/usr/bin/env python3
#===========================================================#
#  CJ Wordlist Maker v1.0
#  Coding Junction CyberSecurity Solutions
#  For Authorized Penetration Testing Only
#===========================================================#

import os, sys, random, datetime

R='\033[1;31m'; G='\033[1;32m'; Y='\033[1;33m'; C='\033[1;36m'
M='\033[1;35m'; W='\033[1;37m'; N='\033[0m'

BANNER = f"""
{C}╔══════════════════════════════════════════════╗{N}
{C}║{W}  CJ Wordlist Maker v1.0{C}                    ║{N}
{C}║{W}  Coding Junction CyberSecurity Solutions{C}    ║{N}
{C}║{W}  For Authorized Penetration Testing{C}         ║{N}
{C}╚══════════════════════════════════════════════╝{N}
{Y}  Instagram : @codingjunction.official{N}
{Y}  YouTube   : CodingJunctionOfficial{N}
{N}"""

def clear():
    os.system('clear' if os.name=='posix' else 'cls')

def show_banner():
    clear(); print(BANNER)

def cd(s):
    return ''.join(c for c in s if c.isdigit())

def name_vars(n):
    s = set()
    n = n.strip().lower()
    if not n: return s
    s.add(n); s.add(n.upper()); s.add(n.capitalize()); s.add(n.title())
    if len(n)>1: s.add(n[::-1]); s.add(n[0].upper()+n[1:])
    s.add(n[0]); s.add(n[0].upper())
    if len(n)>=2: s.add(n[:2]); s.add(n[:2].upper())
    if len(n)>=3: s.add(n[:3]); s.add(n[:3].upper())
    if len(n)>=2: s.add(n[-2:]); s.add(n[-2:].upper())
    if len(n)>=3: s.add(n[-3:]); s.add(n[-3:].upper())
    if len(n)>=4: s.add(n[-4:]); s.add(n[-4:].upper())
    return {x for x in s if x}

# ====== SIMPLE INPUT ======
def get_info(mode):
    info = {}
    print(f"\n{C}╔═══ {'COUPLES MODE' if mode==1 else 'SINGLE MODE'} ═══╗{N}")
    
    info['fn1'] = input(f"{W}[>] First Name 1: {N}").strip()
    info['sn1'] = input(f"{W}[>] Surname 1: {N}").strip()
    info['nn1'] = input(f"{W}[>] Nickname 1: {N}").strip()
    info['m1']  = cd(input(f"{W}[>] Mobile 1: {N}"))
    d1 = input(f"{W}[>] DOB 1 (DDMMYYYY): {N}").strip()
    info['d1'] = cd(d1)
    info['y1'] = input(f"{W}[>] Year 1: {N}").strip()
    
    if mode == 1:
        info['fn2'] = input(f"{W}[>] First Name 2: {N}").strip()
        info['sn2'] = input(f"{W}[>] Surname 2: {N}").strip()
        info['nn2'] = input(f"{W}[>] Nickname 2: {N}").strip()
        info['m2']  = cd(input(f"{W}[>] Mobile 2: {N}"))
        d2 = input(f"{W}[>] DOB 2 (DDMMYYYY): {N}").strip()
        info['d2'] = cd(d2)
        info['y2'] = input(f"{W}[>] Year 2: {N}").strip()
        info['anni'] = cd(input(f"{W}[>] Anniversary (DDMMYYYY): {N}"))
    else:
        info['fn2']=''; info['sn2']=''; info['nn2']=''
        info['m2']=''; info['d2']=''; info['y2']=''; info['anni']=''
        info['partner'] = input(f"{W}[>] Partner name: {N}").strip()
        info['pet'] = input(f"{W}[>] Pet name: {N}").strip()
        info['father'] = input(f"{W}[>] Father name: {N}").strip()
        info['mother'] = input(f"{W}[>] Mother name: {N}").strip()
        info['city'] = input(f"{W}[>] City: {N}").strip()
    
    info['place'] = input(f"{W}[>] Place/City met: {N}").strip()
    ex = input(f"{W}[>] Extra keywords (comma sep): {N}").strip()
    info['ex'] = [w.strip() for w in ex.split(',') if w.strip()]
    return info

# ====== SIMPLE DIRECT COMBINATIONS ======
LOVE = ['love','Love','LOVE','loves','Loves','LOVES','ilove','ILove','ILOVE',
        'iloveyou','ILoveYou','ILOVEYOU','loveu','loveme','loving','lovely',
        'sweet','Sweet','SWEET','baby','Baby','BABY','honey','Honey','HONEY',
        'cutie','dear','darling','forever','Forever','FOREVER','heart','Heart',
        'kiss','boo','hubby','wifey','princess','king','queen','angel','jaan',
        'pyaar','prem','mylove','lover','bae','soulmate','sunshine']

COMN = ['123','1234','12345','007','420','786','111','2024','2025','1','11',
        '123456','000','123456789','2020','2021','2022','2023']

def generate(info, mode, max_qty=200000):
    out = set()
    
    # Get all name variations
    n1_first = list(name_vars(info['fn1']))
    n1_last = list(name_vars(info['sn1']))
    n1_nick = list(name_vars(info['nn1']))
    
    n2_first = list(name_vars(info['fn2']))
    n2_last = list(name_vars(info['sn2']))
    n2_nick = list(name_vars(info['nn2']))
    
    # Collect all names for single mode
    if mode == 2:
        for field in ['partner','pet','father','mother','city']:
            v = info.get(field,'')
            if v:
                n2_first.extend(name_vars(v))
    
    # Remove empties
    n1_first = [x for x in n1_first if x]
    n1_last = [x for x in n1_last if x]
    n2_first = [x for x in n2_first if x]
    n2_last = [x for x in n2_last if x]
    
    # Extra keywords
    extra_vars = []
    for ex in info['ex']:
        extra_vars.extend([v for v in name_vars(ex) if v])
    
    all_n1 = list(set(n1_first + n1_last + n1_nick + extra_vars))
    all_n2 = list(set(n2_first + n2_last + n2_nick))
    all_n1 = [x for x in all_n1 if x]
    all_n2 = [x for x in all_n2 if x]
    
    # Mobile digits: first2, first4, last2, last4, first+last combo
    m1_digits = []
    m2_digits = []
    
    for mob, out_list in [(info['m1'], m1_digits), (info['m2'], m2_digits)]:
        if len(mob) >= 10:
            out_list.extend([mob, mob[-2:], mob[-4:], mob[-6:], mob[-10:],
                             mob[:2], mob[:3], mob[:4], mob[:5],
                             mob[:2]+mob[-2:], mob[:4]+mob[-4:],
                             mob[-2:]+mob[:2], mob[-4:]+mob[:4]])
        elif mob:
            out_list.append(mob)
    
    all_m1 = list(set([x for x in m1_digits if x]))
    all_m2 = list(set([x for x in m2_digits if x]))
    all_mob = list(set(all_m1 + all_m2))
    
    # Date digits
    all_dates = []
    for d in [info['d1'], info['d2'], info['anni']]:
        if len(d) == 8:
            dd,mm,yyyy = d[:2],d[2:4],d[4:]
            yy = yyyy[2:]
            for x in [d, yyyy, yy, dd+mm, mm+dd, dd+mm+yy, mm+dd+yy, dd, mm]:
                if x: all_dates.append(x)
        elif len(d) == 6:
            dd,mm,yy = d[:2],d[2:4],d[4:]
            for x in [d, dd+mm, mm+dd, dd+mm+yy, dd, mm]:
                if x: all_dates.append(x)
    for y in [info['y1'], info['y2']]:
        if y and y.isdigit():
            all_dates.append(y)
            if len(y)==4: all_dates.append(y[2:])
    all_dates = list(set([x for x in all_dates if x]))
    
    print(f"{Y}[*] Generating combinations...{N}")
    combo_count = 0
    
    # ====== COMBINATION 1: Single words ======
    for w in all_n1 + all_n2 + extra_vars:
        if w: out.add(w)
    
    # ====== COMBINATION 2: Name1 + Name2 (BOTH ORDERS) ======
    for a in all_n1:
        for b in all_n2:
            if not a or not b or a == b: continue
            out.add(a + b)           # AbhayShivani
            out.add(b + a)           # ShivaniAbhay
            out.add(a + '_' + b)
            out.add(b + '_' + a)
            out.add(a + '.' + b)
            out.add(b + '.' + a)
            # With numbers
            for cn in COMN[:20]:
                out.add(a + b + cn)
                out.add(b + a + cn)
                out.add(cn + a + b)
                out.add(cn + b + a)
    
    # ====== COMBINATION 3: Name1 + Name2 + last2(mob1) + last2(mob2) ======
    if mode == 1 and len(info['m1']) >= 10 and len(info['m2']) >= 10:
        a2,b2 = info['m1'][-2:], info['m2'][-2:]
        a4,b4 = info['m1'][-4:], info['m2'][-4:]
        af2,bf2 = info['m1'][:2], info['m2'][:2]
        af4,bf4 = info['m1'][:4], info['m2'][:4]
        
        for a in all_n1:
            for b in all_n2:
                if not a or not b: continue
                # ALL COMBOS: name1name2 + digits (both orders)
                for d1,d2 in [(a2,b2),(b2,a2),(af2,bf2),(bf2,af2),(a4,b4),(b4,a4),(af4,bf4),(bf4,af4),(af2,b2),(b2,af2)]:
                    out.add(a + b + d1 + d2)
                    out.add(b + a + d1 + d2)   # SHIVANIABHAY4228
                    out.add(a + d1 + b + d2)
                    out.add(b + d2 + a + d1)
                    out.add(d1 + d2 + a + b)
                    out.add(d1 + d2 + b + a)
                    out.add(a + '_' + b + '_' + d1 + d2)
                
                # With love in middle
                for love in LOVE[:25]:
                    out.add(a + love + b + a2 + b2)
                    out.add(b + love + a + a2 + b2)   # ShivaniLoveAbhay4228
                    out.add(a + love + b + b2 + a2)
                    out.add(b + love + a + b2 + a2)
                    out.add(a + love + b + af2 + bf2)
                    out.add(b + love + a + af2 + bf2)
                    out.add(a + a2 + love + b + b2)
                    out.add(b + b2 + love + a + a2)
                    out.add(a + love + a2 + b + love + b2)
                    out.add(b + love + b2 + a + love + a2)
        
        # Both mobiles standalone
        out.add(info['m1'][-10:] + info['m2'][-10:])
        out.add(info['m2'][-10:] + info['m1'][-10:])
        out.add(a2 + b2)
        out.add(b2 + a2)
        out.add(af2 + bf2)
        out.add(bf2 + af2)
        out.add(a4 + b4)
        out.add(b4 + a4)
    
    # ====== COMBINATION 4: Name + Love + Name (BOTH ORDERS, ALL LOVE CASES) ======
    for a in all_n1:
        for b in all_n2:
            if not a or not b or a == b: continue
            for love in LOVE:
                out.add(a + love + b)     # AbhayLoveShivani
                out.add(b + love + a)     # ShivaniLoveAbhay
                out.add(a + '_' + love + '_' + b)
                out.add(b + '_' + love + '_' + a)
                # With numbers
                for cn in COMN[:15]:
                    out.add(a + love + b + cn)
                    out.add(b + love + a + cn)
    
    # ====== COMBINATION 5: Name + Mobile digits ======
    for w in all_n1 + all_n2:
        if not w: continue
        for d in all_mob:
            if not d: continue
            out.add(w + d)
            out.add(d + w)
            out.add(w + '_' + d)
            out.add(d + '_' + w)
    
    # ====== COMBINATION 6: Name + Date digits ======
    for w in all_n1 + all_n2:
        if not w: continue
        for d in all_dates:
            if not d: continue
            out.add(w + d)
            out.add(d + w)
            out.add(w + '_' + d)
    
    # ====== COMBINATION 7: Name1 + Name2 + Date ======
    for a in all_n1:
        for b in all_n2:
            if not a or not b: continue
            for d in all_dates:
                if not d: continue
                out.add(a + b + d)
                out.add(b + a + d)
                out.add(a + d + b)
                out.add(b + d + a)
    
    # ====== COMBINATION 8: First Name + Surname ======
    for a in n1_first:
        for b in n1_last:
            if not a or not b: continue
            out.add(a + b)
            out.add(b + a)
            out.add(a + '_' + b)
            out.add(b + '_' + a)
            for cn in COMN[:20]:
                out.add(a + b + cn)
                out.add(cn + a + b)
            for love in LOVE[:20]:
                out.add(a + love + b)
                out.add(b + love + a)
    
    # Mode 1: Partner 2 first+last
    if mode == 1:
        for a in n2_first:
            for b in n2_last:
                if not a or not b: continue
                out.add(a + b)
                out.add(b + a)
                for cn in COMN[:15]:
                    out.add(a + b + cn)
    
    # ====== COMBINATION 9: Cross surname combos ======
    if mode == 1:
        for a in n1_first:
            for b in n2_last:
                if not a or not b: continue
                out.add(a + b)
                out.add(b + a)
                for cn in COMN[:10]:
                    out.add(a + b + cn)
        for a in n2_first:
            for b in n1_last:
                if not a or not b: continue
                out.add(a + b)
                out.add(b + a)
    
    # ====== COMBINATION 10: Love + Name combinations ======
    for w in all_n1 + all_n2:
        if not w: continue
        for love in LOVE[:30]:
            out.add(w + love)
            out.add(love + w)
            for d in all_mob:
                if d:
                    out.add(w + love + d)
                    out.add(d + love + w)
    
    # ====== COMBINATION 11: Name + Love + Name + digits ======
    # Already covered above with cn loops
    
    # ====== COMBINATION 12: Extra keywords combinations ======
    for ex in extra_vars:
        if not ex: continue
        for w in all_n1 + all_n2:
            if not w: continue
            out.add(ex + w)
            out.add(w + ex)
            for cn in COMN[:10]:
                out.add(ex + w + cn)
    
    # ====== FILTER ======
    final = set()
    for p in out:
        p = p.strip()
        if p and 4 <= len(p) <= 32:
            final.add(p)
    
    final_list = list(final)
    random.shuffle(final_list)
    return final_list[:max_qty]

# ====== MAIN ======
def main():
    try:
        show_banner()
        
        print(f"\n{C}[1]{W} Couples Mode{Y} - Dono partners ki details{N}")
        print(f"{C}[2]{W} Single Mode{Y} - Ek person ki details{N}")
        mode = 1 if input(f"\n{W}[>] Select (1/2): {N}").strip() == '1' else 2
        
        info = get_info(mode)
        
        q = input(f"{W}[>] Max passwords (Default 200000): {N}").strip()
        try: max_qty = int(q) if q else 200000
        except: max_qty = 200000
        
        print(f"\n{C}[*] Generating...{N}")
        pwds = generate(info, mode, max_qty)
        
        now = datetime.datetime.now().strftime('%Y%m%d_%H%M')
        if mode == 1 and info['fn1'] and info['fn2']:
            out_file = f"couple_{info['fn1']}_{info['fn2']}_{now}.txt"
        elif info['fn1']:
            out_file = f"{info['fn1']}_{now}.txt"
        else:
            out_file = f"wordlist_{now}.txt"
        
        with open(out_file, 'w') as f:
            for p in pwds: f.write(p + '\n')
        
        show_banner()
        
        print(f"\n{G}╔════════════════════════════════════════════╗{N}")
        print(f"{G}║   ✓ WORDLIST GENERATED SUCCESSFULLY!      ║{N}")
        print(f"{G}╚════════════════════════════════════════════╝{N}")
        print(f"{W}  Mode    : {G}{'COUPLES' if mode==1 else 'SINGLE'}{N}")
        if mode==1:
            print(f"{W}  Couple  : {M}{info['fn1'].capitalize() if info['fn1'] else 'N/A'} ❤ {info['fn2'].capitalize() if info['fn2'] else 'N/A'}{N}")
        print(f"{W}  Total   : {G}{len(pwds):,}{N}")
        print(f"{W}  File    : {C}{out_file}{N}")
        
        print(f"\n{C}─── Preview (first 40) ───{N}")
        for i, p in enumerate(pwds[:40], 1):
            print(f"{W}  {i:3d}. {M}{p}{N}")
        
        print(f"\n{G}Coding Junction CyberSecurity Solutions{N}")
        print(f"{W}Instagram: @codingjunction.official | YouTube: CodingJunctionOfficial{N}")
        print()
        input(f"{W}[Enter to exit]{N}")
        
    except KeyboardInterrupt:
        print(f"\n{Y}[-] Exiting...{N}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{R}[-] Error: {e}{N}")
        import traceback; traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
