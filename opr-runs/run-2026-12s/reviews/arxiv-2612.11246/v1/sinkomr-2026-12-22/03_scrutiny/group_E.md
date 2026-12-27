# Scrutiny, group E: Heat capacity and magnon gap

### E-01: λ anomaly

**Check.** Peak at about 46 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Summary:** Sharp peak at 46 K.

### E-02: entropy recovery

**Claim (verbatim).** "the recovered magnetic entropy approaching R ln(2S + 1) = R ln 8, confirming the full degeneracy lifting of the S = 7/2 multiplet." (Abstract; Fig. 6b)

**Internal evidence.** Smag/R ≈ 1.80 (87 %) at 55 K and ≈2.00 (96 %) near 280 K. The last 10 % comes from a small residual Cmag/T ≈ 0.005–0.01 up to 280 K, where a Debye+Einstein background with fitted weights and no LaIn3 reference (P-5) cannot be trusted at that level. 'Approaching' holds; it is not a precision test.

**Literature.** S = 7/2 for Gd3+ is established [C-012].

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a–b; C-012
- **Summary:** Integral reaches about 0.96 R ln 8, as expected for Gd, though the background limits its precision.

### E-03: background and gamma

**Check.** Described as satisfactory, which Fig. 6a shows above about 100 K. No non-magnetic reference, fit range or errors (P-3, P-5); γ = 19.18 mJ/mol K² depends on them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** The curve follows the high-temperature data to a few percent.

### E-04: gamma, beta and Debye temperature

**Claim (verbatim).** "From the linear fit of Cp /T versus T 2 , we obtain γ = 33.18 mJ mol−1 K−2 and β = 4.4 mJ mol−1 K−4 ." (§III.D, Eq. 15–16, p.8)

**Internal evidence.** The linear fit itself reproduces (inset slope ≈4.4 mJ/mol K⁴, θD = 121 K from Eq. 16). But the compound is ordered, and the paper's own background (75 % Debye, θD = 170 K) gives a lattice β of 0.75 × 4 × (12π⁴/5)R/170³ = 1.19 mJ/mol K⁴. The remaining ≈3.2 mJ/mol K⁴ and ≈14 mJ/mol K² are what Fig. 6c plots as Cmag: 14T + 3.2T³ (mJ) gives 0.26, 0.70 and 1.75 J/mol K at 4, 6 and 8 K, against ≈0.30, 0.85 and 1.77 read from Fig. 6c.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** A very soft lattice; contradicted by θD = 170 K from the paper's own background.

**Standard practice.** Non-magnetic analogue for the lattice term (P-5, P-18).

**Strongest reading.** Total Cp/T is linear in T² at low T with those two coefficients.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a inset, Fig. 6c, Eq. 13
- **Would settle it:** LaIn3 or LuIn3 heat capacity.
- **Summary:** The fitted slope and intercept include magnetic terms, so they are not the electronic and phonon coefficients.

### E-05: jump and magnetovolume coupling

**Claim (verbatim).** "The additional contribution to the jump likely arises from strong magnetovolume coupling (e.g., spontaneous magnetostriction) occurring near the transition temperature" (§III.D, p.8)

**Internal evidence.** The λ peak (≈41 J/mol K) is compared with a mean-field step (20.15). Mean-field theory has no fluctuation divergence, so excess near TN is expected. No strain or expansion data.

**Literature.** Ref. 17's title and abstract concern a transition with first-order character and a near-surface phase [C-001].

**Alternatives.** Critical fluctuations; first-order latent heat.

**Standard practice.** Thermal expansion (P-6).

**Strongest reading.** The measured peak exceeds the mean-field step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d
- **Would settle it:** Thermal expansion and relaxation-trace analysis through TN.
- **Summary:** Critical fluctuations, or a first-order component, are untested ordinary causes of the peak.

### E-06: finite gap

**Claim (verbatim).** "An analysis of the low-temperature magnetic specific heat suggests a finite magnon excitation gap of ∆/kB ≈ 28.45 K." (Abstract; §III.D, Fig. 6c; §IV)

**Internal evidence.** (1) Spin flop: in an easy-axis antiferromagnet the lowest gap is about gµB·Bsf. Bsf = 0.5 T gives 0.67 K; a 28.45 K gap implies Bsf ≈ 21 T. (2) Scale: with exchange field B_E about half of 74 T, ∆ = gµB√(2 B_E B_A) needs B_A ≈ 6 T, about 29 K (gµB·S·B_A) per spin, far beyond an S-state ion; 0.5 T needs B_A of a few mT. (3) Data: digitised Fig. 6c points from 2 to 6.6 K fit γT + βT³ (γ = 23 mJ/mol K², β = 3.2 mJ/mol K⁴) with rms 0.003 J/mol K; γT + βm T^(−1/2) e^(−28.45/T) gives rms 0.023 (a second digitisation in Phase 7: 0.006 and 0.026). The best-fit gap moves from about 16 K (2–5 K) through 22 K (2–6.6 K) to 28 K (2–14.5 K), so these data alone do not exclude a smaller gap.

**Literature.** Gap formulae are standard spin-wave results; no outside source is needed for the basis.

**Alternatives.** A gapless branch with a low velocity plus curvature (γT+βT³+δT⁵ gives rms about 0.03–0.04 over 2–14 K against 0.024–0.029 for the gap form, and about 0.008 against 0.027 over 2–10 K). A cubic antiferromagnet can have one soft and one gapped branch, but then the soft branch dominates at low T, and no activated behaviour follows.

**Standard practice.** Field-dependent Cp, stated fit range and errors, lattice reference, spectroscopy (P-7, P-15, P-18).

**Strongest reading.** Above about 8 K, Cmag rises more slowly than the low-T T³ law; this does not measure a gap.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. 6a inset, Fig. 6c
- **Would settle it:** Inelastic neutron (isotope-enriched) or resonant inelastic X-ray scattering, or antiferromagnetic resonance, giving the k = ordering-vector gap.
- **Summary:** The paper's own low-temperature data and its 0.5 T spin-flop are incompatible with a 28 K gap.

### E-07: gapless spectrum ruled out

**Claim (verbatim).** "The fit with n = −1/2 describes the experimental data well over the entire low-temperature range, confirming the gapped nature of the spin-wave spectrum and ruling out a gapless antiferromagnetic magnon spectrum in GdIn3 ." (§III.D, p.9)

**Internal evidence.** The blue 'T³ fit' tends to about 0.33 J/mol K as T→0, about five times the datum at 2 K, so it is not γT + βT³ (Eq. 19 with ∆ = 0) and its misfit says nothing about a gapless spectrum. The correct gapless form fits 2–6.6 K with rms 0.003 J/mol K (E-06). The Cp/T vs T² inset is a straight line, the gapless signature.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** As in E-06.

**Standard practice.** Compare the models with the same free parameters and stated ranges (P-15, P-18).

**Strongest reading.** An activated form can describe 2–14 K; so can gapless forms with a higher-order term; low-T data favour gapless.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a inset, Fig. 6c
- **Would settle it:** Refit with correct forms and residuals; extend below 1 K.
- **Summary:** Below 6.6 K the paper's own points follow the gapless γT + βT³ form closely.

### E-08: gap versus frustration scale

**Claim (verbatim).** "The ratio ∆/TN ≈ 0.62 places GdIn3 in the moderately gapped regime, consistent with the degree of frustration inferred from |θCW |/TN ≈ 2.29." (§III.D, p.9)

**Internal evidence.** No definition of a 'moderately gapped regime' or relation to f is offered. The same page then calls ∆ a small residual anisotropy scale although it is 62 % of TN.

**Literature.** No outside source is needed; the judgement rests on the paper.

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** Two ratios are quoted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: §III.D
- **Would settle it:** A spin-wave calculation linking the two.
- **Summary:** The gap is not established and no relation between ∆/TN and frustration is given.

### E-09: critical field validation

**Claim (verbatim).** "This quantitative consistency between the magnon gap extracted from the low-temperature heat capacity and the metamagnetic transition field observed in high-field magnetometry provides independent experimental validation of the magnon gap ∆ = 28.45 K." (§III.D, p.9)

**Internal evidence.** ∆/(gµB) = 21.18 T reproduces. 32/21.18 = 1.51 (30 T: 1.42). No uncertainty covers this. In an antiferromagnet a field equal to the gap triggers the spin flop, which the paper places at 0.5 T. M is linear through 7 T and reaches ≈3.4–3.5 µB only near 30 T, a different high-field transition.

**Literature.** Metamagnetic transition at 30 T [C-002].

**Alternatives.** The 30 T anomaly is an exchange-scale spin rearrangement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** Two fields of the same order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: §III.D, Fig. 4; C-002
- **Would settle it:** Antiferromagnetic resonance against field.
- **Summary:** 21 T and 30–32 T differ by 40–50 %, and gap closing would appear at the spin flop.

### E-10: gap without anisotropy

**Claim (verbatim).** "In a magnetically frustrated system, the redistribution of spectral weight in the spin excitation spectrum can open a gap ∆ in the magnon dispersion even in the absence of single-ion anisotropy [61, 62]." (§III.D, p.8)

**Internal evidence.** Page 9 states that the isotropic Heisenberg model keeps gapless Goldstone modes, so the finite gap needs symmetry-breaking terms.

**Literature.** Ref. 62's abstract is about spontaneous magnon decay [C-008]; ref. 61 was not opened.

**Alternatives.** Other anisotropies.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** Anisotropic terms can open a gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-008
- **Would settle it:** Quote the result of ref. 61 that shows a gap in an isotropic collinear state.
- **Summary:** Cited colloquium is about magnon decay, and the paper itself later requires symmetry breaking.

### E-11: mean-field curve

**Claim (verbatim).** "The resulting MFT curve reproduces the overall shape of the experimental Cmag anomaly at TN satisfactorily, confirming that the magnetic ordering in GdIn3 is well described within a mean-field RKKY exchange framework" (§III.D, p.9, Fig. 6d)

**Internal evidence.** Data fall up to about 25–30 % below the curve between 20 and 40 K and exceed it by a factor two at TN. The Brillouin-function result depends only on S and TN, so it cannot test RKKY.

**Literature.** Equal-moment Gd magnets commonly follow mean field only roughly [C-012].

**Alternatives.** None material to this statement.

**Standard practice.** No further control is needed for the verdict.

**Strongest reading.** The S = 7/2 mean-field curve gives the gross temperature dependence, including the low-T shoulder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6d
- **Would settle it:** Fit with exchange constants and fluctuations (Monte Carlo).
- **Summary:** Shape is rough; the peak is twice the mean-field step and the test is not specific to RKKY.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
