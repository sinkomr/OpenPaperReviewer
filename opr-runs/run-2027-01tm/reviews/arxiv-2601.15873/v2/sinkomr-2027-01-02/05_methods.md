# Phase 5: Methods deep-dive

## Topic 1: spectroscopic imaging of the modulation

**What the paper does.** Lock-in dI/dV maps and line cuts at 0.45 K, mirror symmetrization in Fig. 1, FFTs (Figs. 1, S4-S6).

**What standard practice requires.** A static order shown in topography or above-gap maps at a fixed wavevector, as in strained LiFeAs [C-004].

**Assessment.** Sound for establishing a unidirectional in-gap modulation seen on several vortices, with unsymmetrized data in the supplement. Gap: no topographic or wide-energy evidence that separates static order from Friedel or quasiparticle interference [C-001, C-002]; no second tip; modulation amplitude and energy resolution unstated.

**Claims affected.** B-01, B-04, B-05.

**What would close it.** Wide-energy zero-field maps of the same film with temperature dependence.

## Topic 2: level extraction and classification

**What the paper does.** Multi-Gaussian fits and second derivatives (Figs. 2a, S8), index assignment, normalization by a fitted spacing (Figs. 2d, 3c).

**What standard practice requires.** Stated resolution, modulation, fit constraints and widths, and barrier dependence [C-003].

**Assessment.** Gap: fitted widths are comparable to the spacing; the rules for peak number, index and class are not given; histograms are normalized after assignment. Low-lying peaks are visible in the raw spectra, which is a strength.

**Claims affected.** C-01, C-03, C-07.

**What would close it.** Release of the fit code; per-vortex offset fits with uncertainties.

## Topic 3: zero-mode identification and sample labelling

**What the paper does.** Zero-bias peak, integer side peaks, no spatial splitting.

**What standard practice requires.** Width against resolution, barrier dependence and independent evidence of the surface state [C-003, C-008].

**Assessment.** Gap: none of the three. The centre spectrum of vortex #1 (Fig. 1e) has no zero-bias maximum although Fig. S5 calls it a Majorana vortex. Panel labels differ from captions in Figs. S9 (#9/#6) and S11 (#10, #11 / #7, #8); a curve in Fig. S7b is mislabelled.

**Claims affected.** C-03, C-06, D-04.

**What would close it.** A per-vortex table linking labels, spectra and class.

## Topic 4: registry statistics (reviewer re-analysis of Fig. 4a)

**What the paper does.** 60 vortices; centre from the zero-bias maximum; d to the nearest (rising) node; three definitions of d are worded differently (p. 6, SM Sec. 2, Fig. 4 caption).

**What standard practice requires.** Per-object uncertainties, a blind procedure and a stated test.

**Assessment.** Gap. The reviewer digitized the 60 markers from the image embedded on PDF p. 19 (27 orange, 33 gray), fitted the 3D projection to 15 axis points (rms 2 px) and solved for (δE, d/λ) at an assumed λ. Assumption: λ of each point equals the stated mean 1.30 nm (varied 1.23-1.37). "Near a node" means distance to d = 0 or ±λ/2 below λ/8.

| λ (nm) | zero-mode near node | others near antinode | exceptions of 60 | mean δE zero-mode / others (meV) | permutation p |
|---|---|---|---|---|---|
| 1.23 | 16/27 | 25/33 | 19 | 0.69 / 0.90 | 0.014 |
| 1.30 | 21/27 | 27/33 | 12 | 0.81 / 1.03 | 0.016 |
| 1.37 | 18/27 | 22/33 | 20 | 0.94 / 1.15 | 0.015 |

With each point's λ chosen in 1.23-1.37 to favour the paper's rule, 4 exceptions remain; in 1.16-1.44, none. The count therefore depends on the per-point λ, which is not published in the PDF; the difference in mean δE does not depend on a common λ.

**Claims affected.** D-01, D-02, D-03, D-06.

**What would close it.** The per-vortex table. The deposit [70] may contain it; it was not opened.

The script (pixel positions included):

```python
import numpy as np
# (dE meV, d/lambda, lambda nm) -> pixel in 3x enlargement of the embedded Fig. 4 image
floor=[((0,-.5,0),(208,1215)),((.5,-.5,0),(335,1310)),((1,-.5,0),(465,1405)),((1.5,-.5,0),(600,1503)),((2,-.5,0),(745,1606)),
 ((2,-.25,0),(890,1505)),((2,0,0),(1027,1406)),((2,.25,0),(1160,1310)),((2,.5,0),(1282,1217)),((0,.5,0),(745,880)),
 ((0,-.5,.5),(198,942)),((0,-.5,1),(189,662)),((0,-.5,1.5),(178,372)),((2,.5,1.5),(1313,373)),((0,.5,1.5),(745,73))]
A=[]
for (X,(u,v)) in floor:
    X=[*X,1]
    A.append([*X,0,0,0,0,*[-u*x for x in X]]); A.append([0,0,0,0,*X,*[-v*x for x in X]])
P=np.linalg.svd(np.array(A,float))[2][-1].reshape(3,4)
res=[np.hypot(*((P@[*X,1])[:2]/(P@[*X,1])[2]-uv)) for X,uv in floor]
print("calibration residual px: rms %.1f max %.1f"%(np.sqrt(np.mean(np.square(res))),max(res)))
O="716,328 786,326 625,351 642,381 689,386 706,401 664,411 605,412 653,419 702,430 619,476 646,502 705,481 732,512 765,453 833,446 900,335 933,327 986,303 999,319 1083,417 897,565 399,564 390,613 497,591 932,472 985,417"
G="516,356 541,430 489,534 511,547 482,560 556,560 547,612 608,530 620,558 627,572 619,597 624,630 608,672 620,686 662,704 695,604 797,618 748,391 803,334 803,347 841,315 860,356 822,394 808,463 856,470 864,447 928,456 944,459 961,377 990,424 1040,463 1092,504 1029,552"
def solve(uv,lam):
    u,v=uv
    M=np.array([P[0]-u*P[2],P[1]-v*P[2]])
    return np.linalg.solve(M[:,:2],-(M[:,2]*lam+M[:,3]))
for lam in (1.23,1.30,1.37):
    out={}
    for k,s in (("M",O),("C",G)):
        pts=[tuple(map(int,p.split(","))) for p in s.split()]
        r=np.array([solve(p,lam) for p in pts]); out[k]=r
    print("\nlambda=",lam)
    for k,r in out.items():
        dE,d=r[:,0],r[:,1]
        # distance to nearest node (d=0 or +-0.5), in units of lambda
        dist=np.minimum(np.abs(d),np.abs(np.abs(d)-.5))
        near=(dist<.125).sum()
        print(k,"n=%d near-node=%d near-antinode=%d"%(len(r),near,len(r)-near),"dE %.2f..%.2f"%(dE.min(),dE.max()),"d %.2f..%.2f"%(d.min(),d.max()), "meandE %.2f"%dE.mean())
        print(" hist d/lambda, 8 bins:",np.histogram(d,bins=8,range=(-.5,.5))[0])
    nM=(np.minimum(np.abs(out['M'][:,1]),np.abs(np.abs(out['M'][:,1])-.5))>=.125).sum()
    nC=(np.minimum(np.abs(out['C'][:,1]),np.abs(np.abs(out['C'][:,1])-.5))<.125).sum()
    print("deviating from node=Majorana / antinode=conventional:",nM+nC,"of 60")
    # antinode at |d|=.25 only / reading with d=0 node only
    d=np.r_[out['M'][:,1],out['C'][:,1]]; y=np.r_[np.ones(27),np.zeros(33)]
    best=max(((( (np.abs(((d-c+.25)%.5)-.25)<w)==y).sum(),c,w) for c in np.linspace(-.25,.25,101) for w in np.linspace(.05,.2,61)))
    print("best possible two-class split of period lambda/2 (any offset, any width): %d/60 correct, offset %.2f halfwidth %.2f"%best)

print("\nmost generous bound: each point takes whichever lambda best suits the paper's rule")
def pts(s): return [tuple(map(int,p.split(","))) for p in s.split()]
for lo,hi in ((1.23,1.37),(1.16,1.44)):
    bad=0
    for s,isM in ((O,True),(G,False)):
        for p in pts(s):
            ok=False
            for lam in np.linspace(lo,hi,57):
                d=solve(p,lam)[1]; dist=min(abs(d),abs(abs(d)-.5))
                ok|=(dist<.125)==isM
            bad+=not ok
    print("lambda free in [%.2f, %.2f]: still deviating %d of 60"%(lo,hi,bad))
# sensitivity to a 3 px marker-picking error at lambda=1.30
rng=np.random.default_rng(0); n=[]
for _ in range(500):
    bad=0
    for s,isM in ((O,True),(G,False)):
        for p in pts(s):
            d=solve(tuple(np.array(p)+rng.normal(0,3,2)),1.30)[1]
            bad+=(min(abs(d),abs(abs(d)-.5))<.125)!=isM
    n.append(bad)
print("3 px jitter: deviating",np.percentile(n,[2.5,50,97.5]))

print("\nlevel spacing by vortex type (permutation test on the difference of means)")
from scipy.stats import mannwhitneyu, fisher_exact
for lam in (1.23,1.30,1.37):
    m=np.array([solve(p,lam)[0] for p in pts(O)]); c=np.array([solve(p,lam)[0] for p in pts(G)])
    z=np.r_[m,c]; obs=m.mean()-c.mean()
    perm=np.array([(lambda s: s[:27].mean()-s[27:].mean())(rng.permutation(z)) for _ in range(20000)])
    print("lambda %.2f: Majorana %.2f+-%.2f, conventional %.2f+-%.2f meV (mean+-s.e.), p_perm=%.3f, p_MW=%.3f"%(lam,m.mean(),m.std(ddof=1)/27**.5,c.mean(),c.std(ddof=1)/33**.5,np.mean(abs(perm)>=abs(obs)),mannwhitneyu(m,c).pvalue))
```

With each point's λ drawn from N(1.30, 0.07 nm) independently of class (2000 draws, seed 1), exceptions are 12-24 (95%), median 18, minimum 8; the difference in mean δE (others minus zero-mode) is 0.15-0.27 meV (95%), with Mann-Whitney p < 0.05 in 87% of draws. The continuation below runs in the same session as the script (after it):

```python
from scipy.stats import mannwhitneyu
P_=pts(O)+pts(G); y=np.r_[np.ones(27),np.zeros(33)].astype(bool)
S=np.array([[solve(p,l) for p in P_] for l in (1.0,2.0)])   # solution is linear in lambda
rng=np.random.default_rng(1); diff=[]; pv=[]; bad=[]
for i in range(2000):
    lam=rng.normal(1.30,0.07,60)
    r=S[0]+(S[1]-S[0])*(lam-1)[:,None]; dE,d=r[:,0],r[:,1]
    diff.append(dE[~y].mean()-dE[y].mean()); pv.append(mannwhitneyu(dE[y],dE[~y]).pvalue)
    bad.append(((np.minimum(abs(d),abs(abs(d)-.5))<.125)!=y).sum())
print(np.percentile(diff,[0,2.5,50,97.5]), np.mean(np.array(pv)<.05), np.percentile(bad,[0,2.5,50,97.5]))
```

## Topic 5: lattice model (reviewer calculation)

**What the paper does.** SM Sec. 7: 2D Dirac Bogoliubov-de Gennes model on 90×90 sites in Kwant; discretization not stated.

**What standard practice requires.** A lattice Dirac operator needs its extra cones (doublers) removed or accounted for; one vortex then carries an odd number of zero modes while the bulk gap is open (textbook statements, not checked against a source in this run).

**Assessment.** Gap. Without doubler removal the reviewer's spectra match Fig. S14 and every zero level is fourfold. With a Wilson term of strength w the d = λ/4 zero mode survives:

| w | N | ΔP | lowest core-weighted level, d = λ/4 dislocated (units of Δ0) |
|---|---|---|---|
| 0 (doubled) | 90 | 0.15 | 0.051 |
| 0.3 | 90 | 0.15 | 0.009 |
| 1 | 90 | 0.15 | 0.0004 |
| 1 | 130 | 0.15 | 0.0002 |
| 1 | 90 | 0.08 | 0.0021 |
| 1 | 90 | 0.22 | 0.0007 |
| 2 | 90 | 0.15 | 0.0030 |

At w = 0.3 the extra cones are only weakly gapped. At w ≥ 1 the zero mode is a core-edge pair (finite size). Assumptions: square lattice of unit spacing, vortex at the lattice centre, open boundaries. The Wilson term breaks time reversal only at the zone corners; the hole block was built as -σy h* σy.

**Claims affected.** E-02, E-03.

**What would close it.** The authors' code.

The script:

```python
"""Lattice version of the SM Sec. 7 BdG model (reviewer's reconstruction; Kwant settings are not stated)."""
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
N=90; vF=3.0; D0=0.3; xi=10.0; EF=1.2; DP=0.15; Q=2*np.pi/15
s0=np.eye(2); sx=np.array([[0,1],[1,0]]); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1])
def build(case,rw):
    n=N*N; T=sp.diags([np.ones(N-1)],[1],shape=(N,N)); I=sp.identity(N)
    Tx=sp.kron(I,T); Ty=sp.kron(T,I)
    sinx=(Tx-Tx.T)/2j; siny=(Ty-Ty.T)/2j
    cosx=(Tx+Tx.T)/2; cosy=(Ty+Ty.T)/2
    kin=vF*(sp.kron(sinx,sx)+sp.kron(siny,sy))
    wil=rw*sp.kron(2*sp.identity(n)-cosx-cosy,sz)
    mu=EF*sp.identity(2*n)
    he=kin+wil-mu
    U=sp.kron(sp.identity(n),sy)
    hh=-(U@he.conj()@U)
    y,x=np.mgrid[0:N,0:N]-(N-1)/2; x=x.ravel(); y=y.ravel(); r=np.hypot(x,y)
    D=D0*np.tanh(r/xi)*np.exp(1j*np.arctan2(y,x))
    step=np.where(x<0,np.pi,0.0)
    if case=="d0": D=D+DP*np.sin(Q*x)
    if case=="d4_disl": D=D+DP*np.sin(Q*(x-15/4)+step)
    if case=="d4_nodisl": D=D+DP*np.sin(Q*(x-15/4))
    Dm=sp.kron(sp.diags(D),s0)
    return sp.bmat([[he,Dm],[Dm.conj().T,hh]]).tocsc(), r
for rw in (1.0,0.5,0.0):
    for case in ("none","d0","d4_disl","d4_nodisl"):
        H,r=build(case,rw)
        assert abs(H-H.conj().T).max()<1e-12
        w,v=eigsh(H,k=40,sigma=1e-7,which="LM")
        p=np.abs(v)**2; p=p[:2*N*N]+p[2*N*N:]; p=p[0::2]+p[1::2]
        core=p[r<18].sum(0)
        o=np.argsort(np.abs(w))
        incore=[(w[i]/D0,core[i]) for i in o if core[i]>0.5]
        print("rw=%.1f %-10s lowest all |E|/D0: %s"%(rw,case," ".join("%.4f(%.2f)"%(abs(w[i])/D0,core[i]) for i in o[:6])))
        print("                 core states E/D0: %s"%" ".join("%+.3f"%e for e,c in sorted(incore[:10])),flush=True)
```

## Topic 6: availability

**What the paper does.** Data deposit [70]; no code statement.

**What standard practice requires.** Data and analysis code for the headline results.

**Assessment.** The DOI resolves; contents not opened (host not allowed in this run), so completeness is unknown. No analysis or Kwant code is cited.

**Claims affected.** None.

**What would close it.** Listing of raw spectra, per-vortex table and code in the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | not enough detail to tell | Topic 6 |
| P-2 | uncertainties and calibration | departs | B-02, Topic 4 |
| P-3 | control without the effect | departs | B-01, B-05 |
| P-4 | ordinary alternatives measured | departs | B-01, B-04 |
| P-5 | processing described and robust | departs | Topics 1, 2 |
| P-6 | exceptional claims, strong evidence | departs | C-03, C-06 |
| P-7 | conclusions matched to results | departs | F-01, F-03 |
| P-8 | labels and values agree | departs | Topic 3, C-03 |
| P-9 | sample size and selection | departs | D-02, C-07 |
| P-10 | resolution against spacing | departs | C-01 |
| P-11 | order seen independently | departs | B-01 |
| P-12 | zero peak width and barrier | departs | C-03, C-04 |
| P-13 | assignment rule could fail | departs | C-01, C-07 |
| P-14 | positional uncertainty small | departs | D-02, D-03 |
| P-15 | doubling-free lattice model | departs | Topic 5, E-03 |

## Effect on verdicts

No verdict changed.
