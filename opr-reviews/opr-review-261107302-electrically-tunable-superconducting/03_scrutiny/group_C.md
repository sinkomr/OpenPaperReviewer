# Group C: Superconducting dimensionality from transport

Re-read before this group: pp. 4–5; Fig. 3a–f (insets of 3a and 3d and panel 3f cropped at 300 dpi); Fig. 2a.

### C-01: pristine a-axis I–V curves show superconducting correlations below ~7 K

**Check.** Fig. 3a: I–V curves are linear (α ≈ 1) at 7 K and become increasingly non-linear on cooling to 2 K, the signature of superconducting correlations; zero resistance is not reached (Fig. 3f). As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: α does not exceed 3 robustly and saturates; no zero resistance

**Claim (verbatim).** "The exponent α in V ∝ I^α does not show the pronounced increase beyond 3 expected for robust BKT phase ordering [42, 43] but instead saturates at low temperature (Fig. 3a inset), consistent with the absence of zero resistance (Fig. 3f)." (p. 4)

**Internal evidence.** Read from the Fig. 3a inset: α rises from ≈1 at 7 K, crosses the dashed α = 3 line at about 2.3–2.5 K, and levels off at ≈3.3–3.4 at 1.7–2 K. Fig. 3f: the pristine resistance at the lowest temperature (~1.6 K) is ≈0.04 kΩ, about 4% of the 1.03 kΩ normal-state value. So: (i) α does exceed 3, slightly, and by the common α = 3 criterion a BKT temperature of about 2.3 K would be read off; (ii) it does not rise steeply, unlike the hole-doped case (α ≈ 5.5 at 1.8 K, Fig. 3d inset); (iii) the residual resistance is non-zero. The data stop at ~1.6–1.8 K, so a lower transition cannot be excluded. Fitting ranges and α uncertainties are not given (P-72–P-74).

**Literature.** The α = 3 criterion for TBKT is the standard critical-scaling criterion and remains valid in anisotropic phase-only models [C-007]. A finite resistive tail below TBKT can come from inhomogeneity and finite-size effects [C-010].

**Alternatives.** A BKT transition near 2.3 K broadened by inhomogeneity would give exactly an α that crosses 3 and saturates plus a small resistive tail [C-010]; the paper does not discuss this reading.

**Standard practice.** BKT identification usually combines α(T) with a Halperin–Nelson fit of R(T) and checks that both give the same TBKT, and considers inhomogeneity tails (P-75).

**Strongest reading.** In the pristine state, α only slightly exceeds 3 and saturates near 3.4 above 1.7 K, and resistance stays at about 4% of the normal-state value down to ~1.6 K. Read literally, the claim says exactly this: no *pronounced* increase beyond 3, saturation, no zero resistance. It is therefore supported as written. The caveat belongs to the inference drawn from it (C-04, C-05): by the α = 3 criterion a weak, inhomogeneity-broadened BKT crossing near 2.3 K is not excluded, so the contrast with the hole-doped state is one of degree, within the measured range.

(Phase 7 defence pass: first judged Partially Supported, Major, on the reading that α does exceed 3. Re-judged Supported, because the claim's wording, "pronounced increase beyond 3", already allows for α slightly above 3; see 07_verification.md.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset, Fig. 3d inset, Fig. 3f; C-007; C-010

### C-03: superconducting response to ~7 K and ~4 T

**Check.** Fig. 3b shows the low-dV/dI region closing near 6–7 K at zero field; Fig. 3c (1.6 K) shows it closing near ±4 T out-of-plane. As stated; the criteria for "persists" and "survives" are not given but the figure supports the approximate values.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: pairing along the stripes, insufficient transverse phase stiffness

**Claim (verbatim).** "Together with the insulating b-axis transport, these results indicate that Cooper pairing develops along the stripe direction while transverse phase stiffness remains insufficient to establish global phase coherence." (p. 4)

**Internal evidence.** Pairing correlations are evidenced by the a-axis resistance drop, non-linear I–V and dV/dI (C-01, C-03), and by the tunneling gap (D-02). Lack of global coherence down to ~1.6 K is evidenced by the residual resistance (C-02); note that α crosses 3 near 2.3–2.5 K and saturates at ~3.4 (Fig. 3a inset), so by the α = 3 criterion [C-007] a weak, broadened BKT crossing is not excluded, and the difference from the hole-doped state is one of degree. That pairing "develops along the stripe direction" is inferred from geometry: transport cannot tell whether pairing is directional or whether isotropic pairing exists everywhere with weak transverse coupling; the tunneling gap is not direction-resolved. Transverse phase stiffness is not measured (no kinetic inductance or b-axis superconducting signature).

**Literature.** The same transport pattern (rise along one axis, drop along the other near Tc) was interpreted as weakly Josephson-coupled superconducting regions in KTaO3(111) [C-005]; random transverse coupling between superconducting wires can destroy global coherence [C-009].

**Alternatives.** Isotropic pairing with inhomogeneous, anisotropic Josephson links (granular or puddle picture) [C-005]; a resistive tail from inhomogeneity below a BKT transition [C-010]. Not excluded by measurement (P-77).

**Strongest reading.** Superconducting pairing correlations exist, global zero-resistance coherence is not reached down to ~1.6 K, and transport perpendicular to the assigned stripe direction is insulating.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a–c, 3f, 3g; C-005; C-010
- **Would settle it:** A direction-resolved measure of superfluid stiffness (e.g. kinetic inductance or mutual inductance along a and b), or b-axis transport showing superconducting fluctuations below 7 K.

### C-05: the stripe-ordered state hosts quasi-1D superconducting correlations

**Claim (verbatim).** "Low-temperature transport further shows that the stripe-ordered state hosts quasi-1D superconducting correlations." (p. 4)

**Internal evidence.** The evidence is that of C-04, which establishes anisotropic transport and incomplete coherence. Quasi-one-dimensionality is a further step: it would require evidence that transverse coupling is much weaker than longitudinal coupling in the superconducting channel itself (e.g. 1D fluctuation signatures, phase-slip behaviour, or dimensional-crossover scaling), not only an insulating normal-state transverse resistance. The paper's own model gives a stiffness anisotropy ηs ≤ ~70% (Fig. 4d), i.e. ρs,xx/ρs,yy ≤ (1+0.7)/(1−0.7) ≈ 5.7, an anisotropic 2D superconductor rather than a quasi-1D one, and the authors state the model "predicts phase-coherent 2D superconductivity in the undoped state" (p. 5). The tunneling spectra above Tc "do not support a clean symmetric Luttinger-liquid regime" (p. 6), so the normal state is not shown to be quasi-1D either.

**Literature.** Comparable transport anisotropy near Tc at KTaO3 interfaces was interpreted as stripe-like arrangement of superconducting regions, not as 1D superconductivity [C-005].

**Alternatives.** Anisotropic or inhomogeneous 2D superconductivity with weak links (P-77) gives the same transport data. Nothing in the paper excludes it by measurement. For a tier-3 claim this is the decisive gap (P-10).

**Strongest reading.** The stripe-ordered state hosts strongly anisotropic superconducting correlations without global phase coherence down to ~1.6 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 2a, 3a–c, 3f, Fig. 4d, p. 5 ("predicts phase-coherent 2D superconductivity"), p. 6 (Luttinger-liquid statement); C-005
- **Would settle it:** A measurement that distinguishes 1D from anisotropic 2D superconducting fluctuations, such as the angle dependence of the upper critical field or paraconductivity scaling along a, or width-dependent transport across the stripes.

### C-06: hole doping gives zero resistance and α well above 3

**Claim (verbatim).** "At the highest hole doping, the a-axis resistance approaches zero and a clear BKT transition emerges, with α increasing well above 3 upon cooling (Figs. 3d and f)." (p. 4)

**Internal evidence.** Fig. 3d inset: α rises to ≈5.5 at 1.8 K and crosses 3 at ≈3.6 K. Fig. 3f: the p-doped resistance falls to ≈0 (within the plotted resolution) below ≈3.3 K. The two temperatures agree within the point spacing, which supports a BKT reading (P-75). No Halperin–Nelson fit or noise floor is given (P-24), and "clear BKT transition" rests on the α criterion alone, which [C-007] identifies as the robust criterion.

**Alternatives.** An inhomogeneous transition can also give a rising α; the agreement of α = 3 and R → 0 temperatures argues for a genuine coherence transition.

**Strongest reading.** At the highest hole doping, the a-axis resistance drops to within the plot resolution of zero at ~3.3 K and α crosses 3 at ~3.6 K, consistent with a BKT transition.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d inset, Fig. 3f; C-007

### C-07: b-axis resistance nearly zero under doping

**Check.** The cited figure (S8) is missing, but the endpoint is visible in the main text: Fig. 2a (dotted 90° curve) falls to near zero below ~7 K at the highest hole doping, and Fig. 2b (1.6 K) shows the 90° resistance close to zero on both doped sides. The evolution with doping is shown by the Fig. 2b map. Supported as an observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: Hall bar shows zero resistance on both sides

**Check.** Evidence only in Fig. S9, not supplied. In Device 1 the n-doped a-axis resistance does not reach zero (≈0.02–0.03 kΩ at the lowest temperature, Fig. 3f), so electron-side zero resistance rests entirely on S9.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9 cited, not supplied; Fig. 3f
- **Would settle it:** Fig. S9.

### C-09: doping drives quasi-1D correlations to phase-coherent 2D superconductivity

**Claim (verbatim).** "These results indicate that electrostatic doping weakens the stripe-imposed transverse decoupling and drives the system from quasi-1D superconducting correlations to phase-coherent 2D superconductivity." (p. 5)

**Internal evidence.** The end state is shown for hole doping: zero resistance along a (Fig. 3f), near-zero along b (Fig. 2a), α > 3 (Fig. 3d) — phase-coherent superconductivity in a monolayer. For electron doping, Device 1 does not reach zero resistance (Fig. 3f) and the Hall-bar data (S9) are missing. The starting state is not shown to be quasi-1D (C-05). Whether doping weakens the stripe order itself or only fills in the transverse barrier is not measured — no Raman or STM under gate.

**Literature.** [C-002] reports gate-induced superconductivity on both sides of an insulating neutral state in exfoliated 1T′-MoTe2 monolayers, explained by a band gap, without reference to stripes.

**Alternatives.** Doping could suppress a band gap [C-002] or increase carrier density in depleted regions with the CDW unchanged; these are compatible with the data but would change the "stripe-imposed" wording.

**Strongest reading.** Strong hole doping turns an anisotropic, non-coherent superconducting state into zero-resistance, BKT-like 2D superconductivity in both measured directions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Figs. 2a–b, 3d, 3f; C-002
- **Would settle it:** Raman (PA/PZ) under gate voltage on the same device, and Fig. S9.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Verdict changed in Phase 7: C-02 (Partially Supported, Major → Supported)
- Claims that other groups depend on: C-05, C-06, C-09
- Registry changes made in this phase: none
