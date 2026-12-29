# Phase 5: Methods deep-dive

## Topic 1: Polarized Raman channel assignment in a diamond-anvil cell

**What the paper does.** Four configurations (xx, xy, x'x', x'y' with x along Ni-O), D4h labels (Fig. 1c, p. 4). Leakage test cited to the supplement (p. 5).

**What standard practice requires.** Symmetry labels for the actual point group and a measured depolarization fraction [C-001].

**Assessment.** Sound: four configurations over two pressures, helium medium, B1g and B2g measured directly. Gap: in the Amam phase, D4h A1g and bond-axis B2g share one representation [C-007], and the x'y' copy of the 177 cm-1 peak at about 0.3 of the A1g value needs the missing leakage test.

**Claims affected.** A-01, A-03.

**What would close it.** The leakage fraction from a reference mode at each pressure.

## Topic 2: Comparing intensities across magnetic field and temperature

**What the paper does.** Absolute intensities in cts s-1 mW-1 are compared across T (Figs. 2d, 3i,j) and B (Fig. 2f), with fitted weights I(T), I(B).

**What standard practice requires.** Stability of collection checked against a reference feature, field cycled, heating estimated (unverified judgement, P-11).

**Assessment.** Temperature series: sound in that the high-energy continuum stays nearly constant. Field series: gap. The 300-400 cm-1 level falls 2.5-fold (0.041 to 0.016). No reference, return sweep or control pressure is shown. Laser heating at up to 3.5 mW is not estimated.

**Claims affected.** B-06, B-07, C-03, C-04, D-04.

**What would close it.** Cycled field sweep with a phonon normalisation; a power series for heating.

## Topic 3: Model of the superconducting response

**What the paper does.** Subtracts a fitted "depletion-corrected" background and fits B1g and B2g together with a tight-binding Tsuneto-Maki calculation (p. 7).

**What standard practice requires.** Model curves obeying the vertex selection rules; stated broadening; sensitivity to background [C-001] [C-002].

**Assessment.** Sound: a simultaneous two-channel fit with shared parameters, and raw spectra shown with temperature series. Gaps: no broadening in Eq. (1) although the plotted components need one; backgrounds non-zero at zero frequency; no uncertainties on r; the d-wave curve does not follow the clean-limit B1g cubic law.

Calculation used for the last point (circular pocket, vertex cos2θ for B1g and sin2θ for B2g, gap ∆0 cos2θ, ∆0 = 98.4 cm-1 = 12.2 meV; Lorentzian broadening of the odd-extended spectrum; only the vertex symmetry matters for the power law):

```python
import numpy as np
th = np.linspace(0, 2*np.pi, 20001)[:-1]
D0, dW = 98.4, 0.5                      # cm^-1
edges = np.arange(0, 3000+dW, dW); w = edges[:-1] + dW/2
for name, g in [('B1g', np.cos(2*th)), ('B2g', np.sin(2*th))]:
    d = np.maximum(2*D0*np.abs(np.cos(2*th)), 1e-9)
    # exact frequency integral of d^2/(W sqrt(W^2-d^2)) is d*arccos(d/W)
    F = np.array([np.mean(g**2*d*np.arccos(np.minimum(d/max(e, 1e-12), 1))) for e in edges])
    chi = np.diff(F)/dW
    fw = np.concatenate([-w[::-1], w]); f = np.concatenate([-chi[::-1], chi])
    for G in (0, 5, 10, 20, 40):        # Lorentzian HWHM
        val = lambda W: chi[int(W/dW)] if G == 0 else np.sum((G/np.pi)/((W-fw)**2+G*G)*f)*dW
        ws = np.arange(10, 400, 2.0); c = np.array([val(x) for x in ws])
        print(name, G, ws[c.argmax()], val(25)/c.max(), val(50)/c.max())
```

| HWHM (cm-1) | B1g peak | B1g(50)/peak | B2g peak | B2g(50)/peak |
|---|---|---|---|---|
| 0 | 196 | 0.004 | 156 | 0.44 |
| 10 | 198 | 0.021 | 154 | 0.45 |
| 40 | 202 | 0.090 | 150 | 0.47 |

Repeating it with the α gap (∆0 = 72.6 cm-1) gives B1g ratios of 0.012-0.18 and a B2g peak near 112-116 cm-1. The plotted pink B1g curve gives about 0.6 for the same ratio. Disorder, not modelled here, can make the B1g onset linear [C-001].

**Claims affected.** D-05 to D-10.

**What would close it.** Parameters and code of the fit, including the d-wave calculation.

## Topic 4: Identification of the new excitation

**What the paper does.** Fano fit on a memory-function continuum; T, p and B dependence; symmetry (Sec. II B).

**What standard practice requires.** Separation from phonons, density-wave gap excitations and amplitude modes (unverified judgement, P-12).

**Assessment.** Sound: the peak is clear in raw data at three pressures and absent at two, so its existence does not depend on the fit. Gap: its character is not tested.

**Claims affected.** B-03, B-04, C-03, C-04.

**What would close it.** Calculated A1g response of candidate orders; a finite-momentum probe.

## Topic 5: Sampling, uncertainty and availability

**What the paper does.** One dataset per condition; number of crystals and loadings not stated; data on request; supplement absent.

**What standard practice requires.** Independent loadings for a new feature, uncertainties on fitted values, deposited data.

**Assessment.** Gap: no replication is stated, pressures carry no uncertainty, gap parameters carry no model uncertainty. Scatter in the raw spectra is consistent with counting noise.

**Claims affected.** B-01, B-05, D-06, D-08, E-03.

**What would close it.** A second loading through 8.5-17 GPa; deposited raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Availability of data and supplement | departs | Topic 5 |
| P-2 | Uncertainties on headline quantities | departs | B-02, D-08 |
| P-3 | Controls where effects should vanish | departs | B-06; pressure controls complies (B-01) |
| P-4 | Background and fit robustness | not enough detail to tell | Topic 3 |
| P-5 | Evidence proportionate to claim | departs | B-04, C-03, E-04 |
| P-6 | Text and figures agree | departs | C-01, D-12, D-13, E-01 |
| P-7 | Sample number and replication | departs | Topic 5 |
| P-8 | Symmetry assignment and leakage | not enough detail to tell | Topic 1 |
| P-9 | Model curves obey power laws | departs | D-10 |
| P-10 | Uniqueness of gap inversion | departs | D-05, D-08 |
| P-11 | Heating and intensity stability | departs | Topic 2 |
| P-12 | Mode identity against alternatives | departs | B-04, C-04 |

## Effect on verdicts

No verdict changed.
