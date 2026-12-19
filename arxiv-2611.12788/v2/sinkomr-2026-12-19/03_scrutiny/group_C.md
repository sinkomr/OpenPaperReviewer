# Group C: Topotactic reduction and composition

### C-01: Single crystallinity preserved after reduction

**Check.** Fig. 2a,b show sharp single-crystal XRD maps of a reduced crystal, and the BSE images of Fig. 2d,f show no domain contrast at the 50 µm scale. The statement "throughout" rests on the crystal(s) shown plus "most samples were additionally confirmed" (p. 4). A study that used H2 from LiAlH4 on the n = 5 analogue reports surface cracks on the annealed crystals [C-001], so crystallinity depends on the route; this CaH2 route is shown here to preserve it for the crystals imaged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sharp XRD maps and BSE images show intact crystals; the number imaged is small.

### C-02: Single-phase I4/mmm powder fit, "free of" higher-oxygen impurities

**Claim (verbatim).** "The reduced phase, nominally La5Ni4O10, is well fitted in the tetragonal space group I4/mmm by PXRD (Fig. 2h; structural details in Table 1), consistent with the single-crystal results and confirming a homogeneous reduced phase free of residual higher-oxygen containing impurities." (p. 3)

**Internal evidence.** Fig. 2h shows a single-phase I4/mmm fit with broad peaks and a visible difference curve around the strongest reflections; no Rwp is given. The same page states that the as-grown crystals contain NiO inclusions that give "ferromagnetic Ni metal impurities" after reduction, so the reduced powder is not free of every impurity. The TGA of the as-grown sample passes an intermediate plateau near O11.47 (Fig. 2j) and SM7 shows that forming-gas reduction gives an O11.5 state, so partially reduced material exists; a few percent of it need not show up as separate PXRD peaks.

**Literature.** For the n = 5 analogue, an independent study reports a small fraction of incompletely deoxygenated phase coexisting with the target in the powder [C-001].

**Alternatives.** A small fraction of partially reduced phase or amorphous Ca-containing residue would be invisible in a broadened PXRD pattern.

**Standard practice.** A "free of" statement needs a stated detection limit, e.g. a refinement with candidate phases added (P-8, P-9).

**Strongest reading.** The reduced crystals are well described by a single tetragonal I4/mmm phase; minority phases below a few percent are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, p. 3 (Ni metal impurities), SM7; C-001
- **Would settle it:** refinement with candidate impurity phases (partially reduced RP, Ni metal, CaO, Ca(OH)2) and a stated detection limit.
- **Summary:** The tetragonal fit is good; "free of" impurities has no stated detection limit.

### C-03: Reduction "essentially to completion", a "fully reduced" La5Ni4O10

**Claim (verbatim).** "these data establish that the reduction proceeds essentially to completion, yielding a fully reduced La5Ni4O10 phase that is already approaching the onset of thermal decomposition." (p. 4)

**Internal evidence.** The evidence is three items. (1) TGA (Fig. 2j): the as-grown sample gives O = 12.89, I recompute 7.5 + (7.6/15.999)/[(100-7.6)/1049.29] = 12.894; the reduced sample gives 9.605, recomputed 9.605. The as-grown value is 0.106 O below the nominal 13 (0.8%); the reduced value is 0.395 O below 10 (4%), about 3.7 times as far from the target. (2) EDX: La5.0(3)Ni3.9(6)O9.5(17), an oxygen uncertainty of ±1.7 (18%) that cannot separate O10 from O11 (the upper edge is 11.2). (3) A tetragonal I4/mmm fit and a smooth c-axis contraction (C-04). From the paper's own oxygen values the Ni valence is (2 × 9.605 - 15)/4 = +1.05 (and +1.00 for 9.5), against the nominal +1.25 that Fig. 4f and the Discussion use. No uncertainty is given on the TGA values, the sample mass and atmosphere are not stated, and the Fig. 2j caption says the TGA is of "reduced single crystals", without their number, mass or batch, so it is not tied to the crystals measured for superconductivity. Fig. 2j plots the reduced curve starting at -4.5 wt%, an offset of the paper's own making.

**Literature.** An independent study of La6Ni5O12 reports TGA oxygen contents of 13.1, 12.7 and 12.2 for samples reduced at 310, 320 and 330 °C, optimum superconductivity at 12.7, above the ideal 12.0, and states that its average content is "likely slightly higher than the intrinsic oxygen content" of the phase [C-001]. If the TGA sample here is representative of the superconducting crystals, the two studies place optimum superconductivity on opposite sides of the ideal oxygen count (this paper: 9.6 for ideal 10; [C-001]: 12.7 for ideal 12), which shows that the oxygen count at optimum is not settled by TGA of bulk samples.

**Alternatives.** The measured value could mean (a) the crystals are over-reduced by about 0.4 O per formula unit, which the paper's own remarks on over-reduction and thermal decomposition would allow; (b) a TGA bias (absorbed species, residual Ca compounds, hydrogen in the lattice from CaH2 reduction, Ni metal already present); or (c) a real stoichiometry of 10 with TGA error. Nothing in the paper selects among these.

**Standard practice.** Oxygen content of the crystals actually measured, with a stated uncertainty and repeat runs, plus an independent valence probe (X-ray absorption, titration) and a check for hydrogen (P-3, P-4, P-28). None is given.

**Strongest reading.** CaH2 reduction removes the apical oxygen of La5Ni4O13 and leaves a tetragonal I4/mmm crystal whose oxygen content, measured by TGA on reduced crystals of unstated number and batch, is 9.6 (EDX 9.5 ± 1.7): within about 5% of La5Ni4O10, with a Ni valence of about +1.05, not demonstrated to be the nominal +1.25.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 4 (9.605), Fig. 2j, p. 3 (EDX); C-001
- **Would settle it:** repeat TGA with uncertainty on crystals from the superconducting batch, plus an independent Ni-valence measurement and a hydrogen analysis.
- **Summary:** The measured oxygen is 9.6, not 10; "fully reduced" and the nominal valence +1.25 are not established.

### C-04: Linear c-axis contraction across n

**Claim (verbatim).** "we find a clear linear reduction trend across the series, where the lower-n members were previously characterized by neutron diffraction" (p. 3)

**Internal evidence.** From the c values printed in Fig. 2c the ratios c_reduced/c_oxidized are 0.947, 0.934, 0.921 and 0.906 for n = 2-5, steps of -0.013, -0.013, -0.015. With the paper's own Table 1 the n = 4 ratio would be 32.752/35.65 = 0.919 (2 a sinβ = 35.65 Å) and, taking the n = 5 oxidized c from Table 1 (43.31 Å), the n = 5 ratio would be 39.53/43.31 = 0.913 instead of 0.906, which breaks the linear step by half. The source of the n = 5 reduced value (39.53 Å) is not stated; the caption credits refs. 25 and 26 for n = 2 and 3 only. The caption also says the trend reveals "full reduction", which a c-axis contraction cannot establish.

**Literature.** Poltavets et al. [25], [26] (C-012, C-013) give the n = 2, 3 structures; their records match, but they were not opened.

**Alternatives.** A smooth trend is also expected for any consistent partial-oxygen-removal series.

**Standard practice.** Lattice parameters should come from the same refinements as Table 1 (P-17).

**Strongest reading.** The c-axis contraction on topotactic reduction grows smoothly with n for n = 2-4; the n = 5 point has no stated source and shifts with the c value used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Table 1
- **Would settle it:** list the source of each c value and use the Table 1 values for n = 4.
- **Summary:** The trend is smooth for n = 2-4; the n = 5 source is unstated and "full reduction" does not follow.

### C-05: EDX stoichiometry

**Check.** The values La5.0(3)Ni3.9(6)O9.5(17) are consistent with O10 as stated, but the oxygen uncertainty (±1.7) is also consistent with O8-O11, so the analysis is nearly uninformative for the oxygen content; it does fix La:Ni at 5:4 within about 15%. The paper itself calls oxygen changes "qualitatively tracked" in the EDX spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated consistency with full reduction is true but has little power.

### C-06: TGA of the as-grown sample

**Check.** Recomputed: 7.5 + (7.6/15.999)/[(100 - 7.6)/1049.29] = 12.894. The decomposition product is 2.5 La2O3 + 4 Ni of molar mass 1049.29 g/mol, which I confirmed from atomic masses (2.5 × 325.81 + 4 × 58.69). Close to the nominal 13. A single measurement without uncertainty; atmosphere and mass are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic reproduces 12.89; one run, no uncertainty.

### C-07: TGA of the reduced sample

**Check.** Recomputed: 7.5 + (3.11/15.999)/[(100 - 3.11)/1049.29] = 9.605. The arithmetic is correct; what the value implies for "full reduction" is judged in C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic reproduces 9.605.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (G-02, G-04, G-06)
- Registry changes made in this phase: none
