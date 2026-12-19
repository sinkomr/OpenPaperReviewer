# Group D: Spin-qubit demonstration

### D-01: double quantum dot on the enriched structure

**Check.** Fig. 6a shows a charge-stability map with parallel lines and kinks (avoided crossings) in a V_P1–V_P2 window of about 0.6 V × 0.6 V; the text calls it a "characteristic honeycomb pattern". Only part of a honeycomb is in the window, but the kinks are the double-dot signature. What the paper does not say: which of the two grown structures (single layer or superlattice) the device is on, whether that wafer has its own SIMS, the gate layout, any micromagnet or ESR line, and the device thermal budget (the fabrication is deferred to [40]). Those matter to E-01 (P-32) but not to the statement that a double dot exists.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6a shows double-dot charge transitions; the wafer and process of the device are not characterised in the paper.

### D-02: Rabi oscillations

**Check.** Fig. 6b shows the expected chevron (≈ 5 oscillations in 2 µs, centre at 25.623 GHz, resonance width ≈ 2–3 MHz); the resonance is a single feature and the pattern is clean. Routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The chevron in Fig. 6b is a standard coherent Rabi signature.

### D-03: T2* and Hahn-echo T2

**Claim (verbatim).** "a dephasing time T2 * = 616.6 ± 24.5 ns is extracted by fitting a stretched-exponential envelope with a damped cosine. A Hahn-echo measurement (Fig. 6(d)) suppresses quasi-static noise and yields a coherence time T2 Hahn = 28.8 ± 0.9 µs" (Abstract; Sec. II.D; Fig. 6c,d)

**Internal evidence.** Fig. 6c: fringes with period ≈ 0.245 µs whose amplitude falls from ≈ 0.26 at 0.12 µs to ≈ 0.06 at 0.74 µs (ratio ≈ 0.23); a stretched exponential exp[−(t/T)^1.8] with T = 0.617 µs gives exp(−(0.74/0.617)^1.8) = exp(−1.39) = 0.25 at 0.74 µs, so the printed value reproduces the plotted decay. Fig. 6d: decay from ≈ 0.80 to a plateau ≈ 0.465 with half-way near 25–30 µs, consistent with 28.8 µs. Stretch exponents of 1.7–1.8 indicate quasi-static (Gaussian-like) noise in both measurements. The uncertainties are 1σ fit errors; the repeatability across cool-downs or the number of devices is not stated, and the ratio 28.8/0.617 = 46.7 matches "more than forty-fold". Echo T2 near 29 µs is not extended beyond n = 1 (no CPMG).

**Literature.** The values are far lower than those reported for dots at ≈ 800 ppm 29Si: C-002 reports T2* = 120 µs and T2 Hahn = 1.2 ms (Si-MOS), C-003 reports T2* = 20.4 µs (Si/SiGe). Phase 7 re-fit of the Ramsey points of Fig. 6c (41 points, B = 1.8) gives T2* = 0.620 µs, f = 4.09 MHz, against the printed 616.6 ns.

**Strongest reading.** In one device at ~20 mK the Ramsey dephasing time is 0.62 ± 0.02 µs and the Hahn-echo time 28.8 ± 0.9 µs, as fit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c,d; C-002; C-003
- **Summary:** The printed T2* and T2 Hahn reproduce the plotted decays for the one device measured.

### D-04: attribution of the echo gain to nuclear-spin and charge noise

**Claim (verbatim).** "a more than forty-fold enhancement over T2 *, consistent with the efficient refocusing of slowly fluctuating nuclear-spin and charge noise." (p. 6)

**Internal evidence.** The ratio is correct (46.7). The attribution to nuclear-spin noise is not tested: no noise spectroscopy, no CPMG scaling, no field or temperature dependence, and no comparison device. Order of magnitude (calculation, assumption: hyperfine-limited T2* scales as the inverse square root of the 29Si fraction c at fixed dot size): C-002 measures T2* = 120 µs at 800 ppm 29Si; scaling to c ≤ 40 ppm gives 120 µs × √(800/40) = 120 × 4.5 ≈ 540 µs. C-003 states T2* ≈ 2 µs for natural-silicon Si/SiGe dots (4.67 % 29Si ≈ 46,700 ppm), which scaled to 40 ppm gives 2 µs × √(46,700/40) = 2 × 34 ≈ 68 µs. (A third scaling, from C-003's own 20.4 µs at 800 ppm, gives 20 × 4.5 ≈ 90 µs; it is a lower bound on the nuclear-limited value, because C-003 attributes that T2* to charge noise.) The nuclear-limited T2* is thus expected at ≈ 70–540 µs, 110–870× longer than the measured 0.62 µs, so nuclear spins at this 29Si level cannot be what sets T2* here. Assumptions: the scaling is the simple Gaussian-bath one; the dot size is similar to those of C-002 and C-003; sensitivity: a factor 3 error in either input leaves the conclusion unchanged. C-003 concluded for an 800 ppm device that charge noise (through a magnetic-field gradient) limits dephasing, and it is my inference (speculation) that the same holds a fortiori at lower 29Si content.

**Alternatives.** Charge noise coupled through a micromagnet gradient or spin–orbit coupling, electrical noise on the ESR drive, readout-related broadening, valley/hot-spot effects. None is tested here.

**Standard practice.** Identify the noise source by Ramsey/echo/CPMG spectroscopy or a field-gradient dependence (P-8, P-30).

**Strongest reading.** Echo refocuses part of the low-frequency noise, giving a 47-fold gain; the source of that noise is not identified, and nuclear spins are an unlikely dominant source at ≤ 40 ppm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c,d (no noise spectroscopy); C-002; C-003; calculation above
- **Would settle it:** noise spectroscopy (CPMG filter functions) and the dependence of T2* on the field gradient or drive, on the same device.
- **Summary:** The measured T2* is 2–3 orders below the nuclear-limited value expected at ≤ 40 ppm, so attributing echo refocusing to nuclear spins is unsupported; the sentence is hedged ("consistent with") and no conclusion rests on it alone.

**Severity re-rated in Phase 7 (Major to Minor; see `07_verification.md` §5).** The sentence is worded "consistent with the efficient refocusing of slowly fluctuating nuclear-spin and charge noise" (Sec. II.D p. 6) and names charge noise as well; the Discussion (p. 7) says that "optimized gate-dielectric interfaces" are still needed to push coherence times. Correcting the sentence to "low-frequency noise of unidentified origin" changes no conclusion of the paper. The consequence for the headline claim (that the 0.62 µs says nothing about the material) is carried by E-01, which rests on D-03 and on the paper's own natural-silicon figure and does not need this finding.

### D-05: RB single-qubit fidelities

**Claim (verbatim).** "interleaved benchmarking of the X and Y (π) gates yields single-qubit average gate fidelities of 99.91% and 99.90%, respectively (i.e., up to ∼99.9%; 95% confidence interval)" (Abstract; Sec. II.D; Fig. 6e)

**Internal evidence.** Fig. 6e has 16 Clifford numbers (2–400) per curve with no error bars; the number of random sequences per length, the fit method and the confidence intervals are not given, although the text mentions a "95% confidence interval" without values. *Phase 7 re-read (the Phase 3 reading of this figure was wrong and has been replaced).* The 3 × 16 points were located by pixel analysis of the figure image (axes calibrated on the tick marks; the reference and Y curves are offset by +0.12 and −0.12, as the text says) and each curve was fitted with P = A·p^m + B: p_ref = 0.9886 (bootstrap 16–84 %: 0.9880–0.9893), p_X = 0.9868, p_Y = 0.9866 (point scatter 0.005–0.007 in P↑). With the paper's formula F = 1 − (1 − p_inter/p_ref)/2 this gives p_X/p_ref = 0.9982 → F_X = 99.91 % and p_Y/p_ref = 0.9980 → F_Y = 99.90 %, the printed values. A residual bootstrap over the 16 points gives 95 % ranges F_X ≈ 99.84–99.98 % and F_Y ≈ 99.82–99.98 %, so "up to ≈ 99.9 %" is supported, and the second decimal (99.91 versus 99.90) is not resolved by these data. The reference value is the weak point: the same formula applied to p_ref = 0.9886 gives F = (1 + p)/2 = 99.43 % per Clifford (95 % range ≈ 99.38–99.49 %), not the printed 99.70 %. The printed 99.70 % follows if the Clifford error is divided by 1.875, the average number of physical gates per Clifford (1 − 0.0057/1.875 = 99.70 %); C-003 uses that normalisation (99.861 % per Clifford, 99.926 % per gate). The paper does not say which it uses; this is my inference. It does not affect the interleaved values, which come from the ratio.

**Literature.** C-003 reports pC = 0.99721 ± 0.00009, a Clifford fidelity of 99.861 ± 0.005 % and an average gate fidelity of 99.926 ± 0.002 %, and states that a Clifford is on average 1.875 physical gates; uncertainties are at the 10^-5 level on the decay parameter.

**Alternatives.** None needed for the interleaved values; the reference value depends on a convention the paper does not state.

**Standard practice.** Fidelity with uncertainty, sequence counts, fit residuals, and the normalisation per Clifford or per gate (P-31).

**Strongest reading.** The plotted decays reproduce interleaved single-qubit gate fidelities of ≈ 99.9 % (about ± 0.08 percentage point, 95 %) for X and Y, as printed. The missing error bars, sequence counts, confidence interval and the per-Clifford versus per-gate convention of the 99.70 % reference are reporting gaps that do not change the conclusion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e (re-fitted in Phase 7); p. 6 (formula); C-003
- **Summary:** The plotted RB decays reproduce interleaved X and Y fidelities of ≈ 99.9 % (about ± 0.08, 95 %); error bars and the convention of the 99.70 % reference are not given.

### D-06: "competitive with early single-qubit demonstrations on laboratory-grown 28Si [7,26]"

**Claim (verbatim).** "These figures are competitive with early single-qubit demonstrations on laboratory-grown 28 Si [7,26]" (Discussion p. 7)

**Internal evidence and literature.** "These figures" are T2* = 0.62 µs, T2 Hahn = 28.8 µs and fidelities 99.9 %. C-003 (opened) reports T2* = 20.4 µs, a 99.926 ± 0.002 % average gate fidelity, and charge-noise-limited dephasing in an ≈ 800 ppm 28Si/SiGe dot; C-002 (opened) reports T2* = 120 µs, T2 Hahn = 1.2 ms and a 99.59 % average control fidelity at 800 ppm in a Si-MOS dot. The fidelity is comparable (and below C-003's); T2* is 30–190 times shorter and T2 Hahn about 40 times shorter than C-002's. Reference [7] (Tyryshkin et al.; opened in Phase 7 as arXiv:1105.3772, C-008) is a pulsed-ESR study of the coherence of donor-bound electron spins in bulk 28Si with < 50 ppm 29Si, reporting T2 up to 2 s; it is not a gate-fidelity or quantum-dot demonstration.

**Strongest reading.** Single-qubit fidelity is comparable to the early 28Si dot qubits; the coherence times are far shorter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; paper: Fig. 6c–e
- **Would settle it:** a table of T2*, T2 Hahn and F against 29Si content, gradient and noise for the cited devices.
- **Summary:** Fidelity is comparable but T2* and T2 are 1–2 orders shorter than in the cited 28Si dots.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (D-05 changed from Partially Supported in Phase 7)
- Claims that other groups depend on: D-03, D-04, D-05
- Registry changes made in this phase: none
