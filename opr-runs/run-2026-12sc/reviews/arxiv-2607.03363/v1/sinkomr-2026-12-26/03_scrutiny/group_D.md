# Group D: Phase transitions under pressure

### D-01: Smooth compression

**Check.** Fig. 4a shows monotonic a, b, c to 26.5 GPa and Fig. S6 a volume curve on a Birch-Murnaghan fit; recomputing the fit reproduces 14.1 GPa at V = 546.5 Å³ (measured point 14.4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, S6
- **Summary:** The cell shrinks smoothly.

### D-02: Isotropic compression

**Check.** Read from Fig. 4a (±0.004 Å), 0.3 to 14.4 GPa: a 5.453 to 5.287 (-3.0%), b 5.354 to 5.237 (-2.2%), c 20.94 to 20.42 (-2.5%). The mean in-plane strain (-2.6%) matches c; the two in-plane axes differ by 1.4 times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** A table of cell parameters with axial compressibilities.
- **Summary:** Average in-plane and out-of-plane compression agree; a and b do not.

### D-03: Bulk modulus

**Check.** Fig. S6: B0 = 147.3(16) GPa, B0' = 4.9(2), V0 591.4 Å³ (consistent with the ambient cell). Xu et al. report 143.6 GPa [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S6; C-007
- **Summary:** Both values are as stated.

### D-04: Abrupt cos beta change

**Claim (verbatim).** "From Fig. 3, an abrupt variation of cos(β) is observed at 15 GP a. This pressure marks the onset of a structural transition" (p. 4)

**Internal evidence.** Fig. 3 (300 dpi): cos β is 0.261 ± 0.001 to 14.4 GPa, 0.2595 at 15.1, 0.2579 at 17, 0.2567 at 17.9 GPa. The change is spread over 14.4 to 18 GPa; the point at 15.1 lies within about 1.5 error bars of the low-pressure values.

**Literature.** Li et al.'s published phase sequence is monoclinic to tetragonal [C-010 cites it]; no outside measurement of β for this compound was opened.

**Alternatives.** A gradual approach, or non-hydrostatic strain broadening in the powder (medium not stated), could give the same curve.

**Standard practice.** P-3, P-14: no pressure uncertainties or fit quality for β.

**Strongest reading.** cos β falls between about 14.4 and 18 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Denser points with fitted β uncertainties and a stated pressure medium.
- **Summary:** There is a change, but not an abrupt one located at 15 GPa.

### D-05: Pair-intensity ratio

**Claim (verbatim).** "This ratio is of about 50% below 15 GP a and decreases to 0% above, confirming the onset of at least an orthorhombic symmetry at this pressure." (p. 4)

**Internal evidence.** Fig. 3 plots the ratio as 0.49 at 12.5 GPa, 0.43 at 15.5, 0.04 at 16.5 and 0 at 17.5 and 18.5 GPa (10 K). At 15.5 GPa, above the claimed transition, it has hardly changed; the drop is between 15.5 and 16.5 GPa. The legend and caption say the pairs are about the axis along c, but the SI counts at 12 GPa are 35 of 70 along a and 4 of 70 along c (6%), so the plotted 0.49 matches the a axis.

**Literature.** No outside source.

**Alternatives.** Twin formation, or fewer pairs exceeding 3σ as data quality falls with pressure, would also lower the ratio; numbers of pairs and I/σ above 15 GPa are not given.

**Standard practice.** P-10: a threshold count without pair numbers or effect sizes; no control with symmetry-equivalent pairs.

**Strongest reading.** At 10 K the intensities behave as monoclinic up to at least 15.5 GPa and become consistent with higher symmetry by 16.5 to 17.5 GPa. "At this pressure" (15 GPa) is contrary to Fig. 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; SI sec. 2
- **Would settle it:** The ratio with counts, both axes, at each pressure.
- **Summary:** The ratio supports higher symmetry only from 16.5 GPa or above; it is still 0.43 at 15.5 GPa.

### D-06: Not tetragonal at 15 GPa

**Check.** Recomputed: with a = 5.277, b = 5.235 Å and λ = 0.40255 Å, (135) and (315) fall near 15.07° and 15.15°, a split of 0.08° as in Fig. 4b (15.01°, 15.09°). This excludes a tetragonal metric. Powder splitting of these two reflections does not distinguish orthorhombic from monoclinic with a small β distortion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Reflections that split only in the monoclinic cell, with the instrumental width.
- **Summary:** Shows non-tetragonal, not orthorhombic.

### D-07: Monoclinic to orthorhombic at 15 GPa

**Claim (verbatim).** "a sequence of pressureinduced structural transitions from monoclinic to orthorhombic (15 GP a)" (Abstract; p. 6)

**Internal evidence.** The case rests on the cos β / a/2c crossing (Fig. 3) and the pair ratio. An orthorhombic cell requires cos β = a/(2c) at all pressures above the transition. The curves instead cross: cos β − a/2c is about +0.002 below 14 GPa and about -0.002 (0.0016-0.0024, error bar ±0.0012) at every point from 18 to 26.5 GPa. The offset is only about 1.5 to 2 error bars on each side of the crossing, so the powder data barely resolve the monoclinic distortion itself. The ratio data put the change at 10 K at 15.5-16.5 GPa (D-05); that is a different temperature from the room-temperature powder, so it does not by itself move the 300 K value, but it cannot confirm 15 GPa either. The SI calls the crossing evidence of the transition.

**Literature.** DFT for this compound compared only P21/m and I4/mmm [C-010]. Shi et al. found no tetragonal transition in La3Ni2O7 with He medium [C-008], showing sensitivity to conditions.

**Alternatives.** The equal and opposite offset may be a systematic error in β or a/c of about 0.002, in which case the crossing has no meaning; or a monoclinic distortion of the opposite sign persists.

**Standard practice.** P-3, P-14: the offset after the crossing is not discussed; powder medium not stated.

**Strongest reading.** Somewhere between about 15 and 18 GPa the monoclinic distortion changes, and above about 16.5 GPa (10 K) no intensity inequivalence is detected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4; SI sec. 2
- **Would settle it:** Le Bail or Rietveld comparison of monoclinic and orthorhombic cells with a calibrated β at each pressure.
- **Summary:** An intermediate non-monoclinic regime is plausible, but a transition at 15 GPa is not fixed by these data.

### D-08: Tetragonal at 21 GPa

**Claim (verbatim).** "the transition is only fully completed at 21 GP a as the reflection’s width perfectly corresponds to the experimental resolution." (p. 4; Abstract)

**Internal evidence.** Fig. 4b shows a split peak at 15 GPa, a broad one at 18 and a single one at 21 GPa. The resolution is not stated or shown, so "perfectly corresponds" cannot be checked; FWHM read at 21 GPa (about 0.07°) is near that of the 15 GPa components (about 0.06°). Only three pressures are shown. Cell parameters in Fig. 4a are already labelled I4/mmm from about 18.5 GPa.

**Literature.** Li et al. are quoted as tetragonal above 18 or 20 GPa (the paper gives both, pp. 2 and 4); the published article was not accessible [C-001].

**Alternatives.** Residual splitting below resolution; pressure gradient broadening. The authors can point to Fig. 4b, where the 21 GPa peak is single and about as narrow as each 15 GPa component; that supports merging, not the instrumental limit, which is why the claim needs the missing width.

**Standard practice.** P-3, P-14: instrumental width from a standard.

**Strongest reading.** Splitting is unresolved by 21 GPa at room temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Peak widths against pressure beside the NaCl calibrant width.
- **Summary:** Merged by 21 GPa, but completion pressure and resolution limit are not shown.

### D-09: Intermediate phase range

**Check.** Takes its lower edge from D-07 and its upper from D-08; "orthorhombic" is not separated from weakly monoclinic (D-06), and the space group is, as the paper says elsewhere, only "consistent with" Amam.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** As D-07 and D-08.
- **Summary:** The pressure window and symmetry of the intermediate phase are loosely bounded.

### D-10: Phase absent elsewhere

**Check.** Zhao and Botana compare P21/m with I4/mmm only [C-010], so an intermediate phase is absent from their diagram by construction. Ramakrishnan et al. report a direct tetragonal-to-monoclinic transition in the trilayer without an orthorhombic phase [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010; C-002
- **Summary:** Both sources are as described.

### D-11: Higher than undoped

**Check.** Puphal et al.'s tetragonality at 12.3 GPa is for a monolayer-trilayer (1313) structure, not bilayer La3Ni2O7 [C-009]. Xu et al. find the bilayer orthorhombic-to-tetragonal change complete at 12-14 GPa [C-007], so the comparison holds with a different reference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009; C-007
- **Would settle it:** Cite a bilayer measurement.
- **Summary:** The inequality holds; the cited 12 GPa is for another polytype.

## Group D summary

- Verdicts: 3 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08
- Registry changes made in this phase: none
