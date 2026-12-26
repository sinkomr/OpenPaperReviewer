# Phase 3: Group A, Material and linear spectroscopy

### A-01: EDS stoichiometry

**Check.** No composition values, spectra or uncertainties appear in the text or appendix.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: II.A
- **Would settle it:** The EDS atomic fractions with uncertainties for the crystals used in the devices.
- **Summary:** No EDS numbers or spectra are shown.

### A-02: Phase purity from Raman and PL

**Check.** Fig. A1 shows the expected thiophosphate modes, which supports identity. Ref. [2] (opened) describes CuScP2S6 Raman modes only in its supplement, which was not read. A spot Raman spectrum and a PL spectrum dominated by sub-gap bands do not exclude minority phases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. A1; C-002
- **Would settle it:** Single-crystal or powder XRD of the device batch, or a side-by-side Raman comparison with a reference spectrum.
- **Summary:** Raman modes fit a thiophosphate identity; phase purity is more than this shows.

### A-03: Growth method

**Check.** II.A describes a reactive P2S5 flux growth with centrifuge decanting; III.A calls the flakes chemical vapor transport grown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: II.A; paper: III.A
- **Would settle it:** A statement of which crystals (flux or CVT) were used for each measurement.
- **Summary:** Methods describe P2S5 flux growth; results call the flakes CVT grown.

### A-04: Four transitions in all three spectra

**Claim (verbatim).** "Four optical transitions are identified as occurring at comparable energies in all three measurements." (III.B, p. 4)

**Internal evidence.** Delta R/R shows a clear dip near 2.38 eV. DB2 to DB4 are weak components under larger neighbours. In PL the four sit as small shoulders on the tail of the 2.01 eV band. The 1PA PR curve is a smooth monotonic rise with no visible maxima below 3.3 eV, and its fit is stated to be parametrized from the PL and Delta R/R energies (III.A). PL was taken at 150 K and the others (as far as stated) at room temperature, and no fit uncertainties are given.

**Literature.** None needed beyond the paper.

**Alternatives.** The 3.10 eV component of the PL (DB4) carries a narrow spike; 3.10 eV is twice the 800 nm photon energy used to drive the harmonic generator, and the 266/280 nm long-pass filters would transmit 400 nm (hypothesis, not tested in the paper). Fit components can absorb a sloping background.

**Standard practice.** P-3 and P-18 are not met: no uncertainties, not independent. (P-3, P-18)

**Strongest reading.** Delta R/R shows features near 2.38, 3.35 and 3.71 eV; further structure near 2.5 to 3.1 eV is compatible with all three data sets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.A; paper: Fig. 1a; paper: Table I
- **Would settle it:** Independent fits of each spectrum with free peak number and position, with uncertainties, and derivative (modulation) spectroscopy.
- **Summary:** One strong Delta R/R feature near 2.38 eV is visible; the other three rest on weak, coupled fits.

### A-05: Direct transitions from PL

**Claim (verbatim).** "The fact that these transitions show optical recombination as measured via PL suggests that they are direct band to band transitions" (III.B, p. 4)

**Internal evidence.** The four features are weak PL shoulders, excited at 4.66 eV, so upper states would be expected to relax before emitting. The arrows of Fig. A2 are placed by matching energy, which in a band structure with many nearly flat bands is possible at many k points. The paper calls the assignments preliminary (A.2).

**Literature.** Ref. [1] (abstract opened [C-001]) reports computed gaps of 2.23 eV for CuScP2S6; the abstract does not say direct or indirect.

**Alternatives.** Hot luminescence from indirect states, defect bands, or leaked excitation harmonics can give the same shoulders.

**Standard practice.** A direct gap is normally shown by the absorption edge form or by calculation with matrix elements. (P-6, P-9)

**Strongest reading.** Structure is seen near 2.34 to 3.13 eV; its direct or indirect character is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.B; paper: Fig. 1a; paper: Fig. A2
- **Would settle it:** An absorption-edge analysis (absolute absorption against energy) or momentum-resolved calculation with dipole matrix elements.
- **Summary:** Weak above-gap emission does not show that a transition is direct.

### A-06: Indirect assignment of IB1, IB2

**Check.** The 3.35 eV dip is the strongest feature in Delta R/R, and PL from states 1 eV above the lowest transitions would be weak whether direct or not. The wording is tentative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** Absorption strength of the 3.35 and 3.71 eV features.
- **Summary:** IB1 is the strongest Delta R/R feature, which does not suggest a weak indirect transition.

### A-07: Direct band gap of 2.35 eV

**Claim (verbatim).** "reveal CuScP2S6 to possess a direct band gap (Eg) of ≈ 2.35 eV" (I, p. 2 (abstract states the value))

**Internal evidence.** Delta R/R has a clear feature at 2.38 eV and the 1PA PR turns on near 2.1 to 2.3 eV. The PL (2.34) and PR (2.33) values come from weak or constrained fit components. No uncertainty is given; the three values span 0.05 eV across different temperatures.

**Literature.** Ref. [1] computes 2.23 eV (bulk) [C-001]; Ref. [2] quotes a 2.2 to 2.3 eV gap from earlier work [C-002]. Both are compatible with the value within DFT accuracy.

**Alternatives.** An exciton resonance or a higher direct transition above a lower indirect or weak edge would look the same.

**Standard practice.** P-18 and P-3 unmet. (P-3, P-9, P-18)

**Strongest reading.** CuScP2S6 has a strong optical transition near 2.35 to 2.4 eV and photocurrent onset in that region.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; paper: Table I; C-001; C-002
- **Would settle it:** Absorption spectrum of a flake of known thickness with an edge analysis, at one temperature.
- **Summary:** An optical feature near 2.35 eV is shown; that it is the fundamental direct gap is not.

### A-08: Higher-energy transitions

**Claim (verbatim).** "several higher energy interband transitions" (Abstract)

**Internal evidence.** Delta R/R shows distinct dips near 3.35 and 3.71 eV, and 1PA PR keeps rising through this range.

**Literature.** Not needed.

**Alternatives.** Thin-film interference in a 200 nm flake can shift or create reflectance features; not examined, which affects energies more than existence.

**Standard practice.** Energies lack uncertainties. (P-18)

**Strongest reading.** There is optical structure above the lowest edge, at least near 3.35 and 3.71 eV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Summary:** Delta R/R features near 3.35 and 3.71 eV are clear.

### A-09: Agreement with DFT

**Check.** The computed 2.23 eV bulk gap [C-001] is near the measured edge. The arrows of Figs. A2 and A3 are chosen to match measured energies, so they do not test the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. A2
- **Would settle it:** A quantitative comparison of computed absorption with the measured spectra.
- **Summary:** Gap magnitude agrees roughly; the peak-by-peak arrows are placed after the fact.

### A-10: Two sub-gap emission bands

**Check.** The two bands at 1.32 and 2.01 eV dominate the PL; a defect or self-trapped origin is offered as likely in III.B. The 1.32 eV band has an unexplained narrow notch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; paper: Table I
- **Summary:** Two strong sub-gap PL bands are plainly visible; their defect origin is plausible.

### A-11: Weak reflectance energies for SG1, SG4

**Check.** Table I lists Delta R/R energies of 1.30 eV (SG1) and 2.03 eV (SG4).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 1a
- **Would settle it:** Correct the text to the Table I values.
- **Summary:** Table I gives 1.30 and 2.03 eV.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
