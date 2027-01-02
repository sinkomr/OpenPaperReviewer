# Review of "Reversible intrinsic-extrinsic crossover of the anomalous Hall effect in PrAlSi via Al/Si ratio tuning"

| | |
|---|---|
| Paper | arXiv:2610.15726v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport and magnetization on four flux-grown PrAlSi-family crystals with falling EDS Al/Si ratio. The measured results largely stand: the anomalous Hall conductivity (AHC) is about 170, 1413, 507 and 164 Ω-1cm-1, A2 is far more conductive and magnetoresistive than the others, and the Hall sign goes from positive (A1) to negative (A3, A4). The mechanism statements do not stand as written. The intrinsic labels for A1, A3 and A4 rest on a scaling test with almost no variation in ρxx to work with, on a σ-MS panel that for A1 disagrees with the paper's own Fig. 3b, and on a calculated number treated as a limit. The Hall sign and carrier density do follow the Al/Si ratio, but that band filling rather than disorder controls the evolution is argued, not tested.

**In plain language.** The authors made four crystals with slightly different amounts of aluminium and silicon and found that one of them shows a much larger sideways (Hall) voltage response than the others. That measurement looks reasonable. The explanation of why, and the statement that composition switches the physical mechanism back and forth, are not yet shown by these data.

## 2. What the paper establishes

- The four compositions show ferromagnetism at 15.6-17.7 K with c-axis anisotropy and saturation moments that fall with Si content (B-01, B-02 in trend).
- Resistivity, RRR, the ~110 % MR of A2 and the nonlinear Hall response of A2 are shown directly (B-03, B-05, C-01, C-02, C-05).
- The Hall sign differs between the Al-richest and Si-richer crystals (C-07).
- The AHC values follow from the plotted ρyx and ρxx; this reviewer's recomputation agrees within reading error (D-01). The A1, A2 and A3 carrier numbers are broadly consistent with the raw curves, and A2's two-band parameters reproduce its Hall curve and zero-field resistivity.
- The attribution of 4200 Ω-1cm-1 and σ² scaling to earlier work is faithful, and a limited search found no earlier equivalent composition series (F-03, F-04, F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The mechanism assignments, and so the crossover, are not established (D-02, D-04, D-05, D-06)

Derivation from the paper's data: from 2 to 16 K, ρxx rises by about 20 % (A1), 8 % (A3) and 3 % (A4) (Fig. 2c, reading ±3 %). Plotting ρA against ρxx²M or against ρxx M then differs by no more than those factors, and at fixed temperature ρA ∝ M for any mechanism. So the Karplus-Luttinger collapse cannot separate intrinsic (or side-jump) from skew scattering [C-001, C-010]. σ ∝ MS adds no discrimination at constant ρxx, and for A1 Fig. 4e disagrees with Fig. 3b: matched in order from 2 K it gives 187 where Fig. 3b has 170, and 74 where Fig. 3b has 105 at 16 K (reading error about ±5). A1's inset SH also fits a ρxx M form as well as ρxx² M. The third argument, magnitude near 400, is taken up in I-5. 'Reversibly' describes a non-monotonic value over four separate crystals; nothing was cycled. Narrower statement supported: the AHC magnitude is non-monotonic across these four crystals and A2's probably contains an added contribution.

![Fig. 3b and Fig. 4e for sample A1](figures/a1_fig3b_fig4e.png)

*What to look at: the grey A1 squares in Fig. 3b (left, 2-16 K) stay between about 105 and 185, while the nine A1 points in Fig. 4e (right) reach 189 and fall to 74 at the eighth and 39 at the ninth, which is probably above 16 K. From Figs. 3 and 4 of Yang et al., arXiv:2610.15726v1; panels cropped and placed side by side.*

To resolve: publish one σ, ρxx, M table for A1, and vary residual resistivity at fixed composition.

### 3.2 Major

#### I-2: Band filling as the primary cause, with disorder subordinate, is argued but not shown (E-01, E-02)

What the data support: the Hall sign goes from hole to electron as Al/Si falls, and loss of mobility alone does not order the AHC (A3 against A1). Calculation from the paper's EDS values, with valences Pr 3, Al 3, Si 4: 9.35, 9.46, 9.36, 9.61 electrons per formula unit for A1-A4, not monotonic. Using only the Si/(Al+Si) fraction, on the assumption that the Al+Si shortfall is an artefact, gives a monotonic 9.98, 10.02, 10.07, 10.15, but the A1-A3 step of 0.09 is smaller than the change in carrier density, about 0.3 per formula unit, and EDS errors of about ±0.05 per element [C-003] would give about ±0.25 electrons. So the data are consistent with electron doping but do not say how much of the change it causes. Disorder was never measured or varied at fixed composition. To resolve: compositions with errors, ARPES or quantum oscillations on each, and crystals of one composition with different disorder.

#### I-3: Skew scattering in A2 is plausible but not demonstrated (D-03, D-07)

A2's 1413 Ω-1cm-1 exceeds calculated intrinsic values of about 200 [C-004] and 300-400 [C-003], and Rong et al. saw a strong σxx dependence in similar PrAlSi crystals [C-004]. The paper itself shows no σ against σxx. Its positive argument, failure of ρxx² scaling, is not a skew signature: pure skew would lower SH by about 25 % from 2 to 16 K (ρxx 22 to about 29 µΩ cm), while about 75 % is seen, mostly near TC. To resolve: σ against residual σxx on several A2-type crystals.

#### I-4: The transport regime is misidentified (D-08)

A2 has σxx ≈ 4.5×10^4 Ω-1cm-1. The cited theory calls 3×10^3 to 5×10^5 moderately dirty, with nearly scattering-independent AHC, and puts the super-clean regime far higher [C-002]; see also [C-001].

#### I-5: About 400 Ω-1cm-1 is not a limit (D-09)

It is a calculated value for PrAlSi at a Fermi level shifted to match quantum oscillations [C-003]. Another calculation gives about 200 near EF and about 800 at 0.9 eV above it [C-004]. A paper whose thesis is that EF moves cannot use one filling's value as the benchmark for all four crystals.

#### I-6: Single-phase I41md cannot come from this XRD (A-02)

The paper states that I41md and I41/amd give nearly indistinguishable patterns, then uses the absence of I41/amd peaks to confirm I41md. To resolve: SHG or neutron diffraction on the measured crystals.

## 4. Minor and cosmetic points

- EDS values have no uncertainties and Table S2 was not supplied; all crystals are 7-10 % short of Al+Si = 2 without comment (A-01).
- x = 4 shows two phases; the space-group assignment is not shown (A-03).
- A4 MS is 2.6 µB/f.u. in Fig. 2b but 70.7 emu/g (about 2.43) in Fig. 4h (B-02).
- Ref. [34] used a different growth schedule and obtained PrAl1.13Si0.87 from the same nominal ratio (B-04).
- Disorder is inferred from ρ0 alone (B-06); similar ρ0 in A1 and A2 does not mean similar scattering rate, since n differs about 4.5-fold (B-07).
- A4's positive slope above TC is not shown; Fig. 3f is electron-type to 20 K, and its legend labels µh beside ne (C-03).
- A2's two-band parameters predict about 18 % MR against 110 % measured (C-04).
- A4: the Fig. 3a slope gives about 6.8×10^21 cm-3 and 5.3 cm²/Vs, not 4.6×10^21 and 7.7 (C-06).
- The CeAlSi AHE sign change is placed near 5.6 GPa and cited to [27]; the study is [26], whose preprint changes the Hall slope sign at 8.5 GPa (F-05).
- Linear Hall curves at µB ≪ 1 do not show a single band; "[37]" stands where [38] is meant (C-08).
- The A3 > A1 argument assumes equal skew coefficients (E-03).
- The conventional skew law is σ ∝ σxx; the σ² form of the introduction is a reported exception in some materials, not the rule (F-02).
- The methods say powder XRD and also oriented crystal surfaces; Le Bail in methods, Rietveld in results.

## 6. References

Refs. [29] and [36] (for the PrAlGe1-xSix crossover) support their main uses. [35], [34], [39], [38], [30], [1] and [26] support part of what they are cited for; [39] places these samples in a different regime from the one the paper names. [27] does not support the pressure statement (abstract read). Refs. [11]-[14], [33], [44] and other background references were not read. Record checks found no mismatch among those looked up.

## 7. Methods

Sound: standard PPMS transport and magnetometry with mutually consistent numbers for most quantities; lattice contraction tracked; the excluded A5 crystal is declared with a reason. Gaps: composition errors, symmetry-sensitive structure probe, joint two-band fit, a scaling design that varies residual resistivity, repeat crystals, error bars, data availability.

## 8. What would settle the open questions

Smallest set for the Critical finding (items 1-2) and for I-2 (item 3):

1. Correct or explain the A1 data in Fig. 4e, with a table of ρA, ρxx, M, T.
2. Several crystals (or thinned specimens) of each composition with different ρxx0; fit σA against σxx0² including a skew term.
3. Compositions with uncertainties, and ARPES or quantum oscillations (or supercell DFT) to locate EF in each.
4. Joint σxx(B), σxy(B) fit for A2.
5. SHG or neutron diffraction for the space group.
6. Supplemental Material and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: AHC arch 170-1413-507-164 | established |
| D-02: intrinsic-extrinsic-intrinsic crossover | not established |
| D-03: A2 dominated by skew scattering | established in part |
| D-04: A1, A3, A4 intrinsic | not established |
| C-05: A2 high mobility, multi-carrier | established |
| C-07: carrier type changes | established |
| E-01: band filling is the control | established in part |
| E-02: disorder subordinate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS compositions | 1 | Partially Supported | Minor | Medium |
| A-02 | Single-phase I41md from XRD | 2 | Unsupported | Major | High |
| A-03 | x = 4 is a two-phase mixture | 1 | Partially Supported | Minor | Medium |
| A-04 | c axis contracts with x | 1 | Supported | none | Medium |
| B-01 | Curie temperatures | 1 | Supported | none | Medium |
| B-02 | Saturation moments | 1 | Partially Supported | Minor | Medium |
| B-03 | Resistivity and RRR | 1 | Supported | none | High |
| B-04 | Same recipe as ref. 34 | 1 | Contradicted | Minor | High |
| B-05 | A2 magnetoresistance | 1 | Supported | none | High |
| B-06 | Departure from A2 adds disorder | 2 | Partially Supported | Minor | Medium |
| B-07 | MR loss not a scattering effect | 2 | Unsupported | Minor | High |
| C-01 | Nonlinear Hall signal of A2 | 1 | Supported | none | High |
| C-02 | Slope signs at 2 K | 1 | Supported | none | High |
| C-03 | A4 sign above TC | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | A2 two-band parameters | 2 | Partially Supported | Minor | High |
| C-05 | A2 high mobility, multi-carrier | 2 | Supported | none | High |
| C-06 | Single-carrier n and µ | 2 | Partially Supported | Minor | Medium |
| C-07 | Carrier type changes with composition | 2 | Supported | none | High |
| C-08 | Shift out of the ARPES multi-pocket region | 2 | Unsupported | Minor | High |
| D-01 | Non-monotonic AHC | 2 | Supported | none | Medium |
| D-02 | Intrinsic-extrinsic-intrinsic crossover | 2 | Unsupported | Critical | Medium |
| D-03 | A2 dominated by skew scattering | 2 | Partially Supported | Major | Medium |
| D-04 | A1, A3, A4 intrinsic | 2 | Unsupported | Critical | Medium |
| D-05 | KL collapse observed | 2 | Partially Supported | Major | Medium |
| D-06 | σ linear in MS | 2 | Partially Supported | Major | High |
| D-07 | A2 non-scaling read as skew | 2 | Unsupported | Major | High |
| D-08 | Super-clean regime | 2 | Contradicted | Major | High |
| D-09 | ~400 as intrinsic limit | 2 | Contradicted | Major | High |
| E-01 | Band filling is the control variable | 2 | Partially Supported | Major | Medium |
| E-02 | Disorder is subordinate | 2 | Partially Supported | Major | Medium |
| E-03 | A3 above A1 not from skew | 2 | Partially Supported | Minor | High |
| F-01 | Reversible switching elusive | 2 | Supported | none | Low |
| F-02 | Skew scales as σ² | 1 | Partially Supported | Minor | Medium |
| F-03 | Rong: 4200 and σ² | 1 | Supported | none | High |
| F-04 | Reported off-stoichiometry | 1 | Supported | none | Medium |
| F-05 | CeAlSi pressure result | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), doi:10.1103/RevModPhys.82.1539 | full_text | confirmed |
| C-002 | Onoda et al., Phys. Rev. B 77, 165103 (2008), doi:10.1103/PhysRevB.77.165103 (read as arXiv:0712.0210v2) | full_text | confirmed |
| C-003 | Yang et al., APL Mater. 8, 011111 (2020), doi:10.1063/1.5132958 (read as arXiv:1910.09697v1) | full_text | confirmed |
| C-004 | Rong et al., Commun. Mater. 6, 90 (2025), doi:10.1038/s43246-025-00816-0 | full_text | confirmed |
| C-005 | Lyu et al., Phys. Rev. B 102, 085143 (2020), doi:10.1103/PhysRevB.102.085143 (read as arXiv:2001.05398v1) | full_text | confirmed |
| C-006 | Wu et al., npj Quantum Mater. 8, 4 (2023), doi:10.1038/s41535-023-00537-y (read as arXiv:2201.05012v2) | full_text | confirmed |
| C-007 | Lou et al., Phys. Rev. B 107, 035158 (2023), doi:10.1103/PhysRevB.107.035158 (read as arXiv:2301.13768v1) | full_text | confirmed |
| C-008 | Cheng et al., Nat. Commun. 15, 1467 (2024), doi:10.1038/s41467-024-45658-5 (read as arXiv:2301.03800v2) | full_text | confirmed |
| C-009 | Sun et al., Phys. Rev. B 104, 235119 (2021), doi:10.1103/PhysRevB.104.235119 | abstract | confirmed |
| C-010 | Tian, Ye, Jin, Phys. Rev. Lett. 103, 087206 (2009), doi:10.1103/PhysRevLett.103.087206 (read as arXiv:0903.5360v1) | full_text | confirmed |
| C-011 | Wang et al., Adv. Electron. Mater. 11, 2500044 (2025), arXiv:2503.12887 | full_text | confirmed |

The checklist core cards name their own benchmark sources; those were not opened and no finding rests on them. For every source listed as full_text the complete file was obtained, but only the passages relevant to its use were read, not every page.

## Appendix C: Limits of this review

- The Supplemental Material (Fig. S1, Tables S1, S2, Hall analysis) was not supplied; the arXiv listing has no ancillary files and no published version was found.
- No raw data. Values from plots carry the reading errors stated; A1's small anomalous Hall intercept is the least certain.
- Several sources were read as arXiv versions, and "full text" means that the file was obtained and the relevant passages, located by search, were read, not every page.
- Refs. [11]-[14], [33], [44] and other background references were not read. Core-card benchmark sources were not opened.
- The novelty search was two web searches.
- One model, no human check.
