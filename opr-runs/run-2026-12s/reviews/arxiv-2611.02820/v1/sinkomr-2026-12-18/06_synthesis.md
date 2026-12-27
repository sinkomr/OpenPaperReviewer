# Review of "Magnetic order in Co[Cr(CN)$_6$]$_{2/3}\cdot z$H$_2$O and its interplay with correlated vacancy order"

| | |
|---|---|
| Paper | arXiv:2611.02820, version v1 (submitted 2 Nov 2026) |
| Notices on the paper | none found (arXiv listing fetched 2026-12-18: no correction, expression of concern, retraction or comment; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review; the intake question was not asked because the run is automated) |
| Method | OpenPaperReviewer 0.2.3 (skill, commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Outside sources were opened at abstract level only, except Ref. 27, which was read as its arXiv preprint (v1); the full texts of Refs. 18, 25 and 26 were behind a paywall and those of Refs. 24 and 29 were not reached. Every statement of the paper that depends on what those full texts say is marked Cannot Evaluate or carries Medium or Low confidence below.

## 1. Summary

The paper reports a neutron powder diffraction study of Co[Cr(CN)$_6$]$_{2/3}\cdot z$H$_2$O (WISH, 1.5–40 K) with SQUID and PXRD support, and a Monte Carlo (MC) study of how correlated hexacyanochromate vacancies affect ferromagnetic ordering. The experiment holds: a temperature-difference pattern shows magnetic Bragg intensity at the nuclear positions that follows an order parameter and vanishes near the SQUID T$_C$ (≈ 28 K), the data require parallel Co and Cr moments (a collinear ferromagnet, direction undetermined, as the paper says), and the lattice parameter is constant to ≈ 5 × 10$^{-5}$ across T$_C$ (C-01, C-03, D-01). The weaker part is what is built on these results. The statement that vacancy correlations do not matter for magnetism rests on a nearest-neighbour Heisenberg model run at one value of the parameter that sets the strength of correlation, with no T$_C$ extracted and with the correlation of the generated configurations not quantified (I-1); and the conclusion that the magnetostriction–proton-conduction mechanism is "not applicable" to Co[Cr]$_{2/3}$ is drawn from a sample whose hydration (in particular its interstitial water) was not measured and which was taken from a vacuum oven and evacuated, without any conductivity measurement (I-2). The single most important reason: the paper's wider conclusions outrun the sample characterisation and the simulation's scope, which the paper partly acknowledges later in Sec. 4.

**In plain language.** The authors cooled a powder of a cobalt–chromium cyanide framework and used neutrons to show directly that its magnetic moments line up in the same direction below about 28 K. They saw no change in the crystal's size at that temperature. They then ran a simple computer model suggesting that, for the same kind of material, the arrangement of missing building blocks changes the magnetic ordering only a little. The experiment is convincing; the computer model supports a narrower statement than the one the paper draws, and the sample's water content, which strongly affects this material, was never measured.

## 2. What the paper establishes

- **Magnetic Bragg scattering and long-range order (C-01, C-09).** The 1.5 K minus 40 K pattern shows intensity at the all-even nuclear reflections, with an order-parameter-like temperature dependence that goes to zero between 27 and 28 K, matching the SQUID onset (B-01). A Debye–Waller change between the two temperatures is estimated here to alter nuclear intensities by only 0.5–4.5 %, far less than the observed magnetic intensity.
- **A ferromagnetic arrangement with parallel Co and Cr moments (C-03, C-02, C-13).** Even-reflection intensity of the size observed cannot come from antiparallel moments of physical size (≤ 4 % of the parallel intensity), and the result agrees with the ferromagnetic Co–Cr coupling reported for this compound (abstract level, Refs. 18 and 29). The paper states plainly that the moment direction and the magnetic space group cannot be fixed from this powder pattern (C-04, Minor).
- **No change of the cell parameter at T$_C$ (D-01, D-03).** 15 temperatures give a constant to within ≈ 0.0005 Å (4.8 × 10$^{-5}$ relative, 1σ), a direct, well-presented null for the neutron sample.
- **Magnetometry as characterised (B-01 to B-04).** ZFC/FC curves, a ferromagnetic Weiss constant, f ≈ 1.1–1.2 recomputed, and T$_C$ ≈ 28 K are consistent with each other and with a ferromagnet.
- **The simulations, within their scope (F-01, F-03, F-05, F-07, F-09, G-03, G-04, G-05).** T$_C$ falls with vacancy fraction; the percolation number 0.136 matches Ref. 50's abstract; at x$_{vac}$ = 1/3 with A = 0.25–1.5 and logB = 0.25 the random and correlated ensembles overlap except for ≈ 0.03–0.07 in φ at 1.0 ≲ T$_{MC}$ ≲ 1.2; the ferromagnet-to-antiferromagnet mapping of the nearest-neighbour model holds.
- **Methods done well.** The difference method with the 40 K reference, the order-parameter plot next to the moment fit, the shared lattice parameter over five banks, the open statement that logB for this compound is an assumption (E-01), the statement of what the powder data cannot fix, and the deposit of the raw neutron data.

## 3. Main problems

### 3.1 Critical

No finding is rated Critical.

### 3.2 Major

#### I-1: The robustness conclusion on vacancy correlations is wider than the simulations (F-10, G-01, G-02)

*What is wrong.* The abstract states that "magnetic ordering is robust to the extent and nature of vacancy correlations" (F-10), that same-composition PBAs with different vacancy correlations "might be expected to show similar magnetic behaviour" (G-01), Sec. 4 that "detailed characterisation of vacancy correlations may therefore be unnecessary" for comparing literature data (G-02), and Sec. 1 that "any vacancy correlations present do not impact the observed magnetic behaviour" (G-07, rated Minor: a summary sentence that restates the result without "in our simulations"; the paper gives the model-scoped version in Sec. 4, p. 7). The simulations (Figs. 6, 7; Sec. 3.3.2) do the following: x$_{vac}$ = 1/3; one value of logB (0.25, the parameter that sets the effective temperature of the vacancy ensemble, B = T/J$_2$), taken from Co[Co]$_{2/3}$ in Ref. 27 and not constrained by data for this compound, although the paper quotes 0.1 and 0.4 for two samples of one other compound; A scanned from 0.25 to 1.5; one cell size (9 × 9 × 9, 4860 spins at x = 1/3); 30 configurations; one exchange constant between nearest neighbours; no T$_C$, no uncertainty and no finite-size analysis (Fig. 7 caption: "Standard uncertainties are smaller than the symbols"). So "nature" is partly scanned, "extent" is not, the amount of correlation in the generated ensembles is not quantified (no pair fraction, Warren–Cowley parameter or calculated diffuse scattering), and "minor" is judged by eye (φ differences of ≈ 0.03–0.07 near T$_{MC}$ ≈ 1.1, which is a shift in the transition of ≈ 3 % of T$_{MC}$, my estimate from the figure). Mean-field reasoning (a calculation here) gives the same null result without any simulation, because with nearest-neighbour coupling the mean coordination is fixed by x$_{vac}$ and not by the arrangement, so the simulation tests only fluctuation effects far from the percolation threshold (0.864). The real material is outside the model on a point the paper itself raises (p. 8): hydration and the coordination of Co$^{II}$ near vacancies can change the exchange and could make the magnetism depend on the vacancy distribution. The experimental half of the paper contains no pair of samples with different vacancy correlations, so G-07's "observed" has no experimental counterpart. Ref. 27's arXiv preprint (v1, read in full for this check) adds that the vacancy ensembles depend strongly on its two parameters (diffuse scattering and network topology are "an extremely sensitive function of J′ and T′"), that T′ reflects synthesis conditions, and that low T′ gives "uniform vacancy-networks and/or phase segregation", so ensembles at stronger correlation than logB = 0.25 differ qualitatively from the one simulated. The paper does state the model's limit on exchange and hydration (Sec. 4, last paragraph), and the abstract scopes the result ("This model shows … suggesting … might be expected"); that answers the exchange and hydration point and is why G-07 is Minor, but it does not answer the unscanned logB, the unquantified correlation or the absent T$_C$, which is why F-10 stays Major, and G-01 and G-02, as headline claims that stand only in a narrower form, are Major by the rubric.

*Evidence.* Fig. 7a–c; Sec. 2.5.1 and 3.3.2; Sec. 4 p. 7–8; Sec. 1 p. 2–3. Sources read at abstract level only: Refs. 18 and 29 (hydration and coordination dependence of the exchange); Ref. 27 (the vacancy model) was read as its arXiv preprint v1 (main text and captions; neither its supplementary information nor the published version was opened).

*What would resolve it.* φ(T) and T$_C$ with errors (Binder cumulants, several cell sizes) over a grid in logB (including 0.1–0.4 and stronger correlation) and A, with a measure of correlation for each ensemble; or restating the conclusion as a statement about a nearest-neighbour uniform-exchange model. An experimental test would need same-composition samples with different, measured vacancy order at matched hydration.

#### I-2: The conclusion about the proton-conduction mechanism and the undetermined hydration of the neutron sample (D-05)

*What is wrong.* The paper concludes that the proposed mechanism of "a change in unit cell volume at a magnetic ordering transition impacting proton conductivity" is "not applicable to Co[Cr]$_{2/3}$" (Sec. 4; Sec. 3.2.2). The inference from "no volume change at T$_C$" to "no volume-change mechanism" is sound for the neutron sample. But (a) no proton conductivity of this compound is measured here; (b) the hydration of the neutron sample is not measured, and the sample was taken "from the vacuum oven" (Sec. 2.4; this step is absent from the synthesis in Sec. 2.1, which says the samples were air-dried and that heating was avoided), evacuated twice in the cryostat and held in 100 mbar helium; (c) its 40 K cell, 10.4922(4) Å, is 0.053–0.068 Å (0.50–0.64 %) smaller than the PXRD cells of the same batches (10.545–10.560 Å), which the paper says match "high hydration" (Sec. 3.1; Table 1), but the PXRD patterns were recorded at ambient temperature (Fig. 3 caption) and the neutron cell at 40 K, so thermal contraction over ≈ 255 K contributes an unknown part of the difference (it would need a mean linear coefficient of 2.0–2.5 × 10$^{-5}$ K$^{-1}$ to explain all of it, a calculation; no thermal-expansion source for this compound was opened). The cell comparison therefore does not by itself show that the neutron sample differs in hydration from sample A, and this review does not claim that it does. What the paper's own indicators say: the neutron sample's magnetic onset (between 27 and 28 K; 26(1) K by the fit, Sec. 3.2.3) and total moment (4.79(5) μ$_B$) are the values the paper associates with "high hydration" (28 K, Sec. 3.2.1; 4.7 μ$_B$, Sec. 3.2.3, the latter literature value not read), which argues against a large loss of the coordinated water that sets the exchange. They do not constrain the interstitial (guest) water that carries proton conduction in the paper's own account (Sec. 1, "H-bonded networks of guest water molecules"), which the paper could not refine from the neutron data (Sec. 3.1) and did not measure otherwise. So the null is established for a sample whose magnetism resembles the high-hydration state, but the paper does not show that its guest-water content, or the state in which Ref. 26 measured conduction, is the same. Since hydration controls the magnetism of this compound (Refs. 18 and 29 at abstract level, and the paper's own T$_C$ range of 22–28 K), carrying the null over to the hydrated state in which proton conduction is measured is not shown. Ref. 26's abstract reports conductivity for both Co[Cr]$_{2/3}$ and V[Cr]$_{2/3}$ and an interference of magnetic order with ionic conduction; the paper's description of what Ref. 26 shows (magnetostriction at 313 K and its size) could not be checked beyond the abstract (D-04, D-07: Cannot Evaluate), and this review does not claim that Ref. 26 contradicts the paper.

*Evidence.* Fig. 5a; Fig. 3 caption; Sec. 2.4 p. 2; Sec. 3.1 p. 4; Table 1; Sec. 3.2.1 p. 4–5; Sec. 3.2.2 p. 5; Sec. 4 p. 7. The related statement that the same null undermines "spin-ionic" coupling in "the wider hexacyanochromate PBA family" (D-06, Minor) rests on the same sample.

*What would resolve it.* Thermogravimetry (or elemental analysis) of the neutron sample and of sample A; a PXRD pattern of the neutron sample after the experiment (and at the neutron temperatures, so that contraction and hydration are separated); and conductivity and lattice parameter versus temperature on one sample at a stated hydration; or restating the conclusion as "no volume change at T$_C$ was resolved in this sample (guest-water content not measured)". A lattice parameter of the neutron sample at ambient temperature on the same instrument would also separate thermal contraction from hydration in the cell comparison.

## 4. Minor and cosmetic points

Minor findings (each is a caveat, correction or missing uncertainty; every conclusion stands after it):

- A-03: the nuclear model used to set the moment scale has visible intensity misfit (Fig. 3b), omits interstitial water and hydrogen and constrains B$_{eq}$; the misfit is attributed to "approximations" without a test.
- C-05: the moment uncertainties (2.70(3), 3.13(4), 4.79(5) μ$_B$) are statistical; μ$_{Cr}$ is 0.13 μ$_B$ (3σ) above the spin-only 3 μ$_B$, which points to a larger systematic error; Co and Cr are separated using even reflections where their contributions add.
- C-08: the fit M = α(1 − T/T$_C$)$^β$ gives T$_C$ = 26(1) K without α, β or the fit range; β and T$_C$ are strongly correlated (β ≈ 0.27 for 26 K, ≈ 0.36 for 28 K from two readings of Fig. 5c (M ≈ 4.8 and 2.4 μ$_B$ at 1.5 and 24 K, ± 0.1)); the model-free neutron onset is 27–28 K.
- G-07: "any vacancy correlations present do not impact the observed magnetic behaviour" (Sec. 1) is a summary sentence stronger than the paper's own, model-scoped statement in Sec. 4, p. 7 (substantive gap carried by F-10, I-1); it should read "in our simulations".
- C-07, C-10, C-11, C-12, D-04, D-07, G-06 (Cannot Evaluate or Partially Supported at low confidence): statements taken from Refs. 18, 24, 25, 26 that could not be confirmed at full-text level.
- A-05: the (100) feature is real, but its assignment to vacancy correlations is not tested against water-related alternatives, and no calculation from the simulated configurations is compared with it.
- B-05: the molar scale rests on an assumed z = 5; C scales as 1/M, so z = 3–7 changes it by ≈ ± 12 % against the ± 0.1 % quoted (C = 4.487(4) emu K mol$^{-1}$).
- C-04: the abstract's "magnetic structure … determined" omits that the direction and the magnetic space group are not determined (stated on p. 5).
- D-02: "$Fm\bar{3}m$ was an appropriate space group" is not accompanied by a lower-symmetry test or a stated sensitivity.
- E-01, E-02: logB for this compound is assumed; equilibration of the vacancy MC is asserted (Unsupported, no convergence data).
- F-02, F-04, F-06, F-08: "linear decrease in average coordination number" is true for the P sites only (the two-sublattice average is 12(1 − x)/(2 − x)); the curvature of T$_C$(x) is already contained in mean-field counting (T$_C$ ∝ $\sqrt{z_P z_R}$ = 6$\sqrt{1 - x}$); the weak A-dependence is not shown to be significant.

Cosmetic: Fig. 5c's axis reads "√I (arb.)" while the caption says "integrated intensities"; Fig. 3 bank labels ("4–7", "2–9") are not explained; "Thompson-Cox-Hasting" (Hastings) and "Ohksohi" (Ohkoshi) in Secs. 2.3 and 4, "inacessible" in Fig. 6; Ref. 38 (Metropolis & Ulam 1949) is not the Metropolis algorithm's source (Metropolis et al., 1953, doi:10.1063/1.1699114, record confirmed, not opened); Ref. 44 lacks a volume number.

## 5. Concerns raised at intake

None: this was a standard review. The intake question was not asked because the run is automated.

## 6. References

Read at abstract level (full text not reachable), except Ref. 27: Ref. 25 (Bhatt 2013) — the abstract reports ∼ 22 K for the Co compound and diffuse scattering from water and vacancies; the paper's two statements about its neutron results (no magnetic Bragg peaks; a suggested link to diffuse scattering) could not be confirmed (C-10, C-11, Cannot Evaluate). Ref. 26 (Ohkoshi 2010) — conductivity for both Co[Cr] and V[Cr]; magnetostriction not mentioned (D-04, D-07). Ref. 27 (Simonov 2020) — the abstract supports non-random vacancy order hidden from powder analysis and a simple local-rule model; the arXiv preprint v1 (read in full, main text and captions) confirms the Hamiltonian and the parameters A = J1/J2 and B = T/J2, the strong sensitivity of the ensembles to them, and a Co[Co] marker near (1.0, 0.25) in its Fig. 3a; the published full text and the supplementary information were not opened (supports). Ref. 18 (Ohkoshi 2004) — supports hydration-dependent Co coordination and exchange; the numbers the paper takes from it (T$_C$, 4.7 μ$_B$, lattice–hydration relation) were not seen (supports in part). Ref. 50 (Gawron 1991) — supports the percolation numbers. Ref. 24 (Kumar 2008) — supports magnetic Bragg and diffuse scattering separation; the broad feature is not in the abstract (supports in part). Refs. 53 and 54 — support the formate-perovskite contrast. Ref. 29 (Sato 2003) — abstract confirms ferromagnetic Oh Co(II)–Cr(III) coupling and 25 K for a related composition. Records: all 48 paper references that were looked up match their citations (first author, year, title) and none carries a notice; six (books and software) were not checked. Ref. 25's sample orders at ∼ 22 K per its abstract, which the paper itself lists as a low-hydration value, while the Introduction attributes 28 K "at high hydration" to the compound; this suggests, from the abstract alone, that the earlier sample was not in the high-hydration state.

## 7. Methods

Sound: the difference analysis of the neutron data and its cross-check with the SQUID T$_C$; the lattice-parameter test; the transparent model description; the physical size of the refined moment; the percolation reference. Gaps: no hydration measurement for any sample, with a vacuum-oven step and a cell-parameter difference between ambient PXRD and 40 K NPD that cannot be separated from thermal contraction; a nuclear model that omits water and sets the moment scale; no fit statistics for the competing magnetic models; Curie–Weiss window, T$_C$ criterion and diamagnetic correction not stated; the vacancy MC's equilibration, parameters and degree of correlation not shown; no T$_C$ or finite-size analysis from the spin MC; code and non-neutron data not available. Of the 31 checklist items, 22 depart from the card's standard (most with a Minor consequence), 2 are mixed, 3 lack the detail to judge and 4 comply (05_methods.md).

## 8. What would settle the open questions

The smallest set that would resolve the two Major issues:

1. TGA (or elemental analysis) of the neutron sample and sample A, and a post-experiment PXRD of the neutron sample (I-2).
2. A grid of spin-MC runs in logB (including 0.1–0.4 and stronger correlation) and A, with a measure of correlation in each ensemble and T$_C$ by finite-size scaling (I-1).
3. Conductivity and lattice parameter on one sample at a stated hydration across T$_C$ (I-2, if the proton-conduction conclusion is to be retained).

Further, in order of value: the powder pattern computed from the simulated vacancy configurations compared with the (100) feature (A-05, E-01); the refinement with interstitial water included, and the fit statistics of the competing magnetic models (A-03, C-03, C-05); an M(H) loop and Arrott or dχ/dT determination of T$_C$ in SQUID data (B-01); a lower-symmetry test and its sensitivity limit (D-02); and the full text of Refs. 25, 26 and 18 for the statements marked Cannot Evaluate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: magnetic Bragg scattering below T$_C$ | established |
| C-03: Co and Cr moments parallel, ferromagnetic order | established |
| C-09: evidence of long-range magnetic order from neutrons | established |
| D-01: no meaningful variation of the cell parameter | established |
| D-03: no evidence of magnetostriction in this experiment (the contrast with V[Cr] rests on Ref. 26, unread) | established |
| D-05: the magnetostriction–conduction mechanism "is not applicable to Co[Cr]$_{2/3}$" | established in part |
| F-05: random and correlated vacancies essentially the same (A = 1, logB = 0.25) | established |
| F-07: differences small for all A tested, notable only near the transition | established |
| F-10: ordering "robust to the extent and nature of vacancy correlations" | established in part |
| G-01: same-composition PBAs might be expected to show similar magnetic behaviour | established in part |
| G-02: detailed characterisation of vacancy correlations may be unnecessary | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity from PXRD | 1 | Supported | — | Medium |
| A-02 | PXRD cell parameters and hydration | 1 | Supported | — | Medium |
| A-03 | Nuclear-structure model used to set the moment scale | 2 | Partially Supported | Minor | Medium |
| A-04 | Broad diffuse feature near (100) | 1 | Supported | — | High |
| A-05 | The (100) feature implies vacancy correlations | 2 | Partially Supported | Minor | Medium |
| A-06 | Powder averaging hides vacancy diffuse scattering | 1 | Supported | — | Medium |
| A-07 | Long-range order is common in PBAs | 1 | Supported | — | Medium |
| A-08 | PBAs deviate from the cubic parent structure | 1 | Supported | — | Medium |
| B-01 | T$_C$ ≈ 28 K and $\Theta_{CW}$ | 1 | Supported | — | Medium |
| B-02 | Positive $\Theta_{CW}$ implies dominant ferromagnetic interactions | 1 | Supported | — | High |
| B-03 | f close to 1 means not frustrated | 1 | Supported | — | Medium |
| B-04 | T$_C$ supports that the compound is the intended one | 1 | Supported | — | Medium |
| B-05 | The assumption of 5 H$_2$O | 1 | Partially Supported | Minor | Medium |
| C-01 | Magnetic Bragg scattering below T$_C$ | 2 | Supported | — | High |
| C-02 | Magnetic and nuclear cells are commensurate | 1 | Supported | — | Medium |
| C-03 | Parallel Co and Cr moments, ferromagnetic order | 2 | Supported | — | Medium |
| C-04 | "the magnetic structure … determined using neutron powder diffraction" | 2 | Partially Supported | Minor | High |
| C-05 | Refined moments 2.70(3) and 3.13(4) μ$_B$ | 2 | Partially Supported | Minor | Medium |
| C-06 | Moments "close to the expected value of 3 μ$_B$" | 1 | Supported | — | Medium |
| C-07 | Total moment 4.79(5) μ$_B$ "closely matches the literature value of 4.7 μ$_B$ [18]" | 1 | Cannot Evaluate | Minor | Low |
| C-08 | T$_C$ = 26(1) K from the neutron order parameter | 1 | Supported | — | Medium |
| C-09 | The measurement provides evidence of long-range order | 2 | Supported | — | High |
| C-10 | Ref. 25 observed no magnetic Bragg peaks | 1 | Cannot Evaluate | Minor | Low |
| C-11 | Ref. 25 suggested diffuse scattering from water and vacancies as the reason | 1 | Cannot Evaluate | Minor | Low |
| C-12 | Ref. 24 saw a similar broad feature and magnetic Bragg peaks | 1 | Partially Supported | Minor | Low |
| C-13 | Magnetic unit cell matches magnetometry expectations | 1 | Supported | — | Medium |
| D-01 | No meaningful variation of the cell parameter with temperature | 2 | Supported | — | High |
| D-02 | No anisotropic changes, from "$Fm\bar{3}m$ was an appropriate space group" | 2 | Partially Supported | Minor | Medium |
| D-03 | No evidence of magnetostriction in this experiment, in contrast to V[Cr]$_{2/3}$ | 2 | Supported | — | Medium |
| D-04 | V[Cr] magnetostriction is "two orders of magnitude greater than the resolution-limited uncertainty" | 2 | Cannot Evaluate | Minor | Low |
| D-05 | The magnetostriction–proton-conduction mechanism "is not applicable to Co[Cr]$_{2/3}$" | 2 | Partially Supported | Major | Medium |
| D-06 | "spin-ionic" coupling "may not be applicable to the wider hexacyanochromate PBA family" | 2 | Partially Supported | Minor | Medium |
| D-07 | V[Cr] shows magnetostriction at T$_C$ = 313 K with a rise in the activation energy | 1 | Cannot Evaluate | Minor | Low |
| E-01 | A = 1 and logB = 0.25 for Co[Cr]$_{2/3}$, borrowed from Co[Co]$_{2/3}$ | 2 | Partially Supported | Minor | Medium |
| E-02 | Equilibration after 360 × N$_P$ moves | 1 | Unsupported | Minor | Medium |
| E-03 | Second-neighbour couplings are neglected | 1 | Supported | — | Medium |
| E-04 | S = 3/2 for both Co$^{II}$ and Cr$^{III}$ | 1 | Supported | — | High |
| F-01 | T$_C$ falls with vacancy fraction | 1 | Supported | — | High |
| F-02 | "linear decrease in average coordination number" | 1 | Partially Supported | Minor | Medium |
| F-03 | Percolation threshold 0.136, vacancy fraction 0.864 | 1 | Supported | — | Medium |
| F-04 | Mean field without percolation "accounts for the non-linear relationship" | 1 | Partially Supported | Minor | Medium |
| F-05 | Essentially no difference between random and correlated vacancies | 2 | Supported | — | Medium |
| F-06 | Vacancy distribution "does not impact magnetic order for Co[Cr]$_{2/3}$" | 2 | Partially Supported | Minor | Medium |
| F-07 | Small differences for all A, notable only near the transition | 2 | Supported | — | Medium |
| F-08 | A weak A-dependence "related to the PBA chemistry" | 2 | Partially Supported | Minor | Medium |
| F-09 | Robustness due to high connectivity of superexchange pathways | 2 | Supported | — | Medium |
| F-10 | "robust to the extent and nature of vacancy correlations, with only minor effects noticeable in the critical region" | 2 | Partially Supported | Major | Medium |
| G-01 | "PBAs with the same composition but different vacancy correlations might be expected to show similar magnetic behaviour" | 2 | Partially Supported | Major | Medium |
| G-02 | "Detailed characterisation of vacancy correlations may therefore be unnecessary" | 2 | Partially Supported | Major | Medium |
| G-03 | The conclusion "should also apply to ferrimagnetic PBAs" | 2 | Supported | — | Medium |
| G-04 | Contrast with a formate perovskite in which vacancy order sets the magnetic order | 2 | Supported | — | Medium |
| G-05 | Transport depends strongly on vacancy distribution; the contrast "may arise" from network connectivity | 1 | Supported | — | Medium |
| G-06 | "to our knowledge, the relationship between vacancy correlations and magnetism has not been explored" | 1 | Cannot Evaluate | Minor | Low |
| G-07 | "any vacancy correlations present do not impact the observed magnetic behaviour" | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Bhatt, N. Thakur, M. D. Mukadam, S. S. Meena, S. M. Yusuf, Evidence for the existence of oxygen clustering and understanding of structural disorder in Prussian blue analogues molecular magnet M1.5[Cr(CN)6].zH2O (M = Fe and Co): Reverse Monte Carlo simulation and neutron diffraction study, J. Phys. Chem. C 117, 2676 (2013) | abstract | confirmed |
| C-002 | S. Ohkoshi, K. Nakagawa, K. Tomono, K. Imoto, Y. Tsunobuchi, H. Tokoro, High Proton Conductivity in Prussian Blue Analogues and the Interference Effect by Magnetic Ordering, J. Am. Chem. Soc. 132, 6620 (2010) | abstract | confirmed |
| C-003 | A. Simonov, T. De Baerdemaeker, H. L. B. Bostrom, M. L. Rios Gomez, H. J. Gray, D. Chernyshov, A. Bosak, H.-B. Burgi, A. L. Goodwin, Hidden diversity of vacancy networks in Prussian blue analogues, Nature 578, 256 (2020) | full_text (arXiv preprint v1) | confirmed |
| C-004 | S. Ohkoshi, K. Arai, Y. Sato, K. Hashimoto, Humidity-induced magnetization and magnetic pole inversion in a cyano-bridged metal assembly, Nat. Mater. 3, 857 (2004) | abstract | confirmed |
| C-005 | T. R. Gawron, Site percolation thresholds of FCC lattice, Acta Phys. Pol. A 80, 461 (1991) | abstract | confirmed |
| C-006 | A. Kumar, S. M. Yusuf, L. Keller, J. V. Yakhmi, Microscopic Understanding of Negative Magnetization in Cu, Mn, and Fe Based Prussian Blue Analogues, Phys. Rev. Lett. 101, 207206 (2008) | abstract | confirmed |
| C-007 | J. M. Bulled, A. Willis, Z. Faure Beaulieu, S. J. Cassidy, J. Bruckmoser, H. L. B. Bostrom, A. L. Goodwin, Percolation-Induced Ferrimagnetism from Vacancy Order in [Gua]Mn1-xFe2x/3(HCOO)3 Hybrid Perovskites, J. Am. Chem. Soc. 146, 13714 (2024) | abstract | confirmed |
| C-008 | H. L. Bostrom, J. Bruckmoser, A. L. Goodwin, Ordered B-Site Vacancies in an ABX3 Formate Perovskite, J. Am. Chem. Soc. 141, 17978 (2019) | abstract | confirmed |
| C-009 | Y. Sato, S. Ohkoshi, K. Arai, M. Tozawa, K. Hashimoto, Solvatomagnetism-Induced Faraday Effect in a Cobalt Hexacyanochromate-Based Magnet, J. Am. Chem. Soc. 125, 14590 (2003) | abstract | confirmed |
| C-010 | S. Mugiraneza, A. M. Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) | abstract | unverified |
| C-011 | J. G. DaSilva, A. C. McConnell, R. S. Fishman, J. S. Miller, A mean-field analysis of the exchange coupling (J) for noncubic Prussian blue analogue magnets, J. Phys. Chem. C 116, 24752 (2012) | abstract | confirmed |
| C-012 | J. Rodriguez-Carvajal, Recent advances in magnetic structure determination by neutron powder diffraction, Physica B 192, 55 (1993) | metadata | unverified |
| C-013 | B. H. Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21, 67 (2006) | abstract | confirmed |
| C-014 | A. Arrott, Criterion for Ferromagnetism from Observations of Magnetic Isotherms, Phys. Rev. 108, 1394 (1957) | abstract | confirmed |
| C-015 | G. A. Bain, J. F. Berry, Diamagnetic Corrections and Pascal's Constants, J. Chem. Educ. 85, 532 (2008) | abstract | confirmed |
| C-016 | K. Binder, Finite size scaling analysis of Ising model block distribution functions, Z. Phys. B 43, 119 (1981) | metadata | unverified |
| C-017 | M. Holm, W. Janke, Critical exponents of the classical three-dimensional Heisenberg model: A single-cluster Monte Carlo study, Phys. Rev. B 48, 936 (1993) | abstract | confirmed |
| C-018 | N. Metropolis, A. W. Rosenbluth, M. N. Rosenbluth, A. H. Teller, E. Teller, Equation of State Calculations by Fast Computing Machines, J. Chem. Phys. 21, 1087 (1953) | abstract | confirmed |
| C-019 | A. P. Ramirez, Thermodynamic measurements on geometrically frustrated magnets (invited), J. Appl. Phys. 70, 5952 (1991) | metadata | unverified |
| C-020 | M. Verdaguer, G. S. Girolami, Magnetic Prussian Blue Analogs, in Magnetism: Molecules to Materials V, Wiley (2004), Ch. 9 | metadata | unverified |
| C-021 | I. Nielsen, M. Eremenko, Y. Zhang, M. G. Tucker, W. R. Brandt, Local structure of hydrated and dehydrated prussian white cathode materials, J. Mater. Chem. C 14, 1912 (2026) | metadata | unverified |
| C-022 | N. Metropolis, S. Ulam, The Monte Carlo Method, J. Am. Stat. Assoc. 44, 335 (1949) | metadata | unverified |

## Appendix C: Limits of this review

- The full texts of Refs. 18, 25, 26 and 24 could not be read (paywalled publisher pages; an open-access copy of Ref. 24 is listed by OpenAlex on a host that was not reached), and Ref. 27 was read only as its arXiv preprint v1 (published text and supplementary information not opened). All statements that depend on them are at abstract level (Ref. 27: preprint level), and five claims (C-07, C-10, C-11, D-04, D-07) are Cannot Evaluate for that reason. No Critical severity or Contradicted verdict rests on them.
- The raw neutron data (doi:10.5286/ISIS.E.RB2420345) were not opened; the review used the paper's figures, read from 300 dpi crops, with reading uncertainties of ± 0.1 μ$_B$ (Fig. 5c), ± 1.5 a.u. (√I), ± 0.02 (φ), ± 0.15 (T$_{MC}$ at x = 0 in Fig. 6).
- No SQUID, PXRD or MC data or code are available to the reviewer. Values quoted as "calculation" were computed from numbers in the paper; values quoted as "reading" were taken from figures.
- A search for prior work on vacancy correlations and magnetism in PBAs (G-06) could not be completed because the lookup service rate-limited the queries; G-06 is Cannot Evaluate.
- Physical constants and the simple-cubic Heisenberg T$_C$ (≈ 1.44 J for unit spins) are quoted from recollection and are not the basis of any verdict. The statements on Cr–C bond lengths and on Co(II) orbital contributions are domain knowledge, not opened sources.
- The review is an AI-assisted draft for a qualified person to check.
