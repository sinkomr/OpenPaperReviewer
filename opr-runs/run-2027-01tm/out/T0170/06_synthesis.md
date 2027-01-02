# Review of "Superconducting PdTe Thin Film Via Topotactic Transformation, Toward Topological Superconductors"

| | |
|---|---|
| Paper | arXiv:2605.20437v1 |
| Notices on the paper | none found on arXiv or Crossref; publisher page not reachable |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Pd deposited with little Te on a PdTe2 buffer on sapphire gives oriented PdTe films with Tc up to 4.4 K. That result holds: diffraction, microscopy, composition and transport agree (A-03, A-04, A-05, B-01, B-02). The main limitation concerns the claim of two-dimensional superconductivity from dimensional confinement (C-02). The critical field is strongly anisotropic, but the fit needs a superconducting thickness of 12.5 nm while the film is about 40 nm, and the patterned device used has Tc near 3.7 K, not 4.4 K. No headline claim fails outright. Several secondary statements need correction, among them the unqualified "first" superconducting PdTe films (F-05).

**In plain language.** The authors made thin crystalline layers of a material that superconducts, and the evidence that they made it is good. They also say the layers behave like a flat, two-dimensional superconductor because they are thin. The measurements show strongly direction-dependent behaviour, but their own numbers suggest only about a third of the film thickness fits that picture, and the test piece behaved differently from the other films.

## 2. What the paper establishes

- MBE-grown, superconducting, oriented PdTe films (A-01 to A-04), with NiAs-type stacking seen by XRD and STEM.
- A PdTe2 buffer overgrown with Pd-rich flux converts to PdTe throughout (A-05, D-08), with third-order RHEED peaks and vanishing PdTe2 XRD peaks marking completion at r ≤ 0.25–0.3 (D-02, D-03).
- A composition series of 11 films: Tc 4.3–4.4 K for r ≤ 0.25 and 2.2–2.85 K for r = 0.3–2, with a repeat at two points (B-06, B-07, D-11).
- Zero resistance at 4.37 K, onset 4.43 K, comparable to bulk reports (B-01, B-02); Tc changes by under 0.1 K after three months in air in one film (B-04).
- STEM of both end members and of a two-phase intermediate film (D-12, D-13).
- A hedged outlook that the films are a promising platform for topological superconductivity (F-07); no topological property of the films is measured.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Two-dimensional behaviour from confinement is only partly shown (C-02)

What is shown: B∥ab is about an order of magnitude above B∥c, and B∥ab(T) is close to (1 − T/Tc)^½, as for a thin superconducting layer.

What is not: that the film is that layer.

- The fit needs d = 12.5 nm (Table S1), or about 15 nm if B∥c is read at the 50 % point (reviewer refit). The film is about 40 nm (Fig. 1a caption; about 37 nm from the 32 nm buffer plus the added Pd, a reviewer estimate; the Hall curves also reproduce with 40 nm).
- With d = 37–40 nm and the tabulated D1, B∥ab at T/Tc = 0.5 would be about 0.6–0.7 T, not the 2.0 T measured (reviewer calculation).
- ξ from B∥c is about 33 nm, comparable to 40 nm.
- The zero-field transition of the Hall-bar device (Fig. S3) is near 3.7 K, against 4.4 K in Figs. 1 and 3. The paper does not mention this. Its thickness is not given.

The strongest reply is that a thin layer dominates, or that the device is thinner; either would be an important property of the sample and neither is stated. Settled by the device thickness, angle-dependent Bc2 or BKT analysis, and a thickness series.

#### I-2: "First" superconducting PdTe films conflicts with the introduction (F-05)

The conclusions say the first high-quality superconducting PdTe films were developed. The introduction says bulk-like Tc was already reported on PLD-grown films (ref. [25], p. 2). A 2025 study the paper does not cite reports wafer-scale superconducting PdTe films with Tc = 4.45 K, made by tellurizing Pd [C-015], and superconducting PdTe flakes are reported too [C-009, C-010]. Restating the claim as "first MBE-grown" would resolve it; this review found no earlier report of that. It does not affect the growth result.

## 4. Minor and cosmetic points

- C-01: "10 times" depends on temperature; the criterion is unstated, and the B∥ab points follow the 50 % point while the B∥c points sit at roughly 1–30 % of the normal resistance (assumes 0.02 T field steps in Fig. S3a).
- C-03: Eq. 1 has a missing factor 2, a wrong sign in λ0 (imaginary as printed), U(ηH) for U(ηh); the Table S1 column 0.627 is √(λ12λ21)/λ11. With the correct model the tabulated values follow the B∥c points with Tc = 4.4 K (rms about 5–8 %) but lie about 20 % low with the device's 3.75 K; the B∥ab points do not discriminate.
- C-04: no single-band fit is shown; this review's refit of points read from Fig. 1c follows them to rms 3–11 %, against 4–7 % with two bands.
- C-05: η = 0.21 is weakly constrained and has no uncertainty.
- E-02: l/w = 1.2 conflicts with a 25 μm long, 30 μm wide channel (a factor 1.44 in ρxx if the dimensions are right); thickness not stated; no uncertainties.
- D-15: the 4.6 % and 2.6 % strains are sine ratios of the angles; with fixed in-plane spacing the same angles give about 11 % and 7 %.
- D-07: Tc is not continuously tunable; Fig. 3b has a step from 4.4 to 2.84 K.
- D-14: a Tc between the end values does not show a transparent, proximity-coupled interface; r3 shows no transition above 1.9 K.
- D-04, D-05: interstitial Te is not measured; RRR recovers while the XRD shift persists.
- D-09: the Pd-insertion mechanism is plausible; Te loss is not examined.
- D-10: AFM cannot identify the islands as Pd.
- D-16: "no other second phases" rests on (00n) scans.
- A-06: the failed direct-growth data are not shown.
- A-07: a 1991 study reports MBE-grown PdTe(001) films [C-007].
- B-03: RRR = 10 is about a quarter of bulk values (≈ 39–43).
- B-05: the cited FeSe study supports capping, not a "few days" time scale.
- F-02: several sources attached to "likely conventional" pairing argue otherwise.
- F-06: STM results are announced, not shown.
- D-06 (cosmetic): figures give 2.8 K, text 2.7 K.

## 6. References

All 32 records match. Vashist [13] and Gurevich [31] were read in full; they support the inputs, with the transcription errors above. Chapai [17] supports bulk Tc and band count but argues for unconventional pairing. Obata [30] supports the need for capping only in general. The statement about Chen [25] (bulk-like Tc on PLD films) could not be checked beyond the abstract. [32] could not be checked for the lattice constant. Not cited but bearing on priority claims: superconducting PdTe films by Pd tellurization [C-015] and MBE-grown PdTe(001) films from 1991 [C-007]. The SI writes "V. Amit" for Vashist and dates Gurevich 2023. References [1]–[12], [18]–[21], [26]–[29] were checked for record only.

## 7. Methods

XRD, STEM, RBS and transport agree on the phase of the optimized films, and the Tc trend across 11 films is large and clear. Gaps: no uncertainties on derived quantities; Bc2 criterion, field values, device thickness and device Tc not stated; Hall geometry inconsistent; phase purity tested only along c; no deposited data or code.

## 8. What would settle the open questions

1. **Smallest set for I-1:** thickness and zero-field Tc of the Hall-bar film, and one stated Bc2 criterion applied to both directions.
2. Angle-dependent Bc2 and current–voltage (BKT) data, on two or more thicknesses.
3. Corrected Eq. 1 and Table S1, λ11, the Tc used, and single- against two-band residuals.
4. Correct Hall-bar geometry and fit uncertainties.
5. Direct interface spacing profiles; off-axis XRD.
6. Restated priority claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: NiAs-type structure | established |
| A-04: superconducting PdTe films by MBE | established |
| A-05: PdTe from a PdTe2 buffer by Pd-rich overgrowth | established |
| B-01: sharp transition, 4.43 K onset | established |
| B-02: comparable to bulk | established |
| B-04: air stability | established |
| C-02: two-dimensional superconductivity from confinement | established in part |
| F-07: promising platform (suggestion) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RHEED symmetry | 1 | Supported | — | High |
| A-02 | RBS stoichiometry | 1 | Supported | — | Medium |
| A-03 | NiAs-type structure | 1 | Supported | — | High |
| A-04 | MBE growth of superconducting films | 2 | Supported | — | High |
| A-05 | Transformation route | 2 | Supported | — | Medium |
| A-06 | Direct growth fails | 1 | Cannot Evaluate | Minor | High |
| A-07 | Earlier growth gave only PdTe2 | 1 | Contradicted | Minor | Medium |
| B-01 | Sharp transition | 2 | Supported | — | High |
| B-02 | Comparable to bulk | 2 | Supported | — | High |
| B-03 | RRR as a quality measure | 1 | Partially Supported | Minor | High |
| B-04 | Air stability | 1 | Supported | — | Medium |
| B-05 | Fe-based films degrade in days | 1 | Partially Supported | Minor | Medium |
| B-06 | Bulk-like Tc for r ≤ 0.25 | 2 | Supported | — | High |
| B-07 | Reproducibility | 1 | Supported | — | Medium |
| C-01 | Anisotropy factor | 2 | Partially Supported | Minor | Medium |
| C-02 | Two-dimensional superconductivity | 2 | Partially Supported | Major | Medium |
| C-03 | Two-band WHH fit | 1 | Partially Supported | Minor | High |
| C-04 | Single band fails | 1 | Unsupported | Minor | Medium |
| C-05 | Diffusivity ratio | 2 | Unsupported | Minor | Medium |
| D-01 | Lattice constant saturates | 1 | Supported | — | Medium |
| D-02 | Surface reconstruction | 1 | Supported | — | High |
| D-03 | PdTe2 peaks vanish | 1 | Supported | — | High |
| D-04 | Interstitial Te | 2 | Unsupported | Minor | High |
| D-05 | Cause of the RRR drop | 2 | Unsupported | Minor | Medium |
| D-06 | Tc step at r = 0.3 | 1 | Partially Supported | Cosmetic | High |
| D-07 | Continuously tunable Tc | 2 | Contradicted | Minor | High |
| D-08 | Whole film transforms | 2 | Supported | — | Medium |
| D-09 | Pd diffusion mechanism | 2 | Partially Supported | Minor | Medium |
| D-10 | Pd clusters on r0 | 1 | Partially Supported | Minor | High |
| D-11 | Tc–RRR correlation | 1 | Supported | — | Medium |
| D-12 | End-member stacking in STEM | 1 | Supported | — | High |
| D-13 | Two phases at r = 0.5 | 2 | Supported | — | Medium |
| D-14 | Proximity coupling | 2 | Unsupported | Minor | Medium |
| D-15 | Interface strain | 2 | Unsupported | Minor | Medium |
| D-16 | No other phases | 1 | Partially Supported | Minor | High |
| E-01 | Consistency with single-crystal bands | 1 | Supported | — | Medium |
| E-02 | Carrier densities and mobilities | 2 | Partially Supported | Minor | Medium |
| F-01 | PdTe as Dirac semimetal | 1 | Supported | — | Medium |
| F-02 | Conventional pairing suggested | 2 | Unsupported | Minor | Medium |
| F-03 | Bulk gap-structure literature | 1 | Supported | — | Medium |
| F-04 | Lattice match for heterostructures | 1 | Supported | — | Low |
| F-05 | First superconducting PdTe films | 2 | Contradicted | Major | High |
| F-06 | STM results to follow | 2 | Cannot Evaluate | Minor | High |
| F-07 | Promising platform | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gurevich | full_text | confirmed |
| C-002 | Vashist | full_text | confirmed |
| C-003 | Chapai et al. | full_text | confirmed |
| C-004 | Yang et al. | abstract | confirmed |
| C-005 | Yadav et al. | abstract | confirmed |
| C-006 | Zhao et al. | abstract | confirmed |
| C-007 | Yata et al., Synthesis of Pd–Te intermetallic compound films on 2H–MoS2(0001) by molecular beam epitaxy | abstract | corrected |
| C-008 | Chen et al. | abstract | confirmed |
| C-009 | Niu et al. | abstract | confirmed |
| C-010 | Du et al. | abstract | confirmed |
| C-011 | Wang et al. | full_text | confirmed |
| C-012 | Obata et al. | full_text | confirmed |
| C-013 | Karki et al. | abstract | confirmed |
| C-014 | Liu et al. | abstract | confirmed |
| C-015 | Huang et al. | full_text | confirmed |

## Appendix C: Limits of this review

- Every source the review relies on was opened, some only as abstracts. The paper's statement about what [25] reports (bulk-like Tc, PLD) could not be checked beyond the abstract, and F-05 leans on the paper's own sentence about it. [32]'s lattice constant was not in its abstract.
- Several sources were read as abstracts or preprints (Appendix B). A-07 rests on an abstract.
- Plot readings are by eye or simple pixel sampling of raster figures. Only the end fields are labelled in Fig. S3, and panel a shows eleven traces for 0–0.18 T; the criterion finding assumes 0.02 T steps for B∥c.
- The Bc2 refits use points read from Fig. 1c, unweighted relative residuals, and coupling constants from [13].
- Raw data and code are not available. The publisher's page was not reachable; the journal version was only spot-checked.
- Fig. S7 was not examined as an image; statements about it rest on its caption and the text.
