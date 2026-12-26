# Scrutiny: group E, Deposition rate and target poisoning

### E-01: Metal rate 60-80 % of metallic

**Claim (verbatim).** "maintaining high deposition rates of metal atoms, typically 60-80% of those without sulfur supply" (Abstract, sentence 5; Table 2; Table S2)

**Internal evidence.** Table S2 ratios recompute: Cu 0.84, W 0.66, Mo 0.59, Sn 0.68, Zn 1.73. Cross-check: 4.0e16 W cm^-2 h^-1 at bulk WS2 density (1.82e22 cm^-3) is 22 nm/h, 11 nm in 30 min; Fig. 2a shows 4.9 +/- 0.5 nm after 30 min, and the 002 width (1.8 deg, Scherrer about 4.5 nm) agrees. That would be 1.8e16 and a ratio near 0.3. The 440 nm ZnS film (S2) gives 2.2e17, not 1.9e17. Substrate temperatures of the rate films are not stated; no errors or repeats.

**Literature.** Ref. [24] [C-002] gives 1.2e17 and 8.4e16 for Sn (ratio 0.7), close to the Table S2 values.

**Alternatives.** Incubation on glass, lower density, different T_Sub for the 5 h films, or drift could explain the mismatch; not tested. Absolute rates (tens of nm/h) are low; 'high' refers only to the ratio.

**Standard practice.** P-8: measured areal metal density (RBS/XRF) for both film types at the same T_Sub.

**Strongest reading.** Under the 5-10 W conditions, thickness-based estimates give ratios of 0.6-0.8 for Cu and Sn and, on the tabulated data, W and Mo.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2; Fig. 2a
- **Would settle it:** RBS or XRF areal densities for metal and sulfide films at matched time and temperature, including WS2 at 300 C.
- **Summary:** The ratios follow from the tabulated rates, but those rest on bulk density and unrepeated films, and the paper's own WS2 TEM implies less than half the tabulated rate.

### E-02: Zn ratio above 1 from re-evaporation

**Check.** Zn's low condensation coefficient at low flux is textbook behaviour; refs [53,54] were not opened. The paper words it as likely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 11; S6
- **Summary:** A hedged and physically standard explanation.

### E-03: Ratios several times higher than with H2S

**Claim (verbatim).** "For W, Mo, and Sn, the ratios obtained with the present method are several times higher than those of about 0.1–0.3 estimated from reports on reactive sputtering of sulfides with H2S" (Sec. 2.3, p. 11; Table 2; Sec. 3)

**Internal evidence.** Footnote b assumes the same 20 nm for the Mo and MoS2 films, so the 0.3 is just the ratio of Mo number densities (1.9e22/6.4e22 = 0.30). Table 2 states that apparatus and conditions differ. For Mo the stated factor is about 2.

**Literature.** Deshpande et al. [C-008]: films about 20 nm thick grown at 1073 K, MoS2 at 1 % H2S. Cormier [C-009] and Weiß [C-006] abstracts give no rate ratio; full texts not reached.

**Alternatives.** H2S studies ran at other powers, temperatures and H2S fractions; the ratio depends strongly on these.

**Standard practice.** P-10.

**Strongest reading.** The present ratios are higher than some values estimated from H2S literature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2 footnote b; C-008
- **Would settle it:** H2S and sulfur-plasma runs in one chamber at matched S/M ratio.
- **Summary:** The H2S figures come from other apparatus and conditions; the Mo one is a nominal-thickness density ratio at 800 °C.

### E-04: Target poisoning suppressed

**Claim (verbatim).** "Target poisoning is thus suppressed even under sulfur plasma supply." (Sec. 2.3; Sec. 3)

**Internal evidence.** No target voltage, emission spectrum or post-run target analysis; the metallic-mode state is inferred from E-01, at 5-10 W.

**Literature.** Oxide compound-mode ratios near 0.1 are the comparison [2,45,46], not opened.

**Alternatives.** A partly sulfided target with a modest yield change, or compensating changes in film density, would give similar ratios.

**Standard practice.** P-7: target voltage/current with the sulfur source on and off.

**Strongest reading.** There is no sign of a severe oxide-like rate collapse for Cu and Sn.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Table 2; Table S2; Sec. 2.3
- **Would settle it:** Cathode voltage and emission versus sulfur supply.
- **Summary:** Modest rate loss suggests limited poisoning, but no target diagnostic exists and the rate estimates are uncertain.

### E-05: Why the target stays clean

**Claim (verbatim).** "Excess sulfur not incorporated into the film therefore largely condenses on chamber walls and other surfaces rather than accumulating in the chamber atmosphere." (Sec. 2.3, p. 11)

**Internal evidence.** No partial pressure or wall data; H2S is detected in the exhaust.

**Literature.** None.

**Alternatives.** Low reactivity of recombined S8 with the metal target would also keep it metallic.

**Standard practice.** P-7.

**Strongest reading.** Much excess sulfur plausibly condenses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 11
- **Would settle it:** Residual-gas analysis near the target.
- **Summary:** Condensation of S8 on cold walls is reasonable; geometry and gas-flow shielding are not tested.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
