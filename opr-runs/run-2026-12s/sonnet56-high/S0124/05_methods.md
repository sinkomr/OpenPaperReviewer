# Phase 5: Methods

## Topic 1: Samples and controls

**What the paper does.** One sputtered Co/Ir/Co stack at each of four thicknesses on HF-etched Si, plus carbon-grid copies for TEM and one 5 nm Co film (Sec. 2, 3.1.2). No capped stack, no single Co layer on Si or on Ir, no repeat.

**What standard practice requires.** A causal claim about a surface oxide needs a sample that differs only in the oxide. Exchange-bias work compares field-cooled loops and controls [C-004], [C-005].

**Assessment.** Gap. The two Co layers differ in oxide and in underlayer at once, and with one sample per thickness a single unusual film (4 nm) cannot be told from a thickness trend.

**Claims affected.** C-10, D-06, E-05, F-04, G-01, G-05

**What would close it.** The same series with an in-situ cap; single Co layers on Si and on Ir; a repeat of the 4 nm deposition.

## Topic 2: XRR and layer thickness

**What the paper does.** Total thickness from a modified-Bragg fit of fringe positions (Eq. (1), Fig. 3).

**What standard practice requires.** Layer-resolved reflectivity modelling gives thickness, density and roughness of each layer.

**Assessment.** Gap. The total-thickness fit is a reasonable check of the trend, but totals differ from nominal by up to 3 nm, and every later per-layer number uses nominal values. Ir and Co thicknesses are not separated, although the data (clear multi-period fringes) could support it.

**Claims affected.** A-04, C-07, C-09, C-10, C-11

**What would close it.** A Parratt-type fit of the existing curves, with parameters and uncertainties.

## Topic 3: XPS depth profile and quantification

**What the paper does.** Depth profile and a fitted Co 2p spectrum on the 10 nm sample; a single overlayer formula (Sec. 3.1.3, Fig. 5).

**What standard practice requires.** Fit areas with a stated background and reference line shapes, then a uniform-overlayer model with stated assumptions [C-003]; reference spectra such as ref. [48] (not opened, [C-002]).

**Assessment.** Gap. The profile itself shows clearly where Co2+ is. The quantification does not follow from the plotted fit: areas give 8 to 15 % metal against 30 % stated. Background, constraints and fit table are not given. Depth-profile percentages omit oxygen and carbon.

**Claims affected.** B-02, B-03, C-10, C-11

**What would close it.** Publish the fit table; repeat the thickness estimate from areas; add angle-resolved XPS or TEM.

## Topic 4: Magnetometry: loops and normalization

**What the paper does.** In-plane loops at four temperatures after zero-field cooling; MS at 6 kOe; substrate background subtracted (Fig. 6, Sec. 3.2).

**What standard practice requires.** State the normalization volume, the background subtraction, the field calibration (superconducting-magnet remanence) and the uncertainty of area and thickness.

**Assessment.** Mixed. Loop shapes, HC and MS are reproducible from the vector figures and agree with most quoted values, which is sound. Normalization volume and uncertainties are missing, the 2 nm loop is noisy, the 4 nm MS differs between Table 1 (863) and Fig. 7a (810), and no field calibration backs the +/- 20 Oe offset.

**Claims affected.** C-01, C-04, C-07, D-02, F-01, F-02, F-03

**What would close it.** Give volumes and errors; run a paramagnetic standard with the same field sequence.

## Topic 5: Loop shift and exchange bias protocol

**What the paper does.** Zero-field cooling from 300 K only; shift from the two zero crossings at four temperatures (Secs. 3.2.2, 3.2.3).

**What standard practice requires.** Field cooling in both signs, reversal of the shift sign, training, and a finer temperature series [C-004], [C-005].

**Assessment.** Gap. With zero-field cooling the bias direction is set by an uncontrolled remanent state, and the shifts (tens of oersted) are close to the offset. The first branch of the 4 nm loop indicates positive remanence with a positive shift, the less usual sign.

**Claims affected.** F-01, F-04, F-05, F-07, F-08

**What would close it.** Cool from above 300 K in +H and -H, measure both, and step temperature by 10 to 20 K across 175 to 250 K.

## Topic 6: ZFC and FCW warming curves

**What the paper does.** ZFC from 380 K, FCW in 200 Oe, both measured on warming; switching temperature at the maximum of d(M_ZFC - M_FCW)/dT (Eq. (3)).

**What standard practice requires.** The derivative is used for switching and blocking distributions [C-014]; state rate, smoothing and the initial remanent state (on remanence see [C-006]).

**Assessment.** Sound for locating the steps, which are visible without the derivative. Gap in reporting: field history before zero-field cooling, warming rate and derivative smoothing are not given, and M is in arbitrary units, so step sizes cannot be compared with layer moments.

**Claims affected.** E-01, E-02, E-05

**What would close it.** Plot M in absolute units and state the protocol fully.

## Topic 7: Dead-layer and layer-thickness model

**What the paper does.** MS = M0 (1 - 2 delta/tCo) fitted as MS tCo against tCo at each temperature; layer thicknesses tCo - delta - tox and tCo - delta (Sec. 3.2.1, Table 1).

**What standard practice requires.** The fitted equation must match the geometry (two layers, two Co/Ir interfaces, one oxidized surface, one Si interface), with residuals and errors.

**Assessment.** Gap. The fit contains no oxide term although the caption says it does; normalization is to two layers; the line misses the 2 nm point by about a third; delta has no error bar; no Si/Co dead layer is allowed although Sec. 1 expects intermixing.

**Claims affected.** C-05, C-06, C-07, C-09, C-10, C-11, F-08

**What would close it.** Fit per stack with explicit interface terms, show residuals and uncertainties.

## Topic 8: Agreement between techniques, and availability

**What the paper does.** XRR, XPS, TEM, XRD and magnetometry are combined. Data are available on reasonable request.

**What standard practice requires.** Numbers derived by different techniques should be reconciled, and data needed to check a result should be accessible.

**Assessment.** Mixed. Structure from XRD, SAED and TEM is consistent. XRR thickness, the XPS-based oxide and the magnetic thickness are not reconciled with one another. No data or code are deposited; this review could read values only because the figures are vector graphics.

**Claims affected.** A-04, B-03, C-07

**What would close it.** A single table giving each layer thickness from each technique; deposited loop and M(T) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available, in what form | departs | Topic 8 |
| P-2 | analysis described well enough | departs | B-02, C-05; Topics 3, 7 |
| P-3 | one value per quantity | departs | C-07, D-02, F-01, F-08 |
| P-4 | derived numbers recompute | departs | B-02, C-05, C-07, F-08 |
| P-5 | figures show what text says | departs | A-06, D-02, E-01, F-01 |
| P-6 | separate panels, separate data | complies | Figs. 6 and 9 show distinct traces |
| P-7 | control where effect absent | departs | Topic 1; F-04, G-05 |
| P-8 | ordinary alternatives tested | departs | D-06, E-05, F-04; Topic 1 |
| P-9 | tier-3 evidence | not applicable | no tier-3 claim |
| P-10 | independent measurements per headline | departs | C-10, E-05 |
| P-11 | conclusions within results | departs | C-09, G-05 |
| P-12 | processing described, raw data shown | departs | Topics 3, 6 |
| P-13 | features survive processing choices | departs | B-02, E-04, F-01 |
| P-14 | number of samples stated | departs | one per thickness, implied only; Topic 1 |
| P-15 | effects with uncertainties | departs | C-06, F-01 |
| P-16 | scatter fits the measurement | not enough detail to tell | F-02 |
| P-17 | each quantity has uncertainty | departs | Table 1; Topic 7 |
| P-18 | uncertainties propagated | departs | B-03, C-11 |
| P-19 | instrument offsets measured | departs | F-01, F-03; Topic 4 |
| P-20 | XPS fit constraints and background | not enough detail to tell | B-02; Topic 3 |
| P-21 | overlayer model used correctly | departs | B-03: area ratio not reproduced |
| P-22 | field-cooled sign reversal | departs | F-04, F-05; Topic 5 |
| P-23 | shift sign agrees with cooling state | departs | F-04: positive shift after positive remanence (reported near blocking for CoO/Co, C-005) |
| P-24 | remanent state controlled, reported | departs | F-06; Topics 5, 6 |
| P-25 | dead-layer equation and residuals | departs | C-05, C-09; Topic 7 |

## Effect on verdicts

No verdict changed.
