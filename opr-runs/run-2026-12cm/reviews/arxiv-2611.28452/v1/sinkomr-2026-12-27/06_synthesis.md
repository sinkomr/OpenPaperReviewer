# Review of "A Covalent Bonding Network Using p-Block Elements to Stabilize Lithium-Rich Cathode Materials"

| | |
|---|---|
| Paper | arXiv:2611.28452v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses DFT and BSE spectroscopy simulations, with Fe and Sb K-edge spectra in the supplement, to argue that a covalent Sb-O state stabilizes the high-voltage cathode Li4FeSbO6 (LFSO) and that p-block substitution is a design rule. The computed Sb-O bonding state, its survival on delithiation, the analogous states for other p-block cations and a matching computed RIXS feature are established. That this bond is what makes LFSO stable or reversible is not: the evidence is one comparison with a vanadium compound that differs in many ways, and across the paper's own substitutes stronger bonds do not go with lower hull energies. A few statements also disagree with the paper's own figures and tables.

**In plain language.** The calculations show a strong, deep chemical bond between antimony and oxygen. They do not show that this bond is why the battery material holds up when charged. Proposed replacement materials were never charged, even in simulation.

## 2. What the paper establishes

- A split-off Sb-O bonding state in LFSO with large integrated COHP, unchanged in the computed delithiated cell (A-01, A-02, A-03). This agrees with known antimonate bonding (Mizoguchi and Woodward, C-007, abstract).
- No notable new O-O bonding in the relaxed charged cell (A-04).
- Computed Sb-O lengths barely change while Fe-O lengths shorten (B-05); measured Sb spectra show no visible edge or first-shell change while Fe spectra do (B-06, qualitatively).
- LFSO is on the SCAN convex hull and the charged cell is metastable (B-01, B-02); Bader charges as tabulated (B-10).
- Other p-block cations give the same kind of state (D-01), and Ge and Sn versions lie within 5 meV/atom of the hull (D-05).
- The computed high-loss RIXS feature follows the deep-state energy across six cations, and the XAS pre-edge assignment is consistent (C-02, C-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The stabilizing role of the Sb-O bond is not demonstrated (B-03, B-04, E-01, B-09, B-11)

The claim moves from "this bond exists and persists" to "this bond stabilizes". The support is LFSO at −22 meV/atom against Li4FeVO6 at +64 (charged: 40 against 81). Swapping Sb for V changes size, preferred coordination, d-state energies and the competing phases, not only the deep state. The paper's own substitutes can test the idea and do not support it (Tables S1 and S3):

| M | M-O iCOHP (eV/bond) | hull energy (meV/atom) |
|---|---|---|
| As | −6.21 | +43.5 |
| Ge | −5.61 | +3.8 |
| Sb | −5.42 | −22.2 |
| Sn | −4.78 | +4.7 |
| Bi | −4.45 | +41.8 |
| Pb | −4.17 | +68.2 |

Rank correlation between bond strength and stability is 0.37 (n = 6; reviewer calculation). The paper's reply would be that the p-block substitutes, except Pb, lie below the V compound (Sec. II.D); that is again a contrast with one d-block case across different compositions. Compositions differ (Mg for the tetravalent cations), so this is a weak test, but it is the one available. No calculation or experiment ties the bond to reversibility: no dimer or vacancy formation energies, no counterfactual. The suggested mechanisms (spacing of Fe octahedra; a 0.09 e Bader change as a "stabilization channel") have nothing comparative behind them. The study the paper builds on attributes stabilization to cation ordering and a templated phase transition (C-002, abstract). The design principle of the abstract therefore stands only as a hypothesis. The proposed mechanisms, B-09 and B-11, are rated Major.

**Would resolve it:** oxygen-vacancy and O-O dimer energetics for charged LFSO and for substitutes, showing a trend that follows the bond.

### 3.2 Major

#### I-2: The spectroscopic signature is weaker than presented (C-01)

The measured feature in Fig. 3 is faint and broad, with no noise estimate and no compound lacking the state as a control (LFVO was not simulated). The paper notes the suppression and attributes it to broadening (untested, C-04), which does not supply the control.

#### I-3: Candidate cathodes are untested as cathodes (D-06, D-07)

No substitute is delithiated in the calculations. Preserved bonding in pristine cells makes them candidates to test, not demonstrated reversible cathodes.

## 4. Minor and cosmetic points

- A-05: "no V-O covalently bonded state" is too strong: Fig. 2c shows V-O bonding weight from about −6.5 to −2 eV. What is absent is a split-off state, which is what the caption and the surrounding text mean. No V-O iCOHP is tabulated.
- A-06: the state is p-block-generic, not "Sb-specific".
- A-07: no dispersion or connectivity analysis behind "network".
- B-06: the EXAFS has no methods section, fits or uncertainties; the second Sb shell does change.
- B-07: the mean O-O iCOHP and Fig. 2b argue against a bonded pair in the relaxed charged cell, but no minimum distance or dimerized trial structures are given; a mean distance alone would not show it.
- B-08: the 1.2-1.6 Å range omits the longer (about 2.5 Å) pairs that ref. [13] is described as reporting (C-004).
- B-12: ref. [7], cited only for general instability, studied Li4FeSbO6 and reports Fe(+4), limited reversibility of oxygenated species and oxygen release at higher voltage (C-001, abstract). Sec. I relies on the later ref. [20]; the difference and the voltage window should be discussed.
- B-14: the extension to Zn- and Sn-doped Na-ion cathodes is a belief; refs. [34], [35] could not be read.
- C-03: the 532.4 eV feature sits at the same loss (about 11.9 eV) as the 531.2 eV one, whereas an Sb-O* final state would suggest about 13.4 eV (independent-particle estimate); overlap with the Fe-O resonance is an untested alternative.
- C-04: lifetime broadening as the reason for the weak measured feature is untested.
- D-02: the feature is not seen "when exciting into any unoccupied state" in every candidate: Fig. S7 shows none for Ge or Sn at the highest energy, and Pb has no third curve. The Fe-O resonances used for screening do show it.
- D-03: computed offsets are about 5.8-8.4 eV, not 7-10.
- D-04: not "all" substitutes are below LFVO and within 50 meV/atom: Table S3 gives Pb 68.2 (above both) and Si 59.7.
- D-08: "more earth-abundant" is doubtful for Bi (unchecked recollection).
- E-02: the O3-O1 transition is cited to a 1980 classification paper.
- Charged-state hull energies are missing from Table S3.

## 6. References

All 58 records match and carry no reported notice. Ref. [20] supports the premise (abstract only). Ref. [7] supports the general sentence but contains compound-specific results that cut against the premise. Ref. [16] supports the dimer range in part; ref. [13] could not be read beyond its abstract. Refs. [29], [34], [35] could not be read. Not cited: Mizoguchi and Woodward (2004), on metal ns - O 2p bonding in antimonates and related octahedral oxides.

## 7. Methods

Bonding analysis of LFSO and the p-block cells is sound, with LFVO numbers missing. Hull calculations are standard, with limits acknowledged. Dimer assessment rests on averages, without minimum distances or dimerized starting points. The EXAFS measurements show the Fe/Sb contrast qualitatively but are undocumented. BSE feature positions are internally consistent; there is no null spectrum. Data are only on request.

## 8. What would settle the open questions

1. Dimer and O-vacancy formation energies for charged LFSO and substitutes, and their relation to M-O bond strength (with I-1, the smallest set for the Critical findings).
2. A comparator set of several d0 and p-block cations of matched size at fixed ordering.
3. Minimum O-O distances and dimerized trial relaxations.
4. V-O iCOHP and an LFVO RIXS simulation.
5. EXAFS methods and fits; higher-statistics RIXS.
6. Synthesis and cycling of the Ge or Sn compound.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: covalent Sb-O bonding in LFSO | established |
| B-03: it underlies LFSO's stability | not established |
| B-04: it contributes to high-voltage reversibility | not established |
| C-01: theoretical and experimental signature | established in part |
| C-02: feature is de-excitation from the Sb-O state | established |
| D-06: p-block substitution points to new cathodes | established in part |
| E-01: design principle for stability | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sb-O bonding state | 1 | Supported | | High |
| A-02 | strong covalency | 1 | Supported | | High |
| A-03 | persists when charged | 1 | Supported | | High |
| A-04 | no rise in O-O bonding | 2 | Supported | | Medium |
| A-05 | no V-O covalent state | 2 | Partially Supported | Minor | High |
| A-06 | Sb-specific | 2 | Partially Supported | Minor | High |
| A-07 | network in metal layer | 2 | Unsupported | Minor | Medium |
| B-01 | LFSO on hull | 1 | Supported | | Medium |
| B-02 | charged LFSO metastable | 1 | Supported | | Medium |
| B-03 | stability due to bonding | 2 | Unsupported | Critical | High |
| B-04 | aids reversibility | 2 | Unsupported | Critical | High |
| B-05 | computed Sb-O length | 1 | Supported | | High |
| B-06 | Sb EXAFS unchanged | 1 | Partially Supported | Minor | High |
| B-07 | no dimers | 2 | Partially Supported | Minor | Medium |
| B-08 | dimer length range | 1 | Partially Supported | Minor | Medium |
| B-09 | Fe spacing mechanism | 2 | Unsupported | Major | High |
| B-10 | Bader changes | 1 | Supported | | High |
| B-11 | stabilization channel | 2 | Unsupported | Major | High |
| B-12 | reversibility premise | 2 | Partially Supported | Minor | Medium |
| B-13 | Sb doping literature | 1 | Supported | | Medium |
| B-14 | other dopants | 2 | Unsupported | Minor | Medium |
| C-01 | spectroscopic signature | 2 | Partially Supported | Major | Medium |
| C-02 | assignment to Sb-O state | 2 | Supported | | Medium |
| C-03 | why Sb-O resonance weaker | 2 | Unsupported | Minor | Medium |
| C-04 | lifetime broadening | 2 | Unsupported | Minor | Medium |
| C-05 | pre-edge assignment | 1 | Supported | | Medium |
| D-01 | substitutes show state | 1 | Supported | | High |
| D-02 | feature at any resonance | 2 | Partially Supported | Minor | Medium |
| D-03 | 7-10 eV offset | 1 | Partially Supported | Minor | Medium |
| D-04 | all metastable | 2 | Contradicted | Minor | High |
| D-05 | Ge, Sn near hull | 1 | Supported | | Medium |
| D-06 | new cathode family | 2 | Partially Supported | Major | High |
| D-07 | strong candidates | 2 | Unsupported | Major | High |
| D-08 | more abundant elements | 1 | Partially Supported | Minor | Low |
| E-01 | design principle | 3 | Unsupported | Critical | High |
| E-02 | O3-O1 citation | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McCalla et al. 2015, JACS | abstract | confirmed |
| C-002 | Ramachandran et al. 2026, Nat. Mater. | abstract | confirmed |
| C-003 | McCalla et al. 2015, Science | abstract | confirmed |
| C-004 | Hong et al. 2019, Nat. Mater. | full_text | confirmed |
| C-005 | Chen et al. 2019, JACS | abstract | confirmed |
| C-006 | Jamil et al. 2024, ACS AMI | abstract | confirmed |
| C-007 | Mizoguchi and Woodward 2004, Chem. Mater. | abstract | confirmed |
| C-008 | Delmas et al. 1980, Physica B+C | metadata | unverified |
| C-009 | Li et al. 2026, Energy Storage Mater. | metadata | unverified |
| C-010 | Zou et al. 2025, Nano Energy | metadata | unverified |
| C-011 | Sun et al. 2016, Sci. Adv. | abstract | confirmed |
| C-012 | Deringer et al. 2011, J. Phys. Chem. A | abstract | confirmed |
| C-013 | Ravel and Newville 2005, J. Synchrotron Rad. | abstract | confirmed |
| C-014 | Cui et al. 2011, J. Phys. Chem. Solids | metadata | unverified |
| C-015 | Ma et al. 2022, Chem. Eng. J. | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [7], [13], [20] were read as abstracts only; open copies of [13] and [20] were refused by this session's network. Ref. [20] may answer points on dimers, ordering or EXAFS.
- Refs. [29], [34], [35] not read; [36], [37] records only.
- No structures or inputs are deposited, so no calculation was repeated.
- Values read from plots carry the stated reading uncertainties.
- The network blocked the site tried for element abundances; D-08 rests on recollection.
