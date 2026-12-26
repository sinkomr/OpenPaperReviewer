# Group F: Calculations

### F-01: Model B wider than A at low loading

**Check.** Fig. 5d: A − B is −0.88 Å at 9 and −1.12 Å at 17 solvent molecules, and positive from 19 upward. The statement matches the computed points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** As plotted.

### F-02: Bicarbonate favours water intercalation

**Claim (verbatim).** "First-principles calculations reveal that bicarbonate ... favor water-intercalation" (abstract)

**Internal evidence.** Model B replaces one water by H+ and HCO3−, so it does not isolate bicarbonate. B is wider than A only at 9 and 17 solvent molecules and narrower at 21–25. No water uptake energy or chemical potential is computed; a spacing at fixed water number is not a tendency to take up water. The proposed enhancement of Na solvation is not analysed (no coordination numbers).

**Literature.** None needed.

**Alternatives.** Configuration sampling: each point appears to be a single relaxed structure, and the spacing trend is not smooth. Dispersion corrections are not mentioned (P-12).

**Standard practice.** Intercalation free energies or swelling pressure against water content, over several configurations.

**Strongest reading.** In these cells the H+/HCO3− pair gives a wider spacing than water alone at low loading.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b,d
- **Would settle it:** intercalation energies with bicarbonate alone, averaged over sampled configurations.
- **Summary:** The effect is for the ion pair, only at low loading, and is a spacing rather than an uptake energy.

### F-03: Aqueous CO2 favours water intercalation

**Claim (verbatim).** "First-principles calculations reveal that ... aqueous CO2 favor water-intercalation" (abstract)

**Internal evidence.** None of models A, B or C contains a CO2 molecule (Fig. 5a–c and caption). Model C contains neutral carbonic acid, H2CO3. Dissolved CO2 and H2CO3 are often lumped together in water chemistry, but in a molecular model they are different species, differing in polarity and hydrogen bonding; H2CO3 is which is a small minority of dissolved CO2 in water (hydration constant about 1.7 × 10^-3, recollection).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** The named species must be in the model (P-12).

**Strongest reading.** Model C (carbonic acid) is as wide as or wider than the water-only model at the six loadings (C − A from about 0 to 1.45 Å).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a–d
- **Would settle it:** the same calculation with molecular CO2 in the interlayer.
- **Summary:** No model contains CO2; only carbonic acid was computed.

### F-04: Adsorbed protons screen repulsion

**Claim (verbatim).** "First-principles calculations reveal that ... adsorbed protons screen electrostatic repulsion." (abstract)

**Internal evidence.** At 21–25 solvent molecules B is narrower than A by 0.5–1.2 Å; ΔΔV is 0.57 V at 9 and 0.63 V at 21 (Fig. 5e,f). Protonating a surface oxygen does lower the layer's net negative charge by construction. But B differs from A by a proton and a bicarbonate ion, so the potential difference is not the proton's alone. At 9 and 17 molecules B is wider than A by about 1 Å. The cells have one H+ per 8 to 24 waters, about 2–7 mol/L (55.5/24 to 55.5/8). Water saturated with CO2 at 1 atm has about (4.5 × 10^-7 × 0.034)^½ ≈ 1.2 × 10^-4 mol/L (textbook constants, recollection). Exchange can concentrate H+ in the clay, but an estimate with exchange capacity 0.8 meq/g (assumed), 176 g clay per litre, selectivity near 1 gives x³ = X·Ka·[CO2] = 0.14 × 4.5 × 10^-7 × 0.034, x ≈ 1.3 mmol/L, about 1 % of exchange sites. The hydrated interlayer of the model holds one H+ for its one Na+, a far higher share.

**Literature.** Charge screening by protonation is standard chemistry.

**Alternatives.** Na+ replacement by Ca2+ from calcite would also reduce swelling (G-02).

**Standard practice.** Separate proton and anion effects; realistic coverage; sampling (P-12).

**Strongest reading.** A surface proton lowers the layer charge, and in model cells with one proton per cation the spacing is smaller at high water content.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d–f
- **Would settle it:** measured interlayer H+ uptake and pH, and calculations at that coverage.
- **Summary:** Screening appears in a model with a proton coverage far above that expected in CO2 water, and only at high loading.

### F-05: ΔΔV shows protons suppress further expansion

**Claim (verbatim).** "Proton adsorption in model B therefore partially neutralizes the negative clay surface, weakens the interfacial electric field and suppresses further interlayer expansion." (p. 9)

**Internal evidence.** ΔΔV is similar at 9 H2O (0.57 V) and 21 H2O (0.63 V), yet the spacing difference has opposite signs at these loadings (Fig. 5d). The paper's answer (p. 9) is that at low loading bicarbonate's solvation of Na+ outweighs the screening; that is not analysed, and B differs from A by both ions. The potential difference therefore does not by itself show how much the proton suppresses expansion. It comes from one 7 ps trajectory per model, with no equilibration period or uncertainty stated, and depends on a chosen z-window and smoothing.

**Literature.** None needed.

**Alternatives.** Bicarbonate's own charge and position; differing interface positions, which the caption notes.

**Standard practice.** Error from independent trajectories; window sensitivity (P-4).

**Strongest reading.** The averaged potential differs by about 0.6 V between the two compositions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d–f, p. 15
- **Would settle it:** disjoining pressure or free energy against spacing for both compositions.
- **Summary:** A similar ΔΔV accompanies both wider and narrower spacing.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-03, F-04
- Registry changes made in this phase: none
