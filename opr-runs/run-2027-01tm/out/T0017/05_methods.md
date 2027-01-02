# Phase 5: Methods deep-dive

## Topic 1: Identification of a chiral-anomaly term

**What the paper does.** Fits longitudinal MR at B ∥ c ∥ I with a Schlottmann term plus a parallel B² channel (§3.4, Fig. 3); compares with B ⊥ c, fitted with the Schlottmann term alone (§3.3).

**What standard practice requires.** Rotation of B relative to I with the excess following the expected angular law [C-001, C-002]; a test against current jetting [C-003]; control of the field–crystal anisotropy.

**Assessment.** Gap. No intermediate angle, no non-4f control MR, no B ⊥ I orientation that keeps the field–crystal direction (I ∥ c makes this impossible on these needles without a non-4f reference).

**Claims affected.** E-01, E-02, E-04.

**What would close it.** ρ(B, θ) on the Yb crystals, and B ∥ I MR of Y0.22 to 32 T.

## Topic 2: Resistivity fits and data processing

**What the paper does.** Symmetrized, binned isotherms; soft-ℓ1 fits; jackknife errors (§5.2, §5.6). Fit functions are in the missing supplement.

**What standard practice requires.** The decomposition tested against alternative forms of the extra term, with the parameters and uncertainties reported.

**Assessment.** Gap. The Kondo baseline fit and the residual statistics are sound and reproduce (Topic 3); the choice of B² is not tested; Bch has no uncertainties; no absolute resistivity is given.

**Claims affected.** C-02, C-04, C-05, C-08.

**What would close it.** A free-exponent fit per isotherm, unbinned data, uncertainties.

## Topic 3: Reviewer reanalysis of Figs. 2 and 3

**What was done.** Marker centres of Fig. 3a–c and the Schlottmann curve of Fig. 2a were read from the PDF's vector graphics (`pdftocairo -svg`), calibrated from the axis ticks. The same models were refitted with soft-ℓ1 loss for B ≥ 0.3 T. Standard error is sqrt(Σr²/(N − p)).

**Check against the paper.** Standard errors 1.13 / 0.31 pp (paper 1.18 / 0.32); Bch 110, 142 T (Yb0.48, 0.44 and 10 K; paper 110, 148) and 157, 333 T (Yb0.37, 0.44 and 2.7 K; paper 149, 338).

**Results.** Standard error in pp:

| Crystal, T | Kondo only | + parallel B² | + parallel \|B\| | − cB | − c√B | two Kondo scales | free n |
|---|---|---|---|---|---|---|---|
| Yb0.48, 0.44 K | 1.13 | 0.31 | 0.23 | 0.23 | 0.36 | 0.23 | 1.12 ± 0.08 |
| Yb0.48, 1.35 K | 0.99 | 0.24 | 0.19 | 0.19 | 0.31 | 0.19 | 1.21 ± 0.08 |
| Yb0.48, 2.7 K | 0.78 | 0.11 | 0.16 | 0.14 | 0.30 | 0.10 | 1.76 ± 0.07 |
| Yb0.48, 4.3 K | 0.60 | 0.34 | 0.36 | 0.35 | 0.42 | 0.34 | 2.8 ± 0.5 |
| Yb0.48, 10 K | 0.33 | 0.23 | 0.29 | 0.27 | 0.32 | 0.24 | 5.8 ± 1.1 |
| Yb0.37, 0.44 K | 0.57 | 0.43 | 0.42 | 0.42 | 0.42 | 0.41 | 0.9 ± 0.3 |
| Yb0.37, 1.35 K | 0.29 | 0.16 | 0.15 | 0.15 | 0.18 | 0.15 | 1.1 ± 0.3 |
| Yb0.37, 2.7 K | 0.17 | 0.15 | 0.16 | 0.16 | 0.17 | 0.15 | not fitted |

A single log-normal spread of the field scale gives 0.54 pp at 0.44 K, worse than B².

**Limits.** Data are the plotted, binned points; exponent errors are formal and residuals are correlated; all results assume the Schlottmann curve as the Kondo baseline. The ordering at 0.44 K was unchanged for fits from 1 T or 3 T upward, up to 25 T, and with squared loss.

**Phase 7 checks.** Axis calibration was re-derived from the tick paths. The digitized baseline matches an independently computed Bethe-ansatz j = 1/2 curve (Wiegmann–Tsvelick) to 0.0003 after one field scale, and refits with that curve give the same results. At 0.44 K the exponent is 0.8–1.4 across fit ranges (start 1–5 T, end 20–25 T) and 1.10–1.15 when the baseline shape is distorted to g^0.7–g^1.5. It depends on the Kondo scale: with B* held at 3 or 4 T it is 1.0 or 1.5, and at 5–8 T about 0.4–0.5, with worse fits. The formal errors understate this.

**Figure.** ![Residuals and fitted exponent](figures/reanalysis_exponent.png)

*Left: residuals of three fits to the 0.44 K data of Yb0.48. Right: fitted exponent of the parallel channel. Redrawn from points recovered from Fig. 3 of Dubbelman et al., arXiv:2611.03822v2.*

**Assessment.** Gap in the paper's model test.

**Claims affected.** C-02, C-08, B-05.

**What would close it.** The authors' own comparison on unbinned data.

**Fit code.** `fig3.json` holds the recovered points (field in T, Δρ/ρ0 in %, offsets removed); `schl.npy` the curve g(B/B*).

```python
import json,numpy as np
from scipy.optimize import least_squares
D=json.load(open('fig3.json'))
S=np.load('schl.npy'); lx=np.log(S[:,0]); gy=S[:,1]
def g(x):
    x=np.maximum(x,1e-9); return np.where(x<S[0,0], 0.0, np.interp(np.log(x),lx,gy))
u,w=np.polynomial.hermite_e.hermegauss(15); w=w/w.sum()
# all models return Delta rho/rho0 in percent
def m_sm(p,B):   return -p[0]*g(B/p[1])
def m_par2(p,B): r=1-p[0]/100*g(B/p[1]); return 100*(r/(1+r*(B/p[2])**2)-1)
def m_parL(p,B): r=1-p[0]/100*g(B/p[1]); return 100*(r/(1+r*B/p[2])-1)
def m_lin(p,B):  return -p[0]*g(B/p[1])-p[2]*B
def m_sqrt(p,B): return -p[0]*g(B/p[1])-p[2]*np.sqrt(B)
def m_two(p,B):  return -p[0]*g(B/p[1])-p[2]*g(B/p[3])
def m_dis(p,B):  return -p[0]*sum(wi*g(B/(p[1]*np.exp(p[2]*ui))) for ui,wi in zip(u,w))
def m_par2off(p,B): return m_par2(p,B)
models={'SM only':(m_sm,[[18,3],[25,5]],[0,0.01],[100,500]),
 'SM + parallel B^2 (paper)':(m_par2,[[16,3,110],[20,5,200]],[0,0.01,20],[100,500,3000]),
 'SM + parallel |B|':(m_parL,[[14,3,500],[20,5,2000]],[0,0.01,20],[100,500,1e6]),
 'SM - c*B':(m_lin,[[14,3,0.1],[20,5,0.05]],[0,0.01,0],[100,500,5]),
 'SM - c*sqrt(B)':(m_sqrt,[[10,3,1],[15,4,0.5]],[0,0.01,0],[100,500,20]),
 'SM, lognormal spread of B*':(m_dis,[[20,3,1],[25,8,2]],[0,0.01,0],[100,500,5]),
 'two SM components':(m_two,[[13,2.5,10,40],[10,2,10,15]],[0,0.01,0,1],[100,500,100,2000])}
def fit(f,starts,lo,hi,B,y):
    best=None
    for s in starts:
        r=least_squares(lambda p:f(p,B)-y,s,bounds=(lo,hi),loss='soft_l1',x_scale=np.maximum(np.abs(s),.1))
        if best is None or r.cost<best.cost: best=r
    res=f(best.x,B)-y
    return best.x,np.sqrt(np.sum(res**2)/(len(y)-len(best.x))),res
def run(key,names=None):
    a=np.array(D[key]); a=a[a[:,0]>=0.3]; B,y=a[:,0],a[:,1]
    out={}
    for n,(f,st,lo,hi) in models.items():
        if names and n not in names: continue
        p,se,res=fit(f,st,lo,hi,B,y)
        hb=res[B>20].mean()
        out[n]=(p,se,res)
        print(f'{key:18s} {n:28s} SE={se:.3f} pp  p={np.round(p,3)}')
    return out
```

## Topic 4: Heat capacity

**What the paper does.** Cp from 2.2 K, 0–9 T, two crystals (§5.3); Schotte–Schotte fit to ten fields; entropy with three phonon backgrounds (SI).

**What standard practice requires.** Data well below T_K for γ(0), or a stated model dependence.

**Assessment.** Sound for the enhancement at 2.2 K; gap for γ(0), which is about three times the highest measured value.

**Claims affected.** A-06, A-07.

**What would close it.** Heat capacity to 0.3 K.

## Topic 5: Structure, disorder and DFT

**What the paper does.** Room-temperature XRD; DFT+U+SOC on ordered P6/mmm Yb0.5Co3Ge3 with magnetic order.

**What standard practice requires.** The structure present at the measurement temperature. A distortion below about 95 K is reported for this compound [C-005, C-006].

**Assessment.** Gap.

**Claims affected.** D-05, D-06, E-03.

**What would close it.** Low-temperature XRD of these batches and the calculation in the measured structure.

## Topic 6: Availability

**What the paper does.** Names 4TU.ResearchData DOIs; refers to supplementary material.

**What standard practice requires.** Resolving identifiers and supplied supplement.

**Assessment.** Gap: DOIs unregistered on 2027-01-02; supplement absent from the arXiv record.

**Claims affected.** E-07, A-01, A-07, A-08, C-09.

**What would close it.** Publish the deposits and attach the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code reachable | departs | E-07; Topic 6 |
| P-2 | Uncertainties on fitted values | departs | C-05; Topic 2 |
| P-3 | Calibration, absolute resistivity | not enough detail to tell | Topic 2 |
| P-4 | Negative control, pre-specification | departs | E-01; Topic 1 |
| P-5 | Alternatives fitted or measured | departs | C-08, B-05; Topic 3 |
| P-6 | Processing described, robust | not enough detail to tell | Topic 2 |
| P-7 | Evidence for tier-3 claims | departs | E-01, E-03 |
| P-8 | Conclusions match results | departs | E-03, E-04, E-05 |
| P-9 | Consistency of samples, values | complies | A-01, C-03; D-05 for "at the Fermi level" |
| P-10 | Sample numbers, scatter | not enough detail to tell | Topic 2 (number of crystals per filling not stated) |
| P-11 | Angle dependence of anomaly | departs | E-02; Topic 1 |
| P-12 | Current jetting shown excluded | not enough detail to tell | C-09 |
| P-13 | Free exponent, Weyl node location | departs | C-02, E-02 |
| P-14 | γ(0) from low enough T | departs | A-06; Topic 4 |
| P-15 | DFT structure at measurement T | departs | D-05; Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 moved C-02 from Contradicted, Critical to Partially Supported, Major.
