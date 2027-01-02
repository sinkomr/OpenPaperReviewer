# Phase 3: Group C, Monoclinic structure and magnetic order

### C-01: Monoclinic transition

**Claim (verbatim).** "followed by a magnetostructural transition to a monoclinic structure with highly canted antiferromagnetic order near room temperature." (Abstract)

**Check.** This block judges the monoclinic transition near room temperature; the magnetic order is C-04. Suppl. Fig. 3 gives Rw 0.0716 (P2₁/m) against 0.0915 (Cmcm) at high Q, Fig. 3c,d show a ≠ c and β ≠ 120°, and ref. [23] independently reports a monoclinic cell [C-009].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three distinct lattice parameters and angle, and a much better monoclinic than orthorhombic Rietveld fit, support a monoclinic cell below about 295 K.

### C-02: Three-peak argument

**Claim (verbatim).** "As shown in Fig. 3b, the observed peak splitting to three peaks at 260 K confirms the formation of a monoclinic unit cell below TN2 ." (Sec. 2.2, p. 6)

**Internal evidence.** Heights read from Fig. 3b: about 42, 57, 82 counts at Q = 4.008, 4.032, 4.045 Å⁻¹ with equal fixed widths. Estimate by this review, using Table 2 coordinates and moments (30 K) for 300, 30-3, 003: intensities about 502 : 485 : 584 (nuclear plus magnetic, arbitrary units). The middle component sits at the 300 K hexagonal position.

**Literature.** Not needed.

**Alternatives.** Residual hexagonal phase at a hysteretic transition, preferred orientation, or anisotropic broadening. Only two visible maxima and a shoulder.

**Standard practice.** Report fitted areas and test a two-phase fit (P-4).

**Strongest reading.** The 260 K profile is compatible with a monoclinic cell; the case for monoclinic rests on the full refinements (C-01), not on this peak alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Table 2
- **Would settle it:** Fitted areas at several temperatures and a hexagonal-plus-monoclinic refinement.
- **Summary:** The three-component fit has areas near 1:1.4:2, whereas a single monoclinic phase predicts near equality; hexagonal coexistence is not excluded at 260 K.

### C-03: Distortion modes

**Check.** Standard group-subgroup analysis; Fig. 3e shows the patterns. Amplitudes are not listed, so it was not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard mode decomposition of the refined structure; mode amplitudes are not given.

### C-04: Canted structure and its net moment

**Claim (verbatim).** "As shown in the inset of Fig. 4c and Fig. 1c, it is a canted AFM structure with substantial net moment (≈ 0.71 µB per Mn)." (Sec. 2.2, p. 7)

**Internal evidence.** Table 2 vectors give |M| = 2.56 µB per Mn and a triad sum of 2.14 µB (0.71 per Mn): arithmetic agrees. The paper states powder data alone cannot decide between models A and H; DFT picks A. Measured M at 50 kOe: 0.25 µB/Mn (Fig. 7b, text) and about 0.33 µB/Mn from the 23.5 emu/g of Fig. 4b (powder, 5 K).

**Literature.** Ref. [23] reports a monoclinic distortion with in-plane moment rotation (abstract) [C-009].

**Alternatives.** For a random powder, saturation magnetisation would be about 0.56 µB/Mn if moments rotate freely in the kagome plane and about 0.36 µB/Mn if each crystallite is locked to one axis (estimates by this review: π/4 and 1/2 of 0.71). The second is close to Fig. 4b, so magnetometry does not refute the model, but the paper does not make this argument and Fig. 7b is lower still. A smaller canting would also fit the magnetisation.

**Standard practice.** Compare the refined moment with magnetisation on the same powder, with the powder average stated; give magnetic R factors and the uncertainty of the net moment (P-9, P-2).

**Strongest reading.** A monoclinic-phase k = 0 order with a ferromagnetic component, of which model A is the DFT-preferred representative.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2, Figs. 4b, 7b
- **Would settle it:** High-field (above 10 T) magnetisation of the neutron powder, or polarised neutrons to fix the net moment.
- **Summary:** The model is one of two comparable powder fits, chosen by DFT; its 0.71 µB/Mn net moment exceeds the measured 0.25–0.33 µB/Mn at 50 kOe, and this is not resolved.

### C-05: Which sublattice carries the net moment

**Claim (verbatim).** "The moments of Mn(1) and Mn(2) nearly cancel each other, and the net moment arises primarily from Mn(3), oriented nearly perpendicular to aM in the monoclinic aM cM plane" (Sec. 2.2, pp. 7–8)

**Internal evidence.** Vector sums with β = 119.45° (calculation by this review): |Mn1+Mn2| = 3.70, |Mn1+Mn3| = 3.23, |Mn2+Mn3| = 0.41 µB. Angles to a_M: Mn1 87°, Mn2 about 0°, Mn3 about 173°. The net vector (2.14 µB) is at 85° to a_M.

**Literature.** Not needed.

**Alternatives.** A relabelling of sites between text and Table 2 explains it; Fig. 1c draws the net arrow along the Mn(1) moment.

**Standard practice.** Text matches table (P-6).

**Strongest reading.** Mn(2) and Mn(3) nearly cancel and the net moment comes mainly from Mn(1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 1c
- **Would settle it:** Correct the site labels.
- **Summary:** From Table 2, Mn(2) and Mn(3) nearly cancel (sum 0.41 µB) and Mn(1) is the one perpendicular to a_M; Mn(1)+Mn(2) is 3.70 µB.

### C-06: Magnetisation shortfall

**Claim (verbatim).** "This discrepancy indicates that the applied field of 50 kOe is insufficient to fully polarize the distorted AFM order into a collinear ferromagnetic state." (Sec. 2.4, p. 10)

**Internal evidence.** The text compares M(50 kOe) = 0.25 µB/Mn with the 2.56 µB ordered moment. The refined zero-field structure already carries 0.71 µB/Mn.

**Literature.** Not needed.

**Alternatives.** Powder averaging, pinned domains, or an overestimated canting.

**Standard practice.** Compare like with like (P-9).

**Strongest reading.** 50 kOe does not collinearise the moments.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Table 2
- **Would settle it:** See C-04.
- **Summary:** True that 50 kOe does not make the moments collinear, but the relevant benchmark is the 0.71 µB/Mn spontaneous moment of the refined canted state, not 2.56 µB.

### C-07: MnO kink

**Check.** Suppl. Fig. 4 shows the MnO (½½½) peak onset near 110 K, matching Fig. 4a. Whether 5.5 wt% MnO accounts for the size of the drop was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The MnO magnetic Bragg peak appears at the same temperature.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
