# Group C: Square TES, current distribution

Re-read for this group: p2–3; Figs. 2e–l, S5, S7, S9, S11. Sources: C-003, C-005, C-007.

### C-01: Flux and |j| decrease with bias, consistent with ITES

**Check.** The |j| colour-scale maxima in Figs. 2i–l (about 240, 80, 60, 50 A/m) fall in roughly the same proportion as ITES read from Fig. 1b (about 1.1, 0.40, 0.28, 0.22 mA): ratios 1 : 0.33 : 0.25 : 0.21 against 1 : 0.36 : 0.25 : 0.20. In the superconducting Mo leads the current density should scale with ITES, and it does. (Colour-scale maxima are a coarse proxy.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Current enters and exits at the upper and lower right lead contacts

**Check.** The arrows in Figs. 2i–l and the jx, jy maps in Fig. S7 show current in the Mo leads entering the TES at the upper-right contact and leaving at the lower-right. The absolute direction depends on the sign convention of the flux, which is not stated, but the claim is about where the current enters and leaves, and that is clear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: At 0 %Rn most current follows the right edge

**Check.** Raw DC flux (Fig. 2e) already shows a strong gradient along the right edge between the contacts, and |j| (Figs. 2i, S7x) peaks there at ∼240 A/m, with a weaker path across the bilayer. The feature is visible before reconstruction, so it is not a regularization artifact (A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Self-screening explains the edge concentration; London model reproduces it qualitatively

**Claim (verbatim).** See registry. (p2–3; S7)

**Internal evidence.** Fig. S11 solves the 2D London equation for a fully superconducting square with the actual lead geometry for Λ = 1, 10, 25, 1000. Small Λ pushes current to a narrow strip along the right edge and also a weaker strip along the left edge. Large Λ spreads it. The caption says the measured map "looks to be similar to the case of Λ ∼ 10". The comparison is by eye: no units for Λ (Q-11), no relation to the bilayer's expected Pearl length, no quantitative comparison. The paper says the modelling "is intended to be qualitative" and notes the 2D approximation may fail for this thickness.

**Literature.** Edge concentration of transport current in thin superconducting strips by self-screening is textbook London physics (ref. 31, not opened). C-003 had argued that self-fields matter in TES current flow, from transition-width data.

**Alternatives.** The leads both attach on the right, so even an ohmic sheet concentrates current near the right edge. Fig. S11's Λ = 1000 case, close to ohmic, also shows its strongest current there, and the normal-state map at 211.9 mK (Fig. S9e) is also strongest on the right. What separates screening from geometry is how sharp the edge current is at 0 %Rn (Fig. 2i) compared with the normal state (Fig. S9e). The data do show that sharpening. The predicted left-edge strip for small Λ is "not explicitly observed", consistent with an intermediate Λ.

**Standard practice.** For a qualitative claim, a model at several Λ plus the normal-state comparison is adequate. A quantitative fit (Λ with units, compared with an independent estimate) would be optional here.

**Strongest reading.** The current near the contact-side edge at 0 %Rn is more concentrated than in the normal state, as screening predicts, and a 2D London model with intermediate Λ reproduces the pattern qualitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2i, S9e, S11

### C-05: Current spreads and becomes more uniform with %Rn

**Check.** Figs. 2j–l and S7 show current increasingly crossing the bilayer interior and spreading along the upper and lower lead regions as %Rn rises, with the right-edge concentration weakening. The trend is visible in the raw DC flux (Figs. 2f–h).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Additional (AC) current follows the hourglass regions, even at 13 %Rn

**Claim (verbatim).** See registry. (p3)

**Internal evidence.** At 5 and 13 %Rn the AC current maps (Figs. S5f, S5g) peak in lobes at the top and bottom centre of the device, adjacent to the leads, where the DR shows the hourglass lobes (Figs. 2b, 2c). The AC flux (Figs. S5b, S5c) shows the same lobes before reconstruction. The paper notes the DC reconstruction is too noisy to show this. At 13 %Rn the AC signal is about ±0.1 mΦ0 with visible noise, and the reconstruction also puts current along the image's top edge outside the device (Fig. S5g), an edge artifact (A-03). The match between AC current lobes and DR lobes is by eye.

**Literature.** C-005 shows the same hourglass DR geometry versus temperature.

**Alternatives.** The AC map is a differential response (∂j/∂Ibias) and, as S4 notes, is sensitive to phase and sign changes. Regions with the largest differential conductance need not be the same as the regions carrying the most DC current, but the claim is about "additional current", which is what is measured.

**Standard practice.** Two independent channels (DR and AC flux) agree qualitatively (P-10). A quantitative overlap measure or repeat scans would be optional.

**Strongest reading.** As written, as a qualitative correlation in two simultaneously acquired channels at 5 and 13 %Rn.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S5b,c,f,g, 2b,c

### C-07: Proximity effects widen the superconducting leads, reducing the normal region even at 45 %Rn

**Claim (verbatim).** See registry. (p3)

**Internal evidence.** DR: bilayer bands next to the upper and lower leads stay strongly diamagnetic at 45 %Rn (Fig. S3d), absent at 211.9 mK where proximity is "suppressed" (Fig. S9a) (B-06). Current: at 45 %Rn |j| is large along these bands (Fig. 2l), so current runs in them before crossing the remaining bilayer. Both channels agree.

**Literature.** C-005 shows enhanced local Tc next to the leads in the same design at zero bias, from the direct proximity effect. C-001 established the longitudinal proximity effect in Mo/Au TESs.

**Alternatives.** Under bias, regions next to the large Mo leads may also be cooler (heat sinking through the leads) or carry lower current density, which would favour superconductivity there independently of proximity. Neither is tested. Proximity is the established explanation and matches the zero-bias data of C-005.

**Standard practice.** Two channels plus a high-temperature reference: adequate for the qualitative claim.

**Strongest reading.** As written; local heating or current-density effects may add to the proximity effect.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S3d, S9a, 2l; C-005

## Group C summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06, C-07
- Registry changes made in this phase: none
