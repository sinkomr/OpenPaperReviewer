# Methods deep-dive

## Topic 1: two-pulse THz Kerr measurement and geometry

**What the paper does.** Two LiNbO3 sources, differential chopping, ellipticity of an 800 nm probe in transmission, 80 K (Sec. II).

**What standard practice requires.** Sample thickness, crystal axes of pump and probe, and treatment of static birefringence and twins in the orthorhombic phase [C-002, C-006].

**Assessment.** The nonlinear subtraction is a sound way to isolate two-pulse terms, and the sharp A1 and A2 peaks show it works. Gap: thickness and crystallographic orientation are not given. An Ag tensor is diagonal in the crystal axes, so a probe polarized exactly along an orthorhombic principal axis would get no ellipticity from it; a "sample axis" that is a pseudocubic edge at 45° to the orthorhombic axes would. Which applies cannot be told.

**Claims affected.** C-01, C-04, D-01.

**What would close it.** State thickness and axes; add an azimuth dependence.

## Topic 2: propagation in the crystal

**What the paper does.** Drives all simulations with a waveform measured in ZnTe (Sec. IV).

**What standard practice requires.** The internal field, from the dielectric function and thickness [C-002, C-006].

**Assessment.** Gap. The plotted eps2 has resonances at 0.68, 1.05, 1.36 and 1.87 THz; the field inside the crystal is reshaped around them, and THz and 800 nm pulses travel at different velocities.

**Claims affected.** C-04, C-06, D-01.

**What would close it.** Propagation simulation or a thickness series.

## Topic 3: oscillator model and re-simulation

**What the paper does.** Eqs. 1-4 with one IR and one Raman mode, each mechanism run alone.

**What standard practice requires.** A comparison of peak heights as well as positions, with damping from data, and tests of the obvious additional modes [C-001, C-004].

**Assessment.** The model is transparent and the analytic route is a strength; peak positions were reproduced here. Gaps: heights are not compared; only one Raman mode although a second is known near 1.36 THz; a and b are never fitted together.

Reviewer's re-simulation (Eqs. 2-4, back-action neglected; assumed pump: Gaussian, 0.45 THz carrier, 0.6 ps 1/e half-width, amplitudes 1 and 1.5; this is not the authors' waveform, so ratios carry perhaps tens of percent of uncertainty). Peak heights relative to the larger of A1, A2:

| Model | A1 | A2 | B |
|---|---|---|---|
| IRS, gamma_IR 0.001 | 0.74 | 1.00 | 1.21 |
| IRS, 0.006 | 0.74 | 1.00 | 0.94 |
| IRS, 0.01 | 0.75 | 1.00 | 0.79 |
| IRS, 0.02 | 0.77 | 1.00 | 0.56 |
| IRS, 0.04 | 0.80 | 1.00 | 0.37 |
| IRRS, one Raman mode, 0.006 | 0.75 | 1.00 | 0.15 (no resolved peak; background) |
| IRRS plus 1.36 THz mode (0.2) | 0.74 | 1.00 | 0.27 |
| IRRS plus 1.36 THz mode (0.35) | 0.74 | 1.00 | 0.41 |
| IRRS plus 1.36 THz mode (0.5) | 0.74 | 1.00 | 0.56 |

So IRRS with two Raman modes gives all three peaks with B weakest, and IRS can also give a weak B if gamma_IR is near 0.04. The data as shown do not choose.

**Claims affected.** C-03, C-05, C-06, C-07.

**What would close it.** A joint fit of a, b, and a second mode to peak volumes.

## Topic 4: data processing

**What the paper does.** Differentiates the single-pulse trace, Fourier transforms; extracts field dependence (Fig. 2).

**What standard practice requires.** Window, padding, background and amplitude-extraction method [C-009].

**Assessment.** Gap: none of these is stated; differentiation is said to remove the electronic term, which it does not.

**Claims affected.** A-05, A-06, C-02.

**What would close it.** Describe the steps and show undifferentiated spectra.

## Topic 5: statistics, uncertainty and replication

**What the paper does.** One crystal type, one temperature; no error bars, repeats or noise floor.

**What standard practice requires.** Stated uncertainties and number of independent measurements [C-009].

**Assessment.** Gap for the weak peak B; minor for A1, A2.

**Claims affected.** A-05, B-04.

**What would close it.** Noise floor, repeats, a second crystal.

## Topic 6: electron-phonon estimate

**What the paper does.** Perturbative derivation of Eq. 6 and an estimate (Eqs. 7-8).

**What standard practice requires.** Stated inputs and dimensional check.

**Assessment.** The derivation of Eqs. 6 and 7 is correct. Eq. 8 is numerically wrong (D-05); the gap and lattice constant are not stated.

**Claims affected.** D-02, D-05, D-06.

**What would close it.** Recompute with stated values.

## Topic 7: availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data and code [C-010].

**Assessment.** Gap.

**Claims affected.** None.

**What would close it.** A repository with 2D raw data and simulation scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and analysis detail | departs | Topics 4, 7 |
| P-3 | Uncertainties on values | departs | Topic 5 |
| P-4 | Parameters sourced | departs | C-02, C-03 |
| P-5 | Control measurement | not enough detail to tell | Topic 5 |
| P-6 | Alternatives measured | departs | C-04, C-06 |
| P-7 | Processing described | departs | Topic 4 |
| P-8 | Tier-3 evidence | departs | C-07, C-08 |
| P-9 | Independent evidence | departs | C-06, C-07 |
| P-10 | Conclusions match results | departs | D-01, D-02 |
| P-11 | Values beyond limits | departs | D-05 |
| P-12 | Internal consistency | departs | A-04, D-03 |
| P-13 | Numbers recompute | departs | C-11, D-05 |
| P-14 | Figures match text | complies | A-01, B-01 |
| P-15 | Samples and repeats stated | departs | Topic 5 |
| P-16 | Scatter against noise | not enough detail to tell | A-05 |
| P-17 | One-phonon lines excluded | departs | C-07 |
| P-18 | Propagation treated | departs | Topic 2 |
| P-19 | a and b separated | departs | C-05, C-06 |
| P-20 | Peak heights compared | departs | Topic 3 |
| P-21 | Geometry in crystal axes | departs | Topic 1 |

## Effect on verdicts

No verdict changed.

## Appendix: re-simulation code (needs numpy)

```python
"""Reviewer's re-implementation of Eqs. (2)-(4) with the back-action neglected.
Assumed pump: two identical fields E(t)=exp(-(t/s)^2)cos(2 pi fc t + phi), amplitudes 1 (scanned) and 1.5."""
import numpy as np
def fftconvolve(F,G,axes=-1):
    n=1<<int(np.ceil(np.log2(F.size+G.size)))
    return np.fft.irfft(np.fft.rfft(F,n)*np.fft.rfft(G,n),n)
dt=0.02; t=np.arange(-12,40,dt)
def pulse(t0,fc=0.45,s=0.6,phi=0.0): return np.exp(-((t-t0)/s)**2)*np.cos(2*np.pi*fc*(t-t0)+phi)
def green(f,g):
    w=2*np.pi*f; tt=np.arange(0,52,dt); wd=w*np.sqrt(1-g*g)
    return np.exp(-g*w*tt)*np.sin(wd*tt)/wd*dt
def resp(F,G): return fftconvolve(F,G,axes=-1)[...,:t.size]
taus=np.arange(-12,12,0.1)
out_i=(t>=0)&(t<15)
def run(mech,gir=0.006,gr=0.005,modes=((1.15,1.0),),win=15,phi=0.0,pos_t=True):
    Gi=green(0.68,gir); oi=(t>=0)&(t<win)
    S=np.zeros((taus.size,oi.sum()))
    for k,tau in enumerate(taus):
        E1=pulse(-tau,phi=phi); E2=1.5*pulse(0,phi=phi)
        res=[]
        for E in (E1+E2,E1,E2):
            Q=resp(E,Gi)
            F={'IRS':Q*Q,'IRRS':Q*E,'TPA':E*E}[mech]
            res.append(sum(a*resp(F,green(f,gr)) for f,a in modes))
        S[k]=(res[0]-res[1]-res[2])[oi]
    Z=np.abs(np.fft.fft2(S,s=(2048,4096)))
    fx=np.fft.fftfreq(2048,0.1); fy=np.fft.fftfreq(4096,dt)
    return Z,fx,fy
def peak(Z,fx,fy,x,y,d=0.035):
    ix=np.where(np.abs(np.abs(fx)-x)<d)[0]; iy=np.where(np.abs(fy-y)<d)[0]
    best=0
    for i in ix:
        for j in iy:
            best=max(best,Z[i,j])
    return best
def report(name,**kw):
    Z,fx,fy=run(**kw)
    A1=peak(Z,fx,fy,0.47,1.15);A2=peak(Z,fx,fy,0.68,1.15);B=peak(Z,fx,fy,0.68,1.36)
    m=max(A1,A2)
    print(f"{name:45s} A1={A1/m:.2f} A2={A2/m:.2f} B={B/m:.2f}")
for g in (0.001,0.006,0.01,0.02,0.04):
    report(f"IRS  one Raman mode gIR={g}",mech='IRS',gir=g)
for g in (0.006,0.04):
    report(f"IRRS one Raman mode gIR={g}",mech='IRRS',gir=g)
for a in (0.2,0.35,0.5):
    for g in (0.006,0.04):
        report(f"IRRS two Raman modes aB={a} gIR={g}",mech='IRRS',gir=g,modes=((1.15,1.0),(1.36,a)))
report("IRRS two modes aB=0.35 gR=0.02",mech='IRRS',gr=0.02,modes=((1.15,1.0),(1.36,0.35)))
report("IRS  one mode gR=0.02",mech='IRS',gr=0.02)
report("IRS  one mode phi=pi/2",mech='IRS',phi=np.pi/2)
```
