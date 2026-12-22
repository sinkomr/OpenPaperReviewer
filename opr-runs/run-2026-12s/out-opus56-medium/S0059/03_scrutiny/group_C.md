# Group C: Amplitudes and current distribution

### C-01: Match to earlier CoO/Cu* data

**Claim (verbatim).** "the CoO(5 nm)/Cu(6 nm)/Pt(2 nm) sample exhibits a signal whose sinusoidal and hysteretic components, specifically their amplitude ratio, closely match those of the pure OMR observed in CoO(5 nm)/Cu(6 nm) as we reported in Ref. [21]." (Results, p. 7)

**Internal evidence.** From Fig. 2(d): full hysteretic gap 13 ± 1 mΩ and sinusoidal full swing 33 ± 2 mΩ, ratio 2.5; from Fig. 3, 7.13/2.58 = 2.8.

**Literature.** The preprint of [21], Fig. S5, gives a full swing of about 36 mΩ and a branch shift of about 18 ± 3 mΩ, ratio 2.0 ± 0.4 [C-001]. The normalized hysteretic values nearly coincide: 0.258% here and 0.25% at 200 K there. The shape and sign agree.

**Alternatives.** In [21] the sinusoid is described as an artefact of the Cu layer [C-001]; a match of that component reflects similar Cu, not similar orbital physics.

**Standard practice.** A comparison plot with uncertainties would let the reader judge “closely” (P-5).

**Strongest reading.** Same sign and shape, equal normalized hysteretic amplitude, and an amplitude ratio that agrees to within about 40%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 7; Fig. 3, p. 9; C-001
- **Would settle it:** The two traces overlaid, with fitted amplitudes and uncertainties.
- **Summary:** Normalized hysteretic amplitudes agree well (0.258% and 0.25%); the amplitude ratio agrees only to about 40%.

### C-02: Both amplitudes rise to 6 nm

**Claim (verbatim).** "both signal amplitudes increase with Cu thickness up to 6 nm" (Results, p. 8; Fig. 3)

**Internal evidence.** Fig. 3 plots ΔR_xy/R̄_xx. The rise is carried by one step: from 4 to 6 nm the hysteretic value goes from 1.0 to 2.58 and the sinusoidal one from −0.27 to −7.13 (×10⁻³). Over the same step the hysteretic ΔR_xy in Fig. S1 falls from 36 to 13 mΩ. Dividing one by the other gives the longitudinal resistance the figure implies: 36/1.0 = 36 Ω at 4 nm and 13.1/2.58 = 5.1 Ω at 6 nm, a factor of 7.1. This ratio does not depend on whether half or full amplitudes are plotted. The paper's own model gives parallel sheet resistances of 17.3 and 9.05 Ω/sq, a factor of 1.9. R̄_xx is not reported for any sample. The 5 nm sample, measured in Fig. S1(f), would show whether the step is gradual; it has no point in Fig. 3 and its absence is not explained.

**Literature.** In [21] the sheet resistance of Cu* films falls only from about 11 to 5 Ω/sq between 4 and 6 nm [C-001].

**Alternatives.** A difference in Cu growth quality between separately deposited films would produce the step without any change in angular-momentum generation.

**Standard practice.** Reporting R̄_xx, every measured sample and at least two devices per thickness is needed to call this a thickness trend (P-3, P-15).

**Strongest reading.** The normalized amplitudes are larger at 6 nm than at 4 nm and below; most of the increase comes from a sevenfold drop in resistance that is neither reported nor explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 9; Fig. S1, p. 17; S.I. 3, pp. 18–19
- **Would settle it:** Measured R̄_xx for all samples and the 5 nm point in Fig. 3.
- **Summary:** The plotted ratios do rise, but the jump at 6 nm needs an unreported sevenfold fall in R_xx, and the 5 nm sample is missing.

### C-03: Trend shows orbital coupling

**Claim (verbatim).** "This trend is in agreement with the hypothesis that the overall MR signal strengthens due to enhanced coupling of OAM to the orbital moments in CoO as a relatively larger fraction of the current is flowing through the Cu layer." (Results, p. 8)

**Internal evidence.** From 4 to 6 nm the modelled Cu fraction changes from 0.89 to 0.94, by 6%. The hysteretic amplitude changes 2.6-fold and the sinusoidal one 26-fold. A quantity proportional to the current fraction cannot do this. Up to 4 nm the hysteretic amplitude does follow the fraction: it is 0.34, 0.45, 0.92 and 1.00 (×10⁻³) for fractions of 0.37, 0.69, 0.82 and 0.89, a ratio constant to about 30%. So the hypothesis fits the hysteretic part from 0 to 4 nm.

**Literature.** The paper counts the sinusoid as part of the strengthening signal, but [21] assigns it to magnetoresistance of the Cu layer, “not of magnetic origin” [C-001]. The paper's own ref. [30] measured an ordinary magnetoresistance in a MgO//Pt film without antiferromagnet, at 11 T in the same rotation plane, of 27% of the NiO/Pt signal [C-005].

**Alternatives.** Ordinary magnetoresistance of Cu. At low field it scales as (B/ρ)². In CoO/Cu* [21] calls the sinusoid's field dependence linear, but the values it plots rise about as H^1.8 [C-001]. Resistivities implied by Figs. 3 and S1 (Cu alone, after removing the Pt shunt) are about 1.3 × 10⁻⁷, 2.4 × 10⁻⁸ and 2.4 × 10⁻⁸ Ωm at 4, 6 and 25 nm. Scaled from 6 nm, this gives −0.2, −7.1 and −6.7 (×10⁻³); Fig. 3 shows −0.27, −7.13 and −5.27. The absolute size, about 6(μB)² with μB ≈ 0.034, was not checked against bulk Cu data, so this is a candidate and not a demonstration. Nothing in the paper excludes it.

**Standard practice.** A MgO/Cu/Pt film without CoO is the standard control (P-6) and is absent.

**Strongest reading.** From 0 to 4 nm the normalized hysteretic amplitude grows roughly as the modelled Cu current fraction, as the hypothesis expects. The step to 6 nm and the sinusoidal part are not explained by it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 9; S.I. 3, pp. 18–19; C-001; C-005
- **Would settle it:** The same scan on MgO/Cu(t)/Pt without CoO, and the field dependence of both components.
- **Summary:** The hysteretic part follows the current fraction to 4 nm; the 2.6-fold step to 6 nm does not, and earlier work assigns the sinusoid to the Cu metal.

### C-04: Current fractions

**Claim (verbatim).** "for a 3 nm thick Cu layer, the sheet resistance is 33 Ω/square, resulting in roughly 82% of the total current flowing through Cu" (Results, p. 9; S.I. 3, p. 19)

**Internal evidence.** The arithmetic is right: ρ = 1.68 × 10⁻⁸ (1 + 3·39/(8·3)) = 9.9 × 10⁻⁸ Ωm, R_s = 33 Ω/sq; Pt 152 Ω/sq; fraction 152/(152 + 33) = 0.82; for 6 nm 9.6 Ω/sq and 0.94. The model is not tested against the trilayers. The resistances implied by Figs. 3 and S1, with full amplitudes and the length-to-width ratio of 1.33 used in [21], are about 39, 27 and 3.8 Ω/sq at 3, 4 and 6 nm, against 27, 17 and 9 Ω/sq from the model.

**Literature.** The constants are standard. Room-temperature resistivities are used for data taken at 200 K.

**Alternatives.** Grain-boundary scattering, not in the model, raises ρ in thin films.

**Standard practice.** Measuring the sheet resistance of the capped trilayers replaces the model (P-15).

**Strongest reading.** Most of the current flows in Cu for 3 nm and above, by about 70–80% at 3 nm and above 90% at 6 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S.I. 3, pp. 18–19; Fig. 3, p. 9; Fig. S1, p. 17
- **Would settle it:** Measured sheet resistance of each trilayer at 200 K.
- **Summary:** Arithmetic reproduces, and most current is in Cu, but the resistances implied by the data differ from the model by factors of about 1.5 to 2.4.

### C-05: Model agrees with measured resistivity

**Claim (verbatim).** "The resistivities of Pt and Cu(6) remain reasonably close to the theoretical predictions (within ∼20%)" (S.I. 3, p. 19)

**Internal evidence.** As printed the comparison holds: 4.9 against 5.8 × 10⁻⁸ Ωm is −16%, and 23.5 against 30 × 10⁻⁸ Ωm is −22%. But the printed Cu values, 4.9 and 50.4 (× 10⁻⁸ Ωm), have the same digits as the sheet resistances, about 5 and 50 Ω/sq, that the authors' preprint plots for as-grown Cu*(6 nm) and Cu*(3 nm) [C-001].

**Literature.** If 4.9 and 50.4 are sheet resistances in Ω/sq, the resistivities are 4.9 × 6 nm = 2.9 × 10⁻⁸ and 50.4 × 3 nm = 15 × 10⁻⁸ Ωm. The 6 nm film would then be half the model value, outside 20%.

**Alternatives.** The two sets may be different films whose numbers agree by chance; the paper does not say.

**Standard practice.** Units and geometry for the measured values should be stated (P-9).

**Strongest reading.** Agreement within about 20% for Pt; for Cu(6) only if the printed units are right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S.I. 3, pp. 18–19; C-001
- **Would settle it:** The measured resistances of the bilayers with the device geometry.
- **Summary:** Holds as printed, but the Cu values carry the digits of sheet resistances in the earlier preprint, which would make Cu(6) differ twofold.

### C-06: Saturation reflects current in Cu

**Claim (verbatim).** "The saturation of the signal amplitudes observed at a Cu thickness of 6 nm, together with the absence of further enhancement at larger Cu interlayer thicknesses, indicates that beyond this point the vast majority of the current already flows through the Cu interlayer." (Results, p. 9)

**Internal evidence.** That most current is in Cu at 6 nm is true from the resistances alone. The inference from saturation is the problem. If the source is the CoO/Cu interface, as the paper concludes, it responds to the field at that interface and changes the sheet conductance by a fixed ΔG. The ratio ΔR/R = ΔG·R_s must then fall as thick Cu lowers R_s. With the model values R_s = 9.05 and 1.06 Ω/sq the ratio should fall by 8.6 from 6 to 25 nm; with the resistances implied by the figures (3.8 and 0.95), by 4.0. Fig. 3 shows a fall by only 1.37 (2.58 to 1.89) for the hysteretic part.

**Literature.** Ref. [16], a paper on this effect, finds a constant ratio while the Cu* is insulating and a “monotonic decrease” above 5 nm that it links to shunting or to quenching of the orbital moment in pure Cu [C-004].

**Alternatives.** Two points do not define a plateau. With a mean free path of 39 nm, transport in 6 nm Cu is not local, which weakens the fixed-ΔG estimate; a contribution from the Cu volume would also flatten the curve.

**Standard practice.** Samples between 6 and 25 nm and a transport model that contains the interface source (P-7).

**Strongest reading.** The normalized amplitudes at 25 nm are about three quarters of those at 6 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 9; S.I. 3, pp. 18–19; C-004
- **Would settle it:** Samples at 8, 10, 15 and 20 nm with measured R̄_xx, fitted with interface and bulk source models.
- **Summary:** An interface source should lose 4 to 9 times in ratio from 6 to 25 nm through shunting; the data lose 1.4 times.

### C-07: Sinusoid can be cancelled

**Check.** In the 3 nm sample the trace is a nearly square wave with plateaus flat to about 1–2 mΩ out of 48 mΩ, so the sinusoid is cancelled to within a few per cent. This is shown at 200 K and 11 T; the balance point may move with both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), p. 7; Fig. 3, p. 9
- **Summary:** At 3 nm Cu the trace is a square wave with the sinusoid cancelled to a few per cent.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
