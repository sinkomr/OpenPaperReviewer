# Group A: Samples, devices and analysis method

Re-read for this group: p.3 para 2, p.4 para 3, p.6 para 3; S1, S2, S3; Fig. 1 schematics; Fig. S1.

### A-01: The two Hall bars differ only in the gate dielectric

**Claim (verbatim).** "we compare in Figure 1 two six-probe Hall bars fabricated from the same InAs/GaInSb/InAs TQW wafer, differing only in their gate dielectrics" (p.3)

**Internal evidence.** S1 states both Hall bars come from wafer A with the same geometry. It also states the dielectrics differ in thickness: "about 100 nm of SiO₂/Si₃N₄ … and about 75 nm of HfO₂". S2 gives different training ranges (Vg,min from −2 V vs from 0 V). Deposition methods and conditions for either dielectric are not given.

**Literature.** Not applicable.

**Alternatives.** Differences in deposition process (temperature, plasma exposure), interface preparation and thickness change the trap density and the gate lever arm independently of permittivity. Nothing in the paper separates these from permittivity.

**Standard practice.** A dielectric comparison normally states each deposition process and keeps either thickness or capacitance fixed (P-28). Here neither is matched.

**Strongest reading.** The two devices share wafer and geometry; they differ in dielectric material, thickness, and presumably process.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S1 (dielectric thicknesses); S2 (training ranges)
- **Would settle it:** State the deposition process of both dielectrics, and compare devices with matched gate capacitance.

### A-02: Permittivities 5–6 and 15–20

**Check.** Literature values for standard dielectrics. Ref. [43] reports "a relative permittivity of ∼15 for our HfO2 layers" [C-005], at the lower end of the quoted 15–20; Ref. [50] was not opened beyond its record [C-012]. The values are typical and the argument needs only that HfO₂ is about three times higher.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Calculated inverted gaps of 30 and 39 meV

**Check.** The layer thicknesses are given (S1) and the trend (thicker InAs, thinner GaInSb → larger gap) is plausible; Ref. [19] reports 26 meV calculated for 9/3.1/9 nm layers [C-001]. The calculation method is not described, so the numbers cannot be reproduced from the paper; for the argument only the approximate values matter.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Multiprobe fit and λ = Ge·h/e²

**Check.** The model, weights and uncertainty method are described in S3 and match Ref. [19], whose definition Gedge = (e²/h)λ/l with Ge = Gedge·l gives λ = (h/e²)Ge [C-001]. Unit check: Gedges = 13 µS, L = 30 µm gives Ge = 1.95 × 10⁻¹⁰ S·m and λ ≈ 5.0 µm, matching Fig. 2(a) at Vg,min = −5 V. The paper fits 4 (SiO₂/Si₃N₄) or 8 (HfO₂) of the 45 available configurations; this is a reduction from the source but still mixes local and nonlocal configurations.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Bulk conduction negligible near the CNP in both devices

**Claim (verbatim).** "We first verify that bulk conduction is negligible near the charge neutrality point in both devices (bulk conductance is about 1 % or less of the edge conductance, Fig. S1)." (p.4)

**Internal evidence.** Fig. S1 shows Gb falling below the plotted range near the CNP while Gedges ≈ 13 µS (SiO₂/Si₃N₄) and ≈17–19 µS (HfO₂). The ratio ≤1 % follows from the stated fit floor (Gb ≈ 0.13 µS). This is shown for Vg,min = −5 V only. For the least-trained HfO₂ states the measured peak R03,12 (≈60 kΩ) is lower than an edge-only estimate from the fitted λ ≈ 4.6 µm would give (R ≈ (h/e²)L/(2λ) ≈ 84 kΩ, assuming the bottom-edge probes are floating), which would be consistent with some bulk or inhomogeneous-edge contribution in those states; this is a rough estimate and not a demonstration.

**Literature.** Ref. [19] found bulk resistivity >1 MΩ in the gap of comparable devices [C-001].

**Alternatives.** Bulk contribution could be larger at other training states; the fit has σb as a free parameter, so λ is not necessarily biased, but the statement "in both devices" is shown only for one training state.

**Standard practice.** Show σb and Ge at the CNP for every training state used (P-16).

**Strongest reading.** At Vg,min = −5 V, bulk conductance at the CNP is below the fit sensitivity, ≤1 % of the edge conductance, in both devices.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S3; Fig. S1 (Vg,min = −5 V only)
- **Would settle it:** Plot σb at the CNP against Vg,min for both devices.

### A-06: Homogeneous edges in the SiO₂/Si₃N₄ device

**Claim (verbatim).** "For the SiO₂/Si₃N₄ device, a single Ge reproduces all configurations, indicating homogeneous edges. The larger uncertainties for the HfO₂ device in Fig. 2(b) reflect a slight variation in λ between individual edge segments." (p.4)

**Internal evidence.** Neither the fitted configurations against data nor residuals are shown; per-segment λ for HfO₂ is not given. A rough consistency check supports the SiO₂/Si₃N₄ statement: the edge-only estimate R03,12 ≈ (h/e²)L/(2λ) gives 74 kΩ for λ = 5.2 µm and 129 kΩ for 3.0 µm, close to the measured 74 and 120 kΩ (Fig. 1a). The same estimate does not match the HfO₂ device well (Q-4), consistent with inhomogeneity but not demonstrating it.

**Literature.** Not applicable.

**Alternatives.** Larger HfO₂ uncertainties could also come from the 8-configuration fit being less constrained or from bulk contributions.

**Standard practice.** Show measured and fitted resistances for each configuration, or residuals (P-17, P-26).

**Strongest reading.** For SiO₂/Si₃N₄ the local resistance is consistent with a single homogeneous λ; the homogeneity of all configurations and the HfO₂ segment variation are asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4 para 3 (no fit-vs-data figure); Fig. 1
- **Would settle it:** A figure of measured vs fitted resistance for every configuration and Vg,min, with per-segment λ for HfO₂.

### A-07: Corbino conversion with negligible contact resistance

**Claim (verbatim).** "we study a Corbino disk, whose geometry allows bulk transport to be measured independently of edge conduction … Assuming negligible contact resistance, the bulk sheet resistivity is obtained from ρb = 2πR/ln(D2/D1)" (p.6)

**Internal evidence.** The formula is the standard Corbino sheet-resistance relation; with D2/D1 = 800/300, ρb ≈ 6.4 R. At 4.2 K, ρb,max ≈ 4.9 MΩ/□ gives R ≈ 0.77 MΩ, where any ordinary contact resistance is negligible. At 80–110 K, ρb,max ≈ 10–20 kΩ/□ (Fig. 4a inset) gives R ≈ 1.5–3 kΩ; whether contacts are negligible there is not shown. Whether the measurement is two- or four-terminal, and the gate leakage, are not stated.

**Literature.** Not applicable.

**Alternatives.** A contact resistance of a few hundred ohms would lower the high-temperature gain ratios and flatten the Arrhenius slope used for Egap (D-04).

**Standard practice.** Report terminal configuration, contact resistance and gate leakage (P-19, P-23).

**Strongest reading.** The conversion is correct and the assumption is safe at low temperature; at the highest temperatures it is untested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6 para 3; S2; Fig. 4(a) inset
- **Would settle it:** State the terminal configuration and measure contact resistance at 80–110 K (e.g., gate the device into the metallic regime).

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (B-06, C-01), A-04 (B-03 to B-06, F-01, F-02), A-05 (B-03, F-01), A-07 (D-01 to D-04)
- Registry changes made in this phase: none
