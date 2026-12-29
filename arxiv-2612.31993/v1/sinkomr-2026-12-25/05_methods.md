# 05 Methods deep-dive

## Topic 1: Samples and structural characterisation

**What the paper does.** One as-grown (X) and one annealed (Y) crystal; XRD, Laue, HRTEM, SAED, XPS, EDS, R(T) (pp. 3-4, SI-1 to SI-3).
**What standard practice requires.** Period from real and reciprocal space that agree; bulk phase fraction; consistent dimensions.
**Assessment.** Sound for the X modulation (HRTEM, SAED and several areas agree on a roughly 2.5-2.9 nm period). Gaps: Y's 14 Å period disagrees with its SAED; XPS arithmetic fails; dimensions and masses are inconsistent; Y has a very broad transition (R/RN ≈ 0.9 at 80 K, SI-3), its Tc is 77.4 K in the text and 74.4 K in the SI-3 caption.
**Claims affected.** A-01, A-02, A-04, A-07.
**What would close it.** Indexed SAED profiles, bulk susceptibility, corrected dimensions.

## Topic 2: Magnetometry and Bean analysis

**What the paper does.** M(H) loops; Jc from loop width; Fp = JcH.
**What standard practice requires.** Instrument, field direction, sweep protocol, sample volume, the Bean expression [C-005].
**Assessment.** Gap: instrument, field direction, sweep rate and step are not stated; absolute M and Jc do not agree with the sample dimensions; the 10 K axis (×10⁷ A/m) is out of line with other temperatures. The features in X do recur over temperature and field polarity, which the data show.
**Claims affected.** A-07, B-01, B-02, B-05, B-06.
**What would close it.** Protocol, raw data, a reference sample run with the same field steps.

## Topic 3: Detrending

**What the paper does.** Subtracts a "100-point smoothed average" and plots σδM (p. 5, SI-6).
**What standard practice requires.** Stated window, noise floor, robustness to baseline choice.
**Assessment.** Gap: the drawn baseline is a coarse line that departs from the data near 0.3 T; σ window unstated; Y structure persists above Hirr, which marks it as not arising from vortex pinning.
**Claims affected.** B-07, B-08, C-04, C-07.
**What would close it.** Code, several baselines, noise measured above Tc.

## Topic 4: Matching analysis

**What the paper does.** r = 1/n with n = round(a0/λsm); Table II decomposes n; compares with model filling.
**What standard practice requires.** Matching fields from the pinning-site density, f = H/Hφ [C-001, C-002].
**Assessment.** Gap. Recomputed from Table I (λsm = 2.879 nm; Hφ = Φ0/λsm² = 250 T):

| H (T) | a0 (nm) | a0/λsm | n listed | f = H/Hφ |
|---|---|---|---|---|
| 0.039 | 246.87 | 85.8 | 82 | 1/6400 |
| 0.071 | 182.85 | 63.5 | 64 | 1/3500 |
| 0.083 (20 K) | 169.63 | 58.9 | 64 | 1/3000 |
| 0.27 | 94.06 | 32.7 | 32 | 1/930 |
| 3.09 | 27.80 | 9.7 | 10 | 1/81 |

**Claims affected.** B-08, C-01, C-02, D-03, D-04.
**What would close it.** A stated pinning cell, predicted fields, angle dependence.

## Topic 5: Monte Carlo model

**What the paper does.** Lattice gas, square array of point pins (SI-8).
**What standard practice requires.** The modelled landscape matches the measured one; plotted values follow from the stated energy.
**Assessment.** Step positions are reproducible. Gaps: a 1D modulation is modelled as a 2D point array; p = 3 and p = 4 curves are offset by +30 and +60 without saying so. Recomputed against plotted δε (read from Fig. 4a, about ±10 %): p = 3, 2 vortices: −9.5 vs ≈ 20; p = 4, 2 vortices: −8.8 vs ≈ 51; p = 3 step at 16→17: 16.0→34.6 vs ≈ 46→65; p = 4 step at 9→10: 3.2→17.4 vs ≈ 63→77; p = 2 at 18 vortices: 21.7 vs ≈ 21. The rerun used one seed and a short annealing schedule.
**Claims affected.** D-01, D-02, D-05.
**What would close it.** Code, unshifted plot, a stripe-potential simulation.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** One crystal per condition; λsm has an uncertainty, n is given as ± 2; no data or code statement.
**What standard practice requires.** Repeat crystals; propagated uncertainty; data access.
**Assessment.** Gap: 6.6 % on λsm is about ±6 at n = 86, and ±2 is unexplained.
**Claims affected.** B-08, C-02, C-05.
**What would close it.** Further crystals and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | M(H) data availability | departs | Topic 6 |
| P-2 | Methods rewritable | departs (detrending); partly complies (Monte Carlo) | Topics 3, 5 |
| P-3 | Uncertainties propagated | departs | B-08; Topic 6 |
| P-4 | Magnetometer described | departs | Topic 2 |
| P-5 | Control without modulation | departs: Y differs in much else | C-02, C-05 |
| P-6 | Instrumental alternatives tested | departs | C-02, C-04 |
| P-7 | Baseline robustness | departs | B-07; Topic 3 |
| P-8 | Model values processed | departs | D-01 |
| P-9 | Evidence for tier-3 claims | departs | B-08, C-02 |
| P-10 | Same values everywhere | departs | A-07, B-04, B-06 |
| P-11 | Derived numbers recompute | departs | A-02, A-07, B-08, D-03 |
| P-12 | Figures match text | departs | A-04, D-01, D-02 |
| P-13 | Number of crystals and loops | departs: one crystal each | Topic 6 |
| P-14 | Predicted matching fields | departs | C-01, D-03 |
| P-15 | SAED versus real-space period | X complies; Y departs | A-03, A-04 |
| P-16 | M, volume, Jc consistency | departs | A-07 |
| P-17 | Scaling exponents reported | departs | B-03 |
| P-18 | Output follows energy function | departs for p = 3, 4 offsets | D-01 |

Also seen: the insets of Fig. 3b and 3d are labelled 15 K inside panels for 22.5 K and 65 K.

## Effect on verdicts

No verdict changed.

## Appendix: script for the Monte Carlo rerun (Topic 5)

```python
import numpy as np
rng=np.random.default_rng(1)
L=12; t=np.linspace(0,12,4001)
def K0(x): return np.trapezoid(np.exp(-np.outer(x,np.cosh(t))),t,axis=1) if hasattr(np,'trapezoid') else np.trapz(np.exp(-np.outer(x,np.cosh(t))),t,axis=1)
xy=np.array([(i,j) for i in range(L) for j in range(L)])
d=np.abs(xy[:,None,:]-xy[None,:,:]); d=np.minimum(d,L-d); r=np.hypot(d[...,0],d[...,1])
u,inv=np.unique(r,return_inverse=True)
v=np.zeros_like(u); v[u>0]=5*K0(u[u>0]/4)
V=v[inv].reshape(r.shape); np.fill_diagonal(V,0)
def E(occ,U): return U[occ].sum()+0.5*V[np.ix_(occ,occ)].sum()
def anneal(N,U,init=None,sw=300):
    n=len(U); o=np.zeros(n,bool)
    if init is not None: o[init]=True
    while o.sum()<N: o[rng.choice(np.where(~o)[0])]=True
    f=V@o
    e=E(np.where(o)[0],U); best=(e,o.copy())
    for T in np.geomspace(8,0.02,sw):
        for _ in range(max(N,20)):
            oc=np.flatnonzero(o); a=oc[rng.integers(len(oc))]
            em=np.flatnonzero(~o); b=em[rng.integers(len(em))]
            dE=U[b]-U[a]+f[b]-f[a]-V[a,b]
            if dE<0 or rng.random()<np.exp(-dE/T):
                o[a]=False;o[b]=True; f+=V[:,b]-V[:,a]; e+=dE
                if e<best[0]-1e-9: best=(e,o.copy())
    return best
for p in (2,3,4):
    U=np.where((xy[:,0]%p==0)&(xy[:,1]%p==0),-10.0,0.0)
    Es={0:0.0}; prev=None; out=[]
    for N in range(1,41):
        e,o=anneal(N,U,prev,150); prev=np.flatnonzero(o); Es[N]=e
    print('p',p,' '.join(f'{N}:{Es[N]-Es[N-1]:.1f}' for N in range(1,41)),flush=True)
```
