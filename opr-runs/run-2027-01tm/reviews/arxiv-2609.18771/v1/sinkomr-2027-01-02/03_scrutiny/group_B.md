# Phase 3: Group B, Topological-insulator character and transport

### B-01: Compound is a topological insulator

**Claim (verbatim).** "(Bi3/4Sb1/4)2(Te2/5Se2/5S1/5)3 can be reasonably assumed to be TI." (p. 2; title, abstract and conclusion call it a topological insulator)

**Internal evidence.** Page 2 argues that the composition differs only slightly from Bi2/3Sb1/3 and so "can be reasonably assumed" to be a TI. Table S1 gives a bulk n-type conductor (4.84 × 10^18 cm⁻³) at room temperature, consistent with either a doped TI or a trivial narrow-gap semiconductor. The assumption is then dropped: title, abstract and conclusion call it a TI.

**Literature.** Ref. [7], read as abstract [C-006], reports resistivity and magnetoresistance features on (Bi2/3Sb1/3)2(Te2/5Se2/5S1/5)3, not on this sample.

**Alternatives.** A trivial or weakly inverted gap; anion disorder and S content can move the band ordering (hypothesis).

**Standard practice.** Direct evidence of surface states on the material named (P-8). (Checklist: P-5, P-8.)

**Strongest reading.** A tetradymite solid solution that may be a TI by analogy.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 2 (stated as an assumption); title; abstract; C-006
- **Would settle it:** ARPES on this composition, or at least low-temperature magnetotransport with a thickness or gate dependence.
- **Summary:** No measurement of surface states or band inversion is made on this composition; the title and conclusion state as fact what p. 2 assumes.

### B-02: Neighbouring composition shows TI features

**Claim (verbatim).** "thick-filmed (Bi2/3Sb1/3)2(Te2/5Se2/5S1/5)3 sample demonstrated features in the properties, specific for TIs [7]." (p. 2)

**Internal evidence.** Reported as an earlier result.

**Literature.** [C-006], abstract only: "These cusps are characteristic of weak antilocalization that is one of key features of topological insulators."

**Alternatives.** Weak antilocalisation also occurs in non-topological strong spin-orbit conductors, so the features are suggestive rather than proof.

**Standard practice.** Full text not opened. (Checklist: P-9.)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** The abstract of ref. [7] reports weak antilocalisation and a low-temperature resistivity crossover on that composition.

### B-03: Flake is a 2D system with enhanced surface contribution

**Claim (verbatim).** "Since length of the film (4.0 mm) is far bigger than its thickness (0.1 mm), the sample can be considered as 2D-system." (p. 2)

**Internal evidence.** Aspect ratio does not set electronic dimensionality; thickness against screening, coherence and absorption lengths does. Calculation: t/ρ = 1×10⁻⁴ m / 2.38×10⁻⁵ Ω·m = 4.2 S = 1.1×10^5 e²/h. Surface sheet conductances of tens to hundreds of e²/h (assumed range) would be at most about 0.1 % of that.

**Literature.** None needed beyond Table S1.

**Alternatives.** None rescues the 2D description at room temperature.

**Standard practice.** Comparison of thickness with physical length scales. (Checklist: P-10.)

**Strongest reading.** The flake is a thin bulk crystal with a large face parallel to the a-b plane.

**Severity (Phase 7).** No result, and nothing in the abstract (p. 1) or Conclusion (pp. 5-6), uses the 2D description: the sample is described there as a "thick-filmed" crystal of ~0.1 mm. Removing the sentence on p. 2 leaves every conclusion as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 dimensions; Table S1
- **Would settle it:** Thickness-dependent transport or photoresponse on flakes thin enough (below about 100 nm) for surfaces to matter.
- **Summary:** A 0.1 mm flake is about 100,000 quintuple layers thick; Table S1 gives a bulk sheet conductance near 1×10^5 e²/h, which swamps any surface channel.

### B-04: Room-temperature transport values

**Claim (verbatim).** "The Hall constant determined from the transport measurements was negative, indicating that electrons are the majority charge carriers. The carrier concentration was estimated to be 4.84*1018 cm-3." (p. 8, Table S1)

**Internal evidence.** Calculation: 1/(4.84×10^24 m⁻³ × 1.602×10⁻¹⁹ C × 0.0542 m²/Vs) = 2.38×10⁻⁵ Ω·m = 23.8 µΩ·m. The table writes "µOhm/m".

**Literature.** None needed.

**Alternatives.** Two-carrier conduction would change n and μ; not testable without field sweeps.

**Standard practice.** Geometry and uncertainties unstated. (Checklist: P-2, P-10.)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Summary:** The three tabulated values are mutually consistent (1/neμ = 2.38×10⁻⁵ Ω·m); the resistivity unit should read µΩ·m, and no uncertainties are given.

### B-05: Mobility helps the photoresponse

**Claim (verbatim).** "The relatively high charge carrier mobility positively influences the transport of photogenerated carriers, contributing significantly to the photoresponse." (p. 8)

**Internal evidence.** One sample, one mobility.

**Literature.** None.

**Alternatives.** A thermoelectric signal depends on Seebeck coefficient and temperature gradient instead.

**Standard practice.** A comparison across samples. (Checklist: P-5.)

**Strongest reading.** Mobility of 542 cm²/Vs was measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 8, Table S1
- **Would settle it:** Compare samples of different mobility, or measure carrier lifetime and collection length.
- **Summary:** No measurement links mobility to the signal, and the mechanism that would make it matter (collected photocarriers) is not established.

### B-06: Linear I-V and ohmic contact

**Claim (verbatim).** "Linear I-V curve of the device confirmed formation of good ohmic contact." (p. 3)

**Internal evidence.** No figure or supplement item contains an I-V curve, although it would give the device resistance needed for E-04.

**Literature.** None.

**Alternatives.** Contact resistance far above the flake's 0.5 Ω.

**Standard practice.** The curve is basic data for a two-terminal detector (P-1). (Checklist: P-1, P-9.)

**Strongest reading.** Asserted only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Show dark and illuminated I-V curves through zero, with the resistance.
- **Summary:** The curve is not shown, so neither linearity, device resistance nor the current at zero volts can be checked.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
