"""Unblind the N-arm match files and aggregate. Writes judge2/agg2.json and prints summary tables."""
import json,glob,re,collections
B='/tmp/claude-0/s/800968566322/scratchpad/ab'; F=B+'/judge2/frozen'
ARMS=['opus','sonnet_full','nc_medium','nc_high','nc_xhigh','nc_max']
km=json.load(open(F+'/keymap.json')); rows=[]
for f in sorted(glob.glob(F+'/match_*.json')):
    i=re.search(r'match_(\d{4}\.\d{5})',f).group(1); m=json.load(open(f)); inv={v:k for k,v in km[i].items()}
    for iss in m['issues']:
        r={'paper':i,'issue':iss['issue'],'kind':iss.get('kind'),'conf':iss.get('match_confidence'),'disagreement':iss.get('disagreement'),'arms':{}}
        for L,a in inv.items():
            e=iss.get(L) or {}
            r['arms'][a]={'status':e.get('status','absent'),'severity':e.get('severity'),'verdict':e.get('verdict'),'claims':e.get('claims',[]),'note':e.get('note')}
        rows.append(r)
json.dump(rows,open(B+'/judge2/agg2.json','w'),indent=1,ensure_ascii=False)
def table(papers,arms,label):
    rs=[r for r in rows if r['paper'] in papers]; n=len(rs)
    print(f'\n== {label}: {len(papers)} papers, {n} issues')
    for a in arms:
        c=collections.Counter(r['arms'][a]['status'] for r in rs if a in r['arms'])
        crit=sum(r['arms'][a]['severity']=='Critical' for r in rs if a in r['arms'])
        print(f"{a:12s} raised {c['raised']:3d} ({100*c['raised']/n:3.0f}%)  lower {c['raised_lower']:3d}  absent {c['absent']:3d}  Critical {crit:3d}")
    # consensus: issues raised by a majority of arms; recall of each arm on those
    maj=[r for r in rs if sum(r['arms'][a]['status']=='raised' for a in arms)*2>len(arms)]
    print(f'majority-raised issues: {len(maj)}')
    for a in arms:
        k=sum(r['arms'][a]['status']=='raised' for r in maj); u=sum(r['arms'][a]['status']=='raised' and sum(r['arms'][b]['status']=='raised' for b in arms)==1 for r in rs)
        print(f"{a:12s} recall on majority issues {k}/{len(maj)} ({100*k/max(1,len(maj)):.0f}%)  sole raiser {u}")
papers=sorted({r['paper'] for r in rows})
full6=[p for p in papers if len(km[p])==6]
table(papers,ARMS[:5],'all papers, five arms')
if full6: table(full6,ARMS,'five worst papers, six arms')
