# Group F: Scope, limits and significance

### F-01: The diagnostics identify the spectra that require a multi-component analysis, without assuming a mechanism

**Claim (verbatim).** "The diagnostics thus identify the spectra that require a multi-component analysis without assuming an emission mechanism." (Abstract, p. 1; Conclusions, p. 9)

**Internal evidence.** What the paper shows: the moving-median DW rule flags PL, PH and NH, and the two-component fit improves PL (ΔAIC 56, median 53). Four gaps stand between that and the claim as written. (1) "Require": the better fit of a five-parameter model over a three-parameter one shows the single power law is inadequate (D-04); it does not show that a multi-component model is needed, because no alternative of equal flexibility with a single origin (free exponent with a broadened onset, a threshold distribution, a threshold drifting during the scan) is tried. (2) Sensitivity: for NL the rule is silent, but the paper's own two-component ΔAIC exceeds 10 in 27 of 60 spectra (C-05), and no synthetic test gives the detection power. (3) Specificity: nothing excludes serial structure from drift during an 8-minute scan (Table S3: PL's Φ falls by about 0.36 eV after one scan); the Au control does not have this. (4) "Without assuming an emission mechanism": the P × Δn criterion is derived from the spacing of Kane's exponents (A-07; "For material systems with a different spacing of exponents, the criterion is derived from that spacing"), and the confirmation fit fixes the exponents at 1 and 2.5 from Gobeli and Allen. These are the mechanism-level assumptions of the paper itself, even though the DW flag does not use them. Further, PH and NH are flagged by DW in most spectra, so for three of the four samples the single power law is flagged, as is expected for Si, and no two-component fit is shown for two of them (C-07).

**Literature.** C-001, C-002 (recall only, metadata).

**Alternatives.** As above.

**Standard practice.** A detection claim for a flag is normally supported by a known-answer set and by a different measurement or model class (P-6, P-8, P-13, P-14).

**Phase 7 defence check.** The authors can reply that Table 1 defines "multi-component analysis" as the action attached to a DW flag, that Sec. 5 (p. 8) says the framework "does not identify the origin of the components", and that the same section concedes that "a weak overlap of components may not lower the moving median". These answer the "mechanism" and part of the sensitivity points, but not the abstract's and Conclusions' wording that the diagnostics "identify the spectra that require" a multi-component analysis: the only confirmation is one spectrum of one sample (D-04), NL spectra the rule leaves unflagged have a two-component ΔAIC above 10 in 27 of 60 (S4.3, p. 22), and the drift alternative is not excluded. A narrower claim (the rule flags spectra where a stationary single power law is inadequate, as in PL) stands, so Major is kept.

**Strongest reading.** The DW moving-median rule flags spectra for which a stationary single power law is inadequate, and the two-component fit gives one example in which a richer model fits much better. It is not shown that these are the spectra that "require" a multi-component analysis, that the rule catches them (NL), or that the flag is independent of the mechanism and of acquisition drift.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 4.2; Sec. 4.3; S4.3; S6; Sec. 2.2
- **Would settle it:** a known-answer test with synthetic spectra of single and two-component origin at the measured noise, and a comparison with an equal-complexity single-origin model.
- **Summary:** the rule flags misfit; detection of what "requires" multiple components, sensitivity and mechanism-independence are not shown.

### F-02: A single goodness-of-fit value would not have distinguished the cases

**Check.** Table 2: PL NMAE 4.5 % equals Au's 4.5 %, PL RMR 1.34 is below both Au and NL, PL ΔR² 0.044 is within 5 % of Au's 0.042. An R²-type measure of the size of residuals would not separate PL from noisy Au. The text says "only DW, together with the increase in P × Δn, indicated the mismatch"; ΔR² trend also rises (0.038 → 0.050) in Fig. 3, as the paper notes in Sec. 4.2, and is declared auxiliary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table 2 supports the statement for size-of-residual metrics.

### F-03: Background simulation

**Claim (verbatim).** "simulated spectra with Ybg = 2 showed an apparent increase in n of 0.02–0.05, which is small compared with the spacing of 0.5 and with the changes of 0.1–0.3 observed in the series" (Sec. 5, p. 8)

**Internal evidence.** The simulation is not shown or described (no model, no number of spectra, no yield scale). Without the yield scale the effect of Ybg = 2 counts per second cannot be judged: PL's yield reaches about 1200 and Au's about the same scale per Fig. 4 and S4, so a background of 2 is small against the signal, which makes a 0.02–0.05 effect plausible. This is plausibility only.

**Literature.** none.

**Alternatives.** none to judge.

**Standard practice.** Show or describe a simulation that supports a stated numerical effect (P-10, P-11).

**Strongest reading.** Cannot be checked as presented.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** none
- **Basis:** paper: Sec. 5
- **Would settle it:** the simulation setup and results, in the SM.
- **Summary:** a stated simulation result, not shown.

### F-04: AC-series background of a few counts per second

**Claim (verbatim).** "The RIKEN KEIKI AC series keeps Ybg at a few counts per second over the measurement range [15]" (Sec. 5, p. 8)

**Internal evidence.** Cited to [15], a program for extracting metadata from instrument files (C-010). The record exists; the paper itself could not be opened in this run (publisher host not reachable), so whether it states the background level is unknown. The Si series baseline points are consistent with a small background in Figs. 2 and 4 (yields near zero below threshold on a scale of hundreds).

**Literature.** C-010, metadata only.

**Alternatives.** none.

**Standard practice.** A cited instrument specification should be traceable (P-5).

**Strongest reading.** Cannot be judged from the source.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** none
- **Basis:** paper: Sec. 5; C-010
- **Would settle it:** the text of [15] or the instrument specification.
- **Summary:** cited source not read; baseline in the figures looks small.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
