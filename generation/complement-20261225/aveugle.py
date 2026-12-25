"""Tire de items-<lot>.tsv et des exercices les fichiers du relecteur : aveugle-<lot>.md (réponses masquées)
et grille-<lot>.tsv (sans variantes de saisie). usage : python3 -I aveugle.py A"""
import csv,glob,os,sys
ICI=os.path.dirname(os.path.abspath(__file__)); CH=os.path.dirname(os.path.dirname(ICI)); lot=sys.argv[1]
num={};cons={}
for f in glob.glob(CH+'/exercises/*/*.csv'):
    s=att=None;n=''
    for r in csv.reader(open(f,newline='',encoding='utf-8-sig'),delimiter=';',quoting=csv.QUOTE_NONE):
        if len(r)<7 or r[0]=='topic': continue
        if r[0]: s=r[0]
        n=r[1] or n
        if r[2]=='wording' and n=='_': cons[s]=r[6]
        if r[2]=='question' and r[1].isdigit(): num[s,r[6]]=int(r[1])
I=[[x.strip() for x in l.rstrip('\n').split('\t')] for l in open(f'{ICI}/items-{lot}.tsv',encoding='utf-8') if l.strip() and l[0]!='#']
I=[(s,num[s,q],q,a) for s,q,a in I]; vu=None
with open(f'{ICI}/aveugle-{lot}.md','w',encoding='utf-8') as h:
    h.write(f'# Nouveaux items du lot {lot}, réponses masquées\n')
    for s,n,q,a in I:
        if s!=vu: h.write(f'\n## {s} — {cons[s]}\n'); vu=s
        h.write(f'{s}#{n} : {q}\n')
with open(f'{ICI}/grille-{lot}.tsv','w',encoding='utf-8') as h:
    h.write('# série#item<TAB>question<TAB>grille sans variantes de saisie\n')
    for s,n,q,a in I: h.write(f'{s}#{n}\t{q}\t{a}\n')
print(lot,len(I),'items,',len({i[0] for i in I}),'séries, max',max(len(i[3].split('||')) for i in I),'réponses')
