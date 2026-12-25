# Methods deep-dive

## Topic 1: Growth and sample selection

**What the paper does.** Precursor at 1100 °C in quartz, then pellet at 1400 °C in air for 36 h; colorless crystals hand-picked from a product with yellow material (pp. 5-6).

**What standard practice requires.** A recipe with heating and cooling rates, and a record of which batch fed which measurement.

**Assessment.** Sound for masses, ratio, temperatures and three repeats. Gap: no heating or cooling rates, no crystal photograph, no batch per measurement.

**Claims affected.** A-02, A-03.

**What would close it.** Rates, a photograph, batch labels.

## Topic 2: Diffraction and phase purity

**What the paper does.** SCXRD of one fragment; PXRD of hand-picked crystals compared by eye with a simulation (Figs. 2, S1; Table 3).

**What standard practice requires.** A whole-pattern refinement that accounts for every reflection (unverified judgement, P-18).

**Assessment.** SCXRD sound by its indicators (R1 0.027, GoF 1.11; derived values recompute). PXRD gap: uniform offset near +0.11°, unexplained intensities, and an extra 29.9° reflection in the colorless fraction. SEM, optics and magnetometry all use hand-picked or surface-coated crystals, so purity matters to each.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Rietveld fit with zero, preferred orientation and second phases; the CIF.

## Topic 3: Composition

**What the paper does.** EDS on two crystals, one region each; ±1.0 at% as reproducibility.

**What standard practice requires.** State the accuracy basis and the number of regions; the paper does both.

**Assessment.** Sound for the 2:1 ratio. Limited for product-wide homogeneity.

**Claims affected.** D-01, D-02.

**What would close it.** More polished crystals.

## Topic 4: Optical processing

**What the paper does.** Kubelka-Munk of powder against BaSO4, direct Tauc fit at 3.35-3.50 eV; indirect plot in Fig. S2.

**What standard practice requires.** Baseline treatment stated, and transition type not chosen by fit appearance alone (P-20, unverified judgement).

**Assessment.** The direct fit reproduces. Gaps: the plotted quantity reaches zero three times, showing reflectance crossing 1; the indirect model was set aside because of that feature; no R spectrum; fit windows not listed; no uncertainty.

**Claims affected.** E-01, E-02, E-03, E-04, E-05.

**What would close it.** Raw reflectance, blank, baseline correction, both Tauc forms with stated windows.

## Topic 5: Magnetometry and Curie-Weiss analysis

**What the paper does.** Field-cooled χ at 0.5 T of several random crystals in film in a straw; CW fit 147.3-257.9 K without χ0; five nearby windows.

**What standard practice requires.** Sample mass, holder background, and for Yb3+ a treatment of crystal-field effects [C-003].

**Assessment.** The fit arithmetic is right. Gaps: mass and background not given; Fig. 6a and Fig. S3 differ by 2; χ⁻¹ flattens above 265 K without explanation (a paramagnet's χ should keep falling; speculation: background or thermal settling at the start of cooling); parameters depend strongly on window. Random crystal orientation gives an imperfect powder average, so anisotropy adds an uncontrolled uncertainty (speculation on size).

**Claims affected.** F-05, F-06, F-07, F-10, F-12.

**What would close it.** Weighed, powdered or oriented sample, blank subtraction, χ0 + CW over several regimes, low-temperature data.

## Topic 6: Availability

**What the paper does.** CCDC number for the CIF; other data on request (p. 26).

**What standard practice requires.** Data behind headline figures accessible.

**Assessment.** Partial. CIF "submitted as supplementary materials" is not with the arXiv version; CCDC entry not retrieved in this run; χ(T) and reflectance only on request.

**Claims affected.** B-01.

**What would close it.** Ancillary files with CIF, χ(T), R(λ) and PXRD data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and CIF available | departs | Topic 6 |
| P-2 | Repeatable description | departs | Topic 1 |
| P-3 | Uncertainties on headline values | departs | E-03, F-06, F-07 |
| P-4 | Model uncertainty carried through | departs | Topics 4, 5 |
| P-5 | Calibration and background | departs | Topics 2, 4, 5 |
| P-6 | Blank or baseline control | departs | E-01, F-04 |
| P-7 | Alternatives tested | departs | C-02, E-05, F-04 |
| P-8 | Processing steps described | not enough detail to tell | Topics 4, 5 |
| P-9 | Robustness to fit windows | departs | E-04, F-05 |
| P-10 | Independent lines of evidence | complies | B-01, C-01, D-02 |
| P-11 | Conclusions match results | departs | F-10 |
| P-12 | Values beyond limits | departs | E-01 |
| P-13 | Same values everywhere | departs | F-12, B-04 |
| P-14 | Derived numbers recompute | complies | B-01, B-03, F-06 |
| P-15 | Figures show what text says | departs | B-05, F-12 |
| P-16 | Number of samples stated | departs | D-01, Topic 5 |
| P-17 | Scatter fits measurement | complies | F-03 |
| P-18 | PXRD fully accounted for | departs | C-01, C-02 |
| P-19 | θ separated from crystal field | departs | F-05 to F-10 |
| P-20 | Tauc baseline and type | departs | E-02, E-05 |

## Effect on verdicts

No verdict changed.
