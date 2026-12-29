# Phase 3: Group C, Cavity quality factors

### C-01: Q0 of 1.4e7 at 8 T

**Claim (verbatim).** "achieving an unloaded quality factor Q0 of 1.4 × 107 in an 8 T magnetic field" (Abstract; Table 2; Fig. 2)

**Internal evidence.** 5.404711 GHz / 379.46 Hz = 1.424 × 10^7. QL = 1.35 × 10^7 and β1 + β2 = 0.058 give the same. The reflection dips (about 0.29 and 0.76 dB) match the stated couplings. Fig. 2a gives (1.20 ± 0.03) × 10^7 on arrival at 8 T, rising to about 1.37 × 10^7 at the hold; the quoted value is the static-field one. The paper bounds systematics at about 5%. One device.

**Literature.** The same group's later preprint quotes fixed-frequency values of order 10^7 from this work, which is not independent support [C-004].

**Alternatives.** Fit artefacts are limited by the weak coupling and the small residuals. Time-domain ring-down, an independent check, is not reported.

**Standard practice.** The text should say that the value is reached with the field held and is about 15% lower during the ramp (P-13).

**Strongest reading.** Q0 = (1.4 ± 0.1) × 10^7 in cavity No. 4 with the field held at 8 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Methods p. 16; Supplementary Note
- **Summary:** A three-channel resonance fit at 8 T gives 1.42e7, and the field sweep agrees once the ramp is paused.

### C-02: two orders over copper

**Claim (verbatim).** "exceeding conventional copper baselines by two orders of magnitude" (Abstract)

**Internal evidence.** With Rs about 6 mΩ at 5.4 GHz (the copper fit of Fig. 2b) and G = 446.7 Ω, copper Q0 is about 7 × 10^4, a ratio near 190.

**Literature.** A copper cavity of similar polygon design at 6.93 GHz measured 55,500 [C-002].

**Alternatives.** A better copper surface would reduce the ratio, but not below about 100 on these numbers.

**Standard practice.** No copper twin of No. 4 was measured; this is optional for a two-orders statement.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-002
- **Summary:** Cryogenic copper gives of order 1e5 or less, about two hundred times lower.

### C-03: 2.27 GHz cavity value

**Check.** Read value about 3.5 × 10^6 at 8 T, matching Table 2. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Table 2
- **Summary:** Fig. 2a shows about 3.5e6 from 0.1 to 8 T.

### C-04: GdBCO cavity value

**Check.** Read value about 5.1 × 10^5 near 6 to 8 T, consistent with ≈ 5 × 10^5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Table 2
- **Summary:** Fig. 2a shows about 5.1e5 at high field.

### C-05: wedge rigidity governs seam leakage

**Claim (verbatim).** "our iterative cavity design revealed that the rigidity of the mechanical wedge governs the ultimate limit of seam leakage" (Results, p. 6)

**Internal evidence.** The evidence is that No. 4 (shorter wedges, plus clamps) has higher Q0 than No. 3. Estimate: No. 3 has Rs,eff = 359/3.5e6 = 103 µΩ; No. 4's 31 µΩ scaled by ν² to 2.27 GHz is 5.5 µΩ, so No. 3 does carry an extra loss. But with A-07's slot-face estimate (N = 34, R = 50 mm, Rs,wall 4.5 mΩ, w = 20 µm) seams add about 3 µΩ; 100 µΩ would need gaps near 0.6 mm.

**Alternatives.** Film or tape damage on long wedges, end surfaces, temperature, surface dielectric or other field-independent loss. Frequency, size, clamps and tape lot change together.

**Standard practice.** Measure the gap warm and cold, or add clamps to No. 3 and remeasure (P-4, P-5).

**Strongest reading.** No. 3 has loss beyond what frequency scaling of No. 4 predicts (at least 70 µΩ even without ν² scaling); its origin is not identified. The seam estimate is rough (see A-08), so the verdict rests on the missing gap measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 6; Table 2
- **Would settle it:** Cavity No. 3 remeasured with clamps, and measured cold gap widths or a gap-sensitive diagnostic.
- **Summary:** No gap, distortion or stiffness measurement is reported, and the two cavities differ in frequency and size.

### C-06: performance governed by nanorod pinning

**Claim (verbatim).** "allows the cavity performance to be governed predominantly by the flux-pinning capability of c-axis BaHfO3 nanorods in EuBCO." (Results, p. 7)

**Internal evidence.** Rs,eff(8 T) = 31.36 µΩ and Rs,eff(0 T) = 22.30 µΩ, so the field-induced vortex part, the only part flux pinning controls, is 9.06 µΩ, or 29%. With the ramping value at 8 T (B-04) it would be about 40%, still a minority. The paper itself calls the subtracted part 'field-independent seam and test-cell losses' (p. 16), which are not pinning.

**Alternatives.** A reading in which pinning governs only the field dependence is true but narrower than 'the cavity performance'. The zero-field 22.3 µΩ could be film residual resistance, but that is not flux pinning, and it is not separated from seams or fixtures.

**Standard practice.** A loss budget by surface and mechanism (P-5, P-14).

**Strongest reading.** Pinning limits the field-induced part of the loss, which is small: Q0 falls by less than half from 0 to 8 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p. 16, Eqs. (11)–(12)
- **Would settle it:** A temperature and frequency dependence, or a sample-swap budget, that divides the 22.3 µΩ among film, seams and fixtures.
- **Summary:** By the paper's own numbers 71% of the 8 T loss is already present at zero field, so vortex pinning does not predominantly set the Q.

### C-07: GdBCO Q limited by normal metal

**Claim (verbatim).** "the operational Q0 of this pathfinder cavity is limited to ≃ 5 × 105 at 8 T by localized normal-metal dissipation rather than intrinsic seam leakage" (Results, p. 8)

**Internal evidence.** G for 100 × 190 mm is about 359 Ω, so Q0 = 5.1 × 10^5 means Rs,eff = 0.70 mΩ. Five percent of the area at copper's 4.5 mΩ (Fig. 2b) gives at most 0.23 mΩ, and less near the pole convergences, where the TM010 magnetic field is weak. Reaching 0.70 mΩ needs Rs above about 14 mΩ there. If the sweep was taken below 3.4 K (its temperature is not stated), indium (textbook Tc 3.4 K, recalled) superconducts at 0 T, yet Q0 at 0 T is only about 15% above its 8 T value.

**Literature.** The group's earlier preprint warns that Gd-based REBCO can have zero-field surface resistance near 1 mΩ, against 0.1 mΩ for YBCO, because Gd is paramagnetic [C-011]. That would make the film itself a candidate.

**Alternatives.** GdBCO film loss (not measured by the rutile method here), cut edges, brass parts seen through openings, damage from forming on the mould.

**Standard practice.** Measure the GdBCO film in the rutile fixture, or vary the exposed area (P-5).

**Strongest reading.** The GdBCO cavity has Q0 about 5 × 10^5; its limiting loss is not identified. Seams alone are unlikely to be it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 8; Fig. 2a–b; C-011
- **Would settle it:** Rs of the GdBCO tape from the rutile resonator at 0 and 8 T.
- **Summary:** The stated 5% normal-metal area accounts for about a third of the loss at most on copper-like values, and no test separates the channels.

### C-08: resilience in high field

**Check.** Fig. 2a shows 5 × 10^5 to 1.2 × 10^7 across the sweep, against copper values below 10^5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** All three traces stay far above copper values to 8 T.

### C-09: 2.27 GHz cavity used for AQN search

**Check.** The abstract [C-008] confirms the search and an HTS cavity with Q above 10^6; the frequency and tape are not stated there, and the full text was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** The cited paper's abstract reports an axion-quark-nugget search with an HTS cavity of Q above one million.

### C-10: 5.40 GHz cavity used for a search

**Check.** No data are given. The linewidth arithmetic holds (5.4047 GHz/1.35 × 10^7 = 0.40 kHz against about 5.4 kHz for Qa = 10^6). The manuscript or its data would settle it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 9
- **Would settle it:** The manuscript or its data.
- **Summary:** The search is cited only as a manuscript in preparation.

## Group C summary

- Verdicts: 6 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
