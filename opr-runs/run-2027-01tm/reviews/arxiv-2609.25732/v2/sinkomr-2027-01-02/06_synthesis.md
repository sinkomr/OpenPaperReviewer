# Review of "Realization of quantum spin Hall insulator superlattice with emergent multigap-like helical edge states"

| | |
|---|---|
| Paper | arXiv:2609.25732v2 (journal reference: Advanced Materials e75159, 2026) |
| Notices on the paper | none found on arXiv or in the Crossref record; publisher page refused the request and was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports monolayer HfTe5 ribbons with a 2×1 reconstruction, edge spectra with several peaks and dips, and field splitting of some peaks; a tight-binding model is used to assign these to a superlattice that gaps helical edge states. The structural work and the spectra stand. The mechanism does not. The model's σx⊗τx potentials break time-reversal symmetry, as the paper's own ref. [54] states, and the model's central gap comes from a uniform term that gaps isolated edges at any width. Its mini-gaps require both the symmetry breaking and a 4 nm period along the edge, whereas the measured structure keeps the 4.0 Å period in that direction and doubles only across the ribbon. The supplement (Figs. S1–S18) was not obtained, so claims resting on it are not judged.

**In plain language.** The authors made very narrow, one-layer-thick strips of a new material and saw an unusual pattern of electronic states along their edges. The pictures of the material and the measurements look informative. The explanation offered, that a repeating atomic pattern opens gaps while the edge keeps its protected character, is not supported: the calculation behind it assumes a pattern in the wrong direction and a term that removes the protection.

## 2. What the paper establishes

- Epitaxial monolayer HfTe5 ribbons on bilayer graphene/SiC (A-02, A-03), with a 2×1 reconstruction seen by STM, nc-AFM and LEED, doubled across the chains and unchanged along them (A-05), attributed on reasonable grounds to intrinsic reconstruction (A-06, A-07). No earlier isolated monolayer was found in a brief search (A-04).
- Edge conductance inside the terrace gap on both edges of a ribbon (B-02), with several peaks and dips (B-04) and a deep suppression about 11 mV wide at zero bias (B-05), shown with dI/dV maps.
- In the model without potentials, interedge coupling gives a single gap that vanishes with width (D-03), reproduced in this review. The Kramers argument for an isolated edge is standard (D-02).
- Peaks P±1, and probably P2, split in a magnetic field (C-01, in part). This is compatible with helical states, as the paper words it (C-04), without testing helicity.

## 3. Main problems

### 3.1 Critical

#### I-1: The model's gaps come from time-reversal-breaking terms, not from superlattice-enhanced edge coupling (D-05, D-07, E-01)

Eqs. (3) and (6) add σx⊗τx potentials to a BHZ lattice whose time-reversal operation is iσy K. The operator is odd under it. Ref. [54], which the paper cites for this term, says it "can gap out the helical edge states by breaking time-reversal symmetry" [C-002]. Vy is the same on every site, so it is not a superlattice. Solving Eqs. (1)–(10) with the Fig. 4 parameters: Vy alone opens a 10 meV gap at 17.94 nm and equally at 41.4 nm; Vx alone leaves the central levels at their finite-size value (±0.05 meV). The width-robust central gap quoted on p. 12 is therefore about 2Vy, would appear on a semi-infinite edge, so the model does not preserve the time-reversal symmetry under which, as p. 11 rightly says, an isolated edge cannot be gapped. A second, separately written calculation in the verification phase confirmed this. At 23 nm, direct interedge coupling estimated from the paper's decay length is of order 10⁻⁵ meV (D-05). The claims that a periodic modulation induces controlled gaps with the topological edge states intact, and that this is a route to gap engineering, have no measured control behind them and lose their theoretical support.

*What would resolve it:* a model with only time-reversal-even terms derived from the DFT structure, and measurements on an unreconstructed control edge.

#### I-2: The modelled period along the edge is not in the measured structure (D-06)

Figs. 1e, 2a and 2f show edges running along a, the chain direction, where Fig. 2a–c gives 4.0 Å, the pristine value. The 27.3 Å period is across the ribbon. The model places a cosine of period 4 nm along the edge (ax = 0.4 nm, nx = 10) and uses the unreconstructed 1.38 nm across it. The mini-gaps near ±22 meV follow from that assumed 4 nm. With the measured 4.0 Å period the zone boundary is ten times farther out in wave vector. A 4 nm period alone would not be enough: the reduced-zone boundary is a Kramers point, and time-reversal-even periodic potentials open no gap there in the reviewer's calculation. Page 13 also reports no additional periodicity in the edge DOS. The assignment of the sharp peaks to superlattice mini-gaps is therefore contradicted by the paper's own structural data.

*What would resolve it:* evidence for a period along the edge, or another origin for the peaks, such as confinement along the ribbon length.

### 3.2 Major

#### I-3: The headline framing goes beyond the evidence for a helical QSHI edge (A-01)

The reconstructed ribbons and multi-peaked edge spectra are shown. Their QSHI and helical character rest on a Z2 calculation in an unsupplied figure and on analogy; no measurement tests it.

#### I-4: The peaks are not shown to be extended, non-dispersive edge bands (B-06)

The along-edge linecut is 1.6 nm long. Confinement along a finite ribbon would give discrete peaks of roughly the observed spacing (speculative estimate: πħv/L is 3–30 meV for ħv = 100–300 meV·nm and L = 30–100 nm). A full-length linecut on two ribbon lengths would decide.

#### I-5: The field analysis is internally inconsistent and does not test helicity (C-01, C-02, C-05)

Positions in Fig. 3c (digitized, ±0.3 meV) give a P2 splitting of 5.9 meV at 1 T and 21.7 meV at 8 T, a line with about 5 meV offset and slope 2.2 meV/T. Fig. 3e, described as extracted from Fig. 3c, shows different values (10.9 against 15.1 meV at 4 T) and a through-origin slope of 3.022 meV/T. P1 differs similarly (8.9 against 6.0 meV at 4 T). P3–P5 are said to split but are not marked or fitted. The slopes imply g of 35 (P1) and 52 (P2), which are not stated. Splitting of a peak is compatible with any spinful state. The paper's wording "consistent with" helical states stands (C-04), but "direct evidence" of inherited helicity (C-05) does not.

*What would resolve it:* a table of fitted positions for all six peaks and a spin-sensitive or quasiparticle-interference test.

#### I-6: Agreement between model and data is set by chosen inputs (D-08)

The scales matched to experiment, 9.4 and 5.1 meV, are about 2Vy and Vx for the chosen 5 meV, and the positions near ±22 meV follow from the assumed 4 nm period. The agreement therefore does not test the mechanism.

*What would resolve it:* V and the period fixed from DFT or structural data before comparison.

#### I-7: Interaction origins of the zero-bias dip are not considered (D-11)

A Fermi-level dip is reported on the edges of monolayer ZrTe5 with a similar doubling, tentatively assigned to correlations, on a gapless V-shaped edge spectrum [C-001]. Coulomb-gap [C-005] and Luttinger-liquid [C-006] suppressions are known on other QSH edges. No temperature or lineshape test is shown. This is an untested alternative, not a demonstrated explanation.

## 4. Minor and cosmetic points

- D-10: "well captured" holds only qualitatively. The model's gaps at 0 and ±22 meV lie near three dips of Fig. 2d, not those near −8, +10, +38 and +52 mV; p. 13 says quantitative reproduction is not intended.
- E-02: on/off control is stated "in principle"; no gating or transport is shown.
- B-01: Fig. 2d marks a 72 mV gap inside a region where its bulk curve is flat to about +60 mV and has no valence onset.
- B-03: topological origin of the edge states is calculation-supported only.
- B-07: the 0.6–0.8 nm decay length is hard to reconcile with the 4–5 nm extent in Fig. 2g; fits not seen.
- B-08, D-01, D-04, D-09: rest on unsupplied figures; D-04 quotes only two widths.
- B-09: the cited ZrTe5 edge spectrum is V-shaped with a zero-bias dip, not nearly flat.
- C-03: a 49% difference in slope is called slight.
- Figs. 2d and 3a give different peak energies, and the ribbon used in Fig. 3 is not identified.
- Eq. (14) takes a limit kB T → 0 while p. 13 refers to thermal broadening.

## 6. References

[24] supports the structural analogy but not the "nearly-flat" description. [54] states that the model's operator breaks time-reversal symmetry, which runs against the paper's use. [55] supports a cosine potential of a different operator. [20] supports the QSH prediction for pristine HfTe5. [38] supports the exponential width law. [8] and [9] support helical edges in other systems, not a tunnelling test. [42] is consistent with the novelty statement.

## 7. Methods

Growth and structural characterization are sound, with the XPS ratio and DFT settings under-reported. STS shows both edges and maps; along-edge coverage, counts and a control are missing. The field analysis needs its fitted positions. The model's finite-size part is reproducible; its potentials are not consistent with the stated symmetry or structure. No code or data deposit.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 and 2):

1. Recalculate with time-reversal-even perturbations taken from the reconstructed structure and its real period along the edge.
2. Measure edges without the reconstruction, or ZrTe5 phases I and II, under identical conditions.
3. Temperature dependence of the central dip, 0.4–10 K.
4. dI/dV(x,E) along whole edges of ribbons of several lengths and widths.
5. Table of fitted peak positions against field; spin-sensitive or quasiparticle-interference test.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: superlattice QSHI with multigap helical edges | established in part |
| B-04: multiple gap-like features and sharp peaks | established |
| C-01: peaks split in a field | established in part |
| C-04: consistent with helical edge states | established (compatibility only; not a test of helicity) |
| D-05: gap from enhanced interedge coupling | contradicted |
| D-06: peaks are superlattice mini-gaps | contradicted |
| D-07: modulation induces controlled gaps | not established |
| E-01: route to gapped helical edges | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QSHI superlattice with multigap helical edges | 3 | Partially Supported | Major | Medium |
| A-02 | monolayer grown by epitaxy | 2 | Supported |  | High |
| A-03 | Hf:Te near 1:5 | 1 | Supported |  | Medium |
| A-04 | first monolayer HfTe5 | 2 | Supported |  | Medium |
| A-05 | 2×1 reconstruction | 2 | Supported |  | High |
| A-06 | intrinsic, not moiré | 2 | Supported |  | Medium |
| A-07 | DFT structure agrees | 2 | Supported |  | Medium |
| B-01 | bulk gap 70–110 meV | 2 | Partially Supported | Minor | Medium |
| B-02 | edge states fill the gap | 2 | Supported |  | High |
| B-03 | edge states are topological | 2 | Partially Supported | Minor | Medium |
| B-04 | multiple dips and peaks observed | 2 | Supported |  | High |
| B-05 | deep zero-bias suppression | 2 | Supported |  | High |
| B-06 | peaks non-dispersive along edge | 2 | Partially Supported | Major | Medium |
| B-07 | decay length 0.6–0.8 nm | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | reproducible on all edges | 2 | Cannot Evaluate | Minor | Medium |
| B-09 | unlike flat gapless edges | 2 | Partially Supported | Minor | Medium |
| C-01 | peaks split in field | 2 | Partially Supported | Major | Medium |
| C-02 | linear splitting | 2 | Contradicted | Major | Medium |
| C-03 | g-factor variation slight, orbital | 2 | Partially Supported | Minor | High |
| C-04 | splitting consistent with helical | 2 | Supported |  | Medium |
| C-05 | direct evidence of inherited helicity | 3 | Unsupported | Major | Medium |
| D-01 | Z2 = 1 | 2 | Cannot Evaluate | Minor | High |
| D-02 | TRS forbids gapping isolated edge | 1 | Supported |  | High |
| D-03 | width coupling gives one gap | 2 | Supported |  | High |
| D-04 | width dependence in data | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | central gap: interedge coupling enhanced | 3 | Contradicted | Critical | High |
| D-06 | peaks are superlattice mini-gaps | 3 | Contradicted | Critical | High |
| D-07 | modulation induces controlled gaps | 3 | Unsupported | Critical | High |
| D-08 | model scales match data | 2 | Unsupported | Major | High |
| D-09 | no edge electronic order | 2 | Cannot Evaluate | Minor | Medium |
| D-10 | model captures spectrum | 2 | Partially Supported | Minor | Medium |
| D-11 | no correlation term needed | 2 | Unsupported | Major | Medium |
| E-01 | route to gapped helical edges | 3 | Unsupported | Critical | High |
| E-02 | on/off control | 3 | Partially Supported | Minor | Medium |
| E-03 | motivation | 1 | Supported |  | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al. 2024 | full_text | confirmed |
| C-002 | Chen, Zhou, Xu 2024 | full_text | confirmed |
| C-003 | Weng, Dai, Fang 2014 | full_text | confirmed |
| C-004 | Zhou et al. 2008 | full_text | confirmed |
| C-005 | Song et al. 2018 | full_text | confirmed |
| C-006 | Stühler et al. 2020 | full_text | confirmed |
| C-007 | Liu et al. 2019 | full_text | confirmed |
| C-008 | Qin and Chen 2025 | full_text | confirmed |
| C-009 | Knez, Du, Sullivan 2011 | full_text | confirmed |
| C-010 | Brüne et al. 2012 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1–S18, growth details) was not obtained: no arXiv ancillary files, and the publisher returned HTTP 403. The published version in Advanced Materials was not read and may differ.
- Preprint versions were read for C-002 to C-004 and C-006 to C-010, and for C-005; the relevant passages were read, not every page.
- Values from figures were read or digitized from the arXiv PDF images (200 ppi native).
- The model check reconstructs Eq. (8) from the typeset layout and uses the reviewer's own code; the authors' code was not available.
- The verification phase re-ran the model check with new code; it did not reopen the paywalled published versions.
- Data were not available; other references were checked for their records only.
