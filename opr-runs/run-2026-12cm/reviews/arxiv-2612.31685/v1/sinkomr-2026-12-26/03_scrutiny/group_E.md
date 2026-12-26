# Scrutiny, group E: interactions

### E-01: f and M0 growth

**Claim (verbatim).** "the magnetic volume fraction of the arrays grows from 0.09 to 0.20 and the magnetization of the alloy from about 83 to 164 kA m−1 with t" (Abstract; Sec. 2.4, Table 3)

**Internal evidence.** M0 = sigma[1.20(1-P)+8.0f]/f reproduces Table 3. With outer diameter 520 nm and unchanged inner diameters, P is about 0.35 and f about 0.23-0.34 rather than 0.09-0.20, lowering M0 by roughly 20-40%. The paper notes NT-2.5 may be overestimated in t.

**Literature.** sigma is from [24], not reachable [C-004].

**Alternatives.** Low M0 of NT-2.5 from geometry error rather than composition; surface film on the weighed pieces.

**Standard practice.** P-2, P-9.

**Strongest reading.** f and M0 computed from nominal geometry rise with deposition time; sigma rising 4.5 to 12.9 emu/g is the measured part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; paper: Fig. 1; C-004
- **Would settle it:** Measured pore density, diameters and wall thickness with propagated uncertainty.
- **Summary:** The arithmetic follows from nominal geometry, which Fig. 1 does not bear out; no uncertainty is carried.

### E-02: mean dipolar field

**Claim (verbatim).** "so that the mean dipolar field rises from about 50 to 210 Oe" (Abstract; Table 3)

**Internal evidence.** 2 pi M0 f reproduces Table 3. Since M0 f = sigma x mass density, the value rests mainly on sigma (+/-4%) and the porosity. The paper's own f = 1/3 expression 2 pi M0(1-3f) contains an axial interaction of -4 pi M0 f (and +2 pi M0 f transverse), twice Table 3.

**Literature.** [31] uses alpha_z = 2 pi Ms P for solid wires, reports that it agrees with the field measured from remanence curves, writes the axial field as alpha_z(1 + m) (so 4 pi Ms P at saturation) and notes that 4 pi Ms P is also assumed [C-002].

**Alternatives.** Factor of two between the demagnetized and saturated states; geometry (A-07): with a 520 nm outer diameter and the same pore density and inner diameters, the same formulas give about 75, 160, 230 and 285 Oe.

**Standard practice.** P-2, P-14.

**Strongest reading.** A demagnetizing interaction field of order 100 Oe or more, rising about fourfold, is expected.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; C-002
- **Would settle it:** Interaction field measured from the remanence curves or FORC, or stated range between conventions.
- **Summary:** The 47-206 Oe values are a published wire convention applied to nominal tube geometry, with no measured field or uncertainty.

### E-03: field overtakes coercivity

**Claim (verbatim).** "and overtakes the axial coercivity" (Abstract)

**Internal evidence.** Hint/Hc(0) = 0.4, 0.9, 2.1, 2.6: the computed field is below Hc for the thinnest wall and above it for the two thickest. Where the crossing lies is judged in E-04; the size of the field in E-02.

**Literature.** Not needed.

**Alternatives.** Convention and geometry change the ratio (E-02) but leave it well above 1 for the thick walls.

**Standard practice.** P-9.

**Strongest reading.** As written, for the computed mean field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** In Table 3 the computed field goes from 0.4 to 2.6 times the axial coercivity across the series.

### E-04: crossing thickness

**Claim (verbatim).** "exceeds the axial coercivity from t = 70 nm on" (Conclusions; also Abstract ("at the thickness where the remanence anisotropy reverses"))

**Internal evidence.** Hint/Hc(0) = 0.9 at 70 nm and 2.1 at 110 nm; Sec. 4.3 says close to one in NT-5. The anisotropy reverses between 50 and 70 nm, while the computed ratio crosses 1 between 70 and 110 nm. With a 4 pi convention (E-02) it would exceed Hc at 70 nm, but that is not what the paper computes, and geometry uncertainty moves the ratio by a comparable amount. Headline is no: that the field overtakes Hc is E-03; this claim is about where.

**Literature.** Not needed.

**Alternatives.** Rounding: 108/114 = 0.95, still below 1. With the Fig. 1 diameter the same formulas give about 1.4 at 70 nm, so the verdict rests on the paper's own Table 3. Sec. 4.3 already says the ratio "is close to one in NT-5".

**Standard practice.** P-8, P-9.

**Strongest reading.** Computed Hint is comparable with Hc at 70 nm and exceeds it from 110 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3; paper: Sec. 4.3
- **Would settle it:** Reword to match Table 3, with uncertainties on the ratio.
- **Summary:** Table 3 gives Hint = 108 Oe against Hc = 114 Oe at 70 nm, a ratio of 0.9.

### E-05: interactions assist reversal

**Claim (verbatim).** "and the dipolar field of the array assists it increasingly as the wall thickens." (Abstract; Sec. 4.3)

**Internal evidence.** Hc(0) falls while Hint rises, but Hc is flat from 110 to 162.5 nm (77, 78 Oe) while Hint rises 159 to 206 Oe.

**Literature.** [11] calculates that interactions lower Hc in arrays of oxide tubes [C-009].

**Alternatives.** Wall-thickness dependence of reversal itself; composition or grain change with deposition time.

**Standard practice.** P-4, P-7.

**Strongest reading.** Interactions plausibly contribute to the lower axial Hc of the thicker-walled arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 3; C-009
- **Would settle it:** Vary pore density at fixed t, or measure released tubes.
- **Summary:** A demagnetizing field should lower axial Hc, but wall thickness, M0 and interaction change together and no test separates them.

### E-06: linear scaling of widths

**Claim (verbatim).** "Second, the axial Δm lobe and the FORC distributions widen along Hu with t, as expected from the linear scaling of the distribution widths with the mean field [31]." (Sec. 4.3)

**Internal evidence.** [31] gives width along Hu equal to alpha_z. Hint grows 4.4 times; quoted widths grow about 1.8 times, contour readings 1.6-2.5 times at the peak. Delta m half-depth width: about 2.0 x 129 = 260 Oe (NT-2.5) and 3.5 x 78 = 270 Oe (NT-20), +/-40 Oe. Delta m has no Hu axis.

**Literature.** [31] derived for solid-wire arrays [C-002].

**Alternatives.** An offset from intrinsic width could restore a linear (not proportional) relation; the paper fits none.

**Standard practice.** P-14, P-15.

**Strongest reading.** FORC distributions broaden as the computed interaction field grows (Sec. 3.5, Fig. 5). Sec. 4.3 offers this only as agreement, so the conclusion on interactions does not rest on strict proportionality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 5; paper: Table 3; C-002
- **Would settle it:** Plot measured widths against Hint with uncertainties.
- **Summary:** FORC widths grow, but not in proportion to Hint, and the axial Delta m lobe barely widens in oersted.

### E-07: not a uniformly rotated remanence

**Claim (verbatim).** "while the axial preference is lost here at f ≈ 0.1. The remanent state is thus not a uniformly rotated one." (Sec. 4.3)

**Internal evidence.** 2 pi M0(1-3f) changes sign at 1/3, above all f here; even f = 0.34 (diameter from Fig. 1, NT-20) is only at the threshold.

**Literature.** [32] finds a critical porosity of 35-38% for Ni wires [C-011]; [14] treats tubes [C-012].

**Alternatives.** Membrane-stress or grain anisotropy could also move the easy axis.

**Standard practice.** P-14.

**Strongest reading.** As written, for shape and dipolar terms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3
- **Summary:** Uniform mean-field magnetostatics cannot reorient the axis at f near 0.1-0.3.

### E-08: antiparallel and flux-closure remanence

**Claim (verbatim).** "flux-closure (azimuthal) configurations, whose stability increases with wall thickness in electroless NiCo–B tubes [22], add remanence perpendicular to the axis." (Sec. 4.3)

**Internal evidence.** For M along the azimuth over the full circle the vector sum is zero, so it adds no remanence; a perpendicular remanence needs a broken closure such as an onion state.

**Literature.** [22] reports azimuthal anisotropy rising with wall thickness in NiCo-B, stronger with Co [C-019]; it does not show flux closure adding remanence.

**Alternatives.** Onion-like states after perpendicular saturation; anisotropy from stress or grains.

**Standard practice.** P-5.

**Strongest reading.** Non-uniform states must be involved. No added perpendicular remanence is needed for the reversal: mr(90) also falls (0.40 to 0.18, Table 2), and faster axial loss, as from the antiparallel arrangements of Sec. 4.3, would suffice. The flux-closure sentence is not carried into the abstract or Sec. 5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; C-019
- **Would settle it:** Micromagnetic states or imaging after 90 deg saturation.
- **Summary:** A closed azimuthal state has zero net moment and no configuration is measured or simulated.

### E-09: origin of low M0 in NT-2.5

**Claim (verbatim).** "with the present data we cannot separate these two contributions." (Sec. 4.3)

**Internal evidence.** The two named causes (B-rich first layers, overestimated t) are not separable from the data shown.

**Literature.** Not needed.

**Alternatives.** Outer diameter also uncertain (A-07).

**Standard practice.** P-2.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3
- **Summary:** A fair limitation; geometry evidence in Fig. 1 adds to it.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
