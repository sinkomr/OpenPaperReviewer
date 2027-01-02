# Phase 5: Methods

## Topic 1: Lateral force calibration

**What the paper does.** Torsional Sader constant (kφ = 250 nN m), thermal-noise lateral sensitivity, in-plane bending in series, arm length 75 µm (Sec. IV.B).

**What standard practice requires.** Stated uncertainty, preferably with a check against an independent reference [C-001]; thermal method with bending and signal scaling handled [C-002].

**Assessment.** Gap. E is proportional to the lateral force factor, so its relative error carries directly into E. No uncertainty or independent check is given, and the arm length sits oddly with the 80 µm bead (B-07). Normal-force targets are quoted as 1 V = 394 nN (AP) and 703 nN (SE); one cantilever calibration cannot give both, so either the sensitivity differed between sessions or the voltage is wrong.

**Claims affected.** B-05, B-07, C-01, C-02.

**What would close it.** An uncertainty budget; the measured bead height; a check on one substrate with an independently calibrated lever.

## Topic 2: Displacement fit and data processing

**What the paper does.** Eq. 5: five parameters per frame, tracers inside Rex excluded, E the mean of Flat/F̂ over the loop (Sec. IV.E).

**What standard practice requires.** Stated exclusion rules, residuals and sensitivity to Rex (P-14, P-16).

**Assessment.** Sound model and reference frame; the in-plane effect of normal load vanishes at ν = 1/2. Gaps: treatment of frames with F̂ near zero (loop reversals), residual maps, field of view, mismatch at force minima (B-06). A tracer density of 0.06 /µm² gives thousands of tracers, so statistical noise is unlikely to limit E.

**Claims affected.** B-03, B-05, B-06, C-02.

**What would close it.** Flat/F̂ time series with exclusion rules; Fig. S7.

## Topic 3: Reference rheology and sampling

**What the paper does.** G′ at 0.05 rad/s, E = 3G′, ±5% (Sec. IV.C).

**Assessment.** Sound choice of frequency for the strain rate. Gap: number of films, loops and rheometer runs is not stated, so S40:1 AP (+22%) and S35:1 SE (-17%) cannot be assigned to method or sample.

**Claims affected.** C-01.

**What would close it.** Independent replicates with both methods on the same films.

## Topic 4: Depth sampled by the far-field fit (reviewer's calculation)

**What the paper does.** States an average over a top layer of thickness O(a) (Sec. III).

**Derivation.** For an incompressible half-space with a tangential surface force F, the solution is a Stokeslet of strength 2F, with strain e = (F·x)(I − 3nn)/(4πμr³). By reciprocity, a small change δμ(x) changes the surface displacement along unit vector d at point s by δu = −∫ 2 δμ e_F : e_d dV, where e_d is the strain from a unit force d at s, and e_F : e_d = (F·x1)(d·x2)(9c² − 3)/(16π²μ²r1³r2³), c the cosine between x1 and x2. With δμ constant in 0 < z < h this is evaluated by importance-sampled Monte Carlo (4×10⁶ points per azimuth, seven azimuths) and projected on the fit (F̂ plus uniform drift) over tracers with r > Rex in a square 243 µm wide. Check: h → ∞ returns the Cerruti field to within 0.5%.

**Result.** Weight of the top h in the fitted F̂ (1.0 = all), first order in δμ/μ; Monte Carlo and interpolation error about ±0.02.

| h (µm) | Rex 8 µm | Rex 16 µm | Rex 32 µm |
|---|---|---|---|
| 2 | 0.08 | 0.04 | 0.02 |
| 4 | 0.22 | 0.12 | 0.05 |
| 8 | 0.43 | 0.30 | 0.18 |
| 16 | 0.65 | 0.56 | 0.43 |
| 32 | 0.83 | 0.79 | 0.72 |
| 64 | 0.93 | 0.92 | 0.90 |

With a 120 µm field and Rex 16 µm the values at 8 and 16 µm rise to 0.45 and 0.74. With the 243 µm field and Rex 16 µm, half of the weight lies within 13 µm and 80% within 32 µm.

**Independent check (Phase 7).** Per wavevector k, the share of the surface response from z < h is 1 − exp(−2kh) for the transverse part and 1 − exp(−2kh)(2k²h² − 2kh + 1) for the longitudinal part. The inverse transforms are closed form. Refitting this exact field gives 0.03, 0.12, 0.31, 0.57, 0.80, 0.93 for Rex 16 µm, within 0.02 of the Monte Carlo values. Without the drift terms the weights are lower (0.16 at 8 µm). Assumptions: linear elasticity, weak contrast, Fig. 3 field width taken as the fitted field.

**Assessment.** Minor gap. With Rex ≈ 2a the half-weight depth is about 1.6a, so "O(a)" holds in order of magnitude, with a long tail. The depth follows the tracer radii, so varying Fn at fixed Rex does not profile depth. This does not affect homogeneous samples.

**Claims affected.** E-01, E-06, E-05.

**What would close it.** A bilayer measurement.

```python
import numpy as np
# First-order sensitivity of far-field surface displacement to a modulus change in a top layer z<h.
# Incompressible half-space, tangential point load along x at the origin: Stokeslet with doubled force.
# Strain e = F.x/(4 pi mu r^3) (I - 3 nn), hence e1:e2 = (F.x1)(d.x2)(9c^2-3)/(16 pi^2 mu^2 r1^3 r2^3).
rng=np.random.default_rng(1)
N=4_000_000
def sample(c,s,n):
    rho=s*np.tan(np.pi*rng.random(n)/2)
    ct=rng.random(n); st=np.sqrt(1-ct**2); ph=2*np.pi*rng.random(n)
    return c+np.c_[rho*st*np.cos(ph),rho*st*np.sin(ph),rho*ct]
def pdf(x,c,s):
    r2=((x-c)**2).sum(1); r=np.sqrt(r2)
    return (2*s/(np.pi*(s*s+r2)))/(2*np.pi*r2)
T=np.array([0.05,0.1,0.2,0.3,0.5,0.75,1,1.5,2,4,1e9])
phis=np.linspace(0,90,7)
W={}
for p in phis:
    c2=np.array([np.cos(np.radians(p)),np.sin(np.radians(p)),0.]); c1=np.zeros(3)
    x=np.vstack([sample(c1,.5,N//2),sample(c2,.5,N//2)])
    q=.5*pdf(x,c1,.5)+.5*pdf(x,c2,.5)
    v1=x; v2=x-c2; r1=np.linalg.norm(v1,axis=1); r2=np.linalg.norm(v2,axis=1)
    c=(v1*v2).sum(1)/(r1*r2)
    base=v1[:,0]*(9*c*c-3)/(r1**3*r2**3)/(16*np.pi**2)/q/N
    # du_d = -2 dmu  int e1:e2 dV  (F=1, mu=1)
    W[p]=np.array([[2*np.sum((base*v2[:,d])[x[:,2]<t]) for d in (0,1)] for t in T])
    u0=np.array([1+c2[0]**2,c2[0]*c2[1]])/(4*np.pi)
    print(p,'full-depth/u0', (W[p][-1]/u0.max()).round(3),'expected',(u0/u0.max()).round(3))
np.save('W.npy',np.array([W[p] for p in phis]))
W=np.array([W[p] for p in phis])
# project onto the fit (F_hat amplitude + uniform drift) over tracers in a 243 um square with r>16 um
g=np.linspace(-121.5,121.5,200); X,Y=np.meshgrid(g,g); r=np.hypot(X,Y); m=r>16
X,Y,r=X[m],Y[m],r[m]; ax,ay=np.abs(X),np.abs(Y); ph=np.degrees(np.arctan2(ay,ax))
u0x=(1+(X/r)**2)/r/(4*np.pi); u0y=(X*Y/r**2)/r/(4*np.pi)
A=np.zeros((2*X.size,3)); A[:X.size,0]=u0x; A[X.size:,0]=u0y; A[:X.size,1]=1; A[X.size:,2]=1
lT=np.log(T[:-1])
for h in [2,4,8,16,32,64,128]:
    t=h/r
    vals=[]
    for d in (0,1):
        Z=np.zeros((len(phis),X.size))
        for i in range(len(phis)):
            curve=np.r_[0,W[i,:-1,d],W[i,-1,d]]
            tt=np.r_[0,T[:-1],50]
            Z[i]=np.interp(t,tt,curve)
        idx=np.clip((ph/15).astype(int),0,5); f=ph/15-idx
        v=Z[idx,np.arange(X.size)]*(1-f)+Z[idx+1,np.arange(X.size)]*f
        v=v/r*(np.sign(X*Y) if d==1 else 1)
        vals.append(v)
    du=np.r_[vals[0],vals[1]]
    coef=np.linalg.lstsq(A,du,rcond=None)[0]
    coef_nod=(A[:,0]@du)/(A[:,0]@A[:,0])
    print(f'h={h:4d} um  weight in fitted F_hat: with drift {coef[0]:.2f}  no drift {coef_nod:.2f}')
```

The code above reproduces the Rex 16 µm column; change the half-width and Rex in the grid line for the others.

## Topic 5: Slip estimator

**What the paper does.** ΔX0 from the fitted force origin (Sec. II.C).

**What standard practice requires.** A no-slip control and, for partial slip, a measurement that separates it from contact-shape change [C-003, C-004].

**Assessment.** Gap (D-01, D-04). Backward moves of 2-3 µm in SE stick phases set an empirical floor as large as the reported pre-slip.

**Claims affected.** D-01, D-04, D-05.

**What would close it.** Bonded-contact control and synchronous contact imaging.

## Topic 6: Availability

**Assessment.** Gap: SI, datasets and movies are listed but were not available with the preprint; data are promised for later; fitting code is not mentioned.

**Claims affected.** B-04, C-03, C-05, C-06.

**What would close it.** Posting the SI, datasets and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Fit reproducible | not enough detail to tell | Topic 2 |
| P-3 | Consistent values and conditions | departs | Topic 1; C-03 |
| P-4 | Numbers recompute | complies | A-03, C-02 |
| P-5 | Figures match text | departs | B-06 |
| P-6 | Separate panels, separate data | complies | Figs 1-5 |
| P-7 | Controls | departs | Topic 5 |
| P-8 | Blinding or fixed analysis | not enough detail to tell | Topic 2 |
| P-9 | Alternatives tested | departs | D-04, D-05 |
| P-10 | Tier-3 evidence | not applicable | none |
| P-11 | Independent lines | departs | D-01 (slip); C-01 complies |
| P-12 | Conclusions match results | departs | E-06, C-01 |
| P-13 | Beyond limits | complies | C-01 |
| P-14 | Processing described | departs | Topic 2 |
| P-15 | Raw data shown | complies | Figs 2, 3 |
| P-16 | Robust to choices | not enough detail to tell | B-04 |
| P-17 | Replicates stated | departs | Topic 3 |
| P-18 | Effect sizes with uncertainty | complies | Figs 1, 5 |
| P-19 | Analysis choices disclosed | departs | Topic 2 |
| P-20 | Scatter versus noise | complies | Fig. 4 |
| P-21 | Uncertainty stated | departs | C-02 |
| P-22 | Uncertainty propagated | departs | Topic 1 |
| P-23 | Calibrations described | complies | Sec. IV.B |
| P-24 | Lateral calibration check | departs | Topic 1 |
| P-25 | Thermal calibration conditions | not enough detail to tell | Topic 1 |
| P-26 | Partial slip separated | departs | Topic 5 |
| P-27 | Sampled depth established | departs | Topic 4 |
| P-28 | Surface stress in JKR | not enough detail to tell | A-02, E-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 split E-01 and re-rated it (07_verification.md).
