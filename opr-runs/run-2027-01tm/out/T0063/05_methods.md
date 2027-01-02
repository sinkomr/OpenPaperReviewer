# Phase 5: Methods deep-dive

## Topic 1: Hall quantization and measurement calibration

**What the paper does.** Quotes Ryx against −h/6e² from lock-in measurements, shows raw (Fig. 2C) and antisymmetrized (Fig. S7D) cuts, and ascribes the offset to gain drift (Sec. S5).

**What standard practice requires.** A Hall value field-antisymmetrized and quoted with an instrument uncertainty; for scale, metrological work uses a cryogenic current comparator [C-008]. The first half is this review's judgement.

**Assessment.** Gap: no calibration or uncertainty of the chain; the quoted 2% holds only for the raw data (to about 2.4%), and the antisymmetrized data lie 2.8 to 4.2% off. Sound: both versions of the data are shown, which is what allows this to be checked.

**Claims affected.** B-02, B-04, C-03, C-04.

**What would close it.** A reference resistor measured through the same chain and an error budget.

## Topic 2: Density axes, trajectory and activation analysis

**What the paper does.** Converts gate voltages with a parallel-plate model (Sec. S1), takes cuts along the Rxx dip, and fits Arrhenius gaps at fixed density from a separate cool-down.

**What standard practice requires.** Consistent density calibration across cool-downs, and a fit window with its sensitivity (judgement).

**Assessment.** Gap: the marked densities of Fig. 2D, E do not match the C = −6 line, and the upper axes of Fig. 2B, C disagree with Fig. 2A. The Landau-fan identification itself is consistent across Figs. 2A, 3E, S7 to S9.

**Claims affected.** B-05, B-06, B-07, D-04.

**What would close it.** Corrected axes; each cool-down's neutrality point and capacitances; refitted gaps.

## Topic 3: Contacts, longitudinal admixture and controls

**What the paper does.** Shows one Rxx and one Ryx configuration for device 1; other devices as support. Rxx < 0 is attributed to mixing (Secs. S5, S9).

**What standard practice requires.** Several probe pairs when domain networks are possible [C-001].

**Assessment.** Gap: no second contact pair, nonlocal measurement or current-reversal check on device 1. Rxx down to about −550 Ω at 37 mK (Fig. S9C) shows admixture comparable to or larger than the 100 Ω value quoted at 4.6 K.

**Claims affected.** A-03, C-02, E-01, E-02.

**What would close it.** All contact pairs and nonlocal resistances.

## Topic 4: Samples, domains and replication

**What the paper does.** One main device (twist 1.79 ± 0.02°), two others, and a separate sample for TFM. Fig. S22 also shows a "Device 4" panel that is not mentioned elsewhere.

**What standard practice requires.** The samples carrying each result named, and key results replicated (judgement).

**Assessment.** Sound: devices and their shortcomings are reported openly in Sec. S8. Gap: the domain structure of the transport device is not observed, and quantization is seen in one device.

**Claims affected.** A-04, A-06, C-07, C-08, E-01, E-02.

**What would close it.** Imaging of the transport device; a second quantizing device.

## Topic 5: Calculations

**What the paper does.** Continuum model with momentum-dependent tunnelling, Hofstadter spectra, orbital Zeeman model; Chern numbers of Hofstadter gaps assigned by tracing Středa lines (Sec. S7).

**What standard practice requires.** Chern numbers from eigenstates or an independent check (judgement); code or full parameters.

**Assessment.** Largely sound: parameters are given and twist-angle sensitivity is shown. Gaps: assignment is heuristic with a preference for s in 4Z; no sweep of tunnelling parameters; code only on request; energy axes of Figs. S13 and S16–S21 read eV for meV.

**Claims affected.** D-01, D-03.

**What would close it.** Released code; TKNN numbers for the neutrality gaps.

## Topic 6: Availability

**What the paper does.** Data stated to be in the Stanford Digital Repository [54] without identifier; figure code on GitHub; theory code on request.

**What standard practice requires.** An identifier for the deposit (card C-AVAILABILITY).

**Assessment.** Gap: no DOI or URL for the data; neither repository was opened by this review.

**Claims affected.** none.

**What would close it.** The repository identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposit identifier | departs | Topic 6 |
| P-2 | Code or analysis detail | not enough detail to tell | Topics 5, 6 |
| P-3 | Uncertainty on headline values | departs | B-02, B-03; Topic 1 |
| P-4 | Uncertainty propagation | departs | A-06, D-04 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Comparison without effect | not enough detail to tell | C-06, C-07 |
| P-7 | Alternatives measured | departs | E-01, E-02 |
| P-8 | Processing steps described | not enough detail to tell | Topic 2 |
| P-9 | Unprocessed data shown | complies | Figs. 2, S7 |
| P-10 | Robustness to processing | departs | B-06, C-03 |
| P-11 | Evidence for tier 3 | departs | E-01 |
| P-12 | Independent evidence lines | not enough detail to tell | E-01 |
| P-13 | Abstract matched to results | departs | B-02, E-01 |
| P-14 | Out-of-limit values explained | not enough detail to tell | Topic 3; C-02 |
| P-15 | Same samples and values | departs | Topic 4 |
| P-16 | Derived numbers recompute | departs | B-05, C-03 |
| P-17 | Figures match text | departs | B-07, C-05 |
| P-18 | Separate data in separate panels | complies | A-04; no duplicate seen by eye |
| P-19 | Devices and cool-downs stated | not enough detail to tell | Topic 4 |
| P-20 | Effect sizes reported | complies | B-02, B-04 |
| P-21 | Selection and fit range disclosed | departs | B-06 |
| P-22 | Scatter fits measurement | complies | Figs. S8, S9 |
| P-23 | Antisymmetrized Hall value quoted | departs | B-02, Topic 1 |
| P-24 | All contact pairs shown | departs | Topic 3 |
| P-25 | Arrhenius window adequate | departs | B-06 |
| P-26 | Hofstadter Chern numbers checked | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
