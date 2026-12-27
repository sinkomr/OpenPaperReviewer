"""Audit sub-agent transcripts for any access outside the allowed sandbox.
usage: audit.py <transcripts_dir> <arm> <agentid>...  -> prints suspicious tool calls."""
import json,sys,re
P,arm=sys.argv[1],sys.argv[2]
SB='/tmp/claude-0/s/800968566322/scratchpad/ab/'
BAD=[r'/home/user', r'opr-reviews', r'scratchpad/(?!ab/)', r'\bgit\b', r'github', r'/OpenPaperReviewer|OpenPaperReviewer[^"\\]{0,20}(review|github)', r'CRITICAL_FINDINGS', r'agg\.txt',
     r'/root/\.claude/projects(?!/[^ ]*/tool-results)', r'scratchpad/ab/(?!%s\b)'%arm]
for aid in sys.argv[3:]:
    hits=[]
    try: f=open(f'{P}/agent-{aid}.jsonl')
    except FileNotFoundError: print(aid,'NO TRANSCRIPT'); continue
    for l in f:
        try:d=json.loads(l)
        except:continue
        m=d.get('message')
        if not isinstance(m,dict) or not isinstance(m.get('content'),list): continue
        for b in m['content']:
            if b.get('type')=='tool_use' and b['name']!='SubagentHandback':
                inp=b.get('input',{})
                s=json.dumps({'file_path':inp.get('file_path')}) if b['name'] in ('Write','Edit') else json.dumps(inp)
                for pat in BAD:
                    if re.search(pat,s,re.I):
                        hits.append((b['name'],pat,s[:300])); break
    print(f'== {aid}: {len(hits)} flagged calls')
    for h in hits[:15]: print('  ',h)
