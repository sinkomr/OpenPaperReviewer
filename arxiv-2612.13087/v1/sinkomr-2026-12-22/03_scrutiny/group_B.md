# Scrutiny, group B: Emission and mechanism

### B-01

**Claim (verbatim).** "we demonstrate terahertz (THz) emission from single-layer epitaxial Mn3Ga thin films with out-of-plane kagome planes" (abstract)

**Checks.** A pulse well above the MgO reference appears, reverses with field and tracks the sample azimuth (Figs. 1c, 1f, 3). Epitaxy is not shown by θ-2θ alone, but the two-fold anisotropy in Figs. 2 and 3 shows a preferred in-plane c axis. The W cap is separated from Mn3Ga by MgO. Data are from one film (P-8).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 1f, 3
- **Summary:** Emission is clearly seen from the film and not from the substrate.

### B-02

**Claim (verbatim).** "This polarization insensitivity rules out optical rectification, the photogalvanic effect [33], and the helicity-dependent photon-drag currents reported in Mn3Sn [24]." (p. 2, Fig. 1e)

**Checks.** Main pulses for LP, LCP and RCP coincide, and the linear-angle scan over 0–90° varies by about 6%, so polarization-dependent currents are at most a small part of the signal. The LP trace differs from the circular ones near −1 ps and 3 ps, where the window background is. D019 is centrosymmetric, which also disfavours these effects.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** The main pulse does not depend on pump polarization.

### B-03

**Check.** Fig. 1f shows both. The 2.4 ps shift of the substrate-side pulse matches the group-index difference of 0.5 mm MgO between 800 nm and THz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f
- **Summary:** Both symmetries are visible in the traces.

### B-04

**Check.** Flipping reverses an interface spin current; Feng et al. confirm the sign change for Fe/Pt [C-001]. A 2 nm MgO spacer under the W also blocks spin injection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; C-001
- **Summary:** Polarity kept on flipping excludes a cap-layer spin Hall source.

### B-05

**Claim (verbatim).** "Since the 30-nm thickness of Mn3Ga exceeds the typical optical penetration depth of hexagonal Mn3X metals at 800 nm [37], laser absorption produces a bulk longitudinal temperature gradient ∂z T (t) ẑ fixed by the pump propagation direction regardless of sample orientation [35]." (p. 2)

**Checks.** Matsuda et al. give 22 nm at 1.55 eV for Mn3Sn [C-009]. 30 nm is 1.4 penetration depths: the intensity at the back face is exp(−30/22) = 0.26 of the front, neglecting reflections. Feng et al. state that the direction of the gradient depends on penetration depth and thermal properties, including heat flow into MgO [C-001]. A pump-direction gradient is plausible but no value for Mn3Ga and no thermal model are given (P-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-001
- **Would settle it:** Optical constants of the film and a two-temperature model, or pump-direction reversal without moving the sample.
- **Summary:** Thickness only modestly exceeds a depth quoted for a different compound.

### B-06

**Check.** At φ = 0 the 0 T signal of Ey is field-odd and hysteretic (Fig. 2c) with a small even part, as a remanent order gives. This does not cover every polarization and angle (see D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** The hysteretic remanent Ey signal is magnetic.

### B-07

**Claim (verbatim).** "In Mn3Ga, because the nearly compensated 120◦ spin texture carries only a tiny net magnetization [27, 28], magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]." (p. 2)

**Checks.** No moment for this film, no estimate and no measurement separate it (P-12). Ref. [28] gives about 0.05 μB per formula unit for Mn2.4Ga crystals [C-006]; Raju et al. up to 0.042 μB/Mn for ab-axis films [C-007]; ref. [43] reports ferromagnetic-like behaviour in Mn-rich samples at low temperature [C-011]; Zhou et al. assign part of single-layer Mn3Sn emission to magnetic-dipole radiation [C-002]. Estimate (assumptions, not data): 0.042 μB/Mn is M ≈ 21 kA/m; a sheet 30 nm thick losing 10–100% of it in 0.2–1 ps radiates of order μ0 d ΔM/(2Δt) ≈ 40–2000 V/m. A Nernst current j = α_xy ΔT/L with α_xy = 0.1–1 A/(m K) (recalled, unverified), ΔT = 100–1000 K over L = 22 nm, radiating as E ≈ Z0 j L/(1 + n + Z0σd) with n ≈ 3.1, d = 30 nm and σ = 0.3–1 MS/m, gives about 0.3–70 kV/m. Demagnetization is probably the smaller term, but the ranges overlap and the inputs are unmeasured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-011; C-002
- **Would settle it:** Pump-direction reversal with the sample fixed, plus M(B) of the film at 10 K.
- **Summary:** Smallness is asserted; neither the moment nor a separating test is given.

### B-08

**Claim (verbatim).** "Pump-polarization, field-reversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (abstract)

**Checks.** The three tests show a signal that is odd in field, independent of pump polarization and unchanged on flipping the sample. That excludes polarization-driven photocurrents and interface spin conversion. It does not separate a bulk Nernst current from magnetic-dipole radiation by demagnetization: Feng et al., the paper's ref. [35], state that the demagnetization signal also keeps its sign on flipping and is independent of pump direction, and they separate the two by reversing the pump direction [C-001]. In this paper film-side and substrate-side excitation is the flip. The dipole geometry E ∝ n × M is also the same when M is parallel to K. The paper's separate dismissal of demagnetization rests on magnitude (p. 2, B-07), not on these symmetries, and is not quantified. No fluence dependence or thermal model tests the thermal drive (P-4).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 1f; C-001
- **Would settle it:** Reverse the pump direction with the sample held fixed.
- **Summary:** A bulk, field-odd current is plausible, but the tests do not exclude demagnetization radiation.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-08
- Registry changes made in this phase: none
