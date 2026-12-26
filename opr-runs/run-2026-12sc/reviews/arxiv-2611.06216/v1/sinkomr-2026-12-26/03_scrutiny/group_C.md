# Group C: Reset performance

### C-01: effective temperature 49 → 35 mK

**Claim (verbatim).** "the effective temperature of the transmon qubit is reduced from 49 mK to 35 mK" (Abstract)

**Internal evidence.** Recomputed with Eq. (3) and 4.309 GHz (hf/kB = 207 mK): P(1|0) = 1.60 % gives 50 mK, but 0.66 % (Fig. 3(c), with reset) gives 41 mK, not 35 mK. 35 mK corresponds to P(1|0) ≈ 0.27 %. It is the median of nine points in Fig. 3(d), read as about 21–40 mK, with bootstrap bars reaching from about 3 to 46 mK, taken with settings that "span various parameter combinations". The 49 mK reference is one dotted line with no uncertainty and no interleaved repeats. Text (p.4) says Tq "includes a fixed offset due to the measurement error"; the caption says "with neglected measurement error". Either way Tq is computed from the raw P(1|0), so it is not the qubit's temperature but an upper bound that mixes readout error with thermal population.

**Literature.** Published resets measure the residual population by a Rabi-population method, which separates it from readout error [C-008, C-011].

**Alternatives.** Readout drift over 26 h would move both numbers; no interleaved no-reset data exclude it.

**Standard practice.** Population from a Rabi-population or readout-corrected measurement, interleaved with no-reset shots, with uncertainty (P-2, P-3, P-4).

**Strongest reading.** The reset lowers the measured P(1|0) of the prepared ground state, from 1.60 % to 0.66 % in the shown example. That establishes a reduced thermal population; the particular pair 49 → 35 mK is not pinned down.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4, Fig. 3(c), (d), Eq. (3)
- **Would settle it:** Interleaved reset and no-reset population measurements with enough shots and readout error separated.
- **Summary:** A reduction is shown; the shown histogram gives 41 mK and 35 mK rests on noisy raw counts.

### C-02: P(1|0) falls from 1.60 % to 0.66 %

**Check.** Fig. 3(c) shows the |1⟩-side peak of the |0⟩ histogram clearly lower with reset while the |1⟩ histograms overlap. Shot number and uncertainty are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The reduction is visible in the histograms, without a stated uncertainty.

### C-03: single-shot result over 1024 shots

**Claim (verbatim).** "The blue curve shows the single-shot result with the RC applied over 1024 shots per point" (Fig. 3(d) caption)

**Internal evidence.** Calculation: if P(1|0) = k/1024 counts, Eq. (3) can give only 0, 29.8 (k = 1), 33.2 (2), 35.5 (3), 37.3 (4) mK and so on. Blue points at about 21 and 25 mK (Fig. 3(d), ±1 mK reading) are not among these values.

**Literature.** Not needed.

**Alternatives.** The points may be bootstrap means (which mix zeros with non-zero values), or P(1|0) may come from a histogram fit rather than counting. The paper states neither.

**Standard practice.** State the estimator (P-6, P-12).

**Strongest reading.** Some estimator over 1024 shots gave these points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d) and caption, Eq. (3)
- **Would settle it:** The counts behind each point and the estimator used.
- **Summary:** Two plotted values cannot arise from counting 1024 shots; the estimator is unstated.

### C-04: selected swap time "slightly longer" than predicted

**Claim (verbatim).** "Due to flux pulse distortion, the experimentally selected duration is slightly longer than the value predicted from the Rabi frequency shown in Fig. 2(f)." (pp.3–4)

**Internal evidence.** Calculation: full transfer at resonance takes t = π/(2g) = 1/(4 × 8.46 MHz) = 29.6 ns for 1g↔0e. The selected time is 57 ns, 1.9 times longer. Fig. 3(b) shows P1 flat near 0.85 to about 30 ns, then a first minimum at 57 ns. The data are consistent with an effective turn-on delay of roughly 27 ns (and 2g↔1e: 52 − 21 ≈ 31 ns). If instead 8.46 MHz were the full oscillation frequency 2g, the prediction would be 59 ns and the selected time shorter.

**Literature.** Not needed.

**Alternatives.** Line distortion, a timing offset, or a pulse-length definition that includes edges; none is measured.

**Standard practice.** Show the flux-pulse response or state the offset (P-10).

**Strongest reading.** The calibrated time is found empirically and works; it differs from the simple prediction by about 27 ns.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(f), Fig. 3(b), p.4
- **Would settle it:** A measured step response of the flux line.
- **Summary:** 57 ns is about twice the 29.6 ns predicted, not slightly longer.

### C-05: process error 0.0028

**Claim (verbatim).** "Quantum process tomography is employed to benchmark the reset process, achieving a process error of 0.0028." (Abstract)

**Internal evidence.** For the ideal reset, χ has two eigenvalues of 1/2, so F of Eq. (4) equals the ground-state probability of the output averaged over inputs |0⟩ and |1⟩ (derivation in 05_methods.md). ε is therefore a small residual population. The SM (p.13) says the same reset is applied before the readout-correction calibration. Then the calibration "|0⟩" contains the reset's own residual population p_ref, and the corrected result is ε ≈ (p_out − p_ref)/(1 − 2 p_ref): a residual equal to the reference's is subtracted out. ε is an excess over the reference reset, not the distance from an ideal reset. No uncertainty is given; points at large n scatter between about 0.003 and 0.005 (Fig. 4(b)); the quoted setting (n = 10, T = 250 ns) sits at the low end of the inset scan.

**Literature.** Initialization errors absorbed into readout correction bias corrected results [C-004].

**Alternatives.** A low ε arises whenever the tested reset matches the reference reset, however large the common residual.

**Standard practice.** Population measured against a calibration that does not use the protocol under test, with uncertainty; leakage to |2⟩ (P-13, P-15).

**Strongest reading.** The 10-round output agrees with the calibration-reset output to within a few times 10⁻³. With the raw P(1|0) = 0.66 % of Fig. 3(c) as a rough upper bound on p_ref, the absolute error is likely below about 1 %, if that reference used comparable settings (not stated).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4, Fig. 4, SM p.13; C-004
- **Would settle it:** QPT or population measurement calibrated independently of the reset (for example a long passive wait plus independently measured thermal population, or heralding), repeated with uncertainty.
- **Summary:** Readout correction calibrated after the same reset removes its residual population from ε.

### C-06: readout correction introduces no bias

**Claim (verbatim).** "Under these conditions, both sources of error are small, and the readout correction does not introduce a systematic bias into the reconstructed Pauli expectation values." (SM p.13)

**Internal evidence.** Asserted. Calculation: with assignment errors e0, e1 and common residual p, the calibration column for "0" reads e0(1−p) + (1−e1)p. Correcting a state of true population p' with it gives (p' − p)/(1 − 2p), not p'. The bias is about −p, which is the size of the quantity being reported.

**Literature.** The cited-by-the-paper readout-mitigation study reports that conflating initialization and measurement errors biases corrected values [C-004]; it stresses growth with qubit number, but the bias exists for one qubit.

**Alternatives.** Small errors make the bias small in absolute terms (≲ 1 %), not small against 0.0028.

**Standard practice.** As C-05 (P-13).

**Strongest reading.** The bias is of order p, below about 1 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM p.13 (the stated procedure); C-004
- **Would settle it:** Publish the assignment matrix and an independent bound on the residual population.
- **Summary:** The stated procedure biases ε by about the residual population it is meant to measure.

### C-07: F lies in [0,1] for any target with a zero eigenvalue

**Claim (verbatim).** "provided that the ideal process matrix χ possesses at least one zero eigenvalue. This condition is satisfied by any process that maps the qubit Hilbert space to a lower-dimensional subspace" (SM p.13)

**Internal evidence.** The proof considers only χ′ whose Bloch vector is collinear with χ's (r′ = k r). Calculation (this review), counterexample: take χ = amplitude damping with γ = 0.1 (two zero eigenvalues) and χ′ = the identity process; F = Tr(χχ′)/Tr(χ²) = 1.049 > 1. For the reset target itself the nonzero eigenvalues are equal (1/2, 1/2), so Tr(χχ′) ≤ 1/2 = Tr(χ²) holds for every χ′.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Restrict the statement to targets proportional to a projector.

**Strongest reading.** Eq. (4) is in [0,1] for the ideal reset used here.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Eqs. (S23)–(S34)
- **Would settle it:** A proof valid for non-collinear χ′, which the counterexample shows cannot exist for general targets.
- **Summary:** The general bound is false; it holds for the reset target.

### C-08: error settles with n; short T oscillates more

**Check.** Fig. 4(b) shows both: ε = 0.16 at n = 2, T = 100 ns, and all three curves near 0.003–0.005 at large n. "Error" here is relative to the calibration reset (C-05), which does not affect the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trends are plain in Fig. 4(b).

### C-09: excessively long T degrades the reset

**Claim (verbatim).** "an excessively long T exacerbates the cumulative thermal excitation over the entire RC, potentially degrading the reset performance." (pp.4–5)

**Internal evidence.** The inset of Fig. 4(b) rises slightly from its minimum near 250 ns to 500–1000 ns, by an amount comparable to the scatter of the large-n points. In the main panel T = 1000 ns gives the lowest single value (n = 12). No uncertainty is shown.

**Literature.** Not needed.

**Alternatives.** Scatter; drift during the scan.

**Standard practice.** Repeats with error bars and a model of reheating (P-2).

**Strongest reading.** Longer T gives no clear further gain beyond a few hundred ns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** A repeated T scan with error bars out to several µs.
- **Summary:** The rise is within the scatter and no mechanism test is shown.

### C-10: robust to pulse-parameter deviations

**Claim (verbatim).** "This reset protocol is robust to pulse parameter deviations, thereby relaxing calibration requirements." (Abstract)

**Internal evidence.** Fig. 4(c) tests one amplitude offset (ΔA = +0.001, about 6.6 MHz of detuning if 177 MHz separates A = −0.227 and −0.2, p.10; comparable to g/2π) and one duration offset (−2 ns), each one sign. With Δt = −2 ns, ε is 0.07 at n = 1 and stays above 0.01 up to about n = 9; the curve has two points at n = 6 (about 0.019 and 0.19). The T dependence is in Fig. 4(b). Errors are relative to the calibration reset (C-05). The extra error at n = 1 for Δt = −2 ns looks large beside the flat minimum of Fig. 3(b) (P1 about 0.02 at 55 ns); the paper does not address this.

**Literature.** Iterated swaps with a damped mode converge for a range of swap fractions, as expected.

**Alternatives.** None needed for the tested points.

**Standard practice.** A scan of A and t over both signs until the reset fails (P-7).

**Strongest reading.** At the two tested offsets, ε falls to about 0.01 or below for n ≥ 12, at the price of a longer reset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** A two-dimensional scan of ε over A and t at fixed n, giving the tolerance.
- **Summary:** Only one offset, of one sign, was tested for each parameter.

### C-11: no more than 2 µs gives 49 → 35 mK

**Claim (verbatim).** "A total of no more than 2 µs reset process reduces the effective temperature of the transmon qubit from 49 mK to 35 mK." (p.5)

**Internal evidence.** The settings of the Fig. 3(d) points are not given, so the duration cannot be checked. Fig. 3(c) used about 1.1 µs; the n = 10, T = 250 ns tomography takes 10 × (57 + 250) ns = 3.1 µs.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** List n, t, T for each reported number (P-9).

**Strongest reading.** Cannot be fixed from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4, p.5
- **Would settle it:** The n and T of each Fig. 3(d) point.
- **Summary:** The durations behind the 35 mK points are not stated.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-05, C-10
- Registry changes made in this phase: none
