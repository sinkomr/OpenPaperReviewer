# Group D: Fluctuation interpretation and model

### D-01: inconsistent with a static polarized configuration

**Claim (verbatim).** "This behavior is inconsistent with a static polarized configuration" (Abstract; p. 4–5)

**Internal evidence.** A static, fully polarized, non-interacting β site predicts the G1→E(1) line at 10.12 meV at 14 T (my diagonalization with Table I, including the 0.94 B component transverse to the local axis; the paper's own arrow gives ≈ 10.1). The data put the weight at 9.2 ± 0.1 meV (C-02). The same calculation reproduces the α line to 0.16 meV (C-01), so the framework is not failing in general.

**Literature.** None needed.

**Alternatives.** The statement is limited to a static polarized configuration. It does not exclude static unpolarized or distorted configurations, which are treated in D-02.

**Standard practice.** The calculation of the expected line positions is the right control; the full calculation is not shown, only arrows (P-24).

**Strongest reading.** Static, fully polarized, single-ion Zeeman behaviour of the β sites is excluded at the 0.9 meV level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Table I; C-02
- **Summary:** the data sit about 0.9 meV below the static single-ion β position, which my calculation reproduces; the claim is worded narrowly enough to stand.

### D-02: detection of fluctuating kagome-plane moments

**Claim (verbatim).** "Here we demonstrate a detection of magnetic moments fluctuating in kagome planes in Pr2 Zr2 O7 under [111] magnetic field at 2 K using Raman scattering spectroscopy." (Sec. I, p. 2; Title)

**Internal evidence.** The evidence is one set of spectra at one temperature (2 K) and one field direction, a model whose broadening mechanism is questioned in D-05, and the statement that the model "illustrates the main result" qualitatively (p. 6). The paper concedes that "at 14 T the 'upper' Gβ2 level has negligible thermal population" and that "we cannot exclude thermal effects completely". Its model puts the line at the exchange-averaged position ωm, which corresponds to equal time weight of up and down β moments, a vanishing mean β moment. The magnetization in Fig. 4 asks for the opposite at 7 T: with the single-ion α moment of 2.77 µB (my calculation with Table I) or 2.46 µB (the same calculation scaled to the 2.45 µB Ising moment of C-001), M[111] = 1.17 ± 0.02 µB needs the β sites to carry (1.17 − M_α/4)/0.75 = 0.64 or 0.74 µB per ion, i.e. 65 % or 85 % of their single-ion values (0.98 or 0.87 µB). The Raman line at 14 T, on the other hand, shows a shift of 0 ± 0.1 meV of 0.9 expected, i.e. at most about 20 % of the static polarization if the line position tracked the mean moment. The two are measured at different fields and the paper does not reconcile them.

**Literature.** [14] is the precedent (C-003): in Nd2Zr2O7 the dynamic kagome ice appears at fields where the interactions (about 1 K) compete with the Zeeman energy and below full polarization; here the Zeeman energy of the β moment is about 17 K at 14 T (1.48 meV). The paper itself calls fluctuations "at 14 T and with the high frequency of 2 meV" "an unconventional result" and notes that "most of the energy scale of the interactions are expected to be on the order of 1 K" (p. 7).

**Alternatives.** (a) Orientation and transverse-field disorder: excluded for the shift (C-05). (b) A static field-induced lattice distortion that treats β and α sites differently (the paper itself invokes a possible deformation of the environment above 11 T for [100]; magnetostriction in this compound is the subject of [11]); not tested. (c) A field-dependent lifetime of the E(1) final level through coupling to phonons, which the authors' own earlier work on this compound stresses for the CEF lines [17]; not tested. (d) Static molecular fields from neighbours: small against 1.48 meV unless interactions are far larger than the 1 K scale the paper quotes; not tested. (e) A non-CEF feature at the same energy; not excluded. Items (b) to (e) are possibilities for the reviewer to raise; I have no evidence for any of them.

**Standard practice.** A fluctuation claim is normally tested with temperature dependence (a rate that follows a bath or an activation energy), field-direction dependence away from [111], and a second probe sensitive to dynamics (P-13, P-27). None is shown; the B ∥ [111] data exist at one temperature only.

**Strongest reading.** At 2 K the β line of the 9 meV transition does not follow the static Zeeman shift and broadens with field; a stochastic modulation of the transition energy is one mechanism that does this, and the data do not distinguish it from the alternatives.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,e; p. 6–7; C-003; Topic 2 of `05_methods.md`
- **Would settle it:** the temperature dependence (for example 2 to 20 K) and field-angle dependence of the β line at fixed field, with fits.
- **Summary:** the anomalous β line is established; its assignment to fluctuating moments rests on a model with the problems in D-05, without a test that separates it from static alternatives.

### D-03: motional-narrowing description with meV rate

**Claim (verbatim).** "is captured phenomenologically by a motional-narrowing description in which the kagome plane moments fluctuate between Zeeman-split levels on a meV timescale." (Abstract; Sec. II.C)

**Internal evidence.** Eq. 3 with ωf as the only adjustable parameter gives the asymmetric broad β line (Fig. 3e) at ωf = 2 meV; Fig. 3d shows the dependence on ωf at 8 K and 14 T. Inputs Γ, ωm and the line weights are not given; ωf was not fitted with an uncertainty (the paper says better agreement "could be achieved through small variations of ωf, introduction of a broader distribution of fluctuation frequencies, or field-dependent modification of the natural linewidth", so the 2 meV is not tightly constrained). "A meV timescale" is an energy; 2 meV corresponds to ħ/(2 meV) = 0.33 ps. The model also describes coalescence of two lines, not narrowing in the usual sense; at 2 meV and fields below about 7 T the exchange is fast against the 0.2–0.7 meV splitting.

**Literature.** [23] (not opened) is the standard source for the line-shape method; [24], [25] are applications to charge fluctuations in organic salts. Neither was opened, so applicability to a CEF line of a 4f ion is not checked.

**Alternatives.** The same broad line can be built from a distribution of static positions with no dynamics; the model does not exclude it.

**Standard practice.** State all inputs, fit, give uncertainty, and test the rate against temperature (P-2, P-3, P-26).

**Strongest reading.** A two-state exchange line shape with an exchange energy of order 1 to 4 meV (Fig. 3d) reproduces the qualitative form of the β line; the numerical value 2 meV has no stated uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Fig. 3d,e, p. 6
- **Would settle it:** a fit of the field series with all inputs stated and a rate uncertainty, at several temperatures.
- **Summary:** the model reproduces the qualitative line form with a rate of order meV; inputs are unstated, the rate is not fitted and the model's physics is questioned in D-05.

### D-04: line shape well reproduced by ωf = 2 meV

**Claim (verbatim).** "The broad, asymmetric line shape of the Gβ1,2 → E(1) excitation is well reproduced with ωf = 2 meV (see Fig. 3e)." (p. 6)

**Check.** The paper concedes that the modelled maximum moves up by about 0.3 meV to 14 T while the data show "minimal shift". My reconstruction of Eq. 3 (Γ = 0.7 meV, ωm = 9.3 meV, β half-splitting 0.72 meV at 14 T; see Topic 2) gives a peak that moves from 9.31 to 9.54 meV between 2 and 14 T and a FWHM growing from 0.74 to 1.55 meV, in line with the description and the figure. The comparison is by eye, with offset waterfall plots and no residual; two features (peak drift, the second structure near 11.4 meV in Fig. 3e that includes the α line) differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** the model reproduces the broad asymmetric form qualitatively; "well" is by eye and the paper itself notes a 0.3 meV peak drift the data lack.

### D-05: the model remains valid for CEF excitations

**Claim (verbatim).** "This simplified model neglects the possible collective nature of kagome ice excitations; however, it remains valid for crystal-field excitations, which are inherently local in character." (p. 6)

**Internal evidence.** A local probe is a fair reason to describe the line by a single-site correlation function, so the neglect of collective effects is not the point at issue; but locality alone does not show that this two-level implementation, Eq. 3 with its thermal weights, is valid in the 14 T, 2 K regime, and the paper offers no other evidence for it. My reconstruction says it is not valid there. In Eq. 3 the exchange is symmetric (off-diagonal −ωf/2 and equal diagonal terms), which corresponds to equal rates up→down and down→up; the intensities, by contrast, are weighted with unequal thermal populations (a_down ≈ 2 × 10⁻⁴ at 14 T and 2 K). For a stochastic process in contact with a bath at 2 K the rates must obey detailed balance (k_up→down / k_down→up = a_down / a_up); a rate of 2 meV from a level 1.48 meV below to one above is not available from a 0.17 meV thermal bath. Calculation (Topic 2): with Eq. 3 as printed the 14 T, 2 K line has FWHM 1.55 meV and its peak at 9.54 meV (static: 0.70 meV, 10.02 meV); with the same ωf = 2 meV but detailed-balance rates the line is unchanged, FWHM 0.70 meV, peak 10.02 meV. The broadening and the missing shift in Fig. 3e therefore come from the symmetric-rate assumption, not from the thermal populations the paper says it uses. The paper itself notes that the upper level "has negligible thermal population" at 14 T (p. 7). My reconstruction assumes Γ = 0.7 meV and the form I read from Eq. 3 (a^T M⁻¹ a); with weights not squared (a^T M⁻¹ 1) the 14 T result is FWHM 1.26 meV and peak 9.42 meV, so the conclusion does not depend on that ambiguity. The result is also independent of the size of the rate: in Phase 7 an independent implementation of the detailed-balance form (rate matrix with columns summing to zero, I = Re 1ᵀ M⁻¹ a, checked against a time-domain calculation) gave, for every rate from 0.01 to 10⁴ meV, an extra width at 14 T and 2 K of at most 0.0004 meV and no shift of the peak (at 7 T at most 0.012 meV). No thermal-bath rate can therefore produce the broad line at 9.2 meV; a line there needs the equal time weights of the two Zeeman states that the symmetric rates imply, which the paper's thermal weights and its magnetization (D-02, E-02) do not allow.

**Literature.** The paper's references [24], [25] (organic Mott insulators) were not opened. The detailed-balance requirement is a property of the model, not a literature claim.

**Alternatives.** A rate that does not obey detailed balance would require a non-thermal drive; none is proposed. A two-level treatment of an excited-state lifetime, instead of ground-state flips, would be a different model.

**Standard practice.** An exchange model should state its rates and satisfy detailed balance (P-26).

**Strongest reading.** Eq. 3 yields a broad β line, but only through an exchange-rate assumption inconsistent with the 2 K thermal populations the model itself quotes, so it does not establish a fluctuation mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, p. 5–7; Topic 2 of `05_methods.md`
- **Would settle it:** a model with detailed-balance rates and a stated physical origin of the rate, fitted to the field and temperature series.
- **Summary:** in my reconstruction the 14 T, 2 K broadening of Eq. 3 comes from symmetric exchange rates, and vanishes when rates obey detailed balance.

### D-06: the spectroscopic evidence is robust

**Claim (verbatim).** "the spectroscopic evidence of the fluctuations of Pr3+ magnetic moments in kagome planes up to the highest measured field of 14 T is robust." (p. 7)

**Internal evidence.** Robustness would need repetition, a second temperature, a second crystal and tests of alternatives. The paper shows one spectral series at 2 K (Fig. 3c) and states that the model is "more complex than a modeled spectrum" (p. 7), that thermal effects cannot be excluded completely, and that its simulated peak drift disagrees with the data. The data are robust against orientation and transverse-field disorder (C-05); against the other alternatives in D-02 no test is shown. In the same paragraph the paper writes that "Raman scattering on CEF excitations cannot distinguish between local and collective behavior".

**Strongest reading.** The narrower statement that holds is that the anomalous β line is a robust feature of this crystal's 2 K spectra up to 14 T against the two disorder sources named (C-05) and against an energy-axis or field-calibration error (the α line in the same spectra follows its calculation; the paper writes, p. 4, that this "confirm[s] that our data are robust in terms of the size of magnetic field, measured Zeeman splitting, and orientation of the sample", though the α line is insensitive to tilt and so does not test the orientation of the β sites, Topic 1 of `05_methods.md`); that this is evidence of fluctuations, and robust evidence, is not shown: its dynamical origin is plausible and untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6–7; Fig. 3c
- **Would settle it:** the measurements listed under D-02.
- **Summary:** the anomaly is robust against disorder and calibration errors; one series at one temperature, a model with acknowledged mismatches and untested alternatives do not make the evidence for fluctuations robust.

### D-07: fluctuations only for kagome planes in [111]

**Claim (verbatim).** "Importantly, the observed high frequency fluctuations are present only for the moments in kagome planes in B ∥ [111]. In the configuration with B ∥ [100], transitions from the thermally populated levels, as well as those between the levels in a Zeeman-split doublet, are understood well in a static ωf =0 regime." (p. 7)

**Check.** The contrast in behaviour is shown: [100] lines are narrow (0.4 to 0.7 meV; Table II lists 0.5 meV for E(1) at 14 T) and shift with the Zeeman calculation, and the α line in [111] is "well-defined"; only the β line departs (C-02). The word "fluctuations" carries the interpretation of D-02. The [100] sites all have the same angle to the field (54.7°), so the data do not test sites with 70.5° in [100]; that is intrinsic to the geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Table II; Figs. 1–3
- **Summary:** only the β line is anomalous, and the [100] and α lines are static to the Zeeman calculation; calling the anomaly "fluctuations" inherits D-02.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03 (E-02, E-03, E-05, E-07)
- Registry changes made in this phase: none
- Phase 7: D-06 changed from Unsupported to Partially Supported (the block's own strongest reading is a narrower statement that holds; see 07_verification.md, sections 5 and 6)
