# Review of "The nexus between negative charge-transfer and reduced on-site Coulomb energy in a correlated topological metal CoTe2"

| | |
|---|---|
| Paper | arXiv:2511.03299v4 |
| Notices on the paper | none found on the arXiv page or the journal record (doi:10.1103/mffq-vfx2, not itself reviewed) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports HAXPES, soft x-ray PES, Co L-edge XAS and resonant PES on 1T-CoTe2, extracts Udd = 3.0 eV with the Cini-Sawatzky method, fits a single-cluster model (Δ = −2.0 eV) and argues that CoTe2 is a topological metal because Udd > |Δ|. The spectroscopy is largely solid: core-level assignments, the plasmon separation and the resonant behaviour stand. The parameters are less firm than stated: Udd depends on analysis choices (the paper's own Auger energies give 3.7–3.9 eV), Udd is an input to the cluster fit and so is not validated by it, and most of the extra d electron in the model survives with a CoO-like Udd. The most serious problem is that nothing connects Udd > |Δ| to the band topology; the cited band study explains the inversion by Te p physics (F-04, F-06).

**In plain language.** The authors measured how electrons behave in a cobalt telluride using X-rays, and the measurements look sound. From a model they conclude the material has an unusual electron arrangement, which is plausible but less precisely pinned down than the numbers suggest. They also say this arrangement is why the material has special "topological" electronic properties, but the paper does not test that link.

## 2. What the paper establishes

- Core levels: metallic line shapes, no visible oxidation, plasmon satellites including one under the Co 2p1/2 satellite (A-03, B-01, B-02, B-03).
- Resonant PES: Co 3d weight at 0.8 eV and a clean Raman-to-Auger crossover (C-01, C-02). Near EF the spectra point to mainly Te 5p weight with weak Co 3d weight (C-03, C-04).
- A hole-hole energy of a few eV, well below CoO values, so a moderate correlation (C-06; the number itself is C-05).
- CoO is a positive-Δ insulator, in agreement with earlier work (D-05), and CoTe2 renormalizes far less than CoO (G-01).
- Within the stated model: dn = 8.14 with dominant d8L, ΔC = 0.25 eV, spin-state steps, and a smaller fitted hopping than CoO (D-07, D-08, E-02, E-03).
- The supplement shows scans of Δ and the Slater reduction, which lets a reader judge the fit directly.

## 3. Main problems

### 3.1 Critical

#### I-1: The link between Udd > |Δ| and topology is not shown (F-04, F-06)

The paper says CoTe2 becomes a topological metal "only because" Udd > |Δ| (abstract, conclusions). The support is the schematic Fig. 12 and the band inversion reported in ref 21. A one-Co cluster model has no momentum and so no bands to invert. Ref 21, read as its preprint [C-001], derives the type-II Dirac crossing from Te 5p bonding/antibonding splitting, the trigonal crystal field, spin-orbit coupling and dispersion along Γ–A; Udd and Δ play no part in that account (its methods mention calculations with and without a Hubbard U, but it reports no effect of U on the inversion). The authors could reply that negative Δ puts EF in the Te p states where the inversion lives (§III.G, Fig. 12c). That is a reason why states near EF are Te p, not why the bands invert, and the bulk Dirac point lies about 0.9 eV above EF. No case is shown where the inequality fails and the inversion disappears. What stands is that CoTe2 is reported to be a topological metal and that the fitted parameters are consistent with a metal having Te p states at EF. A DFT+U or DFT+DMFT calculation that moves Udd across |Δ| and follows the inversion would settle it.

### 3.2 Major

#### I-2: Udd = 3.0 eV is an analysis-dependent estimate (C-05)

Three things limit it. The integral background in Fig. 7b confines Co 3d weight to below about 1.3 eV, although the fitted model has strong Co–Te mixing. The Cini-Sawatzky model in its original form assumes a closed valence shell [C-003], and Co here is open-shell. And the paper's own numbers give a different value from the normal Auger regime (calculation):

U = E_B(2p3/2) − KE(L3VV) − 2·E_B(3d) = 777.9 eV − 772.7 eV − 1.5 eV = 3.7 eV (3.9 eV with the HAXPES 778.06 eV), about ±0.4 eV from plot reading.

The satellite below threshold (binding energy about 4.7 eV) lies about 1.2 eV shallower than the constant-kinetic-energy peak at the L3 maximum; only the former is used. The energy scales linking these measurements are not documented, so this is a consistency flag, not a replacement value. Fig. 7b prints ±0.5 eV, which neither the abstract nor the text repeats or explains. That label and the choice of the resonant Raman feature do not answer the background or open-shell points.

![Fig. 7b: background, self-convolution and two-hole peak](figures/fig7b.png)

*What to look at: the background that removes all weight above about 1.3 eV, and the ±0.5 eV label. From Fig. 7(b) of Shelke et al., arXiv:2511.03299v4, CC BY 4.0; cropped and enlarged.*

#### I-3: The cluster fit does not validate Udd and constrains Δ loosely (D-02, D-03, D-04)

Udd is held at 3.0 eV and is not scanned for CoTe2, so the fit cannot validate it. The calculated CoTe2 2p3/2 satellite region has separate peaks that the data do not show (Fig. 8a). In Fig. S1a, Δ ≥ +1 eV is clearly worse, but −3 to 0 eV differ modestly and the XAS (Fig. S1b) hardly discriminates. Other inputs include a Slater reduction of 0.5 (0.8 is described as usual), stated only in the supplement, and an unstated Upd. The supported statement is narrower: within this model, Δ ≲ 0 is preferred over Δ ≥ +1 eV. Since the paper counts Δ ≤ 0.25 eV as effectively negative (§III.F), the classification holds within the model; the value −2.0 eV is what is loose. A joint fit with residuals and intervals, including Udd, would settle it.

#### I-4: The divalent d7 starting point is not established (D-01)

Agreement of the L3 peak energy with another CoTe2 study does not fix a valence, and the fit itself returns d8.14. The Te–Te distances (3.446 and 3.521 Å) are long for a (Te2)2− dimer; an analogous CdI2-type telluride, IrTe2, is described with Te1.5− and a trivalent metal [C-002] (a different compound, so this is an alternative to test, not a result for CoTe2). The paper's source for Co2+ was not readable [C-013]. The authors could answer that d7 is only a formal starting basis and that it reproduces the XAS (Fig. 8b); no other basis was tried, so this does not show it is preferred. Fits from another basis and reference spectra would settle it.

#### I-5: The role given to reduced Udd is larger than the paper's own Fig. 9 shows (E-01)

At Teg = 1.2 eV and Δ = −2 eV, dn reads about 7.95 at Udd = 6 eV, 7.99 at 5 eV and 8.14 at 3 eV. The gain over d7 is therefore already 0.99 at a CoO-like Udd; lowering Udd adds about 0.15. The paper does call the transfer a combination of both effects (§III.F), but does not say how unequal they are.

![Fig. 9: d-count versus hopping](figures/fig9.png)

*What to look at: the green Udd curves at Teg = 1.2 eV all lie between about 7.95 and 8.26. From Fig. 9 of Shelke et al., arXiv:2511.03299v4, CC BY 4.0; cropped.*

#### I-6: A smaller hopping integral does not rule out hybridization screening (F-01)

The fitted Teg is smaller in CoTe2, but charge transfer to Co, the fit's own measure of covalency, is much larger (1.14 electrons against 0.21 for CoO). The narrower statement holds: a larger bare hopping is not why Udd is lower. The claim names Teg alone, but covalent screening acts through Teg together with Δ, so a smaller Teg does not exclude it. A screened-U calculation that separates the channels would decide.

#### I-7: Udd > |Δ| is shown only roughly (F-03)

The margin is about 0.75–1 eV between a Udd with ±0.5 eV (more, given I-2) and a Δ with no stated range; Δeff is never given a value. Te p states at EF are supported by ARPES [C-001]. The higher Udd of I-2 would widen the margin, but Fig. S1a does not clearly exclude |Δ| = 3 eV, which would close it; the inequality should be quoted with uncertainties.

## 4. Minor and cosmetic points

- F-05: the statement that a much smaller Udd would make CoTe2 a Mott-Hubbard d-band system, and a much larger one a positive-Δ material, is a hypothetical with no stated link between Udd and Δ. At Δ = −2 eV, Fig. 9 stays negative-Δ for Udd = 2–6 eV, and Udd < Δ (Fig. 12 caption) cannot then hold.
- A-02: "stable divalent Co2+ with dimerized Te" is asserted from a source that was not readable.
- D-06: CoO Udd = 5.0 eV is attributed to ref 48, which reports 5.3 eV [C-006], as SM Table I says.
- D-09: only Δ, Fk and Gk are scanned for CoTe2.
- D-10: Δ/Teg of −1.7, −0.8, −0.7 is not a small variation.
- D-11: similarity to RNiO3 is limited to d8L dominance; Udd, Δ and Teg differ strongly.
- D-12: Table V, ref 54 column: weights give dn = 7.91, not 7.83.
- G-02: ref 21 scales bands by 0.7, a 30% reduction, not "reduced by 70%" [C-001].
- G-04, G-05, G-06: the susceptibility statement, the "first analysis" claim and the bulk/nanomaterial XAS comparison could not be evaluated.
- G-03 (note): the body of ref 21 gives a Dirac point at about 0.92 eV above EF; its abstract says 90 meV.
- HAXPES temperature is 25 K in the text and 20 K in the Fig. 1 caption. Refs 10 and 64 are duplicates; refs 65 and 66 carry the same journal location.

## 6. References

Refs 23, 43 and 50 support their use (ref 23 from the abstract). Ref 21 supports the topology, Dirac energy and weak renormalization, but not "reduced by 70%" or any Udd/Δ condition. Ref 48 gives a different CoO Udd. Ref 54 matches the parameters shown. Ref 30 could not be read.

## 7. Methods

Sound: Fermi-edge calibration with stated resolutions, two photon energies, consistent plasmon analysis, resonant PES. Gaps: the Cini-Sawatzky background and open shell, by-eye one-at-a-time cluster fitting with unlisted inputs, no band calculation behind the topology argument, no data or code statement.

## 8. What would settle the open questions

1. DFT+U or DFT+DMFT bands for CoTe2 with Udd varied (resolves I-1; this is the smallest set for the Critical findings; alternatively, withdraw the causal wording).
2. Cini-Sawatzky with a Co 3d partial DOS that includes the bonding region, compared with the normal-Auger value on one energy scale.
3. A joint Udd–Δ–Teg fit with residuals and intervals, and all inputs listed.
4. A test of the d7 basis against alternatives.
5. A screened-U calculation separating anion polarizability, covalency and metallic screening.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: Udd = 3.0 eV | established in part |
| D-02: calculations reproduce spectra | established in part |
| D-04: CoTe2 negative-Δ, −2.0 eV | established in part |
| D-05: CoO (5.0, 4.0) eV | established |
| E-01: extra d electron from Δ and reduced Udd | established in part |
| F-01: reduced Udd not due to Teg | established in part |
| F-03: Udd > |Δ|, p→p excitations | established in part |
| F-04: topological only because Udd > |Δ| | not established |
| F-06: nexus required for topology | not established |
| G-01: no CoO-like narrowing | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | Medium |
| A-02 | Divalent Co and dimerized Te | 1 | Unsupported | Minor | Medium |
| A-03 | No surface oxidation | 1 | Supported | none | High |
| B-01 | Metallic core-level line shapes | 1 | Supported | none | High |
| B-02 | Plasmon satellites on Te levels | 1 | Supported | none | High |
| B-03 | Co 2p3/2 plasmon under the 2p1/2 satellite | 1 | Supported | none | High |
| C-01 | Co 3d resonance of the 0.8 eV peak | 1 | Supported | none | High |
| C-02 | Resonant Raman to Auger crossover | 1 | Supported | none | High |
| C-03 | Te 5p weight reaching EF | 2 | Supported | none | Medium |
| C-04 | Weak Co 3d weight at EF | 2 | Supported | none | Medium |
| C-05 | Udd = 3.0 eV | 2 | Partially Supported | Major | Medium |
| C-06 | Moderate correlation | 2 | Supported | none | Medium |
| D-01 | XAS peak position confirms Co2+ (d7) | 2 | Unsupported | Major | Medium |
| D-02 | Calculations reproduce the spectra | 2 | Partially Supported | Major | High |
| D-03 | The cluster model independently validates Udd | 2 | Unsupported | Major | High |
| D-04 | CoTe2 is negative-Δ, Δ = −2.0 eV | 2 | Partially Supported | Major | Medium |
| D-05 | CoO parameters (5.0, 4.0) eV, positive Δ | 1 | Supported | none | High |
| D-06 | Source of the CoO Udd | 1 | Contradicted | Minor | High |
| D-07 | Hybridization weaker in CoTe2 | 2 | Supported | none | Medium |
| D-08 | dn = 8.14, dominant d8L | 2 | Supported | none | Medium |
| D-09 | Parameters checked by systematic calculations | 2 | Partially Supported | Minor | High |
| D-10 | Δ/Teg varies little among negative-Δ materials | 2 | Contradicted | Minor | High |
| D-11 | Similarity to metallic RNiO3 | 2 | Partially Supported | Minor | Medium |
| D-12 | dn for RNiO3 from ref 54 | 1 | Contradicted | Minor | High |
| E-01 | The extra electron comes from negative Δ and reduced Udd | 2 | Partially Supported | Major | High |
| E-02 | Critical value ΔC = 0.25 eV | 2 | Supported | none | Medium |
| E-03 | Jumps are spin-state transitions | 2 | Supported | none | Medium |
| F-01 | Reduced Udd is not due to hybridization | 2 | Partially Supported | Major | Medium |
| F-02 | Reduction due to anion polarizability | 2 | Unsupported | Minor | Medium |
| F-03 | Udd > \|Δ\| and p→p lowest excitations | 2 | Partially Supported | Major | Medium |
| F-04 | Topological metal only because Udd > \|Δ\| | 3 | Unsupported | Critical | High |
| F-05 | Too small or too large Udd would change the class | 2 | Unsupported | Minor | Medium |
| F-06 | The nexus is required for topological behaviour | 3 | Unsupported | Critical | High |
| G-01 | CoTe2 lacks the narrowing seen in CoO | 1 | Supported | none | Medium |
| G-02 | DFT bandwidths reduced by 70% | 1 | Contradicted | Minor | High |
| G-03 | Bulk Dirac point about 0.9 eV above EF | 1 | Supported | none | Medium |
| G-04 | Pauli paramagnetism and linear magnetoresistance | 1 | Cannot Evaluate | Minor | Medium |
| G-05 | First spectral analysis of CoTe2 | 1 | Cannot Evaluate | Minor | Low |
| G-06 | Bulk and nanomaterial XAS similar | 1 | Cannot Evaluate | Minor | Medium |
| G-07 | ΔC = −1.55 eV in NiTe2 | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Chakraborty et al. (doi:10.1103/PhysRevB.107.085406) | full_text | confirmed |
| C-002 | Y. S. Oh et al. (arXiv:1303.4772) | full_text | confirmed |
| C-003 | G. Fratesi et al. (arXiv:0811.3872) | full_text | confirmed |
| C-004 | T.-H. Lu et al. (doi:10.1021/acs.jpcc.6b10000) | abstract | confirmed |
| C-005 | A. R. Shelke et al. (arXiv:2511.02245) | full_text | confirmed |
| C-006 | J. van Elp et al. (doi:10.1103/PhysRevB.44.6090) | abstract | confirmed |
| C-007 | M. Ghiasi et al. (doi:10.1103/PhysRevB.100.075146) | full_text | confirmed |
| C-008 | T. Mizokawa et al. (doi:10.1103/PhysRevLett.67.1638) | abstract | confirmed |
| C-009 | R. J. Green et al. (doi:10.1103/PhysRevB.94.195127) | full_text | confirmed |
| C-010 | Z.-X. Shen et al. (doi:10.1103/PhysRevLett.64.2442) | abstract | confirmed |
| C-011 | X. Wang et al. (doi:10.1021/acs.chemmater.9b04416) | abstract | confirmed |
| C-012 | A. Chainani et al. (doi:10.1103/PhysRevB.69.180508) | full_text | confirmed |
| C-013 | S. Jobic et al. (doi:10.1016/S0022-4596(05)80309-3) | metadata | unverified |
| C-014 | G. A. Sawatzky et al. (doi:10.1103/PhysRevLett.39.504) | metadata | unverified |

## Appendix C: Limits of this review

- Ref 30 (Jobic et al.) and ref 26 (Sawatzky) were reached as records only; refs 13, 12 and 64 were not read.
- Refs 6, 22, 23, 48 and 47 were read as abstracts only; no open copy was found.
- Ref 21, which the Critical finding rests on, was read as the arXiv v1 preprint, not the published version.
- The published Phys. Rev. B version of the paper was not reviewed and may differ.
- No spectra or model inputs are deposited, so nothing was refitted; values read from plots carry the stated reading uncertainty.
