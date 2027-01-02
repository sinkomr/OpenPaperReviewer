# Phase 3: Group E, Quantitative analysis and finite-resistance states

### E-01: TBKT of SCL1

**Check.** The dashed guide has a log–log slope of 2.05 in dV/dI (measured from the 300 dpi panel), as V ∝ I³ requires, and R(T) falls around 0.1 K. SCL1 does not reach zero resistance, so this is an estimate without uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j,k
- **Summary:** The V ∝ I³ guide and R(T) agree with about 0.11 K.

### E-02: Coherence length of SC B3

**Claim (verbatim).** "For SC B3 at B|| = 1 T, ξGL(T=0K) is approximately 160 nm" (Results, p. 8; Fig. 5b)

**Internal evidence.** Fig. 5b gives 160 nm, and its line (zero-temperature intercept about 13 mT) reproduces it: ξ = (Φ0/2πB)^1/2 = 158 nm. In Fig. 5c the point with the SC B3 symbol and colour lies near 255 nm, at |n| ≈ 7.7×10^12 cm^-2. The filling of SC B3 in Fig. 4j (ν ≈ −3.7) corresponds to |n| ≈ 4.2×10^12 cm^-2, so the abscissa disagrees as well. Either the figure's point or legend is wrong, or it is a different position that is not identified.

**Literature.** None needed.

**Alternatives.** A second position in the B3 region; the paper does not say so.

**Standard practice.** P-3.

**Strongest reading.** The fit shown in Fig. 5b gives about 160 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b against Fig. 5c
- **Would settle it:** The fit values behind Fig. 5c.
- **Summary:** Fig. 5c plots SC B3 near 255 nm, not 160 nm.

### E-03: Two orders of magnitude

**Claim (verbatim).** "Comparing with the average inter-carrier distance, coherence lengths for most regions are substantially larger, in some cases by more than two orders of magnitude." (Results, p. 8; Fig. 5c)

**Internal evidence.** With d = |n|^-1/2 and |n| in 10^12 cm^-2, d = 10 nm/√|n|. Reading Fig. 5c: B3 255 nm/3.6 nm ≈ 70; B2 270/4.8 ≈ 56; B4 225/5.4 ≈ 42; B6 290/10 ≈ 29; B5 250/11 ≈ 23. No ratio reaches 100. 'Substantially larger' is correct.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-4.

**Strongest reading.** Coherence lengths exceed the carrier spacing by up to about 70 times.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Tabulated ξ and n for each point.
- **Summary:** The largest ratio in Fig. 5c is about 70, under two orders of magnitude.

### E-04: Weak-coupling pairing

**Check.** Ratios of about 7 to 70 are well above one. [C-009] uses the same kind of argument (kFξ ≫ 1); in [C-006] no matching statement was found by text search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; C-009
- **Summary:** ξ much larger than the carrier spacing places the states on the BCS side; hedged.

### E-05: Finite resistance is not inhomogeneity

**Claim (verbatim).** "This robustness suggests that the observed finite resistance is unlikely to be primarily associated with sample inhomogeneity." (Methods, finite resistance; ED Fig. 10)

**Internal evidence.** In ED Fig. 10e the zero-bias dV/dI of two adjacent segments is about 20 and 45 Ω (ν = −3.46), 6 and 22 Ω (ν = −3.32) and 2 and 12 Ω (ν = −3.35). The normal values differ by a smaller factor (about 35–55 against 60–85 Ω), so geometry alone does not account for it. Panels f and g, the other configurations, show only negative bias, with features much weaker than in c and d. Similar nonlinear features in several configurations show that the state is seen in more than one place, not that its residual resistance is intrinsic.

**Literature.** The cited study [C-008] treats spatial inhomogeneity and filtering as alternative causes to be tested for anomalous-metal behaviour.

**Alternatives.** Percolative or partly superconducting sample: fits a segment-dependent residual. Not excluded.

**Standard practice.** P-9, P-19. The paper says it cannot exclude that some SCL states would reach zero at lower temperature; that caveat does not address inhomogeneity.

**Strongest reading.** The nonlinear features recur across neighbouring contact pairs; their residual resistance varies from pair to pair.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 10c–g
- **Would settle it:** Residual resistance of the same state on several segments, normalized by each segment's normal-state value, with several current paths, ideally with local imaging.
- **Summary:** Adjacent voltage pairs give residual resistances that differ by factors of two or more.

### E-06: No moiré-scale granular network

**Check.** [C-004] gives a critical puddle radius Rc ∼ ξ for isolated puddles. With λ ≈ 10–12 nm ≪ ξ, single-cell puddles are excluded on this argument. It does not address disorder on scales of ξ or larger.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; C-004
- **Summary:** A puddle much smaller than ξ cannot hold its own order parameter.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
