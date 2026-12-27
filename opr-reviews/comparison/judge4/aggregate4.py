"""Unblind the judge4 matches (every review of all ten papers, including the repeat Sonnet-high run)
and measure run-to-run jitter. Writes judge4/agg4.json and judge4/jitter.json; prints tables.
usage: aggregate4.py <judge4_dir>"""
import json, glob, re, sys, itertools, random, collections
J = sys.argv[1]
km = json.load(open(f'{J}/keymap.json'))
ARMS = ['opus', 'opus_high', 'sonnet_full', 'nc_medium', 'nc_high', 'nc_high2', 'nc_xhigh', 'nc_max']
rows = []
for f in sorted(glob.glob(f'{J}/match_*.json')):
    p = re.search(r'match_(\d{4}\.\d{5})', f).group(1)
    inv = {v: k for k, v in km[p].items()}
    for iss in json.load(open(f))['issues']:
        r = {'paper': p, 'issue': iss['issue'], 'kind': iss.get('kind'), 'conf': iss.get('match_confidence'),
             'disagreement': iss.get('disagreement'), 'arms': {}}
        for L, a in inv.items():
            e = iss.get(L) or {}
            r['arms'][a] = {k: e.get(k) for k in ('status', 'severity', 'verdict', 'claims', 'note')}
            r['arms'][a]['status'] = r['arms'][a]['status'] or 'absent'
        rows.append(r)
json.dump(rows, open(f'{J}/agg4.json', 'w'), indent=1, ensure_ascii=False)
papers = sorted({r['paper'] for r in rows})
raised = lambda r, a: r['arms'][a]['status'] == 'raised'
SEV = {'Critical': 3, 'Major': 2, 'Minor': 1, 'Cosmetic': 0, 'none': -1, None: -1}

def agree(rs, a, b):
    rs = [r for r in rs if a in r['arms'] and b in r['arms']]
    return sum(raised(r, a) == raised(r, b) for r in rs) / len(rs), len(rs)

def boot(rs, a, b, n=4000, seed=1):
    # resample papers, not issues: issues within a paper are not independent
    rnd = random.Random(seed); by = collections.defaultdict(list)
    for r in rs:
        if a in r['arms'] and b in r['arms']: by[r['paper']].append(r)
    ps = list(by); out = []
    for _ in range(n):
        s = [x for p in (rnd.choice(ps) for _ in ps) for x in by[p]]
        out.append(sum(raised(r, a) == raised(r, b) for r in s) / len(s))
    out.sort(); return out[int(.025 * n)], out[int(.975 * n)]

def recall(rs, a):
    maj = [r for r in rs if a in r['arms'] and sum(raised(r, b) for b in r['arms']) * 2 > len(r['arms'])]
    return sum(raised(r, a) for r in maj), len(maj)

res = {}
for label, ps, arms in [('all10', papers, ['opus', 'sonnet_full', 'nc_medium', 'nc_high', 'nc_high2', 'nc_xhigh']),
                        ('worst5', [p for p in papers if len(km[p]) == 8], ARMS)]:
    rs = [r for r in rows if r['paper'] in ps]
    print(f'\n== {label}: {len(ps)} papers, {len(rs)} issues')
    t = {}
    for a in arms:
        c = collections.Counter(r['arms'][a]['status'] for r in rs)
        k, n = recall(rs, a)
        t[a] = dict(raised=c['raised'], lower=c['raised_lower'], absent=c['absent'],
                    critical=sum(r['arms'][a]['severity'] == 'Critical' for r in rs), recall=k / n, recall_n=n,
                    sole=sum(raised(r, a) and sum(raised(r, b) for b in r['arms']) == 1 for r in rs))
        print(f"{a:12s} raised {c['raised']:3d} lower {c['raised_lower']:3d} absent {c['absent']:3d} "
              f"Crit {t[a]['critical']:3d} recall {k}/{n} ({100*k/n:.0f}%) sole {t[a]['sole']}")
    pairs = {}
    for a, b in itertools.combinations(arms, 2):
        g, n = agree(rs, a, b); lo, hi = boot(rs, a, b); pairs[f'{a}|{b}'] = dict(agree=g, lo=lo, hi=hi, n=n)
    print('pairwise agreement on raised-or-not (95% CI, papers resampled):')
    for k, v in sorted(pairs.items(), key=lambda kv: -kv[1]['agree']):
        print(f"  {k:24s} {100*v['agree']:.0f}%  [{100*v['lo']:.0f}-{100*v['hi']:.0f}]")
    # repeat pair in detail
    a, b = 'nc_high', 'nc_high2'
    both = [r for r in rs if raised(r, a) and raised(r, b)]
    either = [r for r in rs if raised(r, a) or raised(r, b)]
    crit_either = [r for r in rs if 'Critical' in (r['arms'][a]['severity'], r['arms'][b]['severity'])]
    crit_both = [r for r in crit_either if r['arms'][a]['severity'] == r['arms'][b]['severity'] == 'Critical']
    sev_same = sum(r['arms'][a]['severity'] == r['arms'][b]['severity'] for r in both)
    ver_same = sum(r['arms'][a]['verdict'] == r['arms'][b]['verdict'] for r in both)
    jump = collections.Counter(abs(SEV[r['arms'][a]['severity']] - SEV[r['arms'][b]['severity']]) for r in either)
    rep = dict(raised_by_either=len(either), raised_by_both=len(both), jaccard=len(both) / len(either),
               critical_by_either=len(crit_either), critical_by_both=len(crit_both),
               same_severity_when_both=sev_same, same_verdict_when_both=ver_same, severity_step_hist=dict(jump),
               per_paper={p: [sum(raised(r, a) for r in rs if r['paper'] == p), sum(raised(r, b) for r in rs if r['paper'] == p),
                              sum(1 for r in rs if r['paper'] == p)] for p in ps})
    print('repeat pair:', json.dumps(rep))
    res[label] = dict(arms=t, pairs=pairs, repeat=rep)
json.dump(res, open(f'{J}/jitter.json', 'w'), indent=1)
