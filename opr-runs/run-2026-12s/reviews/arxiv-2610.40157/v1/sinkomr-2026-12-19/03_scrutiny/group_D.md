# Group D: Backward Raman scattering (mTO regime)

### D-01: Separate Zn-Te and Mn-Te mTO signals

**Check.** Fig. 2c shows a lower (Zn-Te, 167 to 179 cm-1 depending on x) and an upper (Mn-Te, ≈ 190 to 194 cm-1) band, the upper one growing with x; Fig. 1 plots their frequencies against the IR and Raman literature points (Oles, Ref. 24, abstract opened, C-006) with no conflict. The abstract of Ref. 27 (C-003) describes a behaviour intermediate between one- and two-mode and uses a random-element isodisplacement model; the paper's reading of two bands is consistent with that. Note that LO+ near 212 cm-1 is strong in these nominally pure-TO spectra (see D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** two bands, lower Zn-Te and upper Mn-Te, visible in Fig. 2c and consistent with the literature.

### D-02: Duo and Mn-Te mode are "genuine mTO modes" by symmetry analysis

**Claim (verbatim).** "The Zn-Te duo and the Mn-Te mode are genuine mTO modes at any x, as was verified by symmetry analysis in crossed/parallel polarizations (Figs. 2d-S2), further attesting the high vibrational quality of our crystal series." (p. 4)

**Internal evidence.** What was analysed: the azimuth dependence of the area of "the main ZnTe-like peak" (SI p. 24), shown as polar plots for x = 0.37 (Fig. 2d) and x = 0.12 (Fig. S2g). The text says similar motifs occur at x = 0.67 "(Fig. S2h)" (SI p. 24) and the caption says (h) is x = 0.67 (p. 27), but the label in the figure panel itself reads x = 0.37 (300-dpi crop), the same sample as Fig. 2d. So a polar plot for x = 0.67, where the duo is claimed, is not seen. The text says that "The symmetry analysis is not so positive at maximum alloying (not shown)" (p. 4) at x = 0.51. The azimuth series of Fig. S2e,f is raw spectra at x = 0.67, from which the upper component of a duo could be separated, but no such separate analysis is shown. In Fig. 2d the crossed-polarisation points scatter around the Greek-cross curve by up to roughly a third of the lobe radius (by eye), so the check is qualitative. The paper's own spectra show a strong LO+ near 212 cm-1 and an LO^int feature in backward geometry (Figs. 2c, 4a top curve) where LO is forbidden in a (110) cleaved face; at x = 0.67 the model's LO^- and LO^int (≈ 169 and ≈ 176 cm-1, Fig. 1 thin red curves, read at 600 dpi, ±1 cm-1) lie ≈ 1.5 cm-1 above the main Zn-Te component (≈ 167.5 cm-1, Fig. 1) and within the span of the upper shoulder read in Fig. 2c (≈ 173 to 178 cm-1); the two Zn-Te components drawn in Fig. 1 are at ≈ 167.5 and ≈ 171 cm-1.

**Literature.** Selection rules: standard (Ref. 49, textbook, not opened). No source here.

**Alternatives.** The upper member of the claimed duo could be leaked LO^-/LO^int intensity, which would have a different (non-Greek-cross) azimuth dependence; the paper shows no test.

**Standard practice.** A polarisation analysis of each fitted component separately (P-24, P-23).

**Strongest reading.** The main Zn-Te band at x = 0.12 and 0.37 has TO symmetry; the Mn-Te band is described as TO from the series. The TO character of the putative upper Zn-Te component is not shown, and at x = 0.67 the symmetry analysis is shown only in raw form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 19; Fig. S2g,h, p. 27; SI p. 24; Fig. 1, p. 18
- **Would settle it:** polarisation-resolved two-component fits at x = 0.51 and 0.67 showing that the upper component follows the Greek-cross law.
- **Summary:** symmetry check covers the main Zn-Te peak at x = 0.12 and 0.37, not the duo's upper component; LO leakage is visible.

### D-03: The Zn-Te band "seems bimodal" at x = 0.51 and 0.67

**Claim (verbatim).** "Looking closely, the Zn-Te signal around maximum zb-alloying (x=0.51, 0.67) seems bimodal." (p. 4)

**Internal evidence.** In Fig. 2c at x = 0.67 the Zn-Te band peaks near 167 cm-1 with a clear upper shoulder near 173 to 178 cm-1 (±2 cm-1); at x = 0.51 the asymmetry is weaker. No fit is shown, so positions, widths, areas and uncertainties are not given. The statement is hedged by "seems" and later by "positive signs" and "hardly emerges".

**Literature.** Not needed.

**Alternatives.** See D-04.

**Standard practice.** One-peak versus two-peak fits with errors (P-25, P-15).

**Strongest reading.** The Zn-Te band at x = 0.67 (less so at 0.51) is asymmetric, with an upper shoulder a few cm-1 above the main peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, p. 19
- **Summary:** shoulder visible at x = 0.67 and weaker at 0.51; stated tentatively and no fit shown.

### D-04: Assignment to homo/hetero environments "up to second-neighbors"

**Claim (verbatim).** "According to the ab initio insight (Fig. 2a), the lower and upper modes are assigned as mTOZn(Zn-Te) and mTOMn(Zn-Te), respectively. The Raman intensities scale as ~2:1 at x=0.51 and ~1:1 at x=0.67, indicating a sensitivity to homo (pure-Zn + Zn/Mn-mixed) and hetero (pure-Mn) environments up to second-neighbors, assuming a random Zn/Mn substitution." (p. 4)

**Internal evidence.** The calculation (Fig. 2a) has one Mn in 64 atoms: a Zn-Te bond with a single Mn neighbour is already shifted up by ≈ 5 to 6 cm-1. No bond in that cell has a pure-Mn environment. The model's classes (p. 12) are f_homo = (1−x)³ + 2x(1−x)² and f_hetero = x²(1−x), so "mixed" environments go with the lower mode and only pure-Mn ones with the upper mode. I recomputed the ratios f_homo : f_hetero: x = 0.12: 68:1; 0.37: 6.3:1; 0.51: 2.8:1; 0.67: 1.2:1. The text's "~2:1", "~1:1", "~6:1" and "~50:1" are close to these, so they are probably model values; no measured area ratio from fits is given. If instead "any Mn neighbour" counted as hetero (as the single-Mn calculation implies), the ratio would be 0.66:1 at x = 0.37 and 0.32:1 at 0.51, not 6:1 and 2:1. The choice of classes is therefore an input (taken from the scheme of Ref. 29), not a result of the calculation, and "indicating a sensitivity ... up to second-neighbors" is circular.

**Literature.** Ref. 29 (abstract, C-004) reports for Cd1-xZnxTe a three-mode fine structure "that distinguishes between Zn-Te vibrations in Zn- and Cd-like environments up to second neighbors" and calls the extent of sensitivity "a rule" for II-VI alloys; the second-neighbour class is imported by analogy, not derived here. Refs. 8 and 9, which the paper uses to set the first-neighbour cluster picture aside, are not opened.

**Alternatives.** (i) A disorder-broadened asymmetric line (alloy fluctuations, anharmonicity); (ii) LO leakage (D-02); (iii) first-neighbour cluster structure (the Verleur-Barker-type picture, set aside by self-citation); (iv) composition inhomogeneity in a Bridgman crystal (A-04). Nothing in the paper separates these quantitatively.

**Standard practice.** A multi-Mn (random or special-quasirandom) cell compared with the measured band shape; area ratios from fits; temperature or pressure dependence (P-8, P-11, P-25).

**Strongest reading.** At x = 0.51 to 0.67 the Zn-Te band has an upper shoulder in the direction a single-Mn calculation predicts for Zn-Te bonds next to Mn. Which environments make up each component, and their number of neighbour shells, is an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; p. 12; Fig. 2a, p. 19; C-004
- **Would settle it:** peak-area ratios from two-component fits at x = 0.37, 0.51, 0.67, compared with fractions from a multi-Mn calculation or with other class definitions.
- **Summary:** environment classes are fixed by assumption; a single-Mn calculation implies a different split than the one used.

### D-05: Persistence at x ~ 0.3, absence at x ~ 0.1, and agreement with Peterson et al.

**Check.** The ratios "~6:1" at x ~ 0.3 and "~50:1" at x ~ 0.1 do not come from fits; the formula gives 6.3:1 at x = 0.37 (8.2:1 at 0.33) and 68:1 at 0.12 (recomputed). "A slightly asymmetrical lineshape" at x = 0.37 is not demonstrated by a fit. The comparison with Ref. 27 at x = 0.19 "showing no trace of the Zn-Te duo" could not be checked: only the abstract (C-003) was reached and it does not describe the lineshape at that composition. The sample is called x ~ 0.3 here and 0.37 elsewhere (A-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4-5, p. 12; C-003
- **Would settle it:** fitted component areas at x = 0.12 and 0.37, and the lineshape in Fig. 2b of Ref. 27.
- **Summary:** the ratios are formula values and the Ref. 27 comparison was not checked.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04
- Registry changes made in this phase: none
