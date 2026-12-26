# Review of "Fully Gapped Superconductivity in the Nonsymmorphic Centrosymmetric Superconductor In2Bi"

| | |
|---|---|
| Paper | arXiv:2610.22917v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, magnetization, tunnel-diode penetration depth and specific heat on In2Bi and concludes that it is a type-II, strongly coupled, fully gapped s-wave superconductor in the dirty limit. The bulk transition near 5.7-5.9 K, the upper critical field far below the Pauli limit, type-II behaviour and the absence of evidence for nodes down to about 0.26 Tc hold. Several quantitative results do not follow from the paper's own inputs: the penetration depth of 101.9 nm (its own Hc1 and ξ give about 71 nm, or about 61 nm after correcting the demagnetization step), the specific-heat curve labelled 2Δ0/kBTc = 4.05 (it is not that model with the quoted γn, and it implies that about a third of γn stays normal), and the Debye temperature (atom count doubled). The dirty limit is not examined. The single most important reason is that the abstract's penetration depth contradicts the paper's own equation and critical fields.

**In plain language.** The measurements probably show an ordinary kind of superconductor with no holes in its energy gap. Several of the numbers calculated from the measurements are wrong or cannot be reproduced. The claim that the material is "dirty" is not tested.

## 2. What the paper establishes

- A bulk, sharp superconducting transition seen by four probes (A-03, A-08, B-01, C-01), with full diamagnetic shielding at 10 Oe.
- Hc2(0) of about 0.2-0.26 T, criterion-dependent, far below the Pauli limit, and ξ of about 35-41 nm (B-05, B-08, B-09, B-10).
- Type-II behaviour (B-15), and a normalised Hc1(T) that a nodeless single-gap curve describes (B-16).
- Δλ(T) that over 0.26-0.53 Tc fits an exponential better than T or T², which disfavours line nodes (narrower form of C-03, C-04); a clear specific-heat jump near 17 mJ mol⁻¹ K⁻², and an entropy-conserving Cel curve of single-gap form (narrower form of D-10).
- Strong electron-phonon coupling is likely (narrower form of D-09, E-02); independent work on In2Bi reaches the same class (C-002).
- The crystal symmetry and prior-work statements (A-01, E-06, E-08) and the suppression of superconductivity at 3000 Oe (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Penetration depth does not follow from the paper's critical fields (B-13, B-14, C-02, C-05)

Eq. 7 with λ = 101.9 nm and ξ = 35.43 nm gives Hc1 = 247 Oe, not 391.83 Oe. The stated Hc1 requires λ = 70.7 nm (κ = 2.0). The only cited single-crystal study reports about 65 nm (C-001), against the paper's statement that its values agree with previous reports (B-14). The paper's own gap fits are reproduced with about 70 nm (3.82) and 62 nm (4.02, and Fig. 5b), not with 101.9 nm, which therefore looks like a calculation or reporting error. Resolution: recompute λ, κ and both gap fits from one stated λ(0), with uncertainty.

### 3.2 Major

#### I-2: The specific-heat fit does not use the stated parameters (D-10)

With α = 2.025 and γn = 10.62 the α-model [C-004] requires ΔC/T → -10.6 as T → 0 and a jump of about 19-20 mJ mol⁻¹ K⁻². Fig. 7 shows -7.1 and 17. The curve conserves entropy and matches an α-model with α ≈ 2.2 and a superconducting coefficient near 7.2, leaving about a third of γn as a residual linear term (digitised values). A normal fraction, a second gap or a normal-state subtraction problem could cause this. Resolution: state all fit parameters and compare these alternatives.

#### I-3: The dirty limit is asserted without analysis (E-03)

No mean free path or coherence-length comparison is given. Rough estimates made for this review point in opposite directions (free-electron l ≈ 40 nm against ξ0 of order 200 nm; dirty-limit Hc2 slope under a third of the measured one). The other conclusions do not depend on the qualifier. Resolution: carrier density from Hall data, l and ξ0.

#### I-4: Demagnetization correction and Hc1(0) (B-11, B-12)

The paper's own relation gives Hc1 = Hexp/(1-N), but the printed correction is Hexp/(1+N); N = 0.062 is not what the stated dimensions give (0.102 by Aharoni's expression, 0.117 by C-006). If the printed formula was applied, Hc1(0) becomes about 463 Oe.

#### I-5: Normal-state specific heat and Debye temperature (D-02, D-03, D-08, D-09)

The quoted γn, β, δ give 1340 at T² = 97 K² against 770 plotted (δ has the wrong sign), and the dashed fit, made above Tc, extrapolates well above the 3000 Oe data at low T. θD = 106 K uses six atoms per formula unit; with three it is 84 K, which raises McMillan's λ from 1.05 to 1.22. ΔC/γnTc = 1.61 depends on an unsecured γn.

#### I-6: Gap symmetry and power laws (C-03, C-04)

Only T² is compared. A free power law with n ≈ 3.3-3.9 fits the digitised data as well as the exponential, and below 0.35 Tc alone even low powers do. The full window still argues against line nodes, but does not establish s-wave symmetry; data stop at 0.26 Tc.

#### I-7: Agreement of gap values, single gap and multiband (E-01, E-02, E-04)

Gap values span 3.47-4.05 without uncertainties, three of them resting on unstated or inconsistent inputs. No two-gap fit is made, so multiband superconductivity reported for single crystals (C-001) is not argued against by these data, although C-002 reports a single gap for its own In2Bi sample.

## 4. Minor and cosmetic points

- Sample called both single crystal and polycrystalline (A-02); a weak unindexed XRD reflection near 31.6° (A-04).
- T² resistivity attributed to electron-electron scattering without test (A-05); single-crystal comparison without values (A-06).
- Bloch-Grüneisen parameters: ρ0 = 2.21 exceeds ρ(7 K) ≈ 1.3 µΩ cm and the R value needs a negative T² term (A-07).
- “Consistent with the previous reports” for λ and κ is not borne out by the cited single-crystal study (B-14). ZFC-FC splitting is pinning, not type-II evidence (B-02); In5Bi3 kink figure not supplied (B-03); WHH curve not shown (B-04); unnamed "previous report" (B-06); GL fit taken as evidence of mechanism (B-07).
- N(EF) inherits γn (D-04); λ = 0.67 and 1.05 both quoted (D-05); Fermi energy assumes one carrier per formula unit (D-06); Debye fit is rough (D-07).
- Multiband statement attributed to first-principles calculation (E-05); "ongoing debate" not documented (E-07).
- Reference list: [13] does not fit the sentence it supports; titles of [25] and [26] carry extra compound names; [25] has an author correction.
- Cosmetic: "G = 2.27 /Hz" lacks a length unit; typos ("pricipal", "consistily", "Penettration", "samle").

## 6. References

[24] (C-001) supports the surface-state statements in part and reports λ, κ and Hc2 that differ from this paper's. [29] (C-003) could not be read. 33 of 34 records with identifiers matched and the other differs only in a diacritic. Uncited relevant work: C-002, strong-coupling analysis of In2Bi.

## 7. Methods

Sound: inert-atmosphere handling, bulk shielding, a smooth high-resolution Δλ(T), a resolved, entropy-conserving calorimetric transition, four independent probes. Gaps: phase analysis; demagnetization; λ(0) and calibration in the TDO analysis; normal-state calorimetry and undisclosed Cel fit parameters; no uncertainties; no data or supplement.

## 8. What would settle the open questions

1. Smallest set for the main findings: one stated λ(0) with recomputed κ and Fig. 5 fits (Critical); the Fig. 7 fit parameters; Hall carrier density for the mean free path.
2. Raw Hc1(T) with corrected demagnetization.
3. Normal-state calorimetry refit with three atoms per formula unit.
4. Δλ and C below 0.5 K; two-gap versus single-gap comparison.
5. Rietveld refinement and the supplementary air-exposure figure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Values read from Fig. 2a agree. | established |
| B-08: Onset-criterion values agree; spread with criterion is stated. | established |
| B-09: Arithmetic correct; margin is large. | established |
| B-10: Follows from Hc2 by Eq. 5. | established |
| B-13: 101.9 nm does not satisfy the paper's own equation with its own Hc1 and ξ. | contradicted |
| B-15: Holds with corrected κ. | established |
| C-03: Only T² was tested; a free power law fits equally well. | established in part |
| C-04: Nodes disfavoured in the measured window; s-wave symmetry not determined. | established in part |
| C-05: Figure does not correspond to the stated λ(0); gap value is λ(0)-dependent. | established in part |
| D-09: Strong coupling stands; 1.05 rests on a wrong θD. | established in part |
| D-10: A single-gap curve fits, but not with the stated parameters. | established in part |
| E-02: Strong coupling likely; single gap not demonstrated. | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Standard crystallography; space group agrees with cited and independent work. | 1 | Supported | none | High |
| A-02 | Methods say single crystal; elsewhere polycrystalline. | 1 | Contradicted | Minor | High |
| A-03 | Values read from Fig. 2a agree. | 1 | Supported | none | High |
| A-04 | Main phase indexed; a weak unindexed reflection and no refinement. | 1 | Partially Supported | Minor | Medium |
| A-05 | T² describes the data; electron-electron origin not isolated. | 1 | Partially Supported | Minor | Medium |
| A-06 | Comparison values and source are missing. | 1 | Unsupported | Minor | Medium |
| A-07 | Parameters exceed measured residual resistivity and do not reproduce ρ(300 K) without an unphysical term. | 2 | Contradicted | Minor | High |
| A-08 | Transitions seen in four probes. | 1 | Supported | none | High |
| B-01 | Visible in Fig. 3a with full shielding. | 1 | Supported | none | High |
| B-02 | Splitting indicates pinning; type-II is shown by other data. | 1 | Partially Supported | Minor | High |
| B-03 | Supplementary evidence absent. | 1 | Cannot Evaluate | Minor | High |
| B-04 | Underestimate is plausible; curvature and WHH curve not shown. | 1 | Partially Supported | Minor | Medium |
| B-05 | Read from the GL fits. | 1 | Supported | none | High |
| B-06 | No report named; the cited single-crystal study gives about half the value. | 1 | Unsupported | Minor | Medium |
| B-07 | Fit quality does not identify mechanism. | 2 | Unsupported | Minor | High |
| B-08 | Onset-criterion values agree; spread with criterion is stated. | 1 | Supported | none | High |
| B-09 | Arithmetic correct; margin is large. | 1 | Supported | none | High |
| B-10 | Follows from Hc2 by Eq. 5. | 2 | Supported | none | High |
| B-11 | Sign error and N not reproducible; corrected Hc1 about 18% higher. | 1 | Contradicted | Major | High |
| B-12 | Value rests on the wrong demagnetization correction. | 2 | Contradicted | Major | Medium |
| B-13 | 101.9 nm does not satisfy the paper's own equation with its own Hc1 and ξ. | 2 | Contradicted | Critical | High |
| B-14 | The cited prior work reports very different λ and κ. | 1 | Contradicted | Minor | High |
| B-15 | Holds with corrected κ. | 1 | Supported | none | Medium |
| B-16 | Fit describes the data within its assumptions. | 2 | Supported | none | Medium |
| C-01 | Seen in inset. | 1 | Supported | none | High |
| C-02 | Curve does not use the stated λ(0); 3.82 is reproduced with about 70 nm. | 2 | Partially Supported | Major | Medium |
| C-03 | Only T² was tested; a free power law fits equally well. | 2 | Partially Supported | Major | Medium |
| C-04 | Nodes disfavoured in the measured window; s-wave symmetry not determined. | 2 | Partially Supported | Major | Medium |
| C-05 | Figure does not correspond to the stated λ(0); gap value is λ(0)-dependent. | 2 | Partially Supported | Major | Medium |
| D-01 | Field exceeds Hc2 and no transition is seen. | 1 | Supported | none | Medium |
| D-02 | Quoted coefficients do not reproduce the figure and the fit misses the low-T normal-state data. | 2 | Contradicted | Major | High |
| D-03 | Atom count in the formula is twice the formula unit. | 2 | Contradicted | Major | High |
| D-04 | Correct arithmetic on an insecure γ. | 1 | Partially Supported | Minor | Medium |
| D-05 | Two incompatible values for the same quantity. | 1 | Contradicted | Minor | High |
| D-06 | Formula presumes one electron per formula unit. | 1 | Unsupported | Minor | Medium |
| D-07 | Full-range Debye fit does not independently confirm γn or the low-T θD. | 1 | Partially Supported | Minor | Medium |
| D-08 | Jump read correctly; normalisation rests on an insecure γn. | 2 | Partially Supported | Major | Medium |
| D-09 | Strong coupling stands; 1.05 rests on a wrong θD. | 2 | Partially Supported | Major | Medium |
| D-10 | Plotted curve is not α = 2.025 with γn = 10.62; a single-gap fit needs a reduced superconducting fraction. | 2 | Partially Supported | Major | Medium |
| E-01 | Spread of 16% with no uncertainties; three values rest on unstated or inconsistent inputs. | 2 | Partially Supported | Major | Medium |
| E-02 | Strong coupling likely; single gap not demonstrated. | 2 | Partially Supported | Major | Medium |
| E-03 | No analysis of mean free path is presented. | 2 | Unsupported | Major | Medium |
| E-04 | Multiband was not tested. | 2 | Unsupported | Major | Medium |
| E-05 | Multiband inference misattributed to first-principles calculation. | 1 | Partially Supported | Minor | High |
| E-06 | Matches the source. | 1 | Supported | none | High |
| E-07 | No debate is documented. | 1 | Unsupported | Minor | Medium |
| E-08 | An appropriate limit, stated by the paper. | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kuang et al. 2021 | full_text | confirmed |
| C-002 | Gandhi et al. 2017 | full_text | confirmed |
| C-003 | Lei et al. 2024 | metadata | unverified |
| C-004 | Johnston 2013 | full_text | confirmed |
| C-005 | Prozorov and Giannetta 2006 | full_text | confirmed |
| C-006 | Prozorov and Kogan 2017 (arXiv) | full_text | corrected |

## Appendix C: Limits of this review

- Supplementary material was not supplied. No numerical data: values were read or digitised from figures, with the reading uncertainties stated in the extraction.
- [29] was not read, so the comparison values it is cited for are unchecked (C-003).
- Aharoni's demagnetization expression was evaluated from the reviewer's recollection of the formula (checked by the sum rule and against C-006), not from the cited paper.
- The α-model curve used the Eq. 9 gap approximation; the parameters matched to Fig. 7 (α ≈ 2.2, γ ≈ 7.2) are approximate and degenerate to some degree.
- An older In2Bi calorimetry report found by search was on a host the session could not reach and is not used.
- Textbooks [28] and [30] were not checked.
