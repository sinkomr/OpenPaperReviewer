# Group D: Hall effect and two-band analysis

### D-01: Multicarrier transport

**Check.** Fig. 4(a) departs from the low-field line by roughly 15% at 9 T, 30 K, and Fig. S6(a) curves do not collapse. Parallel conducting layers would produce the same signs, so this does not locate the carriers. The Fig. S6 abscissa appears mis-scaled by a constant (see synthesis), which does not affect collapse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nonlinear Hall and Kohler violation show the sample is not a single uniform carrier type.

### D-02: Comparable densities

**Claim (verbatim).** "Below 110 K, electron and hole carriers coexist with comparable densities" (p. 5; Fig. 4(b))

**Internal evidence.** Read from Fig. 4(b): ne/nh = 1.95/0.43 = 4.5 at 30 K and 1.79/0.51 = 3.5 at 40 K; up to about 6 at 110-120 K.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote the ratio. (checklist P-3, P-4)

**Reply for the authors.** "Comparable" can be read as the same order of magnitude, in contrast to the Fe-free film with a linear, electron-like Hall signal (Fig. S5(b)). The abstract and p. 7 claim only that electrons and holes coexist, and no conclusion uses compensation, so the finding is a wording correction.

**Strongest reading.** Both carrier types are needed by the fit, with electrons several times more numerous.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** State densities with uncertainties and the ratio.
- **Summary:** The fitted densities differ by a factor of about 3.5 to 6, so the carriers are not compensated.

### D-03: High mobilities

**Claim (verbatim).** "exhibit rapidly enhanced mobilities, exceeding 3000 cm2/V·s at 27 K" (p. 5; Fig. 4(b); abstract)

**Internal evidence.** Fig. 4(b) gives μe = 4900 and μh = 3150 cm²/Vs at 30 K; no 27 K fit is plotted. The four-parameter fit uses a window below 1.5 T and averages genetic-algorithm runs, with no errors. The film of Figs. 4 and S7 is not the #2 of Fig. 3: its MR at 1.47 T, 30 K is about 13%, while #2 shows about 3% at 1.5 T, 27 K.

**Literature.** Two-carrier expressions are standard [C-010]; mobilities of about 10^4 cm²/Vs are typical of reduced SrTiO3 [C-002].

**Alternatives.** The mobile carriers are in the substrate, and the nominal film thickness then misstates the densities.

**Standard practice.** Fit errors, window dependence, and an identified sample (P-25). (checklist P-2, P-13, P-20, P-23, P-25)

**Strongest reading.** The low-field data of one sample are described by two carrier types with mobilities of a few thousand cm²/Vs at 30 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 4(b), S7; C-002
- **Would settle it:** Fit with uncertainties and fit-window test on an identified film after the substrate control.
- **Summary:** The fit gives these values for one sample, but they are not tied to the film and no uncertainty or fit degeneracy is shown.

### D-04: Densities weakly temperature dependent

**Check.** ne falls from 1.95 to 1.43×10^21 cm^-3 and nh stays near 0.3-0.5 (Fig. 4(b)). It is a statement about fit outputs; see D-03 for their standing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted densities change by less than about 25% between 30 and 140 K.

### D-05: Consistency with resistivity

**Claim (verbatim).** "the enhanced carrier mobilities are fully consistent with the ultralow residual resistivity and exceptionally large RRR observed in these films" (p. 5)

**Internal evidence.** Eq. (3) at 30 K: ρ = 1/[e(ne μe + nh μh)] = 1/[1.602×10^-19 C × (1.95×10^21×4900 + 0.43×10^21×3150) cm^-1 V^-1 s^-1] = 5.7×10^-7 Ω·cm. Fig. 2(b) gives #2 about 0.127 μΩ·cm at 30 K (4.5 times less); #1 about 0.06; #3, from Fig. S3(a), about 0.016. At 40 K: 0.94 μΩ·cm from the fit, about 0.19 for #2 (Fig. S2(a)). At 100 K: 7.2 μΩ·cm against about 1.28. Eq. (3) with the fit therefore matches none of the films shown.

**Literature.** Not needed.

**Alternatives.** The Hall film is a further δ = 0.52 film with higher resistivity that is never shown; then the consistency claimed for "these films" is still not demonstrated.

**Standard practice.** Show ρ(T) of the fitted film and the ρ(0) values used in the fit. (checklist P-3, P-4, P-25)

**Reply for the authors.** Fig. S7 identifies the fitted film only as a δ = 0.52 film, and p. 4 notes sample-to-sample variation (the three named films already differ by a factor of about seven at 30 K). A film with 0.57 μΩ·cm at 30 K would still be more than a hundred times below the δ = 0 film (about 134 μΩ·cm, Fig. S1(a)). So the comparison with other films does not contradict the claim; it shows only that quantitative consistency with the record films is not demonstrated. No conclusion of the paper uses this sentence: the low resistivity is measured directly and the mobilities are judged under D-03.

**Strongest reading.** Mobilities of a few thousand cm²/Vs imply a sub-μΩ·cm resistivity, far below that of the Fe-free film; agreement with the resistivities of films #1 to #3 is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 4(b), S2(a), Eq. (3)
- **Would settle it:** Publish ρxx(T) of the film used for Figs. 4 and S7.
- **Summary:** Consistent in order of magnitude only: the fit implies 0.57 μΩ·cm at 30 K, several times that of any δ ≈ 0.5 film shown.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
