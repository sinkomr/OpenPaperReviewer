# Phase 5: methods deep-dive

## Topic 1: g-tensor reconstruction

**What the paper does.** Fits six parameters to Larmor frequencies along one azimuthal and three polar sweeps (Methods; Supp. Fig. 2).

**What standard practice requires.** The g-matrix formalism and least-squares reconstruction [C-004].

**Assessment.** Sound. The tabulated principal values, tilts and gamma_max reproduce from the published matrices. Residuals, field-magnet offset and hysteresis calibration are not described; the latter matters for angles quoted to 0.25°, and a related study notes mT-scale coil hysteresis [C-004].

**Claims affected.** A-02 to A-07.

**What would close it.** Residual plots and a field-calibration paragraph.

## Topic 2: susceptibility maps and noise weights

**What the paper does.** Fits G' per gate, then fits noise amplitudes dV and a factor C to T2* with measured T2H as an orientation-dependent cap (Supp. Eq. 9).

**What standard practice requires.** Susceptibility measured independently of the coherence it explains [C-003].

**Assessment.** Gap. The G' fits are independent; the weights are not. The cap term is itself the measured echo time, so where coherence is short for any reason the model absorbs it. Fitted amplitudes differ widely between qubits (B1: 0.19 and 0.02 mV), and correlated gates had to be grouped. No uncertainties on G', dV or xi.

**Claims affected.** C-01, C-03, C-05.

**What would close it.** Fit on a subset of orientations and predict the rest; report residuals and uncertainties.

## Topic 3: coherence measurements and windows

**What the paper does.** Ramsey and Hahn echo; 10 min (Fig. 5), 30 min (Fig. 6a,b) and best 5 min (Fig. 6c) windows.

**Assessment.** Repeated raw traces are shown, which is good practice. Gap: no decay function, exponent, time convention or detuning protocol; Fig. 5 has no error bars; scatter in Fig. 6a far exceeds fit errors.

**Claims affected.** D-01, D-03, D-07, D-10.

**What would close it.** State the fit model and quote run-to-run spread.

## Topic 4: controls and noise attribution

**What the paper does.** Uses regions III and IV as single-mechanism controls.

**Assessment.** Region IV is a sound control. Region III is not: the susceptibility there is comparable with that at the maxima (Q2). No field-magnitude series in III, and none for T2* that shows the charge-noise scaling.

**Claims affected.** C-02, C-05, E-02.

**What would close it.** A controlled path along nz' = 0 and |B| dependence at two orientations.

## Topic 5: sample size and generality

**What the paper does.** One double dot on one tile of one device.

**Assessment.** The paper speaks of this pair and says distance dependence needs further study. Generality to arrays is untested.

**Claims affected.** E-03, E-04.

**What would close it.** Repeat across tiles of the crossbar.

## Topic 6: availability

**What the paper does.** Data and code promised in a Zenodo record "at the time of publication".

**Assessment.** Gap at present: not checkable now. The Supplement's matrices allow much of Figs. 3–5 to be recomputed, which is a strength.

**Claims affected.** none.

**What would close it.** Release the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or analysis detail | not enough detail to tell | Topics 3, 6 |
| P-3 | Uncertainties stated | departs | Topics 2, 3 |
| P-4 | Uncertainty propagation | departs | Topic 2 |
| P-5 | Field calibration | not enough detail to tell | Topic 1 |
| P-6 | Valid control | departs | claim C-05; Topic 4 |
| P-7 | Alternatives tested | departs | claims C-02, D-06, E-02 |
| P-8 | Processing described | departs | Topic 3 |
| P-9 | Window robustness | not enough detail to tell | claim D-03 |
| P-10 | Conclusions match results | departs | claims C-05, E-02 |
| P-11 | Independent evidence | departs | claim B-03 |
| P-12 | Records acknowledged | complies | claim D-08 |
| P-13 | Consistent values | departs | claims D-02, D-10 |
| P-14 | Numbers recompute | complies | claims A-04, A-06, B-04 |
| P-15 | Figures match text | departs | claim B-01 |
| P-16 | Independent units | complies | Topic 5 |
| P-17 | Selections disclosed | complies | claim D-10; Topic 3 |
| P-18 | g-fit coverage and residuals | departs | Topic 1 |
| P-19 | Sweet spots from total susceptibility | departs | claim C-01 |
| P-20 | Noise identified by scaling | departs | claims C-05, D-04, E-02 |
| P-21 | Coherence definitions | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
