# Group E: Quasiparticle interference and DBS-QPI

### E-01: Nine-ring QPI pattern

**Check.** Figs. 4f-h show a central ring plus eight features around it after four-fold symmetrization and Gaussian background subtraction (both stated). Because the FFTs are symmetrized, the four-fold structure is partly imposed by processing (P-44); unsymmetrized FFTs are not shown (P-15). The ring pattern itself matches published QPI on this material [13], and nothing downstream depends on its detail.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Assignment of q1 (intra-pocket) and q2, q3 (inter-pocket)

**Check.** The schematic Fermi surface (Fig. 4e), with electron pockets only at the zone corners, follows the ARPES literature cited; the assignment of q-vectors in Fig. 4f is the standard geometric one. Not tested against a dispersion analysis, but routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: What DBS-QPI predicts for a sign-changing gap

**Claim (verbatim).** "For unconventional superconductors with sign change between different Fermi surfaces, additional phase shifts are expected near the bound state induced by nonmagnetic impurities. This phase information can be obtained from the recently developed defect bound states-QPI technique24–27, where a pair of positive and negative peaks are expected to appear in gpr (q,+E) and gpr (q,−E)" (p. 8)

**Internal evidence.** Method statement resting on refs. 24-27.

**Literature.** Ref. 25 [C-005], opened, defines the phase-referenced transform exactly as Eqs. (1)-(2) and shows simulations (LiFeAs model) in which the sign inversion between ±EB occurs at specific interband wavevectors and depends on both gap structure and impurity type: for s± "there is a sign inversion between ±EB1 for the majority of the qh1,2−e signal ... with both nonmagnetic and magnetic scattering potentials", while for s++ with a magnetic impurity "the sign ... is mostly preserved"; at other wavevectors the pattern is reversed ("This trend is opposite at the vector qh3−h3"). So the prediction is q-resolved and model-dependent, not a generic "pair of positive and negative peaks" in an annulus. Ref. 25 also warns that phase depends on "the symmetry, shape and size of a defect" and its position. Ref. 26 [C-006] uses the integrated-annulus form and states the expectation as "negative for nonmagnetic impurity in a superconductor with sign reversal gaps and positive for magnetic impurity in a superconductor with sign preserved gaps", citing ref. 25. Sharma et al. [C-009] (2021, later work) note that the bound-state approach "has proven problematic because the elementary HAEM concept ... is only valid in the weak scattering range".

**Alternatives.** Not applicable to a method statement; see E-07.

**Standard practice.** AH-3.

**Strongest reading.** The cited method predicts, in model calculations, sign changes between ±EB at those wavevectors that connect gap regions of opposite sign, with patterns that also depend on the impurity's magnetic character; identifying a sign change requires knowing which wavevectors are integrated and, in the method's original form, comparison with simulations.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-009
- **Would settle it:** A DBS-QPI simulation for the FeSe/STO band structure with s++ (magnetic impurity), s± and nodeless-d gaps, integrated over the same window as Fig. 5i.

### E-04: g_pr(q,+E) positive everywhere

**Check.** True by construction: Eq. (1) sets g_pr(q,+E) = |g(q,+E)|, which cannot be negative. Figs. 5e-f agree. The observation carries no physical information, and so the "positive peak" at +4.4 meV in Fig. 5i measures only the FT amplitude at the bound-state energy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: The annulus is "overwhelmingly negative" at −4.4 meV

**Claim (verbatim).** "Particularly for E = −4.4 meV, the region between the two circles (defined by 0.24π/a < q < 0.64π/a, where a is the Fe-Fe bond length) is overwhelmingly negative, indicating that this pocket contains a sign-reversal inter- or intra-pocket scattering." (p. 8)

**Internal evidence.** In Fig. 5g, the colour scale runs from +1 (red) to -0.52 (blue); the annulus contains strong blue regions on the left and right and some red at top and bottom, and the integrated value at -4.4 meV in Fig. 5i is strongly negative (-15 a.u.). "Overwhelmingly negative" is a fair description of the integral. The second half ("this pocket contains a sign-reversal inter- or intra-pocket scattering") does not say which pockets the annulus connects and is interpretation (E-07).

**Strongest reading.** The phase-referenced signal in the annulus is predominantly negative at -4.4 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: Positive and negative peaks at ±4.4 meV in the integrated signal

**Claim (verbatim).** "Clearly, a positive and negative peak is seen at + and − 4.4 meV, energy positions of the impurity-induced bound states" (p. 8)

**Internal evidence.** Fig. 5i shows a positive maximum (~9 a.u.) at +4.4 meV and a negative minimum (~-15 a.u.) at -4.4 meV, coinciding with the Fig. 2e-f bound-state energies; the integrated signal is positive below about -8 meV and above zero. No error bars are given (P-18, P-22); the shape is smooth and the extrema are large compared with the point-to-point scatter.

**Strongest reading.** As written, for one defect.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: The DBS-QPI result indicates (confirms) a sign-changing gap

**Claim (verbatim).** "indicating a sign changing pairing parameter for single layer FeSe/STO." (pp. 8-9; abstract: "This is further confirmed by defect bound state quasiparticle interference that shows a sign changing behavior")

**Internal evidence.** E-06 is shown for one defect, two more in S16-S17 (not available), robustness to window in S15 (not available). Missing from the paper: (a) how the defect was placed at the FT origin and with what precision, field of view, pixel size and drift correction (P-31, P-43, Q-5); (b) which pockets the annulus 0.24-0.64 π/a connects: the paper says only "inter- or intra-pocket" (p. 8), and the window's units are inconsistent (E-10); (c) any simulation of g_pr for FeSe/STO under competing scenarios; (d) the acquisition mode, with stabilisation at 12 mV inside the gap, above the +4.4 meV state (P-27). Also, the hole-like and electron-like maps that enter the phase reference have very different shapes (a central blob at -4.4 meV, four lobes at +4.4 meV; Figs. 2b-c, 5b-c). The Fourier transform of a central feature is of one sign at small q, while that of lobes at radius r0 changes sign near q ≈ 2.4/r0; reading r0 ≈ 5 Å from Fig. 2c gives q ≈ 0.48 Å⁻¹ ≈ 0.58π/aSe-Se (aSe-Se ≈ 3.8 Å), inside the annulus (reviewer's order-of-magnitude estimate, Phase 7 §2). So a negative g_pr(−EB) in this window is what the bound state's own particle/hole spatial asymmetry would produce, and that asymmetry occurs also for magnetic impurities in sign-preserving superconductors (C-08). The paper does not separate this form-factor contribution from a gap-sign effect.

**Literature.** Ref. 25 [C-005] stresses that the phase depends on defect shape, size and position and that s± and s++ differ in the sign pattern at particular wavevectors; it reached its LiFeAs conclusion by comparison with simulations, which this paper lacks. Ref. 25 also shows that magnetic impurities in an s± superconductor give sign inversion too, so the DBS-QPI sign alone does not establish nonmagnetic scattering. Sharma et al. [C-009] report that an error "on the order of ~1% of a crystal unit cell in the coordinate of the origin" produces significant errors in Re and Im of the transform, and that the bound-state version is outside the weak-scattering regime where the simple sign criterion was derived. Ref. 26 [C-006] used the same integrated form in (Li,Fe)OHFeSe and checked a second, field-independent impurity.

**Alternatives.** (1) Spatial form factor of the bound state (above), not excluded. (2) Magnetic impurity in sign-preserving gap: ref. 25's s++ simulations show "mostly preserved" sign at the interband vector in LiFeAs, but no simulation for FeSe/STO is given, and the annulus is not tied to a specific vector. (3) Origin misplacement: not addressed. (4) Setpoint effect from the 12 mV stabilisation [C-010]: not addressed.

**Standard practice.** AH-3; P-14, P-27, P-31, P-38; P-10 for a tier-3 conclusion.

**Strongest reading.** Around one Fe-site defect, the phase-referenced Fourier signal integrated over 0.24-0.64 π/a changes sign between +4.4 and -4.4 meV, peaking at the bound-state energies. This is what a sign-changing gap would give but is also expected from the different shapes of the particle and hole parts of any bound state; without simulations and the missing analysis details it does not establish a sign change.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 8, Figs. 2b-c, 5a-i, Methods Eqs. (1)-(3); C-005; C-009
- **Would settle it:** A simulation of g_pr(q,±E) for FeSe/STO with a realistic Fe-site impurity for sign-preserving (with magnetic scattering) and sign-changing gaps, integrated over the same window, compared with Fig. 5i, together with the centring procedure and its precision.

### E-08: Robustness to integration window (S15)

**Check.** Evidence in S15 (not available). The windows tested all start at 0.24 or 0.32 and end at 0.64 or 0.72 π/a, so they share most of their area; they test edge sensitivity, not the form-factor question raised in E-07.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Supplementary Fig. S15 (not available)
- **Would settle it:** Supplementary Fig. S15.

### E-09: Same result for another type A (6.4 meV) and a type B (9.0 meV) defect

**Check.** Evidence in S16-S17 (not available). These are the only replications of the single-defect DBS-QPI result (P-38). The type B state at 9.0 meV lies at or beyond the inner coherence peak (Δ1 = 11.1 meV, type B quoted at -8.3 meV in Fig. 1f), where separating bound-state and coherence-peak contributions is harder.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Supplementary Figs. S16-S17 (not available)
- **Would settle it:** Supplementary Figs. S16-S17.

### E-10: Integration window and its units

**Claim (verbatim).** "The integral region is selected as 0.24/aSe< q < 0.64/aSe, slight smaller than that of (Li1−xFex)OHFe1−yZnySe (0.18/aSe < q <0.77/aSe35 or 0.37/aSe < q < 0.74/aSe26)" (p. 9)

**Internal evidence.** The same window is given three ways: "0.24π/a < q < 0.64π/a, where a is the Fe-Fe bond length" (p. 8), "0.24/aSe < q < 0.64/aSe" (p. 9) and "0.24π/aSe-Se < q < 0.64π/aSe-Se" (Fig. 5 caption). The Fe-Fe bond length is aSe-Se/√2, so the first and third differ by a factor √2 = 1.41; the second omits π (a factor 3.14). Ref. 26 [C-006] gives its window as "0.37π/aSe−Se < q < 0.74π/aSe−Se", so the π is also dropped in the comparison. A reader cannot reproduce the window.

**Strongest reading.** The window is most likely 0.24-0.64 π/aSe-Se (caption), but this is not certain.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, p. 9, Fig. 5 caption; C-006
- **Would settle it:** State the window once, in Å⁻¹.

### E-11: Phase term equals −1 for a π phase shift

**Check.** Eq. (3) is the identity cos(a − b) = cos a cos b + sin a sin b with cos θ = Re g/|g| and sin θ = Im g/|g|; cos π = −1. Correct, and identical to ref. 25's Eq. (13) [C-005].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07
- Registry changes made in this phase: none
