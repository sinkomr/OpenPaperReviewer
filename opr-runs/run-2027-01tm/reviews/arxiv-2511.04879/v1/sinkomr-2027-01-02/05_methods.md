# Methods deep-dive

## Topic 1: Low-temperature magnetotransport and tensor conversion

**What the paper does.** Four-terminal Rxx, Rxy on a Hall bar (L/W = 2), converted with Eq. 1 (pp. 4, 10).

**What standard practice requires.** Symmetrized or antisymmetrized data where mixing is possible, stated excitation current, and error on the geometric factor.

**Assessment.** Sound for the qualitative behaviour; quantized Rxy = h/e2 at zero field validates the Hall channel. Gap: σxx at high field equals (L/W)/Rxx, so its absolute value carries the full uncertainty of the effective aspect ratio, which is not given. A 2% error in L/W moves σxx by 2%, as large as the departures from e2/h under discussion. No excitation current or heating check.

**Claims affected.** B-01, B-02, D-02.

**What would close it.** Measured device dimensions with uncertainty, excitation current, and a reciprocity check.

## Topic 2: Corbino two-terminal measurement

**What the paper does.** σ2T from Eq. 2 with R1/R2 = 1/4 (pp. 5, 10).

**What standard practice requires.** Line and contact resistance measured or bounded, since they add in series [C-015 for the geometry].

**Assessment.** Sound geometry, independent of edges. Gap: at R2T ≈ 5.7 kΩ a series resistance of 100 Ω is 1.8%; none is reported.

**Claims affected.** A-03, B-04, B-05.

**What would close it.** A stated series resistance, or a four-terminal Corbino measurement.

## Topic 3: Controls and sample set

**What the paper does.** One heterostructure; one Hall bar and one Corbino disk shown.

**What standard practice requires.** For a claim of a universal value, variation of what should not matter (thickness, doping, disorder, wafer).

**Assessment.** Gap. The two geometries are a good check against edge conduction; no control varies the material.

**Claims affected.** B-01, F-01, F-07, G-03, G-04.

**What would close it.** Several wafers with different thickness and doping.

## Topic 4: Criticality and activation analysis

**What the paper does.** Flow diagrams against angle and field; Arrhenius fits (pp. 5–7, 11–12).

**What standard practice requires.** Temperature-independent crossing and power-law slope for criticality [C-001, C-009]; activation fits where kBT ≪ Ea, with ranges and uncertainties.

**Assessment.** Gap. No scaling analysis. Ea near 90° is far below the fit temperatures; the broken axis of Fig. 3b changes scale by about 13 without saying so.

**Claims affected.** C-06, C-07, D-04, G-02, G-03.

**What would close it.** Scaling analysis of the existing T sweeps; fit table; equal or labelled axis scales.

## Topic 5: Gate sweeps and derivative

**What the paper does.** σxx(Vg) and its derivative; plateau and gap widths marked (pp. 7, 13).

**What standard practice requires.** A stated width criterion, derivative method, sweep direction and hysteresis.

**Assessment.** Gap. The raw curves are shown, which is good and allows the width to be checked; no criterion, smoothing or hysteresis information is given. The high-field minimum is displaced from the marked neutrality point.

**Claims affected.** E-02, E-03, E-04, F-06.

**What would close it.** Disclosure of derivative and width rules; Hall data against Vg.

## Topic 6: Puddle model

**What the paper does.** Eqs. 4–6 with literature C, Δex and vF (pp. 8–9).

**What standard practice requires.** n* computed self-consistently from independently measured nimp, within the stated validity range [C-004, C-005].

**Assessment.** Gap. Calibrated on the quantity it explains; outside the range; numerical inconsistencies (C = 150 against 165; g = 2 used with a per-surface n*).

**Claims affected.** F-01, F-03 to F-07.

**What would close it.** A calculation with measured inputs that predicts σxx(Vg), including its uncertainty.

## Topic 7: Availability

**What the paper does.** No data or code statement; Supplementary notes referred to but not posted.

**What standard practice requires.** Data for the figures and the supplementary material with the preprint.

**Assessment.** Gap.

**Claims affected.** A-01 (growth details).

**What would close it.** Posting the supplement and source data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis reproducible | departs | Topics 4, 5 |
| P-3 | uncertainties | departs | B-01, D-04, E-03 |
| P-4 | calibration described | departs | Topics 1, 2 |
| P-5 | control sample | departs | Topic 3 |
| P-6 | alternatives measured | departs | F-01; Corbino (B-05) complies for edges |
| P-7 | proportion of evidence | departs | B-01, G-04 |
| P-8 | conclusions match results | departs | G-01, G-04, C-05 |
| P-9 | values beyond limits | complies | no value exceeds a known bound |
| P-10 | consistent values | departs | A-01, F-03 |
| P-11 | numbers recompute | departs | F-04 to F-06 |
| P-12 | figures match text | departs | B-02, B-03, E-02 to E-04 |
| P-13 | separate data in panels | complies | no repeated traces seen; Figs. 1–4 show distinct sweeps |
| P-14 | number of devices stated | departs | Topic 3 |
| P-15 | plateau and convergence | departs | B-01, B-02, D-02, E-02 |
| P-16 | scaling evidence | departs | C-06, C-07 |
| P-17 | activation fit range | departs | D-04 |
| P-18 | model validity | departs | F-01, F-04 |

## Effect on verdicts

No verdict changed.
