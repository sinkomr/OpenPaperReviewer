# Review of "Towards a quantum ruby lattice antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.02449v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a new Ti³⁺ fluoride, CsBaTi3F12, with susceptibility, specific heat and pulsed-field magnetization data, DFT couplings and tensor-network calculations. The new compound and its structure, the absence of any anomaly down to 2 K, the DFT couplings and the reduction to a triangle–square chain stand. The main problem is that the calculated specific heat and magnetization curves do not follow from the paper's own coupling table (I-1, I-2), and the measured "magnetic" specific heat holds more entropy than the spins can have (I-2). With the listed couplings the calculated 1/3 plateau and the step to 2/3 lie at about 1.5 times the plotted fields, above the fields where the data show their features, so the reported agreement between theory and experiment does not hold as shown.

**In plain language.** A new magnetic material was made and measured, and nothing suggests it orders magnetically above 2 K. The computer predictions shown next to the data appear to be plotted on wrong scales: recomputing them from the paper's own numbers gives curves that do not line up with the measurements in the same way. The separated "magnetic" heat signal is also too large to be magnetic. These points can be checked and corrected.

## 2. What the paper establishes

- A new compound with a weakly distorted ruby-lattice structure in P21/c (A-01, A-03, with A-02 in part).
- Curie–Weiss moment 1.74 µB per Ti and θ = −41.9 K (B-01), with no anomaly in χ, Cp or M(H) down to 2 K (B-02, B-03, C-03).
- M(H) to 62 T with a slope minimum near 32 T and a maximum of dM/dH near 50 T, reproducible between sweeps (C-01, C-02).
- Within DFT+U, antiferromagnetic nearest-neighbour couplings spread over a factor of about 70, small further couplings, and a structure of chains once J1 and J6 are dropped (D-01 to D-04, D-07). The connectivity and the Wannier correlations were recomputed here and agree (D-06).
- For the chain model: a J10 singlet with ferromagnetic J5 and J11 correlations, a gap of about 4 K and plateaus at 1/3 and 2/3 (E-01, E-04, E-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Calculated plateau fields and saturation do not follow from Table I (E-10, E-11, F-02)

The paper plots 1/3 at about 34–46 T, 2/3 at 55–81 T and saturation at about 90 T (Fig. 4a). Recomputing the Table I chain with g = 2 gives about 51–71 T, 81–124 T and 133 T: the plotted positions times about 1.5. A two-site bound using only J4, J5, J7, J9, J8 and J12 already requires saturation above 110 T (E-11). The paper's own classical curve, plotted against H/√3, corresponds to saturation near 130 T unscaled, as it should for this Hamiltonian. With the recomputed positions, the model is only reaching 1/3 where the data rise steepest (50 T). The model does have both plateaus; no plateau is measured. A g factor cannot account for it (it would need g ≈ 3). Releasing the field conversion and replotting would resolve it; an error in Table I rather than in the plot would equally need correction.

#### I-2: The specific-heat comparison fails on both sides (B-04, E-05, E-06)

Measured side: the subtracted Cmag/T integrates to about 42 J mol⁻¹ K⁻¹ per formula unit from 2 K, about 2.4 times the 3R ln 2 = 17.3 allowed for three S = 1/2 spins [C-001]. The Debye–Einstein background is therefore too small at low temperature, and the 18 K maximum is mostly not magnetic. Calculated side: the plotted curve is 4.4–5 times what Table I gives between 30 and 100 K. The reported agreement near 20 K, and the match of the low-temperature flank, are not supported. The raw statement that Cp has no sharp anomaly is unaffected. A non-magnetic analogue and a replotted calculation would resolve it.

#### I-3: A gap and a nonmagnetic ground state are stated for the compound (F-01, F-04)

The gap is computed with J1 and J6 removed, and J1 = 5.6 K is larger than the 3.8 K gap. No measurement shows a gap. The discussion states these caveats and that order may appear at lower temperature; the abstract and the closing sentence of that paragraph do not carry them. Supported: the chain model is gapped, and the compound shows no order down to 2 K.

#### I-4: The stated simplex pairing is contradicted (E-02)

The paper says the dominant correlations lie in simplexes joined through J3 and J7. The reviewer's DMRG (72 sites) gives connecting correlations of 0.20 and 0.49 in magnitude across J3 and J7, against 0.34 and 0.43 across J2 and J9, so the other pairing is somewhat stronger; the paper's Fig. 5b also draws J3 faintly. This also affects the discussion's statement that the couplings select the J3–J7 pairing. Tabulated DMRG bond values would settle it (Medium confidence).

## 4. Minor and cosmetic points

- χ and C = 1.14 emu K are per formula unit but labelled per Ti (B-01).
- Calculated χ is about 1.19 times too high and the 4 T calculation is compared with 0.1 and 1 T data; the qualitative agreement still holds (E-08).
- No powder diffraction or synthesis conditions are given for the measured batch (A-01).
- The calculated low-temperature peak is not a match to the measured upturn as plotted (E-06).
- Gap quoted as 0.043 J10 in the text and 4.2 % in Fig. 5d, without uncertainty (E-04).
- Superexchange order holds for the pure-dxy model only (D-05).
- Upturn attributed to a second energy scale without a test (B-05); the symmetry-breaking remnant interpretation is untested (E-07); the simplex character in F-03 is not established.
- No refinement statistics or CIF (A-02).
- The discussion states ordering of the 2D ruby lattice without the contrary result cited in the introduction (F-06).
- Reference [33] still has a placeholder URL.
- Related work not cited: finite-temperature plateaus on the ruby lattice with second-neighbour coupling [C-007].

## 6. References

The five references on the reading list support their use: [22] (simplex crystal and plateaus for J1 = J2, read as preprint [C-002]), [24] (method and the suggestion of a Ti analogue [C-003]), [17] [C-004], [18] (the VBC result is in its text although its title concerns an RVB liquid [C-005]) and [11] [C-006]. Records of 20 references with identifiers matched. The remaining references were not checked.

## 7. Methods

Sound: up and down field sweeps with stated smoothing; a transparent Wannier analysis whose correlations reproduce; two classical methods that agree. Gaps: phase purity, lattice subtraction without an entropy check, calculated curves not tested against exact limits, per-Ti labels, no deposited data or code (05_methods.md).

## 8. What would settle the open questions

1. **Smallest set for the main problems:** release the numerical C(T), χ(T), M(H) with input couplings, normalisation and field conversion, and replot Figs. 3 and 4 (I-1, I-2).
2. Specific heat of a non-magnetic analogue, or a lattice fit constrained by R ln 2 per Ti (I-2).
3. Powder refinement of the measured batch and synthesis conditions (A-01).
4. Cp, M, µSR or NMR below 2 K; neutron spectroscopy; a calculation including J1 and J6 (I-3).
5. DMRG bond correlations for both pairings (I-4).
6. Magnetization above 62 T.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new compound with nearly perfect ruby lattice | established |
| C-03: no signature of order down to 2 K | established |
| D-01: all nearest-neighbour couplings antiferromagnetic | established |
| D-07: reduction to triangle–square chains | established |
| F-01: gapped ground state | established in part |
| F-02: quantum plateaus at 1/3 and 2/3 | established in part |
| F-04: nonmagnetic ground state from quantum fluctuations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis and near-ideal ruby lattice | 2 | Supported | none | Medium |
| A-02 | Space group | 1 | Partially Supported | Minor | Medium |
| A-03 | Distance and angle ranges | 1 | Supported | none | High |
| B-01 | Curie–Weiss parameters | 1 | Supported | none | High |
| B-02 | No order in χ | 2 | Supported | none | High |
| B-03 | No λ anomaly | 2 | Supported | none | High |
| B-04 | Magnetic specific heat maximum at 18 K | 2 | Contradicted | Major | High |
| B-05 | Second low-energy scale from the upturn | 2 | Unsupported | Minor | Medium |
| C-01 | Shape of M(H) below 35 T | 1 | Supported | none | High |
| C-02 | 50 T maximum and approach to 2/3 | 1 | Supported | none | High |
| C-03 | No signature of order to 2 K | 2 | Supported | none | Medium |
| D-01 | All nearest-neighbour couplings antiferromagnetic | 2 | Supported | none | Medium |
| D-02 | Choice of U | 1 | Supported | none | High |
| D-03 | Spread of couplings | 2 | Supported | none | High |
| D-04 | Further couplings | 1 | Supported | none | Medium |
| D-05 | Superexchange reproduces the order | 2 | Partially Supported | Minor | High |
| D-06 | In-layer bend | 2 | Supported | none | Medium |
| D-07 | Reduction to triangle–square chains | 2 | Supported | none | High |
| D-08 | Classical order | 2 | Supported | none | Medium |
| E-01 | Ground-state correlations | 2 | Supported | none | High |
| E-02 | Dominant simplex across J3 and J7 | 2 | Contradicted | Major | Medium |
| E-03 | Correlation length | 1 | Supported | none | Medium |
| E-04 | Spin gap | 2 | Supported | none | Medium |
| E-05 | Calculated Cmag/T | 2 | Contradicted | Major | High |
| E-06 | Upturn matches the calculated peak flank | 2 | Unsupported | Minor | Medium |
| E-07 | Remnant of symmetry breaking | 2 | Unsupported | Minor | Medium |
| E-08 | Susceptibility agreement | 1 | Supported | none | High |
| E-09 | Model plateaus | 2 | Supported | none | High |
| E-10 | Measured M(H) follows the calculated sequence | 2 | Contradicted | Major | High |
| E-11 | Saturation near 90 T | 2 | Contradicted | Major | High |
| E-12 | Plateaus as quantum effects | 1 | Supported | none | Medium |
| F-01 | The compound has a gapped ground state | 2 | Partially Supported | Major | High |
| F-02 | The compound features 1/3 and 2/3 plateaus | 2 | Partially Supported | Major | High |
| F-03 | Gapped simplex state without second neighbours | 2 | Partially Supported | Minor | Medium |
| F-04 | Nonmagnetic ground state from quantum fluctuations | 2 | Partially Supported | Major | High |
| F-05 | Quantum analogue missing | 1 | Supported | none | Low |
| F-06 | Expected order on the 2D ruby lattice | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Johnston et al., PRB 61, 9558 (2000) | full_text | confirmed |
| C-002 | Ghosh and Mila, arXiv:2512.14173 | full_text | confirmed |
| C-003 | Jeschke et al., arXiv:2605.28821 | full_text | confirmed |
| C-004 | Schmoll et al., arXiv:2407.07145 | full_text | confirmed |
| C-005 | Jahromi and Orús, PRB 101, 115114 | full_text | confirmed |
| C-006 | Farnell et al., PRB 84, 104406 | full_text | confirmed |
| C-007 | Mello et al., arXiv:2606.07609 | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; preprints were read, mostly at the passages relevant to their use.
- References other than the five deep-dives and C-001, C-007 were checked at most for their record; [13]–[15] and [25] were not read.
- Values from figures were read from 300–600 dpi renders.
- The reviewer's calculations use periodic chains of 12–24 sites (diagonalization) and open chains of 48–72 sites (ground-state DMRG, small bond dimension). Thermodynamics below about 30 K is not size-converged and is relied on only for orders of magnitude. The paper's finite-temperature MPS calculations were not repeated.
- DFT energies, Luttinger–Tisza and classical Monte Carlo were not recomputed.
- Raw data and input files were not available.
