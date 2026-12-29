# Methods deep-dive

## Topic 1: Baseline for the post-selected HOM dip

**What the paper does.** Each curve is normalized to its own value at Δτ = ±3000 ps; visibility is 1 − Q_min/Q_far (§3 p. 5, Fig. 2b). PNR selection removes events with a HIGH response on either detector.

**What standard practice requires.** A post-selected dip needs a reference in which the selection acts as it does at zero delay and only interference is absent, normally distinguishable inputs (for example crossed polarization) at the same delay. For phase-randomized coherent states the interference visibility is at most 50 % [C-001, C-002].

**Assessment.** Gap. At ±3000 ps the two pulses cannot overlap in the read-out, so the veto rate there is lower than at zero delay for reasons unrelated to interference. The measured HIGH fraction is still elevated at ±550 ps, where the threshold curve has returned to baseline.

**Claims affected.** D-01, D-02, D-03, D-04, C-03.

**What would close it.** The crossed-polarization scan, analysed with and without the veto.

## Topic 2: Counting estimate of the HIGH fraction (reviewer's own calculation)

**What the paper does.** Reports f_HIGH = 1 − Q_pnr/Q_th (Figs. 2d, 3c) and compares it with a model given only in S4.

**What standard practice requires.** An account of how much of f_HIGH would appear without interference.

**Assessment.** Gap. The estimate assumes: each detector receives Poisson light with x detected photons per pulse pair; HIGH means two or more photons in the electrically summed pulse; at zero delay the two inputs' pulses sum; far from zero they are two separate pulses of x/2 each, both inside the coincidence window; ideal response matrix, no dark counts. Then, for distinguishable inputs, the HIGH fraction of coincidences is f_0 = 1 − [x e^−x/(1 − e^−x)]², and far away f_far = 1 − p²/(1 − e^−x)², with p = [e^−x/2 (1 + x/2)]² − e^−x. x is set from the measured f_far; f_0 is then a prediction.

| μ | measured f_far | x | predicted f_0 (no interference) | measured f_dip |
|---|---|---|---|---|
| 0.11 | 0.027 | 0.054 | 0.053 | 0.050 |
| 0.22 | 0.043 | 0.086 | 0.083 | 0.084 |
| 0.33 | 0.071 | 0.142 | 0.133 | 0.133 |
| 0.55 | 0.112 | 0.223 | 0.203 | 0.197 |
| 0.74 | 0.186 | 0.372 | 0.319 | 0.311 |
| 0.56 (Fig. 2d) | 0.131 | 0.261 | 0.234 | 0.231 |

With inputs interfering with random relative phase (port intensities x(1 ± cos φ)) the same estimate at x = 0.26 gives f_0 = 0.235: the HIGH fraction at zero delay is the same with or without interference. The same calculation gives a threshold visibility of 50 % and a PNR-selected, far-normalized visibility of 56 % for perfect mode overlap, and a PNR "visibility" of 11.9 % for distinguishable inputs. Against a matched distinguishable reference (same delay, summed pulses), the threshold and PNR visibilities are both 50 % to within 0.2 points at all six intensities. The estimate is simple and is not a model of the actual pulse shapes or coincidence logic; it shows that the reported effect has the size expected from pile-up, which is why the control of Topic 1 is needed.

**Claims affected.** C-09, D-01, D-02, B-02.

**What would close it.** S4's model evaluated for distinguishable inputs, beside the measurement.

## Topic 3: Sources and intensities

**What the paper does.** One laser is described; WCP A and B come from it through modulation and attenuation; μ is quoted at the input of 50 km fibres (§§2, 3).

**What standard practice requires.** Stated source arrangement, phase randomization, polarization and intensity matching; a loss budget.

**Assessment.** Gap. No phase randomizer or polarization control is described. The measured f_HIGH and Y11 ≈ 0.45 imply far less loss between the point where μ is defined and detection than 50 km of fibre at the paper's own 0.2 dB/km. The near-50 % threshold visibility indicates that the relative phase was largely averaged and the modes well matched.

**Claims affected.** B-01, B-02, E-02.

**What would close it.** Source diagram, loss budget, photon numbers at the splitter and detectors.

## Topic 4: Detector characterization

**What the paper does.** Threshold sweeps per channel; a response matrix by constrained maximum likelihood (§2, S1) [C-015].

**What standard practice requires.** Calibration data, uncertainties on the reconstructed entries, and the pulse shape and coincidence window that decide which photons sum [C-011].

**Assessment.** Sound in outline: clear steps and a near-diagonal response up to two photons. Gap: no uncertainties; identical k=2 and k≥3 rows for D1; pulse duration of the electrical signal and coincidence window not stated.

**Claims affected.** A-03, D-01.

**What would close it.** S1 with data; oscilloscope pulse shapes; the window.

## Topic 5: Statistics and consistency

**What the paper does.** Three runs for Fig. 2, mean ± standard deviation; five intensities in Fig. 3; decoy bounds and MDI values without uncertainties.

**What standard practice requires.** Counts per point, uncertainties on derived bounds, finite-sample treatment [C-009].

**Assessment.** Gap. The runs repeat closely within a session, but Fig. 3 at μ = 0.55 differs from Fig. 2 at u = 0.56 by more than that scatter. Fig. 3 error bars are undefined. The decoy visibilities carry no uncertainty. The key-length text (23 Mbit) differs from the figure (20.9 Mbit). Panels (b) and (c) of Fig. 5 are interchanged relative to text and caption.

**Claims affected.** C-02, E-02, F-05.

**What would close it.** Counts, acquisition times, uncertainties, corrected Fig. 5 or text.

## Topic 6: Decoy-state analysis and MDI-QKD model

**What the paper does.** Bounds Y11 from nine intensity pairs (Eqs. 4, 5) [C-001, C-007]; simulates finite-key MDI-QKD (§4) [C-008, C-009].

**What standard practice requires.** All intensities, gains and statistics; all key-rate parameters.

**Assessment.** The construction of the bound is sound and the table arithmetic is correct. Gap: v, w, gains, photon statistics, error-correction and security parameters and the detector model are in the unavailable supplement or not given.

**Claims affected.** E-02, E-05, F-01.

**What would close it.** S3–S5 and code.

## Topic 7: Availability

**What the paper does.** Data on request; no code statement; supplement cited but not in the arXiv v1 package.

**What standard practice requires.** Accessible data and the supplement that carries the analysis.

**Assessment.** Gap: gains, models and reconstruction cannot be checked.

**Claims affected.** A-03, E-05, F-01.

**What would close it.** Posting Supplement 1 and the count data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Code and analysis detail | departs | Topic 7; E-05 |
| P-3 | Same values everywhere | departs | C-02, F-05 |
| P-4 | Numbers recompute | departs | complies except F-05 and B-02; C-02, C-08, E-02 |
| P-5 | Figures match text | departs | Fig. 5 panel order; Topic 5 |
| P-6 | Separate panels, separate data | complies | Figs. 1–3 show distinct traces |
| P-7 | Control where effect absent | departs | Topic 1 |
| P-8 | Alternatives measured | departs | D-01 |
| P-9 | Value beyond a limit | departs | D-02, C-03 |
| P-10 | Conclusions no stronger than results | departs | D-02, D-03, F-06 |
| P-11 | Processing described | not enough detail to tell | Topics 1, 4 |
| P-12 | Robust to processing choices | departs | C-01, D-03 |
| P-13 | Repeats stated | complies | three runs; C-02 |
| P-14 | Scatter fits uncertainty | departs | C-02 |
| P-15 | Uncertainties propagated | departs | Topic 5 |
| P-16 | Detector calibration described | not enough detail to tell | Topic 4 |
| P-17 | Matched HOM reference | departs | Topic 1 |
| P-18 | Source independence and phase | not enough detail to tell | Topic 3 |
| P-19 | Window and pile-up characterized | not enough detail to tell | Topic 4 |
| P-20 | Decoy inputs reported | departs | E-02 |
| P-21 | MDI model inputs complete | not enough detail to tell | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed D-02 (see the verification log).
