"""Charge les séries de fr_gram_ar : items avec consigne, question, réponse (groupes à plat, dédoublonnés à la saisie)."""
import csv, glob, re, sys
CH='/Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar'
def plie(t):
    t=re.sub('[ً-ٰٟـ]','',t)
    return re.sub('[أإآ]','ا',t).replace('،','').replace('  ',' ').strip()
def charge(base=CH):
    out=[]
    for f in sorted(glob.glob(base+'/exercises/*/*.csv')):
        serie=None; meta={}; item=None; der=None
        with open(f,newline='',encoding='utf-8-sig') as h:
            for r in csv.reader(h,delimiter=';'):
                if len(r)<7 or r[0]=='topic': continue
                if r[0]: serie=r[0]; meta={}; item=None
                if r[1]:
                    item={'f':f.split('/exercises/')[1],'s':serie,'n':r[1],'meta':meta,'q':[],'a':[],'p':[]}
                    if r[1]!='_': out.append(item)
                    else: item=None
                att=r[2] or der; der=att
                if item is None: meta.setdefault(att,[]).append((r[5],r[6]))
                elif att=='question': item['q'].append((r[5],r[6]))
                elif att=='answer': item['a'].append(r[6])
                elif att=='proposal': item['p'].append(r[6])
    return out
def formes(it):
    """Alternatives distinctes à la saisie près, premier champ seulement si un champ."""
    v=' '.join(it['a']); vus=[];cles=set()
    for x in re.split(r'[{}|]|\d+§',re.sub(r'\{type=\w+§[^{}]*\}','',v)):
        x=x.strip()
        if x and plie(x) not in cles: cles.add(plie(x)); vus.append(x)
    return vus
def q(it): return ' / '.join(t for _,t in it['q'])
def montre(it):
    c=[t for l,t in it['meta'].get('wording',[]) if l.startswith('fr')]
    print(f"{it['s']}#{it['n']} [{c[0] if c else ''}] {q(it)} => {' | '.join(formes(it))}")
if __name__=='__main__':   # python3 -I items.py ['regex sur consigne, question ou réponse']
    import io,contextlib
    for it in charge():
        b=io.StringIO()
        with contextlib.redirect_stdout(b): montre(it)
        t=b.getvalue().rstrip()
        if len(sys.argv)<2 or re.search(sys.argv[1],t): print(t)
