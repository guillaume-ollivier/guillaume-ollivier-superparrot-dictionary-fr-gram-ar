"""Ajoute des items en fin de séries de fr_gram_ar depuis un fichier compact, en déclinant les
variantes de saisie arabes (relecture-20261225/arabe.py).

usage : python3 -I ajoute.py FICHIER.tsv [--ecrire]     (sans --ecrire : contrôle à blanc)
Une ligne par item, 3 colonnes séparées par une tabulation (# = commentaire) :
  série <TAB> question <TAB> réponse 1 || réponse 2 || …
- question : valeur CSV telle quelle, au style de la série
  ({?1§Pourrais-tu ouvrir la fenêtre}{type=affix§?}{type=clue§à un homme}) ;
- réponses : arabe sans voyelles, hamzas écrites, sans ponctuation finale ni variante de saisie (sans hamza,
  sans virgule arabe interne : déclinées par l'outil). La ponctuation finale de la question (affixe) est
  reprise dans la réponse, « ? » devenant « ؟ ».
Refuse : doublon de question, série inconnue, série au-delà de 20 items, « ; », accolades, lettre latine ou ponctuation finale en réponse.
"""
import glob, importlib.util, os, re, sys
ICI=os.path.dirname(os.path.abspath(__file__)); CH=os.path.dirname(os.path.dirname(ICI))
sp=importlib.util.spec_from_file_location('r',CH+'/generation/relecture-20261225/arabe.py'); R=importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
F={f:open(f,encoding='utf-8',newline='').read().split('\r\n') for f in sorted(glob.glob(CH+'/exercises/*/*.csv'))}
def zone(s):
    for f,L in F.items():
        i=next((k for k,l in enumerate(L) if l.startswith(s+';')),None)
        if i is None: continue
        j=i+1
        while j<len(L) and L[j].startswith(';'): j+=1
        return f,L,i,j
    sys.exit(f'série inconnue : {s}')
nb={}; touches=set()
for n,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'): continue
    c=l.split('\t'); assert len(c)==3,f'ligne {n} : {len(c)} colonnes'
    s,q,a=(x.strip() for x in c)
    f,L,i,j=zone(s)
    assert ';' not in q+a and q.count('{')==q.count('}') and '{?1§' in q,f'ligne {n} : question mal formée'
    assert not any(x.split(';',6)[-1]==q for x in L[i:j]),f'ligne {n} : question déjà dans la série'
    num=max(int(x.split(';')[1]) for x in L[i:j] if x.split(';')[1].isdigit())+1
    assert num<=20,f'ligne {n} : plus de 20 items'
    G=[]
    for x in a.split('||'):
        x=x.strip(); assert x and not re.search('[A-Za-zÀ-ž{}|.?!؟,;؛]',x),f'ligne {n} : réponse {x!r}'
        G+=[v for v in R.variantes(x) if v not in G]
    m=re.search(r'\{type=affix§(\s?[.?!…؟]+)\}',q); aff=f'{{type=affix§{m[1].strip().replace("?","؟")}}}' if m and re.match(r'\{\?1§[^{}]',q) else ''
    L[j:j]=[f';{num};question;;;;{q}',f';;answer;;;;{{?1§{G[0] if len(G)==1 else "{"+"|".join(G)+"}"}}}{aff}']
    nb[s]=num; touches.add(f)
print('items par série :',' '.join(f'{k}:{v}' for k,v in nb.items()))
if '--ecrire' in sys.argv:
    for f in sorted(touches):
        t='\r\n'.join(F[f]); open(f,'w',encoding='utf-8',newline='').write(t); print('écrit',f)
