# Scrutiny, group B: Interfacial charge and controls

### B-01: Why the direction reverses

**Claim (verbatim).** "the adsorption of SDS at the gas-liquid interface imparts a surface charge to the bubble, inducing an EP motion, in the direction opposite to E, and this effect becomes stronger with increasing surfactant concentration." (p. 2)

**Internal evidence.** The inset of Fig. 2b gives ζ_B (read, ±3 mV) of -129, -141, -133, -104, -99 mV at 0.01, 0.05, 0.1, 0.5, 1 cmc. Fig. S4 gives ζ_C of -133, -141, -130, -95, -83 mV. From 0.05 to 1 cmc |ζ_B| drops by about 40 mV and |ζ_C| by about 60 mV. So the bubble's electrophoretic term weakens; the direction changes because the wall electro-osmosis weakens more. Δζ = ζ_C - ζ_B is about -4, 0, +3, +9, +16 mV.

**Literature.** U ∝ (ζ_C - ζ_B) is consistent with Sherwood and Ghosal [C-005]. It says nothing about which potential changes.

**Alternatives.** Screening by added Na+ and DS- ions lowers both magnitudes. The data favour a wall-led crossover. The ζ values carry ±9 to ±21 mV, shared between ζ_C and ζ_B, so the split is uncertain at the 2σ level; the claimed strengthening is in any case not shown.

**Standard practice.** State how each of ζ_C and ζ_B moves and which dominates Δζ (P-7). (P-4, P-7)

**Strongest reading.** The reversal happens where |ζ_B| overtakes |ζ_C|; relative to the wall, the bubble term gains with concentration. That reading, and the conclusion that two opposing effects set the direction (p. 5), stand once the sentence is corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset, Fig. S4
- **Would settle it:** Independent ζ_C on the same capillaries at each concentration of Fig. 2, with smaller error bars.
- **Summary:** The paper's own |ζ_B| falls with concentration; the wall potential falls faster.

### B-02: Extraction of the bubble zeta potential

**Claim (verbatim).** "we have first measured ζC independently by confocal particle tracking" (p. 3)

**Internal evidence.** ζ_C comes from two experiments: ζ_C - ζ_p by tracking in the capillary and ζ_p by an AC field with a confocal microscope. Recomputed: ζ_C - ζ_p from Fig. S3c at 0.01 cmc is about -45 mV, matching Fig. S3d. The ζ_B error bars equal those of ζ_C (±21, 9, 11, 10, 11 mV). Only part of ζ_C is "confocal". The electrode spacing that sets E in Eq. (S84) is not stated. Smoluchowski is used although the Dukhin number is not small at low concentration [C-003].

**Literature.** Standard method; no outside check of values.

**Alternatives.** A bias in ζ_p shifts ζ_C and ζ_B together.

**Standard practice.** Propagated uncertainty and a stated electric field. (P-2, P-5)

**Strongest reading.** ζ_C was estimated separately and ζ_B = ζ_C - Δζ, with ±9 to ±21 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S4, Figs. S3, S4
- **Would settle it:** Report the AC electrode spacing and a surface-conduction correction to both mobilities.
- **Summary:** ζ_B is ζ_C plus a few mV, so it inherits the ζ_C errors and assumptions.

### B-03: Single-parameter fit of the bubble potential

**Claim (verbatim).** "Equation (2) describes the data with a single parameter, θ = 0.048, close to the value 0.076 for TTAB at a free interface" (p. 3)

**Internal evidence.** Recomputed Eq. (2) at 0.01 cmc with θ = 0.048 gives about -139 mV, as plotted. The five data points agree with the curve within their bars, and they follow ζ_C closely, so this is a weak test of the bubble-surface model. With Γ halved (B-04), the same curve needs θ ≈ 0.096.

**Literature.** The TTAB value 0.076 is cited to Blanc et al. [C-006]; only the abstract could be opened, so the number is unverified.

**Alternatives.** Any model giving a similar fall of |ζ| with ionic strength would fit.

**Standard practice.** Uncertainty on θ. (P-2, P-12)

**Strongest reading.** A Grahame law with a small dissociated fraction is consistent with ζ_B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset; C-002
- **Would settle it:** Refit with the salt-free Gibbs prefactor and quote θ with an uncertainty.
- **Summary:** The curve lies within the wide error bars, but θ rests on a Γ about twice too large.

### B-04: Surface density from tensiometry

**Claim (verbatim).** "the data are fitted as a dashed line in Fig. S5, showing a good agreement, with the fitting parameters Γ∞ = 3.7 × 10¹⁸ m⁻²" (Sec. S5)

**Internal evidence.** Eq. (S86) uses Γ = -(1/RT) ∂γ/∂ln C. Recomputed: Γ∞ = 3.7×10^18 m^-2 = 6.1×10^-6 mol/m². The curve misses the plateau below 0.04 cmc, and γ dips to about 26 mN/m below the cmc.

**Literature.** For a salt-free 1:1 surfactant both ions adsorb, dγ = -Γ(dμ_DS + dμ_Na) = -2RTΓ dln C. Blokhuis [C-002] writes the surface tension this way and lists SDS Γ∞ = 3.19 to 3.70×10^-6 mol/m².

**Alternatives.** A minimum in γ is the usual sign of a surface-active impurity such as dodecanol [C-002]; the SDS is 98.5% pure.

**Standard practice.** Correct prefactor and a purity check. (P-12, P-13)

**Strongest reading.** Γ(C) has the fitted shape, with about half the magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: Sec. S5, Fig. S5
- **Would settle it:** Refit with the factor 2; γ(C) on purified SDS.
- **Summary:** Salt-free SDS needs 1/(2RT) in Gibbs; Γ∞ is about 1.7 to 1.9 times published values.

### B-05: Drop viscosity does not matter

**Claim (verbatim).** "the velocity of the drops does not change when their viscosity is increased 50 times" (p. 3)

**Internal evidence.** Read from Fig. S6d at 0.01 cmc: 5000 mPa s crosses lie up to about 25% above the 100 mPa s circles (-500 and -300 V). Both lie well below the air-bubble velocities at high voltage.

**Literature.** None needed.

**Alternatives.** Differences in drop length or film.

**Standard practice.** Repeats and matched lengths. (P-2)

**Strongest reading.** No large viscosity effect between 100 and 5000 mPa s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6d
- **Would settle it:** Matched-length drops with repeats.
- **Summary:** Agreement is within roughly 25%, at one concentration.

### B-06: Internal bubble shows no internal flow

**Claim (verbatim).** "a small air bubble trapped inside a drop moves at the same velocity as the drop, which shows that there is no internal flow" (p. 3)

**Internal evidence.** The inclusion sits near the drop centre and keeps its place.

**Literature.** None.

**Alternatives.** It could be trapped at a stationary point of an internal circulation, or held by buoyancy against a wall of the drop; either gives the drop speed.

**Standard practice.** Tracers distributed inside the drop. (P-4)

**Strongest reading.** The inclusion does not circulate visibly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6c
- **Would settle it:** Seed the oil with tracer particles and image the internal velocity.
- **Summary:** Any inclusion held at a fixed place in a steadily moving drop moves at the drop speed.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
