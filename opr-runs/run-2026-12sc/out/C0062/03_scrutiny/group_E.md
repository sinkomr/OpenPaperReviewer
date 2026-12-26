# Phase 3: Group E, Domain-wall mechanism and conclusions

### E-01: Tinkham form gives cusps

**Check.** Solving Eq. (17) reproduces Eq. (18) (which drops the absolute value on sin φ) and a cusp at φ = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A |sin φ| term gives a cusp.

### E-02: Domain-wall form matches much better

**Claim (verbatim).** "Hence, the domain-wall mechanism of tetragonal Hc2 (ϕ) anisotropy describes the observed effect much better than the Hc2 (ϕ) modulation from the anisotropy of electron dispersion or of SC order parameter." (Sec. IV.4, p. 9)

**Internal evidence.** No overlay, fitted γ or residual is given; Fig. 8 uses γ = 0.1–0.7. Recomputed at the γ that reproduces the measured max/min, the Tinkham form has a half width of 13° (ratio 1.33) and 15° (1.6), against about 10° measured and 24–26° for the ellipses.

**Literature.** Not needed.

**Alternatives.** Pinning dips also give sharp features [C-006].

**Standard practice.** Overlay and fit both criteria (P-12).

**Strongest reading.** A cusped form is closer to the data than a smooth one; it does not reproduce them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 6, 8
- **Would settle it:** Fit Eqs. (1) and (18) to both panels and show residuals.
- **Summary:** Closer in shape than ellipses, but still too broad; no overlay or fit is shown.

### E-03: Data explained by domain inhomogeneity

**Claim (verbatim).** "In Sec. IV.4 we show, that the observed Hc2 (ϕ) dependence in FeSe can be explained and quantitatively described by spatial inhomogeneity in form of orthogonal nematic domains due to the suppression of SC order parameter on the boundaries between these domains." (Sec. V, p. 10; Abstract)

**Internal evidence.** Sec. IV.4 itself postpones a quantitative description of the enhancement along twin boundaries to future work, then uses a free γ in the Tinkham form without fitting it. Nothing links γ to a domain width or boundary property.

**Literature.** Enhancement of a parallel field above bulk Hc2 needs a slab no thicker than a few coherence lengths [C-005][C-012] (E-04). Terashima et al. observe twin-plane dips of interlayer resistance in FeSe and explain them by vortex pinning with vortex spacing 30–66 nm and twin spacing about 300 nm [C-006].

**Alternatives.** Twin-boundary vortex pinning: it follows the twin planes, gives narrow features, and is stronger at lower resistance, as Fig. 3c against 3d.

**Standard practice.** A test that separates pinning from Hc2 (P-8), a fit (P-12) and the formula's range (P-10).

**Strongest reading.** The four-fold pattern is plausibly tied to twin boundaries. That they raise Hc2, as modelled, is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV.4; C-005; C-006
- **Would settle it:** Temperature, field and current dependence of the lobe width (Terashima et al. find it scales as T^1/2 B^-3/4), and a fit with independently measured twin spacing.
- **Summary:** No quantitative description is given, the slab enhancement needs thinner domains, and vortex pinning is not excluded.

### E-04: Required width comparable to penetration depth

**Claim (verbatim).** "For the large amplitude of the resulting tetragonal Hc2 (ϕ) modulation the domain width must be comparable or less than the magnetic penetration depth λ. This condition is fulfilled in FeSe, where λab (0) ≈ 450nm" (Sec. V, p. 10; Sec. IV.4; Abstract)

**Internal evidence.** The paper takes d < √5 λ(T). That is the condition for the parallel-field transition of a film to be second order [C-009], not for its critical field to exceed bulk Hc2. For d ≪ ξ, H∥ = √12 Φ0/(2πξd), so H∥/Hc2 = √12 ξ/d [C-005][C-012]; Tinkham's thin-film form is quoted for d < 1.84 ξ(T) [C-012]. Here ξ is the in-plane length across the wall, ξ_ab. The measured in-plane fields, 0.25–0.7 T, give √(Φ0/2πH) ≈ 36–22 nm, which is √(ξ_ab ξ_c); with ξ_ab/ξ_c about 4, as taken in [C-006], ξ_ab ≈ 44–72 nm. An enhancement of 1.3–1.6 then needs d ≈ 2.2–2.7 ξ_ab, about 100–200 nm at most (order of magnitude; the formula is at the edge of its range there). At d = 450 nm, √12 ξ_ab/d is below about 0.6: no enhancement.

**Literature.** [C-005], [C-009], [C-012].

**Alternatives.** Surface-like nucleation at an insulating wall (Hc3) is independent of width but requires a boundary that does not suppress superconductivity, opposite to what is assumed.

**Standard practice.** State the thickness range of the formula and compare with ξ(T) (P-10).

**Strongest reading.** Any slab-confinement effect would need superconducting regions no wider than about 100–200 nm at 8.85 K, below the reported twin spacing of order 300 nm [C-006].

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-005; C-009; C-012
- **Would settle it:** Image the twin spacing on the measured crystal and compare with ξ(8.85 K).
- **Summary:** The relevant length is the coherence length, not λ; a few-hundred-nm slab gives no appreciable enhancement.

### E-05: Agreement with STM

**Claim (verbatim).** "Such an inhomogeneous domain structure also agrees with various STM measurements [25–28]." (Sec. V, p. 10; Abstract)

**Internal evidence.** No STM comparison of widths or directions is made.

**Literature.** Song et al. support suppressed superconductivity and vortex accumulation at twin boundaries [C-003]; they do not support a Hc2 enhancement or a required width. Typical spacing cited by Terashima et al. is about 300 nm [C-006].

**Alternatives.** The same STM facts support the pinning explanation.

**Standard practice.** Quantitative comparison (P-9).

**Strongest reading.** Twin boundaries exist in FeSe, lie along two orthogonal directions and suppress superconductivity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-006
- **Would settle it:** Compare measured widths with the width the model needs.
- **Summary:** STM shows twin boundaries that suppress superconductivity, not slabs narrow enough for the model.

### E-06: Source of information on domain structure

**Claim (verbatim).** "This provides an independent source of experimental information about the domain structure in FeSe." (Sec. V, p. 10)

**Internal evidence.** No width, density or boundary parameter is obtained from the data.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** An extracted parameter with uncertainty (P-6).

**Strongest reading.** Angle-resolved transport can detect twin-plane directions, as earlier work showed [C-006].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Sec. V
- **Would settle it:** Extract a domain parameter and check it by imaging.
- **Summary:** No domain property is extracted.

### E-07: Agreement for other materials

**Claim (verbatim).** "Only by including the nematic contribution of the twins did we achieve good agreement with the experimental data for FeSe, as well as for other nematic superconductors – the kagome superconductor CsV3 Sb5 [18] and bismuth selenide [23]." (Sec. I, p. 2)

**Internal evidence.** No figure, fit or discussion of either material appears after this sentence.

**Literature.** Not needed.

**Alternatives.** Text left from another draft.

**Standard practice.** Show the comparison (P-7).

**Strongest reading.** Nothing about these materials is established here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: whole text, no such comparison
- **Would settle it:** Show the comparisons or remove the sentence.
- **Summary:** The paper contains no comparison with CsV3Sb5 or Bi2Se3 data.

### E-08: Not explained by uniform nematic order

**Check.** Correct by symmetry: one orthorhombic domain allows only period 180°; a four-fold pattern needs a twinned average or another cause.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A single orthorhombic domain cannot give four-fold symmetry.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
