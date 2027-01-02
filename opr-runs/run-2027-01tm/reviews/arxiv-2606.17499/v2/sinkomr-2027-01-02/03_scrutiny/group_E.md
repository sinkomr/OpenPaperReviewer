# Scrutiny, group E: Zero-bias states with no surface defect

### E-01: Ring of zero-bias weight without surface defect

**Claim (verbatim).** "the zero-energy dI/dV map of the same region shows a donut-shaped signal enhancement with two local maxima labeled as point 1 and point 2" (Results, p. 9)

Fig. 5a,b show it. The claim rests on one such region; the number of regions examined is not stated (P-14).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b
- **Summary:** The map shows the ring with two maxima and the topograph (4 pm corrugation) shows no defect.

### E-02: Width of the zero-bias peaks

**Claim (verbatim).** "show both zero bias peaks with the same Full-Width at Half-Maximum (HWHM) near 0.5 mV, which is comparable to the ZBP observed in vortex cores at lower temperature" (Results, p. 9)

Read from Fig. 5c the full width is about 0.5 mV (reading uncertainty about 0.1 mV). The sentence writes 'Full-Width at Half-Maximum (HWHM)'. [C-007] reports FWHM 0.3 meV, consistent with its resolution budget; 0.5 mV at 1.1 K is the same order. Strongest reading: similar widths of about 0.5 mV full width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5c; C-007
- **Would settle it:** Correct the abbreviation and give fitted widths.
- **Summary:** Fig. 5c supports a width near 0.5 mV at both points, but FWHM and HWHM are conflated; the cited vortex peak is 0.3 meV at 0.55 K.

### E-03: Shift along line C only

**Claim (verbatim).** "There is no clear energy shift of the zero-bias peak within lines A and B. But a finite shift to positive energies of the peak in line C can be observed" (Results, p. 9-10)

Enlarging Fig. 5i shows a peak that leaves zero and moves continuously to positive bias while weakening; Fig. 5j plots up to about 0.5 mV from 6.8 to 9.2 nm. No fit uncertainties are given. The x-axis covers only the part between the marked spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5g-j; Supplementary Fig. S9
- **Summary:** Fig. 5i shows the peak moving to positive bias over the last stretch of line C while lines A and B stay at zero.

### E-04: Shift means point 1 is probably not an MBS

**Claim (verbatim).** "As MBS should not shift in peak energy, the bound state at point 1 is probably caused by some other mechanism." (Results, p. 10)

**Internal evidence.** At point 1 and along A and B the peak stays at zero. The shift appears only beyond about 7 nm on line C, to one sign.

**Literature.** [C-004] found sub-surface impurity states in this material whose energies move with position and with tip height, and identified tip gating by varying the height. No height dependence is shown here, although the text invokes tip gating.

**Alternatives.** A second, weak state at positive energy taking over in the tail would mimic a shift; a Majorana near another low-energy state could also show this (speculation).

**Standard practice.** Height-dependent spectra at points 1 and 2.

**Strongest reading.** The low-energy feature around this object is not that of a single isolated Majorana state everywhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g-j; C-004
- **Would settle it:** Spectra at point 1 and in the shifting region over a range of tip heights.
- **Summary:** The shift is at the periphery on one of three lines and one-sided; it disfavours a single isolated MBS but is not decisive about the peak at point 1.

### E-05: Magnetic response at point 1 only

**Claim (verbatim).** "We can clearly see in Fig. 5k,l that the ZBP intensity at point 1 exhibits a magnetic response, while this is not obvious for point 2" (Results, p. 10)

Read from Fig. 5k: -1.2 T 1.58 and 1.40, +1.2 T 1.98 and 1.72 (±0.02). Calculation: means 1.49 and 1.85, asymmetry (1.85-1.49)/(1.85+1.49) = 0.11, while repeats at one field differ by 0.18 and 0.26. Fig. 5l spans 1.37-1.43, with 1.39 at -1.2 T and 1.41 at +1.2 T. Four single values with drift and no error bars make this a modest signal; no full spectra or off-object reference are shown. Whether it is a spin effect is judged in E-06 and E-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5k,l
- **Summary:** Zero-bias values at +1.2 T exceed those at -1.2 T at point 1 in both cycles; point 2 varies by under 5 %.

### E-06: Point 2 may not be a spin-polarized MBS

**Claim (verbatim).** "Thus, the ZBP at point 2 may not be caused by a spin-polarized MBS." (Results, p. 10)

**Literature.** A Majorana state is predicted to have spin-resolved structure [C-002], and zero-energy contrast is the proposed discriminator [C-001]; [C-003] used its absence to argue against Majorana states at Fe adatoms. **Internal evidence.** The paper itself says sensitivity can be reduced for a deeper defect and that other explanations may exist. With 'may not' and that caveat the sentence stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5l
- **Summary:** The hedged statement follows from the absent response, given the paper's own caveat on sensitivity at depth.

### E-07: Point 2 is a deeper defect

**Claim (verbatim).** "most probably because the defect is located further away from the surface compared to point 1, where the tip gating effect is quite small. This is supported by a lower zero-energy DOS for point 2" (Results, p. 10)

Fig. 5b shows points 1 and 2 on the same ring, roughly 4-5 nm apart (read from the scale bar). The paper does not show they are two defects. Amplitude varies with position within a single bound-state pattern (speculation), and no tip-height dependence tests gating.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** Tip-height dependence at both points.
- **Summary:** Both points are maxima of one ring-shaped pattern; a lower peak height does not measure depth or show two separate defects.

### E-08: Spin polarization at zero bias is not proof of an MBS

**Claim (verbatim).** "the observation of spin polarization at zero bias does not constitute definitive evidence for the presence of a Majorana bound state. Instead, an ensemble of magnetic impurities could account for the same behavior." (Supplementary Note 3, p. 27-28)

Fig. S11c shows unequal spin-up and spin-down zero-bias peaks in a trivial dimer model. [C-001] argues that a single zero-energy Shiba state has no contrast, which S11 does not contradict because its state is a hybridized pair. The consequence cuts both ways: the response at point 1 neither establishes nor excludes a Majorana state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. S11
- **Summary:** The two-impurity model shows zero-bias spin contrast at an impurity site, so such contrast alone is not proof of a Majorana state.

### E-09: None of these zero-bias peaks is an MBS

**Claim (verbatim).** "By combining spatially dependent and magnetic field dependent SP-STS measurements, we found that none of them can be explained by MBS." (Discussion, p. 10)

**Internal evidence.** For the sub-surface object: point 1 has a peripheral one-line shift (E-04) and a field-reversal response (E-05); point 2 has neither dispersion nor response. The response at point 1 is not evidence against a Majorana state, which is expected to show spin contrast [C-001], [C-002]; the paper's own supplement says contrast is not decisive either way (E-08). For point 2 the paper says other explanations may exist and sensitivity may be low. The conclusion therefore rests, for point 1, on the shift alone, and for point 2 on a null result the Results section hedges. Step edges and the wrinkle had no spin-resolved measurements.

**Literature.** [C-003], by several of the same authors, found no spin response at Fe-adatom zero-bias peaks and read that as trivial YSR; by that criterion point 2 leans trivial and point 1 is open. [C-004] shows trivial sub-surface states that shift with tip height.

**Alternatives.** Majorana states hybridized with nearby states; vortex effects at ±1.2 T (vortex spacing about 45 nm, calculation).

**Standard practice.** Several independent regions, spectra against tip height and junction transmission, and spin spectra with sample moment controlled.

**Strongest reading.** None of the peaks studied provides positive evidence for a Majorana state, and several features are not what a single isolated one would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Results p. 10; C-001; C-003
- **Would settle it:** Tip-height, field and four-orientation spin spectra on several such ring objects.
- **Summary:** The data disfavour a simple isolated MBS in places; they do not exclude it for point 1 or point 2, and spin tests were not made at step edges or the wrinkle.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-09
- Registry changes made in this phase: none
