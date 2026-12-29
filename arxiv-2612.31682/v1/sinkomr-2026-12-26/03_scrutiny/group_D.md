# Group D: Diffusion kinetics

### D-01: Slope falls with anneal time

**Claim (verbatim).** "The magnitude of the fitted slope decreases with increasing annealing duration, consistent with progressive broadening of the oxygen depth profiles." (Sec. 3.2.3; Fig. 4b)

**Internal evidence.** In Fig. 4b the fit lines cover x² ≈ 800–2300 nm² at 12 h and 9000–34000 nm² at 48 and 96 h. Constant D requires slope ∝ 1/t. Read from the lines: −2.7e-4, −1.06e-4, −6.8e-5 nm⁻² at 12, 48, 96 h, giving D = 2.1, 1.4, 1.1e-16 cm²/s, a factor of two drift while t rises eightfold. For the Pt film digitized from Fig. S9a, fits over equal windows give D(24 h)/D(96 h) = 3 to 6, that is, nearly the same slope at 24 and 96 h. The 24 h curve there is one of the disputed ones (C-05); taking the Fig. 3d Pt curve instead, the ratio is still about 3.5.

**Literature.** Eq. (1) is the Gaussian form; no source needed for the scaling.

**Alternatives.** Window selection; changing surface supply; a tail not produced by diffusion.

**Standard practice.** Global fit of all durations with one D (P-26).

**Strongest reading.** The 48–96 h lines in Fig. 4b are shallower at longer time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Table S4; Fig. S9a
- **Would settle it:** One window-independent D that reproduces the profiles at all durations.
- **Summary:** The fitted depths differ between durations and the coefficient is not time independent.

### D-02: Grain-boundary diffusion coefficients

**Claim (verbatim).** "we find diffusion coefficients of approximately 10-17 to 10-15 cm2/s" (Abstract; Fig. 4e; Tables S3–S5)

**Internal evidence.** The means recompute from Tables S3–S5, and refits of digitized profiles in deep windows give the same order. But ln I against x² is curved everywhere: the tails are close to straight on log-log axes, I ∝ x^-n with n ≈ 0.7–1.4. For such a tail the local slope is −n/(2x²), so D = x²/(2nt) grows as the square of the fit depth. Example, 38% film, 773 K, 24 h (Fig. S10a): 3.5e-17 (15–35 nm), 1.4e-16 (35–70), 4.0e-16 (80–150). The windows used differ between films (about 15–34 nm for the 31% film, about 50–210 nm, mostly beyond 80 nm, for the 38% and Pt films) and no selection rule is given. Eq. (1) is the solution for a fixed quantity of diffusant; an air- or oxide-fed surface is closer to a constant source (erfc). The Type-C condition is assumed, not tested. Table S3–S5 do not say what the three values are.

**Literature.** Harrison's paper was not opened [C-010]. Mishin et al. review how profiles are interpreted in B and C regimes [C-009, abstract only].

**Alternatives.** Profiling artefacts (B-02); roughness; a spread of fast paths; surface-supply changes.

**Standard practice.** A demonstrated linear region, stated window, time-independent D, and a fit to the appropriate solution (P-24 to P-27).

**Reply considered.** Refits in most windows also land between about 1e-17 and 1e-15, so the quoted range might stand as an order of magnitude. It recurs because x²/(2nt) is evaluated at depths of 15–200 nm and times of one to four days; it does not fix a value for any film or temperature.

**Strongest reading.** The deep tails can be described locally by slopes; no diffusion coefficient of grain boundaries is established. The paper calls the values apparent, which does not cover a dependence of more than tenfold on window.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, S9, S10a, S12; Eq. (1)
- **Would settle it:** Refit every profile over identical windows and several alternatives, and show D independent of window and time.
- **Summary:** The fitted number follows the depth window chosen, so it is not shown to be a diffusivity.

### D-03: Activation energies

**Claim (verbatim).** "and activation energies of 0.04 to 0.11 eV." (Abstract; Table 1; Fig. 4f)

**Internal evidence.** Arrhenius fits to the tabulated means reproduce 0.04, 0.06, 0.11 eV, with standard errors 0.018, 0.015, 0.025 eV (three points, one degree of freedom). Refitting the 38% profiles (Fig. S9b, 48 h) over one window at all temperatures gives, at 373/573/773 K: 35–70 nm: 1.2e-16, 6.9e-17, 6.5e-17; 80–150 nm: 2.1e-16, 2.0e-16, 2.1e-16 cm²/s. The tail rises in amplitude with temperature while its slope does not flatten as an activated D requires, so no activation energy follows from the slopes. This equal-window test is possible only for the 38% film: the 31% tails are near the noise and the Pt temperature series is not plotted as profiles. The reported D0, 5e-17 to 5e-15 cm²/s, is far below the a²ν ≈ (0.3 nm)² × 1e13 s⁻¹ ≈ 1e-2 cm²/s scale of thermally activated hopping (order of magnitude, from general knowledge).

**Literature.** No source needed for the refit.

**Alternatives.** Window choice producing the trend; incorporation amplitude, not mobility, changing with temperature.

**Standard practice.** Equal windows, more than three temperatures, replicates (P-10).

**Strongest reading.** Oxygen signal in the tail increases on annealing hotter; a mobility activation energy is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Tables S3–S6; Figs. 3b, S9b
- **Would settle it:** Arrhenius analysis from window- and time-independent D at four or more temperatures.
- **Summary:** Over equal depth windows the 38% film's apparent D does not rise with temperature.

### D-04: Higher Sc, larger D

**Claim (verbatim).** "Films with higher Sc contents exhibit larger diffusivities." (Abstract; Sec. 3.2.3)

**Internal evidence.** Reported at 773 K: 3.3e-16 (38%) vs 3.0e-17 (31%), a factor 11. The 31% fits sit near x² ≈ 700 nm², the 38% fits near 17000 nm²; D ∝ x² alone predicts a factor of order 20. Refit over equal windows, Fig. S10a (24 h): 15–35 nm: 3.5e-17 vs 3.4e-17; 35–70 nm: 1.4e-16 vs 1.1e-16. Figs. S9b and 3b (48 h): 1.8e-17 vs 1.5e-17; 6.5e-17 vs 5.2e-17.

**Literature.** No source needed.

**Alternatives.** Window selection explains the reported ratio. The 38% film does carry about ten times more deep signal, which could reflect incorporation, matrix yield, thickness or microstructure.

**Standard practice.** Equal analysis of both films; matrix-effect calibration (P-22, P-25).

**Strongest reading.** The 38% film holds more deep oxygen signal than the 31% film in these profiles; a larger diffusivity is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. S10a, S9b, 3b, 4b, S12
- **Would settle it:** Identical-window or full-profile fits on films of equal thickness.
- **Summary:** Over equal windows 31% and 38% films give the same apparent D within 30%.

### D-05: Pt template, larger D

**Claim (verbatim).** "At similar Sc contents, a film grown on Pt (111) also exhibits larger values than one from on GaN (002)" (Abstract; Fig. 4d,e)

**Internal evidence.** Fig. 4d shows a shallower Pt line, fitted at x² 15000–43000 against 7000–19000 nm² for GaN. Over equal windows on the Fig. 3d curves (773 K, 24 h) GaN gives the larger value: 5.8e-17 vs 3.5e-17 (15–35 nm), 2.3e-16 vs 1.4e-16 (35–70). Using the Fig. S9a Pt curve against the Fig. S10a GaN curve over 100–180 nm gives 5e-16 vs 4.4–4.9e-16. Fig. 4c's line for the same Pt condition is steeper than Fig. 4d's (D ≈ 5e-16 vs 9e-16).

**Literature.** No source needed.

**Alternatives.** Window selection; mislabelled profiles (C-05); thickness (300 vs 200 nm), which the paper states.

**Standard practice.** Replicates and equal windows (P-18, P-25).

**Strongest reading.** A difference of template effect on D is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02, C-05
- **Basis:** paper: Figs. 3c, 3d, 4c, 4d, S9a, S10a
- **Would settle it:** Equal-thickness films, replicated profiles, one analysis.
- **Summary:** The ratio depends on window and on which of the conflicting curves is used.

### D-06: Compensation by pre-factor

**Claim (verbatim).** "The larger diffusivity of this sample (despite its higher temperature dependence) is balanced by a larger fitted pre-exponential factor" (Sec. 3.2.3; Table S6)

**Internal evidence.** Table S6 gives D0 rising with Q. Both come from one two-parameter fit to three points.

**Literature.** No source needed.

**Alternatives.** Fit-parameter correlation.

**Standard practice.** Uncertainty on D0 and its covariance with Q (P-4).

**Strongest reading.** The arithmetic of Eq. (2) holds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Table S6
- **Would settle it:** As for D-03.
- **Summary:** Q and D0 are two parameters of the same three window-dependent points.

### D-07: Stated limit of the Type-C motivation

**Check.** The MOCVD film is a different material state, so it cannot fix the lattice diffusivity of the PVD films; the paper says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.3
- **Summary:** A correctly stated limitation.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
