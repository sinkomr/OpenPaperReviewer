# Phase 5: Methods deep-dive

## Topic 1: Transmission measurement and filter simulation

**What the paper does.** Finite-element and circuit simulation of S21, compared with measured traces (Figs. 1d,h, 3d,e).

**What standard practice requires.** A stated reference level and noise floor when rejection or loss is compared with simulation (reviewer judgement).

**Assessment.** Sound for edge and mode frequencies; gap for insertion loss and deep rejection. The cutoff is 6.5 GHz in the design text and 6.3 GHz in the simulations of p. 5 and Fig. S4; the paper does not say why.

**Claims affected.** A-05, B-05.

**What would close it.** Through-line normalization and a plotted noise floor.

## Topic 2: Readout

**What the paper does.** JPA-assisted single-shot readout with multilevel classification; LPF uses initialization by reset. F = 1/2[P(0|g)+P(1|e)].

**What standard practice requires.** Definition, repetitions, integration time and classification rule [C-006].

**Assessment.** Definition and pulse length are given and histograms shown. Repetitions, integration window, number of qubits averaged, meaning of the quoted uncertainties and the multilevel rule are missing. Simultaneous (multiplexed) readout is not reported, although scalability is claimed.

**Claims affected.** B-01, B-02, B-06, E-01.

**What would close it.** A per-qubit table and a multiplexed readout run.

## Topic 3: Randomized benchmarking

**What the paper does.** Clifford RB to 2000 gates on three qubits per device.

**What standard practice requires.** Decay fit giving an average error per gate, with its convention and uncertainty [C-007].

**Assessment.** Decay data are shown and consistent with the quoted values if these are per physical gate. Gate length and convention are not stated.

**Claims affected.** B-03.

**What would close it.** Gate length, per-qubit errors with fit uncertainties.

## Topic 4: Lifetime comparison and the Purcell model

**What the paper does.** Eq. (3) bars against box plots (Fig. 3c); black-box admittance simulation (Eq. 4, Fig. 3f,g); mean T1 per order (Fig. 3b).

**What standard practice requires.** A filterless reference with stated inputs; higher modes considered when qubits sit above the resonator [C-005].

**Assessment.** Gap. g is not given, no filterless device was measured, the model is never overlaid on data, and, if internal loss is equal across groups, its predicted order dependence is several times smaller than measured. Measured qubit frequencies are not listed. One planar chip carries all four orders, with no replicate. HPF T1 (planar chip) and HPF readout (flip-chip) come from different devices with the same labels H1-H3.

**Claims affected.** C-01, C-02, C-03, C-04, C-06.

**What would close it.** T1(f) for every order with the model overlaid, inputs per qubit, a replicate chip.

## Topic 5: Reset

**What the paper does.** Swap maps on the resonator and dissipation modes (Fig. 4b,c), LPF only.

**What standard practice requires.** Residual population with readout error, against time (as in [C-001]).

**Assessment.** Gap: maps only, no number. The fitted "T1" inside the dissipation dip comes from data with swap fringes.

**Claims affected.** D-02, D-03, D-06, E-06.

**What would close it.** Line cuts with residual populations.

## Topic 6: Internal consistency and availability

**What the paper does.** Data and code on request.

**Assessment.** Eq. (2) is dimensionally wrong; Table I is correct. The LPF mode lies in the LPF tuning range, away from the sweet spot. The asymmetric-filter maps do not follow the stated m + n rule. Data are available only on request.

**Claims affected.** A-04, A-08, C-04, C-10.

**What would close it.** An erratum and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 (on request only) |
| P-2 | analysis repeatable | departs | C-08; Topic 4 |
| P-3 | uncertainties defined | departs | B-01, D-03 |
| P-4 | uncertainty on derived limit | departs | C-01 |
| P-5 | S21 reference level | departs | A-05, B-05 |
| P-6 | filter-free control | departs | B-04, C-01 |
| P-7 | alternatives tested | departs | C-03, C-04 |
| P-8 | classification described | departs | B-06 |
| P-9 | T1 at mode robust | departs | D-01 |
| P-10 | conclusions match results | departs | E-01, E-02, E-05, E-06 |
| P-11 | values agree throughout | departs | A-08; Topic 1 |
| P-12 | numbers recomputable | departs | A-04, C-06, C-10; Table I complies (A-02) |
| P-13 | figures show text | departs | C-02 |
| P-14 | sample sizes stated | departs | B-01, C-04 |
| P-15 | effect size and spread | not enough detail to tell | C-03, C-05 |
| P-16 | selections disclosed | not enough detail to tell | B-01 (best qubit labelled; others not shown) |
| P-17 | readout definition and counts | departs | Topic 2 |
| P-18 | RB convention | departs | Topic 3 |
| P-19 | filterless limit inputs | departs | C-01; Topic 4 |

## Effect on verdicts

No verdict changed.
