# Phase 3: Group C, Critical current and depairing

### C-01: The switching current has four maxima per turn and the fourfold

**Claim (verbatim).** "Ic(ϕ) exhibits a dominant fourfold modulation" (Results p. 4, Fig. 2f)

**Internal evidence.** Digitising v1 ED Fig. 7i–l (±2 µA reading), the fourfold amplitude is 45–61 µA and the twofold 35–39 µA at 2–8 K: fourfold is larger, though the twofold part is not small. **Literature.** Not applicable. **Alternatives.** What produces the pattern is C-03. **Standard practice.** Three pulses averaged per point; no uncertainty (P-3).

**Strongest reading.** As written, about the switching current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f; v1 ED Fig. 7i-l
- **Summary:** The switching current has four maxima per turn and the fourfold harmonic exceeds the twofold one.

### C-02: Maxima are at 40–50° and

**Claim (verbatim).** "with maxima near ϕ=45°and minima near ϕ=90°" (Results p. 4)

**Internal evidence.** Fig. 2f and v1 ED Fig. 7i give, at 2 K, about 650 µA at 0°/180° and about 706 µA at 90°/270°. The text names 90° for the minima.

**Literature.** Not applicable. **Alternatives.** Not applicable. **Standard practice.** P-8.

**Strongest reading.** Minima near the lead axes, deepest at 0°/180°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d,f; v1 ED Fig. 7i-l
- **Would settle it:** Correct the text.
- **Summary:** Maxima are at 40–50° and 130°; the deepest minima are at 0° and 180°, with shallower ones at 90° and 270°.

### C-03: Separate limits on the two injection pairs would give much of

**Claim (verbatim).** "establishing a near-C4 depairing boundary on the same device and angular coordinate" (Results p. 4)

**Internal evidence.** Sharp dV/dI peaks show switching. The device feeds Ix = I0 sinϕ and Iy = I0 cosϕ through separate lead pairs (v1 ED Fig. 1).

**First-principles check.** Lead cross-section 10 µm × 10 nm = 1.0×10⁻¹³ m², so 650 µA is 6.5×10⁹ A/m². The disc is 20 µm across, so the combined current there, at most √2 times one component, has a lower density. The highest density is in the leads and where each lead meets the disc (the mouth, where the disc carries one full component over a 10 µm width). The voltage is read on separate diagonal contacts (v1 ED Fig. 1), so a normal region confined to a current lead would not appear in VL; the limit has to act at the mouths, or a hot spot started in a lead has to spread into the disc. In that case switching occurs when I0|cosϕ| = Iy,c or I0|sinϕ| = Ix,c.

**Calculation.** Taking Iy,c = I(0°), Ix,c = I(90°), the curve min(Iy,c/|cosϕ|, Ix,c/|sinϕ|) has four maxima, at arctan(Ix,c/Iy,c) = 47° and its mirrors. For |ϕ − axis| ≤ 30° it matches the digitised 2 K data with rms 17 µA (isotropic value: 45 µA); at 4–8 K rms is 23–28 µA. It overshoots at the corners (about 920 against 820 µA), so it is not a complete model.

**Reply open to the authors.** The dV/dI step to a flat branch is read between voltage contacts, so the measured region does turn normal (C-04); the Ic(T) law is offered as a sign of depairing (C-05); sample 2 is also fourfold (Fig. 2g). The first is also produced by switching at a mouth that spreads; the second cannot be tested on the data shown; a second device of the same geometry would share a geometric pattern. The verdict does not rest on the model alone: no current map, no magnitude comparison and no usable temperature test support the depairing identification.

**Literature.** The depairing density depends on λ and ξ [C-001], so a twofold stiffness should appear in it (C-08) [C-002].

**Alternatives.** Switching limited at the lead mouths (above); a weak link; self-heating. None excluded.

**Standard practice.** P-11 and P-14: no current map, no comparison with the expected depairing magnitude.

**Strongest reading.** The device's switching current, as a function of the two source currents, is mainly fourfold (C-01). That narrower statement says nothing about depairing or pairing, which is what the headline claim adds.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; v1 ED Fig. 1; v1 ED Fig. 7i-l
- **Would settle it:** Inject through the two diagonal contact pairs, or pattern the device rotated by 45° to the crystal axes: a geometric pattern follows the leads, an intrinsic one the crystal. Narrow bridges at 0°, 45°, 90° would also decide it.
- **Summary:** Two separate current limits, one per injection pair, would give much of this fourfold pattern; a depairing origin is not established against that or otherwise.

### C-04: The dV/dI curves show a peak and then a flat

**Check.** Fig. 2b and v1 ED Fig. 7 show peaks followed by plateaus. Fig. S4, which would compare the plateau with RN, is not available. The voltage contacts are separate from the current leads, so some region between them turns normal; switching that starts at a lead mouth and spreads would look the same, so this does not decide C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; v1 ED Fig. 7b,d,f,h
- **Summary:** The dV/dI curves show a peak and then a flat branch; this shows switching, not its cause.

### C-05: Four temperatures up to 8 K cannot test the law, the fitted Tc is not

**Claim (verbatim).** "Ic(T) follows the Ginzburg-Landau (GL) depairing-current scaling, Ic(T)≈Ic,0[1-(T/Tc)2]3/2, for all measured angles" (Results p. 4)

**Internal evidence.** The fits are in Fig. S5, not supplied. v1 gives data at 2, 4, 6 and 8 K with free Tc(ϕ) and amplitude.

**Recomputed.** Digitised Ic(8 K)/Ic(2 K) averages 0.91. The law used gives 0.78 for Tc = 20 K, 0.86 for 25 K and 0.92 for 33 K. The full interpolation [1−t²]^3/2[1+t²]^1/2 [C-001] gives 0.90 for 25 K. So the low-temperature data do not discriminate. Fig. 4d, labelled schematic, plots values of about 720 µA at 4 K and 510 µA at 19 K (ratio 0.71); the full law gives 0.35 (Tc = 25 K) or 0.04 (20 K).

**Literature.** [C-001] gives the used form, with a factor √2, as the limit close to Tc; the paper applies it at T/Tc ≤ 0.4 and calls the intercept the zero-temperature value.

**Alternatives.** Any smooth, weak temperature dependence fits four low-T points.

**Standard practice.** P-14: Ic(T) toward Tc with fixed Tc.

**Strongest reading.** Ic decreases slowly from 2 to 8 K at all angles.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: v1 ED Fig. 7i-l; Fig. 4d; C-001
- **Would settle it:** Publish Ic(T) up to Tc at each angle with Tc fixed independently, and the fitted parameters.
- **Summary:** Four temperatures up to 8 K cannot test the law, the fitted Tc is not given, and the Fig. 4d values to 19 K fall far more slowly than the law.

### C-06: The two observations offered do not separate depairing from lead or

**Claim (verbatim).** "supporting a common depairing-limited, rather than vortex- or heating-limited, origin of the angular critical current" (Results p. 4)

**Internal evidence.** The support is the plateau (C-04) and the temperature law (C-05). Neither excludes switching that starts at a lead mouth or weak link.

**Order of magnitude.** jd = Φ0/(3√3 π μ0 λ² ξ) [C-001]. With ξ = 4 nm assumed and λ from the paper's stiffness: Js = 9 K gives λ ≈ 2.6 µm and jd ≈ 0.4 MA/cm²; Js = 127 K (TAFF) gives λ ≈ 0.70 µm and jd ≈ 5 MA/cm². Measured 0.65 MA/cm². The paper's two stiffness values bracket it too widely to test, and ξ is not measured.

**Alternatives.** As in C-03.

**Standard practice.** P-14.

**Strongest reading.** Switching is abrupt; its mechanism is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Width dependence of Jc on narrow bridges, with λ and ξ measured, compared with jd.
- **Summary:** The two observations offered do not separate depairing from lead-mouth or weak-link switching, and no magnitude comparison is made.

### C-07: Fig

**Check.** Fig. 2g places α and TBKT at η2 > 0.85 and Ic at η4 ≈ 0.7–0.9. My digitised 2 K Ic gives an amplitude share η4 = 0.61, or 0.71 by power; the definition is not stated. Sample 2 data are only in Fig. 2g and the missing Fig. S8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Summary:** Fig. 2g shows the stated separation of harmonic weights; their definition and uncertainties are not given.

### C-08: Depairing current depends on superfluid density over effective mass

**Claim (verbatim).** "the depairing current marks the intrinsic upper current boundary of the superconducting state and is widely regarded as a pairing-amplitude-related measure of superconducting robustness" (Results p. 4)

**Internal evidence.** The paper's formula Jd = 4eħ|Ψ0|²/(3√3 m*ξ) contains |Ψ0|²/m*, which is the stiffness. The formula itself is correct GL.

**Literature.** jd can be used to obtain ρs ≡ 1/λ² [C-001]. For anisotropic mass with a uniform gap, GL gives jc,x/jc,y = (Kxx/Kyy)^1/2, largest along the stiffest axis [C-002].

**Derivation.** Along axis i, jd,i ∝ ρs,i/ξi and ξi ∝ ρs,i^1/2 at fixed condensation energy, so jd,i ∝ ρs,i^1/2. A stiffness ratio 9.1/6.9 = 1.32 (Fig. 4b) implies a jd ratio of 1.15.

**Alternatives.** The observed twofold part of Ic has the opposite sign: lowest at 0°, where the stiffness is highest.

**Standard practice.** P-15 is not met.

**Strongest reading.** Depairing current measures condensate robustness, which combines pairing and stiffness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** State how a C2 stiffness can coexist with a depairing current that lacks the corresponding C2 term.
- **Summary:** Depairing current depends on superfluid density over effective mass as well as on the gap, so it is not independent of an anisotropic phase stiffness.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: C-01 and C-02 split from one sentence
