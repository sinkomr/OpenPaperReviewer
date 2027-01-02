# Group D

### D-01: λ falls and Bc rises with F

**Claim (verbatim).** "It is found that λ decreases and Bc increases as F becomes larger" (p. 9, Fig. 4a)

**Internal evidence.** Ten samples: λ from 2.97 at 0.99 T to 1.60 at 1.81 T; Bc from 2.5 to 3.6 T, with scatter (2.76–2.89 near 1.5 T, 3.10 at 1.77 T). Power-law fits to values read from Fig. 4a give λ ∝ F^(−0.95 ± 0.07) and Bc ∝ F^(0.50 ± 0.09).

**Literature.** A fall of λ with density in ZrTe5 and HfTe5 flakes was reported before [C-002].

**Alternatives.** Samples may differ in disorder or shape as well as density. Bc is the first extremum assigned to the log series and depends on that assignment.

**Standard practice.** Per-sample spectra are in Figs. S11–S12, not supplied. No error bars in Fig. 4a; those in Fig. 4b are visible for few points and their definition is not given (P-3, P-10, P-11).

**Strongest reading.** Across ten crystals λ decreases and Bc tends to increase with F.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The trend is clear in Fig. 4a; individual spectra are in the SI.

### D-02: λ ∝ F^-1/2

**Claim (verbatim).** "This leads to λ ∝ kF^−1 ∝ F^−1/2 ∝ n^−1/3. Figure 4b shows λ versus F-1/2 for different samples with the fit following this theoretical formula. The strong agreement between experimental data and theory validates the quantitative relationship" (p. 9, Fig. 4b)

**Internal evidence.** The dashed line in Fig. 4b reaches λ = 1 at F^-1/2 = 0.61 and passes λ ≈ 3 at 1.0, so λ ≈ 5.0 F^-1/2 − 2.0 (F in T). A fit of read-off values gives intercept −2.0 ± 0.26. Proportionality would require intercept 0; the best proportional line leaves rms 0.22 against 0.08. The data follow λ ∝ F^(−0.95), i.e. about n^(−0.63) with n ∝ F^1.5, not n^(−1/3). The derivation also fails: ln λ ∝ ln(1/κa) gives λ ∝ κ^(−p) with p = 2πQ/α* (for λ = e^(2π/s0), s0 ≈ Z*α*), which is 1 only if Q takes a particular value.

**Literature.** Ref. 15 derives Z* for 2D graphene with κ from 2D screening [C-003]; the cited flake paper says no complete 3D theory is known to its authors [C-002].

**Alternatives.** Any smooth decreasing function fits ten points; a line with a free intercept does not test the exponent.

**Standard practice.** A test would fit ln λ against ln F with uncertainties, and state α* and Q (P-9, P-14).

**Strongest reading.** λ is empirically linear in F^-1/2 with a large negative offset over F = 1.0–1.8 T.

**Authors' reply considered (Phase 7).** The points do lie close to the line (rms 0.08), and the screening formula allows λ ∝ kF^(−p), which can be fitted with p ≈ 1.9. But p is then fitted, not predicted, and the stated law λ ∝ kF^-1 ∝ F^-1/2 is a different curve. No narrower form of "agreement with this formula" remains, so the rating stands.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 4b
- **Would settle it:** Fit λ(F) with a free exponent and compare with the exponent the theory predicts for stated α* and Q.
- **Summary:** The fitted line has an intercept of about −2; the data do not show λ ∝ F^-1/2.

### D-03: vacuum polarization as mechanism

**Claim (verbatim).** "our findings suggest vacuum polarization provides a compelling mechanism for renormalizing the effective impurity charge" (Abstract)

**Internal evidence.** With α* fixed, Z* = Z/[1+ZQ ln(1/κa)] rises with kF, so λ falls, the observed sign. No measurement probes Z* or polarization separately; α* and Q are not determined.

**Literature.** The same mechanism, formula and sign were proposed for carrier-density-dependent λ in ZrTe5/HfTe5 flakes, ref. 23 [C-002]; the present paper cites it for λ formulae, not for this proposal. The formula is from 2D graphene [C-003].

**Alternatives.** Density-dependent α* (a massive or non-linear band; the paper's own Bc formula has vF ∝ kF, which reverses the sign), ordinary Thomas–Fermi screening, dielectric or disorder differences between crystals.

**Standard practice.** Separating mechanisms needs α*(n) from measured vF and an independent handle on Z (P-5, P-14).

**Strongest reading.** Vacuum polarization is a candidate explanation with the right sign if α* does not change with density, previously suggested in this system family.

**Authors' reply considered (Phase 7).** The Abstract says "suggest". But pp. 10–11 say vacuum polarization acts as the renormalization agent "as we demonstrated", so the hedge is not carried through. The candidate reading survives: Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-002; C-003
- **Would settle it:** Determine vF(n) in the same samples and test whether the λ(n) change exceeds what α*(n) gives.
- **Summary:** A candidate with the right sign; not singled out by any measurement here.

### D-04: quantitative explanation

**Claim (verbatim).** "quantitatively explaining the carrier-density-dependent scale factor" (Abstract)

**Internal evidence.** The only quantitative comparison is Fig. 4b. Its line has two free numbers (slope, intercept), neither computed from Z, Q, α* or a, and the intercept contradicts the stated law (D-02). No value of Z, Q, α* or a is given. The Bc formula on p. 10 takes vF = ħkF/m (its constant A contains m), so α* ∝ 1/kF; then s0 ≈ Z*α* falls as kF rises (since d ln Z*/d ln kF < 1 for ln(1/κa) > 1) and λ would rise with density, against Fig. 4a.

**Literature.** No 3D theory of this renormalization was known to the authors of ref. 23 [C-002]; ref. 15 is 2D [C-003].

**Alternatives.** A fit with free slope and offset would accommodate many mechanisms.

**Standard practice.** A quantitative explanation predicts the slope from independently known parameters (P-7, P-14).

**Strongest reading.** The data are a measured λ(F) that a screening model may be able to describe; no parameter-constrained comparison is shown.

**Authors' reply considered (Phase 7).** A screening-type power law can be fitted to the points, and the theory is called semiquantitative. Either reply supports only a qualitative account, which is judged in D-03; no quantitative form of this claim remains.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: pp. 9–10, Fig. 4b
- **Would settle it:** Predict λ(n) from stated, independently estimated Z, Q, a and α*, with no offset, and compare.
- **Summary:** No predicted slope or parameters; the one comparison has an unexplained offset.

### D-05: critical frequency and density

**Claim (verbatim).** "A linear fit yields a critical field of F = 2.71 T, which defines the upper limit for observing log-periodic QOs (λ= 1). This threshold suggests a critical carrier density of around 2.52×1016 cm-3." (p. 9)

**Internal evidence.** n(2.71 T) from the sphere formula is 2.52×10^16 cm^-3 (recomputed). It is an extrapolation 0.9 T beyond the data of a line whose form is unjustified: a power law reaches λ = 1 at about 3.2 T, a line in ln λ against F^-1/2 at about 4.0 T. The sphere formula also understates n by about 9 times (A-03). F is a frequency, not a field.

**Literature.** A ZrTe5 flake with a Hall density of 9.9×10^16 cm^-3 showed log-periodic oscillations with λ ≈ 1.6 [C-002]. This is another compound and method; against the ellipsoid-corrected limit (about 2×10^17) it would be no conflict.

**Alternatives.** Fading of oscillations at high F could come from disorder or lost supercriticality without λ reaching 1.

**Standard practice.** An extrapolated limit needs its model dependence and uncertainty (P-3).

**Strongest reading.** Log-periodic features were not identified above F ≈ 1.8 T in these crystals.

**Authors' reply considered (Phase 7).** The text says the threshold "suggests" a critical density, and neither the Abstract nor the Discussion uses it. Removing or caveating it leaves every other conclusion standing: Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02, A-03
- **Basis:** paper: p. 9, Fig. 4b; C-002
- **Would settle it:** Measure crystals with F above 2 T.
- **Summary:** The limit depends on the assumed fit form and on an isotropic density.

### D-06: log-periodic only beyond the quantum limit

**Claim (verbatim).** "Bc > BQL in all samples, indicating that log-periodic QOs emerge only after all carriers occupy the lowest Landau level, when SdH QOs have already disappeared." (p. 9)

**Internal evidence.** Bc/BQL ≈ 1.4–1.8 in Fig. 4c. But the log-periodic index i = 1 is defined as "the first peak beyond the SdH QOs" (p. 5), and BQL as the last SdH peak, so Bc > BQL follows from the labelling. Whether log-periodic structure overlaps the SdH range is not tested; A4 maxima at 0.71 and 1.75 T, both assigned to SdH, differ by a factor 2.5, close to λ = 2.57, though only 1/B spacing fits the three low-field peaks together.

**Literature.** Earlier work places the oscillations beyond the quantum limit [C-001], and theory expects them there [C-004].

**Alternatives.** Log-periodic terms below BQL hidden under larger SdH oscillations.

**Standard practice.** A test would fit a combined SdH + log-periodic model over the whole range, or show absence of extrapolated log-periodic extrema below BQL (P-5).

**Strongest reading.** The features identified as log-periodic lie above the last identified SdH peak.

**Authors' reply considered (Phase 7).** Figs. 2c–d and 2f–g show that each set fits its own periodicity and not the other, theory expects the oscillations only beyond the quantum limit, and in Fig. 2e the next log-series maximum down (about 2.8/2.57 = 1.1 T) is not seen: the trace has a trough there. This favours the authors, but SdH amplitude there could hide it, and one sample is shown. The general statement still needs a whole-range test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5, 9, Fig. 4c
- **Would settle it:** Extrapolate each sample's log series to lower field and test for it with the SdH part removed.
- **Summary:** The ordering follows partly from how the peaks were labelled.

### D-07: screening fit of Bc

**Claim (verbatim).** "Based on these formulas, the experimental data Bc are well fitted (dotted line) as shown in Fig. 4c." (p. 10)

**Internal evidence.** The curve in Fig. 4c passes through the points. No fitted value of m, βa, ZQ, Z or ε is given (P-2). The stated formula gives d ln Bc/d ln F ≥ 1.5 − D/(1+DL), L = ln(B F^-0.5) = ln(1/κa), when s0 ≫ 1 (s0 ≈ 6–13 from the λ of Fig. 4 with λ = e^(2π/s0)). The data and curve have about 0.5, which needs D/(1+DL) ≈ 1, so L ≲ 1.1, κa ≳ 0.3: a ≳ 5 nm for β = 1, not atomic. With atomic a (L ≈ 3.7) the exponent is at least 1.2. ξ^-2 = 4πe² dn/dμ omits ε and mixes Gaussian with SI units used in α*. μ = ħvF kF is linear-band, while A implies vF = ħkF/m.

**Literature.** Ref. 12 gives the Thomas–Fermi length in the same Gaussian form [C-004]. The paper cites ref. 11 for the Bc expression, but the version of ref. 11 read contains none and neglects screening [C-001]; the expression Bc = ħc/(s0² e ξ²) is in the supplementary note of ref. 23 [C-002].

**Alternatives.** An empirical power law Bc ∝ F^0.5 describes the data equally.

**Standard practice.** Report parameters with uncertainties and check them against the stated atomic cutoff (P-9).

**Strongest reading.** A curve of unreported parameters passes through ten points.

**Authors' reply considered (Phase 7).** The curve follows the data, and ref. 23 used the same screening argument for flake cut-off fields [C-002]. Without fitted parameters, agreement of the curve does not show that screening sets Bc; the Discussion relies on that (p. 10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4c; C-001; C-002
- **Would settle it:** Publish the fit parameters and show they are physical (a atomic, Z and ε consistent with λ).
- **Summary:** No parameters reported; the formula needs a non-atomic cutoff to give the observed slope.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
