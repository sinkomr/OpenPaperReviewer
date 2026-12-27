# Group C: x = 0.92 and Fermi-level tuning

### C-01: Fig

**Claim (verbatim).** "Figure 5c shows Fermi surface mapping at Γ which presents a six-fold symmetry contour" (Sec. 3.2, p.9)

Fig. 5c shows a broad, asymmetric patch of intensity, brighter at positive ky, with data only for |ky| ≤ 0.5 Å⁻¹. The paper itself calls it "diffused and distorted" and suggests incomplete cap removal. Six lobes or a sixfold contour are not discernible. The inference drawn from it (closer to TI or Dirac semimetal than WSM) does not follow.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** A complete map after better decapping, with an angular intensity profile.
- **Summary:** Fig. 5c is a diffuse patch cropped at |ky| = 0.5 Å⁻¹; no six-fold contour can be made out.

### C-02: The caption of the same figure calls this feature a hole pocket, and t

**Claim (verbatim).** "We observed the most features at 83eV, including the electron pocket highlighted by the green arrow." (Sec. 3.2, p.11)

The Fig. 5 caption reads "The green arrow highlights the hole pocket." The arrow points to the downward-dispersing states at EF of a p-type film, not to an electron pocket. The word "electron" is inconsistent with the paper's own caption and data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d and caption
- **Would settle it:** Correct the term.
- **Summary:** The caption of the same figure calls this feature a hole pocket, and the bands there are valence bands.

### C-03: No Hall data for x = 0

**Claim (verbatim).** "has p = 2.09 x 1020 carriers/cm3 and (Mn1+ySb2-y Te4)0.92(Sb2−yMnyTe3)0.08 has p = 9.06 x 1019 carriers/cm3." (Sec. 3.3, p.11)

Three significant figures are quoted with no error. The Hall data shown (Fig. 8, x = 0.65 only) are plotted to 0.3 T and are dominated by the anomalous Hall effect; the field range and fit used to separate the ordinary slope are not stated, and no x = 0.92 data appear. The values may well be right to a factor of order unity.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 8
- **Would settle it:** Show high-field Rxy and the fit for both films.
- **Summary:** No Hall data for x = 0.92, no extraction procedure and no uncertainty are given.

### C-04: The two new films are ordered as stated, but x = 0

**Claim (verbatim).** "The new samples show a similar behavior to what was previously observed, in which materials with higher values of x had a lower carrier density." (Sec. 3.3, p.11; Fig. 6)

The new films have p(0.65) > p(0.92). But read from the log plot, the earlier films near x = 0.71 to 0.74 have 4 to 6×10²⁰ cm⁻³, and the dashed trend at x = 0.65 reads about 4 to 5×10²⁰; the new x = 0.65 film, at 2.1×10²⁰, falls about twofold below it. So x alone does not set p in these films, which matters for attributing any EF change to composition. The blue points are cited to "refs. 30 and 31" in the text and "ref. 31" in the caption; ref. 31 is a study of Mn(SbxBi1-x)2Te4 crystals [C-009], not of these films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Explain the outlier and correct the reference.
- **Summary:** The two new films are ordered as stated, but x = 0.65 lies about twofold below the earlier trend.

### C-05: Ref

**Claim (verbatim).** "Previous ARPES studies have shown that the addition of Bi in MnSb2Te4 to form Mn(Bi,Sb)4Te7 modified the carrier density of MnSb2Te4 and shifted the Fermi level 120meV closer to the charge neutrality point, revealing the apex of the Dirac cone" (Sec. 3.3, p.12)

Ref. 13 [C-008] studies bulk MnSb2Te4 by magnetization, magnetotransport and first-principles calculation. The 120 meV shift appears in ref. 19 [C-010]: about 15% Bi in MnSb4Te7, giving Mn(Bi0.15Sb0.85)4Te7, with the Dirac point extrapolated to 60 ± 10 meV above EF, not revealed directly. The parent compound is MnSb4Te7, not MnSb2Te4. The shift itself is reported; the attribution, the parent compound and the word "revealing" are wrong.

**Strongest reading.** Bi substitution in MnSb4Te7 raises EF by about 120 meV, with a Dirac point extrapolated above EF (ref. 19).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008; C-010
- **Would settle it:** Cite ref. 19 and restate.
- **Summary:** Ref. 13 has no ARPES or Bi; the 120 meV shift is reported for MnSb4Te7 in ref. 19, with the apex only extrapolated.

### C-06: The offset between panels is drawn, not measured against a common band

**Claim (verbatim).** "increasing the composition of the (Mn1+ySb2-yTe4)x(Sb2−yMnyTe3)1-x samples from x = 0.65 to x = 0.92 reveals a shift in the Fermi level" (Sec. 3.3, p.12; Abstract; Fig. 7)

**Internal evidence.** Fig. 7 places the x = 0.65 panel about 50 meV (57 pixels at 1135 pixels per eV on the 300 dpi render) below the x = 0.92 panel and labels the lines EF and EF′. No band feature, core level or fit is used to set that offset, and no number appears in the text. The two dispersions differ in shape and width (x = 0.92 is much broader), so they are not visibly a rigid shift of each other: the central minimum between the branches sits near -0.3 eV in a and near -0.2 eV in b, while the faint outer weight reaches EF in b.

Read against each panel's own energy axis, the hole-like features of b are not deeper than those of a, as a rigid upward shift of EF would require: an intensity contour gives a central minimum near -0.16 eV in b and -0.23 eV in a, with the outer tops near -0.06 eV in both. This rough reading is sensitive to the broadening of b; it does not show the opposite shift, only that the drawn one is not visible.

**Defence pass.** The authors can answer that the Hall density is lower at x = 0.92, so EF should be higher, "as expected" (p.12). That supports the direction as an inference from transport, which is why the claim is not rated Unsupported; the sentence says the ARPES comparison "reveals" it, and Fig. 7 does not.

**Alternatives.** Different composition changes the band structure itself; surface band bending, residual Te (suspected by the authors for x = 0.92), broadening, or a different kz or spot.

**Standard practice.** Momentum- or energy-distribution fits of a common feature, or core-level shifts, for films referenced to EF (P-2, P-7).

**Strongest reading.** The x = 0.92 film has a lower Hall carrier density (C-03) and its spectrum differs; a lower filling would be expected to raise EF, but Fig. 7 does not measure by how much.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Fit a common feature, or core levels, in both films and quote the shift with uncertainty.
- **Summary:** The offset between panels is drawn, not measured against a common band feature, and no value is given.

### C-07: The apex exists only in hand-drawn lines above EF, where there is no i

**Claim (verbatim).** "allowing the onset of the Dirac point to be observed in (Mn1+ySb2-y Te4)0.92(Sb2−y MnyTe3)0.08, as indicated by the red dotted lines" (Sec. 3.3, p.12; Abstract; Fig. 7b)

**Internal evidence.** The red dotted lines in Fig. 7b meet about 75 meV above EF (read from the Fig. 7b axis). Occupied-state ARPES shows no intensity there. Below EF the x = 0.92 spectrum is broad; no linearly dispersing pair of branches is resolved along the lines, and no momentum-distribution peaks or fit are shown. Figs. 5d and S2 show hole-like bands near Γ that bend over below or near EF, not a measured crossing.

**Literature.** Ref. 16 [C-001] also places the Dirac point above EF, but obtains it from Lorentzian fits of resolved linear bands (20 ± 7 meV) and tests it with STS. That supports extrapolation as a method when the branches are resolved.

**Defence pass.** The authors can answer that they claim only the "onset", that the dotted lines are guides, and that ref. 16 also extrapolates. Ref. 16 extrapolates fitted, resolved branches. Enlarging Fig. 7b shows diffuse weight near Γ reaching toward EF, but no pair of branches that fixes the two lines. The paper states no such limitation, and no narrower statement about a Dirac point survives.

**Alternatives.** Any two hole-like bulk or surface bands can be extended to a crossing by straight lines.

**Standard practice.** P-9: fitted branches with uncertainty, or access to unoccupied states (pump-probe, n-type surface dosing).

**Strongest reading.** Hole-like weight near Γ reaches EF in x = 0.92. No Dirac point, or onset of one, is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Would settle it:** MDC fits of both branches with a stated extrapolation, or time-resolved ARPES or alkali dosing to reach the crossing.
- **Summary:** The apex exists only in hand-drawn lines above EF, where there is no intensity; no fit or resolved linear branches support it.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
