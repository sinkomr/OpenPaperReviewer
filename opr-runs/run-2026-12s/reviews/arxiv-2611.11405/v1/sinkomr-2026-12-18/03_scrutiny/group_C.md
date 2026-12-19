# Group C: Low-temperature magnetotransport

### C-01: peak Hall mobility

**Claim (verbatim).** "The mobility peaks at ∼12,858 cm2 V-1 s-1 near n ≈ 1.3 × 1012 cm-2" (Abstract, "At ∼1.5 K"; Sec. II.C; Fig. 5c)

**Internal evidence.** Fig. 5c peaks at ≈ 12.8 × 10^3 cm²/Vs (±0.3 × 10^3) for n ≈ 1.3–1.5 × 10^12 cm^-2 (±0.1 × 10^12), so the printed value and position agree with the plot. The curve is smooth, falls to ≈ 10.3 × 10^3 at 2.9 × 10^12 and to ≈ 5 × 10^3 at 0.27 × 10^12. Three gaps: (i) the temperature is "∼1.5 K" in the abstract but "10 mK to 2700 mK" in the text (p. 4) and is not stated on the figure; (ii) no uncertainty, one device; (iii) Fig. 5d, nominally at the same device at Vg = 2.5 V, does not agree with Fig. 5b/c on density or resistivity: n ≈ 1.7 × 10^12 cm^-2 at 2.5 V in Fig. 5b, but the Hall plateau ρxy ≈ 3.2 kΩ at ρxx ≈ 0 (B ≈ 2.8 T) and the SdH period (0.183 T^-1) give n ≈ 5.4 × 10^11 cm^-2 (ν = 8, degeneracy 4: n = νBe/h = 8 × 2.8 T × 2.418 × 10^14 m^-2 T^-1 = 5.4 × 10^15 m^-2); and µ = 1/(neρ0) with ρ0 = 0.43 kΩ gives 27 × 10^3 cm²/Vs at 5.4 × 10^11 cm^-2 (or 8.5 × 10^3 at 1.7 × 10^12 cm^-2), against ≈ 11–12 × 10^3 in Fig. 5c at those densities. Either the Fig. 5d trace comes from another gate setting or cooldown, or one panel's density or resistivity is mis-scaled; the paper does not say.

**Literature.** C-001 reports a peak mobility of 9.8 × 10^3 cm²/Vs at 1.7 K on an industrial 28Si/28SiO2 Hall bar and lists values of 8.3–23 × 10^3 cm²/Vs for other Si MOS devices in its Table I; 12.9 × 10^3 is in that range.

**Alternatives.** Not applicable beyond the density inconsistency above.

**Standard practice.** Quote the temperature, the number of devices, and obtain n from the Hall slope at each Vg (P-3, P-16, P-19). The Hall density and mobility should be mutually consistent with ρ0 (P-17).

**Strongest reading.** A Hall bar on this material reaches a peak Hall mobility of ≈ 12.9 × 10^3 cm²/Vs near 1.3–1.5 × 10^12 cm^-2 at a low temperature that is not unambiguously stated; consistency with the Fig. 5d trace is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c,d; Abstract versus p. 4 (temperature); C-001
- **Would settle it:** a table of n, ρxx(0), µ, T for the Fig. 5 traces, with the Hall slope used for n.
- **Summary:** The mobility value is reproduced by Fig. 5c, but its temperature is ambiguous and Fig. 5d implies a density three times lower than Fig. 5b at the same Vg.

### C-02: quantum scattering time 0.659 ps

**Claim (verbatim).** "Dingle analysis yields a quantum scattering time τ q = 0.659 ps" (Abstract; Sec. II.C; Fig. 5d)

**Internal evidence.** No Dingle plot, no temperature-dependent data and no fit range are shown. Three checks against Fig. 5d. (1) With m* = 0.1872 m0, τq = 0.659 ps means µq = eτq/m* = 0.619 m²/Vs (6.2 × 10^3 cm²/Vs). The Dingle damping factor exp(−π/µqB) is then exp(−10.1) ≈ 4 × 10^-5 at B = 0.5 T and ≈ 0.04 at 1 T. In Fig. 5d the oscillation is visible at 0.5 T: half peak-to-valley amplitude ≈ 12 Ω at 0.53 T on ρ0 ≈ 432 Ω, i.e. Δρ/ρ0 ≈ 0.03 (readings ±0.003), about 100 times larger than 4 exp(−π/µqB) ≈ 3 × 10^-4 (thermal damping would reduce the prediction further). (2) A Dingle-type fit of ln(Δρ/ρ0) against 1/B on the eight resolved maxima between 0.53 and 1.66 T (digitised from the enlarged figure) has slope ≈ −2.6 T, so π/µq = 2.6 T, µq ≈ 1.2 m²/Vs and τq ≈ 1.3 ps at the same m*. Because thermal damping steepens the slope, this is a lower bound on τq from these data; the reading uncertainty is ≈ ±15 %. (3) The paper gives the onset as "B_eff ≈ 0.5 T" (p. 5), which itself requires µq B ≳ 1 only at µq ≳ 2 m²/Vs, not 0.62 m²/Vs. The abstract's Γ = 499 µeV follows from τq (ħ/2τq = 6.582 × 10^-16 eV s / 1.318 × 10^-12 s = 499.4 µeV), the text's "498 µeV" does not. The density of the trace is also unclear (see C-01), so a fit at a different density than 5d cannot be excluded.

**Literature.** C-001 shows the standard: a Dingle plot at stated T = 1.7 K and density, 8 resolved maxima, τq = 0.69 ps, Γ ≈ 480 µeV.

**Alternatives.** The value came from a different trace or density; a different definition (e.g. including a different amplitude convention); a different m*.

**Standard practice.** Show the Dingle plot with temperature and density (P-28, P-9, P-10).

**Strongest reading.** SdH oscillations resolved from ≈ 0.4–0.5 T are shown; a quantum lifetime of order 1 ps (reading ≈ 1.3 ps from Fig. 5d) is indicated; the number 0.659 ps is not reproducible from the figure shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d (oscillations at 0.5 T against Dingle factor 4 × 10^-5); p. 5–6; C-001
- **Would settle it:** the Dingle plot (ln[Δρ sinh χ/(χ ρ0)] versus 1/B) with temperature, density and fit range.
- **Summary:** The plotted oscillations at 0.5 T are ~100× larger than τq = 0.659 ps allows, and a fit to them gives τq ≳ 1.3 ps; no Dingle plot is shown.

### C-03: comparison of Γ with a cited value

**Claim (verbatim).** "The resulting single-particle level broadening, Γ = 498 µeV, is in excellent agreement with the classically reported value (480 µeV) [21]." (p. 6)

**Internal evidence and literature.** C-001 reports Γ ≈ ħ/2τq = 480 µeV from its own Dingle analysis of one industrial 28Si/28SiO2 Hall bar (τq = 0.69 ps, T = 1.7 K, n = 1.05 × 10^12 cm^-2), so the quoted number is in that source. It is a measured value from another device, not a "classically reported" reference value; agreement within 4 % indicates similar broadening in two such devices at best. The value 498 µeV depends on τq from C-02, which is not reproduced (see C-02); the abstract gives 499 µeV (ħ/2τq).

**Strongest reading.** The paper's quoted Γ is numerically close to the one in [21]; both are ħ/2τq values from Dingle analyses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** C-001; paper: p. 6, Abstract (498 versus 499)
- **Would settle it:** resolution of C-02.
- **Summary:** The quoted 480 µeV is in [21] as another device's ħ/2τq, but the compared value depends on an unreproduced τq and "classically reported" mislabels it.

### C-04: effective mass

**Check.** m* = 0.1872 m0 is within 2 % of the bulk transverse mass of silicon, 0.19 m0 (C-001 reports m* = 0.19 me from its own LK fit and states agreement with bulk Si); the temperature range and fit are not shown in this paper (P-9, P-10), so the number is asserted. It is a routine tier-1 quantity and plausible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The mass agrees with the established 0.19 m0, though the LK fit is not shown.

### C-05: transport relaxation time

**Claim (verbatim).** "a transport relaxation time τ t = 1.48 ps (derived from the Hall mobility)" (p. 6)

**Internal evidence.** τt = µ m*/e. With µ = 12,858 cm²/Vs = 1.2858 m²/Vs and m* = 0.1872 m0 = 1.7052 × 10^-31 kg: τt = 1.2858 × 1.7052 × 10^-31 / 1.602 × 10^-19 = 1.369 × 10^-12 s. With m* = 0.19 m0 it is 1.39 ps. 1.48 ps would need µ = 13.9 × 10^3 cm²/Vs, higher than the plotted maximum (12.8 × 10^3), so it cannot come from any point on Fig. 5c with this m*. The 8 % difference is larger than the rounding of the inputs.

**Strongest reading.** τt ≈ 1.37 ps at the mobility peak.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 inputs (µ, m*) and Fig. 5c maximum; calculation above
- **Would settle it:** the authors' statement of µ and m* used for τt.
- **Summary:** µ and m* as printed give 1.37 ps, not 1.48 ps.

### C-06: onset of oscillations

**Claim (verbatim).** "These oscillations onset at the very low field Beff ≈ 0.5 T (Fig. 5(d)), confirming the low disorder within the enriched channel." (p. 5)

**Internal evidence.** The arrow labelled B_eff in Fig. 5d sits at ≈ 0.33 ± 0.05 T; the first resolved maxima are at 0.53 and 0.59 T. The text puts the onset at 0.5 T and elsewhere says the oscillations are resolved "over a 1–3 T field range", while the plot shows them from ≈ 0.4 T. The onset field is a visibility threshold, not a measured quantity, and "low disorder" needs a reference scale (µq B ≈ 1 at onset would imply µq ≈ 1.2–3 m²/Vs); it is not compatible with the stated τq (C-02).

**Strongest reading.** Oscillations are visible from ≈ 0.4–0.5 T at this density.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d (arrow at ≈ 0.33 T, first maxima 0.53 T); p. 5 text
- **Would settle it:** a stated onset criterion and the Dingle plot.
- **Summary:** Oscillations are visible from ≈ 0.4–0.5 T, but the figure's marker (≈ 0.33 T), the text ("0.5 T", "1–3 T") and τq disagree.

### C-07: "among the cleanest reported"

**Claim (verbatim).** "place the induced 2DEG among the cleanest reported for MOS-gated silicon [21]" (Discussion p. 7)

**Internal evidence and literature.** Reference [21] (C-001) lists in its Table I peak mobilities of 9.8 (its own), 11.6, 14, 8.3, 14, 23, 15 and 10 × 10^3 cm²/Vs for Si Hall bars from different groups, and reports a critical density of 1.75 × 10^11 cm^-2 as its disorder metric, which this paper does not measure. A mobility of 12.9 × 10^3 cm²/Vs is within the 8–15 × 10^3 band for industrial-type stacks and below the best entries of that table (23 × 10^3), and Γ ≈ 499 µeV is about that of [21]'s own device (480). The cited source therefore does not rank this device "among the cleanest"; it supports "comparable to other industrial 28Si/28SiO2 devices".

**Alternatives.** None needed.

**Strongest reading.** The device's mobility and Γ are comparable to those of earlier industrial 28Si/28SiO2 Hall bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001 (Table I); paper: Discussion p. 7
- **Would settle it:** a measurement of critical density and low-density mobility, and a like-for-like table.
- **Summary:** The cited source's own table lists higher mobilities; "comparable to" is what holds.

### C-08: "strongly demonstrate … high-coherence spin-qubit devices"

**Claim (verbatim).** "strongly demonstrate that the RPCVD-grown enriched 28 Si film provides a promising material platform for constructing high-coherence spin-qubit devices" (p. 6)

**Internal evidence.** Hall-bar metrics at n ≈ 10^12 cm^-2 describe the high-density 2DEG, not the few-electron regime of the dots (critical density, valley splitting and charge noise are not measured here); the paper's own qubit (D-03) has T2* = 0.62 µs. "Promising" is hedged but "strongly demonstrate" is not matched by the data (C-02 not reproduced, C-01 internally inconsistent).

**Strongest reading.** Hall-bar transport on this material is comparable to that of earlier industrial 28Si MOS stacks (C-001), so the platform is not obviously disordered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C p. 6; D-03 (T2*); C-001
- **Would settle it:** critical density and valley-splitting measurements on the same wafer.
- **Summary:** Transport is comparable to prior industrial stacks, but "strongly demonstrate … high-coherence spin-qubit devices" outruns Hall-bar metrics.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
