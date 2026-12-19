# Phase 5: Methods deep-dive

## Topic 1: Dual-gate magnetotransport measurement

**What the paper does.** Eight-terminal Hall bar (540 × 180 µm), 37 Hz lock-in, current from a series resistor, nominal 150 mK; Vbg stepped by 0.2 V from −10 to 10 V, Vtg swept by 5 mV from −0.8 to 0.2 V, at fixed B = 0.75, 1 and 2 T (SI B). Rxx and Rxy maps shown raw (Fig. S2).

**What standard practice requires.** Excitation level and a check that it does not heat the electrons; electron temperature when sub-meV gaps are at stake; sweep direction and hysteresis for gate maps; gate leakage; Rxx and Rxy together on the plateaus that carry a claim (T-TRANSPORT 6, T-CRYOGENICS-THERMOMETRY 3, T-FIELD-EFFECT-DEVICES 3–4, T-QUANTUM-TRANSPORT 2).

**Assessment.** Sound in design and resolution: the gate grid is fine compared with the features (eye half-width ≈ 43 mV in Vtg). Gap: excitation current, electron temperature, sweep direction, hysteresis and leakage are not given. The features of interest correspond to splittings of 0.4–1 meV (≈ 5–12 K), so heating would have to be severe to matter, but plateau strength comparisons (B-09) do depend on it. Rxx along P–Q is not shown.

**Claims affected.** B-07, B-09.

**What would close it.** State the excitation current, show Rxx along P–Q, show a reverse Vtg sweep at one Vbg.

## Topic 2: Axis scaling and choice of P–Q

**What the paper does.** P and Q estimated by eye; Vbg coordinates of P and Q optimised to minimise the rms reflection asymmetry of σxy (Eq. 10, Fig. S5), with a hatched region excluded; Vtg coordinates fixed; the gate-action ratio follows (≈ 38).

**What standard practice requires.** Processing steps fully described and robustness to choices shown (C-PROCESSING 1, 3).

**Assessment.** Sound and unusually transparent: the procedure, the before/after residual maps and the cost landscape are all shown. Gap: the symmetry of the map is the quantity optimised, so its quality (0.094 e²/h) is a best fit, not an independent test; the effect of the excluded region and of the fixed Vtg coordinates is not shown; SI C quotes both "≈ 40" and "≈ 38".

**Claims affected.** A-04, B-04, B-05.

**What would close it.** Report the optimum with the Vtg coordinates also free, and with a different excluded region.

## Topic 3: Density calibration

**What the paper does.** Transitions σxy = j + ½ along P–Q are assigned n = (j + ½)eB/h, and n = a(Y − YCNP) is fitted with one free parameter (Fig. S6); YCNP from the CN line.

**What standard practice requires.** An independent density measure and a statement of how the calibration enters each result (C-UNCERTAINTY 3, T-FIELD-EFFECT-DEVICES 5).

**Assessment.** Gap. The calibration is reasonable for converting Y to n, but it uses the same transitions that are later fitted, so the agreement of nj and α̃j with eB/h is built in (D-03). Forcing the line through YCNP leaves nP about 0.1 × 10¹¹ cm⁻² below the measured Hall value at P (A-05).

**Claims affected.** A-05, D-03, D-05.

**What would close it.** Calibrate density from the low-field Hall slope or the B dependence of the transitions, independently of the P–Q plateau positions.

## Topic 4: Extraction of transitions and the Eq. (9) fit

**What the paper does.** nj and α̃j from the intersections of transitions with P–Q; one s from slopes far from P–Q; curves overlaid on the gradient map (Fig. 4c); ⟨P̃z⟩ computed from the fit parameters.

**What standard practice requires.** Description of how positions were extracted, residuals, parameter uncertainties, and comparison with an alternative model (T-MODEL-FITTING 1, 4, 5, 7).

**Assessment.** Gap. No extraction procedure, no residuals, no uncertainty on s, no alternative model (for example a constant coupling), and the field dependence is not used. The fit describes the shape, but the quantitative comparison with k·p is in different units (s) or differs by a factor of about 2.6 (α).

**Claims affected.** D-02, D-05, D-07, D-08, D-09, F-02, F-04.

**What would close it.** Publish the extracted transition positions and residuals; fit 0.75, 1 and 2 T jointly with α̃ ∝ B (or the k·p B dependence) against a B-independent coupling.

## Topic 5: k·p modelling

**What the paper does.** kdotpy 8-band model with stated parameter changes (EP = 21.0 eV, VBO −620 meV), LL cutoff 30, Gaussian broadening, linear potential with no self-consistency (SI D). Main text says the inversion-symmetric limit is used; SI D says BIA and non-axial terms were included.

**What standard practice requires.** Stated parameters and strain, sensitivity of the conclusion to them, and a potential profile representative of the device (P-29, P-30; benchmarks [22], [23], [11]).

**Assessment.** Sound for the qualitative symmetry argument: the symmetric and asymmetric cases (Fig. 3) and the two-level fit (Fig. 4a,b) are clear and internally consistent. Gap: the BIA statement conflicts between main text and SI; the strain state of the HgTe layer, which sets its gap and the overlap of the surface states, is not given; no sensitivity of αj to parameters or thickness is shown; the linear potential is not mapped onto the measured density imbalance, so no calculated quantity is compared with the measured u×.

**Claims affected.** C-01, D-08, D-09, F-10.

**What would close it.** Show Fig. 4(a,b) with and without BIA; give the strain; compute αj(B) and, with the self-consistent solver of [11], the ΔV corresponding to u×.

## Topic 6: Replication and field dependence

**What the paper does.** One device, one cooldown; main analysis at 0.75 T; maps at 1 T and 2 T shown without analysis (Fig. S4).

**What standard practice requires.** For a tier-3 interpretation, more than one device and a test that separates the proposed mechanism from ordinary alternatives (C-EVIDENCE 1–2, T-REPRODUCIBILITY-ACROSS-SAMPLES 1–2).

**Assessment.** Gap. The field dependence is the natural discriminating test, since the model's splitting is field-induced, and the data to perform it appear to exist. At 2 T the eye pattern on P–Q is not evident by eye, which the paper does not comment on.

**Claims affected.** B-06, D-08, F-02, F-04.

**What would close it.** Analyse Fig. S4 with Eq. (9); measure a second device.

## Topic 7: Data and code availability

**What the paper does.** "The data ... are publicly available [27]"; [27] is a data-set entry with no repository, DOI or URL. k·p code kdotpy is published [23]; analysis scripts are not mentioned.

**What standard practice requires.** A repository identifier (C-AVAILABILITY 1, 2).

**Assessment.** Gap: the data cannot be located from the citation as given.

**Claims affected.** none directly.

**What would close it.** Add the repository DOI to [27]; include the symmetrisation and fitting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 7 |
| P-2 | Analysis reproducible from description | not enough detail to tell | Topics 2, 4 |
| P-3 | Same value everywhere | departs | A-04, B-07, B-10, C-01, F-08 |
| P-4 | Derived numbers recompute | complies | A-04, A-05, D-04, D-06, C-08 |
| P-5 | Figures show what text says | complies | B-01, B-06, B-07 |
| P-6 | Control where effect absent | complies | B-10, F-05 |
| P-7 | Analysis choices fixed in advance | departs | B-04; Topic 2 |
| P-8 | Ordinary alternatives tested | departs | B-09, D-07, F-02; Topic 4 |
| P-9 | Tier-3 evidence strength | departs | F-02, F-04 |
| P-10 | Independent lines of evidence | departs | F-03, F-04 |
| P-11 | Conclusions no stronger than results | departs | F-02, F-04, D-08, D-09 |
| P-12 | Processing steps described | complies | Topic 2 |
| P-13 | Unprocessed data shown | complies | Figs. S2, S3; B-04 |
| P-14 | Robustness to processing choices | not enough detail to tell | Topic 2 |
| P-15 | Number of devices | departs | Topic 6 |
| P-16 | Fit uncertainties and quality | departs | D-02, D-08; Topic 4 |
| P-17 | Choices disclosed (fields, transitions) | departs | Topic 6 |
| P-18 | Uncertainties stated and propagated | departs | A-03, D-02, D-05 |
| P-19 | Density calibration described | complies | A-05, D-03; Topic 3 |
| P-20 | Fermi level in bulk gap in region II | complies | B-03 |
| P-21 | Rxx and Rxy together on plateaus | departs | B-07; Topic 1 |
| P-22 | Rxx, Rxy to σxy conversion | complies | SI C (r = L/W = 3, recomputed) |
| P-23 | Excitation level and frequency | departs | Topic 1 |
| P-24 | Gate hysteresis | departs | Topic 1 |
| P-25 | Gate leakage | departs | Topic 1 |
| P-26 | Layer thickness and strain measured | departs | A-01; Topic 5 |
| P-27 | Electron temperature | departs | Topic 1 |
| P-28 | Model form justified and compared | departs | D-01, D-08; Topic 4 |
| P-29 | k·p parameters and robustness | departs | C-01; Topic 5 |
| P-30 | Electrostatic potential representative | departs | D-09, F-10; Topic 5 |
| P-31 | Electrostatic coupling as alternative | not applicable | D-01, F-05: capacitive coupling does not open a gap at the crossing; the paper does not discuss it, but it does not explain the data |
| P-32 | Field dependence tested | departs | D-08, F-02, F-04; Topic 6 |

## Effect on verdicts

No verdict changed.
