# Methods deep-dive

## Topic 1: Resonator spectroscopy and circuit model

**What the paper does.** Fits asymmetric resonances, models capacitive loading with two parameters, computes C0 by conformal mapping (Sec. III, App. A).

**What standard practice requires.** Report the circuit parameters and test the model on data it was not fitted to (unverified judgement).

**Assessment.** The ratio f ∝ 1/√LJ is sound. Gap: C0, CC, ω0 are not given; the model has no spare data point; App. A has "real part" for imaginary part and CJ for C0.

**Claims affected.** B-02, B-04.

**What would close it.** A parameter table and a third measured mode.

## Topic 2: Field protocol and interference model

**What the paper does.** Warms above Tc before each field point; integrates a short-junction CPR with a linear phase; fits τ and B0 on the central lobe.

**What standard practice requires.** Compare B0 with geometry, show residuals [C-001].

**Assessment.** The warm-up protocol and the inversion (Eq. 6, re-derived) are sound. Side lobes, not used in the fit, independently show a skewed CPR. Gap: B0 not quoted and 15-50% above Φ0/(a w); residuals not shown.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** B0 per device, magnet calibration, residual plot.

## Topic 3: Reproducibility across devices and cooldowns

**What the paper does.** One device analysed quantitatively, in two cooldowns (Fig. C.2); a second compared by eye.

**What standard practice requires.** Say which data belong to which cooldown and carry the difference into derived values.

**Assessment.** Showing two cooldowns is good practice. Gap: the zero-field frequency changes by about 20% and only the change in τ is discussed; Figs. 2a and 2b are not labelled by cooldown.

**Claims affected.** B-04, C-11, E-01.

**What would close it.** Per-cooldown table.

## Topic 4: Uncertainties

**What the paper does.** ±20% on LJ; ±0.06 on τ from the offset field.

**What standard practice requires.** Propagation into derived values.

**Assessment.** The two stated error sources are identified; N and ΔN carry none; 0.1% accuracy is unsupported.

**Claims affected.** C-09, C-11.

**What would close it.** An uncertainty budget.

## Topic 5: Loss, gating and availability

**What the paper does.** No quality factors, no gate data, no data availability statement.

**What standard practice requires.** Loss figures for loss and superinductor claims [C-004].

**Assessment.** Gap.

**Claims affected.** A-04, E-06.

**What would close it.** Qi(B, f) and gate sweeps; deposit of S21 data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Devices and cooldowns per result | departs | E-01; Topic 3 |
| P-2 | Processing described | complies | B-07; Topic 2 |
| P-3 | Consistent samples and values | departs | B-04, D-02 |
| P-4 | Controls | departs | A-04, D-03 |
| P-5 | Conclusions match results | departs | E-06, C-10 |
| P-6 | Circuit parameters reported | departs | B-02; Topic 1 |
| P-7 | Inductance budget | departs | A-03 |
| P-8 | Uncertainty propagated | departs | C-09, C-11 |
| P-9 | Model assumptions | complies | C-01, C-03 |
| P-10 | Period against geometry | departs | C-04 |
| P-11 | CPR fit with residuals | departs | C-06, D-01 |
| P-12 | Distribution tested | departs | C-10 |
| P-13 | Values recompute | departs | D-02 |
| P-14 | Availability and outlook | departs | E-03; Topic 5 |

## Effect on verdicts

No verdict changed.
