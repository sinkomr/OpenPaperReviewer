# Phase 3: Group B, Single-electron sensitivity and resolution

### B-01: Single-pair sensitivity in a 40 g crystal

**Claim (verbatim).** "With this architecture, we demonstrate single e-h pair sensitivity in a 40-g Ge crystal" (Sec. I, p. 2; Sec. VI)

**Internal evidence.** Figs. 2, 3(b,c) show it. The mass is given as 40.5 g in App. A for a 30 mm x 10 mm cylinder; that cylinder holds 7.07 cm3 x 5.32 g/cm3 = 37.6 g, less with rounded edges. A height near 10.8 mm would give 40.5 g. The difference does not affect the result.

**Literature.** A 38 g figure is quoted for RICOCHET crystals of the same nominal size [C-005].

**Alternatives.** None credible for the resolved peaks.

**Standard practice.** Adequate. (P-10, P-21)

**Strongest reading.** As written; the crystal is about 38-40 g depending on which of mass or dimensions is right.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; App. A
- **Summary:** Demonstrated; the stated mass and dimensions differ by about 8%.

### B-02: Baseline resolution below 0.1 pair

**Claim (verbatim).** "the first demonstration of an HPGe detector achieving single e-h pair sensitivity with a baseline resolution below 0.1 e-h pairs (rms)." (Sec. III, p. 4 (resolution part))

**Internal evidence.** Zero-peak FWHM read from Fig. 2 is 0.17 ± 0.01 e-h, sigma 0.072, matching Eq. (2)'s 0.073. Fig. 2 uses the template amplitude. The integral analysis of Fig. 3(c) is about twice as broad at one pair (FWHM about 0.39 e-h), so the figure quoted is analysis-dependent and the choice should be stated. No uncertainty is given.

**Literature.** Si devices reach about 0.1 pair [C-002].

**Alternatives.** Selection on laser-triggered traces does not bias a fixed-time template amplitude.

**Standard practice.** Trigger efficiency and threshold would be normal additions. (P-3, P-9, P-11)

**Strongest reading.** Below 0.1 pair rms at 50 V with template fitting.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Eq. (2)
- **Summary:** Pedestal width read from Fig. 2 confirms 0.07 pair rms.

### B-03: First HPGe demonstration

**Claim (verbatim).** "To our knowledge, this represents the first demonstration of an HPGe detector achieving single e-h pair sensitivity" (Sec. III, p. 4)

**Internal evidence.** Novelty claim, hedged.

**Literature.** Searches found earlier Ge NTL results without resolved pair peaks: EDELWEISS, 0.53 pair rms [C-001]; SELENDIS, single pairs inferred from a Poisson fit but not resolved [C-006]; CRYOSEL, sensor still short of single-electron sensitivity [C-007]. No earlier resolved-peak HPGe result was found.

**Alternatives.** An unpublished or missed result cannot be excluded.

**Standard practice.** SELENDIS would be a fair citation next to this claim. (P-12)

**Strongest reading.** The first resolved single-pair peaks in an HPGe detector that this search found.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-006; C-007
- **Summary:** No earlier resolved single-pair spectrum in HPGe was found; SELENDIS reported unresolved single pairs.

### B-04: Noise bias-independent; 0.06 pair at 90 V

**Claim (verbatim).** "No excess noise is observed as the NTL voltage increases from 0 to 90 V, leading to a monotonic improvement in signal-to-noise ratio and a baseline resolution of 0.06 e-h pairs at 90 V." (Sec. III, p. 4)

**Internal evidence.** No noise-versus-bias data or 90 V spectrum is shown. With eps_NTL = 0.08 at 90 V (App. D) one pair is 0.08 x 90 = 7.2 eV in the TES. Eq. (1) then gives a zero-pair (baseline) width of 0.325/7.2 = 0.045 pair and a one-pair width of (0.325 + 0.016 x 7.2)/7.2 = 0.061 pair. The quoted 0.06 is therefore consistent with Eq. (1) as a one-pair width, and conservative as a baseline value.

**Literature.** Not applicable.

**Alternatives.** The paper does not say which width 0.06 is.

**Standard practice.** A table of noise and eps_NTL against bias is the normal support. (P-3, P-16)

**Strongest reading.** Eq. (1) and the measured efficiency imply a resolution of 0.06 pair or better at 90 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); App. D
- **Would settle it:** Plot baseline rms (eV) and eps_NTL against bias.
- **Summary:** About 0.06 pair follows from Eq. (1) and the efficiency; bias-independent noise and the 90 V data are not shown.

### B-05: Linear resolution law

**Claim (verbatim).** "For bias voltages VNTL ≳ 50 V, the Gaussian component of the e-h peaks exhibits an rms width that depends only on the phonon energy transmitted to the TES, ETES , and is well described by" (Sec. III, p. 4, Eqs. (1)-(2))

**Internal evidence.** Eq. (2) agrees with the Fig. 2 widths by eye at 0-4 pairs, and Eq. (1) divided by 4.35 eV per pair reproduces it. No width-versus-energy plot, data at other biases, fit range or coefficient uncertainties are given, so 'depends only on' cannot be checked.

**Literature.** Not applicable.

**Alternatives.** Quadrature addition of a baseline and a term growing with energy may fit as well.

**Standard practice.** Show widths against E_TES for several biases. (P-3, P-16)

**Strongest reading.** At 50 V, widths of the low-occupancy peaks are close to 0.073 + 0.016 Q.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Eqs. (1)-(2)
- **Would settle it:** The width-versus-energy data for at least three biases with fit uncertainties.
- **Summary:** Consistent with Fig. 2 at 50 V; bias-independence and the linear form are not shown.

### B-06: Peaks unresolved above about 20 pairs

**Claim (verbatim).** "with individual e-h peaks no longer resolvable above approximately 20 e-h pairs in the present device." (Sec. III, p. 4)

**Internal evidence.** Peaks are shown up to 6 (Fig. 2) and about 8 (Fig. 3c). Eq. (2) gives sigma = 0.39 pair at 20, so adjacent peaks are 2.5 sigma apart, near the limit. No data near 20 are shown.

**Literature.** Not applicable.

**Alternatives.** Low-energy tails would merge peaks earlier than the Gaussian estimate.

**Standard practice.** Show the 10-25 pair region. (P-17)

**Strongest reading.** Peaks are resolved to at least about 8 pairs; about 20 is an extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); Figs. 2, 3(c)
- **Would settle it:** A higher-intensity laser spectrum covering 5-25 pairs.
- **Summary:** The limit is extrapolated from the width law; data stop near 8 pairs.

### B-07: Peak tail caused by bonding pads

**Claim (verbatim).** "We attribute the observed peak asymmetry primarily to the reduced sensitivity of the TES to events in which charge is collected on the bonding pads rather than directly on the TES." (Sec. III, p. 4)

**Internal evidence.** The pointer 'see Appendix A' leads to the fabrication section, which mentions the bonding pads only for wire bonding and does not discuss this. No pad-to-TES area ratio, tail fraction or simulation is given. The tail is clear in Fig. 2.

**Literature.** The paper cites trapping and impact ionization as the explanation in Si phonon detectors, then prefers a geometric one.

**Alternatives.** Charge trapping in the bulk or at the free surface, position-dependent eps_NTL, and screening under SU-8 also give low-side tails; trapping is invoked elsewhere in the paper for Fig. 4 and Fig. 7. None is excluded.

**Standard practice.** Compare tail fraction with pad area fraction and with field-line simulation. (P-8, P-24)

**Strongest reading.** Peaks have a low-energy tail; a pad-collection origin is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; App. A
- **Would settle it:** Compare the measured tail fraction with the fraction of simulated field lines ending on the pads.
- **Summary:** No test or calculation supports the pad explanation, and the cited appendix does not discuss it.

### B-08: Tail fraction independent of bias

**Claim (verbatim).** "the fraction of events populating the low-energy tail remains essentially unchanged." (Sec. III, p. 4)

**Internal evidence.** Only 50 V spectra are shown (Figs. 2, 7b). No tail fraction is quoted at any bias.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Tail fraction versus bias with uncertainties. (P-19)

**Strongest reading.** A tail is present at 50 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 7(b)
- **Would settle it:** A table of tail fraction against bias.
- **Summary:** No multi-bias data or numbers are shown.

### B-09: 160 eV width matches Fano statistics

**Claim (verbatim).** "The 160 eV M-shell line has an rms energy resolution of (8.5 ± 1.7) eV, consistent with statistical fluctuations in e-h pair creation corresponding to a Fano factor of 0.15 ± 0.07" (Sec. III, p. 4)

**Internal evidence.** 160 eV / 3 eV = 53 pairs. (8.5/3)^2/53 = 0.151, so F assigns the whole width to pair-creation statistics. Removing the detector term of Eq. (2) (0.92 pair) gives (2.83^2 - 0.92^2)/53 = 0.135, within the stated error. A 20% width error gives about 40% on F, about ±0.06, consistent with ±0.07. No zoomed spectrum or fit is shown.

**Literature.** EDELWEISS found 8 eVee at 160 eV, consistent with F = 0.15 [C-001]. Lowe [12] was not read.

**Alternatives.** Trapping would only add width, so F is an upper value.

**Standard practice.** Adequate. (P-4)

**Strongest reading.** As written, with F read as an upper value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); C-001
- **Summary:** Arithmetic and the EDELWEISS comparison agree.

### B-10: L and K line widths exceed Fano limit

**Claim (verbatim).** "The rms resolutions of the 1.30 keV and 10.37 keV lines are approximately 120 eV and 1.1 keV, respectively, substantially exceeding the Fano limit." (Sec. III, p. 4)

**Internal evidence.** Fano limit sqrt(0.15 x E x 3 eV): 24 eV at 1.3 keV and 68 eV at 10.37 keV, far below the quoted widths. Widths have no uncertainties.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Adequate. (P-3)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Quoted widths are 5 to 16 times the Fano estimate.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
