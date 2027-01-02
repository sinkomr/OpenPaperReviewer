# Review of "Unveiling the ultrafast multicomponent decay dynamics of Frenkel excitons at an organic semiconductor/metal interface"

| | |
|---|---|
| Paper | arXiv:2612.18786v1 (main text and Supporting Information) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures, by differential reflectance and time-resolved two-photon photoemission, how the S1 exciton of α-sexithiophene films on Au(111) is excited and decays, and interprets the decay with a layer-by-layer rate-equation model. The experimental core holds: the 1.1 eV state is populated by resonant pumping, is absent with sub-gap pumping and in the wetting layer, and lives longer in thicker films. The quantitative mechanism holds less well. Annihilation is identified from one excitation density, the fitted 15 nm annihilation radius comes from a bulk formula applied to a film only a few nanometres thick, and the paper's own Fig. S8 shows that the slow decay is not set by diffusion alone. The statement that delocalization is an important ingredient has no measurement behind it, which is the single Critical finding.

**In plain language.** Light creates short-lived energy packets in a thin organic film on gold. The experiment shows clearly that they are created and that they disappear faster close to the metal. How much of the disappearance comes from the packets destroying each other, how far that reaches, and why, rests on a computer model whose key inputs were not tested by changing the light intensity.

## 2. What the paper establishes

- Resonant pumping at 2.32 and 2.47 eV populates a state at 1.1 eV above the Fermi level, and 2.10 eV pumping does not (B-01, B-02, B-03). The sub-gap control is well chosen.
- The wetting layer shows no exciton signal, only a 60 fs substrate transient (B-05).
- The exciton appears within the pulse (B-04), and its average lifetime rises from 3 to 10 ML (C-01).
- The optical spectra and Davydov assignment are consistent with the cited work (A-01, A-02).
- Within the model, direct annihilation outweighs diffusive annihilation over the measured window (C-05), the layer weighting hardly matters (D-10), and photoluminescence is a minor loss (C-07).
- A layer model with the main-text formulas and R_ee = 15 nm reproduces the 10 ML trace; the reviewer re-implemented it and obtained 0.23, 0.10 and 0.054 at 5, 20 and 45 ps against 0.23, 0.10 and 0.055 read from Fig. 3a. With the SI's stated A and B, one third of the formula values, it does not (I-5).
- The SI shows raw data, the intensity-loss correction and a full derivation of the rate equations.

## 3. Main problems

### 3.1 Critical

#### I-1: Delocalization is inferred from a fitted radius alone (D-08)

The abstract and conclusions name exciton delocalization as an important ingredient for transport and annihilation. The only support is the size of the fitted R_ee. A Förster radius is a transfer-rate length set by spectral overlap, dipole strength and orientation, not the extent of a wavefunction, and the model's transport term is nearest-layer hopping that corresponds to a radius near 0.8 nm. Theilen et al. report delocalization over about three molecules in α-6T on another substrate (C-001), which makes delocalization possible here but does not connect it to the fit (the paper's argument on p. 7). A bulk formula in a thin film, an underestimated local density, a fast channel other than annihilation or failure of the point-dipole model (C-005) could also give a large fitted radius. What would resolve it: R_ee calculated from α-6T spectra with and without delocalization and compared with a geometry-correct fit, or a measured coherence length in these films.

### 3.2 Major

#### I-2: The 15 nm annihilation radius is a model-dependent effective number (D-04)

The rate used is that of an infinite three-dimensional medium, while the mean crystallite heights are 3.6 and 4.5 nm including the wetting layers (12 and 15 layers of 3 Å at 6 and 10 ML). A Monte Carlo average over a 3.9 nm slab (the part above the wetting layer at 10 ML) keeps only 43 % of the bulk rate at 0.1 ps and 20 % at 10 ps (05_methods.md, Topic 4). The sign of the effect is that a slab-correct fit would need a still larger radius or density, which points to a problem in the description rather than a better value. The SI states values of A and B one third of the formula's; with these and Eq. 1 as printed the reviewer's 10 ML curve lies about 1.7 to 2 times above the data, so how 15 nm maps onto the plotted curve is not fully specified. No uncertainty is given. For comparison, a Förster fit in another oligomer system gave 70 nm, which its authors judged unrealistic (C-005).

#### I-3: Annihilation is not isolated experimentally (C-03, C-08)

All decays are at one excitation density. A model term with an adjusted radius reproduces them, but relaxation or self-trapping on a 400 fs scale, reported for this interface (C-002) and for α-6T on another substrate (C-001), could also move intensity out of the fixed energy window. A fluence series over about a decade, plus peak position and width against delay, would separate these.

#### I-4: The slow decay is not "purely" diffusion to the interface (C-04)

In Fig. S8, from 5 to 50 ps the data fall by about a factor of 4, the model without annihilation by 1.7, and that model lies ten times above the data at 50 ps. With the paper's parameters, annihilation accounts for roughly half of the losses between 10 and 50 ps (57 % at 10 ML, 47 % at 6 ML). The dotted curves of Fig. 3a that seem to show otherwise use twice the diffusion constant and start near 0.14 rather than 1, and the rescaling is not stated. In the authors' favour, those dotted curves follow the long-delay slope, so diffusion with a doubled D could account for it; D is assumed, and the data do not decide. Diffusion to the sink does contribute.

#### I-5: The separation of channels is one consistent scenario, not a determination (D-01)

Most inputs are assumed or from the literature, R_ee is adjusted, k_CT is not given, and there is no fit criterion, uncertainty or code. With the main-text formulas the reviewer's re-implementation reproduces 10 ML but lies 1.6 to 2 times above the 6 ML data with the stated mean height; with the SI's A and B it does not reproduce 10 ML either. Unstated choices may explain this, which is why they need stating.

#### I-6: No lifetime-against-distance result is shown (E-01)

The abstract describes mapping lifetimes as a function of distance from the electrode. The paper shows three coverage-averaged traces and no lifetime or population against distance. What stands is that the average lifetime grows with coverage.

## 4. Minor and cosmetic points

- The 50 fs charge-transfer assignment at 3 ML is not established (C-02): 50 fs is shorter than the 80 fs cross-correlation and close to the 60 fs substrate transient, which may make up to 40 % of the signal by the SI's own bound. A fast channel exists; the Conclusions do not rest on its being charge transfer.
- D = d^2/τ_h gives 9·10^-4 cm^2/s, not the 6·10^-4 printed; τ_h ≈ 1.5 ps would match (D-02).
- 0.0019/0.56 is 0.34 %, not 0.6 % (D-06).
- n_e is 5·10^18 cm^-3 in the figures and about 6·10^18 in the SI; the spot-size convention is not given (D-05).
- The depth weight exp(−0.1/(n − i)) rises with depth as printed (D-09).
- D is assumed; it implies √(Dτ) ≈ 6.5 nm, against 60 ± 5 nm from quenching in α-6T films by another method (C-006) (D-03).
- Direct energy transfer being minor depends on a Γ taken from PTCDA that could not be checked (C-06).
- The 3 ML model exceeds the data by about three times at 0.5 ps, called "slightly" (D-11).
- General applicability to metal/organic interfaces is asserted only (E-02).
- Five molecules (p. 7) against six (Conclusions) (D-07); crystallites support excitons already at 3 ML (A-03).
- Ref. 34, used for the second-layer geometry on Au(111), studies Au(100). Ref. 45 concerns Ag(110).
- p. 5 points to SI Figs. S2, S3 and S4 where S4, S5 and S6 are meant; SI Eqs. S35-S36 have the wrong sign on the diffusion term; "dashed" and "dotted" are used for the same curves; "gray shaded" region in Fig. 2b is shown as dotted lines.

## 5. References

Theilen et al. support delocalization over about three molecules. Varene et al. (abstract) support the earlier trapping interpretation; their 0.9 eV shift could not be checked. Stallberg et al. (abstract) concern PTCDA; the prefactor Γ could not be checked. Scarbath-Evers et al. studied Au(100). Lim et al. and Sharma et al. support delocalization in other materials only. The Marks et al. source of τ_rad was not opened.

## 6. Methods

The state assignment uses good controls and the processing is documented with raw data (Topics 1, 2). Gaps: no fluence series (Topic 3); no fit criterion, uncertainties or k_CT and a bulk kernel in a thin film (Topic 4); a few numerical inconsistencies (Topic 5); no data or code statement and no count of repeats (Topic 6).

## 7. What would settle the open questions

1. Decays at three or more fluences over about a decade (with item 2, the main test for I-2 to I-4).
2. A refit with a slab or layer-summed annihilation kernel, one R_ee for all fluences and coverages, with uncertainties.
3. A calculated or independently measured R_ee and coherence length for these films (with item 2, the smallest set that would resolve the Critical finding I-1).
4. Peak position, width and area against delay.
5. A 3 ML fit including the substrate transient and the measured instrument response.
6. A layer-resolved lifetime plot, and release of traces and code.

## 8. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: the long-lived state is the Frenkel exciton | established |
| B-02: no need to overcome the transport gap | established |
| C-03: annihilation accounts for the sub-ps decay | established in part |
| C-04: slow decay purely from diffusion to the sink | established in part |
| D-01: channels and time windows disentangled | established in part |
| D-04: R_ee ≈ 15 nm describes the data | established in part |
| D-08: delocalization is an important ingredient | not established |
| E-01: lifetimes mapped against distance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stranski-Krastanov growth | 1 | Supported | none | Medium |
| A-02 | Davydov assignment | 1 | Supported | none | Medium |
| A-03 | Crystallite threshold | 1 | Partially Supported | Cosmetic | High |
| B-01 | Frenkel exciton assignment | 1 | Supported | none | High |
| B-02 | No need to exceed the transport gap | 2 | Supported | none | High |
| B-03 | 2.47 against 2.32 eV | 1 | Supported | none | Medium |
| B-04 | Prompt population | 1 | Supported | none | Medium |
| B-05 | No exciton in the wetting layer | 1 | Supported | none | High |
| C-01 | Lifetime rises with coverage | 1 | Supported | none | High |
| C-02 | 50 fs charge transfer at 3 ML | 2 | Partially Supported | Minor | Medium |
| C-03 | Annihilation as the sub-ps channel | 2 | Partially Supported | Major | Medium |
| C-04 | Slow decay set only by diffusion | 2 | Partially Supported | Major | High |
| C-05 | Direct against diffusive annihilation | 1 | Supported | none | Medium |
| C-06 | Direct energy transfer is minor | 2 | Partially Supported | Minor | Medium |
| C-07 | Photoluminescence is negligible | 1 | Supported | none | Medium |
| C-08 | Channels rather than species | 2 | Partially Supported | Major | Medium |
| D-01 | Disentangling by fitting | 2 | Partially Supported | Major | High |
| D-02 | Hopping time and D | 1 | Contradicted | Minor | High |
| D-03 | Diffusion constant | 2 | Partially Supported | Minor | Medium |
| D-04 | Annihilation radius of 15 nm | 3 | Partially Supported | Major | Medium |
| D-05 | Excitation density | 1 | Partially Supported | Minor | Medium |
| D-06 | Excited fraction | 1 | Contradicted | Minor | High |
| D-07 | Five or six molecules | 1 | Partially Supported | Cosmetic | High |
| D-08 | Delocalization as ingredient | 3 | Unsupported | Critical | Medium |
| D-09 | Depth weighting formula | 1 | Contradicted | Minor | High |
| D-10 | Layer weights | 1 | Supported | none | High |
| D-11 | 3 ML mismatch | 1 | Partially Supported | Minor | Medium |
| E-01 | Lifetimes mapped against distance | 2 | Partially Supported | Major | High |
| E-02 | General applicability | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Theilen et al. (doi:10.1103/3zmg-276c) | full_text | confirmed |
| C-002 | Varene et al. (doi:10.1103/physrevlett.109.207601) | abstract | confirmed |
| C-003 | Stallberg (doi:10.1103/physrevb.99.125410) | abstract | confirmed |
| C-004 | Marks et al. (doi:10.1016/s0301-0104(97)00274-7) | metadata | unverified |
| C-005 | Daniel (arXiv:cond-mat/0311655) | full_text | confirmed |
| C-006 | Mani et al. (doi:10.1021/jp045916x) | abstract | confirmed |
| C-007 | Sharma et al. (doi:10.1038/s41377-020-00347-y) | full_text | confirmed |
| C-008 | Lim et al. (doi:10.1103/physrevlett.92.107402) | abstract | confirmed |
| C-009 | Mikhnenko (doi:10.1039/c5ee00925a) | abstract | confirmed |
| C-010 | Fennel (doi:10.1103/physrevb.92.140301) | abstract | confirmed |
| C-011 | Jang (doi:10.1063/1.469196) | abstract | confirmed |
| C-012 | Scarbath-Evers et al. (doi:10.1039/c9nr06592j) | full_text | confirmed |
| C-013 | Bronsch et al. (doi:10.1021/acs.jpcc.8b07280) | abstract | confirmed |
| C-014 | Tavazzi et al. (doi:10.1063/1.2196037) | abstract | confirmed |
| C-015 | Wagner et al., Ref. 45 (doi:10.1016/j.synthmet.2011.07.014) | metadata | unverified |

## Appendix C: Limits of this review

- Publisher full texts were not available for Varene, Stallberg, Marks, Lim, Tavazzi, Fennel, Jang, Mikhnenko, Mani and Bronsch 2019; findings use abstracts or records only.
- Theilen, Daniel, Scarbath-Evers and Sharma were read as arXiv preprints; the Critical finding and several Major ones draw on the first two.
- The statement about Ref. 45 rests on its title only (C-015). The repository copy of Varene was blocked by the session's network settings.
- Γ = 4 Å^3/ps and τ_rad = 700 ps are unverified.
- Refs 1-5, 10-18, 20-24, 26-30, 32, 33 and 35-37 were not record-checked.
- Plot values are read by eye from 300 dpi renderings (about ±15 %).
- The re-implementation assumes a reflecting top layer, k_CT = 20 ps^-1 and a particular normalization; it is not the authors' code.
- No raw data or code were available.
