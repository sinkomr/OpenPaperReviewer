# Group C: Effective model and comparison with transport

### C-01: Coupling 25 times smaller than direct stacking

**Check.** The reference value for directly stacked TBG is the Bistritzer-MacDonald tunnelling amplitude "of an AB stacked bilayer we set w ≈ 110 meV" [C-006]. With |γ̃| = 5 meV the ratio is 110/5 = 22; with the range of |γ̃| = 3.2-6.0 meV from C-02 it is 18-34. The paper's "25" and the introduction's "an order of magnitude weaker" (p. 2) are the same statement at two precisions. Eq. (1) and its derivation are in Supplementary Note 2 (not available), so the "25" is checked here only through the arithmetic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 110 meV against 3-6 meV gives a ratio of 18-34, containing 25.

### C-02: γ̃ ≈ -5 meV and the 4:1 ratio

**Claim (verbatim).** "The resulting effective hopping parameter coupling the outer layers is estimated (see Supplementary Note 2) as ... ≈ −5 meV, ... tunneling process through the virtual intermediate conduction/valence band states in the spacer layer is about 4 times larger than the direct tunneling contribution." (p. 5)

**Internal evidence.** Eq. (1): γ̃ = (1/3)[−2γ1(γ3−γ4)/(3γ0) + (γ2/2+γ5/2)/2]. The inputs are not given in the main text. Recomputed with the graphite parameters tabulated in [42] (Table I): v = 1.02×10^6 m/s, γ1 = 0.39 eV, γ5 = 0.038 eV, v3 = 1.02×10^5 m/s, and, for the two parameter sets of that table, γ2 = −0.020 eV and v4 = 1.43×10^4 m/s (Dresselhaus) or γ2 = −0.017 eV and v4 = 2.27×10^4 m/s (Yin), using γ3/γ0 = v3/v and γ4/γ0 = v4/v:

- virtual term −2γ1(v3−v4)/(3v) = −22.4 meV (Dresselhaus), −20.2 meV (Yin);
- direct term (γ2/2+γ5/2)/2 = +4.5 meV, +5.3 meV;
- γ̃ = (virtual + direct)/3 = −5.9 meV (Dresselhaus), −5.0 meV (Yin);
- virtual/direct = 5.0, 3.9.

Eq. (1) as printed therefore gives −5.0 to −5.9 meV with the tabulated inputs, with a virtual-to-direct ratio of 3.9-5.0 ("about 4"). The text defines the direct term as "the average of these parameters, as ½(γ2+γ5)"; Eq. (1) contains ¼(γ2+γ5). With the factor ½ the result is −4.4 meV (Dresselhaus) and −3.2 meV (Yin). The sentence and the equation disagree by a factor of 2 in a term that is 20-30 % of the sum, which moves γ̃ by about 25 %. The result is robust to ±30 % in the poorly known γ3, γ4, γ2, γ5 only to within the same range.

**Literature.** [42] tabulates the inputs; [42] is the source of the twisted-interface Hamiltonian; its trilayer example is a monolayer twisted on a Bernal bilayer (Fig. 4), not a spacer rotated by 20°-30° [C-004]. [30] was not opened. The approach (adiabatic elimination of the spacer, validity δK ≪ ΔK, ħvΔK ≫ γ1/3) can be checked on its own terms: for a 25° spacer ħvΔK ≈ 4.9 eV ≫ 0.13 eV; the Dirac approximation is not accurate at that energy, which is why the derivation is in the unavailable Note 2.

**Alternatives.** Not a measured quantity; the alternative is the sensitivity to inputs, given above.

**Standard practice.** Tabulated inputs and an error range (P-3, P-4, P-26): the inputs are given in the cited paper but not in this one, and no range is given.

**Strongest reading.** The value −5 meV follows from Eq. (1) with standard graphite parameters, within about ±30 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p. 5; C-004
- **Summary:** Eq. (1) with the inputs of [42] gives −5.0 to −5.9 meV and a ratio of 3.9-5.0; the text and Eq. (1) differ by a factor 2 in the direct term.

### C-03: Magic angle near 0.04°

**Check.** Recomputed with ħvδK = ħv(4π/3a)θ = 35 meV at 0.18° (v = 10^6 m/s), i.e. 196 meV per degree, and the Bistritzer-MacDonald first magic value α = w/ħvδK ≈ 0.59 [C-006]: θ = 5 meV/(0.59 × 196 meV/°) = 0.043°, and 0.028°-0.052° for |γ̃| = 3.2-6.0 meV. ED4a shows the minimum at 0.04°. The estimate is the Bistritzer-MacDonald scaling, with the paper's own effective model supplying ED4a. The stated 0.04° agrees within the spread. ED4a also shows v_F ≈ 9.5×10^5 m/s at 0.18° (read from plot, ±0.5×10^5): the Dirac cones are nearly unchanged, as stated on p. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** scaling from 110 meV and −5 meV gives 0.043°, consistent with ED4a.

### C-04: Simulated maps reproduce the main features

**Claim (verbatim).** "The simulated DoS and Hall maps reproduce the main experimentally observed features well, including the rhombus-shaped region with vertical lines, multiple Hall-sign reversals, and the stripes at large D." (p. 5)

**Internal evidence.** Compare Fig. 2a-b with Fig. 2c and ED4b. The theory shows a central rhombus, a bright ridge at negative n curving with D, and stripes at large |D|; the data show the same topology. Differences visible in the figures: (a) the strongest ridge at D = 0 lies at n ≈ −0.57 ± 0.1 ×10^11 cm^-2 in 2c and at ≈ −0.3 ± 0.15 ×10^11 cm^-2 in 2a (read from plot), an offset of about 0.3×10^11 cm^-2, 40 % of the moiré full-filling density 4/S = 7.5×10^10 cm^-2; (b) the theory shows sharp lines where the data are broad; (c) ED1d,e record a resistance peak "not consistent with a single-particle picture". The dashed guide lines were drawn by the authors on the data, and their placement was not described (P-7). The model's inputs apart from θ (electrostatic capacitances, τsp/τm = 0.3, disorder) are in the supplement. The maps are compared by eye.

**Literature.** none needed.

**Alternatives.** A different assignment of the same topology: three decoupled layers plus a smooth density-dependent screening could also give a rhombus around n = 0 (ED4d shows an hourglass of that kind), so the question is whether the lines beyond ED4d are matched. ED4e,f show the lines appear when hybridization and umklapp are added, and they match features at the positions drawn.

**Standard practice.** A quantitative overlay or a table of ridge positions against the model for each D, with the number of free parameters (P-23, P-27). Not given.

**Strongest reading.** The calculation reproduces the topology and the approximate positions of the main features in Fig. 2 and ED4; position offsets of order 0.3×10^11 cm^-2 and the unexplained peak of ED1 remain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c, ED1d,e, ED4
- **Would settle it:** an overlay of calculated and measured ridge positions with the fitted and fixed parameters listed.
- **Summary:** topology and approximate positions match by eye; offsets and one unexplained peak are noted.

### C-05: Hybridization against umklapp features

**Claim (verbatim).** "Moreover, we also identify what features of the bandstructure are determined by momentum-conserved tunneling between the layers (like in G/hBN/G tunneling devices in Ref.25), and the features truly originating from moiré superlattice minibands related to umklapp processes"

**Internal evidence.** The assignment is made by comparison of ED4d (electrostatics), ED4e (toy model with only the j = 0 term), ED4f (full model) and by the colouring of dashed lines (cyan/black for hybridization; magenta/white for umklapp) on Fig. 2a-c and ED1d,e. In ED4e,f the map changes by adding the terms, which shows what each term does in the calculation. That the lines drawn on the measured maps with the umklapp label are what the umklapp term produces rests on the same visual match as C-04. The calculation with the j = 0 term is a legitimate toy model [25].

**Literature.** [25] studies momentum-conserving tunnelling in G/hBN/G; the comparison is by analogy and has not been opened.

**Alternatives.** The lines could be matched by other combinations of parameters; no fit residual is shown.

**Standard practice.** Quantitative overlays (P-27).

**Strongest reading.** Within the model, features can be separated into those with and without umklapp, and the measured maps contain structure at the positions where the model puts the umklapp features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c, ED1d,e, ED4d-f
- **Would settle it:** a measured quantity that depends on the umklapp terms alone, such as a dependence of the feature positions on θ across devices of known angle.
- **Summary:** separation is clear in the model; its identification in the data is by visual match only.

### C-06: "Nearly ideal agreement"

**Claim (verbatim).** "our theoretical model, which does not include lattice-reconstruction effects, shows nearly ideal agreement with the measurements presented in Figs. 2, 3." (p. 7)

**Internal evidence.** The evidence for the comparison is C-04, C-05 and Fig. 3 (which is compared with Fig. 2f, a map of the quantity h, which is not measured). "Nearly ideal" is a stronger statement than the paper's own "reproduce the main experimentally observed features well" (p. 5) and than the captions of ED1, which note a measured peak "not consistent with a single-particle picture". No measure of agreement is given, and the number of adjustable inputs apart from θ is not stated. The model has no disorder or lattice relaxation, and the theory lines are narrower than the data.

**Literature.** none needed.

**Alternatives.** Speculation (assumption: relaxation would change feature positions by less than the offsets already seen between model and data; sensitivity: the conclusion fails if relaxation shifts them by more): a rigid-lattice model can match transport topology while relaxation, if present, is invisible at the level of agreement shown. The paper does not compute a relaxed spectrum for this structure and compare.

**Standard practice.** To test for relaxation, compare rigid and relaxed models against the same data (P-28).

**Strongest reading.** Qualitative agreement of topology and approximate feature positions; no statement about the size of any residual.

**Defence pass (Phase 7).** The authors' strongest reply is that "nearly ideal" describes a model with only θ and a few electrostatic inputs reproducing the rhombus, the Hall-sign reversals and the stripes (p. 5, "reproduce the main experimentally observed features well"; p. 6, "many of these reproduce the details of the experimentally observed maps"), and that the paper itself says the suppression of reconstruction is "inferred indirectly from electronic-transport measurements" (p. 8). The first part is C-04's evidence (Minor); the second is the paper's stated limitation, and the consequence for relaxation is carried by E-01 (Major), not by this wording. After the wording is softened to "qualitative", the model-data conclusions of Figs. 2-3 stand as written. Severity lowered from Major to Minor; the offsets (about 0.3×10^11 cm^-2 at D = 0, re-read on Fig. 2a and 2c) and the unexplained ED1 peak remain as the basis of the caveat.

- **Headline:** no; the claim supports E-01, whose severity follows the headline rule on its own
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, ED1d,e, ED4; p. 5 text
- **Would settle it:** a table of feature positions, measured and calculated with and without a relaxation field, with the list of inputs that were adjusted.
- **Summary:** agreement is qualitative; "nearly ideal" is not demonstrated; the relaxation inference is rated in E-01.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-06
- Registry changes made in this phase: none
