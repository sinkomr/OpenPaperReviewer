# Phase 3: Group C: Wannier analysis

### C-01: Gap narrows at the selected point

**Claim (verbatim).** "the corresponding hotspot shifts to k0 = (0.333, 0.000, 0.375), accompanied by a gap reduction to 0.027 eV" (Sec. II.B, p. 10)

**Internal evidence.** The gaps read from Fig. 3 agree with 0.067 and 0.027 eV. The points differ (kz = 0.250 and 0.375), and neither equals the planes of Figs. 1–2 (0.27, 0.344, 0.355).

**Literature.** None needed.

**Alternatives.** Each is the best-scoring point of a screen, so the pair may not be one band feature followed with doping.

**Standard practice.** Track the gap continuously in β at matched k (P-10).

**Strongest reading.** The doped model has a smaller-gap 46/47 point than the one selected for the pristine compound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); p. 10
- **Would settle it:** Gap against β along the same k path.
- **Summary:** The two gaps are at different k points and are not shown to be the same feature.

### C-02: Velocity proxy rises 22-fold

**Claim (verbatim).** "a strong increase of vproxy to 1012.5, nearly 22 times the pristine value" (Sec. II.B, p. 10)

**Internal evidence.** 1012.5/45.9 = 22.1. Eq. (2) is written with v_x and v_y. By the paper's own symmetry argument (A-06) σxy is zero; σyz needs v_y and v_z. A locally large v_x v_y term cancels on integration, so it does not measure the enhancement. η is not stated and no units are given. The gap ratio alone gives (0.067/0.027)² = 6.2, so the rest rests on matrix elements that are not shown.

**Literature.** The Kubo form in Eq. (5) is standard.

**Alternatives.** Eq. (2) may be a typographical generic form with y, z used in the code; the paper does not say so. Even then, values at two hand-picked points do not give the integral.

**Standard practice.** Report Ω_yz itself at matched points, and the integrated contribution of the 46/47 pair (P-10).

**Strongest reading.** A screening number that differs between two selected points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); Sec. II.A; Fig. 3
- **Would settle it:** Recompute with v_y, v_z, state η, and show the k-integrated 46/47 contribution to σyz.
- **Summary:** The proxy as defined screens an Ω_xy-type product, while only σyz is allowed, and its broadening is not given.

### C-03: Dominant orbital channel

**Check.** Fig. 3(d) labels four entries: dx2−y2/dxz 0.082, dx2−y2/dz2 0.075, dyz/dxz 0.064, dyz/dz2 0.059 (band 46 / band 47). The maps are products of orbital weights of two eigenstates, as the caption says, not intersite hopping elements. The weaker statement that the weight pattern changes holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Correct the channel, or show the intersite decomposition meant.
- **Summary:** In Fig. 3(d) the largest entry is dx2−y2 with dxz (0.082), not with dz2 (0.075).

### C-04: Mechanism

**Claim (verbatim).** "Cr substitution amplifies the pre-existing Berry curvature hotspots through coordinated changes in the energy alignment, local interband gap, and Mn-derived orbital weight of the relevant bands" (Abstract)

**Internal evidence.** Fig. 2(c) shows the AHC peak moving toward E_F, and its height falls from about 870 to 720 S/cm: at E_F the gain comes from alignment, not a stronger hot spot. The gap and orbital evidence comes from one point per composition (C-01) and a proxy with the wrong or unstated component (C-02).

**Literature.** Shifting nodes toward E_F by doping is the expected route [C-003].

**Alternatives.** Rigid band filling alone. The paper does not compare the VCA curve with the pristine σyz evaluated at a shifted E_F.

**Standard practice.** That rigid-shift comparison is the decisive control (P-7).

**Strongest reading.** Within VCA, σyz(E_F) rises mainly because the peak moves to E_F with its shape broadly kept.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Fig. 3; Eq. (2)
- **Would settle it:** Overlay VCA σyz(E_F, β) on pristine σyz(E) at the electron count of each β.
- **Summary:** The energy shift is shown; gap and orbital weight are not shown to cause the increase.

### C-05: Local terms are smooth

**Check.** Fig. S11 was not obtained.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** Fig. S11.
- **Summary:** The evidence is only in Fig. S11.

### C-06: Fig. 3 panel assignment

**Check.** Panel labels in the image: (a) Mn3Sn bands, (b) doped bands, (c) pristine weights, (d) doped weights. The caption's later sentences use (a, c) and (b, d) inconsistently with its second sentence.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Fix the caption.
- **Summary:** The figure has pristine in (a, c) and doped in (b, d).

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
