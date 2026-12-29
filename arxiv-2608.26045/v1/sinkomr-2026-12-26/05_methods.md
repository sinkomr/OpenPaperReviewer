# Phase 5: Methods deep-dive

## Topic 1: Pulsed electromigration and resistance readout

**What the paper does.** 12 ms pulses with 12 s low-current probes; Ri from pairwise sums; stop at a 5 % rise (Sec. 2.2, Fig. 1).

**What standard practice requires.** A stated and constant delay between stress and reading when the signal decays [C-015].

**Assessment.** Sound readout with negligible heating (A-02); the per-arm decomposition is a good design. Gap: the delay behind each Fig. 2 value is not stated and step sizes are far below the stop criterion (B-04). Rij includes series resistances, so Ri contain RL and percentage changes understate local changes.

**Claims affected.** B-01, B-02, B-04, C-01.

**What would close it.** Time-stamped Ri(t) for the whole sequence, with an equal-time wait without current.

## Topic 2: Relaxation analysis

**What the paper does.** Stretched-exponential fits at seven temperatures, Arrhenius fit (Sec. 3.2, Fig. 2e,f).

**What standard practice requires.** Fits shown with residuals and parameters; comparison with measured diffusion and ordering energies [C-001, C-007].

**Assessment.** The Arrhenius value reproduces from the plot (0.53 ± 0.01 eV) and agrees with S1 if room temperature was about 295 K. Gaps: fits not shown; amplitude drops from 4.5 % to 1.2 % between 300 and 330 K; one device; cited energies are about 0.97 eV (C-05).

**Claims affected.** C-02 to C-06.

**What would close it.** Faster sampling, fit table, second device.

## Topic 3: Optical and Kelvin-probe imaging

**What the paper does.** Background-subtracted reflectivity images; KPFM two weeks later (Secs. 2.3, 2.4).

**What standard practice requires.** Pristine reference images and, for KPFM, a tip reference for absolute values [C-004].

**Assessment.** Optical fronts are clear and follow the driven arm and current sign, which is the strongest evidence in the paper. Gaps: rims not separated from subtraction artefacts; no pristine KPFM map; maps from different devices and doses.

**Claims affected.** D-01 to D-05, E-01 to E-04.

**What would close it.** Before and after maps on one device per polarity.

## Topic 4: SLM and the conversion to oxygen content

**What the paper does.** dR/dT maps integrated to local R(T); Tc where R leaves zero; Tc to p by the parabola with Tc,max = 89.3 K (maximum slope); p to content on a linear bar (Secs. 2.5, 3.4).

**What standard practice requires.** One Tc criterion, a conversion valid for YBCO and its chain order [C-009], and uncertainties.

**Assessment.** The method locates the suppressed region. Gaps: mixed Tc criteria; no 1/8 correction; the content scale is only an approximation to the cited values; no spatial resolution or error estimate.

**Claims affected.** F-03, F-04, F-05.

**What would close it.** A stated criterion applied to both Tc and Tc,max, a measured point-spread function, XRD on the same device.

## Topic 5: Finite-element model

**What the paper does.** Coupled current, heat and oxygen transport; D0 = 1.4·10⁻⁸ m²/s, Ea = 0.5 eV (Sec. 2.6).

**What standard practice requires.** Parameters fitted as a consistent set and every stated parameter; a term for any mechanism the model is used to dismiss [C-001, C-004].

**Assessment.** Geometry from SEM, the experimental pulse train and a mesh check are sound. Gaps: (D0, Ea) pair mixed (A-05), Z* unstated, no thermomigration term (G-02). Peak temperatures above 600 K come from an idealised 5 µm substrate and are not checked against measurement.

**Claims affected.** A-05, G-01, G-02, G-04, G-05, G-06.

**What would close it.** A sensitivity scan in Ea, D0, Z* and a Soret term.

## Topic 6: Agreement between techniques

**What the paper does.** Uses optics, KPFM, SLM and XRD on different devices and states.

**What standard practice requires.** Quantities compared on one scale.

**Assessment.** Direction and location agree qualitatively. Magnitudes do not yet: XRD after three runs corresponds to a content change near 0.08, SLM reports depletion to 6.5 on another device. This is a cross-device comparison and not a refutation.

**Claims affected.** F-04, G-03.

**What would close it.** XRD and SLM on one device in one state.

## Topic 7: Replication and availability

**What the paper does.** "Several devices"; main data in a Dataverse without an identifier.

**What standard practice requires.** Counts per result and a data identifier.

**Assessment.** Gap: most panels are one device; no code; videos not available with this version.

**Claims affected.** A-01, C-03, C-04.

**What would close it.** Device table and DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identifiers | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | C-03, C-04, F-04 |
| P-3 | Null and pristine controls | departs | B-01, E-03 |
| P-4 | Alternatives measured | departs | C-06, D-02 |
| P-5 | Processing and robustness | not enough detail to tell | D-05, F-04 |
| P-6 | Independent methods agree | departs | Topic 6 |
| P-7 | Conclusions match results | departs | B-02, H-02 |
| P-8 | Values agree across paper | departs | B-04; Fig. 5 caption swaps markers |
| P-9 | Device counts | departs | A-01 |
| P-10 | Stress-to-read delay | departs | B-04, Topic 1 |
| P-11 | Energy against measured values | departs | C-05 |
| P-12 | Tc to content validity | departs | F-03, F-04 |
| P-13 | Model parameters and tests | departs | A-05, G-02 |

## Effect on verdicts

No verdict changed.
