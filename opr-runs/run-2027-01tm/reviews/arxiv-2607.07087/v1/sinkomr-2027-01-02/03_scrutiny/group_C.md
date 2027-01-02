# Group C

### C-01: ω2 departs from anharmonic decay

**Claim (verbatim).** "the low-frequency mode at 2.4 THz exhibits anomalous temperature dependence that cannot be described by anharmonic phonon-phonon scattering" (p. 1)

**Internal evidence.** Fig. 3(f): the decay rate rises at about 4.9×10⁻⁴ ps⁻¹/K between 40 and 100 K and about 1.3×10⁻⁴ ps⁻¹/K above 100 K (fits to digitized points). Any sum of Bose terms with positive coefficients is convex in T, so it cannot bend this way. This holds with ħν or hν. The 0.029 to 0.091 ps⁻¹ range is many times the error bars. Fig. 5(a,b) repeats the shape at five fluences.

**Literature.** Osterhoudt et al. [C-004] report a similar departure for low-energy modes in WP2.

**Alternatives.** Steady-state heating at low nominal temperature would compress the low-T axis and flatten the curve there; it is not quantified (A-06). A T-dependent background or overlap in the time-domain fit is not examined.

**Standard practice.** Residuals and fit-window tests (P-7).

**Strongest reading.** The ω2 decay rate, and less clearly its frequency, do not follow a positive-coefficient anharmonic law.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(f), 5(b)
- **Summary:** The concave step in the decay rate cannot come from positive-coefficient anharmonic terms.

### C-02: non-monotonic behaviour

**Claim (verbatim).** "Unlike the ω6 and ω7 modes, ω2 mode exhibited non-monotonic behavior with a critical point (∼100 K)" (p. 4)

**Internal evidence.** Fig. 3(e): the frequency data fall steadily from 2.416 to 2.388 THz. Fig. 3(f): the decay rate rises steadily from 0.029 to 0.091 ps⁻¹ (point-to-point reversals no larger than about 0.001 ps⁻¹, within reading and error). Only the dashed fitted phonon-electron component is non-monotonic. Fig. 5(a,b) data are monotonic too.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Text should match figures (P-9).

**Strongest reading.** Both quantities are monotonic with a change of slope near 100 K, as p. 5 itself says ("change in slope"). The departure from anharmonic decay (C-01) does not need non-monotonicity, so correcting the wording leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(e,f), Fig. 5(a,b)
- **Would settle it:** Correct the description, or show the data that turn over.
- **Summary:** The measured ω2 frequency and decay rate are monotonic; only a fit component turns over.

### C-03: phonon-electron interpretation

**Claim (verbatim).** "exhibited anomalous behavior, which can be interpreted as the contribution of phonon-electron scattering." (Abstract)

**Internal evidence.** Adding Γ_ph-e[f(ħω_a) − f(ħω_a+ħω0)] gives a good fit (Fig. 3(e,f)). ħω_a, which sets where the term peaks, is free and never reported. The published fit uses ħν: my fit of Fig. 3(f) returns Γ_ph-e ≈ 1.2 with ħ and ≈ 0.20 with h (ħω_a ≈ 155 K), equally well (rms 0.0008 ps⁻¹). So the shape survives the correction, the coefficients do not.

**Literature.** Osterhoudt et al. [C-004] used the same linewidth form for WP2, supported by band calculations and selection rules, which this paper does not provide.

**Alternatives.** Carrier density and chemical-potential changes with T, screening or dephasing, and heating are not tested; no mode or sample where the mechanism should be absent is modelled with it.

**Standard practice.** Reported ω_a with uncertainty, a band-structure reason for a resonant pair of bands, and an independent check (P-4, P-5, P-14).

**Strongest reading.** The data are compatible with a resonant interband electron-hole decay channel; the evidence is one fit with a free energy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e,f), Eqs. (8), (9); C-004
- **Would settle it:** Band-structure calculation of ω2 electron-phonon linewidth versus T, or a doping or chemical-potential control.
- **Summary:** A consistent description with a free, unreported energy, not an identification.

### C-04: Fermi-factor linewidth

**Check.** The difference f(initial) − f(final) is the standard golden-rule form for the linewidth and is what Osterhoudt et al. use [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard occupation factor for the linewidth.

### C-05: frequency-shift formula

**Claim (verbatim).** "the temperature dependence of frequency and decay rate, comprising the phonon-phonon scattering and phonon-electron scattering terms, can be given by the following phenomenological model" (p. 4)

**Internal evidence.** Eqs. (8) and (9) give the frequency shift and the linewidth the same Fermi-difference factor. The paper assumes parallel bands (p. 4, Fig. 4), so every transition has one energy separation.

**Literature.** Lazzeri and Mauri give the complex quantity whose real and imaginary parts are the frequency and linewidth, a sum of (f_m − f_n)/(ε_m − ε_n + ħω + iδ) over both band orderings [C-011]. For two parallel bands separated by Δ this is (f_i − f_f)[1/(ħω − Δ + iδ) − 1/(ħω + Δ + iδ)], so both parts carry the same temperature factor (derived by this review). Ref. [32] uses the same two equations without derivation [C-010].

**Alternatives.** Dispersive bands, a temperature-dependent chemical potential or thermal expansion would break the proportionality; none is examined (see C-03).

**Standard practice.** P-13. The ratio of the two coefficients, fixed by Δ and the broadening, is not discussed.

**Strongest reading.** A usable model within the stated parallel-band assumption, though the paper does not derive the frequency term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4, Eqs. (8), (9); C-011; C-010
- **Summary:** For idealized parallel bands both self-energy parts carry the same Fermi factor; the derivation is not shown.

### C-06: fit as support

**Check.** The fits follow the data, but with free ω_a, Γ0, ω0 and two coefficients per quantity (none of Γ0, ω0, ω_a reported for ω2), a good fit does not discriminate mechanisms. In favour, one Fermi factor serves both quantities, which is a consistency check under the parallel-band assumption (C-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e,f), Eqs. (8), (9)
- **Would settle it:** Report all parameters and covariances and compare with a competing model.
- **Summary:** Good fit shown; its support for the mechanism is limited.

### C-07: why only ω2

**Claim (verbatim).** "The reason why phonon-electron scattering contributes only to the ω2 mode is that the electron-phonon coupling of the ω2 mode is stronger than that of other modes." (p. 4)

**Internal evidence.** No coupling constant is measured or computed. The term was fitted only to ω2; ω3 to ω5 are not analysed, and ω6, ω7 fits did not test it. "Only" and "the reason" are not shown.

**Literature.** Hein et al. [C-003] see tr-ARPES band shifts for all four high-frequency modes and stress the shear-mode selectivity; they give no coupling constants. Whether an electron-hole decay channel exists also depends on band energies resonant with the mode, not only on coupling strength [C-004].

**Alternatives.** Availability of resonant states or selection rules could single out ω2.

**Standard practice.** Mode-resolved coupling calculation (P-5).

**Strongest reading.** ω2 may couple strongly; that is not shown to be why it differs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-003, C-004
- **Would settle it:** Computed mode-resolved phonon-electron linewidths for ω2 to ω7.
- **Summary:** No mode-resolved coupling or joint density of states is given.

### C-08: tr-ARPES citation

**Check.** Hein et al. report the largest Fourier peak of one band energy at 2.41 THz, but also shifts at 3.57, 4.00 and 6.35 THz, without normalizing to mode amplitude or extracting coupling [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Band shifts per unit lattice displacement for each mode.
- **Summary:** The source shows a 2.4 THz shift, not a uniquely strong coupling.

### C-09: g largest for lowest mode

**Claim (verbatim).** "excluding the shear mode (ω1) which is governed by anharmonic phonon decay [19], electron-phonon coupling matrix element g is largest for the lowest phonon mode" (p. 4)

**Internal evidence.** Eq. (7) has g ∝ ⟨ΔV_q⟩ sqrt(ħ/2Mω). The 1/√ω factor is only 1.6 between 2.4 and 6.3 THz, and the matrix element differs by mode and eigenvector, which is not evaluated.

**Literature.** He et al. [C-005] fit only the frequency of the low mode, not its linewidth, so "governed by anharmonic decay" is supported for frequency only.

**Alternatives.** None needed.

**Standard practice.** Matrix elements need a calculation.

**Strongest reading.** The prefactor favours lower frequencies, all else equal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (7), p. 4
- **Would settle it:** Calculated matrix elements.
- **Summary:** The 1/√ω prefactor does not rank mode-dependent matrix elements.

### C-10: lifetime argument

**Check.** 1/0.029 = 34 ps and 1/0.091 = 11 ps agree with Fig. 3(f), but ω6 reaches about 29 ps at low T, and a total lifetime does not split channels. In Fig. 3(f) near 133 K the phonon-electron temperature-dependent part (≈0.022 ps⁻¹) is less than the full anharmonic curve (≈0.049 ps⁻¹).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b,f)
- **Would settle it:** Separate channel magnitudes with uncertainties.
- **Summary:** A long total lifetime does not show anharmonic scattering is smaller.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05
- Registry changes made in this phase: none
