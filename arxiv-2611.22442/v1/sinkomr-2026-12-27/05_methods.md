# Phase 5: Methods

## Topic 1: Transformation fields from a noisy derivative
**What the paper does.** Takes the peak position of dM/d(µ0H); bars are peak widths (p. 4, Fig. 3).
**What standard practice requires.** A stated peak-finding or fitting rule, width definition and uncertainty (P-2, P-3).
**Assessment.** Gap. The STC derivative at 13 K has ripple of about 0.2 arb. units against peaks of 0.3–0.5, a flat-topped first-application peak and a double-peaked second-application curve. The value given for the latter (26.1 T) does not match the marker (28.2 T). Smoothing and width definition are not stated.
**Claims affected.** B-05, B-06, B-07, B-12, B-14, C-02.
**What would close it.** Numerical traces, the rule, fitted positions with uncertainties.

## Topic 2: Sample temperature on the microsecond pulse
**What the paper does.** Embeds powder in Stycast and labels data by initial temperature (pp. 3–4).
**What standard practice requires.** An estimate or measurement of self-heating (P-19); Kihara et al. use thin plates and direct thermometry [C-002].
**Assessment.** Gap, with no verdict depending on it alone. Calculation: irreversible work per loop is about ∮M d(µ0H) ≈ ΔM × W. Assumptions: ΔM = 60–90 J/(T·kg) (read from Fig. 2c, ND; STC is in arbitrary units), W = 24.7 T, half dissipated on each leg, adiabatic particle, C = γT + 1944 J/(mol K) × (T/Θ)^3 per mole of atoms with γ = 3.2 mJ/(mol K²), Θ = 300–362 K (Ni40.3Co9.7Mn31.5Ga18.5 martensite values from [C-002], with a wider low end), molar mass 59.6 g/mol, reversible entropy change neglected.
- Work: 1.5–2.2 kJ/kg per first loop = 88–132 J/mol.
- Solve γT²/2 + 1944 T⁴/(4Θ³) = H(13 K) + q.
- Result from 13 K: about 39–50 K after the first leg and 47–59 K after the first loop; still 39–50 K if half of the loop heat leaves the particle.
So the negative-field transformation in the "13 K" shot, and the A → M* transformations, occur well above 13 K. This estimate is falsified by thermometry showing a rise of only a few kelvin. Sensitivity: T varies roughly as q^(1/4) and Θ^(3/4).
**Claims affected.** B-01, C-02, C-03 (heating does not overturn it), D-03.
**What would close it.** The estimate or a measurement, and the delay between shots.

## Topic 3: Cross-instrument sweep-rate comparison
**What the paper does.** Compares STC at 13 K with ND at 4.2 K taken from ref. [19] (p. 7).
**What standard practice requires.** Several rates on one specimen at one temperature (P-6, P-20), as in ref. [23] [C-003].
**Assessment.** Gap. Instrument, temperature, specimen mounting (and possibly form), and field history (bipolar ringing STC pulse against unipolar ND pulse) change together with the rate. The paper discusses temperature and microstructure, not specimen form.
**Claims affected.** D-04, D-05.
**What would close it.** The same powder–epoxy specimen in both magnets at matched temperature.

## Topic 4: STC magnetometry processing
**What the paper does.** Shows M in arbitrary units; no description of pickup coils, compensation, background or drift, and no method reference.
**What standard practice requires.** Description of compensation and background removal (P-18), for example as in Takeyama et al. [C-013].
**Assessment.** Gap. In Fig. 2(a) the up and down branches differ at high field, where austenite should be nearly saturated, by up to about half a step height; the second-loop arrows are reversed. The large steps remain visible.
**Claims affected.** B-04, B-05, B-06.
**What would close it.** Description of the pickup and processing, with an empty-coil or no-sample shot.

## Topic 5: Specimens, repetition and history
**What the paper does.** One curve per condition. Number of specimens, renewal between temperatures, and inter-shot delay are not stated (P-16).
**Assessment.** Gap. A virgin-state first application at each temperature needs a fresh or re-heated specimen; Fig. 4 is consistent with that, but it should be said.
**Claims affected.** B-13, B-14, E-03.
**What would close it.** A statement of specimens, thermal resets and delays; repeat shots.

## Topic 6: What is sound
The two-shot design at each temperature is a direct within-instrument comparison, and it shows a change of at least 10 T in the increasing-field transformation, several times the width-based bars. The negative half-cycle gives a second, internal look at the cycled state. Powdering to limit eddy currents is sensible. The paper states that magnetization cannot identify the M* structure.

## Topic 7: Availability
No data statement; the traces behind Figs. 2–4 are not available (P-1).

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reproducible | departs | Topic 1 |
| P-3 | Uncertainties on fields | departs | Topic 1 |
| P-4 | Propagation into W, D | departs | B-07, B-14 |
| P-5 | Calibrations | not enough detail to tell | Topic 4 |
| P-6 | Control for rate | departs | Topic 3 |
| P-7 | Alternatives tested | departs | D-05 |
| P-8 | Processing described | departs | Topic 4 |
| P-9 | Robustness to processing | departs | B-06 |
| P-10 | Conclusions proportionate | departs | D-05, E-03 |
| P-11 | Independent measurements | departs | C-03 |
| P-12 | Same values everywhere | departs | B-06 |
| P-13 | Numbers recomputable | complies | B-07, B-09 |
| P-14 | Figures match text | departs | B-04, B-06, C-02 |
| P-15 | Separate data for separate runs | complies | Fig. 2 traces differ |
| P-16 | Specimen and shot numbers | departs | Topic 5 |
| P-17 | Scatter against noise | not enough detail to tell | Topic 1 |
| P-18 | STC compensation shown | departs | Topic 4 |
| P-19 | Self-heating quantified | departs | Topic 2 |
| P-20 | Several rates, one specimen | departs | Topic 3 |

## Effect on verdicts
No verdict changed.
