# Group C

### C-01: Heat-capacity jump

**Check.** S4i, S6i show clear jumps at Tc for x = 0 and 0.10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly.

### C-02: Parent γ

**Check.** S4i: γ = 113.1 from a 6–10 K fit; literature 108 mJ/mol K^2 [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with earlier measurement.

### C-03: γ for x = 0.27

**Check.** S7h: fit over 5–10 K; data follow the curve down to 2 K, C/T(2 K) ≈ 0.19 J/mol K^2. An earlier FeRh16S15 study reports 223 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low-temperature data support γ ≈ 0.19–0.20.

### C-04: m* = 28 m0

**Claim (verbatim).** "For Rh17S15, the calculated m* reaches 28 m0" (Results, p. 6)

**Internal evidence.** Recomputing m* = 3ħ²γ_V/[k_B²(3π²n)^(1/3)] with V = 293 cm³/mol and n = 4.7e26 m^-3 gives 31 m0, near 28.

**Literature.** Band calculation gives γ/γ_DFT ≈ 3 [C-001].

**Alternatives.** One spherical band and n from RH are not justified for this multiband semimetal; a dispersive multi-pocket Fermi surface gives the same γ with much smaller masses.

**Standard practice.** Quantum oscillations or optical mass (P-8).

**Strongest reading.** A free-electron-equivalent parameter of order 30 m0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c, Fig. 2c, S4e; C-001
- **Would settle it:** de Haas–van Alphen masses.
- **Summary:** Model-dependent number presented as the electron mass.

### C-05: γ and m* rise with Fe

**Claim (verbatim).** "Fe doping results in a further enhancement of both the γ and electron effective masses." (Abstract)

**Internal evidence.** γ(x): 113, 120, 200, 217, 222, 312. For x = 0.27–0.48 the fits describe the data down to 2 K or nearly (S7h, S10g, S12g), so an increase of about 1.8–2 times over the parent stands. The x = 0.67 point does not (C-06). m* is 28, 28, 30, 30 up to x = 0.34; 37 at 0.48 is inconsistent (C-08); 45 at 0.67 rests on C-06.

**Literature.** An earlier study reports γ = 223 for an Fe-substituted sample but reduced γ for other substitutions [C-002].

**Alternatives.** Many spin glasses have a magnetic specific heat linear in T at low T [C-007], so extra γ can be magnetic and not from itinerant quasiparticles.

**Standard practice.** Separate magnetic and electronic terms with field-dependent C (P-9).

**Strongest reading.** The T-linear coefficient roughly doubles between x = 0 and 0.27–0.48; a mass enhancement with doping is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S7h, S10g, S12g, S14g, Fig. 2h; C-007
- **Would settle it:** Heat capacity to 0.4 K in several fields with magnetic entropy separated.
- **Summary:** Linear term rises, but itinerant-mass enhancement is not established.

### C-06: γ = 312 at x = 0.67

**Claim (verbatim).** "At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312 mJ mol-1K-2" (Abstract; p. 7)

**Internal evidence.** S14g fits C = γT + βT³ + δT⁵ only over 8–15 K. Below about 7 K the data fall well under the curve: C ≈ 0.28 J/mol K at 2 K (C/T ≈ 0.14 J/mol K²) and ≈ 1.25 at 5 K (≈ 0.25). The lattice term is negligible at 2 K (βT² ≈ 0.003). So the measured C/T at the lowest temperature is under half the quoted γ and comparable to the parent's 0.113. Reading uncertainty ±0.02 J/mol K².

**Literature.** An earlier study of Fe-substituted material also extracted an enhanced γ from a high-temperature region and noted entropy loss below 6 K [C-002].

**Alternatives.** The 8–15 K window starts just above Tf = 7 K, where a spin glass can have a broad magnetic specific-heat contribution [C-007]; it inflates the extrapolated intercept. The stated reason (to avoid the glass) does not remove it.

**Authors' reply.** The S14g caption says the fit is made above Tf to avoid the glass. Freezing could remove magnetic entropy below Tf, but then the 8–15 K intercept is at best a property of the state above Tf, possibly partly magnetic, not the ground-state Sommerfeld coefficient that the ranking against LiV2O4 needs.

**Standard practice.** A Sommerfeld coefficient is the T→0 limit; show C/T vs T² and remove magnetic terms (P-9).

**Strongest reading.** The high-temperature extrapolation gives 312 mJ/mol K²; the measured low-temperature C/T is about 140 mJ/mol K² or less.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: S14g; C-007
- **Would settle it:** C/T to 0.4 K, in field, with the magnetic part modelled.
- **Summary:** The paper's own low-temperature data lie far below the fit that gives 312.

### C-07: Second only to LiV2O4

**Claim (verbatim).** "second only to the well-documented d-electron heavy-fermion material LiV2O4." (Abstract; p. 7)

**Internal evidence.** The comparison is per mole of formula unit. Rh17S15 has 17 transition metals per formula unit: 312/17 ≈ 18 mJ/mol-metal K² (parent 6.6).

**Literature.** LiV2O4 has γ(1 K) ≈ 420 mJ/mol K², that is about 210 per V [C-003]. Ca2-xSrxRuO4 has 255 mJ/mol-Ru K² [C-004], about 14 times this compound per transition metal.

**Alternatives.** Formula-unit size alone makes the ranking.

**Standard practice.** Compare per magnetic or transition-metal atom, or per volume (P-5).

**Strongest reading.** Per formula unit the fitted number is large; it does not rank the material among heavy d-electron compounds.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: S14g; C-003; C-004
- **Would settle it:** A per-atom or per-volume comparison using a low-temperature γ.
- **Summary:** Fails on both the value and the normalisation.

### C-08: Summary figure values

**Claim (verbatim).** "The extracted values of γ and m* for Rh17-xFexS15 are summarized in Fig. 2h." (Results, p. 7)

**Internal evidence.** Using the paper's own n (S12f RH = -0.262, S10f -0.252) and γ (222 vs 217), m*(0.48) must be about 1.04 × m*(0.34) ≈ 31 m0, but Fig. 2h shows ≈ 37 m0. Other points reproduce.

**Literature.** Not applicable.

**Alternatives.** Plotting or calculation error.

**Standard practice.** Tabulate n, γ and m* (P-2).

**Strongest reading.** m* ≈ 31 m0 at x = 0.48 from the stated inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2h, S10f,g, S12f,g
- **Would settle it:** A table of inputs and m*.
- **Summary:** One plotted mass is about 20% off its own inputs.

### C-09: Debye temperature trend

**Claim (verbatim).** "ΘD remains nearly constant up to x = 0.34 and then decreases abruptly to 420 K at x = 0.67." (Results, p. 7)

**Internal evidence.** ΘD from β reproduces (β = 0.84 gives 420 K). The fit windows differ between samples (6–10, 5–10, 8–15 K), and β is correlated with δ and γ.

**Literature.** None.

**Alternatives.** The drop at x = 0.67 may come from the different window and the magnetic contribution.

**Standard practice.** One common window and a robustness test (P-6).

**Strongest reading.** β-derived ΘD differs at high x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4i, S7h, S14g
- **Would settle it:** Refit all samples over a common range.
- **Summary:** Trend depends on fit window.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
