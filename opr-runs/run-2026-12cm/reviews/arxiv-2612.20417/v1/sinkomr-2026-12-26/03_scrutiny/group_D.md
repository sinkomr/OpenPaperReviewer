# Group D: Magnetization

### D-01: Tm nearly unchanged

**Check.** Fig. S11a, b show the dM/dT minimum near 10.7 K for all five thicknesses; the thin-sample dips are weak but at the same place within about 0.5 K (read from the inset). The text also quotes 11 K and 10.9 K, a spread with no consequence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S11b
- **Summary:** Transition temperature is the same across the series.

### D-02: field scale evolves strongly with thickness

**Claim (verbatim).** "the characteristic field scale of the magnetization process evolves strongly with thickness" (p. 1; Conclusion)

**Internal evidence.** Figs. 3a, c and S11d, e show two groups: 8, 22 and 57 µm nearly coincide, as do 110, 210 (and 370) µm. H50 at 2 K is about 0.8 T in the thin group and 0.2 T in the thick one. The difference is shown; a gradual evolution with thickness is not. At 100 K, M(7 T) is about 0.5 µB/Eu for 8 µm and 1.05 for 210 µm (Fig. S11c), although both have nearly the same Curie constant: the difference sits in the fitted χ0 (−0.030 against +0.002 emu/mol, Table S1).

**Literature.** Ortiz et al. [C-005] report soft magnetization along c for EuTi3Bi4, saturating near 7 µB, like the thick group. Shu et al. [C-001] report saturation for H∥c near 0.4 T.

**Alternatives.** An unsubtracted diamagnetic background or a mass error for the exfoliated pieces; misaligned or mixed orientations (hard-axis curves saturate at higher field); differences in exfoliation damage or exposure; demagnetization, which is at most about μ0Ms ≈ 0.2 T and cannot give the whole shift. None is tested.

**Standard practice.** Several pieces per thickness, stated masses, holder and tape subtraction, orientation check (P-17 to P-19).

**Strongest reading.** The magnetization curves of the three thinner samples differ clearly from those of the two or three thicker ones. That thickness itself causes this is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S11; paper: Table S1; C-005
- **Would settle it:** Repeat with several specimens per thickness, weighed masses and measured backgrounds, then thin one crystal and remeasure.
- **Summary:** Two groups of curves are seen; intrinsic thickness cause not established.

### D-03: high-field moment near expectation

**Check.** At 2 K and 7 T all samples reach about 6.4-6.5 µB/Eu (Fig. 3a), against 7 µB for Eu2+.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** All samples reach about 6.5 µB/Eu at 2 K.

### D-04: similar shapes at low temperature

**Check.** Fig. 3b shows the two normalized curves within about 0.16 of each other (0.65 against 0.81 at 2 T). 'Nominally similar' is a weak statement and fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Curves are broadly similar at 2 K.

### D-05: no simple proportionality between σxy and M

**Claim (verbatim).** "The normalized Hall conductivity and magnetization evolve completely differently as a function of magnetic field, demonstrating that a simple proportional relation between σxy (H) and M (H) does not hold" (p. 3; Fig. 3d)

**Internal evidence.** At 20 K, σxy/σxy(7 T) rises steeply below 1 T and bends over, while M/M(7 T) of the 8-µm piece is nearly linear (Fig. 3d). Fig. S13 shows the trend. The two are different specimens and the transport one is 6.5 µm.

**Literature.** A sum of ordinary and M-proportional Hall terms is the standard form [C-002]; it is not proportional to M either.

**Alternatives.** Specimen differences (D-02 shows magnetization varying between pieces); however no magnetization curve in the set at 20 K has the steep low-field rise of σxy.

**Standard practice.** Same-specimen comparison would be better (P-20). The limited statement survives without it because no measured M(H) at 20 K resembles σxy(H).

**Strongest reading.** The total σxy of the 6.5-µm sample is not proportional to the magnetization of the 8-µm sample at 20 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Normalized curves clearly differ at 20 K.

### D-06: anomalous Hall effect bears no relation to magnetization

**Claim (verbatim).** "we find that the anomalous Hall effect bears no relation to magnetization" (Abstract, sentence 4)

**Internal evidence.** The quantity compared is the total σxy, with no ordinary part removed. At 2 K the text itself reports nominally similar field dependence and a closer correspondence (p. 3), which the abstract's 'no relation' leaves out. The comparison is across two specimens.

**Literature.** The accepted test writes ρyx = R0 B + an anomalous part that may depend on M [C-002]. Shu et al. [C-001] attribute the low-temperature Hall response of EuTi3Bi4 to ordinary multiband transport.

**Alternatives.** Ordinary multiband Hall signal superposed on an M-linked term would give the same mismatch at 20 K.

**Standard practice.** Subtract R0 B (or fit it) before comparing with M on the same crystal (P-9, P-20).

**Strongest reading.** The total Hall conductivity is not proportional to M at 20 K. Whether an anomalous part is related to M has not been examined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d; C-002; C-001
- **Would settle it:** Ordinary-Hall subtraction and same-specimen M(H).
- **Summary:** Only total σxy was compared; at 2 K the paper itself finds correspondence.

### D-07: unconventional origin

**Claim (verbatim).** "supporting its unconventional origin" (Abstract, sentence 4; Conclusion)

**Internal evidence.** The only support is the mismatch between total σxy and M.

**Literature.** Shu et al. [C-001] report only conventional Hall behaviour below the ordering temperature in EuTi3Bi4.

**Alternatives.** Multiband ordinary Hall effect explains a Hall curve that does not follow M, and is not excluded (B-06).

**Standard practice.** Claiming a new mechanism needs the ordinary ones excluded by fit and measurement (P-9, P-10).

**Strongest reading.** No unconventional contribution is demonstrated.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 3b,d; C-001; C-002
- **Would settle it:** Show a Hall residual after ordinary and M-linked terms are fitted.
- **Summary:** A mismatch with M is expected from ordinary Hall effect alone.

### D-08: labels of H25, H50, H75

**Check.** By Eqs. S6-S8, H25 ≤ H50 ≤ H75 for a monotonic M(H). Fig. S11e labels the largest series (about 1.75 T at 8 µm) H25, the smallest (0.34 T) H50 and the middle one (0.8 T) H75. Fig. S11d gives H50 ≈ 0.8 T at 2 K, so the legend entries are permuted: red is H75, green H50, blue H25.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S11d,e; paper: Eqs. S6-S8
- **Would settle it:** Correct the legend.
- **Summary:** Legend of Fig. S11e is permuted.

### D-09: effective moments near Eu2+ value

**Claim (verbatim).** "The extracted effective moments lie between approximately 7.6 and 7.9 µB /Eu, broadly consistent with the free-ion value of 7.94 µB expected for Eu2+" (SI V, p. S15; Table S1)

**Internal evidence.** Table S1 gives µeff = 7.57-7.88 µB, and 2.828 √C reproduces each value (for example 2.828 × √7.760 = 7.88). But χ0 runs from −0.030 emu/mol (8 µm) to +0.002 (210 µm), and θCW from 0 to 12 K in step with it.

**Literature.** Core diamagnetism of a compound of this composition is of order 10⁻⁴ emu/mol (Pascal-constant estimates, [C-006], not opened; reviewer's recollection), about 100 times smaller than −0.03.

**Alternatives.** Uncorrected holder or tape signal, or a mass error, absorbed by χ0.

**Standard practice.** Report masses and background, and fit with χ0 bounded to physical values (P-18, P-19).

**Strongest reading.** The fitted Curie constants give moments near the Eu2+ value; the fits of the thin samples contain an unexplained background term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Would settle it:** Refit after measured background subtraction.
- **Summary:** Moments follow from the fits, but the thin-sample χ0 is unphysically large.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
