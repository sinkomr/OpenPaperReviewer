# Group C: Literature benchmark

### C-01: 145 curves

**Check.** The repository document draws each curve with its source figure and sensor parameters; digitization accuracy is not quantified, and 34 curves were excluded by a stated rule (gaps or undecayed Δf).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Curves and provenance are listed; the digitization itself cannot be checked here.

### C-02: direct forces miss their own data

**Claim (verbatim).** "when fed into the virtual FM-AFM, the direct forces miss the curves they were computed from by a median of 3.64, 3.64 and 1.15 times the noise level" (p. 4)

**Internal evidence.** Parsing the Sader-Jarvis closure values printed under Figs. R5-R149 (145 curves) gives a direct median of 3.64σ, as stated. Matrix values are not listed per curve.

**Literature.** None needed.

**Alternatives.** The misfit includes model and digitization effects; the claim is only about the misfit.

**Standard practice.** Met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The SJ median is reproduced from the per-curve captions.

### C-03: iterated forces reproduce the data in every class

**Claim (verbatim).** "After iteration, the three techniques agree to 0.38 pN and reproduce the data to within the noise (0.84, 0.84 and 0.77 times the noise level; Fig. 1a and Supplementary Fig. 8b,c), in every class of interaction" (p. 4)

**Internal evidence.** The numbers are medians. From the captions of Figs. R5-R149 (SJ, iterated): median 0.84σ (reproduced), but 51 of 145 curves stay above 1σ, 22 above 1.5σ and 11 above 3σ, the largest at 25.8σ (curves of Figs. R131 and R130: 25.8σ and 17.9σ). The spread of the three minima has a median of 0.38 pN (reproduced), with 21 curves above 5 pN and a maximum of 240 pN. SI Table 3 gives a class median of 1.13σ for SJ in liquid, so "in every class" fails for SJ there.

**Literature.** None needed.

**Alternatives.** Some excess can come from the noise estimate of digitized curves (third differences on resampled data); curves at 6-26σ are not explained by that. The SI says most curves where iteration did not help have noise larger than the technique differences; that does not cover residuals far above noise.

**Standard practice.** Report the distribution and the number of non-converged curves with the median (P-18).

**Strongest reading.** In the median, iteration brings the three techniques to 0.38 pN agreement and a sub-noise residual; about one curve in three keeps an SJ residual above the noise estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: repository Figs. R5-R149 captions; SI Table 3
- **Would settle it:** a table of closure, spread and convergence status per curve, with the causes of the large residuals.
- **Summary:** True of medians; 51 of 145 curves remain above the noise level.

### C-04: formula dependence removed, results comparable across groups

**Claim (verbatim).** "This removes the formula dependence that impedes the repeatability and reproducibility of quantitative materials characterization by force measurements, so forces measured by different groups, with different sensors and amplitudes, can be compared within their calibration and tested against theory." (p. 4)

**Internal evidence.** The median spread falls about 22-fold and decreases in 137 of 145 curves. It does not vanish: 21 curves keep more than 5 pN, 3 more than 50 pN, up to 240 pN, and 8 did not improve. No pair of independent measurements of one system is compared before and after. The paper lists calibration, background subtraction (20-40% effect), tip relaxation and tilt as untouched by iteration (SI Note 5.6).

**Literature.** Formula error depends on amplitude, strength and distance [C-008].

**Alternatives.** Differences between laboratories may be dominated by tips, background and calibration.

**Standard practice.** A cross-comparison of the same system from independent sensors or amplitudes (P-11, P-22).

**Strongest reading.** Iteration removes most of the formula dependence for most curves; comparability across groups is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: repository R3 captions; SI Note 5.6
- **Would settle it:** iterated forces for one well-defined system measured with different amplitudes and sensors, with a calibration budget.
- **Summary:** Formula spread is reduced, not removed, and cross-group comparability is untested.

### C-05: correction is not a fit to noise

**Claim (verbatim).** "The correction is therefore systematic, not a fit to noise: it is 20.5 times larger than the remaining disagreement between the iterated techniques" (SI p. S30)

**Internal evidence.** Agreement among three loops that share data, smoother and forward model does not measure how much noise each has absorbed. SI Note 5.5 shows iterated forces worse than direct ones at SNR 50 without smoothing and, for the matrix method, with smoothing.

**Literature.** None needed.

**Alternatives.** Common noise fitting by all three loops.

**Standard practice.** Test on repeated measurements; this is done for the lab data (D-02).

**Strongest reading.** The correction is much larger than the technique disagreement, and on repeated lab approaches it is reproducible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Notes 5.2, 5.5
- **Would settle it:** noise-replica statistics of the correction for the benchmark curves.
- **Summary:** Technique agreement does not by itself exclude noise fitting.

### C-06: literature values missed by up to 7%

**Claim (verbatim).** "We show that the iterated force misses force values reported in the literature by up to 7% (repository document; Supplementary Note 5.7)." (p. 4)

**Internal evidence.** SI Note 5.7 only says where per-curve and per-experiment results are tabulated. A text search of the SI and the repository document found no comparison of an iterated force with a published force value, and no 7% figure. The per-curve captions give spreads and closure residuals, not reported forces.

**Literature.** Not applicable.

**Alternatives.** The comparison may be readable by eye from the source publications; it is not presented.

**Standard practice.** A table of published value, iterated value and difference for each curve (P-12).

**Strongest reading.** None from the material supplied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Note 5.7; repository document
- **Would settle it:** the table of reported and iterated values behind the 7%.
- **Summary:** The cited places contain no such comparison.

### C-07: Fe adatom chemisorption minimum

**Claim (verbatim).** "at the published sensor parameters, SJ would deepen the −363 pN chemisorption minimum of a CO tip over an Fe adatom by an estimated 21.8 pN at 50 pm" (p. 4)

**Internal evidence.** Fig. R227 gives an SJ error of 21.8 pN for the emulation at A = 50 pm. The errors of the companion emulations are 7.03 pN (10 pm), 30.4 pN (30 pm) and 0.44 pN (100 pm), and the direct matrix error at 50 pm is 0.58 pN. The captions give unsigned errors, so "deepen" cannot be checked; SI Note 5.2 says SJ mostly underestimates attraction.

**Literature.** The -363 and -8 pN values are attributed to [C-003], whose text could not be opened.

**Alternatives.** Not applicable: this is an emulation, not a reanalysis of the measured curve.

**Standard practice.** State the sign, the amplitude actually used in the source and the matrix error beside the SJ error (P-27).

**Strongest reading.** An emulated Fe-adatom double well gives an SJ error of up to about 30 pN depending on amplitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: repository Figs. R225-R228
- **Would settle it:** the signed error and the amplitude used in the source experiment.
- **Summary:** Magnitude is emulated; sign is not shown and the matrix method already errs by under 1 pN.

### C-08: liquid errors

**Claim (verbatim).** "the median SJ error of the emulated force minima falls from 13.0 to 0.025 pN" (p. 4)

**Internal evidence.** These are the noise-free values (SI Note 5.3). The main-text sentence does not say so; with noise the overall median total error falls only from 9.15 to 3.64 pN. The same paragraph says that the iteration removes the formula bias, not the noise.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Label noise-free values.

**Strongest reading.** Without noise, the median error falls as stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 5.3
- **Would settle it:** the liquid-class median with noise.
- **Summary:** Noise-free numbers quoted without saying so.

### C-09: emulations calibrate the measured correction

**Claim (verbatim).** "Where the true force is known, a correction of this size is a removed error. For 136 results from the published literature, emulated with an exact-orbit simulator" (p. 4)

**Internal evidence.** Relative corrections agree for SJ (0.017 against 0.016, P = 0.88) but not for the matrix method (0.0042 against 0.003, P = 0.0027). A similar size does not show that the correction on a measured curve has the right sign or value, and with noise the matrix total error fell in only 63 of 136 emulations.

**Literature.** None needed.

**Alternatives.** Real data contain effects absent from emulation (amplitude transients, background, tip relaxation).

**Standard practice.** A measured case with an independently known force (P-11).

**Strongest reading.** For noise-free emulations the correction removes error; it is plausible for SJ on measured data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 5.3, Figs. 9, 11
- **Would settle it:** an independent check of force on measured data.
- **Summary:** Size agreement is not proof of error removal on real data.

### C-10: magnetic exchange

**Check.** SI Table 3 gives a 0.27 pN class median (5 curves) and 1.06σ direct closure; [C-004] reports a 5.4 pN spin contrast on NiO(001); 0.27/5.4 = 0.05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Numbers match the table and the source.

### C-11: hydration oscillations

**Check.** [C-005] reports oscillations each with a range of about 100 pN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the source.

### C-12: independent simulator

**Claim (verbatim).** "The frequency shifts were computed with an exact-orbit simulator of an ideal constant-amplitude FM-AFM loop that is independent of our software" (p. 9)

**Internal evidence.** The simulator is not described beyond this sentence and SI Note 5.1, and no code is supplied.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Describe or release the simulator (P-2, P-26).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** the simulator's equations and code.
- **Summary:** The simulator is neither described in detail nor supplied.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
