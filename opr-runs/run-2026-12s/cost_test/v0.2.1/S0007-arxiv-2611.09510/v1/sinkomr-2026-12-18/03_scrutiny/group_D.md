# Group D: WAL-like cusp (80–90 K) and controls

### D-01: HLN describes 82–90 K

**Check.** Fig. 2f (82 K) and 2g (90 K) show the HLN curve following the data over ±0.8 T with two free parameters (α′, ℓφ); the residual at 82 K is at most about 0.05 µS against 2.6 µS (Fig. S6). Only two of the temperatures in "90–82 K" are shown. The fit window stops at ±0.8 T although data run to about ±1 T in Fig. 2f and ±1.5 T in Fig. S6a (P-10). The −B² alternative has one parameter. As a description the claim holds; physical meaning is judged in D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a two-parameter HLN form describes the 82 and 90 K traces within ±0.8 T

### D-02: α′ values

**Check.** The printed values in Fig. 2e–g are 3.76 (80 K), 0.85 (82 K) and 0.15 (90 K), as quoted. The text cites "Fig. 2(e)" for the 82 and 90 K values, which are in 2f and 2g. As printed, Eq. 9 has a leading minus and a bracket ln x − ψ(1/2 + x) that is negative for all x > 0 (−2.69 at x = 0.01, −0.036 at x = 1; calculation), so a positive α′ gives a positive ΔG while the data are negative. The sign convention is not stated (Q-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the quoted values are in the figure; the sign convention of Eq. 9 and the panel letter need correcting

### D-03: consistent with WAL-dominated transport

**Internal evidence.** (i) α′ falls from 0.85 to 0.15 in 8 K and ℓφ rises from 27.5 to 34.8 nm as T rises (Fig. 2f–g); dephasing makes ℓφ fall with T. (ii) 90 K is T/Tc = 1.35, within the range where Bi-2212 fluctuation signatures are reported: Nernst onset about 30 K above Tc at optimal doping (C-006), diamagnetism onset 1.4 Tc (C-008); both favour phase over Gaussian fluctuations. No SF form is fitted at 82 or 90 K, and Eq. 8 (SF plus WAL) is never fitted (P-24, P-26). (iii) For B18 the SF form fits 90, 95 and 100 K (T/Tc 1.18–1.31, Fig. S2b–d) while B08D's 82–90 K (T/Tc 1.23–1.35) is assigned to WAL: the same cusp at the same T/Tc gets two mechanisms by choice of fit function. (iv) The paper's introduction argues that a persistent cusp "is therefore more naturally understood" as SF (p. 2). (v) ℓφ at 82–90 K (27.5–34.8 nm) is about the 35 nm thickness, where the 2D HLN form stops being appropriate (criterion ℓφ ≫ thickness, p. 4). (vi) ΔG is only 6e-4 of the normal conductance and no parallel-field or tilt test is given. (vii) The paper hedges with "WAL-like" and "the functional form that describes it" (p. 5), but on p. 6 states that at 80–90 K "quantum interference effects dominate the low-field transport", and the abstract builds on that, so the hedge does not cover the conclusion; severity stays Major.

**Alternatives.** An SF tail with C, D and τφ free; inhomogeneity.

**Strongest reading.** The 82–90 K cusp has an HLN-shaped field dependence with T-dependent α′ and ℓφ; its quantum-interference origin is not distinguished from a fluctuation tail.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e–g; Fig. S2b–d; p. 2; p. 4; C-006; C-008
- **Would settle it:** fitting Eq. 8 jointly at 80–100 K with constant D, and a tilted- or parallel-field measurement
- **Summary:** HLN shape fits but the parameter trends and unfitted SF alternative leave the WAL attribution open

### D-04: spin–orbit origin

**Check.** Asserted ("may be attributed"); no spin–orbit length or inversion-symmetry test. Fig. S2a's α = 0.58 at 110 K (B18) is near the single-channel value but ℓφ is not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** a spin–orbit field from a fit with a full HLN form (ILP) and a gate or thickness dependence
- **Summary:** a hedged guess with no supporting measurement

### D-05: HLN better than a quadratic law

**Check.** The dashed −B² curves in Fig. 2e–g depart from the data; HLN does not. A one-parameter model is compared with a two-parameter one with no statistic. A classical orbital term is negligible by the paper's own τ: (ω_cτ)² = 1.6e-7 at 0.8 T (τ = 2.83e-15 s; calculation) against ΔG/G of about 6e-4, so the rejection of a classical quadratic term stands. This does not test the SF alternative, which is also −B² at low field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a −B² law fits worse; a classical orbital term is also too small by the paper's τ

### D-06: SF and WAL coexist at 80 K

**Check.** At 80 K neither form fits alone (SF curve far off in Fig. 2e; HLN α′ = 3.76). The sum in Eq. 8 is not fitted. The failure of two single-mechanism forms does not show that both act, since the SF parameters were not freed. [5] fits SF and WL together and finds a crossover over several K (C-011); the paper does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 6
- **Would settle it:** the joint fit at 78–84 K
- **Summary:** neither single form fits at 80 K; coexistence is not tested

### D-07: residual random

**Check.** The residual in Fig. S6b spans about −0.033 to +0.049 µS (up to 2 % of the signal) and is mirror-symmetric in B (maxima near ±0.17–0.22 T, minima near ±0.5 T), with at least four sign changes. Independent noise would not be symmetric. Either the data were symmetrized or there is systematic misfit. "Randomly distributed" is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6b
- **Would settle it:** residuals of unsymmetrized data with the noise level
- **Summary:** the residual is small (≤ 2 %) but symmetric and structured

### D-08: no WAL-like features in control samples

**Internal evidence.** One control (B59g) is shown, 120 nm thick, R rising from about 2000 Ω at 115 K to about 11 500 Ω at 3 K (Fig. S5a). R(B) is given at 2 K only (Fig. S5b), where it shows a low-field cusp of the opposite sign (R maximum at B = 0, attributed to WL). Nothing is shown at 80–110 K, the window where the superconducting films show the feature. The abstract says "samples". The main text says "Non-superconducting control films show no such cusp" (p. 5), whereas SI Sec. 5 (p. 15) says that Fig. S5(b) shows "A pronounced low-field cusp in R(B)" and attributes it to WL; the abstract's "no WAL-like features" holds only if a WL-type cusp of opposite sign is not counted as "such a cusp".

**Alternatives.** An insulating film differs in carrier density, disorder and spin–orbit scattering, so a missing cusp there says little about the superconducting films.

**Strongest reading.** One non-superconducting film shows a WL-type cusp, not a WAL-type one, at 2 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, p. 15
- **Would settle it:** MC of a non-superconducting film measured at 80–110 K, ideally the same film suppressed by an anneal or doping change
- **Summary:** one control, at 2 K only, showing WL

### D-09: WAL emerges only with SF

**Internal evidence.** The only evidence is D-08. The inference from the absence of a WAL-type cusp in an insulating film at 2 K to the origin of a cusp at 80–110 K in superconducting films has no step linking them. The paper's own statements pull the other way: the abstract places the WAL window "where SF does not exist", and the SI says SF "are absent" above 100 K in B18 while the cusp remains (p. 12), while Table S3 lists "coexistence of SF and WAL" for B18, B08D and B06C. "Emerges only in conjunction with" is therefore both untested and inconsistent with the paper's own text. The authors' strongest reply is SI Sec. 5 (p. 15): the control "demonstrates that the low-field cusp in the MC observed in the superconducting samples is fundamentally different in origin, arising from the evolution of superconductivity and its associated fluctuation regimes", because the control's dip is WL. That compares the sign of a cusp at 2 K in a 120 nm insulating film (grown at 830 °C for 3 h, Table S2) with a cusp at 80–110 K in 35–40 nm superconducting films. It does not test whether the superconducting films' cusp is quantum interference rather than a fluctuation tail or Tc inhomogeneity (the reading the paper's own introduction prefers, p. 2), so it does not answer the objection; no narrower form of the claim is supported by that evidence, which is why the rating is Critical for a headline claim.

**Alternatives.** A cusp from any mechanism present only in films with a superconducting phase (fluctuation tails, Tc inhomogeneity) rather than WAL.

**Strongest reading.** None of the evidence relates the cusp's origin to superconductivity beyond the fact that a different, insulating film lacks it at a different temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, p. 15; abstract, p. 1; p. 12; Table S3
- **Would settle it:** a same-batch non-superconducting film measured at the same temperatures, and a direct test of the SF alternative in the 80–110 K window
- **Summary:** the inference rests on one insulating film at 2 K and conflicts with the paper's own statements

### D-10: B18 above 100 K

**Check.** Fig. S2a (110 K) shows an HLN curve with α = 0.58, near the single-channel value, over about ±0.7 T with visible scatter; ℓφ is not printed. "Fluctuations are absent" above 100 K is stated, not measured. The 105 K panel (Fig. S2f) has ΔG reaching about −50 mS, about 150 times the 100 K value (−0.3 mS) and 8000 times the 110 K value (−6 µS), with no fit; the sequence 100, 105, 110 K is not monotonic. Whether this is a units or sample error cannot be told (P-15, P-18).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a, S2f, p. 12
- **Would settle it:** the 105 K data replotted with units, and an SF fit above 100 K
- **Summary:** a cusp at 110 K is HLN-shaped; absence of SF is asserted and the 105 K panel is anomalous

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-08, D-09
- Registry changes made in this phase: none
