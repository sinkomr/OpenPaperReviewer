# Scrutiny, group B

### B-01: cos θ coupling to the driven pattern

**Check.** Follows from the standing-wave field in Eq. (S6) for an ideal n = 1 ring; the derivation was read and the standing-wave transformation checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Note A-B
- **Summary:** Standard mode projection for an ideal ring.

### B-02: g0 and its angular dependence

**Claim (verbatim).** "The coupling reaches its maximum, 𝑔0 /2𝜋 = 21.8 MHz, at the antinodes, 𝜃 = 0 and 𝜋, and follows the expected | cos(𝜃)| dependence around the track" (p.4)

**Internal evidence.** Fig. 2(e) read values (±1 MHz): 0°: 23; 45°: 18.5; 90°: 6.4; 135°: 13; 180°: 16; 270°: 0. |cos θ| with 21.8 MHz predicts 21.8, 15.4, 0, 15.4, 21.8, 0, so 90° and 180° depart by about 6 MHz. No extraction procedure or uncertainty is given. The supplement uses g0 ≈ 10 MHz (E-02).

**Literature.** None needed.

**Alternatives.** Backscattering (β/2π = 18 MHz) and sphere height or radial placement can explain the departures; neither is tested.

**Standard practice.** P-2, P-3, P-11: one placement per angle, no repeats.

**Strongest reading.** The coupling is largest near 0° and 180° and small near 90° and 270°, with scatter of several MHz about |cos θ|.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), p.4
- **Would settle it:** Repeated placements with the fit procedure and error bars.
- **Summary:** Trend holds; points depart by up to about 6 MHz and no uncertainties are given.

### B-03: Clear avoided crossing

**Claim (verbatim).** "The resulting field-swept reflection spectra [Fig. 2(b)–(d)] show a clear avoided crossing between the magnon mode and the ring resonance" (p.4)

**Internal evidence.** Fig. 2(b),(c) show the magnon line cutting through a broad dip with curvature near the crossing. The quoted values are g/2π = 21.8, κl/2π = 62.1, κm/2π = 3.9 MHz. For two damped modes on resonance the eigenfrequencies split only if g > |κl − κm|/2 = 29 MHz (calculation), so with these values the two eigenfrequencies coincide in real part.

**Literature.** Strong coupling requires g above both damping rates; κm < g < κa is magnetically induced transparency [C-001].

**Alternatives.** The structure is a transparency window in a broad resonance. Dip widths I estimated from colour maps suggest half-widths of 35-60 MHz (±30%); even at 40 MHz g stays below κ, with at most a sub-linewidth splitting.

**Standard practice.** P-12: the regime should be stated from g against both linewidths. The paper quotes g, κ_l, κ_m and C ≈ 2 (p.4) and states on p.8 that the rings lose a photon faster than the magnon can exchange energy with either hybridised mode, but keeps the wording "clear avoided crossing". The g(θ) trend and C do not depend on the name, so the finding calls for a correction of wording.

**Strongest reading.** A clear magnon-induced dispersive feature whose size depends on θ, in the transparency (Purcell-type) regime, not resolved polariton branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Fig. 2; C-001
- **Would settle it:** Complex-plane fit of the loaded spectra giving the eigenfrequencies with uncertainties.
- **Summary:** With g below the ring linewidth the feature is induced transparency, not resolved hybrid branches.

### B-04: No signature at nodes

**Check.** True of the idealised Eq. (3). Fig. 2(d) still shows a faint magnon line at 90° and Fig. 2(e) plots 6.4 MHz there; the supplement attributes this to backscattering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)-(e), p.4, S6
- **Would settle it:** Model with backscattering overlaid on the 90° data.
- **Summary:** Holds in the model; a weak signature remains in the data.

### B-05: Backscattering unimportant for qualitative behaviour

**Check.** The two-arm ring gives |β|/2π ≈ 18 MHz, inside the linewidth. The node residual (B-04) shows it is visible but does not change the qualitative trends. The two-arm device is not the measured pair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4, Figs. S1-S2
- **Summary:** Qualitative trends survive the measured backscattering.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
