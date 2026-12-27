# Group B: Core-level photoemission

### B-01: IAM reproduces the XPS evolution

**Claim (verbatim).** "The calculation successfully reproduces the characteristic spectral evolution across the transition, including the energy shift of the Yb2+ peak." (p. 3)

**Internal evidence.** Fig. 2(a): the calculation follows the growth of the Yb2+ peak at low temperature and the multiplet positions, and the inset shows a small Yb2+ shift of the right sign. The measured 10 K spectrum lies clearly above the LT curve between about 1521 and 1525 eV and is broader at the Yb2+ peak. No calculated shift is quoted and no fit measure is given.

**Alternatives.** Surface or inelastic intensity could account for the excess; the paper does not discuss it.

**Defence check (Phase 7).** The claim speaks of the characteristic evolution and the Yb2+ shift, not of the lineshape. The inset of Fig. 2(a) shows the calculated Yb2+ maxima moving by about 0.1 eV between LT and HT, in the same direction and by a similar amount as the data. The excess between the peaks does not narrow the claim.

**Strongest reading.** The main intensity change, the peak positions and the Yb2+ shift are reproduced.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** not needed; residuals and a table of calculated against measured shifts would strengthen it.
- **Summary:** The calculation follows the Yb2+ growth and shift; the lineshape between the peaks is not fully reproduced.

### B-02: Fitted valences

**Claim (verbatim).** "The optimized parameters also yield Yb valences of 2.803 and 2.924 for the LT and HT phases, respectively, in good agreement with previous experimental reports [39–41]." (p. 3)

**Internal evidence.** The difference, 0.121, matches the quoted δnf ≈ 0.12. No uncertainty or fit criterion is given. A minimal model without multiplets (14-fold degeneracy, band centred on zero, see 05_methods.md) gives 2.85 and 2.92 from the stated parameters for one band convention and 2.54 to 2.98 over others, so it does not check the absolute values.

**Literature.** The paper the XPS spectra come from [29] reports about 2.90 (220–50 K) and 2.74 (30–10 K), a change of 0.16 [C-001]; it is not among the comparisons. [43] quotes 2.96 to 2.83 from bulk probes, a change of 0.13 [C-002]. [39] and [40] were read as abstracts, which give no numbers [C-011, C-012]; [41] could not be read [C-013].

**Strongest reading.** The fitted change in valence agrees with bulk values; absolute values differ from published ones by up to about 0.06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001; C-002
- **Would settle it:** uncertainties on the fitted valences and a stated comparison with [29].
- **Summary:** The change agrees; absolute values differ from the source paper of the spectra, to three unjustified decimals.

### B-03: Abrupt change of 0.15 eV

**Claim (verbatim).** "Both the Yb2+ peak shifts and δXPS exhibit an abrupt change of approximately 0.15 eV around the valence-transition temperature, TV = 42 K" (p. 3)

**Internal evidence.** Read from Fig. 2(b) (±0.003 eV). Between 30 and 50 K the Yb2+ shift goes from −0.145 to −0.046 eV, a step of 0.10 eV; δXPS goes from 6.986 to 6.850 eV, a step of 0.14 eV. The total Yb2+ change from 10 to 220 K is 0.16 eV, but 0.05 eV of it is a gradual change between 50 and 120 K. The Yb3+ position scatters by 0.05 eV among 10, 20 and 30 K (+0.011, +0.059, +0.035), which indicates the size of the point-to-point uncertainty. No error bars. The TV line is drawn near 46 K, not 42 K.

**Alternatives.** A chemical-potential shift: [42] reports Cu 2p and In 3d cores moving to lower binding energy by about 40 and 30 meV below TV [C-003]. This could be part of the Yb2+ shift. A rigid shift cancels in δXPS.

**Standard practice.** Peak-position method, uncertainties and energy referencing (P-2, P-4).

**Strongest reading.** δXPS steps by about 0.14 eV and the Yb2+ position by about 0.10 eV across TV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); C-003
- **Would settle it:** fitted peak positions with uncertainties.
- **Summary:** The Yb2+ step in the figure is about 0.10 eV, not 0.15 eV.

### B-04: First-order nature

**Claim (verbatim).** "demonstrating the first-order nature of the transition" (p. 3)

**Internal evidence.** Fig. 2(b) has one interval, 30 to 50 K, across TV, with no hysteresis measurement. A rapid crossover would look the same at this spacing.

**Literature.** That the transition is first order is established independently [C-011, C-002].

**Strongest reading.** The peak positions change between 30 and 50 K, consistent with the known first-order transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); C-011
- **Would settle it:** fine temperature steps on heating and cooling.
- **Summary:** These points are consistent with, but cannot show, a first-order transition.

### B-05: Peak shift supports nd control of ∆′

**Claim (verbatim).** "the experimentally observed XPS peak shift supports the present picture that the charge-transfer energy is governed by the initial-state 5d electron occupation through Ufd." (p. 3)

**Internal evidence.** The shift is reproduced by changing both ∆′ (0.6 to 0.7 eV) and Vcf (0.275 to 0.24 eV). The paper states that similar XPS changes can be reproduced by Vcf alone, depending on ∆(0) and Ufc (p. 5). In the minimal model of 05_methods.md the Vcf change alone produces about 20–45% of the change in Yb2+–Yb3+ separation, depending on the band convention and how the positions are taken. nd is not measured.

**Literature.** [42] and [43] support a change in conduction states near EF [C-003, C-002], not its size in nd.

**Alternatives.** Hybridization change; different Ufc screening between phases; for the Yb2+ position alone, a chemical-potential shift [C-003], which cancels in δXPS. None is excluded.

**Defence check (Phase 7).** The claim says only "supports", and p. 5 puts ∆′ and Vcf "on an equal footing". But a shift that Vcf alone can also produce, as p. 5 states, does not favour control by nd.

**Standard practice.** A test that separates ∆′ from Vcf and from a chemical-potential shift (P-3, P-8, P-12).

**Strongest reading.** The shift is compatible with a small increase of ∆′ in the HT phase.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3, 5; C-003
- **Would settle it:** a joint fit of both spectra with the parameter correlation shown, and an independent measure of nd.
- **Summary:** The shift has other causes in the paper's own model and does not single out nd.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
