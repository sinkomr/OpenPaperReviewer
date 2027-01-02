# Review of "Population of spin–orbit-split electron branches in semimetallic HgTe quantum wells"

| | |
|---|---|
| Paper | arXiv:2611.29487v1 |
| Notices on the paper | none found (arXiv listing checked) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport in a gated 32 nm HgTe quantum well and argues that both spin–orbit-split electron branches stay populated, both above the valence-band top and where electrons coexist with holes. The central observation largely stands: two Shubnikov–de Haas frequencies appear in the overlap region and their densities add to roughly the measured electron density (C-03). Three broader statements need narrowing. The abstract generalizes from one well width; the "contrary to the idealized model" contrast is not tied to a computed prediction; and the self-consistent calculation underestimates the density by about 40–50 % near −3.75 V. A smaller point: a statement that such oscillations were not reported before conflicts with an earlier preprint that shares five of the six authors.

**In plain language.** In a thin layer of mercury telluride, electrons can come in two slightly different "spin" groups, and the question is whether one group disappears when the gate voltage is turned down. The measurements show both groups over much of the range studied. The claims about how general this is, and how well theory matches it, go further than the data.

## 2. What the paper establishes

- The Hall resistance is linear at low field, and at positive gate voltage the two SdH densities add to the Hall density within a few percent (B-01, B-03). This is a clean check that each peak is one spin-resolved branch.
- Oscillations from electrons become visible in the overlap region after background subtraction (C-01).
- Two branch densities appear in the overlap region, most clearly from about −2.5 to −0.75 V (C-03).
- With κQW = 40 the calculation follows the branch densities at positive voltage; κ is fitted there (D-02).
- The semimetallic overlap for wide wells is established background (A-01).
- Good practice: two-carrier fits are shown over two field ranges with their parameters, and the paper states that the fitted n should be treated with caution at small overlap.

## 3. Main problems

### 3.1 Critical

No finding is Critical.

### 3.2 Major

#### I-1: The generalization goes beyond one structure (E-01)

The abstract speaks of semimetallic wells in general. Only a 32 nm well is shown, and the number of structures is not given. The conclusions do name 32 nm. Splitting and overlap depend on width, and the wide wells said to be taken as single-spin are 70–80 nm. A second width, or wording limited to 32 nm, would resolve this.

#### I-2: The contrast with the idealized model is not made quantitative (E-02)

The idealized model empties the gate-side branch at "a certain value" of Vg, which is never given for this sample, and no such curve is plotted. The only density given, a total near 0.5×10^11 cm^-2 (A-04), is the paper's own extrapolation from reference [8] (not reached), not the idealized model's prediction. The clear two-peak data lie at 0.8–1.1×10^11; points near 0.5×10^11 are weak. The data do rule out strictly single-spin states at 0.8–1.1×10^11 in this well. Overlaying the idealized prediction on Fig. 8 would settle how strong the contrast is.

#### I-3: Agreement with the calculation fails at strong negative gate voltage (D-03)

At −3.75 V the calculated sum is about 0.28×10^11 cm^-2 against 0.49 (SdH) and 0.55 (two-carrier). The calculated curves end near −4.5 V at about 0.07, while 0.45 is measured at −4.75 V. Agreement is reasonable from about −2.5 to −0.75 V. The caveat on two-carrier fits (p. 3) does not explain the SdH shortfall.

![Fig. 8 of the paper: measured densities and calculated curves](figures/fig8_densities.png)

*What to look at: at the left, the measured points (series 1 and 4) lie well above the dashed calculated sum; throughout, series 4 (SdH sum) lies below series 1 (two-carrier). From Fig. 8 of Minkov et al., arXiv:2611.29487v1; CC BY 4.0; cropped.*

## 4. Minor and cosmetic points

- The statement that such oscillations were not reported conflicts with arXiv:2308.01745 (five of the six authors), which assigns a low-frequency SdH component in a 32 nm well at Vg = −4 V to electrons coexisting with holes (C-001), and with low-field SdH electron densities below the valence-band edge in the paper's reference [12] (C-002). Neither reports two resolved branches, and no conclusion depends on the statement (C-05).
- The Vg labels of Fig. 4 are 0.25 V above the gate voltages of the same densities in Fig. 3 (B-02).
- Fig. 6(a) plots the open symbols at density values, omits fitted voltages and has one outlying point (B-07).
- The two-carrier fits miss Rxx near zero field by about 30 % at −1.75 V; the text says −0.75 V for that panel (B-04).
- It is n − p, not n and p, that follows 0.44 + 1.0 Vg; the Fig. 3 caption says n + p (B-05).
- No capacitance value supports the slope agreement (B-06).
- The SdH sum is below the two-carrier density at every voltage read, by 33 % at −2.75 V (C-04).
- Two peaks are not distinguishable at −0.5 V, and separations are only 1.4–1.6 times the FFT resolution (C-02).
- The calculation has a further input, the symmetric-well density (D-01).
- References [11] and [12] do not give a reason for κQW = 40 (D-04), and the valence-band argument has no estimate (D-05).
- Fig. 2's legend gives the same density twice (A-02).
- The earlier results on branch persistence and the 0.5×10^11 estimate rest on reference [8], which was not reached (A-03, A-04).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[1] supports the calculation method and shows that it takes the symmetric-well density as input. [4] supports its background use. [11] and [12] discuss other effective dielectric constants (lower for surface states; a fitted 80) without explaining 40 here. [8] and [10] could not be read. Two uncited works bear on the claims: arXiv:2308.01745 (C-001; claim C-05) and Aleshkin et al. (C-006) on negative electron polarizability in HgTe wells, which lowers the well's dielectric constant by up to 10–15 % (D-05).

## 7. Methods

The SdH analysis is convincing where the Hall density checks it and marginal in the overlap region. The two-carrier fits are transparent but lack parameter uncertainties. Gate voltages disagree between figures. The calculation inputs are incomplete. The number of structures is missing, and there is no data statement.

## 8. What would settle the open questions

No Critical finding exists. In order of weight for the Major ones:

1. Plot the idealized-model n1(Vg), n2(Vg) on Fig. 8, and take SdH data to lower density.
2. Repeat in a second well width, or limit the abstract to 32 nm.
3. Report residuals between data and calculation below −2.5 V with uncertainties, and list all calculation inputs.
4. Show spectra for several field windows, backgrounds and temperatures in the overlap region.
5. Restate the novelty statement against arXiv:2308.01745 (a Minor point).
6. Correct the gate voltages in Figs. 4 and 6.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: both branches populated in both regimes | established |
| D-03: calculation agrees at negative and positive Vg | established in part |
| E-01: holds for semimetallic wells generally | established in part |
| E-02: contrary to the idealized model | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | semimetallic overlap above 14–15 nm | 1 | Supported | none | Medium |
| A-02 | calculated wave functions at two densities | 1 | Partially Supported | Cosmetic | High |
| A-03 | branches persist toward neutrality in earlier work | 2 | Cannot Evaluate | Minor | Low |
| A-04 | predicted disappearance near 0.5×10^11 cm^-2 | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Hall resistance linear at low field | 1 | Supported | none | High |
| B-02 | beats and two peaks at positive gate voltage | 1 | Partially Supported | Minor | High |
| B-03 | n1 + n2 equals the Hall density | 1 | Supported | none | High |
| B-04 | two-carrier model describes the data well | 1 | Partially Supported | Minor | High |
| B-05 | n and p follow 0.44 + 1.0 Vg | 1 | Contradicted | Minor | High |
| B-06 | slope agrees with gate capacitance | 1 | Unsupported | Minor | Medium |
| B-07 | mobility rises smoothly with density | 1 | Partially Supported | Minor | High |
| C-01 | oscillations visible after background subtraction | 2 | Supported | none | Medium |
| C-02 | two peaks clearly distinguishable | 2 | Partially Supported | Minor | Medium |
| C-03 | both branches populated in either regime | 2 | Supported | none | Medium |
| C-04 | two-carrier density matches n1 + n2 | 2 | Partially Supported | Minor | Medium |
| C-05 | such oscillations not reported before | 2 | Contradicted | Minor | High |
| D-01 | only one parameter in the calculation | 1 | Partially Supported | Minor | Medium |
| D-02 | κ = 40 fits better than 20.5 above the band edge | 2 | Supported | none | Medium |
| D-03 | good agreement on both sides | 2 | Partially Supported | Major | High |
| D-04 | reasons for the dielectric constant discussed in [10–12] | 1 | Partially Supported | Minor | Medium |
| D-05 | valence-band-top quantization may raise κ | 2 | Unsupported | Minor | Medium |
| E-01 | both branches populated in semimetallic wells | 2 | Partially Supported | Major | Medium |
| E-02 | contrary to the idealized model | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Minkov et al., arXiv:2308.01745 | full_text | confirmed |
| C-002 | Ziegler et al., Phys. Rev. Research 2, 033003 (preprint read) | full_text | confirmed |
| C-003 | Minkov et al., Phys. Rev. B 106, 085301 (preprint read) | full_text | confirmed |
| C-004 | Brüne et al., Phys. Rev. X 4, 041045 (preprint read) | full_text | confirmed |
| C-005 | Kozlov et al., Phys. Rev. Lett. 112, 196801 (preprint read) | full_text | confirmed |
| C-006 | Aleshkin et al., Physica E 128, 114606 (preprint read) | full_text | confirmed |
| C-007 | Minkov et al., Fiz. Tekn. Poluprov. 58, 434 (2024) | none | unverified |
| C-008 | Andlauer and Vogl, Phys. Rev. B 80, 035304 | metadata | unverified |
| C-009 to C-014 | The paper's references [2], [3], [5], [6], [7], [9] (record check only; no statement rests on their content) | metadata | unverified |

## Appendix C: Limits of this review

- Reference [8] was not reached; reference [10] was confirmed only as a record.
- References [1], [4], [11], [12] and Aleshkin et al. were read as arXiv preprints, not as published.
- Values from figures were read by eye or from pixel positions at 400 dpi; no numerical data are available.
- The calculations were not rerun.
- The literature search for the novelty claim was limited to a few web searches and the works they and the reference list led to.
- The checklist benchmarks for two-carrier fitting and degeneracy are reviewer judgement, not verified sources.
