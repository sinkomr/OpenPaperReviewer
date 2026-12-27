# Review of "Symmetry induced spin splitting of topological surface states at equal carrier density"

| | |
|---|---|
| Paper | arXiv:2611.18342v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a dual-gated 70 nm HgTe device shows Hall plateaus at every integer along the line of equal top and bottom density, and explains this with states that are symmetric and antisymmetric under mirror reflection, split by the magnetic field. The observation and the conclusion that the two surfaces are not independent there hold up. The mechanism is incompletely stated: a symmetric field can split the two surfaces only if their wave functions overlap, which the paper shows in its figures but does not identify as the source of the splitting, although one of its own references argued that this overlap is negligible at this thickness. The quantitative comparison with experiment is weaker than presented, because the fitted half-splitting in density is fixed by counting Landau-level states and so says nothing about the splitting energy or the isoparity of the states.

**In plain language.** A thin crystal of mercury telluride conducts along its top and bottom faces. When both faces hold the same number of electrons, the experiment shows that they behave as one linked system and not two separate ones. The explanation offered is plausible, but it leaves out what links the faces, and part of the numerical agreement with theory would have come out the same whatever the strength of the link.

## 2. What the paper establishes

- Plateaus at both parities along the symmetry line, the odd ones weak, as the paper says (B-03), with parity-pure sequences on parallel lines (B-04) and avoided crossings on the line itself (B-05).
- The picture of independent top and bottom Dirac carriers fails at equal density in this device (E-02).
- In the k.p calculation the states at equal density have definite isoparity and weight on both surfaces, and localise under an asymmetric potential (C-03 to C-06); a two-level form describes the k.p energies and isoparity well (D-01, D-02).
- Methods done well: raw Rxx, Rxy and sigma_xy maps are shown, the symmetry line is located by a stated optimisation with its residual, and data at 1 T and 2 T are included (A-01 to A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: What splits the two surfaces is not identified (C-07)

The model starts from a two-fold degenerate H0, so inversion symmetry itself splits nothing; the splitting appears in a field. For two states exchanged by a mirror that commutes with H, the splitting is 2|<t|H|b>| (calculation), which vanishes without overlap of the top and bottom states. Thin-film theory says the same: splitting of nonzero Landau levels needs both a Zeeman term and hybridization [C-001, C-002]. Ref. [7] argued for this very thickness that hybridization is negligible and the levels stay degenerate [C-003]; the paper cites it but does not respond. The k.p envelopes of Fig. 3b and 3c show large overlap, so the mechanism is credible, but the paper should identify it, show alpha against thickness, and discuss interaction-enhanced splitting (Coulomb scale about 2.3 meV against alpha = 0.38 meV, an order-of-magnitude estimate with eps = 21, not a prediction). Narrower statement that stands: the field-split partners at equal density are isoparity eigenstates shared between the surfaces.

*Would resolve it:* alpha from k.p against thickness, and a measured gap.

#### I-2: The density-space fit does not measure the splitting or the isoparity (D-04, D-06, D-07, D-08)

The density scale is fitted to transitions on P-Q. Resolved transitions there are spaced by eB/h = 0.181e11 cm^-2, so nj = 12 eB/h and alpha~ = eB/2h = 0.091e11 cm^-2 follow from counting (calculation). The quoted 2.15 ± 0.05 and 0.10 ± 0.02 agree for any mechanism and any splitting energy large enough to resolve the levels. Consequently <P>(u) obtained by putting densities into Eq. (8) is not established (D-06), the crossover u = 0.23e11 cm^-2 is essentially eB/(2hs), a property of the fitted curve (D-07), and its equivalence to a crossover of roughly 1 meV is not shown: the k.p value is a potential drop not linked to u, and the constant-density-of-states conversion (1.0 meV) is one the paper says cannot be directly compared (D-08). With the paper's density of states, eB/2h corresponds to 0.87 meV, half the mean level spacing, against a k.p alpha of 0.38 meV.

*Would resolve it:* activation or temperature-dependent gaps at u = 0; k.p transition densities against u with self-consistent electrostatics. A cheap first test with data in hand: whether the crossover scales as B between 0.75, 1 and 2 T, as eB/(2hs) predicts.

#### I-3: The fit is presented as stronger support than it is (D-05, D-09)

Eq. (9) is an analogue of Eq. (6), not derived from it, and nj, alpha~ and s are all read from the map it is compared with. The intercepts agree with level counting and one s serves all pairs, but that agreement does not depend on the mechanism (I-2). The overlay is judged by eye, without residuals. It shows that a two-branch anticrossing is consistent with the data. It is not a prediction and does not discriminate between sources of the coupling.

*Would resolve it:* a comparison with no parameters taken from the map.

## 4. Minor and cosmetic points

- C-02: the BIA scale quoted as about 1 meV is larger than alpha = 0.38 meV; rest the neglect on the numerics and show them.
- C-08: the contrast with two-dimensional systems holds for zero-field (Rashba) splitting only.
- E-01: "only at odd-integer filling factors" needs "at equal densities".
- A-04: the quoted ± 0.02e11 cm^-2 on nP is half of what uncorrelated propagation gives (0.04); state the covariance.
- D-03: give residuals and an uncertainty for s = 0.47.
- B-07: Fig. 3 does not show the pairwise bunching claimed for region III.
- E-06: Ref. [27] has no repository or identifier.
- E-05 (cosmetic): p.2 says "structural inversion asymmetry" where "symmetry" is meant.
- Context, not a claim finding: Ref. [8] reported an odd-only sequence at symmetric gating in a 70 nm layer [C-004]; the much lower mobility there probably explains it, and a sentence would help (B-03).

## 6. References

Ref. [19] supports the isoparity argument [C-005]; Ref. [4] supports the independent-surface comparison [C-007]; Refs. [7] and [8] support the uses made of them, but each contains a statement bearing on this paper that is not discussed [C-003, C-004]. Refs. [17], [18], [20], [26] were not read [C-011, C-012, C-013, C-014]. Thin-film Landau-level theory [C-001, C-002] is not cited.

## 7. Methods

The transport measurement and symmetry analysis are sound and well shown. The k.p symmetry results are sound; the splitting magnitude has no sensitivity study. The density calibration fixes the quantities later compared with theory. The energy-space model test is sound, the density-space one is not quantitative. Broadening is comparable with 2 alpha, which fits the weak odd plateaus; interactions are not discussed. One device; no data identifier.

## 8. What would settle the open questions

1. Activation-gap measurement of odd and even states on P-Q, against B (smallest set for I-1 and I-2, with item 2).
2. k.p alpha against thickness and potential profile.
3. Self-consistent k.p transition densities overlaid on Fig. 4c without fitted parameters.
4. Crossover imbalance at 0.75, 1 and 2 T from existing data.
5. A thicker film as a control where the odd plateaus should vanish.
6. Data deposit with DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: plateaus at odd and even integers at symmetric gating | established |
| C-06: eigenstates are symmetric and antisymmetric combinations | established (as a k.p model result) |
| C-07: structural inversion symmetry induces the splitting | established in part |
| D-05: perturbative model fits the data and establishes the picture | established in part |
| E-02: independent-surface picture fails at symmetric density | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device and measurement | 1 | Supported | none | High |
| A-02 | Gate-action ratio from reflection symmetry | 1 | Supported | none | High |
| A-03 | P-Q is the equal-density line | 2 | Supported | none | Medium |
| A-04 | Density calibration | 1 | Partially Supported | Minor | Medium |
| B-01 | Quantization below 1 T | 1 | Supported | none | High |
| B-02 | Filling factors at three back-gate voltages | 1 | Supported | none | Medium |
| B-03 | Odd and even plateaus at symmetric gating | 2 | Supported | none | Medium |
| B-04 | Parity-pure sequences off the line | 1 | Supported | none | High |
| B-05 | Avoided crossings on the equal-density line | 2 | Supported | none | High |
| B-06 | Coexisting massive and massless states in region III | 2 | Supported | none | Low |
| B-07 | Level bunching attributed to k.p | 1 | Unsupported | Minor | Medium |
| C-01 | Isoparity conservation | 1 | Supported | none | High |
| C-02 | BIA neglected | 2 | Partially Supported | Minor | Medium |
| C-03 | Isoparity of the calculated wave functions | 1 | Supported | none | High |
| C-04 | Field lifts the isoparity degeneracy | 2 | Supported | none | High |
| C-05 | Asymmetric potential localises the states | 1 | Supported | none | High |
| C-06 | Eigenstates are symmetric and antisymmetric combinations | 2 | Supported | none | Medium |
| C-07 | Symmetry induces the spin splitting | 3 | Partially Supported | Major | High |
| C-08 | Contrast with two-dimensional systems | 1 | Partially Supported | Minor | High |
| D-01 | Eq. (6) describes the k.p levels | 1 | Supported | none | High |
| D-02 | Isoparity crossover in k.p | 1 | Supported | none | High |
| D-03 | Single scale factor fits all transitions | 2 | Partially Supported | Minor | Medium |
| D-04 | Fitted offset and half-splitting against theory | 2 | Partially Supported | Major | High |
| D-05 | The model fits the data and establishes the picture | 2 | Partially Supported | Major | Medium |
| D-06 | Isoparity extracted from the experiment | 2 | Unsupported | Major | High |
| D-07 | Crossover imbalance and gate voltages | 2 | Partially Supported | Major | High |
| D-08 | Energy scale and density imbalance equated | 2 | Unsupported | Major | Medium |
| D-09 | Transitions accurately predicted | 2 | Partially Supported | Major | Medium |
| E-01 | Independent carriers give only odd plateaus | 1 | Partially Supported | Minor | High |
| E-02 | Independent-surface picture fails at symmetric density | 2 | Supported | none | Medium |
| E-03 | No Rashba effect at symmetric gating | 2 | Supported | none | Medium |
| E-04 | Unequal indices do not mix | 1 | Supported | none | Medium |
| E-05 | Symmetry called asymmetry | 1 | Partially Supported | Cosmetic | High |
| E-06 | Data publicly available | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. A. Zyuzin and A. A. Burkov, Thin topological insulator film in a perpendicular magnetic field, Phys. Rev. B 83, 195413 (2011) | full_text | confirmed |
| C-002 | H. Li, L. Sheng and D. Y. Xing, Quantum Hall Effect in Thin Films of Three-Dimensional Topological Insulators (arXiv 2011) | full_text | confirmed |
| C-003 | C. Brüne et al., Quantum Hall effect from the topological surface states of strained bulk HgTe, Phys. Rev. Lett. 106, 126803 (2011) | full_text | confirmed |
| C-004 | C. Brüne et al., Dirac-screening stabilized surface-state transport in a topological insulator, Phys. Rev. X 4, 041045 (2014) | full_text | confirmed |
| C-005 | W. Beugeling, Parity symmetry as the origin of 'spin' in the quantum spin Hall effect, Phys. Rev. B 104, 115428 (2021) | full_text | confirmed |
| C-006 | Y. Xu, I. Miotkowski and Y. P. Chen, Quantum transport of two-species Dirac fermions in dual-gated three-dimensional topological insulators, Nat. Commun. 7, 11434 (2016) | full_text | corrected |
| C-007 | Y. Xu et al., Observation of topological surface state quantum Hall effect in an intrinsic three-dimensional topological insulator, Nat. Phys. 10, 956 (2014) | full_text | confirmed |
| C-008 | D. M. Mahler et al., Massive and topological surface states in tensile-strained HgTe, Nano Letters 21, 9869 (2021) | metadata | unverified |
| C-009 | L.-X. Wang et al., Spectral asymmetry induces a re-entrant quantum Hall effect in a topological insulator, Advanced Science 11, 2307447 (2024) | metadata | unverified |
| C-010 | M. Hofer et al., Self-consistent electrostatic modeling of gated narrow-gap topological insulators, Nano Lett. 26, 3042 (2026) | metadata | unverified |
| C-011 | M. H. Weiler, Magnetooptical properties of Hg1-xMnxTe alloys, Semiconductors and Semimetals, Vol. 16, pp. 119-191 (Academic Press, 1981) | none | unverified |
| C-012 | R. Winkler, Spin-orbit coupling effects in two-dimensional electron and hole systems (Springer, Berlin, 2003) | none | unverified |
| C-013 | W. Beugeling, E. M. Hankiewicz, L. W. Molenkamp, Fundamental symmetries of topological insulator effective models, Phys. Rev. B 113, 139606 (2026) | metadata | unverified |
| C-014 | M. Hofer et al., Surface state dominated transport in HgTe topological insulator devices, Phys. Rev. B 113, 045303 (2026) | metadata | unverified |
| C-015 | W. Beugeling et al., Symmetry induced spin splitting of topological surface states at equal carrier density [data set] (2026) | none | unverified |

## Appendix C: Limits of this review

- Refs. [9], [10], [11], [17], [18] (books), [20], [26] and the data set [27] were not opened [C-008 to C-015]; statements depending on them are unverified, and no verdict of Major severity rests on them.
- arXiv versions of published references were read, not the journal versions; only the relevant passages.
- The data set of Ref. [27] was not found; repository APIs were blocked by the session's network policy.
- No k.p calculation was rerun. Values were read from figures; transition positions were not re-extracted from the maps.
- The interaction scale and the inference about mobility in Ref. [8] are this review's judgement.
