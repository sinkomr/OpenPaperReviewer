# Phase 3: Group C, Transport at ambient pressure

### C-01: Quasi-2D bad metal

**Claim (verbatim).** "quasi-two-dimensional bad metal" (Abstract; p. 4)

**Internal evidence.** rho_ab has a maximum of about 1.0 mOhm cm near 100 K and falls above it; rho_c/rho_ab is about 30. Estimate: one 2D pocket at k_F l = 1 gives rho = (h/e^2) c = 25.8 kOhm x 8.2e-10 m = 2.1 mOhm cm; several pockets lower this proportionally, so 1 mOhm cm is at the Mott-Ioffe-Regel scale.

**Literature.** Xiao et al. see the same shape with a maximum of 3.1 mOhm cm [C-001], three times larger: absolute values are geometry- or sample-dependent.

**Alternatives.** Grain boundaries, cracks or c-axis admixture in layered crystals can raise rho; the shape is reproduced elsewhere.

**Standard practice.** Geometry, crystal count and the rho_c method are not stated (P-10).

**Strongest reading.** A highly resistive, strongly anisotropic metal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001
- **Summary:** Shape and anisotropy support the description; absolute resistivity differs between reports.

### C-02: Anisotropy ratio

**Check.** Fig. 2b inset: about 31-33 above T_N, rising to about 87 at 2 K, consistent with the two curves (13.5/0.155). No uncertainty or rho_c geometry is given, which matters for the absolute ratio, not the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Ratio and trend follow from the data shown.

### C-03: Resistive signature of T_N

**Check.** The derivative in the Fig. 2b inset peaks sharply at 47 K; Zhao et al. see the same at 48 K [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-002
- **Summary:** Clear derivative peak.

### C-04: Fitted exponents

**Claim (verbatim).** "with the fitted power α = 1.1 and 1.3 for ρab(T) and ρc(T), respectively" (p. 4)

**Internal evidence.** In Fig. 2b the fit on the upper curve (rho_c, right axis) is labelled T^1.1 and the fit on the lower curve (rho_ab) T^1.3. The text gives 1.1 for rho_ab and 1.3 for rho_c, the reverse. Page 6 gives an ambient alpha of 1.2 'as mentioned above' (Fig. 4b, rho_ab, 2-10 K). Fit ranges are 2-20 K in Fig. 2b and 2-10 K in Fig. 4; no fit errors are given.

**Literature.** Xiao et al. report n of about 1.2 for in-plane rho, 2-20 K [C-001].

**Alternatives.** A labelling swap in either text or figure.

**Standard practice.** State range, rho0 and errors (P-11).

**Strongest reading.** Both exponents lie between 1.1 and 1.3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 against Fig. 2b
- **Would settle it:** State which exponent belongs to which direction.
- **Summary:** Text and figure labels assign the two exponents to opposite current directions.

### C-05: Non-Fermi-liquid behaviour

**Claim (verbatim).** "suggestive of an unusual NFL behavior in the AFM state." (p. 4; abstract 'non-Fermi-liquid behavior')

**Internal evidence.** The data show sub-quadratic rho(T) between 2 K and 10-20 K, less than one decade, with alpha 1.1-1.3 depending on direction and window. The sample is inside an ordered phase, and rho0 is a free parameter.

**Literature.** v. Loehneysen et al. note that an algebraic law is established only over a considerable temperature range and that crossover exponents may have little significance [C-009]. Xiao et al. independently find n of about 1.2 over 2-20 K [C-001].

**Alternatives.** Scattering from magnons of the ordered state, multiband crossover, disorder, or a Fermi-liquid regime below 2 K.

**Standard practice.** dln(rho - rho0)/dlnT against T, measurements to mK and under field (P-11).

**Strongest reading.** Resistivity is sub-quadratic from 2 to 20 K, reproducibly; a non-Fermi-liquid ground state is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 4b; C-001; C-009
- **Would settle it:** Resistivity from below 0.1 K to 20 K with the local exponent shown.
- **Summary:** Sub-quadratic resistivity is observed over under a decade; a non-Fermi-liquid state is not established.

### C-06: Hall coefficient from linear fits

**Claim (verbatim).** "The Hall resistivity is almost linear with the magnetic field applied. Therefore, the Hall coefficient (RH) can be well defined, and obtained by a linear fitting." (p. 4, Fig. 2c,d)

**Internal evidence.** rho_xy is linear (Fig. 2c), but the slopes do not give Fig. 2d. At 9 T: 1.8 K rho_xy = +5.65 microOhm cm gives R_H = +6.3e-9 m^3/C, Fig. 2d shows +12.8e-9; 50 K: -9.7 gives -10.8e-9, Fig. 2d -21.5e-9; 70 K: -8.6e-9 against -17.2e-9; 120 K: -4.6e-9 against -9.3e-9. The ratio is 2.0 (1.9-2.05) at every temperature checked from 1.8 to 220 K.

**Literature.** Xiao et al. describe antisymmetrisation with a factor 1/2 and find R_H of about -30e-9 m^3/C near 50 K [C-001]. The paper states no symmetrisation. That value is nearer Fig. 2d than Fig. 2c, but on a different crystal whose resistivity is three times larger, so it does not decide which panel is right.

**Alternatives.** A factor of two in antisymmetrisation, a wrong thickness, or a mislabelled axis in one panel.

**Standard practice.** P-6, P-9.

**Strongest reading.** Linearity, sign and temperature dependence stand; the magnitude of R_H is undetermined to a factor of two.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c against Fig. 2d
- **Would settle it:** Recompute R_H from the antisymmetrised raw data.
- **Summary:** Fig. 2d is twice the slope of Fig. 2c at all temperatures checked.

### C-07: R_H and multiple sheets

**Check.** The strong T dependence with an extremum at T_N (Fig. 2d) is compatible with multiband conduction and reconstruction; DFT shows several bands crossing E_F (Fig. 5). The wording is a suggestion. Anisotropic scattering could also contribute.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 5
- **Summary:** A hedged reading consistent with the data and band structure.

### C-08: Sign change confirms multiple sheets

**Claim (verbatim).** "The sign change in RH at about 20 K further confirms multiple FSS in the AFM state of Cs3V9Te13." (p. 5)

**Internal evidence.** R_H crosses zero near 23 K (the text says about 20 K).

**Literature.** Others see the same reversal [C-001, C-002].

**Alternatives.** Anisotropic or T-dependent scattering on a single non-circular sheet can reverse R_H; multiband conduction is the likelier reading.

**Standard practice.** Two-band analysis or quantum oscillations.

**Strongest reading.** Multiband conduction is likely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Quantum oscillations or ARPES of the Fermi surface.
- **Summary:** A sign change suggests, but does not by itself confirm, several sheets.

### C-09: Positive MR from field scattering

**Claim (verbatim).** "for H∥c, MR is positive at high temperatures, primarily due to additional carrier scattering by the external field." (p. 5)

**Internal evidence.** Fig. 2e inset: MR(9 T) is about -0.02% at 130 K and +0.42% at 140 K, a step between adjacent points, then flat near +0.4% to 260 K. The positive curves are close to linear in |H| above a few tesla. No other quantity in the paper changes at 130-140 K.

**Literature.** No source needed: by Kohler scaling, orbital MR goes roughly as (H/rho0)^2 at low field and would vary smoothly with T.

**Alternatives.** A change of measurement run, range or contact configuration, or an artefact of symmetrisation.

**Standard practice.** Repeat across 100-180 K on the same and another crystal (P-4).

**Strongest reading.** None: the positive branch is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e and inset
- **Would settle it:** MR(H,T) in fine temperature steps through 130-140 K on two crystals.
- **Summary:** An abrupt sign step and T-independent positive MR are not explained by ordinary field scattering.

### C-10: Negative MR and magnetism

**Claim (verbatim).** "Below 130 K, MR becomes negative albeit of a small absolute value. This suggests the role of magnetism" (p. 5)

**Internal evidence.** Below 130 K MR is 0 to -0.2% down to 20 K, reaching -0.6% at 1.8 K; onset coincides with the step of C-09, not with any magnetic scale.

**Literature.** Negative MR from suppression of spin fluctuations is a known mechanism (e.g. discussed for Ni3In [C-004]).

**Alternatives.** The same step-like instrumental cause as C-09; weak localisation.

**Standard practice.** As C-09.

**Strongest reading.** Negative MR below about 20 K is clear; its onset at 130 K is doubtful.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** As for C-09.
- **Summary:** The 130 K onset is a discontinuity with no counterpart in other data.

### C-11: In-plane MR and in-plane magnetism

**Claim (verbatim).** "Negative MR develops below TN, and the absolute MR values are almost one order of magnitude larger than those of H∥c. The result further suggests in-plane magnetism" (p. 5)

**Internal evidence.** At 9 T: H//ab -5.85% (1.5 K) against H//c -0.58% (1.8 K), a factor of 10; at 20 K -0.55% against -0.11%; at 40-50 K H//ab is near zero while H//c is -0.18% at 40 K. So the ratio holds only at low T, and 'develops below T_N' is visible mainly below about 30 K.

**Literature.** None needed.

**Alternatives.** Anisotropic spin-fluctuation or g-factor effects; current geometry relative to H.

**Standard practice.** P-8.

**Strongest reading.** At the lowest temperatures the negative MR is much larger for H//ab.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** State the temperature range of the factor of ten.
- **Summary:** The order-of-magnitude anisotropy holds only at low temperature.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
