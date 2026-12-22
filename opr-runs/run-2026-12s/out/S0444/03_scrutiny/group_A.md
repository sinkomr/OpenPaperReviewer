# Group A

### A-01: surface quality

**Check.** Fig. 3(d) is an optical view. No roughness, remaining-thickness or ion-damage data are given; the smooth fits of Fig. 6(a,b) make gross problems unlikely (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** AFM of each exposed surface and a TEM of the damaged depth.
- **Summary:** Suitability is asserted; no roughness or FIB-damage check is shown.

### A-02: ~100 nm depth resolution

**Internal evidence.** "~100 nm" occurs only in the abstract. Fig. 6(d) shows near-zero sensitivity of the M5 signal to M4 and below, supporting selectivity of about one exposed layer.
**Literature.** The modulated-heating penetration depth is d_p = sqrt(κ/(π f C)) [C-010]. With κ = 1.1 W/m-K and C = 2.0e6 J/m^3-K, d_p is about 420 nm at 1 MHz, 130 nm at 10 MHz and 94 nm at 20 MHz (reviewer's calculation). No frequency is stated.
**Alternatives.** Selectivity may come from delayering and the low κ.
**Standard practice.** State frequency, spot size and penetration depth (P-11).
**Strongest reading.** Each measurement is dominated by the exposed layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Fig. 6(d); C-010
- **Would settle it:** State the modulation frequency and show sensitivity to the underlying layer for M1-M5.
- **Summary:** Layer selectivity is shown for M5 only; without a modulation frequency the ~100 nm figure cannot be checked.

### A-03: Cu volume fractions

**Check.** The white-pixel fraction of the binarised Fig. 5(a), about 0.41 (reviewer, from the rendered figure), times h_metal/h_total of about 0.58 from Fig. 5(b) gives 0.24, against 0.23 for M5 in Fig. 5(c). Threshold sensitivity and the other layers' images are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** The M5 binarised area fraction and TEM height ratio reproduce the tabulated value.

### A-04: heat capacities

**Internal evidence.** Solving C = f·3.45 + (1-f)·C_die (the Cu value is the reviewer's assumption) for the five rows gives C_die = 1.66 J/cm^3-K each time. One dielectric value was therefore used for all layers, including M1, whose dielectric the paper says differs from the porous low-k of M2-M5. Neither value nor source is stated.
**Literature.** A measurement on another chip reports BEOL layer heat capacities of about 1.0-1.4 MJ/m^3-K [C-009]; different chip, so a flag and not a refutation. The heat capacity of each layer is an input that affects the TDTR signal and must be determined beforehand [C-010].
**Alternatives.** If C_die were 1.2, M3 would have C of about 1.65 instead of 2.02 and κ about 20% higher (reviewer's estimate, κ taken as proportional to 1/C).
**Standard practice.** Measure or justify C and propagate it (P-10).
**Strongest reading.** C follows from an assumed mixing rule.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c); C-009; C-010
- **Would settle it:** An independent measurement of the low-k heat capacity, or a joint fit of κ and C.
- **Summary:** All five values imply one dense-oxide-like heat capacity for porous low-k, and κ scales inversely with it.

### A-05: two lenses agree

**Check.** Read from Fig. 6(c): 5x 1.63, 1.17, 1.10, 1.19, 1.01; 20x 1.36, 0.99, 1.09, 1.06, 0.73 W/m-K. Intervals overlap for every layer, although 20x is never higher. Mapping data are treated under D-04. The origin of the bars is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c)
- **Summary:** Point values of the two objectives agree within the plotted bars.

### A-06: sensitivity analysis

**Check.** Fig. 6(d) shows the M5 κ sensitivity well above the other plotted ones. It omits heat capacity, Al thickness and spot size, which matter for low-κ films [C-010], and covers one layer (P-12).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d); C-010
- **Would settle it:** A full error budget with sensitivities to C, h_Al and spot size.
- **Summary:** Sensitivity is shown for one layer and not for heat capacity, transducer or spot size.

### A-07: κ near 1 W/m-K

**Check.** Plotted values span 0.73-1.63 W/m-K, so "approaching 1" fairly describes M2-M5. The level is conditional on A-04, which could move it by tens of percent, not by orders of magnitude. An earlier abstract reports 1-2 W/m-K on several chips [C-007].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c); paper: Fig. 5(c)
- **Would settle it:** Fit with a measured heat capacity.
- **Summary:** Values are 0.7-1.6 W/m-K and their absolute level depends on the assumed heat capacity.

### A-08: TBR as the main cause

**Internal evidence.** No measurement varies the interfaces. With κ_die = 0.95 W/m-K (Fig. 8d) and f = 0.16-0.23, a series estimate with zero TBR gives κ_die/(1-f) = 1.13-1.23 W/m-K, and Maxwell-Garnett for transverse cylinders with perfect interfaces gives 1.31-1.52 (reviewer's calculation), against 1.01-1.19 (5x) and 0.73-1.09 (20x) for M2-M5. κ_die is itself a fit value, so this shows degeneracy, not that TBR is absent.
**Literature.** Metal/dielectric TBR of 1e-8 to 1e-7 m^2-K/W is measured [C-004]. [C-003] concerns Ru/SiO2 film stacks. [C-005] (abstract) states that boundary conductance limits its stacks. [C-007] (abstract) attributes low κ on six other chips to TBR, grain boundaries and amorphous components. A simulation study of another chip finds the dielectric the primary limit, with interfacial conductance mattering only below about 30 MW/m^2-K, i.e. TBR above about 33 m^2-K/GW [C-009]; the ~20 quoted here lies below that.
**Alternatives.** Low-κ porous dielectric; assumed C too high; FIB damage. None is excluded.
**Strongest reading.** TBR may lower κ somewhat below the perfect-interface value; its share is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Sec. III; paper: Fig. 8; C-009; C-003; C-004; C-005; C-007
- **Would settle it:** Layers differing in interface density at fixed dielectric and f, or independent κ_die and TBR.
- **Summary:** The low-κ dielectric with modest or no interface resistance gives similar values, so TBR is not shown to dominate.

## Group A summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-08
- Registry changes made in this phase: none
