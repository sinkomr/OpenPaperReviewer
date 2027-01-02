# Review of "AI-Guided Discovery of Magnetism in a Trinuclear Fe2Ni Metal-Organic Framework"

| | |
|---|---|
| Paper | arXiv:2612.14927, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an Fe/Ni terephthalate solid, described as the AI-proposed framework Fe2NiH12(C8O5)3, and fits its magnetization with an exact Fe2Ni trimer model. The data show a strongly reduced moment and no ordering above 1.8 K, and the model calculations check out. The exchange constants are less secure than stated: the fits were started only near one coupling ratio, and this review finds a second minimum (J1 ≈ −18 K, J2 ≈ −35 K, J2/J1 ≈ 2) that fits worse when a constant offset moment is free and equally well when it is zero. The bound on Dzyaloshinskii–Moriya exchange does not hold for two terms of opposite sense, and the product's composition and structure are not established. The most important reason for caution is that neither model solution fits χT within errors while the measured moment is 38 % larger than the model lets the weighed compound give.

**In plain language.** The material is weakly magnetic because neighbouring metal atoms point in opposite directions, and that much is clear. The exact strengths of those interactions are not pinned down. It is also not yet shown that the powder is the structure the computer proposed.

## 2. What the paper establishes

- A stated solvothermal recipe gives a solid (A-01).
- χT is far below the free-spin value and no ordering or coercivity is seen above 1.8 K (B-01, B-02, B-04, B-07). The empty holder was measured and raw and corrected data are both shown (B-03).
- The low-temperature state is not an S = 4 ferrimagnet (E-01).
- A single free-spin species does not describe the isotherms (B-08).
- The trimer calculations are correct and were reproduced here (C-09, D-03); the holder scale matters little once an offset is free (C-08).
- Adding DM terms does not improve the fit within the model (D-01).
- No earlier magnetic study of the framework was located (A-07, low confidence).

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: A second minimum was not examined (C-01, C-02)

SI S2.4 starts all fits at J1 = −145 to −160 K and J2/J1 = 0.503–0.51. A search over ratios from 0.1 to 6 on points digitized from Fig. 3b and the curves of Fig. 3c finds a second minimum at J1 = −17.7 K, J2 = −34.7 K, with nearly the same low-temperature gap (1.35 K). With the offset M0 free, χ² is 661 (paper's branch) against 1095, and the second needs a negative M0 (−1.0 × 10−5 emu, the size of the stated holder offset); with M0 = 0, one of the paper's own variants, it is 1346 against 1362. The digitized isotherm input is the paper's own model curve, which favours the paper's branch. So the paper's set is preferred only with M0 free, and ±15 K is narrower than the paper's own range (−113 to −157 K). A global search on the raw data, and a measurement of the next excited level (about 147 K against 35 K), would decide it.

![Two parameter sets against the digitized FC data](figures/two_fits.png)

*What to look at: the two curves miss the data in the same places; the second (red) misses by somewhat more at low temperature. Points digitized by this review from Fig. 3b of Dinamithra et al., arXiv:2612.14927v1; curves and residuals calculated by this review (redrawn).*

#### I-2: χT is not reproduced within its uncertainties (C-03)

The paper's own Table S3 gives χ² = 635 for 96 χT points. The curve is about 12–15 % high at 2 K and 6 % low at 30 K. The pooled reduced χ² of 1.28 is dominated by the field data, so the formal errors are too small.

#### I-3: The 38 % excess moment (C-04, C-10)

The fit needs n = 0.73 (C-11, supported). An additional phase would add to χ and would not rescale the trimers unless it behaved like them; with n = 1 and a free paramagnetic fraction the paper's fit fails (χ² 1832 against 861). The statement that the excess only weakly affects J1, J2, ρ and Δ holds for the first three (C-05) but not for Δ: in the same row of Table S3 it goes from 1.51 to 0.28 K.

#### I-4: The DM bound does not cover cancelling terms (D-02)

Only D1 is profiled, and both D1 and D2 are restricted to be non-negative. In Eq. 2, D2 = −D1 nearly cancels the singlet–triplet mixing: with the other parameters refitted, χ² on the digitized data is 661 at D = 0, 659 at |D1| = |D2| = 5 K and 636 at 20 K. The bound is one on |D1| when D2 is zero or of the same sense.

#### I-5: Composition, structure and the measured batch (A-02, A-04)

There is no Fe:Ni ratio, elemental analysis or thermal analysis, no indexing against the proposed cell, and no statement of which of the synthesis products was measured. The 72 h powders with and without HCl give visibly different patterns. Some peaks resemble reported Fe2Ni-MIL-88B reflections (ref. 16).

#### I-6: What the AI platform predicted and what was validated (A-03, E-07, E-08)

Ref. 14 tested dynamic stability only for the 100 structures with the largest moments and found 16 stable, at 60–90 µB per cell; in the cell the paper gives (two Fe2Ni, at most about 24 µB) the candidate cannot be among them. The strongest low-angle sample peaks are not reflections of the proposed cell as calculated (assuming Cu Kα). The composition had already been made (refs. 15, 16).

#### I-7: Gap, crossing field and classification (C-07, E-03, E-04)

Table 2 gives Δ = 0.3–1.6 K, so Bc = Δ/gµB spans about 0.2–1.2 T, against "near 1.1 T" in the abstract. The low end comes from the poor n = 1 fit; fits with free normalization give 1.35–1.71 K, but the normalization is unexplained. No measurement was made below the gap. The description as an antiferromagnetic paramagnet with no order above 1.8 K stands; "gapped" and "frustrated at the crossover" depend on the model branch and on an ideal single trimer type.

## 4. Minor and cosmetic points

- A-05: two aqua ligands cannot cap three octahedral metals; the true molar mass is probably higher.
- A-06: the database entry said to predict the magnetism was not examined.
- B-05: the plotted FC χT at 2 K is about 1.27–1.29, not 1.43 (ZFC about 1.46, not 1.54).
- B-06: the two explanations of the ZFC–FC difference are untested, and the choice of branch matters (ZFC gives J1 = −439 K).
- E-07: large Fe moments are needed, but S = 5/2 and S = 1 were fixed in the fit, not tested.
- C-06: the 0.11 uncoupled fraction is a fit component with range 0.07–0.21.
- E-02, E-05, E-06: literature comparisons that could not be checked.
- E-09: the proposed screening target is a suggestion, not a result.
- The SI author line contains "[Graduate student, TBD]"; one sentence in Sec. 5 ("alternatives improves on the fit") is incomplete.

## 6. References

Ref. 14 (read in full) does not support the stability statement. Ref. 16 (read in full) supports the prior synthesis without magnetometry. Refs. 15 and 17 (abstracts) support in part. Ref. 7 (abstract) supports only the general point about weak linker exchange. Refs. 18 and 23 could not be read. Blake et al. (J. Chem. Soc., Dalton Trans. 1985, 2509; abstract only) fitted Fe2Ni acetate trimers and is a relevant uncited benchmark.

## 7. Methods

Sound: measured holder, raw and corrected data shown, exact diagonalization verified two ways, stated weights and bounds, a table of fit variants. Gaps: phase and composition identification; unexplained normalization and a free offset that carries about 22 % of χT at 400 K; a local parameter search; one-signed DM terms; pooled goodness of fit; data only on request.

## 8. What would settle the open questions

1. ICP or EDX, TGA and a Le Bail fit on the batch measured (the smallest set for I-3, I-5).
2. A global multi-start fit of the raw data, with separate residuals (I-1, I-2).
3. Inelastic neutron scattering or another spectroscopy of the excited levels (I-1).
4. Signed D1, D2 in the fits, or EPR (I-4).
5. Magnetization or heat capacity below 1 K in 0–2 T (I-7).
6. A phonon or MD stability test of the proposed structure, and a hit rate over several candidates (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: synthesis of the Fe2Ni framework | established in part |
| A-07: first magnetic data | established |
| B-01: strongly reduced moment | established |
| B-02: no order or hysteresis above 1.8 K | established |
| C-01: J1 = −143 K, J2 = −72 K | established in part |
| C-02: J2/J1 = 0.503 robust | established in part |
| C-03: data reproduced by the trimer model | established in part |
| C-07: singlet with triplet 1.5 K above | established in part |
| D-01: DM does not improve the fit | established |
| D-02: \|D\| < 0.12 K | established in part |
| E-01: not an S = 4 ferrimagnet | established |
| E-03: gapped cluster paramagnet | established in part |
| E-04: crossing near 1.1 T | established in part |
| E-08: AI screening identifies synthesizable magnetic frameworks | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Preparation route | 1 | Supported | none | High |
| A-02 | Identity of the compound | 2 | Partially Supported | Major | Medium |
| A-03 | AI stability prediction validated | 3 | Unsupported | Major | High |
| A-04 | The trimer unit in the sample | 2 | Partially Supported | Major | Medium |
| A-05 | Formula of the unit | 1 | Partially Supported | Minor | High |
| A-06 | Prediction of magnetic character | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | Priority of the magnetic data | 2 | Supported | none | Low |
| B-01 | Reduced moment | 1 | Supported | none | High |
| B-02 | No order above 1.8 K | 2 | Supported | none | Medium |
| B-03 | Size of the holder correction | 1 | Supported | none | High |
| B-04 | χT values above 20 K | 1 | Supported | none | High |
| B-05 | χT at 2 K | 1 | Contradicted | Minor | High |
| B-06 | ZFC–FC difference | 2 | Unsupported | Minor | Medium |
| B-07 | Origin of remanence | 1 | Supported | none | Medium |
| B-08 | Free-spin alternatives | 1 | Supported | none | Medium |
| C-01 | Exchange constants | 2 | Partially Supported | Major | Medium |
| C-02 | Robustness of the ratio | 3 | Partially Supported | Major | Medium |
| C-03 | Quality of the fit | 2 | Partially Supported | Major | High |
| C-04 | Origin of the excess moment | 2 | Unsupported | Major | High |
| C-05 | Effect of the excess on J1, J2, ρ | 2 | Supported | none | Medium |
| C-06 | Uncoupled fraction | 1 | Partially Supported | Minor | Medium |
| C-07 | Ground state and gap | 3 | Partially Supported | Major | Medium |
| C-08 | Holder scale sensitivity | 1 | Supported | none | High |
| C-09 | Numerical check of the model | 1 | Supported | none | High |
| C-10 | Effect of the excess on the gap | 2 | Contradicted | Major | High |
| C-11 | Size of the excess moment | 1 | Supported | none | Medium |
| D-01 | DM terms do not improve the fit | 2 | Supported | none | Medium |
| D-02 | Upper bound on DM exchange | 2 | Partially Supported | Major | High |
| D-03 | Sensitivity to D1 | 1 | Supported | none | High |
| E-01 | Not an S = 4 ferrimagnet | 3 | Supported | none | High |
| E-02 | Comparison with molecular trimers | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Classification of the state | 2 | Partially Supported | Major | Medium |
| E-04 | Predicted crossing field | 2 | Partially Supported | Major | Medium |
| E-05 | Inter-cluster coupling | 1 | Cannot Evaluate | Minor | Low |
| E-06 | Ordering temperatures from the literature | 1 | Cannot Evaluate | Minor | Low |
| E-07 | Local moments confirmed | 2 | Partially Supported | Minor | Medium |
| E-08 | Value of the screening | 3 | Partially Supported | Major | Medium |
| E-09 | Proposed screening target | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tyner et al., arXiv:2604.27879 | full_text | confirmed |
| C-002 | Thorarinsdottir and Harris 2020 | abstract | confirmed |
| C-003 | Vuong et al. 2013 | abstract | confirmed |
| C-004 | Ling et al. 2019 | full_text | confirmed |
| C-005 | Serre et al. 2007 | abstract | confirmed |
| C-006 | Blake et al. 1985 | abstract | confirmed |
| C-007 | Cannon and White 1988 | none | unverified |
| C-008 | Yakovenko et al. 2010 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data: χT was digitized from Fig. 3b; isotherms were taken from the fitted curves of Fig. 3c. The second solution must be tested on the raw data.
- DM terms were refitted only for D2 = −D1 and one D2 = 0 check, on digitized data; no distribution of couplings was fitted.
- Peak positions were read by eye from Fig. S1; the X-ray wavelength is assumed Cu Kα.
- The M²OF database was not accessed. Ref. 7 was read as abstract only; refs. 18 and 23 were not read.
- The priority search was limited to web and OpenAlex queries.
