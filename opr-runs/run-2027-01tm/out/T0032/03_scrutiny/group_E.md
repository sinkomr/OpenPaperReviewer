# Group E

### E-01: Classical geometric, strain-driven origin

**Claim (verbatim).** "We attribute this giant enhancement to a classical geometric nonlinear transport effect, which is driven by complex strain gradients within the bulk material." (Abstract)

**Internal evidence.** No quantitative estimate is given, strain is not varied in a controlled way, there is no unstrained control, and no depth gradient is measured. A second sample "with a different strain state" is reported (p. 9, Supplementary Fig. 14, not available); its differences are put down to both contact geometry and strain, so no dependence on strain is established. Calculation: in the classical curved-path effect the radial field is m v²/(e r) with v = µE1 (Eq. 2 of [C-002]), so E2/E1² = µ² m/(e r). With m = 0.2 m_e and µ = 0.45 m²/Vs (the largest value for the samples in [C-006]; their n ~ 1e19 samples have 0.05 to 0.08): r = 1 µm gives 0.23 µm/V, r = 0.2 mm (the thickness) gives 1.2e-3 µm/V. The claimed 1e4 µm/V would need r below 0.1 nm. Even µ = 2 m²/Vs and r = 1 µm gives only 5 µm/V. Units: (m²/Vs)² (kg/C) / m = m/V.

**Literature.** The same formula describes the curved microstructures of [C-002] and [C-003], with responsivities below 0.1 µm/V in Table I, about five orders below this claim although their curvature radii are far smaller than the millimetre and sub-millimetre scales of this slab. The paper states that its law reduces to this theory at α = -1.

**Strongest reply for the authors.** (1) Current paths in an inhomogeneous conductor can meander and narrow: [C-002] sees signals in straight wires and magnitudes above its simple estimate, and attributes both to this. That excess is about two orders at most on its own numbers, and the shortfall here is more than four orders even for r = 1 µm. (2) The bulk effect may have α ≠ -1. The paper gives no prefactor or mechanism for any other α, and a carrier on a curved path still needs only the radial field m v²/(e r). (3) This slab may be far more mobile than the crystals of [C-006]. With σ = 2.9e5 S/m (Fig. 2g), µ = σ/(ne) reaches 18 m²/Vs only if n is as low as 1e17 cm^-3; even then r = 1 µm gives below 400 µm/V.

**Alternatives.** Thermoelectric voltages (C-07), non-ohmic or asymmetric contacts, and instrument offsets all give I² signals and are not excluded by measurement. Surface BCT is far too small [C-001].

**Standard practice.** Order-of-magnitude estimate, unstrained control, controlled strain, and exclusion of artefacts (P-5, P-6, P-9, P-17).

**Strongest reading.** A large apparent I² response exists on a cleaved slab; its mechanism is not identified.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 5-6, Fig. 4; C-002; C-006
- **Would settle it:** Same slab geometry with and without imposed strain gradient, after frequency and lead-reversal tests; a quantitative model predicting size and sign.
- **Summary:** The classical curved-path term is at least thousands of times too small for any plausible mobility and curvature.

### E-02: Curved neutral plane from lateral strain

**Claim (verbatim).** "Spatial variations in the macrostrain [Fig. 1(i)] imply that the mechanical neutral, i.e., strain-free plane becomes a curved surface [28]." (p. 5)

**Internal evidence.** Fig. 1i is a surface map of one scalar at scattered points. It gives no depth dependence, which is what defines a neutral plane.

**Literature.** Ortix et al. treat a thin film bent with principal curvature κ, where strain varies linearly across the thickness [C-004]. It does not show that arbitrary lateral variation at one surface implies a curved neutral surface or curved current paths.

**Alternatives.** Surface damage or domain rotation gives point-to-point shifts without a neutral plane.

**Standard practice.** Strain on both faces or depth-resolved, and the resulting κ (P-20).

**Strongest reply for the authors.** The 1° spread of lattice orientation (Fig. 1f, A-03) shows that the planes are not flat. The paper derives no radius or neutral surface from it, and its argument on p. 5 rests on the surface strain map.

**Strongest reading.** If the slab were bent, a neutral surface would follow its shape; neither its shape nor κ is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 1i; C-004
- **Would settle it:** Both-face or depth-resolved strain and a measured curvature.
- **Summary:** A surface map cannot fix the neutral plane, and no curvature is given.

### E-03: No dependence on scattering time

**Check.** For a curved path, V2 = m j² w/(n² e³ r) (Eqs. 2-4 of [C-002]): no τ appears.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Matches the cited classical result.

### E-04: α = -1 recovers classical theory

**Check.** α = -1 gives R ∝ m κ/(n² V e³), matching the n^-2 and m/e³ dependence of Eq. 4 of [C-002], with κ an inverse length (the text calls it a "length scale").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Dimensions and density dependence agree; κ must be an inverse length.

### E-05: Signs of β and α

**Claim (verbatim).** "The fact that both the carrier density [see Supplementary Fig. 9] and the gNLTE responsitivity [see Fig. 2] decrease with temperature implies that β < 0, while α > 1." (p. 6)

**Internal evidence.** β < 0 follows from n falling with T (data unavailable). α > 1 does not follow from the responsivity falling with T: σ falls with T and responsivity ∝ n^(α-1) σ², so σ² alone gives that for a wide range of α. Expanding n^(α-1) σ² with n = n0 + γ/σ gives b/a = (α-1)γ/n0, γ having the sign of β: α > 1 is what a negative b requires, so it is read from the fit it is later said to predict. It also contradicts E-04: the classical value α = -1 with β < 0 predicts b > 0, opposite to the fitted b.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** An independent value of α, and n(T) (P-11).

**Strongest reading.** β < 0 if n falls with T; α is not determined independently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 4
- **Would settle it:** n(T) data and an independently fixed α from volume or density dependence.
- **Summary:** α > 1 does not follow from the stated facts and conflicts with the classical α = -1.

### E-06: Data confirm the scaling law

**Claim (verbatim).** "Our experimental data [Fig. 4] fulfill precisely these expectations for the scaling law." (p. 6)

**Internal evidence.** Fig. 4 omits the 10 K and 30 K points of Fig. 2h (σ ≈ 2.9e5 S/m), with no statement. Fit coefficients read from the curves predict at σ = 2.9-3.0e5 S/m: yxx 0.7-0.8e3 µm/V (measured 2.3e3 at 10 K, 1.1e3 at 30 K); xyy 5.1-5.6e3 (9.5e3, 6.5e3). The 10 K values are about 2-3 times the prediction, the 30 K values about 20-40 % above it. Between 10 and 50 K σ is almost constant while xyy changes by a factor 2.2 and yyy by 2.8, which the fitted two-term form cannot give. Fig. 4b has a point at σ = 1.2 with no counterpart in Fig. 2h. The yxx fit misses its own points by up to about 0.07e3 (20-35 % of those values). Two free coefficients on five or six points, without error bars, cannot discriminate laws.

**Literature.** [C-001] uses the same kind of σ scaling for a different mechanism, so the form is not specific.

**Alternatives.** Any quantity that grows faster than linearly in σ fits as well.

**Standard practice.** All temperatures, uncertainties, fit values, and alternative forms (P-13, P-18).

**Strongest reply for the authors.** The law assumes σ ∝ 1/T, which fails where σ saturates at low temperature, so 10 and 30 K lie outside it. The paper states no such restriction: it applies the assumption "in the temperature range where the gNLTE is detected" (p. 6), which includes 10 K (Fig. 2h).

**Strongest reading.** Between 50 and about 250 K the transverse values rise with σ and can be described by aσ² + bσ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2g,h and 4; C-001
- **Would settle it:** Fig. 4 with all temperatures and the fit with uncertainties.
- **Summary:** The 10 K and 30 K transverse values are left out and lie above the fitted law, at 10 K by 2-3 times.

### E-07: Conductivity ∝ 1/T

**Claim (verbatim).** "in the temperature range where the gNLTE is detected we can assume a temperature scaling of the linear conductivity ∝ T −1" (p. 6)

**Internal evidence.** Fig. 2g: σ(50 K)/σ(250 K) = 2.7/1.4 = 1.9, against 5 for T^-1; σ is flat below about 50 K, and the effect is reported from 10 K.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Fit of σ(T) (P-11).

**Strongest reading.** A resistivity ρ0 + cT, which the data roughly allow above 50 K, still gives n = n0' + γ/σ if n is linear in T, so the form used later survives there.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Would settle it:** Use ρ(T) = ρ0 + cT explicitly and restrict the range.
- **Summary:** The paper's own σ(T) is far from 1/T, though the derived form can be recovered above 50 K.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
