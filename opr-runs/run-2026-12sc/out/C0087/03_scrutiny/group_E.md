# Group E: Interpretation and significance

### E-01: gradients transfer from air to vacuum

**Claim (verbatim).** "Those gradients are mainly defined by the thermal conductivity and the distribution of the rf power deposition, thus (in a first-order consideration of temperature-independent thermal and electric conductivity) being only weakly dependent on absolute temperature levels" (Abstract)

**Internal evidence.** No calculation or measurement is shown. The argument leaves out surface loss, which the listing abstract adds ('heat-loss mechanisms') and the conclusion says is not demonstrated (p. 11). Reviewer's estimate (05_methods.md): for a steady temperature mode of wavenumber q on a wall of conductivity k and thickness t with surface coefficient h, amplitude ∝ 1/(k t q² + h). With k t ≈ 0.15 W/K, h ≈ 8 W/m²K, removing h raises the amplitude by about 5 percent for iris-to-equator structure, 14 percent for azimuthal structure, by about 20 percent for alternate-cell structure, and by up to several times for end-to-centre structure.

**Literature.** Wall thickness 2.8 mm [C-002]; k of Nb at 300 K (about 54 W/mK) is recalled.

**Alternatives.** The authors could point to the stated first-order condition and to p. 11, but the abstract still asserts accessibility in air. In vacuum, end conduction and radiation shields, temperature-dependent surface resistance and frequency detuning [C-003] also reshape the profile. In the first 20 min, far from steady state at metre scales, the pattern is set mainly by local deposition and heat capacity, which favours transfer for short runs only.

**Standard practice.** P-15.

**Strongest reading.** Short-range (iris-to-equator and azimuthal) differences are probably insensitive to the loss mechanism; the end-to-centre part, which contributes to the 14 K, is not shown to be.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 1, 11; C-002
- **Would settle it:** The same run in vacuum with PT100s, or a thermal simulation with both boundary conditions.
- **Summary:** Plausible for short-range structure; end-to-centre differences depend on surface loss and boundaries.

### E-02: analytical investigations

**Claim (verbatim).** "Preliminary analytical investigations suggest that no major changes in the temperature distribution are expected under these modified boundary conditions." (Summary, p. 11)

**Internal evidence.** The investigations are not shown and are said to be under way.

**Literature.** None cited.

**Alternatives.** See E-01: the estimate there suggests changes are small for local structure but not for long-range structure.

**Standard practice.** P-15.

**Strongest reading.** The authors expect no major change; no evidence is given here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: p. 11
- **Would settle it:** Publication of the analysis.
- **Summary:** The analysis referred to is not in the paper.

### E-03: π mode the most promising

**Claim (verbatim).** "the four highest-frequency modes of the first TE-like dipole passband were analysed, with the π mode emerging as the most promising due to its spatial power distribution." (Summary, p. 10)

**Internal evidence.** Fig. 7 gives nearly equal energy density in all cells for π and strongly modulated distributions for the other three. Measured: π contour 10.6 K over the cells (Fig. 15) against about 22 and 17 K for 7π/9 and 6π/9 (Figs. 16, 17), and π equator maxima spread less between cells than 8π/9 (Figs. 10, 12). π also has the lowest reflection at port R.

**Literature.** Not applicable.

**Alternatives.** Mode mixtures could do better than any single mode; the claim ranks single modes.

**Standard practice.** P-6: powers differ between runs (127 to 165 W), but the ratios of spans remain after scaling by power.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7, 15–17
- **Summary:** Simulation and measurement both rank π as the most uniform single mode.

### E-04: single-mode use unsuitable

**Check.** The strongly non-uniform profiles (Figs. 12, 16, 17) support this for the purpose of uniform baking. Use in alternation is offered only as a potential.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured profiles are strongly non-uniform.

### E-05: asymmetry from field flatness

**Claim (verbatim).** "This could explain the observed asymmetric heating of the cavity towards the TTF / HOM (R) coupler side." (Summary, p. 11)

**Internal evidence.** Fig. 15 is hotter toward one end. The dipole-mode field flatness was not measured (stated on p. 11), and the cited observation concerns the fundamental passband.

**Literature.** [8] not opened [C-004].

**Alternatives.** Feeding always from HOM (R): the drive port itself and its feedthrough dissipate near that end; unequal end-cell tuning; convection or the support. Swapping the feed to HOM (L) with the rotary switch would separate these (P-4).

**Standard practice.** P-4.

**Strongest reading.** The asymmetry is observed; its cause is not established. The text hedges with 'could'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 15
- **Would settle it:** Repeat the π run fed from HOM (L).
- **Summary:** A possible cause, not tested against feed-port heating, which a port swap would check.

### E-06: hot end cells compensate end losses

**Claim (verbatim).** "A higher rf power deposition in the end cells may therefore help compensate for these additional heat losses and contribute to a more uniform temperature distribution." (Summary, p. 11)

**Internal evidence.** No model or measurement with beam pipes attached is given.

**Literature.** Not applicable.

**Alternatives.** Compensation could over- or under-correct; end-cell heating of the size seen may exceed the added conduction.

**Standard practice.** P-6.

**Strongest reading.** A design idea, not yet tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11, no data
- **Would settle it:** A thermal model or run with beam pipes and their heat leak.
- **Summary:** Offered as a possibility with no calculation.

### E-07: finer detail than point sensors

**Check.** A mm-scale image resolves the narrow iris peaks of Fig. 15, which one sensor per equator cannot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The iris peaks would be missed by equator sensors.

### E-08: HOM antennas as power input

**Check.** Fig. 6 shows reflection below −8 dB at port R for four modes. Independent work feeds 1.3 GHz 9-cell cavities through HOM couplers on these passbands for plasma ignition [C-001], which supports the idea and should be cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured coupling supports it; prior use of HOM couplers as inputs is not cited.

### E-09: fundamental power coupler limitation

**Check.** Berrutti et al. report |Γ|² ≈ 0.99 for the fundamental passband through the FPC at room temperature [C-001]. The authors' own [8] was not opened (publisher refused access) and [9] could not be reached [C-004, C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An independent source reports the same mismatch at room temperature.

### E-10: thermal treatments improve Q0

**Check.** Read Posen et al. as a preprint [C-006], Ito et al. [C-008] and Tamashevich et al. [C-007]; each reports Q0 gains after heat treatment. [3] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established, and confirmed in three opened sources.

## Group E summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
