# Group D: Atomic-scale structure

### D-01: sharp Te-passivated interface

**Check.** Fig. 9a, 9b and 9d show an abrupt transition with a single Te-assigned layer between Si and the first QL.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9a, 9d
- **Summary:** Images and profile show an abrupt interface with one extra layer.

### D-02: QL-BL alternation

**Check.** Fig. 9c and 9d show regular QL and BL alternation over the field shown, about 10 nm; the image is low-pass filtered.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9c, 9d
- **Summary:** The imaged region alternates five-layer and two-layer blocks.

### D-03: STEM unit-cell length

**Check.** XRD gives c = 41.89 Å = 4.189 nm; the text's 4.90 Å is also off by a unit. Calculation from Fig. 9d: the bilayer centres repeat every 96.9 image pixels at 68.75 pixels/nm = 1.41 ± 0.02 nm; three repeats = 4.23 nm. The profile therefore agrees with XRD to about 1 %, and the quoted number does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9d; paper: Fig. 6
- **Would settle it:** Correct the value and state the STEM scale calibration.
- **Summary:** 4.90 (Å in text, nm in figure) disagrees with c = 4.19 nm; the plotted profile itself gives about 4.23 nm.

### D-04: strain-free inference

**Check.** No separation value or strain is given. Film relaxation is better supported by the XRD a = 4.45 Å (Fig. 6e), which matches the bulk value used in [C-002].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d
- **Would settle it:** Cite the XRD in-plane lattice parameter, or give an in-plane strain from STEM.
- **Summary:** An out-of-plane interface spacing, with no number or reference, does not measure film strain.

### D-05: gap asymmetry

**Claim (verbatim).** "Atomic-resolution imaging further uncovers asymmetric van der Waals gaps within the stacking sequence, identifying an intrinsic structural asymmetry between the quintuple and bilayer units." (Abstract, p. 1)

**Internal evidence.** Table 1: d_QB = 2.47 ± 0.04, d_BQ = 2.36 ± 0.04 Å. Calculation: difference 0.11 Å, uncertainty sqrt(0.04^2 + 0.04^2) = 0.057 Å if independent, 1.9 sigma; what ± means and the number of profiles are not given. Control from the paper's own data: digitised peak positions in Fig. 9d (1 image pixel = 0.15 Å) over three periods give, inside each QL, successive Te-Bi, Bi-Te, Te-Bi, Bi-Te spacings of 1.78, 1.80, 2.30, 1.71 Å (means). The two bonds to the central Te (1.80 and 2.30 Å) are equal by symmetry in Bi2Te3-type QLs, yet differ by 0.5 Å. The same profile gives gaps of 2.67 Å (three values) and 2.13 Å (two values), which do not match Table 1 either. Their mean, 2.40 Å, is close to the symmetric value. The two gaps in the profile differ in the direction the paper claims (d_QB > d_BQ), but by about 0.5 Å, five times the Table 1 difference.

**Literature.** Nabok et al. treat the structure as R-3m with an inversion centre; their listed optimised coordinates (c = 41.57 Å) give equal QL-BL gaps of 2.40 Å, inner QL bonds of 1.97 Å and outer bonds of 1.72 Å [C-002]. Bos et al. fit the series in R-3m [C-003]. Unequal gaps on the two sides of a bilayer break that inversion symmetry.

**Alternatives.** Peak overlap in a projected profile, scan distortion, residual tilt, filtering, or a short-profile statistical fluctuation. The paper argues against tilt only, from repeat lamellae it does not show.

**Standard practice.** A tier-3 claim needs many profiles, 2D column fitting, both scan directions, image simulation for tilt and thickness, and the QL bonds as an internal control (P-15).

**Reply the authors could make.** If inversion symmetry is broken, as claimed, the two inner QL bonds need not be equal either, and Table 1 rests on several lamellae, not on this one profile. The paper does not report a distorted QL: it describes Bi2Te3 QLs in R-3m (Fig. 1, p. 2). Table 1 is stated to come from line profiles like this one, with no count or spread (p. 18).

**Strongest reading.** One published profile shows unequal apparent gaps; an intrinsic asymmetry is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 9d; C-002
- **Would settle it:** Atomic-column fitting on many unfiltered, distortion-corrected images in two scan orientations, showing that symmetry-equivalent QL bonds agree while the two gaps do not.
- **Summary:** A 0.11 Å difference at about 2 standard uncertainties, while the same profile shows a 0.5 Å asymmetry between bonds that should be equal.

### D-06: repeat lamellae argument

**Check.** No per-lamella values, counts or spread are reported. A bias from scan, probe or profile analysis would repeat across lamellae cut the same way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.2
- **Would settle it:** Per-lamella gap values with the inner-QL control and scan-rotation tests.
- **Summary:** No number of lamellae or values are given, and repetition would not remove a systematic common to all.

### D-07: why hybrid gaps are smaller

**Check.** Calculation: d_BB - d_QB = 0.03 ± 0.06 Å, not resolved; d_QQ - d_QB = 0.08 ± 0.06 Å, marginal; d_BQ is lower by 0.14-0.19 Å. Reference gaps come from other papers (Table 1). The charge-transfer reading agrees with the transfer from BL to QL found in [C-002].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Give the reference gaps measured the same way, or a calculation that compares them.
- **Summary:** d_BQ is below the reference gaps; d_QB is within uncertainty of d_BB, and the cause is not tested.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
