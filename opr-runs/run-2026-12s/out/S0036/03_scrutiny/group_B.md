# Group B: Structural analysis (TEM and EDX)

### B-01: Quintuple-layer structure

**Claim (verbatim).** "The TEM image on the x-axis serves as a reference where the EDX profile was taken and reveals the quintuple layer structure of the MTI film." (Sec. II C, p. 4; Fig. 3a)

**Check.** Fig. 3a shows periodic lattice contrast across a film of ≈ 12 nm (scale bar 5 nm) with the expected layered appearance, and EDX Te, Bi, Sb and Cr profiles that follow the film. The lamella comes from a "previously grown sample" of composition (Cr0.03Bi0.47Sb0.5)2Te3, not from a measured device (see B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The TEM image shows layered lattice contrast in the film, for the lamella imaged.

### B-02: Equal Cr peak heights in a 1 µm and a 5 µm bar

**Claim (verbatim).** "It becomes clear that the peak height is very similar and therefore it is not expected that a more narrow masks prevents Cr atoms from reaching the devices." (Sec. II C, p. 4; Fig. 3b)

**Internal evidence.** Fig. 3b overlays two Cr-Kα spectra (W = 5 µm and 1 µm) with one dashed fit; the peak is ≈ 50–60 counts per channel over a background of ≈ 5. Counting statistics on the whole peak (area ≈ 800–1600 counts) are ≈ ±3–4 % per spectrum (Phase 7 recomputation), so they do not limit the comparison. What does: it is by eye on raw counts, with no Cr/Te or Cr/(Bi+Sb) ratio, acquisition time, lamella thickness or normalisation, and the two films differ in thickness by 9 % (14 vs 12.8 nm, B-04). Only one pair (x = 0.03) was analysed. The 500, 300 and 100 nm bars, where shadowing matters most, were not, and no lateral profile was taken.

**Literature.** None cited; the stencil geometry is that of [16] (C-002), which does not address Cr flux.

**Alternatives.** Lamella thickness, drift, dwell time and normalisation could produce similar peaks with a Cr fraction differing by 10–15 %.

**Standard practice.** At ≈ 1.2 at. % Cr (0.03 × 2/5), EDX is normally quantified against the matrix with a detection limit (P-28).

**Defence pass (Phase 7).** The authors could answer that the claim is only whether Cr reaches the devices, which their transport data show down to 100 nm (see B-03). The EDX itself remains limited to two widths and raw counts, so the verdict stays Partially Supported; severity lowered to Minor for the reason in B-03.

**Strongest reading.** Cr in a 1 µm bar is within about ±15 % of that in a 5 µm bar at x ≈ 0.03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Sec. II C p. 4
- **Would settle it:** Quantified Cr/(Bi+Sb) ratios with uncertainties from lamellae of the 500, 300 and 100 nm bars.
- **Summary:** Two bars of 1 and 5 µm were compared by eye; narrower bars were not examined.

### B-03: Mask does not hinder deposition for narrow structures

**Claim (verbatim).** "The analysis also eliminates the suspicion that the stencil-mask hinders the deposition of materials for narrow structures." (Conclusion, p. 8)

**Internal evidence.** The analysis is Fig. 3b (B-02), 1 µm and 5 µm; "narrow structures" here reach 100 nm, ten times narrower. The paper's own TEM data show the 1 µm bar 12.8 nm thick against 14 nm for the 5 µm bar (−9 %, Sec. II C), which is what a deposition-hindering mask would produce; the authors later use that thinner bar as an explanation (F-02). The statement thus denies a hindrance and relies on one. Equal Cr fraction does not exclude a reduced total flux.

**Literature.** None.

**Alternatives.** The 9 % difference could be run-to-run variation between two samples.

**Standard practice.** Compare thickness and composition across the relevant widths on one run (P-28, P-16).

**Defence pass (Phase 7).** The authors could reply from the paper that the narrow bars are not Cr-starved: R·W is flat within +22 %/−14 % at all five widths (Fig. 7b), and Bc, which rises ≈ 3.4 mT per 0.001 of x (Fig. 6b, p. 7), is 111–130 mT from 100 nm to 3 µm (Fig. 7a, p. 8), bounding a Cr deficit at 100 nm to roughly 7–12 % if Bc depends on x alone (calculation in 07_verification.md). That holds for the transport data, not for the EDX. The conclusion stands once re-pointed to those data; severity lowered from Major to Minor.

**Strongest reading.** At 1 µm the Cr fraction is similar to that at 5 µm while the film is ≈ 9 % thinner; below that the EDX shows nothing, but Rxx and Bc show no Cr or thickness deficit larger than ≈ 10–15 % down to 100 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 6b; Fig. 7a; Fig. 7b; Sec. II C p. 4; Conclusion p. 8
- **Would settle it:** Thickness and composition of lamellae from every width, same growth run.
- **Summary:** "Eliminates the suspicion" outruns a two-width EDX comparison; Rxx and Bc of the narrow bars are the better evidence.

### B-04: Thickness 14 nm vs 12.8 nm

**Claim (verbatim).** "the layer of the 5-µm-wide Hall bar has a thickness of 14 nm while the 1-µm-wide structure has a smaller film thickness of 12.8 nm" (Sec. II C, p. 4)

**Check.** The two numbers are from cross-sectional TEM of one lamella each, with no uncertainty. The difference of 1.2 nm is about one quintuple layer (≈ 1 nm), comparable with layer-count granularity and the grain-scale roughness visible in the SEM images (Figs. 2d, S1). Fig. 3a's scale bar (5 nm = 234 px; film ≈ 575 px) gives ≈ 12.3 nm, within reading uncertainty (±0.5 nm) of 12.8 nm. The statement is accurate for these two lamellae; whether it holds as a width trend is addressed in F-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two thicknesses are as measured, from one lamella each and without uncertainty.

### B-05: TEM and EDX "of two Hall bar devices"

**Claim (verbatim).** "A structural analysis of two Hall bar devices via TEM and EDX confirmed this through the crystal structure and the incorporated materials." (Conclusion, p. 8)

**Internal evidence.** The Fig. 3 caption calls the sample "previously grown"; Sec. II C says "some comparable samples that were grown in the same way". The composition is (Cr0.03Bi0.47Sb0.5)2Te3, which is none of the measured x = 0.019, 0.032, 0.051, 0.06 (though near 0.032). The measured Hall bars were therefore not themselves analysed, and the conclusion's wording ("two Hall bar devices") does not say so. What the analysis does show is layered crystal structure and the presence of Cr, Bi, Sb and Te in two comparable bars.

**Alternatives.** Not applicable.

**Standard practice.** Structure measured on sister samples is usually acceptable if stated; the wording should match (P-16).

**Strongest reading.** Two sister Hall bars, grown by the same recipe at x ≈ 0.03, show the quintuple-layer structure and contain Cr.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption; Sec. II C p. 4; Conclusion p. 8
- **Would settle it:** State which growth runs the lamellae belong to.
- **Summary:** The analysed bars are sister samples at x ≈ 0.03, not the measured devices.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (F-02)
- Registry changes made in this phase: none
