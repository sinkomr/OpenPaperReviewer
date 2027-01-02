# Group B: samples, spectra and lineshape model

### B-01: sample doping

**Check.** p = 7×10^11 cm^-3 with a 77 K hole mobility near 4×10^4 cm²/Vs (the order reported for this grower's material [C-012]) gives about 220 Ω cm, inside the stated 10²-10³ Ω cm. Ref. [16] describes a different, more compensated crystal; the paper cites it for growth details only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-012
- **Summary:** Carrier density and resistivity are mutually consistent.

### B-02: excitation-area check

**Claim (verbatim).** "despite a difference of more than three orders of magnitude in excitation area, the PL intensities and linewidths varied by less than 50%." (Sec. III)

**Internal evidence.** No spectrum, power or width from the two optics is shown.

**Alternatives.** Diffusion setting the volume explains a weak area dependence. It does not show that the volume is independent of power.

**Standard practice.** Show ΓL and I against power for both optics (P-12). A 50% change in ΓL is not small: it is a factor 2.2 in power at exponent 0.53.

**Strongest reading.** Reported, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, no data shown
- **Would settle it:** the power series repeated with the objective.
- **Summary:** The area test is described but no data are shown.

### B-03: LO replica

**Claim (verbatim).** "Figure 1(a), measured at low excitation and lowest decoherence rate, clearly displays the LO-assisted replica" (Sec. IV)

**Internal evidence.** Fig. 1(a) has a shoulder below the LA line near 0.712 eV that the fit assigns to LO; the LO components are far below the total. No fit without LO or residual is shown.

**Literature.** Thomas et al. 1979 resolved the LO replica [C-008], as the paper says in Sec. IV E. The abstract of [19] does not mention an LO line [C-006], so the stated agreement with it was not checked.

**Alternatives.** A lineshape-model deficiency on the LA low-energy wing could mimic part of the shoulder.

**Standard practice.** Show residuals with and without the component (P-8).

**Strongest reading.** A shoulder consistent with the known LO replica is visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); C-008
- **Would settle it:** residuals of fits with and without LO.
- **Summary:** LO appears as a shoulder separated by the fit, not as a resolved line.

### B-04: selection rules

**Claim (verbatim).** "the matrix elements are independent of exciton momentum to leading order for LA- and TO-assisted transitions (allowed) and linear in momentum for TA- and LO-assisted transitions (forbidden) [9]." (Sec. IV A)

**Internal evidence.** Used in Eq. (8): TO is fitted as purely allowed.

**Literature.** Thomas, Blount and Capizzi (Ref. [29]) report that the TO line has both allowed and forbidden components [C-008]. The abstract of [9] does not address selection rules [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Include the forbidden TO term or show it is negligible (P-13).

**Strongest reading.** LA is allowed, TA and LO forbidden, TO predominantly or partly allowed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** a TO fit with an added E^(3/2) term.
- **Summary:** The paper's own Ref. [29] reports a forbidden part of TO that the model omits.

### B-05: splitting from lineshape

**Claim (verbatim).** "A simultaneous fit of 18 spectra with ∆X common to all spectra yields ∆X = 0.77 ± 0.05 meV." (Sec. IV B)

**Internal evidence.** Two of the 18 spectra are shown (Fig. 2); the shoulder is weak. No correlation with ΓL or T is given, and the ± 0.05 meV basis is not stated.

**Literature.** Frova et al. report strong nonparabolicity of the split exciton bands and 1.01 ± 0.03 meV [C-007]; the present model is parabolic.

**Alternatives.** The fitted splitting can absorb model error in the density of states, since both reshape the line near its peak.

**Standard practice.** Quote the model dependence (P-2, P-8).

**Strongest reading.** Within a parabolic two-doublet model the data prefer 0.77 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Sec. IV B; C-007
- **Would settle it:** refit with a nonparabolic density of states.
- **Summary:** A model-dependent value with statistical uncertainty only.

### B-06: splitting from intensity ratio

**Claim (verbatim).** "r = exp(−∆X /kB T ), gives ∆X = 0.7 ± 0.2 meV, consistent with the lineshape value" (Sec. IV B)

**Internal evidence.** No ratio-against-temperature data are shown. T and r come from fits of the same spectra, so this is not independent of B-05.

**Alternatives.** Unequal transition strengths would shift the value.

**Standard practice.** Plot ln r against 1/T (P-9).

**Strongest reading.** Reported as a consistency check.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV B, no data shown
- **Would settle it:** the ln r against 1/T plot.
- **Summary:** No data are shown for the second estimate.

### B-07: incompatibility with 1.01 meV

**Claim (verbatim).** "our PL spectra are incompatible with a splitting of 1.01 meV: fixing ∆X at this value leaves systematic residuals and degrades the fit." (Sec. IV B)

**Internal evidence.** No residuals, χ² or comparison fit are shown.

**Literature.** Ref. [25] obtained 1.01 meV from a treatment with nonparabolic dispersion [C-007], which the present lineshape lacks. Kamerman and Feldman fit Ge free-exciton PL with nonparabolicity and collision broadening [C-010].

**Alternatives.** The residuals may show that 1.01 meV is incompatible with the parabolic model, not with the spectra.

**Standard practice.** Show both fits (P-8, P-13).

**Effect on conclusions.** A side comparison; no conclusion in the abstract or Sec. VIII rests on it, and Sec. IV B itself leaves the origin of the discrepancy open.

**Strongest reading.** In the authors' model 0.77 meV fits better.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B; C-007; C-010
- **Would settle it:** residuals at both values, with and without nonparabolicity.
- **Summary:** The disputing fit is not shown and its model omits the nonparabolicity Ref. [25] reports.

### B-08: instrumental width

**Check.** σ = 0.09 meV is a FWHM of 0.21 meV, matching the stated 0.2 meV resolution. It is small against most ΓL values and comparable to the lowest (0.44 meV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Secs. III, IV C
- **Summary:** Consistent with the stated resolution.

### B-09: Lorentzian broadening established

**Claim (verbatim).** "It establishes that the broadening is Lorentzian, as expected for homogeneous dephasing, and supports interpreting ΓL in terms of the coherence time T2 ." (Sec. IV D)

**Internal evidence.** Fig. 3 is a good internal test: TO/LA temperature ratio 0.93-1.00 with Lorentzian and 1.09-1.48 with Gaussian broadening; the TA control averages 0.97. The Lorentzian TO points stop at 17.4 K while the Gaussian ones reach 22 K. The abstract's ratios recompute from the plot.

**Alternatives.** A Voigt with a fitted Gaussian part, a forbidden TO term (B-04) or nonparabolicity were not tried. The large widths, far above the 0.09 meV instrumental σ and growing with power, are hard to explain by static inhomogeneity.

**Standard practice.** Compare residuals numerically (P-8).

**Strongest reading.** A Lorentzian describes the excess broadening much better than a Gaussian over 12-17 K; homogeneous broadening is the natural reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** a free Voigt fit across the whole power series.
- **Summary:** Lorentzian clearly beats Gaussian, over a narrower range and fewer alternatives than "establishes" implies.

### B-10: model reproduces spectra

**Check.** Fig. 1 shows agreement over about three decades with tail deviations that the caption states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Good fits in Fig. 1, with stated tail deviations.

### B-11: phonon separations

**Check.** Differences from the quoted neutron values: TO−LA 0.11 meV (0.7σ), LO−LA 0.41 meV (1.3σ), LA−TA 0.41 meV (2.6σ). The statement matches. The neutron values are taken as the paper quotes them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III, Sec. IV E
- **Summary:** Differences recompute as described.

### B-12: replica energies and intensities

**Claim (verbatim).** "yields the relative energies and intensities of the four replicas listed in Table III. Uncertainties reflect the spread over several spectra." (Sec. IV E)

**Internal evidence.** TA and LO are forbidden (E^(3/2)) and LA allowed (E^(1/2)) in Eq. (8), so their integrated ratio to LA should grow about linearly with T if the prefactors are constant. Table III gives one value each, with 8% uncertainty on TA, although spectra span several to 27 K. No temperature is stated.

**Literature.** Thomas et al. 1979 found the LO replica more intense than the TA replica [C-008]; Table III has LO 0.017 ± 0.005 below TA 0.025 ± 0.002. The paper cites that work and does not note the reversal.

**Alternatives.** Spectrometer or detector response across 0.70-0.74 eV (no intensity calibration is described); the difference in conditions from [29]; LO/LA correlation in the fit.

**Standard practice.** State the temperature and the response correction (P-2).

**Strongest reading.** The energies are measured; the intensity ratios are values at unstated conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table III, Eq. (8); C-008
- **Would settle it:** ratios against temperature with a response-corrected spectrum.
- **Summary:** Intensity ratios lack a temperature and reverse the LO/TA order of Ref. [29].

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
