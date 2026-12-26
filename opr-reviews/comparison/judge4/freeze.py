"""Freeze a blinded N-arm bundle for one paper. usage: freeze.py <vid>"""
import json,glob,random,sys
B='/tmp/claude-0/s/800968566322/scratchpad/ab'; R='/home/user/OpenPaperReviewer/opr-reviews'; F=B+'/judge4/frozen'
vid=sys.argv[1]; i=vid.split('v')[0]; short='p'+vid.replace('.','').replace('v','')
opus=[d for d in glob.glob(R+'/opr-review-*/') if i in json.dumps(json.load(open(d+'run.json'))['paper'])][0]
arms={'opus':opus,'sonnet_full':f'{B}/full/out/opr-review-{short}/','nc_medium':f'{B}/nocards/out/opr-review-{short}/',
      'nc_high':f'{B}/nc_high/out/opr-review-{short}/','nc_xhigh':f'{B}/nc_xhigh/out/opr-review-{short}/','nc_max':f'{B}/nc_max/out/opr-review-{short}/','opus_high':f'{B}/op_high/out/opr-review-{short}/','nc_high2':f'{B}/nc_high2/out/opr-review-{short}/'}
arms={a:d for a,d in arms.items() if glob.glob(d+'claims.json')}
try: km=json.load(open(F+'/keymap.json'))
except FileNotFoundError: km={}
assert i not in km
labels=list('ABCDEFGH')[:len(arms)]; random.SystemRandom().shuffle(labels); m=dict(zip(arms,labels)); km[i]=m
out={'paper':'arXiv:'+vid,'reviews':{}}
for a,d in arms.items():
    cl=json.load(open(d+'claims.json'))['claims']
    out['reviews'][m[a]]=[{k:c.get(k) for k in ('id','text','location','tier','headline','verdict','severity','summary')} for c in cl]
out['reviews']=dict(sorted(out['reviews'].items()))
json.dump(out,open(f'{F}/bundle_{i}.json','w'),indent=1,ensure_ascii=False); json.dump(km,open(F+'/keymap.json','w'),indent=1)
L=sorted(m.values())
brief=open(B+'/judge4/judge_brief.md').read().replace('{N}',str(len(L))).replace('{LABELS}',', '.join(L[:-1])+' and '+L[-1]).replace('{LABEL_KEYS}',' '.join(f'"{x}": {{...}},' for x in L))
brief=brief.replace('{BUNDLE}',f'{F}/bundle_{i}.json').replace('{PAPER_TXT}',f'{B}/full/papers/{vid}/paper.txt').replace('{OUT}',f'{F}/match_{i}.json')
open(f'{F}/brief_{i}.md','w').write(brief)
print('frozen',i,len(arms),'reviews')
