# Review of "Chemical Design and Discovery of Large Bandgap Quaternary Zintl Semiconductors"

| | |
|---|---|
| Paper | arXiv:2612.12141v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper screens 64 alkali-based quaternary phosphides by DFT, predicts 46 within 35 meV/atom of the hull, synthesizes NaZnAlP2, KZnAlP2, KZnInP2 and NaMgInP2, and measures optical gaps, photoconductivity decay and thermal and water stability. The screening counts, the existence of the four compounds and their large optical gaps are supported. What is not established as written is that the new materials share the long carrier lifetime and good stability of the ternary Zintl phosphides, or that the family has these properties. The main reason: the lifetime rests on one microwave-conductivity measurement whose yield-mobility product is hundreds of times (roughly 230–1800) below that of BaCd2P2 powder, and stability rests mainly on powder diffraction, which the paper's own SI shows can miss rapid oxidation.

**In plain language.** The authors predicted a new group of semiconductors and made four of them. Those four absorb light above roughly 1.5 to 2.5 eV; some of these values suit the top layer of a two-layer solar cell, others are higher than usual for silicon tandems. Whether they keep electrical charges long enough, and survive air and water, is much less certain than the summary of the paper suggests.

## 2. What the paper establishes

- A computed screen with 46 candidates, many with gaps above 1.5 eV (A-01, A-03, A-04, A-08).
- NaZnAlP2 made, with a single-crystal structure showing mixed Zn/Al and no secondary phase visible by PXRD (C-02, C-04).
- Its optical gap is large (D-01), and three analogs form as majority phases with gaps 1.5–2.4 eV (E-01, E-05).
- NaZnAlP2 keeps its crystalline pattern after two weeks in water and its mass up to about 300 °C (D-08, D-09).
- Done well: multiple precursor routes, in situ diffraction, a single-crystal refinement, a fluence series in TRMC with a stated calibration, and a test of the exchange fraction.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Carrier lifetime and defect tolerance are not yet shown (D-04, D-06)

Fig. 5c shows long-lived photoconductivity. Its yield-mobility product peaks at 2.2–4.3 × 10^-3 cm^2 V^-1 s^-1, while BaCd2P2 powder gave 1–4 cm^2 V^-1 s^-1 by the same technique [C-001] (preprint version). The ratio is about 230–1800, two to three orders of magnitude (the BaCd2P2 values come from summed fit amplitudes at 600 nm, so the comparison is approximate). A nanocrystalline CaZn2P2 film gave (7±2) × 10^-3 [C-002], so a small value can come from microstructure and does not show the material is poor; it does mean the decay cannot be read as a free-carrier recombination lifetime without more evidence. The 532 nm pump (2.33 eV) lies below the 2.51 eV direct intercept, τ2 = 1.38 µs is about three times the plotted window, and no amplitudes or uncertainties are given. Estimate, assuming unit yield and using the summed mobility 4 × 10^-3: L = sqrt(μ (kT/q) τ) is about 21 nm for τ1 and 120 nm for τ2; a lower yield would raise the mobility and L. The extension to the alkali family (D-06) inherits this. The abstract calls the results initial and p. 15 says more characterization is needed, but the conclusion states long lifetimes without that hedge. Ternary lifetimes were also TRMC decays, so the times themselves are comparable. Resolution: amplitudes and φΣμ reported, TRPL, and a ternary measured alongside.

#### I-2: Stability is shown only as retention of diffraction peaks (D-03, D-10)

Fig. 5f supports retention of the crystalline phase after two weeks in water. The abstract hedges this as an initial indication, and BaCd2P2 stability was also shown by PXRD [C-001]. But the SI (Note 2) reports that KZnAlP2 oxidized significantly by EDS within 5 minutes while keeping its PXRD reflections. PXRD therefore cannot establish that NaZnAlP2 is unoxidized, and no EDS after exposure is given for it. The one-month air data are not shown. Resolution: composition- or surface-sensitive data before and after exposure.

#### I-3: Family-level properties outrun the measurements (F-02)

The conclusion speaks of numerous candidates combining suitable gaps, stability and long lifetimes. Gaps are computed for many; lifetime was measured for one; stability data are shown for one. The SI reports two more unchanged after two weeks (data not shown) and the third, KZnAlP2, oxidizing within minutes, which the main text does not mention. What stands: a computed family with suitable gaps, four members synthesized.

#### I-4: The favorable-defect statement drops the paper's own caveat (B-01)

The defect energies are for an ordered P3m1 cell. ZnAl and AlZn cross at about 0.13 eV (Fig. 3d,e, ±0.05 eV), which gives of order 0.2 per site at 750 °C (estimate without vibrational entropy), consistent with the observed 50:50 mixing. The standard defect formalism is built for the dilute limit [C-011], which this is not (this review's judgement). Cation–anion antisites are costly, which is the narrower statement that holds.

#### I-5: The alkali A-site effect on the gap is not isolated (A-06)

No alkaline-earth comparison set is given, and M′ changes together with A. Ternary phosphide gaps in the cited map [C-004] (preprint) have a median of 1.50 eV against 1.66 eV here, on unmatched cation sets.

## 4. Minor and cosmetic points

- The TRMC times are compared with other materials without the signal size, and partly across methods; the paper says the two processes are not yet understood (D-05).
- KZnInP2 and NaMgInP2 gaps are interchanged in one sentence on p. 18; Fig. 6d gives 1.50 and 1.80 eV (E-03).
- KZnInP2's computed ground state is P3m1 (1.73 eV), not P2/m (1.56 eV) (E-04).
- The Fig. S10 caption says α = 21 % was used afterwards; the reported gaps are not those values (B-07).
- The computed–measured 2.18 eV match compares a direct gap of an ordered cell with an indirect Tauc intercept (D-02).
- The list of ten direct-gap compounds omits seven that also qualify (A-07).
- "Only slightly higher in energy" holds for NaZnAlP2, not for several Al and Cd compounds (A-05).
- No melting point was observed; the DSC is featureless to 1000 °C (D-07).
- About 23 % mass is gained before the "rapid" oxidation at 875 °C (note on D-09).
- Purity: one Rietveld fit of an unnamed sample supports the 0.85 Al optimum (C-03); analog "yield" is a crystalline fraction (E-02).
- Orbital character at the CBM cannot be read from Fig. 3c (B-03).
- Cosmetic: Fig. 5c has no time-axis title; Fig. S1 energies are labelled meV/atom but are eV/atom; SI Method 2 cites "Fig. 3b" for Fig. 4b; the second anneal is 750 °C in the main text and an extra one 700 °C in the SI; a promised SI list of ICSD quaternaries is absent; "33 negative" includes one printed 0.0.

## 6. References

The ternary sources read support the values cited [C-001, C-002, C-003, C-004], all as preprint versions; [C-001] also gives the yield-mobility comparison the paper does not make. The CIGS and CZTSe benchmarks [C-007, C-008] were read as abstracts and are not TRMC comparisons. Reference [8] is listed with year 2025 where the record says 2026.

## 7. Methods

Screening and structure determination are sound in outline (Topics 1, 3). Gaps: defect theory on an ordered cell for a disordered solid [C-011]; PXRD-level purity [C-010]; Tauc fits without uncertainties; TRMC without amplitudes [C-006]; stability without a composition probe; no replicate counts and no data deposit beyond two crystal structures.

## 8. What would settle the open questions

1. TRMC amplitudes and φΣμ with TRPL, and a ternary run in the same set-up (I-1). There are no Critical findings; items 1 and 2 address the most consequential Major ones.
2. EDS or XPS and mass before and after air and water exposure, for all four compounds (I-2, I-3).
3. Disordered-cell electronic structure and defect levels (I-4).
4. A matched alkali against alkaline-earth comparison (I-5).
5. Phase fractions against Al content; PXRD after DSC; corrected p. 18 sentence and α statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 46 predicted stable quaternaries, many with large gaps | established |
| B-01: NaZnAlP2 large gap, abundant, favorable defects | established in part |
| C-02: synthesis and phase-pure route | established |
| D-01: large gap confirmed by reflectance | established |
| D-03: good stability as in ternaries | established in part |
| D-04: long carrier lifetime as in ternaries | established in part |
| E-01: three analogs with gaps 1.5–2.4 eV | established |
| F-01: new family with promising properties | established |
| F-02: candidates combine gaps, stability, lifetimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | new screening result by standard methods | 2 | Supported | none | Medium |
| A-02 | novelty statement | 1 | Supported | none | Low |
| A-03 | count from a table | 1 | Supported | none | High |
| A-04 | structural trend | 2 | Supported | none | High |
| A-05 | inference about synthesis | 2 | Partially Supported | Minor | High |
| A-06 | causal design rule | 2 | Unsupported | Major | High |
| A-07 | list from a table | 1 | Partially Supported | Minor | High |
| A-08 | computed result | 2 | Supported | none | High |
| A-09 | background from cited work | 1 | Supported | none | High |
| B-01 | selects the lead compound | 2 | Partially Supported | Major | Medium |
| B-02 | HSE value | 1 | Supported | none | High |
| B-03 | orbital analysis | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | computed values | 1 | Supported | none | Medium |
| B-05 | hedged comparison | 2 | Supported | none | Medium |
| B-06 | functional check | 1 | Supported | none | High |
| B-07 | states the functional used | 1 | Contradicted | Minor | High |
| C-01 | in situ diffraction | 1 | Supported | none | Medium |
| C-02 | synthesis of a new compound | 2 | Supported | none | Medium |
| C-03 | optimization result | 1 | Partially Supported | Minor | High |
| C-04 | structure of a new compound | 2 | Supported | none | Medium |
| D-01 | headline optical property | 2 | Supported | none | Medium |
| D-02 | theory–experiment agreement | 2 | Partially Supported | Minor | High |
| D-03 | stability relative to ternaries | 2 | Partially Supported | Major | Medium |
| D-04 | headline transport property | 2 | Partially Supported | Major | Medium |
| D-05 | benchmarking | 2 | Partially Supported | Minor | Medium |
| D-06 | family-level generalization | 2 | Unsupported | Major | Medium |
| D-07 | thermal property | 1 | Partially Supported | Minor | High |
| D-08 | TG result | 1 | Supported | none | High |
| D-09 | TG result | 1 | Supported | none | Medium |
| D-10 | conclusion on stability | 2 | Partially Supported | Major | Medium |
| E-01 | three further new compounds | 2 | Supported | none | High |
| E-02 | yield statement | 1 | Partially Supported | Minor | High |
| E-03 | measured gaps | 1 | Contradicted | Minor | High |
| E-04 | theory–experiment agreement | 2 | Partially Supported | Minor | High |
| E-05 | measured gap | 1 | Supported | none | Medium |
| F-01 | family-level claim | 2 | Supported | none | Medium |
| F-02 | family-level properties | 2 | Partially Supported | Major | High |
| F-03 | gap against a known target | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yuan et al., Joule 2024 (arXiv version) | full_text | confirmed |
| C-002 | Quadir et al., Adv. Energy Mater. 2024 (arXiv version) | full_text | confirmed |
| C-003 | Kassa et al., Adv. Opt. Mater. (arXiv version) | full_text | confirmed |
| C-004 | Pike et al., Chem. Mater. 2025 (arXiv version) | full_text | confirmed |
| C-005 | Bischoff et al., Phys. Rev. B 2019 | abstract | confirmed |
| C-006 | Reid et al., J. Phys. D 2017 (accepted manuscript) | full_text | confirmed |
| C-007 | Metzger et al., Appl. Phys. Lett. 2008 | abstract | confirmed |
| C-008 | Li et al., Nature Energy 2022 | abstract | confirmed |
| C-009 | He et al., Adv. Mater. 2025 | abstract | confirmed |
| C-010 | McCusker et al., J. Appl. Cryst. 1999 | abstract | corrected |
| C-011 | Freysoldt et al., Rev. Mod. Phys. 2014 | abstract | corrected |

The core checklist cards' own benchmark sources were not opened and no finding rests on them.

## Appendix C: Limits of this review

- CIFs (CSD 2552855, 2604372) and raw data were not examined; no computation was rerun.
- Ternary sources were read as preprints; published versions were not opened.
- Most methods and lifetime benchmarks were read as abstracts only; no source was found for Tauc-fit or stability-test practice, so those points are unverified judgement.
- Novelty was checked only by web search, not in ICSD.
- Values read from plots carry the stated reading uncertainties.
- Recalled values (AlP lattice constant and gap) are used only as alternatives to check and support no verdict.
