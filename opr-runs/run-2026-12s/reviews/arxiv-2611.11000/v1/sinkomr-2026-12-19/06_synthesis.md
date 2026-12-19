# Review of "Efficient Plane-to-Point Energy Transfer from Supramolecular Excitonic Systems to Molecular Acceptors"

| | |
|---|---|
| Paper | arXiv:2611.11000, version v1 (listed 2026-11-07) |
| Notices on the paper | none found on the arXiv abstract page (fetched 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports silica-encapsulated 2D TDBC J-aggregate sheets to which ATTO 590 is attached through an APTES conjugate, shows donor quenching, acceptor sensitization and donor lifetime shortening, and derives a dipole-to-plane Förster model that gives a 1/z^4 distance law, k_ET = 4.77 × 10^10 s^-1 and E of about 91% for one construct. The experimental case that J-band excitation is transferred to ATTO 590 is well supported: absorption, PL, acceptor-channel PLE and lifetimes agree, and quenching increases with loading in proportion to it within about 15%. What does not hold as written is everything that goes beyond that: the attachment is called covalent without a control that separates it from adsorption; the separation is estimated, not defined or varied; the 91% is a point value from an idealized regime whose applicability (the coherence size) is not established and whose inputs allow about 50-97%, and it exceeds the rates implied by the data by 2-8 times; the intermediate coherence regimes are asserted; and modularity and transport are not tested. The most important single reason is that the experiment has one separation and one model comparison, so it cannot test the plane-to-point prediction that the title and abstract emphasize. No headline claim fails entirely; six claims are rated Major.

**In plain language.** The authors glue a dye onto glass-coated sheets of a light-absorbing dye aggregate and show that light absorbed by the sheet is passed to the glued-on dye, with more dye giving more transfer. That much is convincingly shown. They also give a theory that predicts a 91% transfer efficiency, but that number depends on distances and on a coherence length that they did not measure, so the paper does not yet show that the theory is right or that the dye is chemically bonded in place.

## 2. What the paper establishes

- **Energy transfer occurs (B-05, B-02, B-03, B-04, C-09).** The J-band absorption is unchanged by the acceptor (B-01); the 586 nm donor emission falls (read: 43, 57, 67, 78% quenching for loadings 90:1 to 19:1, ± 1 point) while the 620 nm acceptor emission rises (B-02); a J-band feature grows in the PLE monitored at 620 nm (B-03); E/(1-E) per acceptor is constant within about 15% across loadings (B-04); and the donor lifetime falls from 206.9 to 93.3 ps (C-05, C-09). Reabsorption is of order 1% by my estimate and cannot explain a 75% effect.
- **The quantities that go into the efficiencies reproduce from the printed values.** Steady-state efficiencies of 75-81% for the 19:1 construct (C-01, C-02, C-03, C-04), a lifetime efficiency of 54.9 ± 1.1% (formal; C-06), QYs of 94.5% and 69.5% (D-01) and the model's arithmetic from its inputs (D-06) all recompute. The LC-MS identification of the conjugate in acetonitrile is accurate (A-03).
- **The J-aggregate retains its character** in the encapsulated and functionalized sheets (A-01, A-05, A-06), subject to the bare-sheet comparison resting on ref. 23, which could not be opened.
- **The derivation is correct.** The infinite-coherence cancellation (E-01) and the π/(4z^4) dipole-plane integral (E-02) recompute; the latter is the known point-to-2D-layer law: Gaudreau et al. (opened) describe the dimensionality scaling of Förster-like transfer as "well established" and give d^-4 for a two-dimensional array of dipoles [C-001].
- **Methods done well:** donor-only and acceptor-only controls, PLE alongside emission, two independent instruments for quenching and lifetime, standard addition in place of a single calibration, a full SI with every figure referred to in the text present, and a hedged statement that the 91% is an upper estimate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Covalently attached" is asserted, and no control separates it from adsorption (A-04)

The abstract and the conclusion say the acceptor is "covalently attached" through Si-O-Si bonds. The evidence is the LC-MS identification of the conjugate in acetonitrile (SI Figs. S1-S4), a scheme (Fig. 1), and retention of dye with the sheets through a 100 kDa filter. The sheets are micrometres across, so they are retained whether the dye is bonded or only adsorbed. ATTO 590 is a cation and the silica surface is negatively charged at the working pH; the preparation also contains ATTO 590 acid and free APTES (SI Figs. S3, S4; p. 14) because the conjugate was used without purification. No unreactive-dye control, wash series or surface measurement is shown. What is established is that ATTO 590 introduced as the conjugate is associated with the sheets in a way that survives filtration and gives energy transfer. The energy-transfer conclusions do not depend on the bond type. It would be resolved by incubating the sheets with ATTO 590 acid (or without APTES) at the same loading and comparing the retained dye, and by repeated washes.

#### I-2: The donor-acceptor separation is estimated, not defined or measured (A-02, D-04)

The abstract speaks of "a defined separation". The number used, z = 3.9 nm, is a 3.1 nm silica shell (from one AFM sheet in air, a bare-sheet thickness of 2.7 nm from ref. 23 and an assumption of symmetric growth) plus a 0.77 nm gas-phase linker length (Fig. 2e, 2f; p. 6). It omits half the sheet thickness (1.35 nm) if the donor dipoles sit at the mid-plane, and the offset from the linker's aromatic carbon to the chromophore centre; the text also says the dye is incorporated "into the outer silica network", i.e. at a spread of depths. A single separation was prepared, so nothing shows that it is controllable. Because the model scales as z^-4, z = 3.0, 3.9, 5.2, 5.7 and 7.0 nm give E = 97, 91, 76, 68 and 49%; with the other inputs fixed, the measured 78% and 55% correspond to z = 5.0 and 6.6 nm. It would be resolved by a series of shell thicknesses with efficiency or lifetime against z.

#### I-3: The 91% prediction is a point value that the experiment does not test (D-06, F-01)

The arithmetic reproduces (k_ET = 4.77 × 10^10 s^-1, k_ET/k_D = 9.9, E = 0.908). But (i) the formula is regime (2), z larger than the exciton coherence size, and that size is neither measured nor estimated, while the paper itself says the calculation ignores the near-field reduction when z is comparable to or below it (p. 12); (ii) the inputs z, ρ_A (possibly counted for both faces but applied to one plane, giving 83% if halved), J (the extinction behind it is unstated; an order-of-magnitude check that is speculative in the extinction suggests a three-fold larger value, 97%) and the loading ratio (25-60% intercept uncertainty) span E of about 50-97%; (iii) the rates implied by the data are 0.6 × 10^10 s^-1 (lifetime), 1.5-1.8 × 10^10 (quenching) and 2.1 × 10^10 (sensitization), so the prediction exceeds them by 8, 3 and 2.3 times, a gap that E (which saturates) conceals and the paper does not discuss; (iv) calling 91% an "upper theoretical estimate" (p. 12, a statement about the coherence reduction only) makes every lower measured value consistent, and the input uncertainties (z and ρ_A probably too favourable; the extinction behind J unstated) do not show that it is a bound (D-07). With one separation and one loading in the comparison, the claim that the system "provides a critical test of the Förster theory and its generalization" (F-01) does not hold; the loading dependence is consistent with any Förster-type transfer. What stands is that the measured efficiencies (55-81%) are of the same order as, and below, the idealized estimate. It would be resolved by a prediction with propagated input uncertainty, an independent coherence-size estimate, and a distance series.

#### I-4: Modularity and transport are claimed and not tested (F-02)

The conclusion says the results "establish silica-encapsulated J-aggregates as modular building blocks ... enabling delocalized excitation to be captured, transported and redistributed". The data show capture and transfer to one acceptor at four loadings and one shell. No second acceptor, shell series or transport measurement (no spatially resolved PL) is reported, and the delocalization (coherence) is not measured. The efficient quenching at 1:19 does not imply transport: with one acceptor per 26 nm² (mean spacing about 5 nm) and z = 3.9 nm every donor is within a few nanometres of an acceptor, and the paper's own model computes the rate without in-plane migration. What stands is that these sheets can transfer excitation to surface-attached ATTO 590, with efficiency rising with loading. It would be resolved by a second acceptor, two or more shell thicknesses and a spatial-transport measurement.

## 4. Minor and cosmetic points

- E-04 (Partially Supported, Minor; lowered from Major in Phase 7): regimes (3) and (4) and the "turnover" (pp. 11-12) are asserted without a derivation in the SI, which derives the infinite-coherence limit (Eq. 5) and the point-dipole cluster limit (Eq. 7) only. The text hedges them ("a possible turnover"), the z^-4 law and the 91% rest on regime (2), and whether regime (2) applies at z = 3.9 nm is carried by I-3. The only opened source for the coherence scaling (Cao 2022) is a far-field result [C-002]; refs. 32 and 49 could not be opened.
- C-07 (Unsupported, Minor): the heterogeneity explanation of the 55% against 75-81% gap is untested; the construct decay was fitted with one exponential, and its lifetime (93 ps) is close to the instrument response shown. Rates implied by the three methods differ by a factor of 2.5-3.5.
- C-08 (Partially Supported): "three independent observables" are two analyses of one spectrum and one decay; they differ by 20-26 points.
- A-07, A-08, D-03, D-05 (Minor): AFM thickness is from one sheet (two profiles, 8.6 ± 0.4 nm read against 8.9 nm quoted); the loading ratios carry no uncertainty (intercept uncertainty 25% and 63% for the 19:1 and 44:1 samples) and a mass balance needs TDBC loss to reach 19:1; the shell uses a bare-sheet thickness from another sample; ρ_A is described as the combined two-face loading but applied to one plane.
- D-02 (Partially Supported, Low confidence): J cannot be reproduced without the extinction coefficient used, which is not given.
- D-07 (Minor): the "upper estimate" status is not shown, given inputs that push in both directions.
- F-03 (Cannot Evaluate, Minor): novelty against the literature could not be judged with the access available.
- Efficiencies, QYs, lifetimes and the model are for one 19:1 construct; efficiencies at 90:1, 63:1 and 44:1 (about 43, 57 and 67% by quenching, read from Fig. 3e) are not reported; no uncertainties on any efficiency or QY; no data availability statement.
- Cosmetic: the sensitized-emission efficiency is 76% in the text (p. 9) and "approximately 75%" in the SI (p. 38); the donor-only PL peak is about 175 on the Fig. 3e axis and about 17.5 on the Fig. 4a axis, both labelled "x10^4 cps"; "transferr" (p. 2); reference 49 formatted differently from the others; SI references repeat main-text ones.

## 5. Concerns raised at intake

None; this was a standard review in an automated run, and the intake question was not asked.

## 6. References

- Ref. 50 (Cao 2022; full text of the arXiv preprint opened): supports in part. Its coherence scaling is a far-field result for vibrational transfer; it does not support regimes (3) and (4) [C-002].
- Gaudreau et al. 2013 (not cited by the paper; opened): describes the dimensionality scaling of Förster-like transfer as well established and gives d^-4 for a two-dimensional array of dipoles [C-001].
- Refs. 23, 32 and 49: records match; full text could not be reached, so what they report is unverified [C-003, C-004, C-005]. Statements resting on them (bare-sheet thickness 2.7 nm and D = 0.7 nm; 1D vanishing coupling; the distributed-dipole basis) are marked as unverified.
- Refs. 47 and 48 (reference QYs 0.91 and 0.93; records checked, texts not opened) [C-011, C-012], ref. 30 (a book) [C-013] and ref. 33 (record checked, text not opened) [C-010] were not opened.
- Benchmarks named in the checklist (Sapsford 2006; Brouwer 2011; Stryer and Haugland 1967) had their records checked and their texts not opened [C-006, C-007, C-008]; Kuhn 1970 is named as relevant uncited work, record checked, content unverified [C-009].

## 7. Methods

Sound: the donor-only and acceptor-only controls; PLE next to emission; standard addition; the QY formulas and the efficiency formulas; the correctness of the dipole-plane algebra. Gaps (Phase 5): no binding control (Topic 1); separation estimated (Topic 2); loading ratios without uncertainty or a measured TDBC content (Topic 3); no replicates or error bars on any headline number (Topic 4); the direct-excitation scaling and the 10x axis mismatch (Topic 5); single-exponential decay close to the response (Topic 6); QY practice and the unstated extinction coefficient (Topic 7); the model's regime and its link to data (Topic 8); no data availability (Topic 9).

## 8. What would settle the open questions

The smallest set that would resolve the Major findings:
1. A shell-thickness series (for example four thicknesses from 2 to 10 nm) with efficiency or lifetime against z on log-log axes (I-2, I-3, I-4).
2. A control with unreactive ATTO 590 (acid form) at matching loading and the same filtration, plus wash tests (I-1).
3. A numerical lattice summation of the near-field couplings for finite-coherence domains, and a coherence-size estimate from the J-band width against temperature (I-3).
4. A second acceptor species and a spatially resolved PL test of transport (I-4).

Also: the extinction coefficient and its source, ρ_A and layer count, replicates with uncertainties for all four loadings, a bi-exponential fit of the construct decay with the measured response, and a data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Silica encapsulation preserves the J-aggregate excitonic properties | established |
| A-02: acceptor functionalization at a defined separation | established in part |
| A-04: covalently attached ATTO 590 | established in part |
| B-05: mutually consistent steady-state evidence for energy transfer | established |
| C-04: steady-state efficiencies of 75-81% | established |
| C-09: time-resolved data confirm an additional donor decay pathway | established |
| D-06: k_ET = 4.77 × 10^10 s^-1 and E about 91% | established in part |
| E-03: a generalized Förster model predicting 1/z^4 | established |
| F-01: the experiment is a critical test of the theory | established in part |
| F-02: modular building blocks; excitation captured, transported and redistributed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Silica encapsulation preserves the J-aggregate excitonic properties | 2 | Supported | none | Medium |
| A-02 | Acceptor functionalization at a defined separation | 2 | Partially Supported | Major | Medium |
| A-03 | LC-MS confirms the ATTO 590-APTES conjugate | 1 | Supported | none | High |
| A-04 | Covalent attachment of ATTO 590 | 2 | Partially Supported | Major | Medium |
| A-05 | Sheet morphology retained after silica growth | 1 | Supported | none | Medium |
| A-06 | Morphology preserved after ATTO 590 attachment | 1 | Supported | none | Medium |
| A-07 | Average thickness 8.9 nm | 1 | Partially Supported | Minor | Medium |
| A-08 | Loading ratios 90:1 to 19:1 | 1 | Partially Supported | Minor | Medium |
| B-01 | J-band unchanged on adding ATTO 590 | 1 | Supported | none | High |
| B-02 | Correlated donor loss and acceptor gain | 1 | Supported | none | High |
| B-03 | Donor excitation feature in the acceptor-monitored PLE | 2 | Supported | none | High |
| B-04 | Loading dependence argues against static perturbation | 2 | Supported | none | Medium |
| B-05 | Mutually consistent steady-state evidence for energy transfer | 2 | Supported | none | High |
| C-01 | Donor quenching efficiency 79% (peak), 75% (area) | 1 | Supported | none | Medium |
| C-02 | Sensitized-emission efficiency about 76% | 1 | Supported | none | Medium |
| C-03 | QY-corrected sensitization efficiency 81% | 1 | Supported | none | Medium |
| C-04 | Steady-state efficiencies of 75-81% in solution | 2 | Supported | none | Medium |
| C-05 | Donor lifetime 207 ps shortened to 93 ps | 1 | Supported | none | Medium |
| C-06 | Lifetime-derived efficiency 55% | 1 | Supported | none | Medium |
| C-07 | Heterogeneity explains the lifetime and steady-state discrepancy | 2 | Unsupported | Minor | Medium |
| C-08 | Three independent observables | 1 | Partially Supported | Minor | High |
| C-09 | Time-resolved data confirm an additional donor decay pathway | 1 | Supported | none | Medium |
| D-01 | Quantum yields ΦD = 0.94 and ΦA = 0.70 | 1 | Supported | none | Medium |
| D-02 | Spectral overlap J = 3.57 × 10^15 M^-1 cm^-1 nm^4 | 1 | Partially Supported | Minor | Low |
| D-03 | Shell thickness about 3.1 nm per side | 1 | Partially Supported | Minor | Medium |
| D-04 | Effective donor-acceptor separation 3.9 nm | 2 | Partially Supported | Major | Medium |
| D-05 | Acceptor areal density 0.038 nm^-2 | 2 | Partially Supported | Minor | Medium |
| D-06 | Predicted k_ET = 4.77 × 10^10 s^-1 and E about 91% | 2 | Partially Supported | Major | Medium |
| D-07 | "Upper theoretical estimate" | 2 | Partially Supported | Minor | Medium |
| E-01 | Coupling vanishes for infinite coherence | 1 | Supported | none | High |
| E-02 | z^-4 dependence from the dipole-plane integral | 1 | Supported | none | High |
| E-03 | A generalized Förster model predicting z^-4 | 2 | Supported | none | Medium |
| E-04 | Distance regimes and a turnover with coherence size | 2 | Partially Supported | Minor | Medium |
| F-01 | The experiment is a critical test of the Förster theory and its generalization | 2 | Partially Supported | Major | High |
| F-02 | Modular building blocks; excitation captured, transported and redistributed | 2 | Partially Supported | Major | High |
| F-03 | Novelty | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gaudreau et al., Nano Lett. 13, 2030 (2013), arXiv:1301.4681 | full_text | confirmed |
| C-002 | Cao, J. Phys. Chem. Lett. 13, 10943 (2022), arXiv:2201.12117 (paper ref. 50) | full_text | confirmed |
| C-003 | Thanippuli Arachchi et al., ACS Nano 18, 20422 (2024) (paper ref. 23) | metadata | unverified |
| C-004 | Chuang, Knoester, Cao, J. Phys. Chem. B 118, 7827 (2014) (paper ref. 32) | metadata | unverified |
| C-005 | Sumi, J. Phys. Chem. B 103, 252 (1999) (paper ref. 49) | metadata | unverified |
| C-006 | Sapsford, Berti, Medintz, Angew. Chem. Int. Ed. 45, 4562 (2006) | metadata | unverified |
| C-007 | Brouwer, Pure Appl. Chem. 83, 2213 (2011) | metadata | unverified |
| C-008 | Stryer and Haugland, Proc. Natl Acad. Sci. USA 58, 719 (1967) (paper ref. 29) | metadata | unverified |
| C-009 | Kuhn, J. Chem. Phys. 53, 101 (1970) | metadata | unverified |
| C-010 | Mathur et al., ACS Nano 15, 16452 (2021) (paper ref. 33) | metadata | unverified |
| C-011 | Rurack and Spieles, Anal. Chem. 83, 1232 (2011) (paper ref. 47) | metadata | unverified |
| C-012 | Magde, Wong, Seybold, Photochem. Photobiol. 75, 327 (2002) (paper ref. 48) | metadata | unverified |
| C-013 | Lakowicz, Principles of Fluorescence Spectroscopy, 3rd edn (2006) (paper ref. 30) | none | unverified |

## Appendix C: Limits of this review

- Publisher sites (ACS, AIP, Wiley, PNAS, De Gruyter) were not reachable from this environment, so refs. 23, 32, 49 and the checklist benchmarks C-006 to C-009 were checked at record level only.
- The extinction coefficient of ATTO 590 behind J, and the supplier's value I used for an order-of-magnitude check, were not available in the paper or opened; that check is speculation.
- Values read off plots (Fig. 2e, 3d, 3e, 4, S5, S10) carry the reading uncertainties stated in `00_extraction.md`.
- Raw data and code are not available; spectral decompositions and the streak-camera global fits could not be repeated.
- A systematic search of the literature for novelty (F-03) was not possible.
- The arXiv v1 PDF was reviewed; its SI is part of the same file. No published version exists in the arXiv record.
