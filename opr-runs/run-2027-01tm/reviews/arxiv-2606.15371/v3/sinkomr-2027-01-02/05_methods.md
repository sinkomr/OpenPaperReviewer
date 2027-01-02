# Phase 5: Methods deep-dive

## Topic 1: THz polarimetry and uncertainty
**What the paper does.** Wire-grid polarizer THz-TDS, E_Y antisymmetrized over +/-1 T training, E_X from +/-45 degree difference (SM p.7-8); SEM bands (Fig. 2).
**What standard practice requires.** Repeat scans, a stated count, a null or reference measurement, and control of delay drift between channels measured in sequence [C-006].
**Assessment.** Largely sound for the real part: the E_X/E_Y algebra and misalignment analysis hold (B-03 recomputed). Gap: number of repeats, substrate null, time window and thresholding are not stated; the imaginary part shows an unexplained rise (C-07).
**Claims affected.** B-02, B-04, C-07.
**What would close it.** State repeats and windowing; show a bare-substrate run and repeated imaginary-part scans.

## Topic 2: Sample and transport cross-check
**What the paper does.** One CBST film; Hall-bar transport (Fig. S4); photograph showing inhomogeneity.
**What standard practice requires.** Comparison of the optically derived conductance with transport, as magneto-optics studies analyse conductance [C-002].
**Assessment.** Gap. Thickness and composition are not given, and the two determinations of sigma_xy differ by up to a factor of 2.4 (table below). The difference is not discussed.

| T (K) | sigma_xx(0) read | sigma_L/sigma_T read | transport sigma_xy | optical eta/Bz | optical/transport |
|---|---|---|---|---|---|
| 2.1 | 0.77 | 1.8 | 0.43 | 0.47 | 1.1 |
| 3 | 0.79 | 2.25 | 0.35 | 0.44 | 1.25 |
| 5.1 | 0.84 | 3.35 | 0.25 | 0.41 | 1.6 |
| 8 | 0.865 | 5.95 | 0.145 | 0.35 | 2.4 |
| 10 | 0.875 | 9.2 | 0.095 | 0.05 | 0.55 |
| 12 | 0.878 | 15.4 | 0.057 | 0.045 | 0.8 |

Units e^2/h; plot readings carry about 8% uncertainty in the transport value.
**Claims affected.** C-05, C-06, C-08.
**What would close it.** Transport on the optically measured area at matched temperature and remanent state.

## Topic 3: Transfer-matrix model of the axion insulator
**What the paper does.** Four-layer model with two Hall sheets (SM).
**What standard practice requires.** An error budget that includes all terms producing the same signature.
**Assessment.** The ideal-model numbers are sound (reproduced below). Gap: static offsets (real asymmetry corrected, imaginary and longitudinal tested) are covered; a dispersive net Hall response is named as a possible contribution (SM p.11) but not quantified or corrected (D-02, D-04); two quoted bounds do not follow (D-05).
**Claims affected.** D-01 to D-07, E-03.
**What would close it.** Repeat Fig. S6 with complex frequency-dependent sheet conductances.

## Topic 4: Feasibility and precision
**What the paper does.** Extrapolates from 20 urad [C-006] to 2 urad (Eq. 65).
**Assessment.** Stated as conditional. Present imaginary-part sensitivity (about 150 urad) is about 70 times the few-urad requirement.
**Claims affected.** E-03, E-04.
**What would close it.** Measured precision against averaging and power in the planned instrument.

## Topic 5: Data and code availability
**What the paper does.** No statement.
**Assessment.** Gap: neither waveforms nor the simulation code is offered; the SM formulas allow the model to be rewritten.
**Claims affected.** None directly.
**What would close it.** Deposit waveforms and code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 5 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 1 |
| P-3 | uncertainties stated | complies | B-02 |
| P-4 | propagation into eta/Bz | not enough detail to tell | C-01 |
| P-5 | polarimeter calibrated | not enough detail to tell | Topic 1 |
| P-6 | null measurement | departs | B-04 |
| P-7 | alternatives tested | departs | D-02, C-06 |
| P-8 | processing described | departs | Topic 1 |
| P-9 | independent agreement | departs | C-05 |
| P-10 | conclusions matched | departs | A-02, C-08, E-03 |
| P-11 | same sample, unused figures | departs | Fig. S9 uncited |
| P-12 | numbers recomputable | complies | C-01, C-02, D-01, D-05 |
| P-13 | repeats stated | departs | Topic 1 |
| P-14 | repeat scans, imaginary part | departs | C-07 |
| P-15 | delay drift | departs | C-07, E-04 |
| P-16 | compared with dc transport | departs | C-05 |

## Effect on verdicts
No verdict changed.

## Appendix: independent transfer-matrix check
Sheet conductances in e^2/h, time dependence exp(-i w t), incidence from the substrate with s polarization, result E_p/E_s in the exit vacuum.

```python
import numpy as np
c=299792458.0; e2h=(1.602176634e-19)**2/6.62607015e-34; Z0=376.730313
def run(f=1e12,th0=45,d=10e-9,nai=10,nsub=3.5,top=0.5,bot=-0.5,topL=0,botL=0):
    s=np.sin(np.radians(th0))
    cs=lambda n: np.sqrt(1-(s/n)**2+0j)
    def M(n,sg):  # columns: s, p tangential (Ex,Ey,Hx,Hy) for direction sg
        ct=cs(n); return np.array([[1,0],[0,ct],[0,-sg*n],[sg*n*ct,0]],complex)
    def BC(fields_above,fields_below,sH,sL):
        # returns (matrix acting above, matrix acting below) with rows Ex,Ey,jump-x,jump-y
        a,b=fields_above,fields_below
        aL=Z0*sL*e2h; aH=Z0*sH*e2h
        A=np.array([a[0],a[1],a[3]-aL*a[0]-aH*a[1], -a[2]-aL*a[1]+aH*a[0]])
        B=np.array([b[0],b[1],b[3], -b[2]])
        return A,B
    k=2*np.pi*f/c*nai*cs(nai)
    P=np.exp(1j*k*d)
    S=np.zeros((8,8),complex); r=np.zeros(8,complex)
    A,B=BC(M(nsub,-1),M(nai,1),top,topL); A0,_=BC(M(nsub,1),M(nai,1),top,topL)
    _,Bm=BC(M(nsub,1),M(nai,-1),top,topL)
    S[:4,0:2]=A; S[:4,2:4]=-B; S[:4,4:6]=-Bm; r[:4]=-A0[:,0]
    A,B=BC(M(nai,1),M(1,1),bot,botL); Am,_=BC(M(nai,-1),M(1,1),bot,botL)
    S[4:,2:4]=A*P; S[4:,4:6]=Am/P; S[4:,6:8]=-B
    x=np.linalg.solve(S,r)
    return x[7]/x[6]

# residual-Hall test on the slope, SM Eqs. 57-58 (D-02, D-04)
fs = np.linspace(0.2e12, 2e12, 37)
def slope(y): return np.polyfit(fs/1e12, y, 1)[0]*1e6   # urad per THz
print("ideal", slope([run(f=f).imag for f in fs]))
for net in (1e-3, 1e-2):
    for tau in (1e-14, 1e-13):
        corr = []
        for f in fs:
            o = net/2/(1 - 1j*2*np.pi*f*tau)
            v, z = run(f=f, top=0.5+o, bot=-0.5+o), run(f=f)
            a = run(f=f, top=0.505, bot=-0.495)
            corr.append(v.imag - (a.imag-z.imag)/(a.real-z.real)*v.real)
        print(net, tau, slope(corr))
```
