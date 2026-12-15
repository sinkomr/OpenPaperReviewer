"""usage: cost.py <agentid>... -> Sonnet cost per agent transcript (dedup by message id)."""
import json,sys
D='/root/.claude/projects/-home-user-OpenPaperReviewer/fcdf2b8a-b9b9-5781-8767-7d13a8cf0ee8/subagents'
P=dict(i=2e-6,o=10e-6,cr=0.1e-6,cw=2.5e-6)
for a in sys.argv[1:]:
    seen={};turns=0
    for l in open(f'{D}/agent-{a}.jsonl'):
        d=json.loads(l); m=d.get('message')
        if isinstance(m,dict) and m.get('role')=='assistant' and m.get('usage'): seen[m.get('id') or len(seen)]=m['usage']
    u={k:sum(x.get(f,0) or 0 for x in seen.values()) for k,f in (('i','input_tokens'),('o','output_tokens'),('cr','cache_read_input_tokens'),('cw','cache_creation_input_tokens'))}
    print(a, f"${sum(u[k]*P[k] for k in P):.2f}", 'turns',len(seen), 'out_tok',u['o'], 'cache_read',u['cr'])
