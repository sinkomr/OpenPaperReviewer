# Group D: Angle dependence and spin texture

### D-01: Sine fit with −19° shift

**Claim (verbatim).** "Data in Fig. 3b can be fitted with a sine dependence with no vertical offset and with a horizontal shift of −19◦ ± 3◦" (p. 3-4)

**Internal evidence.** Refit of the 13 points taken from the PDF's vector graphics: maximum at γ = 71.1° ± 1.2° (statistical), amplitude 0.158 mT⁻¹, rms 0.008 mT⁻¹; with a free offset, 70.7° and offset 0.003 ± 0.005. The paper's values reproduce. The ±3° is only the field-angle calibration (S VII). It omits the fit scatter (1.2°) and the field-dependent compensation error: a residual linear in B_ip is itself sinusoidal in γ, and 0.25-0.37 µT/mT (C-01, C-02), i.e. 0.009-0.013 mT⁻¹, can move the phase by up to 3-5°. The points at γ = 0° (0.038) and 180° (−0.055), the same field line, differ in magnitude by 0.017 mT⁻¹.

**Literature.** Not needed.

**Alternatives.** Any field-linear vector contribution, spin-related or orbital, gives a sine with some phase, so the good fit does not identify the mechanism.

**Standard practice.** P-2, P-3.

**Strongest reading.** In sample A, one angle sweep, the slope peaks 19° from the transverse direction, with an uncertainty of perhaps ±5° rather than ±3°. The offset stays well away from zero. The rating is Major because the rubric gives that to a headline claim that stands only in a narrower form; the practical effect is a wider error bar.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, S VII, Fig. S10
- **Would settle it:** a full uncertainty budget and a repeated angle sweep in another cool-down and device.
- **Summary:** The fit reproduces, but ±3° covers only angle calibration, not fit scatter or compensation error.

### D-02: Spin is 19° from perpendicular

**Claim (verbatim).** "we found that the spin is not exactly perpendicular to the momentum, but shows a significant deviation of 19 degrees." (Abstract)

**Internal evidence.** The only evidence is the phase of the Fig. 3b sine, from one device and one sweep. The reading needs: (i) φ0 purely Zeeman and spin-orbit; (ii) one surface, or surfaces with the same texture sign, dominating; (iii) one θ for all momenta and faces. None is shown. (i) fails to be excluded (C-03). (ii) conflicts with the closed wire surface (E-01). (iii) is not expected for C1 symmetry: with six coefficients (Eq. 5) the spin direction and dispersion depend on the momentum direction and differ between faces; the isotropic Weyl-plus-Rashba case is one special choice. S II chooses x ∥ [100] for the Hamiltonian but does not say that either wire runs along it. Sample B, the only other device, does not help: at the same field orientation its slope (0.105) differs from sample A's by a factor of 2 to 3 if the field was along x (inset, text), or by 0.7 if along y (caption).

**Literature.** C-011 (the paper's [44]) shows, for a graphene model, that the field angle giving symmetry tracks the Rashba angle. It does not cover orbital flux or a wire with several faces.

**Alternatives.** An orbital phase from flux through the junction cross-section (maximal for transverse field) added to one from lead or loop geometry (other axis) gives a sine with an arbitrary offset, 19° included. S I says orbital terms play no role for a field along y, but that holds in the unfolded plane; on the real wire a transverse field pierces the side cross-section. Nothing in the paper excludes the orbital route.

**Standard practice.** P-5, P-7, P-12, P-13: gate, wire-direction, lead-size and second-device controls.

**Strongest reading.** The field direction of maximum phase response in sample A is 71° from the current. The spin-momentum angle is not measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 3b,c, Eq. 5; C-001; C-011
- **Would settle it:** angle sweeps on wires along different crystal axes and with different lead geometry, showing the offset follows the crystal and not the device.
- **Summary:** A single sine phase cannot be assigned to spin texture with orbital terms, multiple faces and anisotropy not excluded.

### D-03: Low symmetry causes the deviation

**Check.** C1 symmetry permits θ ≠ 90°. No value is computed: no coefficients v_νi are estimated, and "computed deviation" refers to no calculation in the paper. The simulation assumes θ = 90°.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 5, S II
- **Would settle it:** a k·p or ab initio estimate of the coefficients for the (013) interfaces and side faces.
- **Summary:** Symmetry allows the deviation; nothing shows it causes the measured angle, and none is computed.

### D-04: Weyl term rotates the spin

**Check.** Expanding V(σ1 ky − σ2 kx) with tan ψ = ṽ/vR gives back Eq. S.13; for k along x the spin field is (ṽ, −vR), at 90° − ψ to k in magnitude. The dispersion is V|k|.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra checks.

### D-05: Other θ by rotating the field

**Check.** For a single surface with H = V(σ1 ky − σ2 kx) a global spin rotation maps the problem onto the θ = 90° one with the field rotated. C-011 shows the analogous relation for radial Rashba coupling. It does not extend to the general anisotropic Eq. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S II; C-011
- **Summary:** Holds for one isotropic surface by spin rotation.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
