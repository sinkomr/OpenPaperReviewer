# Phase 5: Methods deep-dive

## Topic 1: PUND measurement and Vc extraction

**What the paper does.** AFG plus oscilloscope, ~100 wake-up cycles, prepoling, integration of current (p. 8).

**What standard practice requires.** Pulse amplitude, rise/fall time, delay, device area and cycling state, as reported for example by Hur et al. [C-002].

**Assessment.** Gap: no waveform timing or frequency; amplitude only implicit in the plots (±3 V and ±4 V for the two stacks in Fig. 1b); Vc not defined; window-limited points plotted as values. The open TiN loop in Fig. 2a (about 14 against 8.5 µC/cm²) is not discussed. Showing raw I–V at several temperatures is sound practice and lets a reader see the collapse.

**Claims affected.** B-01, B-02, C-01, C-07.

**What would close it.** Timing and amplitude table, raw voltage and current traces, Vc definition.

## Topic 2: Replication and controls

**What the paper does.** Pt/HZO/Pt as symmetric control; as-deposited films as TLM controls.

**What standard practice requires.** Number of devices and spread; repeat thermal cycles (logic of P-20).

**Assessment.** The controls are well chosen. Gap: no device count, spread or warming sweep anywhere. No unoxidized-but-annealed TiN capacitor or film, so oxidation and annealing are not separated.

**Claims affected.** C-02, C-03, C-05, G-02.

**What would close it.** Several devices per stack; a capacitor with TiN protected from oxidation.

## Topic 3: XPS and structure

**What the paper does.** Al Kα, 45°, Shirley background, pseudo-Voigt doublets (pp. 8, 11); GIXRD.

**What standard practice requires.** Stated charge referencing, constraints and residuals [C-018, abstract read].

**Assessment.** Gap: contradictory charge-referencing statements; buried-interface preparation not described; no depth information; no fit residuals. GIXRD does not separate o and t phases.

**Claims affected.** D-01, D-02, D-03, B-06.

**What would close it.** Describe the XPS specimen; STEM-EELS on the measured stack.

## Topic 4: TLM

**What the paper does.** Electrode-only films oxidized by the ALD ozone sequence and RTA, Al pads, L = 10–200 µm (p. 12). One Rs per condition in Fig. 4.

**What standard practice requires.** R against L with fits and contact resistance [C-019, record only: unverified judgement].

**Assessment.** Gap: no R–L data, no cold temperature, no oxidized-film thickness, no uncertainty. Values are hard to reconcile (oxidized TiN more conductive than as-deposited at room temperature; Pt rising on cooling). Using films treated like the device bottom electrode is a sound idea.

**Claims affected.** E-02, E-03, E-04, E-05, F-01.

**What would close it.** Raw I–V per spacing, fits, several temperatures, four-point check.

## Topic 5: Modelling

**What the paper does.** Two-point activation estimate (p. 13); series-capacitor thickness estimate (p. 14).

**What standard practice requires.** A model is tested against more data than it has free parameters.

**Assessment.** Gap: both are arithmetically right and unconstrained. Sensitivity of d to ε and inputs is given under F-02. Capacitance against temperature and frequency, which would test the series-layer picture directly, was not measured or not shown.

**Claims affected.** E-05, F-01, F-02.

**What would close it.** C–V and impedance against temperature; thickness series.

## Topic 6: Data and supplement

**What the paper does.** Data "available on request"; Figs. S1, S2 referred to.

**What standard practice requires.** Deposited data for main results (C-AVAILABILITY card).

**Assessment.** Gap: supplementary figures not in the arXiv record; publisher page not reachable.

**Claims affected.** D-05, C-04, C-05.

**What would close it.** Post the supplement with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 3, 4 |
| P-3 | Uncertainties stated | departs | B-01, D-02 |
| P-4 | Uncertainty propagated | departs | E-05, F-02 |
| P-5 | Calibration | departs | Topic 3; temperature sensor not described |
| P-6 | Null control | complies | C-08 |
| P-7 | Blinding, randomization | not applicable | device physics comparison |
| P-8 | Alternatives measured | departs | F-01 |
| P-9 | Processing described | departs | C-07 |
| P-10 | Raw data shown | not enough detail to tell | I–V shown; R–L not (Topic 4) |
| P-11 | Robust to processing | not enough detail to tell | D-02 |
| P-12 | Evidence proportionate | departs | E-03, F-01 |
| P-13 | Independent evidence | departs | D-01, F-01 |
| P-14 | Conclusions within results | departs | G-02, G-03 |
| P-15 | Beyond limits | departs | E-04 (recall, unverified) |
| P-16 | Consistency | departs | C-01 onset; D-01 calibration |
| P-17 | Numbers recomputable | complies | E-05, F-02 |
| P-18 | Figures match text | departs | B-03, C-03, C-07 |
| P-19 | Separate data | complies | panels show distinct traces |
| P-20 | Sample count | departs | Topic 2 |
| P-21 | Effect sizes with uncertainty | departs | B-02 |
| P-22 | Selection disclosed | departs | Topic 2 |
| P-23 | Scatter | not enough detail to tell | single points per condition |
| P-24 | PUND parameters | departs | Topic 1 |
| P-25 | Matched conditions across T | not enough detail to tell | Topic 1 |
| P-26 | XPS reporting | departs | Topic 3 |
| P-27 | TLM raw data | departs | Topic 4 |
| P-28 | Film thickness behind Rs | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
