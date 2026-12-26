# Phase 3: Group B: Field, angle and orientation dependence

### B-01: Non-monotonic anisotropic frequency

**Claim (verbatim).** "As the field increases, the resonance frequency exhibits a non-monotonic and strongly anisotropic evolution" (Abstract)

**Internal evidence.** Anisotropy is large: at 0.2 T, −9.7 ‰ against −1.7 ‰ (0°). The perpendicular curve of the 0° device turns back by about 0.8 ‰ of 10.5 ‰ between 0.115 and 0.2 T, well above the point scatter; the 45° device turns back by only about 0.4 ‰ of 11 ‰, which is marginal (its converted data in Fig. 4(b) show no clear turn). The 90° data stop at 0.08 T and show no turn.

**Literature.** No outside source needed.

**Alternatives.** Field-compensation drift could bend a curve at high field; the parallel curve of the same device is smooth.

**Standard practice.** Clear in one of three devices and marginal in a second; the third was not tracked far enough (P-7).

**Strongest reading.** Strong anisotropy in all three devices and a small turn-back that is clear in the 0° device only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,c)
- **Summary:** Both features are visible in the data, though the turn-back is small.

### B-02: Dissipation onset near 50 mT

**Claim (verbatim).** "In all three resonators, a clear change of behavior is observed in the quality factor at |B| ∼ 50 mT, pointing to the opening of an additional dissipation channel." (p.3)

**Internal evidence.** Read from the enlarged panels, Qi begins to fall at about 30–45 mT in all three devices and has dropped by several times at 50 mT. The extra channel also opens for field parallel to the wire.

**Literature.** No outside source needed.

**Alternatives.** Vortex loss: addressed in A-05.

**Standard practice.** An onset criterion would fix the number.

**Strongest reading.** A sharp rise in dissipation starting between about 30 and 50 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,d,f)
- **Would settle it:** Quote the onset field with a stated criterion.
- **Summary:** Onset is lower than the quoted 50 mT.

### B-03: Maximum suppression at 90 and 270 degrees

**Check.** Fig. 2(j) shows minima of ΔD/D centred on 90° and 270° (field perpendicular to the 0° wire) at 50–100 mT; the 25 mT curve has a much weaker modulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 2(j).

### B-04: Extracted angle-dependent stiffness

**Claim (verbatim).** "The extracted relative superfluid stiffness change ∆D/D (red symbols) and internal quality factor (black symbols) as a function of θ are shown in the four panels of Fig. 2(j)." (p.3)

**Internal evidence.** Eq. 3 gives |ΔD/D| = (2/α)|Δf/f| ≥ 2|Δf/f| since α ≤ 1. Fig. 2(a) reads Δf/f = −6.6 ± 0.3 ‰ at 75 mT, perpendicular, so |ΔD/D| ≥ 13 ‰ (about 17 ‰ with α = 0.79). Fig. 2(j) at 75 mT, θ = 90°, reads −10.5 ± 0.5 ‰. At 50 mT the two agree (2.6 ‰ in f, about 6 ‰ in D); at 100 mT they agree only if α is near 0.95. The text does not say that the angle sweep used a different protocol or α.

**Literature.** No outside source needed.

**Alternatives.** A different cooldown, B⊥ compensation during rotation, or a fit of the broad low-Qi resonance could explain it; none is stated.

**Standard practice.** Cross-consistency between field and angle sweeps is expected (P-6).

**Strongest reading.** The angular pattern (minima at 90° and 270°, deepening with field) stands; the absolute values at 75 and 100 mT are not consistent with the field sweeps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3; Fig. 2(a); Fig. 2(j)
- **Would settle it:** Overlay the angle-sweep values at 0° and 90° on the field sweeps and state α and the protocol.
- **Summary:** Values at 75 mT disagree with Fig. 2(a) through Eq. 3.

### B-05: Weak angular dependence at 25 mT

**Claim (verbatim).** "For 25 mT, where BFS are still not formed, ∆D/D and Qi exhibit a weak angular dependence which can be attributed to the impact of spin-orbit in pair breaking (see Supplementary Information)." (p.3)

**Internal evidence.** The SI contains no analysis of spin-orbit pair breaking at 25 mT. SI VII discusses SOC only for the gapless regime, and Fig. S11 is a single fit.

**Literature.** Not checked against outside work.

**Alternatives.** Al orbital anisotropy (Fig. S5 shows a smaller field-current dependence in Al/GaAs), a small residual B⊥, or g anisotropy could contribute.

**Standard practice.** An estimate of the gapped-phase anisotropy from the model would close this.

**Strongest reading.** A weak angular dependence is present at 25 mT.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI VII; Fig. S11
- **Would settle it:** Calculate the model ΔD(θ) at 25 mT and compare with Fig. 2(j).
- **Summary:** The attributed analysis is not in the SI.

### B-06: Little effect of crystal orientation

**Claim (verbatim).** "Overall, there is a little effect of the crystal." (SI V)

**Internal evidence.** Fig. S6(g), field perpendicular to current, at 0.08 T: [110] (90° device) about −0.55 %, [1-10] (0°) about −1.7 %, [100] (45°) about −2.65 %. SI V itself notes these deviations and their order, but calls them small; at the same field the 0°-to-90° field-angle change within the 0° device is about 1.55 points, less than the 2.1 points between the 90° and 45° devices. The same ordering and factors appear in Fig. 2(e) against 2(a) and 2(c) after conversion with α. Differences of three to five times are not small. The Qi curves (S6 b,d,f,h) are more alike.

**Literature.** No outside source needed.

**Alternatives.** The 90° device also differs in frequency (9.7 GHz, hf = 40 µeV against Δ0 = 80 µeV), finger number (lithography mistake, SI II) and zero-field Qi. So the difference may not be crystalline, but no cause is established.

**Standard practice.** Separating orientation from device-to-device variation needs more than one device per angle (P-7).

**Strongest reading.** The sign of the field-current anisotropy is the same in all orientations; its size varies several-fold between devices for reasons not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6(g); Fig. 2(a,c,e); Table S1
- **Would settle it:** Measure several wires per orientation at matched frequency, or rotate the field on identical devices.
- **Summary:** Fig. S6(g) shows a three- to five-fold spread between orientations.

### B-07: Temperature non-monotonicity

**Check.** Fig. S7(a), open blue symbols: fr shift rises from about −4.2 ‰ near 20 mK to about −3.6 ‰ near 400 mK, then falls.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. S7(a).

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
