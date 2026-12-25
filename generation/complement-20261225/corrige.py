"""Corrige des items de fr_gram_ar depuis un fichier compact, variantes de saisie arabes déclinées.

usage : python3 -I corrige.py FICHIER.tsv [--ecrire]     (sans --ecrire : contrôle à blanc)
Une ligne par item, 3 colonnes séparées par une tabulation (# = commentaire) :
  série#item <TAB> question <TAB> réponses
- question : « = » pour la garder, sinon la nouvelle valeur CSV complète ;
- réponses : « = » pour les garder ; « + r1 || r2 » pour ajouter à la grille ; « - r1 || r2 » pour retirer
  (avec leurs variantes de saisie) ; « r1 || r2 » pour remplacer toute la grille.
Réponses en arabe sans voyelles, hamzas écrites, sans ponctuation finale ni variante. Une ligne ne fait qu'une opération ;
plusieurs lignes peuvent viser le même item.
"""
import glob, importlib.util, os, re, sys
ICI=os.path.dirname(os.path.abspath(__file__)); CH=os.path.dirname(os.path.dirname(ICI))
sp=importlib.util.spec_from_file_location('r',CH+'/generation/relecture-20261225/arabe.py'); R=importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
F={f:open(f,encoding='utf-8',newline='').read().split('\r\n') for f in sorted(glob.glob(CH+'/exercises/*/*.csv'))}
IDX={}
for f,L in F.items():
    s=None
    for k,l in enumerate(L):
        c=l.split(';',6)
        if len(c)<7: continue
        if c[0]: s=c[0]
        if c[1].isdigit(): IDX[f'{s}#{c[1]}']=(f,k)
touches=set()
for n,l in enumerate(open(sys.argv[1],encoding='utf-8'),1):
    l=l.rstrip('\n')
    if not l.strip() or l.startswith('#'): continue
    c=[x.strip() for x in l.split('\t')]; assert len(c)==3,f'ligne {n} : {len(c)} colonnes'
    ref,q,a=c; assert ref in IDX,f'ligne {n} : item inconnu {ref}'
    f,k=IDX[ref]; L=F[f]
    if q!='=':
        assert ';' not in q and q.count('{')==q.count('}') and '{?1§' in q,f'ligne {n} : question mal formée'
        t=L[k].split(';',6); t[6]=q; L[k]=';'.join(t)
    if a!='=':
        op=a[0] if a[:2] in ('+ ','- ') else ''; a=a[2:] if op else a
        t=L[k+1].split(';',6); assert t[2]=='answer' and not L[k+2].startswith(';;;'),f'ligne {n} : réponse sur plusieurs lignes, à éditer à la main'
        m=re.match(r'^\{\?1§(.*?)\}((?:\{type=[^{}]*\})*)$',t[6]); assert m,f'ligne {n} : {t[6]}'
        g=m[1][1:-1] if m[1][:1]=='{' else m[1]; assert '{' not in g,f'ligne {n} : grille imbriquée'
        V=[]
        for x in a.split('||'):
            x=x.strip(); assert x and not re.search('[A-Za-zÀ-ž{};|.?!؟,؛]',x),f'ligne {n} : réponse {x!r}'
            V+=[v for v in R.variantes(x) if v not in V]
        G=g.split('|')
        if op=='+': G+=[v for v in V if v not in G]
        elif op=='-': assert set(V)&set(G),f'ligne {n} : absent'; G=[v for v in G if v not in V]; assert G
        else: G=V
        t[6]='{?1§'+(G[0] if len(G)==1 else '{'+'|'.join(G)+'}')+'}'+m[2]; L[k+1]=';'.join(t)
    touches.add(f)
print(len(touches),'fichiers')
if '--ecrire' in sys.argv:
    for f in sorted(touches): open(f,'w',encoding='utf-8',newline='').write('\r\n'.join(F[f]))
