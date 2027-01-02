# Phase 3: Group C

### C-01: Curie constant, single-TC sample

**Claim (verbatim).** "Combining the two approaches, one deduces C = (2.5 ± 0.3) 10-2 emu.Oe-1.cm-3, leading to a value of" µeff = (5.55 ± 0.35) µB (p.12)

**Internal evidence.** The red fit drawn in Fig. 4a was digitized: a CW form with θ free gives θ = 20.0 K (caption: 19.9 K) but C = 1.74×10^-2 if the axis factor is 10^-3, not the captioned 2.20×10^-2. With the printed 10^-5, C = 1.74×10^-4. Check of the method: the same digitization of Fig. 4b returns C1 = 5.07×10^-2 and C2 = 3.7×10^-3 (caption 5.1 and 0.37×10^-2). The other input, the Fig. S1a plateau, is 2.8×10^-2; the quoted 2.5 is a mean of two values that differ by 1.6 using the drawn fit. µeff: 1.74 → 4.6 µB; 2.27 (mean with 2.8) → 5.3; 2.8 → 5.9. n_Mn recomputed (3.89×10^21 cm^-3) and µeff from 2.5 (5.56 µB) are correct.

**Literature.** Standard CW analysis reports the temperature-independent term and checks it [C-007].

**Alternatives.** The axis or caption may be mislabelled, or a different fit may be plotted.

**Standard practice.** Report χ0, fit window and parameter covariance (P-19). θ itself is weakly fixed: θ = 0 with C = 2.3×10^-2 also lies within the scatter of the symbols.

**Strongest reading.** C lies roughly between 1.7 and 2.8×10^-2 (µeff 4.6–5.9 µB), provided the axis factor is 10^-3.

**Defence considered.** With the paper's own averaging the drawn fit gives 5.3 µB, inside the quoted 5.55 ± 0.35, and the second sample (p.13, Fig. 4b) carries the spin-state conclusion without this one. The captioned C still needs correcting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a and caption, Fig. S1a; digitization
- **Would settle it:** Deposit the χ(T) data and give the fit with χ0, axis units corrected.
- **Summary:** The plotted fit does not carry the captioned C, and the two inputs to the mean disagree.

### C-02: Curie constant, two-TC sample

**Claim (verbatim).** "One then deduces C = (6.0 ± 0.5) 10-2 emu.Oe-1.cm-3K-1" and µeff = (5.59 ± 0.22) µB (p.13)

**Internal evidence.** The digitized fit gives C1 + C2 = 5.4–5.5×10^-2, matching the text. The value 6.0 is the mean of this and a plateau value called an upper bound (6.5). Fit alone gives µeff ≈ 5.35 µB. Uncertainty omits n_Mn (EDS) and film volume. Units should be emu K Oe^-1 cm^-3.

**Literature.** As C-01 [C-007].

**Alternatives.** χ0 choice shifts the plateau.

**Standard practice.** Propagate composition and volume (P-4).

**Strongest reading.** µeff about 5.3–5.8 µB, with uncertainty larger than quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, p.13
- **Would settle it:** χ0, fit covariance and volume uncertainty.
- **Summary:** Fit reproduced; averaging with an upper bound and omitted uncertainties understate the error.

### C-03: Mn2+ high spin

**Claim (verbatim).** "a value close to the experimental ones, which confirms that the Mn ions are dominantly in the high spin state." (p.14)

**Internal evidence.** Quoted µeff 5.55 and 5.59 µB against 5.92 µB (Eq. 9 recomputed). From C-01 and C-02, analysis choices move µeff between 4.6 and 5.9 µB for sample 1 and 5.35–5.8 for sample 2, before a 5–10% composition uncertainty (half that in µeff).

**Literature.** Refs 8, 9 are cited for other spin states (not opened) [C-010][C-011]. Mn3+ (S = 2) gives 4.90 µB.

**Alternatives.** Mixed valence, or inactive (paired) Mn.

**Standard practice.** A valence-sensitive probe (XAS/XMCD at Mn L edges) would confirm the state.

**Strongest reading.** Moments of the size expected for local Mn moments, compatible with mostly Mn2+; not a confirmation.

**Defence considered.** The second sample (p.13) lies above the Mn3+ value on every analysis choice. But an equal Mn2+/Mn3+ mixture would give √((35+24)/2) = 5.43 µB, inside 5.35–5.8, so µeff cannot confirm "dominantly". The Conclusions' wording ("very good agreement", p.19) is the supported form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, S1; C-01
- **Would settle it:** Mn L-edge XAS on these films.
- **Summary:** Compatible with high-spin Mn2+, but the error band also reaches Mn3+ values for one sample.

### C-04: CW TC agrees with Hall TC

**Claim (verbatim).** "The TC values obtained from the CW law fits are very consistent with the ones deduced from the anomalous Hall resistance dependence in temperature." (p.13)

**Internal evidence.** No Hall data are shown or quoted for either SQUID sample; Fig. 1a is an unidentified film from ref 1. In Fig. 4b (fit from 130 K) the fitted TC1 is not determined: fixing θ1 anywhere from 0 to 35 K with θ2 = 97 K, or using one CW term with θ = 50 K, fits the digitized symbols equally well (rms within 2%).

**Literature.** Ref 1 reports agreement between Hall and magnetization for its samples [C-001].

**Alternatives.** The fit returns values near the expected ones if started or constrained there.

**Standard practice.** Hall TC of the same films, and fit uncertainty from covariance (P-20).

**Strongest reading.** The quoted θ values are consistent with the data, as are many others.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; digitization
- **Would settle it:** Rxy(T) of the two films and a joint fit with confidence regions.
- **Summary:** No Hall values for these films, and Fig. 4b does not fix TC1.

### C-05: High-temperature plateau of (χ−χ0)T

**Claim (verbatim).** "one observes a plateau at high temperature. For the two considered samples, this corresponds to CW constants" (p.24)

**Internal evidence.** Fig. S1a is flat at about 0.028 from 45 to 255 K. A CW law with θ = 19.9 K predicts (χ−χ0)T = CT/(T−θ), falling by about 35% from 50 to 250 K. A flat product means θ ≈ 0, so the χ0 used here differs from the Fig. 4a fit. Fig. S1b drifts and is not flat below 180 K. χ0 is not given.

**Literature.** CW analysis should state χ0 [C-007].

**Alternatives.** Plateau produced by the choice of χ0.

**Standard practice.** Report χ0 and show 1/(χ−χ0) (P-9).

**Strongest reading.** A plateau appears for a suitable χ0; it is not an independent determination of C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1, Fig. 4 caption
- **Would settle it:** Give χ0 for both panels and both analyses.
- **Summary:** The plateau depends on an unreported χ0 inconsistent with the quoted θ.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
