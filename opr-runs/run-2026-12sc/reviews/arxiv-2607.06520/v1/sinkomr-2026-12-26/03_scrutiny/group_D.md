# Group D: Level model and mechanism

### D-01: Small intrinsic spin-orbit splitting

**Check.** Resonance on monolayer graphene gives 42.2 µeV [C-004]; bilayer quantum-dot spectroscopy gives about 60 µeV and quotes earlier values of 40–80 µeV for graphene and bilayer graphene [C-005]. Both are small. Hexalayer values are not measured by these sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004; C-005
- **Summary:** Measured intrinsic splittings in graphene and bilayer graphene are tens of µeV.

### D-02: Calculated orbital moments

**Check.** Neither the calculation nor its parameters are supplied (P-1). The order of magnitude is in line with quarter-metal moments of 3 to 9.5 µB per electron imaged in pentalayer graphene [C-003].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Methods and Extended Data Fig. 8.
- **Summary:** The calculation is not in the PDF.

### D-03: Support claimed from SQUID imaging

**Claim (verbatim).** "This is also compatible with recent scanning SQUID measurements on rhombohedral multilayer graphene39,40, which report a small but finite magnetic response in the superconducting regime with a value of approximately μB per carrier." (p. 11)

**Internal evidence.** The sentence follows the calculated "few µB" orbital moments and offers the SQUID value as compatible with them.

**Literature.** Ref. 40 (tetralayer) finds magnetization indistinguishable from 1 µB per carrier across the superconducting regime, consistent with a vanishing orbital part; the moment comes from spin locked to valley [C-002]. Ref. 39 gives 9.5 and about 3 µB per electron for pentalayer quarter metals; no 1 µB superconducting value was found in its text [C-003].

**Alternatives.** Orbital moments depend on layer number, n and D, so hexalayer values may differ from both. The authors could reply that a small orbital part suits the Fig. 4b regime; it would have to be small but not zero (g_orb ≈ 0.45–0.96, see D-04).

**Standard practice.** Compare the same quantity (orbital moment) under matched conditions (P-12).

**Strongest reading.** A finite total moment of order µB per carrier is reported in a tetralayer superconducting regime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** The orbital part of the moment per carrier in this hexalayer at SCH's n and D.
- **Summary:** Ref. 40 does report about 1 µB per carrier, but reads it as spin with a vanishing orbital part, which does not support sizeable orbital moments.

### D-04: The mechanism as interpreted

**Claim (verbatim).** "We interpret the parent-state switching as arising from competition between a Kane-Mele like spin-valley splitting9 and magnetic-field coupling to spin-valley-dependent magnetic moments." (Abstract)

**Internal evidence.** With E = −(λ_I/2)τs − τ g_orb µB H + s g_s µB H, and g_s = 1 for a g = 2 electron with s = ±1 (the paper does not state the value), a valley switch needs 0 < g_orb < 1 (Fig. 4b) and occurs at H* = λ_I/(2 g_orb µB). Using λ_I = 42–80 µeV [C-004, C-005] and H* = 0.72–0.80 T gives g_orb ≈ 0.45–0.96. With g_orb = 3 the same formula needs λ_I ≈ 280 µeV, and the model then switches spin, not valley.

**Literature.** Quarter-metal moments of 3–9.5 µB per electron (pentalayer) [C-003]; vanishing orbital part (tetralayer) [C-002].

**Alternatives.** Interaction-enhanced or density-dependent orbital magnetization, or a change of Fermi-surface topology with field; the paper names these and does not test them.

**Standard practice.** Independent values of λ_I and g_orb (P-12); tilted-field data would separate spin from orbital terms.

**Strongest reading.** The model is a possible account if the net orbital moment at this n and D is small and positive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; paper: p. 11; C-004
- **Would settle it:** H* against tilt angle and in-plane field, with an independent orbital moment.
- **Summary:** A splitting-plus-Zeeman model can give a valley switch only for a net orbital g below the spin value, which is not shown and conflicts with the quoted calculations.

### D-05: Switching field

**Check.** 2 × 57.88 µeV/T × 0.8 T = 92.6 µeV per unit g_orb. With the onset read from Fig. 2a (0.72 T) it would be 83 µeV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 2 × 57.9 µeV/T × 0.8 T = 92.6 µeV per unit g_orb.

### D-06: Scenario b favoured

**Claim (verbatim).** "Our elevated-temperature anomalous Hall measurements reveal a sign reversal across the SC1–SCH parent-state boundary, favoring the scenario (Fig. 4b) in which SC1 and SCH originate from opposite valley-polarized parent states" (p. 11)

**Internal evidence.** Fig. 4 caption: valley switching occurs "if 0 < g_orb < g_s"; g_orb > g_s gives a spin switch (Fig. 4a). In the paper's formula g_s = 1 for an ordinary electron spin. Page 11 then states orbital moments "of the order of a few µB", i.e. g_orb of a few, the regime of Fig. 4a. The Hall sign favours a valley change over a spin-only change, which is what the sentence says, but the quoted parameters put the model in the other regime.

**Literature.** Moments above 1 µB in pentalayer quarter metals [C-003].

**Alternatives.** The net many-body moment may be much smaller than the calculated one [C-002]; then the text's calculation is not the relevant input.

**Standard practice.** State the g_orb used and show it satisfies the regime chosen (P-12).

**Strongest reading.** The Hall data, as far as C-10 holds, favour a valley change over a spin-only change; they do not show that the model in the regime of Fig. 4b applies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 caption; paper: p. 11
- **Would settle it:** A calculated g_orb at SCH's n and D, with sign, inserted in the model.
- **Summary:** The Hall sign favours a valley change, but Fig. 4b needs g_orb below g_s = 1 while the text quotes orbital moments of a few µB.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
