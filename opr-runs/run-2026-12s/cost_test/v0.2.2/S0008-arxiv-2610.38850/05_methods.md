# Phase 5: Methods deep-dive

## Topic 1: Instrument control, validation and records

**What the paper does.** A coordinator on the researcher's computer sends structured plans over SSH to a measurement computer; a persistent worker owns the instruments (Keithley 6221, two SR860 lock-ins, PPMS via MultiPyVu); a schema and bounds validator, a SQLite queue, plan and configuration hashes and a read-only dashboard surround it (Methods p. 8–9; SI 1.2, 4, 5; SI Figs 2–3, Tables 3–4). Requested and measured temperature and field are stored separately; faulted readings are kept.

**What standard practice requires.** Log the settings and the raw data, state limits, and check programmed current against a measured one. The SI itself notes that "A programmed current is not an independent sample-current measurement" (SI p. 16).

**Assessment.** Sound for design and honesty about limits: the SI states what the system does not do (no emergency stop, no scheduler, no wiring verification). Gap: none of the logs, code or run databases is supplied (P-1, P-2), so the design cannot be checked.

**Claims affected.** A-03, A-04, A-06.

**What would close it.** A repository or archive for the code and the run databases, or one example run record with its plan, hash and raw readings.

## Topic 2: Qualification gates for lock-in transport (Fig. 2)

**What the paper does.** Four gates on TaP: overload flag; current consistency as the larger of 3 u_Δ and a 1 % floor; complex-signal SNR ≥ 10; within-window u ≤ 5 µΩ with a correlation-aware protocol (p. 4; SI 2.2, Eqs. S1–S11). Each is a descriptive screen on a four-block (3 degrees of freedom) estimate, except the timing study, whose protocol "was fixed before inspection of the high-field values" (SI p. 8).

**What standard practice requires.** The in-phase signal, which carries the resistance, is tested at the field where it will be measured, over several currents, with a stated uncertainty. (No outside standard was opened for this point; it is a judgement.)

**Assessment.** Gap. The current and SNR gates act on Y/I and on the complex magnitude, which are dominated by an out-of-phase component about 3.5 times the zero-field resistance at 100 K (B-07, B-09); the SNR test is made at 0 T where the in-phase signal is at its smallest (about 1.6 µΩ against noise of about 7 µΩ). Sound: the authors label the criteria operational, compute thresholds from data, count windows (30) and refuse to treat a larger-than-threshold but unqualified comparison as a qualification; the arithmetic reproduces (B-06, B-08).

**Claims affected.** B-06 to B-12.

**What would close it.** The same gates applied to X/I at the measurement field, with uncertainties from at least 10 independent blocks.

## Topic 3: Fault recovery and the overload

**What the paper does.** After an overload at a 10 mV input range, the agent raised the range to 1 V with 50 mV sensitivity and 12 readable values returned (p. 3; SI Table 2).

**What standard practice requires.** Trace an unexplained overload (signal, pickup, common-mode or offset) before changing the range, and confirm that retest values reproduce the known resistance.

**Assessment.** Gap, and one the SI states: recovery was "not the physical overload cause". The sample signal expected at 100 µA is about 10 nV, about 10^-6 of the 10 mV range (calculation from Fig. 3), so the cause is not the sample's resistive signal if the channel is the same as in Fig. 3.

**Claims affected.** B-04, B-05, B-12.

**What would close it.** The raw overload trace, the channel, and the retest value against the known 300 K resistance.

## Topic 4: Raw TaP transport curves and their interpretation (Fig. 3)

**What the paper does.** Raw longitudinal and transverse field curves are plotted at seven temperatures with no symmetrization, and the paper says the field-even part of the transverse signal is substantial (p. 4, p. 9).

**What standard practice requires.** Symmetrize and antisymmetrize the pair of field branches before reading a Hall slope, and consider contact misalignment and current jetting in high-mobility semimetals (C-001).

**Assessment.** Sound in what it declines to infer: no carrier density or mobility is quoted. Gap: the even part of the transverse signal at 2 K (about −6.2 mΩ) is about 17 times the even part of the longitudinal signal (0.355 mΩ), which simple contact misalignment does not explain, and the longitudinal trace is itself asymmetric by about 45 % at ±9 T (C-01, C-02). Geometry, current direction and sample dimensions are not stated. The MR magnitude (150 to 420 times at 2 K; about 150 % at 300 K) is of the published order (C-001).

**Claims affected.** C-01, C-02, C-05, C-08.

**What would close it.** The antisymmetrized and symmetrized curves, the sweep rate and direction, and the contact geometry.

## Topic 5: Second-harmonic transport in Co2MnGa (Fig. 4)

**What the paper does.** Four questions in order: the current exponent, the temperature dependence with a sign reversal, the frequency dependence normalized at 177.77 Hz, and a conductance-basis fit judged ill-conditioned (p. 5–7; Fig. 4; SI p. 8).

**What standard practice requires.** The I² law and the 2ω response establish a second-order signal [C-004]; the origin needs a test for thermal contributions [C-002 for the size of the anomalous Nernst effect] and a check of the phase reference. The geometry (I ∥ B in plane) needs its alignment error stated.

**Assessment.** Sound: the conclusion is "inconclusive", the fit is reported as ill-conditioned with its condition number (reproduced, 4.7×10^4 against 48,000), the drift check failure is shown in the figure, and the sign reversal is read with the caution that a phase shift can produce it. Gaps: the spectral plot has no uncertainties and its two largest effects sit beside the zero crossing; the angle between current and field is called "nominal" with no error; the Hall-bar dimensions are not given, so the Joule-heating estimate (D-09) rests on assumed dimensions; the −1 T data fail the drift check.

**Claims affected.** D-02 to D-10, D-14, D-15.

**What would close it.** Error bars on D3, a heater or reference-device control, the complex magnitude in each analysis, and the device dimensions.

## Topic 6: Sample preparation and characterization

**What the paper does.** TaP: "prepared according to Ref. 34" (p. 10), where C-003 describes vapor-transport growth and thinning. Co2MnGa: 30 nm sputtered on MgO(001), capped with 10 nm MgO, patterned into a Hall bar (p. 10).

**What standard practice requires.** Crystal orientation, dimensions, contact type and layout for the bulk sample; structural order, magnetization and device dimensions for the film.

**Assessment.** Gap. None of these is given, and the SI says "The TaP geometry record does not support an absolute resistivity" (p. 16). One sample of each material.

**Claims affected.** B-01, B-02, C-01, D-09.

**What would close it.** A table of the dimensions, orientation and contacts of each measured specimen.

## Topic 7: The agent, retrieval and the human role

**What the paper does.** A Codex-based coordinator and specialist agents (model named in SI 7 as "OpenAI Astra Ultra", no version or settings); a 333-file sequence corpus plus manuals and literature; menus of analyses and follow-ups defined by people; human steps in the examples (SI Figs 4a, 5a).

**What standard practice requires.** The model identifier and date, the prompts, the retrieval setup, the number of human interventions, the decision records, repeated runs and a baseline (P-28, P-29; no benchmark opened, so these are unverified judgement).

**Assessment.** Gap. The model is named only in the SI; no prompts, no counts, no repeats; decision records exist but are not supplied. Sound: the corpus audit is candid about leakage (52 and 8 same-material files) and says what a held-out test would need (SI 6).

**Claims affected.** A-01, A-02, A-07, E-01, E-03.

**What would close it.** The instruction files, the decision records for the examples shown, and the held-out evaluation the SI describes.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement. SI 7.1 describes an "archived evidence bundle" (software, configurations, sequences, SQLite databases, raw exports, scripts, reports) without location.

**What standard practice requires.** A repository with an identifier, or a stated reason why not (a judgement; no outside standard was opened for it).

**Assessment.** Gap. Every figure is derived from archived data that a reader cannot reach.

**Claims affected.** all claims that rest on figures; most directly C-04, C-06, C-08.

**What would close it.** A DOI for the archive.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | departs | Topics 1, 8; SI 2.2 describes the gates in detail |
| P-3 | Uncertainty on each quantity | departs | Topic 2; Fig. 3 and Fig. 4 D3 have none; B-07, D-06 |
| P-4 | Uncertainty propagated | complies | SI Eqs. S2–S11; B-06, B-08 |
| P-5 | Calibration described | departs | Topic 1; programmed current is not an independent measurement |
| P-6 | Control comparison | departs | Topic 7; reference resistor (D-12) is the one control shown |
| P-7 | Protection against expectation | not enough detail to tell | Topic 2 (the timing protocol was fixed beforehand; other thresholds not) |
| P-8 | Alternatives tested | departs | D-09; B-04 |
| P-9 | Every processing step described | departs | Topic 4; D-05 normalization not plotted |
| P-10 | Unprocessed next to processed | departs | C-04, C-06; Fig. 3 raw only |
| P-11 | Robustness to processing choices | departs | D-05, D-06 |
| P-12 | Evidence for large claims | departs | E-01 |
| P-13 | Independent lines of evidence | departs | A-01, E-01 |
| P-14 | Conclusions matched to results | departs | B-11, E-01, E-03, D-10 |
| P-15 | Values beyond established limits | complies | C-01 (magnetoresistance of the published size) |
| P-16 | Same samples and values everywhere | complies | B-01, B-02, E-06; one labelling inconsistency (D-02) |
| P-17 | Numbers can be recomputed | complies | B-06, B-08, D-08, E-06; E-08 and B-10 have small counting inconsistencies |
| P-18 | Figures show what the text says | departs | B-07 (Y/I called resistance), B-10 |
| P-19 | Separate measurements, separate data | complies | B-06 (panels b and c show different scatter); no duplicated panels found |
| P-20 | Number of independent samples | departs | one sample each; E-01 |
| P-21 | Effect sizes with uncertainties | complies | D-02 (exponents with uncertainties) |
| P-22 | Analysis choices disclosed | departs | B-08 (who set thresholds), D-13 |
| P-23 | Scatter fits the measurement | complies | Fig. 2b–c scatter scales as 1/I; no oversmooth curves found |
| P-24 | Symmetrization and current jetting | departs | Topic 4; C-02 |
| P-25 | TaP MR in line with published | complies | C-01, C-001 |
| P-26 | 2ω checks shown | complies | D-02 to D-07 |
| P-27 | Joule-heating size estimated | departs | D-09 (an estimate is added here; the paper gives none) |
| P-28 | Baseline, repeated runs, leakage separated | departs | Topic 7; E-01, E-05 |
| P-29 | Human interventions counted | departs | A-01; Methods p. 10 lists the metric, no count is given |

## Effect on verdicts

No verdict changed.
