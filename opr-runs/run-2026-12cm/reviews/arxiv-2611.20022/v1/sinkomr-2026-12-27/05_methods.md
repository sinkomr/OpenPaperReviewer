# Methods deep-dive

## Topic 1: the diffraction model and what g means

**What the paper does.** Fits Eq. 12 to each pattern: a paracrystalline bundle of hollow carbon cylinders, Porod term, exponential, constant (p.3–4, p.7).

**What standard practice requires.** An adsorbate that scatters coherently has to be in the model, or removed by contrast; otherwise its position is absorbed into the structural parameters [C-002].

**Assessment.** Gap. The real-space paracrystal treatment of the bare bundle is well constructed and reproduces the pristine data (Fig. 2). Under load, H2 is absent from the model. No H2 amount, site or contrast enters. Printed formula errors (lattice constant, pair distance unit) do not appear to have entered the fit.

**Claims affected.** B-01, B-02, B-04, B-05, B-10.

**What would close it.** D2/H2 contrast variation, or adsorbate density at interstitial, groove, surface and intratube sites as fit components.

## Topic 2: test of the omitted hydrogen term (review calculation)

**Approach.** Synthetic patterns were generated from Eq. 6–12 with Table 1 values and 31 tubes, the gap fixed at 3.07 Å, plus H2 coherent scattering (b = −7.48 fm per molecule, against 6.646 fm for C). The carbon-only model was then fitted with g, σp, amplitude and background free. wt% is taken per carbon mass. This is a calculation, not a reanalysis of the data.

| H2 (wt%) | Δg, interstitial sites (Å) | Δg, outer surface (Å) | Δg, inside tubes (Å) |
|---|---|---|---|
| 0.3 | −0.06 to −0.07 | −0.15 | +0.06 |
| 1 | −0.19 to −0.31 | −0.52 to −0.55 | +0.19 to +0.20 |
| 2 | −0.45 to −1.56 | −1.04 to −1.14 | +0.34 to +0.36 |
| 3 | at fit bound (−1.57) | −1.55 or at bound | +0.51 to +0.56 |

Ranges span fit windows up to 0.8 and 2.0 Å⁻¹ (and, for interstitials, two inelastic amplitudes).

**Assumptions and sensitivity.** (i) H2 location decides the sign. (ii) The effect grows roughly with loading in the beam, which the paper did not measure. (iii) Interstitial H2 is a point column at each triangle centre, surface H2 a uniform shell 3 Å outside the outer wall, intratube H2 a uniform disk of radius R−3 Å. (iv) Resolution is taken as σ = 0.12 Q; σg = 0. (v) Mixtures of sites would partly cancel. (vi) Large negative shifts come with poor residuals and would be noticed; they show that the term is not negligible, not that the real fits are wrong by that amount.

**Reading.** The omitted term can move g by as much as, or more than, the reported 0.2–0.4 Å. If the H2 is where the paper says (interstitials), the bias is toward smaller g, so the expansion is not an artefact of this term but its size is unreliable. If much H2 sits inside opened tubes, the whole rise could arise with no expansion. The paper does not say whether the tubes are open.

**What would falsify this concern.** A fit including the adsorbate, or D2 data, giving the same g(P).

**Claims affected.** B-02, B-04, B-05.

## Topic 3: inelasticity and background

**What the paper does.** One exponential plus a constant in place of Gudrun's inelasticity procedure (p.2); these float with g.

**What standard practice requires.** A validated correction, or evidence that the structural parameter does not depend on the background form. The advanced procedure the paper says it could not use is Soper's (ref [34]); its abstract states that the physical model is not yet accurate enough for quantitative corrections and offers an empirical method instead [C-012].

**Assessment.** Gap. The paper itself reports that the peak maximum gives different, linear trends and attributes this to the background (p.7). No correlation matrix, alternative background or fit-window test is shown. Fitted γ, Ain and bck under load are not listed.

**Claims affected.** B-01, B-04, B-06, B-07.

**What would close it.** g(P) for two or three background forms and Q windows, with the parameter correlations.

## Topic 4: protocol, sample state and uptake

**What the paper does.** One 339 mg sachet: pristine at room temperature, ramp at 77 K, then 50 K; vacuum-only final desorption at 77 K; no concurrent uptake measurement; the fabric was found compacted afterwards (p.2, p.7, p.10).

**What standard practice requires.** A known loading for each pattern, a re-measured zero point between temperatures, and a check that the sample returns to its initial state.

**Assessment.** Gap. Adsorption and desorption points agreeing argues against a large irreversible drift within each loop. The pristine reference is at room temperature and may not be the right zero for 50 and 77 K. Equilibration time per point is not given. The irreversible compaction is not located in time.

**Claims affected.** B-07, B-08, F-05.

**What would close it.** Zero-load patterns at each temperature before and after each loop; volumetric uptake on the same sachet.

## Topic 5: the 2D simulations

**What the paper does.** Disk MD with σ scanned, ~10 ns metastability window, Monte Carlo checks at a few points (p.5–9).

**What standard practice requires.** Interaction parameters fixed by the physical system, time-dependence of the loop, and barriers compared with experimental times.

**Assessment.** Sound as an illustration: simple potential, explicit equilibrium crosses, the timescale stated. Gap as an explanation of the material: tuned σ, narrow window, no rate analysis, different σ for rigid and flexible, 1800 Da mass. Error-bar meaning and repeat number are not stated.

Barrier check: 2 × 4ε[(σ/r)¹² − (σ/r)⁶] at r = 1.70 Å gives +25 meV and the wells −80 meV, matching Fig. 5. Widening the gap by 0.3 Å (r = 1.85 Å) gives −73 meV at the midpoint, so the barrier nearly vanishes. Hop rates Γ = ν exp(−ΔE/kT), ν = 10¹²–10¹³ s⁻¹, ΔE = 0.105 eV: 3×10¹–3×10² s⁻¹ (50 K), 10⁵–10⁶ s⁻¹ (77 K), 3×10⁸–3×10⁹ s⁻¹ (150 K).

**Claims affected.** C-03, E-03 to E-08.

**What would close it.** Loop width against run length; barriers at the measured geometry.

## Topic 6: atomistic simulation

**What the paper does.** AIREBO MD of 19 DWCNTs up to 800 K and 150 ns; no H2 entry (p.5, p.7).

**Assessment.** Gap: the null is not explained (closed or periodic tubes leave only side entry through slits). It leaves open how H2 reaches interstitials in the material: tube ends, defects, bundle disorder and polydispersity are candidates, and any of them would change the barrier picture.

**Claims affected.** C-02, C-03, E-08.

**What would close it.** Runs with H2 pre-placed in channels, and with a polydisperse or defective bundle.

## Topic 7: availability

**What the paper does.** No data or code statement; the video it cites is absent.

**Assessment.** Gap. Raw NIMROD patterns, fit code and simulation inputs would let these questions be answered.

**Claims affected.** E-07.

**What would close it.** Deposit with DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties and systematics | departs | B-05; Topic 1–3 |
| P-3 | Pressure and resolution calibration | complies (manometer accuracy and resolution stated) | §2 |
| P-4 | Non-adsorbing or contrast control | departs | B-04; Topic 1 |
| P-5 | Alternatives tested | departs | B-02, B-03, E-05 |
| P-6 | Processing described and robust | departs | Topic 3 |
| P-7 | Conclusions matched to results | departs | B-10, E-08 |
| P-8 | Values consistent and recomputable | departs | A-03, A-04, A-06, B-05, B-06, D-01 |
| P-9 | Sample number and repeats | not enough detail to tell (one sample; simulation repeats unstated) | Topic 4, 5 |
| P-10 | Adsorbate in diffraction model | departs | Topic 1, 2 |
| P-11 | Inelasticity correction validated | departs | Topic 3 |
| P-12 | Barriers against experimental timescale | departs | E-08; Topic 5 |
| P-13 | Size parameter and time convergence | departs | C-03, D-02; Topic 5 |

## Effect on verdicts

No verdict changed; the Phase 3 verdicts already include these results.

## Appendix: calculation code (NumPy, SciPy)

`sim.py` (interstitial sites):

```python
import numpy as np
from scipy.special import j0, roots_genlaguerre, gamma as G
from scipy.optimize import least_squares

R0, H, X1W, XFN, G0, SP = 9.65, 3.6, 0.4, 0.75, 3.07, 0.17
BC, BH2 = 6.646, -7.48          # coherent lengths, fm
Q = np.arange(0.12, 2.0, 0.01)
RHOA = 4/(3*np.sqrt(3)*1.42**2)

def lattice(n2max=7):
    p = [(i + j/2, j*np.sqrt(3)/2) for i in range(-6, 7) for j in range(-6, 7)]
    return np.array([x for x in p if x[0]**2+x[1]**2 <= n2max+1e-6])

T = lattice()
def interstitials(T):
    out = []
    n = len(T)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                a, b, c = T[i], T[j], T[k]
                if max(np.linalg.norm(a-b), np.linalg.norm(a-c), np.linalg.norm(b-c)) < 1.01:
                    out.append((a+b+c)/3)
    return np.array(out)
S = interstitials(T)

def radii(sp, n=40):
    k = 1/sp**2
    x, w = roots_genlaguerre(n, k-1)
    return x*R0/k, w/w.sum()

def amplitude(q, sp):
    r, w = radii(sp)
    a = 2*np.pi*RHOA*(r[:, None]*j0(np.outer(r, q)) + (1-X1W)*(r+H)[:, None]*j0(np.outer(r+H, q)))
    return w @ a, w @ a**2

def interference(q, g, sp, wt=0.0):
    """coherent intensity minus self term, per carbon, H2 optionally in interstitials"""
    d = 2*(R0+(1-XFN)*H)+g
    m1, m2 = amplitude(q, sp)
    nc = 2*np.pi*RHOA*(R0 + (1-X1W)*(R0+H))          # C per unit length per tube
    pos = T*d
    f1 = [m1*BC]*len(T)
    if wt:
        nh = wt/100*12.011/2.016*nc*len(T)/len(S)    # H2 per unit length per site
        pos = np.vstack([T*d, S*d])
        f1 += [np.full_like(q, nh*BH2)]*len(S)
    f1 = np.array(f1)
    r = np.linalg.norm(pos[:, None]-pos[None], axis=2)
    sig2 = 2*(sp*R0)**2 * r/(2*R0+g)
    tot = np.zeros_like(q)
    for iq, qq in enumerate(q):
        M = np.exp(-sig2*qq**2)*j0(r*qq)
        np.fill_diagonal(M, 0)
        tot[iq] = f1[:, iq] @ M @ f1[:, iq]
    tot += len(T)*m2*BC**2
    if wt:
        tot += len(S)*(f1[-1]**2)
    return tot/(len(T)*nc*BC**2) - 1

qf = np.arange(0.02, 3.0, 0.01)
K = np.exp(-0.5*((Q[:, None]-qf[None])/(0.12*Q[:, None]))**2)
K /= K.sum(1, keepdims=True)
def model(g, sp, wt=0.0):
    dw = np.exp(-(0.1**2)*qf**2/3)
    return K @ (dw*interference(qf, g, sp, wt))

BASE = model(G0, SP)
SCALE = 4.0/BASE[np.argmin(abs(Q-0.30))]
AP, AIN, GAM = 6e-4, 1.6, 4.0
def bg(ap, ain, gam, b): return ap/Q**4 + ain*np.exp(-gam*Q) + b

def fit(data, qmax, fix_sp=None):
    m = Q <= qmax
    def res(p):
        g, sp, a, ap, ain, gam, b = p
        if fix_sp: sp = fix_sp
        return (a*model(g, sp) + bg(ap, ain, gam, b) - data)[m]
    p0 = [G0, SP, SCALE, AP, AIN, GAM, 0]
    lb = [1.5, 0.08, 0, 0, 0, 0.5, -3]; ub = [6, 0.35, 10*SCALE, 0.01, 40, 30, 3]
    s = least_squares(res, p0, bounds=(lb, ub), x_scale=[0.2, 0.03, SCALE/5, 3e-4, 1, 1, .2])
    return s.x, np.sqrt(np.mean(s.fun**2))

for ain in (1.6, 5.0):
    print(f"inelastic amplitude {ain}")
    for wt in (0, 0.3, 1, 2, 3):
        data = SCALE*model(G0, SP, wt) + bg(AP, ain, GAM, 0)
        pk = (Q > 0.22) & (Q < 0.38)
        clean = SCALE*model(G0, SP, wt)
        for qmax in (0.8, 2.0):
            p, rms = fit(data, qmax)
            print(f" wt={wt} qmax={qmax} g={p[0]:.3f} dg={p[0]-G0:+.3f} sp={p[1]:.3f} A/A0={p[2]/SCALE:.2f} rms={rms:.4f} Ipk(no bg)={clean[pk].max():.2f}")
```

`ext.py` (outer surface; run beside sim.py):

```python
import numpy as np
exec(open('sim.py').read().split("for ain in")[0])
d = 2*(R0+(1-XFN)*H)+G0
rs = (R0+H+3.0)/d                       # H2 centre-to-axis distance, lattice units
def surface():
    out = []
    for c in T:
        for t in np.linspace(0, 2*np.pi, 60, endpoint=False):
            p = c + rs*np.array([np.cos(t), np.sin(t)])
            dist = np.linalg.norm(T-p, axis=1)
            # keep points that are outside every tube shell and outside the bundle hull
            if dist.min() >= rs-1e-6 and np.linalg.norm(p) > np.sqrt(7)-0.3:
                out.append(p)
    return np.array(out)
S = surface()
print("surface sites", len(S))
for wt in (0.3, 1, 2, 3):
    data = SCALE*model(G0, SP, wt) + bg(AP, 1.6, GAM, 0)
    pk = (Q > 0.22) & (Q < 0.38)
    clean = SCALE*model(G0, SP, wt)
    for qmax in (0.8, 2.0):
        p, rms = fit(data, qmax)
        print(f"wt={wt} qmax={qmax} g={p[0]:.3f} dg={p[0]-G0:+.3f} sp={p[1]:.3f} rms={rms:.4f} peak={clean[pk].max():.2f}")
```

`inside.py` (inside the tubes; run beside sim.py):

```python
import numpy as np
from scipy.special import j1
exec(open('sim.py').read().split("for ain in")[0])
r_in = R0 - 3.0
def interf_in(q, g, sp, wt=0.0):
    d = 2*(R0+(1-XFN)*H)+g
    m1, m2 = amplitude(q, sp)
    nc = 2*np.pi*RHOA*(R0 + (1-X1W)*(R0+H))
    nh = wt/100*12.011/2.016*nc
    fh = nh*BH2*2*j1(q*r_in)/(q*r_in)
    r = np.linalg.norm(T[:, None]-T[None], axis=2)*d
    sig2 = 2*(sp*R0)**2*r/(2*R0+g)
    tot = np.array([(np.exp(-sig2*x**2)*j0(r*x)).sum()-len(T) for x in q])
    f = m1*BC+fh
    self_ = m2*BC**2 + 2*m1*BC*fh + fh**2
    return (tot*f**2 + len(T)*self_)/(len(T)*nc*BC**2) - 1
def model(g, sp, wt=0.0):
    return K @ (np.exp(-(0.1**2)*qf**2/3)*interf_in(qf, g, sp, wt))
BASE = model(G0, SP); SCALE = 4.0/BASE[np.argmin(abs(Q-0.30))]
for wt in (0.3, 1, 2, 3):
    data = SCALE*model(G0, SP, wt) + bg(AP, 1.6, GAM, 0)
    for qmax in (0.8, 2.0):
        p, rms = fit(data, qmax)
        print(f"wt={wt} qmax={qmax} g={p[0]:.3f} dg={p[0]-G0:+.3f} sp={p[1]:.3f} rms={rms:.4f}")
```
