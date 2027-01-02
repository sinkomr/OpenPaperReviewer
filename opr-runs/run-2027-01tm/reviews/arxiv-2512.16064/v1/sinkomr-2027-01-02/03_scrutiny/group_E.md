# Group E: Infrared transmittance

### E-01: Substrate normalisation

**Claim (verbatim).** "The transmittance of all the (Bi1-xSbx)2Te3 thin films is calculated by Equation 𝑇𝑓𝑖𝑙𝑚" (Results, p. 8)

**Internal evidence.** The sentence continues 'to eliminate the influence of the BaF2 substrate'. With T_BaF2 = 92.7 % (p. 5), the Sb2Te3 stack transmits about 0.923 × 0.927 = 85.6 %. p. 9 says 'relative transmittance'; the abstract does not.

**Literature.** For a film much thinner than the wavelength, the ratio depends on the substrate index and the film's complex sheet conductance, so it is not a property of the film alone.

**Alternatives.** Not applicable.

**Standard practice.** State the definition and use it consistently in comparisons (P-10).

**Strongest reading.** The ratio is a consistent relative measure for films on the same substrate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 8-9
- **Would settle it:** Call the quantity relative transmittance everywhere and give the absolute stack value.
- **Summary:** Total/substrate gives transmittance relative to bare BaF2; it does not remove interface effects or give absolute transmittance.

### E-02: Sb2Te3 transmittance 92.3 %

**Check.** Fig. 4b reads 92.3 ± 0.3 % and Fig. 4a lies at 92-93 % from 9 to 13 um. The value is relative to BaF2 (E-01). A thin-film estimate with Drude plus ε∞ gives values in this range (05_methods Topic 4), so it is physically reasonable. The 8-13 um band is long-wave infrared, which the paper calls 'far-infrared'.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 4a and 4b agree on about 92.3 % relative to bare substrate; no uncertainty or repeat film.

### E-03: Transmittance tuned by carrier density

**Claim (verbatim).** "it can be clearly seen that the infrared transmittance can be tuned by carrier density, but the change is considerably smaller than that of the conductance" (Results, p. 8)

**Internal evidence.** 300 K pairs (n in 10^19 cm^-3, T): x=0 (6.2, 83.5), 0.26 (4.3, 79.4), 0.45 (0.54, 86.8), 0.62 (0.8, 86.7), 0.81 (1.2, 84.2), 1 (1.5, 92.3). From x=0 to 0.26 density falls and T falls; x=0.81 has lower density than x=1 and 8 points lower T. The paper itself then states that density 'is not the only factor'.

**Literature.** Free-carrier absorption depends on n, m* and τ together; all change with x.

**Alternatives.** Changes in τ (mobility), ε∞, interband edge, thickness (±2 nm) or surface condition, each varying with x.

**Standard practice.** Vary density at otherwise fixed material, or model all parameters; state replicate scatter (P-3, P-6).

**Strongest reading.** Sb content changes the 8-13 um transmittance by up to 13 points; intermediate compositions with low density transmit more than Bi2Te3, but density alone does not order the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4b
- **Would settle it:** Replicate films and gate or compensation-doping control at fixed composition with thickness measured per film.
- **Summary:** Transmittance varies with composition (79-92 %), but does not follow carrier density in these data.

### E-04: Conductance more tunable than transmittance

**Check.** Fig. 4b: σ spans 150-945 S/cm (factor 6.3); T spans 79.4-92.3 % (factor 1.16; absorption-plus-reflection loss varies by a factor of 2.7). On either measure conductance is tuned more strongly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** σ changes about sixfold, transmittance from 79 to 92 %.

### E-05: Only end members break the trade-off

**Check.** The 0.26→0.45 and 0.62→0.81 steps show the anticorrelation. From 0.45 to 0.62, σ falls 200→150 S/cm and T also falls slightly (about 86.82→86.74 %, inset), a change probably below measurement uncertainty. The text also writes x = 0.25 for the 0.26 film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b inset
- **Would settle it:** Uncertainty on T; if the 0.1-point difference is below it, say so.
- **Summary:** Between x = 0.45 and 0.62 both σ and T fall, by the paper's own inset.

### E-06: Density not the only factor

**Check.** Sb2Te3 has higher density than x = 0.45, 0.62 and 0.81 yet higher transmittance (Figs. 3b, 4b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transmittance is not monotonic in carrier density.

### E-07: εopt explains transmittance

**Claim (verbatim).** "highlighting the significant role of 𝜀𝑜𝑝𝑡 , as shown in Equation 1" (Results, p. 9)

**Internal evidence.** No dielectric function is measured or fitted. The inference is by elimination: density does not explain T, therefore εopt.

**Literature.** Ref. 16's Fig. 4c lists εopt ≈ 44 (Sb2Te3) and ≈ 33 (Bi2Te3) [C-001]; a compilation of far-IR fits gives ε∞ = 51 and 85 [C-008], the opposite order.

**Alternatives.** The scattering time: µ differs fivefold at 300 K (389 vs 77). The reviewer's estimate (05_methods Topic 4), with equal m* and ε∞ for both films, gives Sb2Te3 above Bi2Te3 by about 13-21 points for m* = 0.07-0.15 and ε∞ ≤ 50; observed 8.8, so the model overshoots. It does not reproduce the ordering of the intermediate films, so other factors also act.

**Standard practice.** Determine the optical constants before assigning the cause (P-11).

**Strongest reading.** Something besides carrier density matters; the data do not identify it as εopt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; C-001; C-008
- **Would settle it:** Ellipsometry or Drude-Lorentz fits giving ε∞, plasma frequency and scattering rate for each film.
- **Summary:** εopt is not measured; mobility differences alone can reproduce the Sb2Te3/Bi2Te3 contrast in a thin-film estimate.

### E-08: Literature εopt of Sb2Te3

**Check.** Ref. 16 Fig. 4c: r-Sb2Te3 about 44, r-Bi2Te3 about 33 [C-001]; ref. 16 defines its measured εopt from the 2.5-3.0 um band, above these gaps. arXiv:1601.05026 tabulates Drude-Lorentz fits with ε∞ = 85 (Bi2Te3, far-IR) and 51 (Sb2Te3) [C-008]. Its other Bi2Te3 model (ε∞ = 1 plus an interband oscillator) implies about 63 at low frequency (reviewer's calculation), so the order is the same.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-008
- **Would settle it:** State ref. 16's definition and the spread in literature values.
- **Summary:** Ref. 16 does show this, but as a compiled value; far-infrared fits give the opposite order.

### E-09: Above InHfO

**Check.** The paper gives no number. Ref. 35 has no open copy (OpenAlex, arXiv title search) and Crossref carries no abstract [C-005].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Quote the InHfO value, band and substrate normalisation.
- **Summary:** Ref. 35 could not be read, so its value, band and definition are unknown.

### E-10: MnTe transmits most

**Check.** Fig. 4a: MnTe lies at about 97 % from 8 to 13 um, above all others. Its thickness is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The MnTe curve lies above all others in Fig. 4a.

### E-11: MnTe and Bi4Te3 conduction

**Check.** Fig. 4a supports the transmittance ordering (Bi4Te3 about 20 %); neither film's transport is shown, and Methods describes neither growth.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** σ and thickness for the MnTe and Bi4Te3 films.
- **Summary:** No resistance or conductivity data for MnTe or Bi4Te3 appear.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-02, E-07, E-10
- Registry changes made in this phase: none
