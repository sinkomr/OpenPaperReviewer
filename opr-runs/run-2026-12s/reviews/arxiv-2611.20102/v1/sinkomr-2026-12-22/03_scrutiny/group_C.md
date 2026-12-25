# Phase 3: Group C, Magnetic field

### C-01: Field acts mainly on mode 2 at θ = 0°

**Claim (verbatim).** "The field acts mainly on the higher resonance in one orientation" (Abstract)

**Internal evidence.** Supp. Table 3: ν2 shifts 102 GHz, ν1 5 GHz, A1 varies under 3%; γ1 narrows 0.065 THz. Fig. 4b shows little change at θ = 90°, although those parameters are not tabulated.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** None that changes the verdict.

**Standard practice.** The unchanged mode and orientation serve as internal controls (P-4).

**Strongest reading.** As written, for the one field series.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Within the field series mode 1 and θ = 90° change little.

### C-02: Softening accelerates near 3.2 T

**Claim (verbatim).** "near 3.2 T, its softening accelerates" (Abstract)

**Internal evidence.** Supp. Table 3: from 0 to 3 T ν2 falls 21.8 GHz (7.3 GHz/T); from 3.5 to 7 T, 72 GHz (20.6 GHz/T). The bend is visible in Fig. 4a.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** Line-shape parametrization changes at 4.75 T, not at 3.2 T, so it does not produce the bend. One sweep only (B-10 shows the zero-field value is not reproduced between series).

**Standard practice.** A second sweep would be expected (P-14); not needed to state what this series shows.

**Strongest reading.** As written, for this sweep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g; Supp. Table 3
- **Summary:** The tabulated frequencies show the slope change.

### C-03: Cusp-like linewidth minimum

**Claim (verbatim).** "its linewidth has a cusp-like minimum" (Abstract)

**Internal evidence.** γ2 runs 0.167 (0 T), 0.051 (3.25 T), 0.210 (7 T). It is the FWHM of the sum of a narrow and a broad component from 0 to 4.75 T; p. 5 says it 'should not be read as the damping of a single oscillator'. Estimate (not from the paper): one Lorentzian with A2 = 0.223 and γ = 0.051 THz has peak σ1 = A/γ = 4.4 Ω-1 cm-1; α = σ1/(ε0 c n) = 620 cm-1; exp(-α x 0.0298 cm) = 1e-8 in intensity. A two-component split (30% at 0.035, 70% at 0.167 THz) gives 6e-6. The Fig. 4a colour scale is already at its upper end, about 1.9, at 3-3.5 T, which alone implies 3e-4 or less. All three omit background absorption (70-110 cm-1 near 75 cm-1, Supp. Note 4), which lowers them by about a further factor of ten. Fig. 1 plots down to 1e-5 and resolves a minimum near 2e-5 at 300 K.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** Line centre at or below the noise floor; time-window or echo effects (A-05); a changing narrow fraction in the parametrization. Against these: Supp. Fig. 2 shows smooth, sharp σ1 and matching σ2 at 3 and 4 T, and the narrowing is already gradual at 1-2.5 T, where the line is less deep.

**Standard practice.** Transmission and noise floor at 3.25 T, a repeat sweep, and the component parameters (P-9, P-10, P-14).

**Strongest reading.** The line narrows toward about 3 T in this sweep; the minimum width and the sharpness of the cusp as properties of the sample are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 5; Supp. Table 3; Methods
- **Would settle it:** Show the 3.25 T transmission against the noise floor and repeat on a thinner piece.
- **Summary:** The narrowing trend is visible, but the minimum rests on a two-component fit from one sweep, with the line centre possibly near opacity.

### C-04: Critical slowing down of a field-induced order parameter

**Claim (verbatim).** "consistent with critical slowing down of a field-induced order parameter" (Abstract; p. 6)

**Internal evidence.** Note 3: relaxational dynamics gives δγ ∝ |B − B*| (Eq. S11) given a coupling linear in the mode. Above B* such a coupling exists only if the mode is totally symmetric; below B*, ⟨ψ⟩ = 0 and the flank 'requires another channel'; mean field gives a flank ratio of 2 against 1.1 ± 0.2 measured; the flattening needs a field-dependent coupling. p. 6 says the order parameter is not identified and assigns no thermodynamic transition. The abstract's wording, 'consistent with', keeps the interpretation without these conditions.

**Literature.** Magnetization of another crystal shows no transition to 5 T [C-004].

**Alternatives.** Measurement or line-shape artefact (C-03); a resonance or crossover, two specific forms of which the paper tests.

**Standard practice.** An independent signature of the order parameter (specific heat, magnetostriction, birefringence) or temperature dependence of B* (P-5).

**Strongest reading.** A phenomenological field-induced variable can parametrize the slope changes of ν2 and A2; critical slowing down is a possible, untested reading of γ2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Supp. Note 3; C-004
- **Would settle it:** An independent probe showing an anomaly near 3.2 T on the same crystal.
- **Summary:** Static terms give the slope changes; the cusp follows only with couplings the minimal model does not fix, and no order parameter is observed.

### C-05: Landau model describes ν2, γ2, A2 jointly

**Claim (verbatim).** "a Landau expansion in this order parameter, with relaxational dynamics [59], describes ν2 , γ2 and A2 jointly." (p. 6)

**Internal evidence.** Supp. Table 4c gives a joint fit of ν2, γ2 and A2 with a common B* (χ²ν 0.99), so the three are described together. The content is less than the sentence says: γ2 is fitted with Eq. (S12), with separate slopes and saturation fields introduced 'without a microscopic model'. Its linear onset follows from Eq. (S11), but the minimal form does not fix the coupling below B* (Note 3, second remark). ν2 and A2 each carry a linear term that, as Note 3 says, 'does not arise from' ψ.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist P-13.

**Strongest reading.** Landau-motivated forms describe ν2 and A2; γ2 is described by a partly empirical form whose linear onset relaxational dynamics can give with assumed couplings. The three fit jointly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 3, Eq. (S12)
- **Would settle it:** A model that yields γ2(B) from the free energy with stated couplings.
- **Summary:** The joint fit exists, but the γ2 form is partly empirical and relaxational dynamics alone does not fix it, as Note 3 says.

### C-06: Exponent p

**Claim (verbatim).** "The departure of ν2 from its low-field trend grows as (B − B∗ )p with p = 0.97 ± 0.02, the mean-field value, which excludes the exponents of the two- and three-dimensional Ising models" (p. 6)

**Internal evidence.** χ² for p = 1/4 and 0.652 are 3577 and 557 against 35.7 fitted. The linear low-field line is extrapolated and the range extends to twice B*.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** A curved background or crossover would change p.

**Standard practice.** Checklist P-2, P-13.

**Strongest reading.** Under the assumed form, p is close to 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Table 5
- **Would settle it:** Fit with a free background and restricted range.
- **Summary:** Exclusion holds only for one assumed background and a single power law over 3.2-7 T.

### C-07: Value of B*

**Claim (verbatim).** "B∗ = 3.217 ± 0.024 T" (p. 5; Fig. 4)

**Internal evidence.** Separate fits give 3.18, 3.25 and 3.34 (3.02-3.52) T. No field calibration or model systematic is included.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist P-2.

**Strongest reading.** B* is about 3.2 T in this sweep, with model-dependent spread of roughly 0.1 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 3
- **Would settle it:** Repeat sweeps.
- **Summary:** The uncertainty is statistical, from one sweep with 0.25 T steps.

### C-08: Charge versus force-constant sensitivity

**Claim (verbatim).** "the fractional response of the projected mode effective charge to ⟨ψ2 ⟩ is about two to three times that of the effective force constant" (p. 7)

**Internal evidence.** R = 8.9/0.713 = 12.5 and 5.6/0.713 = 7.9; R/4 = 3.1 and 2.0. Stated 'Within the effective-oscillator description'; validity of that description is C-04.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist P-13.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Table 4
- **Summary:** The ratio follows from the tabulated slopes within the stated model.

### C-09: Alternatives to the cusp

**Claim (verbatim).** "Neither a smooth crossover between two field-dependent relaxation channels nor a resonance with an excitation crossing the mode reproduces the cusp of γ2" (p. 6)

**Internal evidence.** χ²ν 35.9, 31-34 and 21.6 against 1.44. The winning form has two free flank slopes and saturation fields.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist P-5.

**Strongest reading.** The three tried forms do not reproduce the fitted γ2(B).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Table 5
- **Would settle it:** Test noise-floor and window effects on synthetic spectra.
- **Summary:** The specific forms tried fit badly; artefact origins were not tested.

### C-10: Field scale tied to ordered phase

**Claim (verbatim).** "The field scale is thus still visible at 100 K, below TN , but not at 120 and 140 K, above it, which ties it to the ordered phase." (p. 6)

**Internal evidence.** At 100 K the θ = 0° weight ratio rises slowly from about 2.5 T; no uncertainty, fit or field value is given, and the 1.6 K curve has a maximum instead.

**Literature.** No outside source needed beyond those cited by the paper, which were not relied on.

**Alternatives.** Scatter or window choice.

**Standard practice.** The same fits as at 1.6 K for 100-140 K (P-13).

**Strongest reading.** The weight ratio behaves differently at different temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Fit γ2 and ν2 versus field at intermediate temperatures.
- **Summary:** It rests on a weak change of trend without uncertainties or a fit.

### C-11: No magnetization transition to 5 T

**Check.**  Wildes et al. report SQUID data to 5 T with 'No phase transitions are observed' [C-004]. The article has a 2026 erratum on Fig. 5 [C-005], whose text was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source reports no transitions in SQUID data to 5 T.

### C-12: Shift compared with reported field shifts

**Claim (verbatim).** "at 7 T, it is fifteen times the largest of them, found for a phonon 0.4 THz below the magnon [34]" (p. 6)

**Internal evidence.** As listed under Basis.

**Literature.** The arXiv v1 of Mertens et al. [C-007] was searched; no field-shift value was found there. The published version was not read.

**Alternatives.** None that changes the verdict.

**Standard practice.** No specific requirement.

**Strongest reading.** Not determined from the material read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** Read the published article.
- **Summary:** The value was not found in the preprint version that could be read.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
