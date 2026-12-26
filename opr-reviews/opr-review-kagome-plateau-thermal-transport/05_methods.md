# Phase 5: Methods deep-dive

## Topic 1: Steady-state κxx and κxy measurement

**What the paper does.** One-heater, three-thermometer steady-state method in an 18 T magnet with a ³He insert at NHMFL, heat in the kagome plane, H ∥ c (p. 2-3; Appendix). Lead losses estimated at 14 nW/K, about 0.2% of the sample conductance at 1 K (A-07). κxy from the transverse ΔT antisymmetrized in ±H (p. 5). Decreasing-field sweeps for κxx(H).

**What standard practice requires.** Heat-flow accounting with losses compared with the sample conductance at each temperature (P-23); antisymmetrization and a stated residual uncertainty for κxy (P-24); sample dimensions for absolute κ. Benchmark practice in the same material: [36] uses a comparable four-wire steady-state configuration with in-situ calibrated thermometers (C-001).

**Assessment.** Sound for the purposes the claims need. The lead-loss estimate is quantitative and small; antisymmetrization is standard and the ±0.03 K0 uncertainty is consistent with the tan θH bound (A-09, C-10). Gaps of disclosure, not of practice: sample dimensions, heater power and ΔT at each point, and how the κxy uncertainty was estimated are not given. None of the headline claims depends on absolute κ, since they use ratios on the same crystal and contacts (p. 4).

**Claims affected.** A-07, C-10; none lowered.

**What would close it.** A table of sample geometry, heater power and ΔT per temperature; the method used for the κxy uncertainty.

## Topic 2: In-field thermometer calibration and the uncertainty of field-induced ratios

**What the paper does.** Cernox thermometers calibrated at each field by measuring their magnetoresistance at fixed temperatures (bath held at constant pump power below 1.5 K; capacitance thermometer above 1.5 K), with a tenth-degree polynomial fit per field; residuals typically <0.3% per point and a largest mean absolute residual of ~0.18% (A-03). ΔT/T is 2-4% (A-04). The paper states that calibration-error differences between the two thermometers affect ΔT more strongly than either reading and that this contribution "was not independently quantified"; it offers the agreement of T-sweep and H-sweep ratios as a check (A-08). No error bars are shown on κxx.

**What standard practice requires.** Magnetoresistance of each thermometer known and corrected, or temperatures read from a field-insensitive reference (P-29); calibration reference stated (P-26); calibration uncertainty carried into the derived quantity (P-21, P-17).

**Assessment.** Gap. The effects on which the headline rests are 2-4% in κ(18 T)/κ(14 T) (C-05 to C-07). With ΔT/T ≈ 3% and residuals of up to 0.3% of T per thermometer, an uncorrelated residual of that size in the two thermometers would move ΔT by up to ~10% at a single point; the smooth fitted curves will err less than single points, but the paper gives no estimate of how much less, and the 14 T and 18 T calibrations are independent fits. The T-sweep/H-sweep agreement tests consistency between protocols that share the same per-field calibrations, not the calibrations themselves. The reference temperature below 1.5 K during calibration (bath held at constant pump power) is not described: any drift of the bath during a field sweep enters ΔR(T,H) directly. Two features argue that the plateau-side behaviour is not a calibration artefact: the field dependence is smooth over many field points (Fig. 2), and the sign and temperature ordering agree with [36] measured with RuO2 thermometers in another laboratory over 14-16 T (D-04, C-001). This is why C-05 to C-07 are Supported at Medium confidence rather than lower.

**Claims affected.** A-05 (Partially Supported); C-05, C-06, C-07, E-04 (confidence Medium); F-01.

**What would close it.** An uncertainty budget for κ(18 T)/κ(14 T) that includes the calibration term; or a calibration check in which the two thermometers are compared at zero heater power at 14 and 18 T across 0.4-2 K (ΔT should vanish), which measures the differential calibration error directly; and a statement of the reference temperature used below 1.5 K.

## Topic 3: Samples and reproducibility

**What the paper does.** One crystal, two experimental runs (p. 2). The magnetization (Fig. 1a) is from crystals of the same growth batch [22, 37]; the specific heat used for comparison [40] is from crystals of another source. The paper states that reproducibility of the plateau anomaly in other crystals "has yet to be tested" (p. 2) and compares its zero-field and below-Hp results with three crystals of [36].

**What standard practice requires.** Results from more than one independently prepared sample, or a stated reason; characterization on the sample that shows the effect (P-31 to P-33); comparison with other laboratories against the spread between them (P-35).

**Assessment.** Gap, openly disclosed. The below-Hp behaviour agrees with [36] (C-03, D-02, D-03). The plateau behaviour rests on one crystal; [36] corroborates its sign only up to 16 T. The magnetization premise is not measured on the transport crystal, and plateau fields differ between crystal sources by 1-3 T ([40] vs [22]; D-06), so the transport crystal's own Hp is assumed, not measured. The paper states growth only as "hydrothermal method" (P-34), with details in the cited works.

**Claims affected.** C-05 to C-08, E-07, F-01, F-03.

**What would close it.** A second crystal measured to 18 T; magnetization or specific heat on the transport crystal to fix its Hp.

## Topic 4: Data processing and presentation

**What the paper does.** κxx normalized to κxx(0) (Fig. 2, vertical offsets 0.05) or to κxx(Hp) (Fig. 3); κxy normalized to K0 per layer; absolute κxx/T shown only in Fig. 1(b) at four fields. No smoothing or fitting described.

**What standard practice requires.** Processing steps described (P-13), unprocessed data available (P-14), robustness to processing choices (P-15).

**Assessment.** Mostly sound. The normalizations are simple and stated; the paper itself notes that the maximum near 1 K is a property of the ratio and depends on the 14 T reference (p. 4), and that the reversal is visible in Fig. 2 independent of that normalization. Values read from Fig. 2 and Fig. 3(b) differ by about 1% near 0.8 K and 0.57 K (A-05); the temperatures do not coincide exactly, and it is not stated whether the diamonds and Fig. 2 come from the same sweeps. Fig. 3(a) shows only six temperatures per field, which leaves the 16 T maximum unresolved (C-08). The choice of the 14 T reference, at the broad onset of the plateau, affects the ratio (P-15); a second reference field is not shown.

**Claims affected.** C-08 (Partially Supported); E-04.

**What would close it.** Absolute κxx(T) at 14, 16 and 18 T in a supplementary figure; ratios against a second reference field; a statement of which sweeps feed Fig. 2 and Fig. 3.

## Topic 5: Consistency between the transport data and the magnetization premise

**What the paper does.** Uses Fig. 1(a) (from [22]) to describe the 14-18 T window as a plateau where M is "nearly fixed" and "incompressible", and uses the plateau width to estimate the gap (B-06).

**What standard practice requires.** Figures should show what the text says (P-5); quantities used in an argument should come from the relevant field range (P-3).

**Assessment.** Gap. In Fig. 1(a), M rises by about 12% between 14 and 18 T and dMc/dH is only about halved at 18 T (E-07). The measured window is the lower edge of the plateau, not its flat centre. The paper's own linear gap estimate puts the gap at 0-6 K across 14-18 T, so the ~1 K scale is inside the range of expected gaps in the measured fields (E-06). The temperature-independence of M between 0.6 and 1.6 K is the robust part of the premise.

**Claims affected.** E-06, E-07, E-08 (Partially Supported); E-09 (Supported in its hedged form).

**What would close it.** Stating M(14 T) and M(18 T); comparing the ratio-maximum temperature with Δ(H) at intermediate fields; measuring further into the plateau (19-22 T).

## Topic 6: Testing the interpretation of the plateau-side behaviour

**What the paper does.** Argues verbally that a gap-opening reduction of spin-phonon scattering predicts a ratio that grows on cooling, and that the observed reversal is inconsistent with it (E-01). Discusses specific heat [40] and the 1.4 K gap of [36] qualitatively.

**What standard practice requires.** Ordinary alternatives tested by measurement or by a quantitative model (P-8, P-38); [36] shows a quantitative relaxation-rate analysis is feasible for this material (C-001). Disorder that could mimic the behaviour addressed (P-37).

**Assessment.** Gap. No scattering-rate analysis is attempted; the premise that excitations at 14 T are gapless at low T conflicts with [36]'s conclusion that the scattering gap remains finite to 16 T; the bond randomness reported in the cited [11] (ΔJ/J1 ≈ 0.7) is not discussed. The paper is careful elsewhere: it does not claim to identify the degrees of freedom, says it cannot separate heat carrying from scattering (E-10), and keeps "suggests" in the abstract.

**Claims affected.** E-01, E-06, F-01, F-02.

**What would close it.** The τp/τps analysis of [36] extended to 14, 16 and 18 T, with a model allowing a small gap at the reference field and a distribution of gaps.

## Topic 7: Data and code availability

**What the paper does.** No data or code availability statement; no supplementary data.

**What standard practice requires.** Data behind the main figures available, or a stated reason (P-1, P-2).

**Assessment.** Gap (disclosure). The analysis itself is simple enough to redo from the description, but the raw ΔT, heater powers and calibration curves are not available.

**Claims affected.** None directly.

**What would close it.** Depositing the κxx(T,H), κxy and calibration data with the paper.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis redoable | complies | Topic 4, Topic 7 |
| P-3 | Same value everywhere | departs | B-05, B-06, A-05 (Fig. 2 vs Fig. 3b ~1%) |
| P-4 | Derived numbers recomputable | complies | D-02, D-03, A-07, A-09, E-05 |
| P-5 | Figures show what text says | departs | E-07, C-08 |
| P-6 | Separate measurements, separate data | complies | Fig. 3(a) and 3(b) diamonds are the same sweeps, labelled as field sweeps in both; Topic 4 |
| P-7 | Control where effect absent | complies | C-08, E-03 (10 and 12 T) |
| P-8 | Alternatives tested by measurement | departs | E-01, E-06, Topic 6 |
| P-9 | Evidence strength vs claim size | departs | E-01, E-06, F-01 |
| P-10 | Independent lines of evidence | not enough detail to tell | D-06 (specific heat on other crystals), D-04 |
| P-11 | Conclusions matched to results | departs | F-01, F-02, E-07 |
| P-12 | Values beyond established limits | complies | C-10 |
| P-13 | Processing steps described | complies | Topic 4 |
| P-14 | Unprocessed data shown | departs | Topic 4, A-06 |
| P-15 | Robustness to processing choices | not enough detail to tell | E-04, Topic 4 |
| P-16 | Number of samples stated | complies | Topic 3 |
| P-17 | Effect sizes with uncertainties | departs | C-05 to C-07, Topic 2 |
| P-18 | Analysis choices disclosed | complies | Topic 4 |
| P-19 | Scatter consistent with measurement | complies | A-05, C-08 |
| P-20 | Uncertainty stated | departs | Topic 2 (κxx none); C-10 (κxy stated) |
| P-21 | Uncertainty carried through | departs | Topic 2 |
| P-22 | Calibration described | complies | A-03, Topic 2 (reference below 1.5 K not stated) |
| P-23 | Heat-flow accounting | complies | A-07, Topic 1 |
| P-24 | Thermal Hall misalignment | complies | C-10, Topic 1 |
| P-25 | Attribution to an excitation | complies | C-04, E-10, E-11 |
| P-26 | Thermometer reference and range | not enough detail to tell | A-03, Topic 2 |
| P-27 | Sensor vs sample temperature | not enough detail to tell | A-07 |
| P-28 | Self-heating of thermometers | not enough detail to tell | Topic 1 (excitation not stated) |
| P-29 | Thermometers in a field | complies | A-03, Topic 2 |
| P-30 | Time to equilibrium | not enough detail to tell | Topic 1 (not stated) |
| P-31 | Yield, best vs typical | departs | Topic 3 (one crystal, disclosed) |
| P-32 | Independent preparations | departs | Topic 3 |
| P-33 | Characterisation on the sample | departs | A-01, E-07, Topic 3 |
| P-34 | Preparation details | not enough detail to tell | Topic 3 |
| P-35 | Comparison with other laboratories | complies | D-02 to D-04 |
| P-36 | Positive evidence for the specific state | complies | E-09, E-10 (no specific state is claimed) |
| P-37 | Disorder that mimics | departs | A-02, E-01 |
| P-38 | Quantitative scattering analysis | departs | E-01, Topic 6 |

## Effect on verdicts

No verdict changed.
