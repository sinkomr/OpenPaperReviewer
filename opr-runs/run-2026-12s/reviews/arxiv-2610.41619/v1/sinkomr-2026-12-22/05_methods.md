# Phase 5: Methods deep-dive

## Topic 1: Capacitance dilatometry

**What the paper does.** Küchler cell, two plate samples (b and c), 0.15-1.5 K, slow sweeps, bidirectional sweeps at transitions (Figs. 2, 3, 6).

**What standard practice requires.** Stated resolution, hysteresis check, and a statement on cell background and sample alignment (reviewer judgement, unverified).

**Assessment.** Sound for the b axis: signal (2.4e-5) is far above resolution (7e-9), and SDW-UUD coincidence in up and down sweeps serves as an internal reference. Gap: no cell-background statement, which matters for the c axis (range 1.4e-6 and a smooth non-monotonic curve that continues in saturation); the two geometries disagree on the lowest transition field (1.8 against 1.5 T) without comment.

**Claims affected.** B-05, B-06, F-07.

**What would close it.** Alignment check, background measurement, transition fields tabulated per sample.

## Topic 2: Ultrasound

**What the paper does.** Pulse echo, c33 (PVDF) and c22 (LiNbO3) on separate crystals; striction correction argued negligible; slow checks at 1e-4 T/s.

**What standard practice requires.** Frequencies, sample lengths and temperatures stated consistently.

**Assessment.** Sound in the main. The Methods give c22 as measured between 0.1 and 1.5 K while Fig. 7 labels it 60 mK; the first c22 transition appears near 1.75 T. A single slow rate cannot by itself exclude non-equilibrium.

**Claims affected.** C-01, A-01.

**What would close it.** State c22 temperatures and transition fields.

## Topic 3: Derivative maps and interpolation

**What the paper does.** False-colour dX/dH maps; above 0.5 K interpolation follows the specific-heat boundaries (Figs. 4, 5, 10).

**What standard practice requires.** Maps whose features do not depend on the boundaries they are compared with.

**Assessment.** Gap. Near-horizontal boundaries are invisible; the interpolation uses the comparison data. Fig. 5 is filled up to 1.5 K although Fig. 3 shows c-axis curves only to 1.1 K, and the caption does not say what fills the rest.

**Claims affected.** B-01, C-03.

**What would close it.** Temperature sweeps; maps without boundary-aligned interpolation.

## Topic 4: Exchange-striction analysis

**What the paper does.** J4-only model, mean field, endpoints fitted (Eqs. 1-12); sound velocity split into two terms (Eqs. 13-19).

**What standard practice requires.** All strain-dependent terms bounded, and both velocity terms checked against their limits [C-004, C-005].

**Assessment.** The thermodynamics and algebra are correct, and Eqs. (11), (18), (19) reproduce numerically. Gap: J1 and anisotropy striction are not bounded; the ±0.01 carries no model uncertainty; the c33 assignment to the first-derivative term is not computed for the bonds involved; the a axis is not measured. Reviewer calculations: exact diagonalization shows the classical correlator change is within 8% of the quantum one, so mean field is not the main error; the J1 term is the larger one.

**Claims affected.** E-02, F-01 to F-09.

**What would close it.** Uniaxial-strain dependence of J1 and D; a joint fit with uncertainties.

## Topic 5: Uncertainty, replication, availability

**What the paper does.** Uncertainties on lengths, velocities, TN, J and Eq. (11).

**What standard practice requires.** Stated origin of uncertainties, sample counts, data deposit.

**Assessment.** Gap: origin of ±0.01 and ±0.02e-5 not given; V0 not given; one sample per geometry implied; no data or code statement.

**Claims affected.** F-01.

**What would close it.** Data deposit and an error budget.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainty on derived values | departs | F-01, F-03 |
| P-3 | Instrument resolution | complies | A-02 |
| P-4 | Controls and hysteresis reference | complies | D-01, D-02 |
| P-5 | Alternatives tested | departs | E-02, E-09 |
| P-6 | Interpolation robustness | departs | Topic 3 |
| P-7 | Conclusions matched to results | departs | B-01, B-03, F-02 |
| P-8 | Internal consistency | departs | B-05, C-01, B-06 |
| P-9 | Sample numbers | not enough detail to tell | Topic 5 |
| P-10 | Transition fields across samples | departs | B-05 |
| P-11 | All strain-dependent couplings | departs | E-02 |
| P-12 | Velocity decomposition | departs | F-08 |
| P-13 | Quantitative M comparison | departs | B-03, E-06 |

## Effect on verdicts

No verdict changed.
