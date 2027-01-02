# Group B: Stability

### B-01: pristine LFSO on the hull

**Check.** Table S3 gives −22.164 meV/atom, matching the text's 22; methods describe the SCAN re-relaxation of Materials Project entries.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Tabulated value matches; computation is standard.

### B-02: charged LFSO at 40 meV/atom

**Check.** Stated only in the text; charged LFSO and charged LFVO (81) are missing from Table S3 and their reference compositions are not given. 40 is below LFVO's 64. Metastability by hull distance has known limits [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible computed value, not tabulated.

### B-03: LFSO stability is due to the Sb-O bonding

**Claim (verbatim).** "we conclude that the stability of LFSO is related to the specific properties of Sb, and in particular, its bonding network with O." (Sec. II.B)

**Internal evidence.** The step rests on LFSO (−22) against LFVO (+64) meV/atom, and charged 40 against 81. Changing Sb to V changes much besides the deep state: ionic size, preferred coordination, d-state energies, and the competing phases on the hull, which belong to a different chemical system. Across the paper's own substitutes, bond strength and hull energy do not track. From Tables S1 and S3, in order of |iCOHP|: As 6.21 eV (+43.5), Ge 5.61 (+3.8), Sb 5.42 (−22.2), Sn 4.78 (+4.7), Bi 4.45 (+41.8), Pb 4.17 (+68.2). The strongest bond is fourth in stability. The rank correlation of bond strength with stability is 0.37 for six points, not distinguishable from none.

**Defence.** Sec. II.D: the substitutes are "all more stable than LFVO". Table S3 bears this out except for Pb (D-04), but compositions and hulls differ, V is still the only d-block case, and the ranking within p-block does not follow bond strength.

**Literature.** No opened source establishes that this bond sets the hull energy. The 2026 study the paper builds on attributes stabilization of the charged state to cation ordering and a templated phase transition (abstract) [C-002].

**Alternatives.** (1) V5+ favours other coordination environments than a regular octahedron (recollection, not checked). (2) Size mismatch: substitutes are relaxed from the LFSO cell; the paper itself says results depend on bond lengths. (3) Cation ordering [C-002]. None is excluded.

**Standard practice.** A causal claim needs a comparison that changes the bond while holding the rest fixed, or a decomposition of the energy (P-7, P-8). One d-block comparator is not enough.

**Strongest reading.** In SCAN, LFSO is lower relative to its competing phases than LFVO is relative to its own, and LFSO has a deep Sb-O state. That the second causes the first is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II.B, Tables S1, S3; C-002
- **Would settle it:** a series at fixed structure and comparable ionic radius showing that hull or delithiation energetics follow an independent measure of the bond, with other d0 and p-block cations.
- **Summary:** One confounded comparison; the paper's own substitutes show no clear link between bond strength and stability.

### B-04: contributes to high-voltage reversibility

**Claim (verbatim).** "we present an orbital-mediated Sb-O covalent bonding network in LFSO, which contributes to its unique high-voltage reversibility." (Sec. III)

**Internal evidence.** Shown: the Sb-O state, iCOHP and bond length survive delithiation in one computed charged cell, and Sb EXAFS first shell changes little. A bond that does not change is compatible with helping or with being a bystander. No calculation or measurement compares reversibility with and without the state: no O-vacancy or dimer formation energies, no migration barriers, no voltage profile, no electrochemistry.

**Literature.** [C-002] reports the reversibility and relates it to cation ordering. An earlier study of the same compound reports oxygen release and limited reversibility at deeper charge [C-001], so the presence of Sb-O bonding does not by itself guarantee reversibility.

**Alternatives.** Cation ordering and the phase transition; negative-charge-transfer Fe-O states; a limited voltage window.

**Standard practice.** A counterfactual on a reversibility-relevant quantity (P-8, P-9, P-10).

**Strongest reading.** Sb-O bonding is preserved on delithiation to two Li removed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Secs. II.B, III; C-001; C-002
- **Would settle it:** oxygen-vacancy and O-O dimer formation energies of charged LFSO against a substituted cell lacking the state.
- **Summary:** Persistence of a bond is shown; no result links it to reversibility.

### B-05: computed Sb-O length unchanged

**Check.** Table S1: 1.988 to 1.986 Å, while Fe-O goes 2.029 to 1.843 Å.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Tabulated values agree with the statement.

### B-06: Sb EXAFS shows no change

**Claim (verbatim).** "Sb shows negligible edge shift and no change to the Sb-O bond length (Supp. Fig. S3)." (Sec. II.B)

**Internal evidence.** Fig. S3a shows no visible edge shift. In Fig. S3c the first-shell transform peak sits at about 1.42 Å in both states (reading ±0.03 Å). No fit, bond length or uncertainty is reported, and the measurement is not described in the methods at all. The second shell changes (about 2.6 to 2.45 Å), so "environment is preserved" holds for the first shell only.

**Alternatives.** A small change in distance or in disorder within the transform's resolution.

**Standard practice.** Shell fits with uncertainties (P-17) [C-013]; sample and acquisition details (P-11, P-14).

**Strongest reading.** No first-shell change is visible at the level of a few hundredths of an ångström.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3, Sec. S1; C-013
- **Would settle it:** first-shell fits with uncertainties and the measurement description.
- **Summary:** Visually unchanged first shell; no fit and no methods for the measurement.

### B-07: average O-O distance shows no dimers

**Claim (verbatim).** "the simulated O-O distance does not greatly contract upon charging, going from an average of 2.861 Å to 2.748 Å. ... and signifies a lack of oxygen dimerization" (Sec. II.B)

**Internal evidence.** The number is a mean over O-O pairs. One short pair among many at 2.8 Å hardly moves a mean: with, say, 30 pairs, a single pair at 1.4 Å lowers it by about 0.05 Å, less than the 0.11 Å change reported. The number of pairs and the minimum distance are not given. The mean iCOHP is more telling: it changes by only 0.008 eV per bond (−0.076 to −0.084). One new O-O bond even of 2 eV would shift it that much only if averaged over more than 200 pairs, and one as strong as Sb-O (5.4 eV), over more than 600. With Fig. 2b, this argues against a short bonded pair in this cell, unless other pairs weakened in compensation. A static relaxation from an undimerized start also need not find a dimerized minimum.

**Literature.** Ref. [20] reports no oxygen dimers from spectroscopy [C-002]; an earlier study reports peroxo/superoxo species in this compound [C-001].

**Alternatives.** Isolated dimers; long peroxo-like pairs near 2.5 Å [C-004].

**Standard practice.** Minimum O-O distance, per-pair histogram, trial dimerized starting structures (P-19).

**Strongest reading.** The one relaxed charged cell shows no sign of a bonded O-O pair; that dimerized configurations are unfavourable, in the cell or the material, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1, Fig. 2b; C-001
- **Would settle it:** minimum O-O distance and relaxations started from dimerized geometries.
- **Summary:** Mean iCOHP argues against dimers in the relaxed cell; no minimum distance or dimerized trial structures are given.

### B-08: dimer bond-length range

**Claim (verbatim).** "oxygen dimerization, which typically occurs between 1.2 Å and 1.6 Å in Li-rich cathode materials" (Sec. II.B)

**Literature.** Ref. [16] gives 1.45 to 1.22 Å from calculations on Li2MnO3 [C-005]. Ref. [13] reports peroxo-like dimers in a Li2IrO3 model compound [C-003]; a later paper describes those as about 2.5 Å, and as not being oxidized oxygen [C-004].

**Strongest reading.** Short oxidized O-O species have lengths in this range; longer "peroxo-like" pairs have also been reported, including in one of the two cited works.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005
- **Would settle it:** state which species are meant and add the longer distances.
- **Summary:** Range fits short oxidized dimers, not the longer pairs one cited work reports.

### B-09: proposed spacing mechanism

**Claim (verbatim).** "covalency between Sb and its coordinated oxygens contributes to LFSO's high-voltage stability by reducing the physical proximity of Fe octahedra" (Sec. II.B, "We suggest")

**Internal evidence.** No Fe-Fe distances with and without the Sb-O bond are compared; the measured Sb second shell (Sb-Fe) shortens on charging (Fig. S3c).

**Alternatives.** Any 5+ cation in that site separates Fe octahedra, covalent or not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.B, Fig. S3
- **Would settle it:** compare geometry and energetics with a non-ns cation of the same charge and size.
- **Summary:** Suggested mechanism with no comparison behind it.

### B-10: Bader charges

**Check.** Table S2: ΔSb +0.089, ΔV +0.048; charge neutrality holds in both cells (recomputed). ΔFe is also +0.088 for LFSO; O carries +0.268 per atom, about 1.6 e per formula unit, so Sb's share of the two removed electrons is about 5 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values are as tabulated, though small.

### B-11: stabilization channel

**Claim (verbatim).** "We interpret that charge is being transferred into the covalent network, where Sb-O bonds act as a stabilization channel." (Sec. II.B)

**Internal evidence.** Sb becomes slightly more positive (+0.089 e), as much as Fe does; Sb-O iCOHP changes by 0.013 eV (Table S1). The difference from V is 0.04 e, with no stated accuracy.

**Alternatives.** Bader volume boundaries shift when O charge and Fe-O lengths change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S1, S2
- **Would settle it:** charge-density differences and an energetic measure of the proposed channel.
- **Summary:** A 0.09 e Bader change does not show a stabilizing channel.

### B-12: premise of unusual reversibility

**Claim (verbatim).** "LFSO exhibits high-valent cycling, accessing negative-charge-transfer Fe-O states to allow for reversible removal of up to two Li+ per formula unit [20]. We connect this unusual stability to the p-block orbital properties" (Sec. I)

**Literature.** Ref. [20]'s abstract reports the Fe III/V couple, no Fe IV or oxygen dimers, and low hysteresis [C-002]. Ref. [7], which the paper cites only for general instability, studied Li4FeSbO6 and reports Fe(+4) with oxygenated species on charge to 4.2 V, limited reversibility of those species, and oxygen release at higher voltage [C-001]. The paper does not mention this disagreement or state the voltage window.

**Alternatives.** Different synthesis, cation ordering or cycling window could reconcile the two studies.

**Defence.** Sec. I says recent work [20–22] has challenged the older anionic-redox picture with negative charge transfer, and the premise rests on [20], a later, direct study of this compound. The omission calls for a discussion of [7] and the window, not a changed conclusion.

**Strongest reading.** One recent study reports reversible Fe III/V cycling; an earlier one reports oxygen redox and loss in the same compound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** state the window and sample order, and address ref. [7]'s observations.
- **Summary:** A cited study of the same compound reports contrary behaviour that is not discussed.

### B-13: Sb doping literature

**Check.** Ref. [33]'s abstract reports suppressed phase transition, faster Na diffusion and better stability with Sb [C-006]. Refs. [36] and [37] were reached only as records [C-014, C-015]; their titles concern LiNiO2 and NaCrO2 cathodes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** One cited abstract supports it; two sources were not readable.

### B-14: extrapolation to other dopants

**Claim (verbatim).** "We believe that these observations arise from the effects of a covalent bonding network between metal s orbitals and oxygen p orbitals" (Sec. II.B)

**Literature.** Refs. [34] and [35] could not be read [C-009, C-010]. No calculation on Na-ion compounds or Zn is made here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B
- **Would settle it:** the same analysis on those doped compounds.
- **Summary:** Stated belief about other materials with no computation on them.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
