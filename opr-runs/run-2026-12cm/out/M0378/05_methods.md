# Phase 5: Methods deep-dive

## Topic 1: Soft x-ray XAS/XMCD by total electron yield

**What the paper does.** I10, normal incidence, 5 T, TEY drain current, 10-300 K, 2 nm PLD Pt cap; each average XAS normalised 0-1 for Fig. 5 (p.3, p.6).

**What standard practice requires.** Stated helicity and field reversal, scan count, background and normalisation, and a check that the probed surface represents the film (unverified judgement, P-19, P-20).

**Assessment.** Sound: element-specific probe chosen with good reason over VSM; normal incidence against saturation; diamagnetic substrate; the probing depth is stated. Gap: no scan or film count, no amplitude uncertainty, normalisation of Figs. 3, 6, 8 not stated, cap applied after annealing with no uncapped control. Fig. 5(a) amplitudes change by a factor of about 2.4 between 300 and 10 K (D-02), so amplitude reproducibility matters.

**Claims affected.** D-02, D-03, D-10, F-01, F-03.

**What would close it.** Repeat scans with error bands, an uncapped film, and integrated XMCD against temperature.

## Topic 2: Temperature dependence of the new feature

**What the paper does.** Shows five temperatures (Fig. 5b), the 10 K minus 300 K difference (Figs. 6, 7) and two Brillouin values (p.6).

**What standard practice requires.** The isolated amplitude against T (and H) with the model curve (unverified judgement, P-22).

**Assessment.** Gap, and it is decisive. Values read from Fig. 5(b):

| T (K) | 300 | 200 | 100 | 50 | 10 |
|---|---|---|---|---|---|
| Area 706.2-708.3 eV (px·eV) | 15 | 17 | 130 | 180 | 142 |
| Area minus 300 K | 0 | 2 | 115 | 165 | 127 |
| Brillouin S = 2, 5 T, minus 300 K, scaled to 127 at 10 K | 0 | 3 | 10 | 26 | 127 |

Brillouin values: B = 0.022, 0.034, 0.067, 0.134, 0.568 from 300 to 10 K.

**Claims affected.** D-06, D-07, D-12.

**What would close it.** Difference spectra at all five temperatures, integrated and plotted, with repeats on warming.

## Topic 3: Multiplet modelling of a disordered solid

**What the paper does.** CTM4XAS, one field direction (C4 axis), nine Fe2+ parameter sets, one chosen (F2-6), -1 eV shift (p.6-7, S2).

**What standard practice requires.** For randomly oriented local axes, an orientation average, preferably over a parameter distribution (unverified judgement, P-21).

**Assessment.** Sound: parameters and control runs are tabulated, the limit that L2/L3 does not separate Fe2+ from Fe3+ is stated, and the orbital sum rule is used beside q/p. Gap: no orientation average.

Reviewer's check (calculation, not CTM4XAS): high-spin d6 ⁵D states, H = crystal field + λ L·S (λ = −ζ/4, ζ = 0.05 eV) + 10 meV exchange field on spin, 10 K; |L2/L3| = 1 − 4.5⟨L⟩/(Seff + 3⟨L⟩), Seff = 2⟨S⟩ + 7⟨T⟩, all along the field. Powder averages by quadrature over directions.

| Run | axial ⟨L⟩, ratio | perpendicular ⟨L⟩, ratio | powder ⟨L⟩, ratio | table S1 ratio |
|---|---|---|---|---|
| F2-1 | 0.80, 0.37 | 0.80, 0.37 | 0.83, 0.34 | 0.31 |
| F2-2 | 1.00, 0.42 | 0.31, 0.59 | 0.67, 0.45 | 0.37 |
| F2-4 | 0.31, 0.54 | 0.25, 0.80 | 0.27, 0.74 | 0.42 |
| F2-6 | 0.04, 0.97 | 0.82, 0.31 | 0.62, 0.47 | 0.96 |
| F2-7 | 0.00, 1.00 | 0.24, 0.71 | 0.17, 0.83 | 0.99 |
| F2-8 | 0.00, 1.00 | 0.21, 0.74 | 0.15, 0.85 | 0.99 |

With a 5 T Zeeman term on L + 2S instead of the exchange field, the F2-6 powder ratio is 0.33 and ⟨S⟩ along the field is 0.87, 0.29, 0.15, 0.076, 0.051 at 10, 50, 100, 200, 300 K. The model reproduces the table within 0.01 for F2-6 but differs by up to 0.12 for other runs, so treat ratios as ±0.1. It gives no lineshapes.

Code (Python with numpy):

```python
"""High-spin d6 (5D, S=2) ground-manifold model: crystal field + spin-orbit + field."""
import numpy as np
zeta=0.05; kB=8.617e-5
def jm(j):
    m=np.arange(j,-j-1,-1); n=len(m)
    Jz=np.diag(m).astype(complex); Jp=np.zeros((n,n),complex)
    for i in range(1,n): Jp[i-1,i]=np.sqrt(j*(j+1)-m[i]*(m[i]+1))
    return [(Jp+Jp.conj().T)/2,(Jp-Jp.conj().T)/2j,Jz]
L=jm(2); S=jm(2); I=np.eye(5)
def cf(Dq10,Ds,Dt):
    Dq=Dq10/10
    E={0:6*Dq-2*Ds-6*Dt,'xz':-4*Dq-Ds+4*Dt,'xy':-4*Dq+2*Ds-Dt,'x2':6*Dq+2*Ds-Dt}
    k=lambda m: np.eye(5)[2-m].astype(complex)
    st=[(E[0],k(0)),(E['xz'],k(1)),(E['xz'],k(-1)),
        (E['xy'],(k(2)-k(-2))/np.sqrt(2)),(E['x2'],(k(2)+k(-2))/np.sqrt(2))]
    return sum(e*np.outer(v,v.conj()) for e,v in st)
LS=sum(np.kron(L[i],S[i]) for i in range(3))
def state(par,n,T,mode):
    H=np.kron(cf(*par),I)-zeta/4*LS
    Sn=sum(n[i]*np.kron(I,S[i]) for i in range(3)); Ln=sum(n[i]*np.kron(L[i],I) for i in range(3))
    if mode=='M10': H=H+0.010*Sn            # CTM4XAS-like exchange field on spin
    else: H=H+5.788e-5*5*(Ln+2*Sn)          # 5 T Zeeman
    w,v=np.linalg.eigh(H); p=np.exp(-(w-w[0])/(kB*T)); p/=p.sum()
    Tn=0
    for i in range(3):
        for j in range(3):
            Q=(L[i]@L[j]+L[j]@L[i])/2-2*(i==j)*I
            Tn=Tn+n[i]*(2/7)*np.kron(Q,-S[j]/4)
    ev=lambda O: float(np.real(np.sum(p*np.einsum('ij,ik,kj->j',v.conj(),O,v))))
    # thermal <L_n>, 2<S_n>+7<T_n>, signed so that moment-along-field is positive
    return -ev(Ln), -(2*ev(Sn)+7*ev(Tn)), -ev(Sn)
def powder(par,T,mode,N=40):
    x,w=np.polynomial.legendre.leggauss(N); tot=np.zeros(3)
    for c,wt in zip(x,w):
        th=np.arccos(c)
        for phi in np.linspace(0,np.pi/2,5)[:-1]+np.pi/16:
            n=[np.sin(th)*np.cos(phi),np.sin(th)*np.sin(phi),c]
            tot+=wt/2/4*np.array(state(par,n,T,mode))
    return tot
ratio=lambda L_,Se: 1-4.5*L_/(Se+3*L_)   # |L2/L3| from the two sum rules
runs={'F2-1':(.6,0,0),'F2-2':(.6,.1,.02),'F2-4':(.6,-.1,-.02),'F2-6':(.6,.15,.06),'F2-7':(.6,.2,.1),'F2-8':(.6,.3,.1)}
for name,par in runs.items():
    a=state(par,[0,0,1],10,'M10'); b=state(par,[1,0,0],10,'M10'); c=powder(par,10,'M10'); d=powder(par,10,'5T')
    print(name, ' axial L=%.2f R=%.2f'%(a[0],ratio(*a[:2])), '| perp L=%.2f R=%.2f'%(b[0],ratio(*b[:2])),
          '| powder M10 L=%.2f R=%.2f'%(c[0],ratio(*c[:2])), '| powder 5T L=%.2f R=%.2f S=%.2f'%(d[0],ratio(*d[:2]),d[2]))
print('powder 5T <S_n> vs T, F2-6:',{T:round(float(powder((.6,.15,.06),T,'5T')[2]),3) for T in (10,50,100,200,300)})
```

Further powder values from the same code (exchange field): F2-3 0.52, F2-5 0.79 (compressed), F2-9 0.79. With a 5 T Zeeman term the F2-6 moment along the field is 2.9 times larger at 10 K than at 50 K (3.4 times after subtracting 300 K).

**Claims affected.** E-01, E-02, E-05.

**What would close it.** Powder-averaged CTM4XAS or Quanty spectra for all runs, with a residual against ΔXMCD.

## Topic 4: Fe K-edge XANES

**What the paper does.** Pre-edge after spline background, pseudo-Voigt fit (p.6).

**What standard practice requires.** Valence standards and stated sensitivity; the abstract of [34] says calibrations do not transfer across materials [C-005].

**Assessment.** Sound for the dominant valence and for showing a bulk-averaging complement. Gap: no standards, no component areas, no upper limit for Fe2+.

**Claims affected.** C-02, C-03.

**What would close it.** Standards, component table, two-valence fit with limit.

## Topic 5: Samples, structure and magnetometry

**What the paper does.** PLD at room temperature, anneals, XRD, XRR thickness, VSM of films and bare substrates (p.2-3).

**What standard practice requires.** Structure check and substrate background measurement (unverified judgement).

**Assessment.** Sound: measuring annealed bare substrates is a good control that exposed a substrate signal and led to reliance on XMCD. Gap: XRD cannot exclude nanocrystallites (no claim here depends on that); number of films per condition not stated.

**Claims affected.** A-01, A-02, A-03.

**What would close it.** TEM of one film; substrate surface analysis.

## Topic 6: Availability

**What the paper does.** Supplementary material is appended; no data or code statement.

**What standard practice requires.** Data and calculation inputs in a repository (C-AVAILABILITY).

**Assessment.** Gap. The spectra would allow the temperature dependence to be re-analysed.

**Claims affected.** none directly.

**What would close it.** Deposit spectra and CTM4XAS input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis detail | departs | C-02; Topic 4 |
| P-3 | Uncertainties on headline values | departs | F-01; Topic 1 |
| P-4 | Energy and K-edge calibration | not enough detail to tell | Topic 4; C-03 |
| P-5 | Control with effect absent | departs (crystalline film only; no uncapped a-YIG) | D-10, F-03 |
| P-6 | Alternatives tested | departs | D-07, D-10, A-02 |
| P-7 | Processing steps described | departs (shift, normalisation) | E-01; Topic 1 |
| P-8 | Robustness to processing | not enough detail to tell | Topic 1 |
| P-9 | Tier-3 evidence | departs | D-07, D-10 |
| P-10 | Independent lines of evidence | departs (Fe2+ rests on one surface dichroism) | D-10, C-01 |
| P-11 | Conclusions match results | departs | D-07, E-02, F-01 |
| P-12 | Values beyond limits | complies | B-01 |
| P-13 | Same samples everywhere | complies (differences are stated on p.3) | Topic 5 |
| P-14 | Numbers recompute | complies for B-01, D-06 values; departs for D-06 conclusion | B-01, D-06 |
| P-15 | Figures match text | departs | D-06, F-01 |
| P-16 | Distinct data in panels | complies (Figs. 5, 6, 8 show consistent repeats of the same measurements, not presented as independent) | D-05 |
| P-17 | Number of films and scans | departs | Topic 1 |
| P-18 | Scatter consistent | not enough detail to tell; amplitude scatter large | D-02, D-03 |
| P-19 | XMCD reversal and normalisation | not enough detail to tell | Topic 1 |
| P-20 | Cap or beam changing valence | departs | D-10, F-03 |
| P-21 | Orientation average and fit quality | departs | E-01, E-02, E-05, B-07 |
| P-22 | Temperature dependence fitted | departs | D-06, D-07 |
| P-23 | K-edge standards and sensitivity | departs | C-03 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed E-02 and lowered two severities (`07_verification.md`).
