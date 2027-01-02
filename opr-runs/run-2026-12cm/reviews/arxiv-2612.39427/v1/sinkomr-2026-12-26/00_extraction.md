# Phase 0: Extraction

## 1. Bibliographic header

- Title: Self-consistent measurement of nanoscale interaction forces
- Authors as printed: Omur E. Dagdeviren, Nuray Basaran, Bugrahan Guner
- Server: arXiv, cond-mat.mtrl-sci; identifier arXiv:2612.39427v1 (submitted 2026-12-21); publicly available
- Extent: main text pp. 1-12, Supplementary Information (SI) pp. 13-90, "repository document" (benchmark outputs and software documentation) pp. 91-272
- Notices: none found on the abstract page (https://arxiv.org/abs/2612.39427v1).
- Text addressed to a reviewer or AI system: none found. The Methods disclose LLM use for polishing text and code.

## 2. Abstract (verbatim, arXiv listing; the PDF's is the same)

"Frequency-modulation atomic force microscopy aims to measure forces with piconewton resolution, but the formulas that convert frequency shifts into forces are approximate. Used as correctors in an iteration closed by a virtual microscope, the Sader-Jarvis, hybrid, and matrix inversions converge to one force that reproduces the data to the noise level. Across emulated published work, experiments, and models, self-consistency improves by orders of magnitude, advancing quantitative force measurements from chemistry to condensed matter physics."

## 3. Figures, tables, equations

- Eq. (1), p. 1: first-order frequency shift. Eq. (2), p. 2: defect-correction update F(n+1) = F(n) + α{M[Δf_t] − M[G(F(n))]}.
- Fig. 1, p. 3: a, triangulene approach (A = 341 pm, k = 2,000 N/m), closure vs iteration, σ = 32 mHz; b, loop; c, direct and iterated forces, minimum −5.38 → −5.53 nN at d* 136 → 142 pm; d, change of F_min over 145 curves; e, spread of F_min, smaller in 137/145.
- Fig. 2, p. 6: synthetic tests (soft cantilever, step, DMT benchmark, kink, qPlus).
- SI Figs. 1-21: model and algorithm, benchmark (8-13), synthetic tests (14-21).
- SI Table 3, p. 44: class medians; liquid class SJ closure 5.18 → 1.13σ.
- SI Table 5, p. 54: force error r.m.s. direct → iterated; step: SJ 125 → 7.88, matrix 5.22 → 7.87 pN; kink matrix 4.43 → 0.944; DMT matrix 15.6 → 1.06.
- SI Table 6, p. 70: ten triangulene approaches; iterated closure 0.08-0.93σ; A = 568 pm (1-7), 341 pm (8-10).
- SI Fig. 22, p. 64: W tip on Au(111). SI Figs. 23-24, pp. 66-68: CO tip approach and retract.
- SI Fig. 25, p. 72; SI Fig. 26, p. 74: triangulene. Fig. 26b inset: amplitude falls from ≈ 341 pm to 229 pm at the closest point; read from the inset (1200 dpi, Phase 7), it starts to fall below d ≈ 0.45 nm and is ≈ 295 pm at d = 0.09 nm and ≈ 310 pm at 0.18 nm (±10 pm).
- SI Figs. 27-28: amplitude-error propagation. SI Fig. 29 and Table 8, pp. 87-88: kinked force laws, noise-free, first-order forward model that generated the data.
- Repository document: Figs. R1-R4 (diagnostics; interval coverage, p. 99), R5-R183 (every measured curve with "spread of the three force minima" and "Sader-Jarvis closure"), R184 onward (every emulation).

## 4. Methods (pp. 8-10, SI)

- Direct methods: Sader-Jarvis (SJ) by product integration; hybrid; matrix (grid step ≤ 1 pm). Forward model: damped oscillator, ideal PLL and amplitude controller, RK4; Anderson mixing (memory 5); step halving; stop rules (tolerance max(1e-5 rms Δf, 0.1σ), gain < 0.1%, or < 2% below σ, max 20 iterations).
- Noise: σ from second differences (lab data) or third differences (benchmark); adaptive Savitzky-Golay target.
- Samples as listed: p. 9 "131 frequency-shift curves ... from the figures of 48 publications ... and 14 raw curves recorded in our laboratory on Au(111)"; "136 experiments from the published literature were emulated". p. 10: "Three data sets": W tip approaches (8 at 3.63 nm, 4 at 7.27 nm), one CO-tip ramp (approach, retract), ten triangulene approaches (7 at 568 pm, 3 at 341 pm). The 14 benchmark lab curves are the W-tip and CO-tip curves; triangulene curves are not in the benchmark.
- Instrument: Scienta Omicron Infinity, about 9 K, qPlus f0 ≈ 23.3 kHz, nominal k = 2,000 N/m; amplitude from calibrated channel (0.88 mV/Å).
- Unstated: how k and the amplitude were calibrated and with what uncertainty; tip-characterization and molecule-identification data for the triangulene runs; number of independent tips or molecules; digitization uncertainty.

## 5. Supplementary material

SI and repository document are included in the PDF. Not supplied: source code, raw data (see 6).

## 6. Data and code availability

"... are available at [repository and DOI to be added]" and code "at [repository and DOI to be added] under [licence]." (p. 11): placeholders.

## 7. Headline claims

B-01 (tier 2), B-04 (2), C-02 (1), C-03 (2), C-04 (3), E-03 (3), E-05 (2), E-06 (3), E-07 (3); texts and locations in 02_claims_registry.md.

## 8. Open questions

- Q-1 (pp. 4, 42): Do the measured curves reproduce "to within the noise" curve by curve, or only in the median?
- Q-2 (p. 74): What does the 33% amplitude fall do to the triangulene forces reconstructed with constant amplitude?
- Q-3 (p. 4): Where are the literature force values that the iterated force "misses ... by up to 7%"?
- Q-4 (p. 4): Is the 21.8 pN at 50 pm a deepening or a reduction of the attraction?
- Q-5 (pp. 7, 85-88): Does the ill-posedness conclusion hold with noise and a forward model that did not generate the data?
- Q-6 (p. 11): Where are data and code?
- Q-7 (p. 10, 99): Do the "95% intervals" cover 95%?
- Q-8 (p. 54): Why is the iterated matrix force worse than the direct one for the step?
- Q-9 (p. 5): What does the clause "which repeated measurements on the same spot imply" mean?
