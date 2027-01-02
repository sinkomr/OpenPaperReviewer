# Phase 5: Methods

## Topic 1: Powder neutron diffraction, structure

**What the paper does.** POWGEN data, 2–600 K, three frames; Rietveld fits with GSAS-II (Sec. 4.2). P2₁/m against Cmcm at high Q (Suppl. Fig. 3).

**What standard practice requires.** High-resolution data over wide Q, competing space groups compared. This is met.

**Assessment.** Sound for the transition and the monoclinic cell. Gaps: the 300-peak decomposition is illustrative only (C-02), and no two-phase fit is reported near the transition although Fig. 4a shows hysteresis.

**Claims affected.** C-01, C-02, A-02.

**What would close it.** Phase fractions against temperature.

## Topic 2: Magnetic structure solution

**What the paper does.** k = 0 models refined; DFT used to choose (Suppl. Figs. 6, 7).

**What standard practice requires.** Say which models the data cannot separate.

**Assessment.** Gap. In the hexagonal phase the in-plane angle is invisible to powder data (this review's calculation, B-03). In the monoclinic phase two models fit comparably; the choice rests on DFT. DFT configurations A, B and C differ by at most 0.17 meV per cell, which the paper does not discuss. No magnetic R factors, no uncertainty on the net moment.

**Claims affected.** B-03, B-06, C-04, D-06.

**What would close it.** Single-crystal polarised neutrons.

## Topic 3: Consistency between techniques

**What the paper does.** Compares M(H) with the ordered moment (Sec. 2.4).

**Assessment.** Gap. Net moment 0.71 µB/Mn (neutrons, 30 K) against 0.25 µB/Mn (Fig. 7b) and 0.33 µB/Mn (Fig. 4b) at 50 kOe. The two magnetisation figures differ from each other by about 30 % (different specimens). Transition temperatures differ between powder (295 K) and transport bars (310 K), which the paper states.

**Claims affected.** C-04, C-06.

**What would close it.** Magnetisation to saturation on the neutron powder.

## Topic 4: Hall data processing

**What the paper does.** Antisymmetrises a single loop; fits R0 and S_A at H > 26 kOe; subtracts (Sec. 2.4, 4.3).

**What standard practice requires.** Coefficients with errors, window sensitivity, and a test that no other anomalous term remains [C-004] [C-005].

**Assessment.** Gap. The method follows ref. [25] [C-003] and the authors disclose that the two branches are not independent. R0, S_A and their errors are not given. The Methods wording ("one half of the difference between the resistance measured on decreasing and on increasing the field") does not say that the field sign is reversed between the two; taken literally it would return half the hysteresis, not the odd part.

**Claims affected.** E-05, E-06, E-08.

**What would close it.** Tabulated coefficients, minor loops, two-component fit, raw ρ data.

## Topic 5: DFT and topology

**What the paper does.** VASP with SOC, 12×12×12, Wannier models, WannierTools (Sec. 4.4). The +U omission is stated.

**Assessment.** Partly sound: the symmetry analysis of both phases checks (D-02, D-04). Gaps: no AHC k mesh or convergence; no node table; no tilt classification; computed moments not reported; AHC at E_F disagrees with ref. [29] [C-001] and does not show the stated enhancement.

**Claims affected.** D-01, D-05, D-06, D-07.

**What would close it.** Convergence test, node tables, moments.

## Topic 6: Samples

**What the paper does.** Gives separate heat treatments for neutron powder and transport bars (Sec. 4.1); 5.5 wt% MnO is identified and held fixed.

**Assessment.** Sound disclosure. Transport bars were not checked by diffraction as reported, so their phase purity is unknown; this matters for E-06 (a second Hall channel).

**Claims affected.** A-03, E-06.

**What would close it.** Diffraction of the measured bars.

## Topic 7: Data and code availability

**What the paper does.** Zenodo deposit for data; code on request.

**Assessment.** Deposit stated. This review could not read the record (HTTP 429 on two attempts), so its contents are unchecked.

**Claims affected.** none.

**What would close it.** Reading the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | not enough detail to tell | Topic 7 |
| P-2 | Uncertainties stated and carried | departs | E-08; C-04 |
| P-3 | Controls and alternatives | departs | E-03, E-06 |
| P-4 | Processing described, robust | departs | Topic 4; C-02 |
| P-5 | Evidence proportionate, independent | departs | D-06, E-03 |
| P-6 | Internal consistency | departs | A-01, B-05, C-05, D-03 |
| P-7 | Independent samples stated | complies | Sec. 4.3: two samples; E-02 |
| P-8 | Powder-degenerate models | departs | Topic 2; B-03 |
| P-9 | Moment against magnetometry | departs | Topic 3; C-04 |
| P-10 | Alternatives to THE | departs | E-06 |
| P-11 | AHC convergence and comparison | departs | D-01, D-05 |
| P-12 | Weyl node listing | departs | D-06, D-07 |

## Effect on verdicts

No verdict changed.
