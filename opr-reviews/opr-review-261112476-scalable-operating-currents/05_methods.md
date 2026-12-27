# Phase 5: Methods deep-dive

## Topic 1: Critical-current criterion and the noise floor

**What the paper does.** Ic at |V| = 2 µV; for gradual branches, the "approximately linear portion" of the log–log I–V is extrapolated to 2 µV; abrupt transitions use the switching current (Sec. 2; Fig. 6 caption). The plotted log–log data in Fig. 6(a,d,g) and Fig. 7(a) begin at roughly 3–5 µV, so 2 µV lies below the resolved data. The noise floor of the nanovoltmeter chain with 0.2 ms pulses is not stated.

**What standard practice requires.** A criterion within the measured signal range, or a statement of the noise floor and a test that the extracted quantity is insensitive to the criterion (P-11, P-27). Efficiency definitions in SDE work depend on how Ic is defined [C-007].

**Assessment.** Gap, limited. The procedure is disclosed and applied to both polarities, which is good practice. Because Ic^low enters the denominator-dominated efficiency, η depends on the criterion; reading Fig. 6(a), a 5 µV criterion lowers η for W–N(18)/FePt to ≈70–75%, with smaller changes for the thicker bilayers. The near order-of-magnitude ratio Ic^high/Ic^low is robust.

**Claims affected.** E-01, E-06, G-03.

**What would close it.** State the noise floor; give η for two or three criteria (e.g. 2, 5, 10 µV, or an electric-field criterion in µV/cm).

## Topic 2: Remanent-state preparation and the field at the sample

**What the paper does.** 0.5 T in-plane, rotated electromagnet, removed before measuring at "zero applied magnetic field" (Sec. 2). The residual field of the electromagnet, the in-plane alignment of the sample, and whether the field was ramped to zero or switched off are not stated. Single-layer controls were measured with perpendicular field only and not through the in-plane preparation.

**What standard practice requires.** The field at the sample near zero is measured or the magnet's remanence is corrected (P-26; T-SAMPLE-ENVIRONMENT 1).

**Assessment.** Gap, minor. A residual field would follow the preparation direction and so could mimic the angular dependence in principle, but Fig. 4 shows that bare W–N does not rectify at 4.6 mT perpendicular field, which bounds this alternative. The magnetic origin (E-04) stands.

**Claims affected.** E-02, E-04, G-03 (confidence notes only).

**What would close it.** A Hall-probe reading at the sample position after the preparation sequence, or a single-layer bridge taken through the same sequence.

## Topic 3: Device count and reproducibility

**What the paper does.** One bridge per sample is shown; "at least two microbridges" are said to agree (Sec. 2). Each thickness is one deposition; there is one bilayer per thickness.

**What standard practice requires.** The number of devices per sample and their spread (P-12, P-30; T-REPRODUCIBILITY-ACROSS-SAMPLES 1–2).

**Assessment.** Gap. Thickness is confounded with deposition run; with one film per thickness, the 5× scaling of the operating current could include run-to-run variation. The physical trend is plausible and monotonic, but its size is not bounded by replication.

**Claims affected.** G-06, E-07, G-05, F-04.

**What would close it.** Ic and η for every bridge measured, and ideally a second film at one thickness.

## Topic 4: Coverage of the key tests across samples

**What the paper does.** Angular dependence (0–110/120°) for all three bilayers (Fig. 6); magnetization reversal (θ = 270°) and θ = 180° for W–N(28)/FePt only (Fig. 5); temperature dependence for W–N(28)/FePt only (Fig. 7); single-layer symmetry plotted for W–N(28) only (Fig. 4); M(H) for W–N(18)/FePt only (Fig. 2).

**What standard practice requires.** Each conclusion that names all samples rests on data for all samples (P-6, P-13, P-28).

**Assessment.** Gap. The conclusions generalise reversal and temperature behaviour to all three bilayers; the data shown cover one. This is the main reason for the Partially Supported verdict on E-09 and the Cannot Evaluate verdicts on F-03, B-03 and D-02's unshown part.

**Claims affected.** E-09, F-03, B-03, D-02, D-03.

**What would close it.** Add the θ = 270° and temperature-dependent curves for the 18- and 24-nm bilayers, the single-layer curves for 18 and 24 nm, and the other M(H) loops.

## Topic 5: Depairing-current scale and normalisation

**What the paper does.** Computes Idep for the single layers from ρN, D and BCS Δ0 with the Clem–Kogan dirty-limit expression and the (1 − t²)^3/2 approximation (Sec. 3.1, Table 1); compares single-layer Ic^sf (35–37%) and bilayer Ic^high with it.

**What standard practice requires.** The estimate applied within its regime (W ≪ Pearl length, dirty limit) and to the layer whose current is being compared [C-005] (P-29).

**Assessment.** Sound for the single layers: all numbers recompute exactly, and the regime conditions hold approximately. Gap for the bilayers: no bilayer-specific scale is computed despite a 0.5–0.7 K lower Tc, so the claim that thickness scaling "reflects" cross section and Tc suppression (F-04) is not tested quantitatively; the reviewer's estimate suggests these factors explain about a factor two of the fivefold increase.

**Claims affected.** F-04, E-08.

**What would close it.** Bilayer Hc2(T) and a bilayer depairing estimate; Ic^high/Idep across thickness.

## Topic 6: Film structure and interface

**What the paper does.** Growth recipe from [20]; STEM cross-section of one bilayer; no diffraction or composition measurement (Sec. 2; Fig. 1(b)).

**What standard practice requires.** Structural and compositional data on the films used, or a witness film (P-20, P-21; T-THIN-FILM-GROWTH 4, 6).

**Assessment.** Gap for the "amorphous" label (A-02, G-08), which the full text of the cited source could not confirm here; [21] (C-002) shows that this recipe family produces nanocrystalline or mixed phases depending on N2 fraction. Sound for thickness calibration (STEM agrees with nominal within 1 nm).

**Claims affected.** A-02, G-08, C-06.

**What would close it.** XRD or electron diffraction on a 28-nm W–N film grown in the same run.

## Topic 7: Thermometry, pulses and heating

**What the paper does.** Cryocooler measurements at 3–3.85 K; 0.2 ms current pulses; repetition rate not stated; thermometer and its location not stated (Sec. 2). The paper allows that the jump at Ic* may be partly thermal (Sec. 3.4).

**What standard practice requires.** Excitation and heating effects shown not to change the switching currents (P-18, P-25).

**Assessment.** Gap, minor. Pulsed measurement is a sound choice for limiting heating; without the duty cycle and a pulse-length test, the switching currents (Ic^high, Ic*) may be lowered by heating, which would affect η* more than η.

**Claims affected.** F-02, F-05.

**What would close it.** State the duty cycle; repeat one I–V with a different pulse width.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 3; data "upon reasonable request" |
| P-2 | Analysis repeatable | complies | Topic 1; E-06 |
| P-3 | Uncertainties on Ic, η, Tc | departs | E-07, F-02; error bars only in Fig. 6 |
| P-4 | Null control shown | complies | D-02, E-03, E-04 |
| P-5 | Ordinary alternatives tested | complies | E-04; Topic 2 |
| P-6 | Conclusions match body | departs | E-09, F-03; Topic 4 |
| P-7 | Independent lines for mechanism | departs | G-01 (stated as "consistent with") |
| P-8 | Values consistent across paper | complies | E-07, C-05 |
| P-9 | Derived numbers recompute | complies | C-03, C-04, D-01, E-06, F-01 |
| P-10 | Figures show the text | complies | E-01–E-03 |
| P-11 | Robust to processing choices | not enough detail to tell | Topic 1; E-06 |
| P-12 | Number of devices stated | departs | G-06; Topic 3 |
| P-13 | Representative choices disclosed | departs | D-02, B-03, F-03 |
| P-14 | Scatter fits uncertainties | complies | E-05 |
| P-15 | Tc criterion, zero resistance | complies | C-01, C-05 |
| P-16 | Field response with criteria | complies | C-03 |
| P-17 | Contacts, geometry, resistivity | complies | C-02 |
| P-18 | Excitation and heating | not enough detail to tell | Topic 7 |
| P-19 | Growth conditions, thickness | complies | A-01, A-03 |
| P-20 | Structure measured on films | departs | A-02, G-08; Topic 6 |
| P-21 | Interface characterised | not enough detail to tell | A-03, C-06 |
| P-22 | EM preparation and area | not enough detail to tell | A-03, A-04 |
| P-23 | MFM topography and tip | not enough detail to tell | B-02 |
| P-24 | M(H) normalisation | not enough detail to tell | B-01 |
| P-25 | Sample temperature known | not enough detail to tell | Topic 7 |
| P-26 | Field at sample after preparation | departs | Topic 2 |
| P-27 | Noise floor vs criterion | departs | Topic 1 |
| P-28 | SDE reporting: reversal per device | departs | E-09; Topic 4 |
| P-29 | Depairing estimate validity | complies | C-04; Topic 5 (bilayer gap noted under F-04) |
| P-30 | Independent preparations per thickness | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
