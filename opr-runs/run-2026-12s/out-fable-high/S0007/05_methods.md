# Phase 5: Methods deep-dive

## Topic 1: From measured resistance to the fitted conductance

**What the paper does.** Four-terminal resistance of mechanically scribed Hall crosses is measured in delta mode (p. 7; Fig. 1a,c). The magnetoconductance is ΔG = G(B) − G(0) (Eq. 8), formed from the bar's resistance, and is fitted directly with the HLN, AL and MT expressions (Eqs. 9–17). Neither the channel width, nor the voltage-probe spacing, nor the measurement current is stated anywhere. The residual of Fig. S6 is exactly even in field and the plotted ΔG(B) curves look even, so the data were symmetrized, which the methods do not state (they describe antisymmetrization of the Hall signal only).

**What standard practice requires.** The HLN, AL and MT formulas give the conductance per square of a two-dimensional sheet; the paper's sources fit sheet quantities ([C-002] works with R_S throughout). Every dimensionless coefficient (α′, C) is meaningful only after the geometric factor is applied. Processing steps are stated (checklist items P-5, P-9, P-25).

**Assessment.** Gap. Without the number of squares, α′ = 0.85, 0.15, 0.58 and 3.76 are the true prefactors multiplied by an unknown factor of order one to ten, so "below unity" and "exceeds unity" (the paper's criterion for the WAL regime and for its breakdown) are not defined. The fitted lengths and Tc do not depend on the factor; the amplitudes do. What is sound: four-terminal delta-mode measurement is appropriate, and fitting over a fixed, stated field window (±0.8 T) for all models is good practice.

**Claims affected.** C-02, C-04, D-05, D-06, D-07, B-03.

**What would close it.** The Hall-bar dimensions for each sample, fits redone on sheet conductance, and a statement of the symmetrization.

## Topic 2: The fluctuation fit to R(T)

**What the paper does.** R(T) above the transition is fitted with G_normal + ΔG_AL + ΔG_MT + ΔG_DOS (Eqs. 1–6), with G_normal from a separate linear fit (Fig. S3a: 110–300 K for B08D) and with Tc, three amplitudes, τ and τφ free. Windows: 78–88 K for B18 (curve drawn to 100 K), 72–80 K for B08D.

**What standard practice requires.** A model whose parameters are identifiable from the data (P-26); amplitudes fixed by theory where the theory fixes them; uncertainties and sensitivity to the window (P-3, P-11).

**Assessment.** Gap, with one sound element. Sound: fixing the normal state from a separate high-temperature fit, and showing that fit (Fig. S3a). Gap: τ and τφ enter Eqs. (4) and (5) only through one additive constant, so they cannot be determined separately (B-02); the three amplitudes are free and unreported, so the universal AL prefactor is not tested; about ten points over 8–10 K are fitted with five effective parameters; no uncertainty is given for Tc, which then sets ε = ln(T/Tc) in every MC fit and the T/Tc labels. At 68 K, ε = 0.022, so an error of 1 K in Tc changes ε by 70%.

**Claims affected.** B-01, B-02, B-03, B-04, B-12; through Tc, C-04 to C-07 and the regime map.

**What would close it.** A fit with the AL prefactor fixed on sheet conductance and Tc the only free parameter; the covariance of whatever else is fitted; the result for several windows.

## Topic 3: Model selection among HLN, the fluctuation model and a quadratic

**What the paper does.** Each temperature is assigned one model: AL + MT at 68–78 K, HLN at 82–90 K (B08D), with 80 K shown under both; a −B² curve is compared at 80–90 K (Fig. 2e–g). The combined expression of Eq. (8) is written but not fitted. For B18 the division is SF at 80–100 K, HLN at 110 K (Fig. S2).

**What standard practice requires.** When two candidate terms have the same field dependence, they are fitted together and separated by the temperature dependence and absolute size of their coefficients, or by a second observable [C-001], [C-002]; competing models are compared with a fit statistic that accounts for the number of parameters (P-21, P-24).

**Assessment.** Gap. For B ≪ B_SF the MT term of Eq. (14) reduces to the HLN form of Eq. (9) with a prefactor of magnitude G1 (derivation, and the sign of Eq. (9) as printed, in `03_scrutiny/group_D.md`); B_SF is above 9 T in the window, and the fits stop at 0.8 T. The two "models" between which the paper chooses at 80–90 K are therefore one function, and the visible failure of the "SF" curve at 80 K (Fig. 2e) must come from the constraints placed on that fit, which are not listed. The comparison with −B² is fair as far as it goes and does exclude a purely classical term. Sound: a residual plot is given for one HLN fit (Fig. S6), although it is described as random when it is structured.

**Claims affected.** D-03, D-04, D-05, D-07, D-11, F-02.

**What would close it.** Eq. (8) fitted at all temperatures with the geometry fixed, and the HLN coefficient reported with its uncertainty as a function of temperature.

## Topic 4: Applicability of two-dimensional formulas

**What the paper does.** Justifies 2D theory by lφ(68 K) = 277 nm ≫ thickness, by BKT behaviour and by τφ ≫ τ (p. 4), then applies 2D HLN and 2D AL/MT at all temperatures and to films of 35–100 nm.

**What standard practice requires.** The dephasing length compared with the thickness at each temperature fitted (P-25) [C-002]; an independent test of dimensionality, for example field-angle dependence (P-13).

**Assessment.** Gap. The fitted lφ at 78–90 K is 22–35 nm, at or below the 35 nm thickness, so the condition fails in the HLN window by the paper's own numbers. The justification is also circular in part (the length comes from the 2D fit). Fields were applied only perpendicular to the film.

**Claims affected.** C-02, B-11, D-04.

**What would close it.** Magnetoconductance in parallel and tilted field; lφ(T) against thickness for every fit.

## Topic 5: BKT analysis

**What the paper does.** Fits the foot of R(T) with the Halperin–Nelson form (Eq. 7) for three films; for one film, B18, fits V ∝ I^α to the top 0.3 decade of current on log–log I–V curves and takes α = 3 as T_BKT (Fig. 1e,f).

**What standard practice requires.** α from a power law that holds over at least a decade at low voltage, with heating excluded; agreement with an independent measurement of the superfluid stiffness; a sheet resistance, so that the T_BKT–Tc0 separation can be compared with expectation; and a test against inhomogeneous broadening (P-27, P-28) [C-003], [C-004].

**Assessment.** Gap. The I–V curves are curved over the whole range and the exponent is a local slope at the highest currents, where the current itself has raised V/I several-fold (to about a sixth of the normal-state resistance); current mode (dc or pulsed) is not stated. No stiffness measurement exists. T_BKT/Tc is 0.60, 0.88 and 0.95 in three films of the same material; by the estimate used in [C-003] the first two would need 3–10 kΩ per independent 2D sheet, which the bars could supply only if every CuO2 bilayer conducted independently, so the comparison cannot be made without the geometry and the layer coupling. The HN temperature for B08D lies 15 K below its fit window. Sound: two different analyses were attempted on B18 and their results are shown, and the abstract words the conclusion as "signatures consistent with".

**Claims affected.** B-05 to B-11, B-13, B-14.

**What would close it.** Low-current pulsed I–V over two decades; a two-coil or kinetic-inductance measurement; sheet resistances.

## Topic 6: Controls and alternatives

**What the paper does.** One non-superconducting film (B59g), measured in field at 2 K only, serves as the control for a feature seen at 82–110 K in the other films (Fig. S5). Fermi-surface reconstruction is argued against from the absence of CDW features in R(T), with the caveat that it "cannot be completely ruled out" (p. 4).

**What standard practice requires.** A control measured where the effect occurs and matched in everything but the property tested (P-6); each ordinary alternative tested by a measurement (P-8).

**Assessment.** Gap. The control differs in thickness (120 nm against 35–100 nm), anneal, and resistance (kΩ and insulating against a few hundred ohms and metallic), and is not shown at the relevant temperatures. The ordinary alternatives to each headline interpretation (Maki–Thompson tail for the WAL window; inhomogeneous broadening for BKT; vortex-state Hall anomaly for the sign reversal) are not tested, and the first and third are in the paper's own references. Sound: a non-superconducting film was grown and measured at all, and the Fermi-surface alternative is stated with its limitation.

**Claims affected.** D-09, D-10, D-04, B-09, E-05.

**What would close it.** The control's ΔG(B) at 80–110 K; ideally the same superconducting film after de-oxygenation.

## Topic 7: Internal consistency of samples and values

**What the paper does.** Reports sample parameters in the text, captions, SI text and Tables S2–S3.

**What standard practice requires.** One value per quantity throughout (P-16, P-17, P-18).

**Assessment.** Gap. Disagreements found, each larger than any reading uncertainty:

| Quantity | Values given | Where |
|---|---|---|
| T_BKT of B18 (HN fit) | 66.85 K; 66.15 K; 67 K; arrow at ≈ 71.7 K | p. 4; SI p. 12; Table S3; Fig. 1d |
| Tc of B18 | 76.19 K; 79 K | p. 3; Table S3 |
| T_BKT of B08D | 39.9 K; 33 K | p. 6; Table S3 |
| Tc of B08D | 66.5 K; 74 K | p. 6; Table S3 |
| Thickness of B18 | 35 nm; 40 nm; "≈ 30 nm" | Fig. 1 caption; Table S3; Table S1 |
| Thickness range | 35–100 nm; 35–120 nm | p. 7; Table S3 |
| Growth recipe | 100 W, 850 °C 1 h, 10⁻⁸ mbar; per-sample values differ | p. 7; Table S2 |
| τ, τφ "from the R(T) analysis" | 2.83 × 10⁻¹⁵ s, 2.06 × 10⁻⁹ s; 1.8 × 10⁻¹⁵ s, 2.4 × 10⁻¹⁰ s | p. 3; p. 4 |
| I–V temperature ranges | 65.5–69 and 71–80 K; 65.0–68.5 and 72–79 K | Fig. 1 caption; colour bars |
| Hall sign-change temperature | 78 K; ≈ 57–62 K | Fig. 3b; Fig. 3a colour scale |
| ΔG of B18 at 105 K | −48 mS, against G(0) ≈ 4.5 mS | Fig. S2f; Fig. 1d |
| R(B = 0) of B06C at 82, 80 K | 5.57, 4.62 Ω; 2.2, 0.6 Ω | Fig. S4d,e; Fig. S4a |
| Linear-fit range | 110–300 K; "110-130 K" | Fig. S3 caption; SI p. 13 |
| D range for Hc2 = 50–150 T | 10⁻⁴–10⁻⁶ m²/s stated; 1.0 × 10⁻⁴–3.4 × 10⁻⁵ m²/s by Eq. 13 | p. 6 |
| Control samples | "samples"; one | Abstract; Table S3 |

The arXiv listing's abstract is also cut off in mid-sentence. No panel was found to duplicate another (P-19): the 82 K curve of Fig. S6a is stated to be that of Fig. 2f.

**Claims affected.** A-02, A-03, B-01, B-05, B-07, B-12, B-13, C-03, D-11, E-01, F-03.

**What would close it.** One table of per-sample values with uncertainties, used everywhere, and corrected figure labels.

## Topic 8: Uncertainty, replication and availability

**What the paper does.** No fitted or read quantity carries an uncertainty. Three superconducting films and one control are shown; two films receive the full analysis. No data or code statement is made.

**What standard practice requires.** Uncertainties on reported quantities and propagation into derived ones (P-3, P-4); the number of independent samples and how they were chosen (P-20); data behind the main figures available (P-1, P-2).

**Assessment.** Gap. Values are quoted to four or five significant figures (76.19 K, 66.06 K, 277.81 nm) with no error estimate, and conclusions are drawn from differences (0.8 K) and thresholds (α′ against 1, α against 3) that the missing uncertainties would decide. Regime boundaries are drawn at fitted temperatures without bands. Sound: more than one film is shown, a second sample's full MC set is given in the SI, and growth parameters are tabulated per sample.

**Claims affected.** B-01, B-05, B-08, B-10, B-13, C-05, C-06, D-05, F-03.

**What would close it.** Parameter uncertainties from the fits; the raw R(T), R(B), R_xy(B) and I–V files deposited.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis reproducible from description | departs | Topics 2, 3; B-03, C-04 |
| P-3 | Uncertainty on each quantity | departs | Topic 8; B-01, B-05, B-10 |
| P-4 | Uncertainty propagated | departs | Topic 8; C-05 |
| P-5 | Calibration, geometry, current | departs | Topic 1; A-04, D-05 |
| P-6 | Control where effect should vanish | departs | Topic 6; D-09, D-10 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 (fit windows and regime assignment not pre-specified or justified) |
| P-8 | Alternatives tested by measurement | departs | Topic 6; B-06, C-07, D-04, E-02 |
| P-9 | Processing steps described | departs | Topic 1; C-01, D-01 |
| P-10 | Unprocessed data shown | not enough detail to tell | Topic 1; Fig. 2a and Fig. S4 show R(B), other raw data are not shown |
| P-11 | Robust to fit-window choice | not enough detail to tell | Topics 2, 5; B-01, B-13 |
| P-12 | Evidence matches a tier-3 claim | departs | D-04, D-11 |
| P-13 | Independent lines of evidence | departs | Topics 4, 5; B-09, B-11, C-07 |
| P-14 | Conclusions match results | departs | D-03, E-05, E-06, F-02, F-04 |
| P-15 | Values beyond established scales | departs | D-11 (ΔG beyond G); B-12, C-06 (τφ scale, noted for an expert) |
| P-16 | Same samples and values everywhere | departs | Topic 7 |
| P-17 | Numbers recomputable | departs | C-03; Topic 7 |
| P-18 | Figures show what text says | departs | Topic 7; B-05, B-07, E-01, D-11 |
| P-19 | Separate panels, separate data | complies | Topic 7 |
| P-20 | Number and choice of samples | departs | Topic 8; D-09, E-01, F-03 |
| P-21 | Model comparison with uncertainties | departs | Topic 3; D-02 |
| P-22 | Analysis choices disclosed | departs | Topic 3; D-06, D-07 |
| P-23 | Scatter fits the measurement | complies | D-01 (scatter is plausible; the symmetry of the residual shows undisclosed symmetrization) |
| P-24 | WAL shown by more than shape | departs | Topic 3; D-04, D-05, D-08 |
| P-25 | Sheet conductance, 2D validity | departs | Topics 1, 4; C-02 |
| P-26 | R(T) fit parameters identifiable | departs | Topic 2; B-02 |
| P-27 | α from the right I–V regime | departs | Topic 5; B-08 |
| P-28 | BKT against inhomogeneity | departs | Topic 5; B-06, B-09, B-14 |
| P-29 | Hall anomaly against vortex-state effect | departs | E-02, E-05 |

## Effect on verdicts

No verdict changed. The methods topics were written after the claim blocks and found nothing that the blocks had not already taken into account; Topic 7 collects in one place the inconsistencies the blocks cite singly.
