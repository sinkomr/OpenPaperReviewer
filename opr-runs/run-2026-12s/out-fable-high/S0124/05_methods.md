# Phase 5: Methods deep-dive

## Topic 1: Samples, thickness control and replication

**What the paper does.** Four trilayers, tCo = 2, 4, 6, 10 nm, with 5 nm Ir, sputtered on HF-etched Si(111) at stated rates "calibrated by X–ray reflectometry (XRR) on single-layer films" (Sec. 2, p. 2). Total thickness of each finished stack is taken from Kiessig-fringe positions (Fig. 3b). Separate films on carbon grids serve for TEM. No capping layer. One stack per thickness appears in every figure.

**What standard practice requires.** The thickness that enters a quantitative analysis is the measured one, layer by layer, from a fit of the stratified-layer reflectivity model [C-015]. The number of independent samples behind each result is stated (P-18).

**Assessment.** Gap. The substrate preparation and deposition conditions are described well enough to repeat. But the XRR totals of the 2 and 4 nm stacks are 2.1 and 3.1 nm above nominal, the layers are not resolved, and every later analysis uses nominal tCo. An error of about 1 nm per Co layer is as large as the asymmetry the paper reports (1.1 nm). There is one sample per thickness, so the 4 nm stack's distinctive coercivity and shift rest on a single specimen.

**Claims affected.** A-01, A-06, C-05, C-06, C-07, D-03.

**What would close it.** A layer-resolved XRR fit for each stack; a second growth of the 4 nm stack.

## Topic 2: XPS, the overlayer estimate and the depth profile

**What the paper does.** Co 2p spectrum of the as-received 10 nm stack with a five-component fit (Fig. 5b); an Ar⁺ depth profile in 45 s steps (Fig. 5a); an oxide thickness from a "simple overlayer estimate" with a 70:30 split and a 1.2 nm mean free path, converted to consumed Co by the Pilling–Bedworth ratio (Sec. 3.1.3). Instrument and energy reference are given (Sec. 2).

**What standard practice requires.** The overlayer method assumes a uniform overlayer and uses the ratio of oxidic to metallic peak intensities; it is limited to about three mean free paths [C-002]. Mean free paths carry uncertainties of order 10% and the cited tabulation covers elements, not CoO [C-003]. Ar⁺ bombardment chemically reduces cobalt oxides, so chemical states after sputtering are altered [C-004]. Peak areas, backgrounds and line shapes are reported (P-8).

**Assessment.** Gap. The assignment of Co²⁺ over metal is sound (B-04), and the calculation recomputes to the stated 1.96 nm and 1.11 nm. But the formula, the emission angle and the peak areas are not given; the 30% metallic share matches that line's share of the two summed peak heights in Fig. 5b and not the areas, which give about 10% and would double the oxide (B-01, B-03); no uncertainty is carried (P-4); one stack was measured. The profile's values are exactly 0 or 100 at.% except at three points, so it carries little quantitative information on interface widths, and it plots neither O, C nor Si. Its sputter-rate estimate (2.5 nm per step) makes the first step thicker than the oxide, so the profile does not resolve the oxide, as the paper says.

**Claims affected.** B-01, B-02, B-03, B-05, B-07, C-06, C-07.

**What would close it.** The area table and fit parameters; the overlayer formula with inputs and a propagated uncertainty; Co 2p and O 1s on the 2 and 4 nm stacks; a cross-section image of the oxide.

## Topic 3: Magnetization, normalization and the dead-layer fit

**What the paper does.** VSM loops to ± 6 kOe with "the substrate background … subtracted"; MS "taken at 6 kOe"; MS·tCo against tCo fitted with Eq. (2) at four temperatures to give M0 and δ; the inactive Co then divided between oxide and Co/Ir interfaces (Sec. 3.2.1, Fig. 7, Table 1).

**What standard practice requires.** The volume used for normalization and the uncertainty of MS are stated; fitted parameters carry uncertainties; the plot is checked for non-linearity at the thin end, which is known to occur [C-010]; the fitted model is the one printed.

**Assessment.** Gap. The approach is the conventional one and the slope reproduces the bulk Co magnetization (C-03). Four things are missing or inconsistent. (i) Sample area, the thickness used and the subtraction procedure are not given (P-8). (ii) Eq. (2) as printed has no oxide term, the caption says tox = 1.1 nm was used, and a refit shows that the published δ follows from Eq. (2) without it; the text then counts the inactive Co as 2δ + tox = 2.6 nm where the fit implies 4δ = 3.1 nm (C-05). (iii) The four points do not lie on one line: the stacks lack 2.6, 3.5, 4.0 and 2.7 nm, and only the first and last are quoted. (iv) δ is given to four digits with no error where the fit error is 0.17 nm (C-04); MS of the 4 nm stack is 863 in Table 1 and 811 in Fig. 7a. The division of the total between the layers is not a result of the fit at all (C-06).

**Claims affected.** C-03, C-04, C-05, C-06, C-07, F-02.

**What would close it.** One stated model, fitted with weights and reported with parameter uncertainties and residuals; measured thicknesses on the abscissa.

## Topic 4: ZFC/FCW protocol and the derivative

**What the paper does.** Cooling from 380 to 3 K in zero applied field (ZFC) or in 200 Oe (FCW), then measurement on warming in 200 Oe; Tsw from the maximum of d(MZFC − MFCW)/dT (Eq. 3, Fig. 9).

**What standard practice requires.** The derivative of the ZFC − FC difference is established for blocking-temperature distributions of non-interacting particles [C-008], [C-009]. For a ferromagnetic film the ZFC curve depends on the magnetic state before cooling and on the field actually present during "zero-field" cooling, so both are stated; axes carry units.

**Assessment.** Gap in reporting; the central reading is sound. The evidence against superparamagnetic blocking is good and comes from several observations (D-07), and the step temperatures are robust (D-05). Not reported: the state of each film before cooling (saturated, remanent or demagnetized), the magnet's remanent field during cooling (the paper invokes one of up to 20 Oe for the loops, comparable to HC at 380 K), the sweep rate, the smoothing of the derivative, and any magnetization scale or zero in Fig. 9. Without these one cannot tell reversal of a saturated layer from wall motion in a demagnetized film, and the comparison with loop coercivities (D-08) has two cases that do not fit.

**Claims affected.** D-06, D-07, D-08, D-09, D-10.

**What would close it.** Fig. 9 in emu with a zero line; the pre-cooling field history; ZFC curves at two or three measuring fields.

## Topic 5: Hysteresis loops, coercivity and loop shift

**What the paper does.** Loops at 175, 250, 300 and 380 K "after zero-field cooling from 300 K"; HC and ∆HEB from the two zero crossings (pp. 7, 9); residual shifts up to 20 Oe attributed to the magnet's remanent field.

**What standard practice requires.** A loop shift is shown to be exchange bias by its dependence on the cooling field or on the direction of the initial magnetization, which an instrument offset does not follow [C-005]; zero-field-cooled shifts are checked against remanent-field and minor-loop artefacts, and training and the blocking temperature are examined [C-006]. The field zero is calibrated (P-5) and the shift carries an uncertainty (P-3).

**Assessment.** Gap. The coercivities are large effects and are consistent across figure, table and loops (D-01). The loop shift is not established as exchange bias: no field-cooled or reversed-remanence loop, no training check, no field calibration, no uncertainty, one loop per sample, four temperatures of which only one shows the effect, and none below 175 K although the cryostat reaches 3 K. The paper states the need for field-cooled loops itself (p. 10). A shift of equal size and opposite sign in the 2 nm stack is left unexplained.

**Claims affected.** D-04, E-01, E-02, E-03, E-04, E-05.

**What would close it.** Loops after cooling in +H and −H from above 300 K, repeated loops for training, a paramagnetic reference for the field offset, and temperatures down to 10 K.

## Topic 6: Structural characterization and what it is used for

**What the paper does.** GIXRD with a Scherrer estimate on a composite feature (Figs. 1, 2); plan-view HRTEM and SAED on films grown on carbon (Fig. 4); the exchange-length argument (p. 3).

**What standard practice requires.** The apparent size from line breadth is distinguished from true size and tied to a defined reflection [C-014]; grain statistics state the count; captions and text agree.

**Assessment.** Sound in its stated limits, with two reporting gaps. The paper is explicit that D is an effective lower bound from an Ir-dominated composite peak, that TEM films on carbon do not show the Si/Co interface, and that neither technique can see a thin oxide. Gaps: the GIXRD incidence angle is missing from the caption of Fig. 1; the Fig. 4 caption and the text assign the two grain-size histograms oppositely (A-07); grain counts (about 23–31) are not stated. The structural data are then used only qualitatively, so the gaps do not reach the headline.

**Claims affected.** A-04, A-07, D-03, F-05.

**What would close it.** A corrected caption; cross-section TEM of a stack on Si, which would also serve Topics 1, 2 and 7.

## Topic 7: Controls and layer-resolved evidence

**What the paper does.** All four stacks are uncapped trilayers on Si. The properties of the individual Co layers are inferred from whole-stack magnetometry and one XPS measurement. The conclusion recommends capped references to others.

**What standard practice requires.** A comparison in which the claimed cause is absent (P-6), and a measurement that distinguishes each ordinary alternative (P-7). For a claim about one layer of two, a probe or a reference sample that isolates that layer (P-11).

**Assessment.** Gap, and the most consequential one. There is no capped trilayer, no single Co layer on Si or on Ir, no minor loop and no layer-sensitive probe. The paper's own list of differences between the layers (substrate interface, growth surface, oxide; p. 1) is therefore not narrowed to the oxide by any measurement. The Si/Co interface is taken as sharp against the paper's own expectation and against outside evidence of mixing in Co/Si [C-007].

**Claims affected.** B-06, C-06, D-09, E-03, F-01, F-03, F-05.

**What would close it.** The same series with a thin non-magnetic cap; single-layer references; polarized neutron reflectometry or surface-sensitive Kerr magnetometry on one stack.

## Topic 8: Internal consistency and availability

**What the paper does.** Reports values in abstract, text, figures and Table 1; data "available from the corresponding author upon reasonable request".

**What standard practice requires.** One value per quantity and one sample list throughout (P-14); numbers that recompute (P-15); data in a repository (P-1).

**Assessment.** Gap. Most values agree between text, figures and table (HC, Tsw, ∆HEB, D, XRR totals, the XPS arithmetic). The exceptions cluster where the argument is carried: a "3 nm stack" in Sec. 3.2.3 and Fig. 12 with ratios that do not match Table 1 (E-04); metallic Co under the oxide of the 4 nm stack given as "1–2 nm", "2.2 nm" and "2 nm"; MS of the 4 nm stack (863 against 811); Eq. (2) against the Fig. 7 caption; the Fig. 4 caption against the text; a lower size bound of 5.0 and 4.9 nm; panel references "(ii)" where the figures have letters; the ZFC legend "H = 0 Oe" on a curve measured in 200 Oe. No data or code are deposited.

**Claims affected.** A-07, C-01, C-05, E-03, E-04.

**What would close it.** A consistency pass over the text against Table 1, and deposition of the loops, M(T) curves and XPS spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 3, 4 |
| P-3 | Uncertainty on each quantity | departs | A-04, B-03, C-03, C-04, E-01; Topics 3, 5 |
| P-4 | Uncertainty carried through | departs | B-03, C-06, C-07; Topic 2 |
| P-5 | Calibration described | departs | A-01, E-02; Topics 1, 5 |
| P-6 | Comparison where effect is absent | departs | B-05, C-06, D-09, E-03, F-01; Topic 7 |
| P-7 | Alternatives tested by measurement | departs | B-06, C-06, D-03, D-09, E-03, F-01; Topic 7 |
| P-8 | Processing steps described | departs | B-01, D-05; Topics 2, 3, 4 |
| P-9 | Unprocessed data shown | departs | B-01, D-06; Topics 2, 4 |
| P-10 | Robust to processing choices | not enough detail to tell | B-01, D-05, D-08 |
| P-11 | Independent lines of evidence | departs | C-06, D-09, E-03, F-01; Topic 7 |
| P-12 | Conclusions match results | departs | B-06, F-01, F-02, F-05; Topic 8 |
| P-13 | Values beyond established limits | complies | C-03 (M0 at the bulk value); no value is anomalous |
| P-14 | Same samples and values everywhere | departs | A-07, C-01, C-05, E-03, E-04; Topic 8 |
| P-15 | Numbers recompute | departs | C-05, D-08, E-04, F-02; recompute correctly: A-03, A-05, A-09, B-03, C-02, C-03, C-09 |
| P-16 | Figures show what text says | departs | A-07, D-06; Topics 4, 6 |
| P-17 | Separate measurements, separate data | complies | Figs. 6 and 9 panels and Fig. 4 images differ in noise and detail; no duplication seen |
| P-18 | Independent samples stated | departs | A-07, B-05, D-01; Topic 1 |
| P-19 | Effect sizes with uncertainties | departs | C-04, E-01, E-02, E-03 |
| P-20 | Analysis choices disclosed | departs | B-05, D-04, E-05; Topic 5 |
| P-21 | Scatter fits the measurement | not enough detail to tell | Fig. 5a values of exactly 0 and 100 at.% and the smooth derivatives of Fig. 9 are unexplained; C-04; Topics 2, 4 |
| P-22 | Overlayer ratio, model and range | departs | B-01, B-03; Topic 2 |
| P-23 | Mean free path and its uncertainty | departs | B-03; Topic 2 |
| P-24 | Ion-beam reduction considered | departs | B-02; Topic 2 |
| P-25 | Dead-layer plot linear, fit error given | departs | C-03, C-05; Topic 3 |
| P-26 | Derivative method justified, initial state defined | departs | D-05, D-07; Topic 4 |
| P-27 | Exchange bias separated from artefacts | departs | E-02, E-03; Topic 5 |
| P-28 | Training and blocking temperature checked | departs | E-03, E-05; Topic 5 |
| P-29 | Layer-resolved XRR fit | departs | A-05, A-06, B-07; Topic 1 |
| P-30 | Apparent against true size | complies | A-04; Topic 6 |

## Effect on verdicts

No verdict changed.
