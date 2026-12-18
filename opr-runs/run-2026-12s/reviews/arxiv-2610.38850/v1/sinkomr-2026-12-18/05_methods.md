# Phase 5: Methods deep-dive

## Topic 1: Lock-in channels and the Fig. 2 quality gates

**What the paper does.** Each reading stores X, Y, magnitude, phase and flags; gates are 3 u_Δ with a 1% floor for current consistency, SNR_complex ≥ 10 for detectability, and u_total ≤ 5 µΩ for precision (p. 9; SI Sec. 2.2). The reported comparisons are on Y/I (Fig. 2b, 2c; SI Eq. S4, S8), and the floor and SNR use the complex magnitude.

**What standard practice requires.** In an AC resistance measurement the in-phase component carries the sample's resistance; the quadrature component is checked for pickup and phase misadjustment, and a quality gate is applied to the quantity that is later used (P-27, unverified judgement; phase conventions of first- and second-harmonic lock-in signals are given in C-004).

**Assessment.** Gap. The quadrature channel in Fig. 2b and 2c (about 55 to 60 µΩ) exceeds the sample's zero-field resistance read from Fig. 3 (about 15 µΩ at 100 K, about 2 µΩ ±3 at 2 K, assuming the same sample and contacts); within SI Eq. S8 alone, Y/I = 60.4 µΩ against X/I = −6.0 ± 7.0 µΩ at 2 K. The gates therefore act largely on a non-sample signal, and the in-phase results of the same tests are not shown.

**Claims affected.** B-04, B-06, B-09.

**What would close it.** The X/I and Y/I comparisons side by side for each gate, with the phase setting and the source of the quadrature offset stated.

## Topic 2: Current normalization and calibration

**What the paper does.** Resistance is the lock-in voltage divided by the programmed RMS current; "normalization by programmed current does not constitute an independent calibration of the actual sample current" (SI p. 6). Keithley 6221 source ranges are used (20 µA and 2 µA ranges named in SI Fig. 5); the ranges for the TaP 1 mA and 3 mA runs are not given.

**What standard practice requires.** Calibration of the current by a reference resistor or measurement of the actual current (P-5, P-28).

**Assessment.** Sound in the Co2MnGa reference-resistor test (SI Fig. 5, which finds a range-dependent apparent 4% shift); gap for TaP, where the same effect could account for a difference of about 7% in Y/I between 3 mA and 1 mA (4.157 / 58.5) if different source ranges were used.

**Claims affected.** B-04, D-08.

**What would close it.** The source range and a reference-resistor check for the TaP bracket.

## Topic 3: Statistics of the qualification tests

**What the paper does.** Early qualification: 20 readings in four blocks of five, u = s/√4 (three degrees of freedom); the combined uncertainty of two runs is 1.042 µΩ; threshold 3 u (SI Eq. S2 to S5). Timing study: 61-reading traces, autocorrelation-based batch length, Welch stationarity test, and a between-run term from two traces per setting (SI Eq. S9 to S11).

**What standard practice requires.** An uncertainty with few degrees of freedom is itself uncertain; two traces give one degree of freedom for the between-run term (P-3, P-4, P-23).

**Assessment.** Gap, disclosed. The SI says the early checks used "descriptive block statistics" and that "four blocks did not establish that residual correlation or drift was negligible" (SI p. 7), and that all 30 windows were inconclusive. The paper is candid; the main text does not carry these qualifications through (B-07, B-08).

**Claims affected.** B-04, B-07, B-08.

**What would close it.** More repeated traces per setting and a reported interval on each decision metric.

## Topic 4: TaP survey, processing and sample description

**What the paper does.** Raw survey curves are shown (Fig. 3), unsymmetrized; no processing is applied. The sample is "prepared according to Ref. 34"; no dimensions, contacts, orientation or identifier are given; no resistivity, carrier density or mobility is derived (SI p. 16).

**What standard practice requires.** Geometry sufficient for resistivity, and processed (symmetrized) and raw data for the carrier analysis the user question asks for (P-9, P-10, P-15, P-29).

**Assessment.** Sound for raw-data transparency (the paper states plainly what is unprocessed). Gap: the user question ("charge-carrier properties") is not answered quantitatively, the asymmetric longitudinal trace and the large field-even transverse part are not explained (Ref. 13 shows current jetting distorting the longitudinal magnetoresistance of TaP for B ∥ I; the paper does not state the field orientation of Fig. 3, so contact misalignment, jetting or another cause cannot be told apart from the paper), and the TaP values are not compared with Ref. 13. The order-of-magnitude comparison done here (C-01) agrees.

**Claims affected.** C-01, C-02, C-03, C-05.

**What would close it.** The sample geometry, the symmetrized and antisymmetrized curves with a two-band fit and its covariance, and a comparison with Ref. 13.

## Topic 5: The Co2MnGa second-harmonic investigation

**What the paper does.** In-plane geometry with I ∥ B at ±1 T, 177.77 Hz, 0.1 to 1 mA; scaling, temperature, frequency and conductance-basis tests; a conclusion of "inconclusive".

**What standard practice requires.** For a 2ω transverse voltage: quadratic I–V scaling and frequency tests (C-004, which used 17.777, 77.77 and 177.77 Hz and found consistent data), a quantitative estimate of heating-induced signals using the anomalous Nernst coefficient (C-002 gives 6.0 µV/K for bulk), symmetry argument, field-angle and geometry dependence (P-30 to P-32).

**Assessment.** Sound in design as a cautious sequence of tests and in disclosing the failed drift check and the ill-conditioning. Gap: geometry, current density and heating estimate are absent; the −1 T channel failed drift but is used for the odd part in D3; no error bars in D3 or M2; the sign change of Im V_xy^2ω (about 30 K) and the minimum of Re V_xx (about 30 to 35 K) coincide in Fig. 4 and the paper does not examine the dρ/dT-modulated alternative (D-06). Lead-interchange and angular tests are mentioned in Methods and not shown.

**Claims affected.** D-02, D-04, D-06, D-09.

**What would close it.** Geometry and a ΔT estimate; the same sweeps with the field rotated and the leads interchanged; uncertainties on D3.

## Topic 6: Evaluating the agent: baseline, ablation, leakage

**What the paper does.** Two campaigns; the retrieval corpus is audited for leakage in the SI (52 TaP and 8 Co2MnGa same-material files); a design for a human-versus-agent comparison is given (p. 10) with no results; token usage is reported but disclaimed as an efficiency measure.

**What standard practice requires.** For a capability claim, a baseline (fixed protocol or human operator), an ablation of retrieval, and held-out material or protocol (P-12, P-24). The SI itself states this.

**Assessment.** Gap, disclosed in the SI and not carried to the abstract. The corpus audit and its frank statement are sound practice.

**Claims affected.** E-01, E-03, E-04, E-06, E-07, E-08, C-06.

**What would close it.** The prespecified held-out evaluation described in SI Sec. 6.

## Topic 7: Safety layer evaluation

**What the paper does.** Describes envelopes, layers and fault classes; states limits (not an emergency stop, source-off does not zero the magnet, limits are not demonstrated sample-safe).

**What standard practice requires.** A fault-injection test with counts, and a description of the agent's access path (P-25).

**Assessment.** Sound in design and in candour about limits; gap in testing, and the coordinator's SSH access path is unspecified (Q-16).

**Claims affected.** A-01, A-02.

**What would close it.** A refusal log for deliberately out-of-envelope plans and the SSH account's permission set.

## Topic 8: Availability and reproducibility

**What the paper does.** Describes an archived evidence bundle; names the model "OpenAI Astra Ultra" without version or settings; no availability statement.

**What standard practice requires.** An identifier for the data and code, and for an LLM-driven procedure the model version, prompts and settings (P-1, P-2, P-26).

**Assessment.** Gap: the bundle exists by statement only.

**Claims affected.** A-04, F-04, E-02.

**What would close it.** A public archive with run records and the model version and settings.

## Topic 9: Internal consistency of the reported numbers

**What the paper does.** Quotes values in text, figures and SI.

**What standard practice requires.** The same values and counts everywhere (P-16, P-17).

**Assessment.** Largely sound: 3 u = 3.126 µΩ, SNR 6.808, 2×3×3 + 2×2×3 = 30, condition number 4.8 × 10⁴, exponents 2.03 ± 0.06 and 2.034 ± 0.056, and the 4.157 and 4.2% values all recompute. Departures: "30 windows" in the main text (B-07), "four manuscript examples" (SI Fig. 7c), the token total (F-03), and the R span of 3.28% against a plot that ends near 250 K and spans about 2.7%.

**Claims affected.** B-07, E-07, F-03.

**What would close it.** Correct the counts and total.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | F-04; Topic 8 |
| P-2 | Code and analysis detail | not enough detail to tell | A-01, F-04; Topic 8 |
| P-3 | Uncertainties stated | departs | B-04, D-04; Topic 3 |
| P-4 | Uncertainty carried through | departs | B-04, D-05; Topic 3 |
| P-5 | Calibration described | departs | B-04, B-02; Topic 2 |
| P-6 | Control where effect absent | complies | D-08 (reference resistor); Topic 2 |
| P-7 | Protection against expectation, baseline | departs | E-01, E-04, E-06; Topic 6 |
| P-8 | Alternatives tested | departs | B-02, D-06; Topic 5 |
| P-9 | Processing steps described | complies | C-03; Topic 4 |
| P-10 | Raw and processed data shown | departs | C-02, C-03, C-05; Topic 4 |
| P-11 | Robustness to processing choices | departs | B-04, D-05; Topics 1 and 3 |
| P-12 | Evidence for tier-3 claims | departs | E-03, E-04; Topic 6 |
| P-13 | More than one independent line | departs | B-09, C-06; Topic 6 |
| P-14 | Conclusions match results | departs | B-08, C-03, E-03; Topic 6 |
| P-15 | Values beyond established limits | complies | C-01 (order-of-magnitude agreement with C-001); Topic 4 |
| P-16 | Same values everywhere | departs | B-07, E-07, F-03; Topic 9 |
| P-17 | Numbers recompute | complies | B-03, B-05, D-05, F-03; Topic 9 |
| P-18 | Figures show what the text says | departs | B-04 (Y/I called resistance), B-08 (Fig. 2d), C-03; Topics 1, 9 |
| P-19 | Separate panels show separate data | complies | B-03, D-01 (panels show different values and scatter) |
| P-20 | Independent units and sample size | departs | D-02, B-08; Topics 3, 5 |
| P-21 | Effect sizes with uncertainties | departs | D-04, B-08; Topic 3 |
| P-22 | Analysis choices disclosed | not enough detail to tell | E-01, E-02, E-08; Topic 6 |
| P-23 | Scatter fits the measurement | complies | D-01 (scatter in M1 small and consistent with the fit errors); Topic 3 |
| P-24 | Agent contribution isolated | departs | E-01, E-03, E-04, C-06; Topic 6 |
| P-25 | Safety layer tested | departs | A-02; Topic 7 |
| P-26 | Model identity and settings | departs | F-04; Topic 8 |
| P-27 | In-phase and quadrature both reported | departs | B-04, B-06; Topic 1 |
| P-28 | Current linearity vs source range | departs | B-04, D-08; Topic 2 |
| P-29 | TaP compared with Ref. 13, jetting | departs | C-01, C-02; Topic 4 |
| P-30 | Heating and thermoelectric tests | departs | D-06; Topic 5 |
| P-31 | Expected ANE magnitude estimated | departs | D-06, F-02; Topic 5 |
| P-32 | Symmetry argument for intrinsic signal | departs | D-06; Topic 5 |

## Effect on verdicts

No verdict changed.
