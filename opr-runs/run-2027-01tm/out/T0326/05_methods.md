# Methods deep-dive

## Topic 1: Sample and contact

**What the paper does.** One Ag-tip contact on 'a freshly polished PdTe surface' carries all data (pp. 3-4). Rc = 9.64 Ω, a = 47 nm.

**What standard practice requires.** Sample synthesis, structure, Tc and face; contact size against mean free path [C-008].

**Assessment.** Gap. v2 gives none of the sample facts. The v1 supplement gives solid-state synthesis, XRD, bulk Tc about 4.3 K and attributes the contact's 2.7 K to tip pressure [C-011]. No mean free path is given; the v1 resistivity (about 24 μΩ cm) does not fix one without a Fermi-surface model, and [8] quotes about 44 and 305 nm for its samples [C-002]. Sound: dip-free spectra with large Andreev signal are good spectroscopic data.

**Claims affected.** B-02, B-06, E-06

**What would close it.** Restore the sample section, state the face, and discuss the reduced Tc in the text.

## Topic 2: BTK fitting and decomposition

**What the paper does.** Single-gap modified BTK at zero field; weighted sum of two isotropic BTK terms (ws, two Δ, Z, Γ) in field. No fitting procedure, residuals, normalization or uncertainty method is described.

**What standard practice requires.** Report parameter uncertainties and correlations, and compare with simpler models [C-008].

**Assessment.** Sound at zero field: an independent calculation reproduces Fig. 1(a), and also Figs. 3(d), 3(e) and the Fig. 2(b) inset from their printed parameters. Gap in field: the second term is nearly featureless (Γb/Δb from 1.7 to 20), a one-gap area-fraction model, refitted, reproduces the two-term curves to 0.0008-0.002, and one printed parameter set (Fig. 4(b)) does not produce its curve.

**Claims affected.** E-01 to E-06, F-03, F-04

**What would close it.** Tabulate all parameters; show each term; compare residuals with a gap-fraction-only model.

Calculation used in this review (Python with NumPy; T = 0 BTK with E → E + iΓ, then convolved with -df/dE):

```python
import numpy as np
kB=0.0861733  # meV/K

def sigma(E,D,Z,G):
    """BTK with Dynes broadening, normalised to the normal state, T=0."""
    z=np.abs(E)+1j*max(G,1e-6)
    r=np.sqrt(z*z-D*D); r=np.where(r.imag<0,-r,r)
    u2=(1+r/z)/2; v2=1-u2
    g=u2+Z*Z*(u2-v2)
    A=np.abs(u2*v2)/np.abs(g)**2
    B=Z*Z*(1+Z*Z)*np.abs(u2-v2)**2/np.abs(g)**2
    return (1+A-B)*(1+Z*Z)

V=np.linspace(-4,4,1601)
E=np.linspace(-9,9,18001)
def spec(D,Z,G,T):
    s=sigma(E,D,Z,G); kt=kB*T
    out=np.empty_like(V)
    for i,v in enumerate(V):
        w=1/np.cosh(np.clip((E-v)/(2*kt),-300,300))**2
        out[i]=np.sum(w*s)/np.sum(w)
    return out
```

Two-term spectra are ws·spec(Δs,Zs,Γs,T) + (1-ws)·spec(Δb,Zb,Γb,T), with parameters copied from the figure legends and T as printed (0.47 or 0.5 K).

## Topic 3: Magnetic field sweeps

**What the paper does.** Up and down sweeps to ±5 kG on one contact; field applied along the tip according to the v1 supplement.

**What standard practice requires.** Repeat on several contacts; account for magnet remanence and thermal history.

**Assessment.** The step and hysteresis are robust and large, and v1 shows them in further contacts [C-011], which is a strength. v2 shows one contact, reports no field calibration or remanence and no sweep rate.

**Claims affected.** C-01 to C-08, E-14

**What would close it.** Include the other contacts; measure the field at the sample; state the thermal history.

## Topic 4: Consistency with bulk properties

**What the paper does.** No comparison with bulk Tc, Hc1 or Hc2.

**What standard practice requires.** Compare contact values with bulk values of the same material.

**Assessment.** Gap. Bulk Tc about 4.3-4.6 K and Hc2(0) about 1.4-2.4 kG [C-002, C-004, C-006]; the contact has Tc 2.7 K and a signal to 4.5 kG. Both gaps in field vanish at 2.5 K. These show the contact region differs from the bulk the cited works describe.

**Claims affected.** B-06, E-03, E-06

**What would close it.** Report bulk transport on the same piece and explain the differences.

## Topic 5: Internal consistency

**What the paper does.** Values appear in figure legends and text.

**What standard practice requires.** One value per quantity per condition.

**Assessment.** Gap: recovery field -1 kG against -0.1 kG (C-06); Tc 2.7 against 2.5 K (C-11); three values of Δb at 0.4 kG (E-03); the inset colours of Fig. 4(e) are swapped relative to the main panel.

**Claims affected.** C-06, C-11, E-02, E-03, F-04

**What would close it.** A single parameter table.

## Topic 6: Model and physical arguments

**What the paper does.** Eqs. (1)-(14) and qualitative vortex and depairing arguments.

**What standard practice requires.** Equations consistent with the fits; estimates for orders of magnitude.

**Assessment.** Gap: Eq. (2) uses another Z convention; the low-bias AEC is said to follow the projected gap (at small Γ and T it does not); the coherence-length argument has the wrong sign; the nodal average is never evaluated.

**Claims affected.** D-01, D-02, D-05, D-06, E-10, E-13

**What would close it.** Fit the angle-averaged model that is written down, or present it as a picture only.

## Topic 7: Availability

**What the paper does.** Statement on p. 12.

**What standard practice requires.** Data and supplement available.

**Assessment.** Gap: no supplement in v2, no deposited data or code.

**Claims affected.** F-05

**What would close it.** Restore the supplement; deposit spectra and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Spectra range, resolution, dips | complies | B-01; C-03 |
| P-2 | Transport regime established | departs | B-02; Topic 1 |
| P-3 | Sample, Tc, face stated | departs | B-06; Topic 1 |
| P-4 | Fit uniqueness and uncertainties | departs | E-01, E-02, E-03; Topic 2 |
| P-5 | Derived values recompute | complies | B-03, B-04 |
| P-6 | Gap symmetry tested | departs | B-07, E-07 |
| P-7 | Several contacts | not enough detail to tell | C-02, C-09; Topic 3 |
| P-8 | Remanence and thermal history | departs | C-08; Topic 3 |
| P-9 | Comparison with bulk values | departs | A-03, E-06; Topic 4 |
| P-10 | Values consistent | departs | C-06, C-11, E-02, F-04; Topic 5 |
| P-11 | Alternatives tested | departs | E-01, C-10, E-11 |
| P-12 | Equations and arguments | departs | D-01, D-02, E-13; Topic 6 |
| P-13 | Simpler model compared | departs | E-01, E-06; Topic 2 |
| P-14 | Availability | departs | F-05; Topic 7 |
| P-15 | Processing described | departs | Topic 2 |
| P-16 | Uncertainty and calibration | departs | B-03, C-12; Topics 2, 3 |
| P-17 | Scatter against noise | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
