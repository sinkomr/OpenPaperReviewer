# Group A: Synthesis, purity and reproducibility

### A-01: Reaction time cut by three orders of magnitude

**Check.** 17 d = 24480 min; 24480/12 = 2.0e3, so about three orders of magnitude follows. The 17-day figure is taken from Ref. [25], whose full text was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Methods p. 20
- **Summary:** The ratio follows from the stated durations.

### A-02: Reproducibility across independent samples

**Claim (verbatim).** "MASS provides a highly reproducible synthesis route to polycrystalline ZnV2 O4 , with reproducibility of both the diffraction and magnetic susceptibility data demonstrated across independently prepared samples" (p. 4)

**Internal evidence.** Figs. S1 and S2 show three samples made by the optimised recipe (excess ZnO, inert gas), not the recipe of the sample that carries every structural, AC and neutron result (Methods p. 20). Fig. S1 is laboratory XRD with no low-temperature series. Fig. S2 shows a common cusp at 11 K (3.05-3.2 memu/mol-V), so that feature does reproduce. Magnitudes are about 1.5 times those in Fig. 2a at 100 K and the 40 K maximum of Fig. 2a is absent (claim A-05).

**Literature.** No outside source is needed.

**Alternatives.** Agreement among optimised samples does not test batch variation of the low-temperature structure or dynamics. The serial 400 mg batches of the main sample were pooled.

**Authors' strongest reply.** The claim names diffraction and susceptibility data across independent samples, and Figs. S1 and S2 show exactly that for three samples; Methods p. 20 also states that the serial batches of the main recipe agreed by laboratory XRD and susceptibility (data not shown). This answers the claim at the level of synthesis reproducibility. It does not cover low-temperature structure or dynamics, which is judged under F-01.

**Standard practice.** A reproducibility claim for a structural ground state normally shows low-temperature diffraction on at least a second independent batch (P-14). This was not done. (P-3, P-14)

**Strongest reading.** Three optimised MASS samples reproduce a susceptibility cusp near 11 K and are single-phase spinel by laboratory XRD at the temperature of that measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 20; Figs. S1, S2
- **Would settle it:** Variable-temperature diffraction (4-60 K) and AC susceptibility on two or more independently made batches.
- **Summary:** Shown for the optimised recipe by laboratory XRD and susceptibility; low-temperature structure and the 40 K feature are not covered.

### A-03: VO2 impurity fraction

**Check.** The second phase is part of the joint refinement of Fig. S3 (space group C2/m, Methods p. 21). The quoted 0.06 wt % is a statistical e.s.d. only. 9.3 wt % VO2 means about 12.5 % of all V is outside the spinel (y/x = 0.093 x 231.3 / (0.907 x 82.9) = 0.29 mol VO2 per mol spinel).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. S3
- **Summary:** Refined value; the uncertainty is statistical only.

### A-04: VO2 cannot cause the low-temperature behaviour

**Claim (verbatim).** "Monoclinic VO2 undergoes a metal–insulator transition (MIT) at T = 300 K between a paramagnetic metallic phase above the MIT and a non-magnetic insulating phase below it [60], ruling out the possibility that this impurity is responsible for the distinct low-temperature magnetic behaviour discussed below" (p. 6)

**Internal evidence.** The only evidence offered is the citation. The refined space group C2/m and the title of Ref. [60] identify the impurity as the VO2(B) polymorph, not the dimerised M1 phase usually meant by monoclinic VO2.

**Literature.** Ref. [60] was not opened (publisher refused access) [C-006]. Its title, which names V4+-V4+ pairing, does not say whether all V4+ ions pair; nothing about its content is relied on.

**Alternatives.** As an illustration only (the unpaired share is assumed, not taken from a source): with about 12.5 % of V in VO2 and half of it unpaired, a free-spin Curie term per total V would be 0.375 x 0.0625 / T emu/mol, about 2e-3 emu/mol at 10 K, comparable to the measured χm (assumes fully paramagnetic spins, an upper bound). No Curie tail is visible in Fig. 2a, which argues against free spins but not against interacting ones.

**Standard practice.** A direct test is a sample without the impurity measured in the same way (P-8). Fig. S2 does this for DC χ only: the cusp survives, the 40 K maximum does not. (P-8)

**Authors' strongest reply.** The sentence goes on: phase-pure samples (Fig. S2, p. 37) keep the 11 K cusp and show no transition anomaly, so the impurity cannot be what makes the behaviour differ from furnace samples. This is accepted for those two features and raises the verdict from Unsupported. It does not reach the 40 K maximum, the AC χ'' or the neutron response, all measured only with VO2 present.

**Strongest reading.** VO2 is not the origin of the 11 K cusp (Fig. S2). The stated non-magnetic character, and exclusion of an effect on other features, are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Methods p. 21, Fig. S2; C-006
- **Would settle it:** INS and AC susceptibility on a VO2-free batch, or a measurement on the VO2(B) fraction alone.
- **Summary:** VO2 does not cause the 11 K cusp; exclusion for other features rests on an unopened source, and the 40 K maximum is absent without VO2.

### A-05: Optimisation leaves susceptibility unchanged

**Claim (verbatim).** "optimisation of the MASS synthesis procedure subsequently reduced the VO2 impurity phase to below the limit of detection by laboratory powder X-ray diffraction without significantly altering either the magnetic susceptibility or structural properties" (p. 6)

**Internal evidence.** Fig. S2 against Fig. 2a, both 1 mT: at 100 K about 1.85-1.9 against 1.25 memu/mol-V (±0.05); at the cusp 3.05-3.2 against 1.8. Fig. 2a has a broad maximum near 45 K; all three optimised curves fall monotonically from 11 K to 100 K, with at most slight slope changes. The SI text and caption state that the broader feature at 40 K is present, which the plotted curves do not show. Structure of the optimised samples is checked only by laboratory XRD (Fig. S1).

**Literature.** No outside source is needed.

**Alternatives.** The SI offers mass normalisation and field sensitivity for the magnitude. Mass normalisation accounts for about 10 %, not 50 %, and neither explains a change of curve shape.

**Standard practice.** An unchanged-property claim normally overlays old and new data on one axis (P-5). (P-3, P-5)

**Strongest reading.** The 11 K cusp is retained after the impurity is reduced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a (p. 11) against Fig. S2 (p. 37); SI pp. 35-36
- **Would settle it:** Overlay of ZFC χm for the original and optimised samples measured in one session with the same field nulling, plus low-temperature XRD of an optimised sample.
- **Summary:** Magnitude changes by about 50 % and the broad 40 K maximum is not seen in the optimised samples.

### A-06: No VO2 contribution visible in χm

**Claim (verbatim).** "no contribution from the minor VO2 impurity phase is observed in the χm (T ) data in Fig. 2a" (p. 9)

**Internal evidence.** One curve from the impure sample cannot separate the phases. Comparing Fig. 2a with Fig. S2, the maximum near 45 K is present with VO2 and absent without it, so a contribution tied to the original recipe cannot be excluded and is the simplest reading.

**Literature.** Depends on Ref. [60] [C-006], not opened.

**Alternatives.** The difference could also come from Zn content (up to 10 % excess added), atmosphere or field nulling. None is tested.

**Standard practice.** Needs the control measurement named in P-7/P-8. (P-8)

**Strongest reading.** No step at the VO2 transition temperature is visible in Fig. 2a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. S2
- **Would settle it:** χm of the same batch before and after removing VO2, or of a phase-pure batch under identical conditions.
- **Summary:** The data cannot show absence of an impurity contribution, and the impurity-free samples differ.

### A-07: Larger faceted crystallites than furnace sample

**Check.** Fig. S4 shows the contrast by eye and Fig. S5 gives 1.21(44) against 0.88(40) µm. One sample of each, so 'typical' rests on one furnace sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S4, S5
- **Summary:** Visible in the one pair of samples imaged.

### A-08: Optimised sample has comparable particle sizes

**Claim (verbatim).** "The optimised MASS-produced sample also exhibits a comparable particle size distribution" (SI p. 42)

**Internal evidence.** Fig. S5 gives 1.91(86) µm for the optimised sample against 1.21(44) µm: a mean 58 % larger and a width about twice. That difference exceeds the MASS-furnace difference (0.33 µm) that the main text describes as clear.

**Literature.** No outside source is needed.

**Alternatives.** Counting noise cannot explain it with 200-300 particles per sample.

**Standard practice.** Comparison should use the same criterion as for the furnace sample. (P-3, P-5)

**Strongest reading.** Both MASS samples contain micrometre-scale particles.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5 (p. 43)
- **Would settle it:** State the difference, or show distributions from further optimised batches.
- **Summary:** The paper's own means differ by 58 %.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
