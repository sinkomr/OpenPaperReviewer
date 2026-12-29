# Phase 5: Methods deep-dive

## Topic 1: Reciprocal-space mapping and processing

**What the paper does.** Three rotation scans at 115 and 300 K, saturated frames masked and refilled, merged, sheared to r.l.u. (App. A).

**What standard practice requires.** Quantitative use of diffuse intensity [C-012] needs background, absorption, polarization and Lorentz corrections and a resolution estimate.

**Assessment.** Sound for seeing the pattern; the two temperatures are a good internal check. Gap for intensity ratios across |Q| or l: corrections and background are not described.

**Claims affected.** B-02, E-03, E-05.

**What would close it.** State the corrections; show background-subtracted halo intensities for all reflections used.

## Topic 2: Symmetry (orbit) analysis

**What the paper does.** Contrast |ΔF|² per orbit for c displacements (Eqs. 2, 3; Tables I, A1).

**What standard practice requires.** Exclusions shown by calculation; all data classes (odd and even l) used together.

**Assessment.** The algebra for 2b, 2d and 4f was recomputed and holds. Gaps: 6h and 12k dismissed without calculation; only c displacements; only odd l used to select antipolar states.

**Claims affected.** C-04, C-05, C-06, C-07.

**What would close it.** A joint fit over orbits, directions and l.

## Topic 3: Monte Carlo model and comparison with data

**What the paper does.** Potts model on 200³ cells, J/kBT tuned to the width, amplitudes chosen, 20 realizations (p. 8–10; Note S1).

**What standard practice requires.** A stated state set, a fit or residual against data, and uncertainties [C-012].

**Assessment.** The averaging and windowing are reasonable and explained. Gaps: Ga2 states and their coupling to Ga4 are not stated; amplitudes are not fitted; no intensity overlay. Because all Potts states are equivalent, every pair of states has the same correlation function, so the diffuse weight at each G is just the variance of F over the state set. That allows the check below without Monte Carlo.

**Claims affected.** D-03, D-05, D-08, D-09, D-11.

**What would close it.** Publish the state table and code; fit amplitudes and state fractions.

## Topic 4: Width and correlation length

**What the paper does.** One FWHM (0.45 r.l.u.) at (2,−1,15), inverted (p. 10, Fig. 5).

**What standard practice requires.** A line-shape fit, the reciprocal metric, and a stated definition.

**Assessment.** Gap: 1 r.l.u. along K is 4π/(√3a); 2π/FWHM is 11 Å, 1/HWHM is 3.6 Å, against the 13 Å quoted.

**Claims affected.** E-03, E-04.

**What would close it.** Fits to several halos with resolution and uncertainty.

## Topic 5: Data and code availability

**What the paper does.** No availability statement; in-house code.

**What standard practice requires.** Data or code, or enough detail to rebuild the analysis.

**Assessment.** Gap (P-1): the simulation cannot be repeated from the text.

**Claims affected.** D-03, D-08, D-09.

**What would close it.** Deposit the reciprocal-space volumes and simulation inputs.

## Reviewer calculation (supports C-04, D-03, D-08, D-09, E-01, E-04)

Assumptions: c displacements only; kinematic scattering; c = 23.07 Å (from the paper’s Å values); a = 5.80 Å (assumed: the paper states no a); 4f z = 0.19 and 12k coordinates from the isostructural aluminate [C-001]; the Ga2–Ga4 coupling is this review’s reconstruction, not the authors’. The D-09 zero is exact and needs none of the coordinates except x = y = 0 and the 4f in-plane positions.

```python
import numpy as np, itertools
a, c = 5.80, 23.07
def o4f(z):                       # paper's App. B site order
    return np.array([(1/3,2/3,z),(2/3,1/3,z+.5),(2/3,1/3,-z),(1/3,2/3,.5-z)])
ga2 = np.array([(0,0,.25),(0,0,.75)])
def fGa(G):                       # Cromer-Mann form factor of Ga
    h,k,l = G; s2 = (4*(h*h+h*k+k*k)/(3*a*a) + (l/c)**2)/4
    A = [15.2354,6.7006,4.3591,2.9623]; B = [3.0669,.2412,10.7805,61.4135]
    return sum(x*np.exp(-y*s2) for x,y in zip(A,B)) + 1.7189
def F(G, pos, sig, d):
    r = pos.copy(); r[:,2] += d*np.array(sig)
    return fGa(G)*np.exp(2j*np.pi*(r@G)).sum()
# (Ga2 state, Ga4 state): one-to-one coupling that reproduces the quoted 2.6
S = [((1,1),(1,-1,1,-1)), ((1,-1),(1,-1,-1,1)), ((-1,1),(-1,1,1,-1)), ((-1,-1),(-1,1,-1,1))]
def diffuse(G, states, d4=.002, flip=1):
    v = np.array([F(G,ga2,g2,.0141)+F(G,o4f(.19),flip*np.array(g4),d4) for g2,g4 in states])
    return np.mean(abs(v)**2) - abs(v.mean())**2
for d4, flip in [(0,1),(.001,1),(.002,1),(.003,1),(.005,1),(.002,-1)]:
    print(d4, flip, diffuse((2,-1,15),S,d4,flip)/diffuse((2,-2,15),S,d4,flip))
print("L=14", [round(float(diffuse((2,K,14),S))) for K in range(-4,3)])
# all cells antipolar on Ga2 and Ga4: diffuse weight at even l, h-k=3n
AA = [(g2,g4) for g2 in [(1,-1),(-1,1)] for _,g4 in S]
print("antipolar only, (2,-1,14):", diffuse((2,-1,14), AA))
# 12k orbit (x near 1/6), c displacements +-1, averaged over symmetry images of (h,k)
def k12(x=.1674, z=.6082):
    up = [(p[0],p[1],z) for p in [(x,2*x),(-2*x,-x),(x,-x)]]
    up += [(-p[0],-p[1],z+.5) for p in up]
    return np.array(up + [(-p[0],-p[1],-p[2]) for p in up])
def images(h,k):
    out = []
    for u,v in ((h,k),(k,h)):
        for _ in range(6): out.append((u,v)); u,v = -v,u+v
    return out
hk = [(h,k) for h in range(-4,5) for k in range(-4,5) if 0 < h*h+h*k+k*k <= 16]
V = 1.0-2*((np.arange(2**12)[:,None] >> np.arange(12)) & 1)
A = np.array([np.mean([abs(V @ np.exp(2j*np.pi*(k12()@(u,v,15))))**2 for u,v in images(h,k)],axis=0) for h,k in hk])
three = np.array([(h-k)%3==0 for h,k in hk])
n3, other = A[three].mean(0), A[~three].mean(0)
r = np.where(n3 > .1*n3.max(), n3/np.maximum(other,1e-9), 0)
print("12k best 3n/other at l=15:", r.max())
d010 = a*3**.5/2
print("2pi/FWHM = %.1f A, 1/HWHM = %.1f A" % (d010/.45, d010/(np.pi*.45)))
```

The 12k + Ga2 numbers in C-04 (1.2 at Δz = 0.012, 1.6 at 0.004) use states (Ga2 polar, no 12k shift) and (Ga2 antipolar locked to ±one 12k pattern), keeping patterns with an l = 14 ratio within 0.8–1.25. Run after the script above:

```python
import numpy as np
pos=k12(); W=1.0-2*((np.arange(2**12)[:,None]>>np.arange(12))&1)
G2=[(1,1),(1,-1),(-1,1),(-1,-1)]
hk=[(h,k) for h in range(-4,5) for k in range(-4,5) if 0<h*h+h*k+k*k<=16]
t=np.array([(h-k)%3==0 for h,k in hk])
ims=sorted(set(q for p in hk for q in images(*p)))
def run(d12,l):
    R={}
    plus=np.exp(2j*np.pi*l*d12*W); 
    for h,k in ims:
        G=(h,k,l); f=fGa(G); ph=np.exp(2j*np.pi*(pos@G))
        base=[F(G,ga2,g,.0141) for g in [(1,1),(-1,-1),(1,-1),(-1,1)]]
        zero=f*ph.sum(); p=f*(plus@ph); m=f*(plus.conj()@ph)
        v=np.stack([np.full(len(W),base[0]+zero),np.full(len(W),base[1]+zero),base[2]+p,base[3]+m])
        R[h,k]=np.mean(abs(v)**2,0)-abs(v.mean(0))**2
    A=np.array([np.mean([R[q] for q in images(*x)],axis=0) for x in hk])
    def g2(x):
        v=np.array([F((*x,l),ga2,g,.0141) for g in G2]); return np.mean(abs(v)**2)-abs(v.mean())**2
    g=np.array([g2(x) for x in hk])
    return A[t].mean(0)/A[~t].mean(0), g[t].mean()/g[~t].mean()
for d in (.012,.004):
    a15,g15=run(d,15); a14,g14=run(d,14)
    ok=(a14/g14>.8)&(a14/g14<1.25); j=np.where(ok)[0][np.argmax(a15[ok])]
    print("12k+Ga2", d, round(float(a15[j]),2), "l=14:", round(float(a14[j]),2))
```

The 6h and 12k O values (3.5, 4.0) use the same pattern search with z = 0.25 (x = 0.1815) and z = 0.0533 (x = 0.1527) from [C-001].

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties on key numbers | departs | D-08, E-03 |
| P-3 | TDS and artefact controls | complies | B-04 |
| P-4 | Alternative models tested | departs | C-04, C-05 |
| P-5 | Processing and corrections described | not enough detail to tell | Topic 1 |
| P-6 | Evidence matches strong wording | departs | C-05, D-09 |
| P-7 | Text, tables, figures consistent | departs | D-09, E-04 |
| P-8 | Number of reflections and crystals | not enough detail to tell | B-02 |
| P-9 | Quantitative model comparison | departs | D-05, D-09 |
| P-10 | Correlation-length convention | departs | E-03 |
| P-11 | State set specified | departs | D-03, Topic 3 |
| P-12 | Amplitudes against displacement parameters | not enough detail to tell | C-04, D-08 |

## Effect on verdicts

No verdict changed.
