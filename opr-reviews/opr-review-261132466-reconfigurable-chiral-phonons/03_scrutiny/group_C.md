# Group C: Raman-tensor model and mechanism

Re-read: pp. 4–5, Eqs. 2–3, Fig. 2e; p. 7 (resonance picture); Fig. 4b; Fig. 5b2.

### C-01: intensities and DoCP from the tensors (Eq. 3)

**Check.** Recomputed. With R± = (R1 ∓ iR2)/√2, the C3 tensors of Eq. 2, ei = (1, ±i, 0)/√2 and I ∝ |es†·R·ei|², one gets Iσ+σ−[R−] = 2|c + ie|², Iσ−σ+[R+] = 2|c − ie|², all co-circular and wrong-chirality intensities zero, and DoCP = 2 Im(ce*)/(|c|² + |e|²); for e = 0 (D3) DoCP = 0. A numerical check with random complex c, d, e, f gave DoCP 0.6503 from the intensities and 0.6503 from Eq. 3. The out-of-plane elements d, f do not enter in backscattering, as expected.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: C2 breaking adds tensor elements

**Check.** Lowering D3 to C3 removes the C2 axes, which allows the extra in-plane element e (and f) in the E-mode tensors; this is standard group theory, consistent with the C3 representation Γ = A + E for t(m+n)LG [C-005] and with the standard tabulation [C-003] (entries not compared at abstract level, but the forms reproduce Eq. 3, see C-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: prior evidence [43] that C2,1 in t(2+1)LG is resonant at 2.33 eV and 12.5°

**Claim (verbatim).** "Previous studies on GMSs at θ = 12.5° have indicated that the C2,1 phonons in t(2+1)LG are resonantly excited within the vHS range at Eex = 2.33 eV [43], introducing complex values for the Raman tensor elements c and e." (p. 5)

**Internal evidence.** The paper's own Fig. 4c,d shows the C2,1 DoCP rising from ≈0.1 at 2.18 eV to ≈0.7 at 2.33 eV, and the text reports a strong intensity variation with Eex (Fig. S6, not supplied). That is direct, in-paper evidence of a resonance window near 2.3 eV for this sample.

**Literature.** By its abstract, [43] studies twisted bilayer graphene (R, G and 2D bands), which has no C2,1 mode and is not t(2+1)LG [C-002]. It supports angle-dependent vHS resonance in an analogous structure, not the statement about C2,1 in t(2+1)LG. Ref. [24] [C-001], which the paper cites elsewhere, shows resonant enhancement of C modes in t(m+n)LG; it is the closer support. That resonance makes tensor elements complex is supported in general by [40], [41] [C-010, C-011].

**Alternatives.** Tensor elements of graphene are complex at any visible energy because graphene absorbs throughout the visible; resonance with vHS changes their relative phases strongly but is not the only source of complex values. This does not affect the logic of Eq. 3, which needs a relative phase.

**Strongest reading.** C2,1 in this t(2+1)LG sample is resonantly enhanced near 2.3 eV (from the paper's own data and [24]); [43] supports this only by analogy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001; paper: Fig. 4c,d
- **Would settle it:** The C2,1 resonance profile of this sample (Fig. S6) cited in place of, or alongside, [43].

### C-04: the DoCP arises from interfacial C2 breaking together with vHS resonance

**Claim (verbatim).** "A chiral-phonon Raman-tensor model attributes this response to interfacial C2-symmetry breaking together with Raman resonance within the van Hove singularity region." (Abstract)

**Internal evidence.** Two necessary ingredients are argued. (i) C2 breaking: Eq. 3 gives DoCP = 0 when e = 0 (C-01, C-02), and the data show DoCP ≈ 0 in t(2+2)LG but large in every asymmetric stack measured (B-02, Figs. 3d, 4d). This part is a symmetry result confirmed by the data. (ii) Resonance: DoCP requires Im(ce*) ≠ 0. The data show DoCP of the same mode in the same sample changing from ≈0.1 to ≈0.7 to ≈0.4 over 2.18–2.41 eV (Fig. 4d1) and swinging between ≈ −0.9 and ≈ +0.9 over ≈1.95–2.81 eV (Fig. 5b1), with profiles that move with twist angle (D-07). The tight-binding calculation reproduces the main maximum and minimum of the DoCP–Eex profile at 13.2° (Fig. 5b2; D-08). That is a calculation that could have disagreed (P-35), and agrees in the main features, though not at the edges of the range. The band structure and joint density of states used (Fig. 4b) are at 13.2°, while Figs. 2–4 are at 12.5°; this is a modest mismatch for an illustrative figure.

**Literature.** Symmetry [C-005]; complex tensors under resonance [C-010, C-011]; C-mode resonance in t(m+n)LG [C-001]. [43] supports resonance only by analogy (C-03).

**Alternatives.** (1) Instrumental helicity asymmetry: excluded by the t(2+2)LG null and the sign reversals (B-02, B-04). (2) Strain or uniaxial anisotropy (breaking C3): would allow co-circular signal and would not produce the twist-sense-locked sign; co-circular spectra are not shown (B-01), but this alternative cannot account for the sign pattern. (3) Magneto-optical or time-reversal-breaking effects: none expected without field or magnetism; the CW/CCW reversal is the signature of a structural, not a magnetic, origin. (4) An "off-resonance" complex phase from graphene's continuous absorption: not excluded as a contributor, but the strong energy dependence of the DoCP near the vHS window shows that the vHS region dominates the phase. The role of resonance is thus established as an energy dependence of the DoCP that is consistent with the model; the microscopic tensor elements themselves are not extracted (Supplementary Note 4 missing).

**Standard practice.** P-9: the main ordinary alternatives are addressed by measurement (null stack, mirror samples, energy dependence). P-11: symmetry, energy dependence, twist-angle dependence and calculation give several independent lines. P-35: calculations are at 13.2° and their parameters are not available (Methods missing).

**Strongest reading.** C2 breaking is a necessary condition, shown by symmetry and by the t(2+2)LG null. Resonance-induced relative phases are the mechanism that sets the size and sign of the DoCP, consistent with the energy and angle dependence and with a calculation that reproduces the main features. This is the claim as written, which says the model "attributes" the response.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2–3; Fig. 2c,d; Fig. 4c,d; Fig. 5b; C-005; C-001

### C-05: first-principles G modes keep the intralayer pattern

**Claim (verbatim).** "The comparison results reveal that breaking the C2 symmetry fundamentally redistributes the phonon amplitude between layers but nearly preserves the intralayer motion pattern." (p. 5)

**Internal evidence.** Fig. 2e3/e4 shows layer-resolved circular-motion maps at 13.2° for one G mode per stack (1583.25 and 1586.21 cm⁻¹). In t(2+1)LG the amplitude sits mainly in layers 1–2 (the 2LG) and is near zero in layer 3, which does show redistribution between layers. The in-plane pattern comparison is in Figs. S3, S4 and the method in Section I.3, none supplied. In e4, layer 1 contains regions of both handedness (point A +0.90, point C −0.70); how this maps onto a net PAM for the mode is not explained in the main text.

**Alternatives.** Not applicable until the comparison is visible.

**Standard practice.** P-35: functional, cell, and how the chosen G mode was selected among the many G-derived modes of a moiré cell are not given.

**Strongest reading.** Layer redistribution of G-mode amplitude in t(2+1)LG is shown; the "nearly preserves the intralayer motion pattern" part rests on supplementary figures.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; Supplementary Figs. S3, S4 not supplied
- **Would settle it:** Figs. S3, S4 with a quantitative in-plane comparison measure.

### C-06: |e| ≪ |c| explains the smaller DoCP of the G mode

**Claim (verbatim).** "the C2 symmetry breaking introduces only very small changes to the Raman tensors of G phonons in t(2+1)LG, and thus |e| ≪ |c|. This accounts for the much smaller DoCP observed for the G phonons than for the C2,1 phonons in t(2+1)LG according to Eq. 3." (p. 5)

**Internal evidence.** The step from "G motion is mostly intralayer" to "|e| ≪ |c|" is argued, not calculated: no Raman tensor for G is computed. By Eq. 3, DoCP ≈ 2(|e|/|c|) sin φ when |e| ≪ |c|, so a small DoCP can come equally from small |e|/|c| or from a small relative phase φ. The G phonon (≈0.2 eV) separates incoming and outgoing resonances much more than the ≈4 meV C phonon ([24] notes that for the small-energy C phonon incoming and outgoing resonances can be met almost simultaneously, C-001); a smaller net relative phase for G is therefore an equally ordinary explanation, not addressed.

**Alternatives.** Small relative phase (above); band-averaging over 1LG- and 2LG-derived G components with partly cancelling contributions.

**Strongest reading.** The small G DoCP is consistent with a small C2-breaking tensor element, but the paper does not separate this from a small relative phase.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Eq. 3, Fig. 2e
- **Would settle it:** Computed resonant Raman tensors (c, e and their phase) for the G mode, as done for the C mode in Fig. 5b2.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-05), C-04 (F-01)
- Registry changes made in this phase: none
