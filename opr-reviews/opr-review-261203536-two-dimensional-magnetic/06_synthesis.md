# Review of "Two-Dimensional Magnetic Order with Vanishing Interlayer Coherence in a Spin-1 Triangular-Lattice Antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.03536, version v1 (2 Dec 2026), with appended Supplementary Materials |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), run as a single agent |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the layered spin-1 triangular antiferromagnet Rb2Ni(SeO3)2 orders at TN = 6.2 K with three-sublattice order inside each Ni layer but no phase coherence between layers, preceded by short-range correlations near 7 K. The measurements of the ordered state are solid: static order is clear in zero-field µSR, coherent 3D models fail against the powder neutron data, and the powder profile has the onset-and-tail shape expected from uncorrelated layers (D-06, D-07, D-09, C-05). What is not established is the strongest wording. "Vanishing" interlayer coherence is inferred from a narrow L scan and from a comparison of only the two limiting models, so a short interlayer correlation length is shown, not its absence (E-01, D-11). The specific 120° in-plane arrangement is assumed rather than tested (D-11). The separate 7 K scale is weakly supported by µSR, and the contrast with K2Ni(SeO3)2 is not supported by the sources on that compound (C-08, E-04, E-05). The main reason: the paper never quantifies interlayer correlations, in this compound or in its comparison compound.

**In plain language.** The authors made a new nickel compound in which magnetic atoms sit in stacked triangular sheets. Below about 6 K the magnetic moments in each sheet line up in a regular pattern, and the neutron data show that neighbouring sheets do not line up with each other in any regular way. That much is well supported. The claims that the sheets are completely unrelated, that the pattern in each sheet is the specific 120° arrangement, and that this compound differs in this respect from its potassium sister compound go further than the data shown.

## 2. What the paper establishes

- **Structure and samples (A-01 to A-05).** Three independent refinements (powder XRD, powder neutron, 293 single-crystal neutron reflections) establish the R-3m structure with no transition down to 1.5 K; the lattice expansion relative to K2Ni(SeO3)2 and the Ni–Ni distances were recomputed and agree. Crystals are well oriented with a narrow rocking curve.
- **A magnetic transition at 6.2 K (B-01, B-02, B-03, B-13).** A sharp λ anomaly in Cp, field-suppressed for H ∥ c, matched by a dχ/dT peak; a small hump just above TN, which an independent study of the same compound also sees [C-003].
- **Curie–Weiss parameters and frustration (B-09, B-10).** ΘCW of −71 and −86 K and frustration ratios of 11–14, consistent with the concurrent study.
- **Static magnetic order (C-01, C-04, C-05, C-06, C-07).** Zero-field µSR shows coherent oscillations with two well-defined local fields in about 90% of the sample below about 6.0 K; the wTF volume fraction has its midpoint at 6.07 K.
- **No coherent 3D order (D-01, D-03, D-05, D-06, D-07).** A magnetic signal at k = (1/3,1/3,0), a flat signal along (1/3,1/3,L) with no peak at L = 0, and failure of both symmetry-allowed 3D models (Fig. S2) together exclude long-range coherent stacking.
- **A random-layer line shape (D-08, D-09).** The SM derivation of the powder-averaged rod intensity is correct, and with the peak width fixed by resolution it reproduces the asymmetric onset at 0.76 Å⁻¹ and its tail. Using a fixed line shape with only the moment free is a strength of the analysis.
- **Ordered moment (D-10).** M = 2.2(3) µB per Ni, consistent within its uncertainty with a full S = 1 moment.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) "Vanishing" interlayer coherence is not shown; a short interlayer correlation length is (E-01, D-04, D-11, D-12).** The single-crystal L scan spans L = −0.3 to 0.3 r.l.u., a fifth of the 3 r.l.u. period over which nearest-layer correlations modulate the rod (Fig. 5b), and the paper itself says the interlayer correlation length "cannot be determined". The powder analysis compares only fully coherent (Fig. S2) and fully uncorrelated (Fig. 5c) stacking; no partial-correlation model is fitted. The in-plane width of the single-crystal peak (0.077 r.l.u. = 0.175 Å⁻¹, about 36 Å if intrinsic) is not compared with resolution, while the powder fit uses a resolution-limited width (D-02). The low-temperature Cmag ∝ T^2.92 points to excitations dispersing along c, and the paper does not reconcile this with decoupled layers (B-08). Nor does it explain how in-plane long-range order survives at finite temperature in incoherent near-Heisenberg layers, which isotropic Heisenberg layers cannot do [C-006]. *Resolve by:* an L scan over at least L = −2 to 3 with the resolution stated, fitted with a stacking-correlation model; the D23 resolution at (1/3,1/3,0).

**(b) The 120° in-plane arrangement is assumed (D-11, B-11).** It is chosen from the spin waves of K2Ni(SeO3)2 [C-002] and from easy-plane anisotropy. The concurrent study of the same compound reports easy-axis anisotropy (χc > χab) [C-003], and this paper's two crystals differ in absolute susceptibility by 11–22%, more than the anisotropy it measures (Fig. 3a vs 3e, 3b vs 3f). A 120° structure with moments in a plane containing c would change the powder tail and was not tested. A layer-disordered collinear structure would need an implausibly large amplitude (about 3.1 µB), which would exclude it, but the paper does not make that argument. *Resolve by:* refining alternative spin orientations against the same powder data with an agreement factor; ESR or angle-dependent magnetisation on one crystal of known mass.

**(c) The separate 7 K correlation scale is weakly supported (B-14, C-03, C-08).** Cp shows a small hump at 7.1 K, but Cmag has a much larger maximum near 28 K, so correlations develop far above 7 K. In µSR the volume fraction is at its baseline at 7 K; a fast-relaxing fraction of 6–20% appears only at 6.5–6.25 K, 0.2–0.4 K above µSR's own ordering point. A spread of ordering temperatures in the powder, or a thermometry offset between the closed-cycle µSR cryostat and the PPMS, would give the same result. The concurrent study's TN is 0.4 K higher [C-003]. No longitudinal-field data are shown. *Resolve by:* LF-µSR at 6.25–6.5 K and a fine scan from 6.0 to 7.5 K with thermometry cross-checked against Cp on the same powder.

**(d) The contrast with K2Ni(SeO3)2 is not supported (E-04, E-05, E-06, B-15).** The Conclusion describes K2Ni(SeO3)2 as having coherent order stabilised by weak interlayer coupling, but cites nothing for it. The inelastic study the paper cites reports "rods of scattering in the L-direction" in K2Ni(SeO3)2 too [C-002], and the original K2Ni(SeO3)2 paper gives a DFT interlayer exchange of −0.01 K [C-001]. Interlayer correlations were measured only in the Rb compound, so "further suppression" has no comparison behind it. An alternative the paper does not discuss: in this ABC-stacked R-3m structure each Ni sits above the centre of a triangle of the next layer, and for 120° order the three spins of that triangle sum to zero. A nearest-neighbour interlayer exchange therefore cancels at mean-field level in both compounds, which makes stacking disorder natural whatever the spacing (this is geometry from the paper's own structure, not a cited result). *Resolve by:* the same (1/3,1/3,L) scan on K2Ni(SeO3)2; J and J′ for both compounds.

**(e) Disorder is not excluded as strongly as stated (E-02).** The refinements are good, but no antisite occupancy is refined and no composition is measured. The checks offered for crystal quality ((00l) scans, rocking curve, Laue) do not detect stacking faults. *Resolve by:* refined occupancies, chemical analysis, and an (h0L) map to look for stacking-fault rods.

**(f) Significance (E-07).** "Model platform" holds as "promising candidate" until the points above are settled.

## 4. Minor and cosmetic points

- B-05: the lattice model is fitted at 70–170 K, near |ΘCW|, so Cmag is forced to about zero there (Fig. 2c shows it slightly negative near 80–100 K); the 97.6 ± 6.3% entropy carries no systematic error for this choice.
- B-06: the 28 K Cmag maximum is attributed tentatively to single-ion anisotropy, which would require a splitting comparable to the exchange; an exchange-driven short-range-order maximum or a subtraction artefact is at least as likely.
- B-11: the sign of the weak anisotropy is uncertain (see 3.2b).
- B-15, E-03, E-06: hedged causal statements with no test.
- D-02: "sharp" peak without resolution (see 3.2a).
- D-10: a full moment of gS with g ≈ 2.44 (from µeff) would be about 2.4 µB, and quantum reduction is expected; with ±0.3 µB the comparison cannot distinguish.
- C-02: no BTF error bars at 6.5–7 K.
- TN and Th,1 have no uncertainties; sample masses, addenda and the number of crystals are not reported.
- Table S2 reports χ² = 13.1 for the single-crystal refinement without comment.
- The random-layer line shape (Eq. 4) is the magnetic analogue of Warren's classical result [C-005], which is not cited.
- Reference [28] concerns electronic interlayer coherence in PdCrO2 [C-004], not magnetic stacking; the shared phrase may mislead.
- Reference [1] is listed as Annu. Rev. Mater. Res.; the 1994 record is in Annual Review of Materials Science.
- The 0.1 T and 1 T χ(T) curves differ by several percent in the paramagnetic range (Fig. 3e,f), which is not discussed.
- Data are available only on request.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [33] Li et al. 2023 (abstract only) [C-001]: supports TN ≈ 7 K for K2Ni(SeO3)2 and its quasi-2D character; the lattice parameters quoted could not be checked; nothing in it shows coherent 3D order.
- [34] Kim et al. 2026 (full text, arXiv version) [C-002]: supports the uses on pp. 1 and 6 (quasi-2D correlations, 120° spin-wave signature); does not support the Conclusion's picture of coherent stacking in K2Ni(SeO3)2, since it reports L rods.
- [46] Gui et al. 2026 (full text) [C-003]: concurrent study of the same compound. It agrees on the hump above TN and on the Curie–Weiss values, but reports the opposite anisotropy sign and TN = 6.6 K, neither of which the paper discusses.
- [28] Ghannadzadeh et al. 2017 (full text) [C-004]: supports in part; it concerns electronic, not magnetic, interlayer coherence.
- [35], [36] (abstracts) [C-007, C-008]: support broad features above TN from short-range correlations in other triangular magnets.
- Records of 48 of the paper's 49 outside references match; [31] could not be found; [9], [25], [26] carry published errata or corrections not relevant to the claims.

## 7. Methods

- Single-crystal neutron (Topic 1): raw data shown and background subtraction sound; resolution, counting and L range insufficient to quantify correlations.
- Powder line-shape analysis (Topic 2): correct derivation and a fixed line shape; comparison limited to two limiting models, with no agreement factors.
- µSR (Topic 3): sound for the ordered state; precursor regime lacks LF data and thermometry cross-checks.
- Specific heat (Topic 4): lattice subtraction is sensitive to the fit range and is not tested.
- Magnetometry (Topic 5): Curie–Weiss analysis sound; absolute normalisation differs by 11–22% between samples.
- Samples (Topic 6): growth well described; composition, occupancies and stacking faults not measured; number of samples unclear.
- Consistency (Topic 7): TN agrees across techniques within 0.2 K; the 7 K scale less so; all internal numbers checked agree.
- Availability (Topic 8): data on request; analytical model reproducible from the SM.

## 8. What would settle the open questions

1. A single-crystal (1/3,1/3,L) scan over at least L = −2 to 3 with the instrumental resolution stated, fitted with a stacking-correlation model (settles 3.2a, and with the same scan on K2Ni(SeO3)2 also 3.2d).
2. Refinement of the powder data with partial stacking correlation and alternative spin orientations, compared by an agreement factor (3.2a, 3.2b).
3. LF-µSR and a fine temperature scan between 6.0 and 7.5 K with thermometry cross-checked against Cp on the same powder (3.2c).
4. ESR g-factors or angle-dependent magnetisation on one crystal of known mass (3.2b).
5. Refined antisite occupancies, chemical analysis and an (h0L) reciprocal-space map (3.2e).
6. Inelastic neutron scattering of the dispersion along L, giving J′ (3.2a, 3.2d, B-08).
7. The lattice heat capacity from a nonmagnetic analogue or from fits over several ranges (B-05, B-06).

No finding is Critical, so no minimal set is needed for Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: 2D order with vanishing interlayer coherence | established in part |
| B-14: short-range correlations below 7 K, then TN = 6.2 K | established in part |
| C-08: µSR independently supports the separation of scales | established in part |
| D-12: single-crystal neutron shows in-plane order, diffuse along c | established in part |
| D-06: symmetry-allowed 3D models fail | established |
| D-07: conventional 3D long-range order cannot describe the data | established |
| D-11: well described by a layer-disordered 120° structure | established in part |
| E-02: no site mixing or stacking faults needed | established in part |
| E-07: a model platform | established in part |

## Appendix A: Verdict for every claim

Totals: 30 Supported, 12 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate (48 claims). Severities: 11 Major, 7 Minor, no Critical.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | R-3m, isostructural with K2Ni(SeO3)2 | 1 | Supported | none | High |
| A-02 | Lattice expansion 4.8% (c), 0.8% (a) | 1 | Supported | none | Medium |
| A-03 | High crystalline quality | 1 | Supported | none | Medium |
| A-04 | No structural transition to 1.5 K | 1 | Supported | none | High |
| A-05 | Ni–Ni distances; quasi-2D structure | 1 | Supported | none | High |
| B-01 | λ peak at 6.2 K, hump at 7.1 K | 1 | Supported | none | High |
| B-02 | λ = transition; hump consistent with short-range order | 2 | Supported | none | Medium |
| B-03 | Field suppresses λ peak, not hump | 1 | Supported | none | Medium |
| B-04 | Debye weights match atom counts | 1 | Supported | none | High |
| B-05 | Entropy 97.6 ± 6.3% of R ln 3 | 2 | Partially Supported | Minor | Medium |
| B-06 | 28 K maximum from single-ion anisotropy | 2 | Unsupported | Minor | Medium |
| B-07 | Cmag ∝ T^2.92 below TN | 1 | Supported | none | Medium |
| B-08 | T³ law does not imply 3D order | 2 | Partially Supported | Major | Medium |
| B-09 | µeff and ΘCW values | 1 | Supported | none | High |
| B-10 | Frustration parameters 11.4 and 13.9 | 1 | Supported | none | High |
| B-11 | Weak easy-plane anisotropy, near Heisenberg | 2 | Partially Supported | Minor | Medium |
| B-12 | χ maximum at 7–8 K: short-range correlations | 2 | Supported | none | Medium |
| B-13 | Field suppresses χ anomaly at TN | 1 | Supported | none | Medium |
| B-14 | Short-range correlations below 7 K, then TN = 6.2 K | 2 | Partially Supported | Major | Medium |
| B-15 | Lower TN from lattice expansion | 2 | Unsupported | Minor | Medium |
| B-16 | K2Ni(SeO3)2 single λ anomaly near 7 K | 1 | Supported | none | High |
| C-01 | wTF amplitude loss near 6 K | 1 | Supported | none | High |
| C-02 | Vmag rises and BTF shifts below ~7 K | 1 | Supported | none | Medium |
| C-03 | Magnetic correlations above TN (µSR) | 2 | Partially Supported | Major | Medium |
| C-04 | Vmag ≈ 50% at ~6 K | 1 | Supported | none | High |
| C-05 | ZF oscillations: static order below TN | 2 | Supported | none | High |
| C-06 | B1 = 187 G, B2 = 881 G | 1 | Supported | none | High |
| C-07 | Slow relaxation reflects fluctuations | 1 | Supported | none | Medium |
| C-08 | µSR independently supports separation of scales | 2 | Partially Supported | Major | Medium |
| D-01 | Magnetic scattering at k = (1/3,1/3,0) | 2 | Supported | none | High |
| D-02 | Sharp in-plane peak, FWHM 0.077 r.l.u. | 2 | Partially Supported | Minor | Medium |
| D-03 | Flat diffuse scattering along L | 2 | Supported | none | High |
| D-04 | Short interlayer correlation length | 2 | Supported | none | High |
| D-05 | NPD peak at 0.77 Å⁻¹ indexed by k | 1 | Supported | none | High |
| D-06 | Symmetry-allowed 3D models fail | 2 | Supported | none | High |
| D-07 | Conventional 3D long-range order excluded | 2 | Supported | none | Medium |
| D-08 | Uncorrelated stacking gives rods; Eq. 4 | 1 | Supported | none | High |
| D-09 | Model reproduces asymmetric peaks | 2 | Supported | none | Medium |
| D-10 | M = 2.2(3) µB consistent with 2.0 µB | 2 | Supported | none | Medium |
| D-11 | Layer-disordered 120° structure describes NPD | 2 | Partially Supported | Major | Medium |
| D-12 | SC neutron: in-plane order, diffuse along c | 2 | Partially Supported | Major | Medium |
| E-01 | 2D order with vanishing interlayer coherence | 3 | Partially Supported | Major | Medium |
| E-02 | No site mixing or stacking faults needed | 2 | Partially Supported | Major | Medium |
| E-03 | Separation shows roles of intra/interlayer coupling | 2 | Unsupported | Minor | Medium |
| E-04 | K2Ni(SeO3)2 has coherent order | 2 | Unsupported | Major | Medium |
| E-05 | Larger spacing linked to weaker interlayer correlation | 2 | Unsupported | Major | Medium |
| E-06 | Dimensionality sensitive to interlayer coupling | 2 | Unsupported | Minor | Medium |
| E-07 | A model platform | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Cryst. Growth Des. 23, 5137 (2023), doi:10.1021/acs.cgd.3c00386 (paper's [33]) | abstract | confirmed |
| C-002 | Kim et al., Phys. Rev. Lett. 137, 096701 (2026), doi:10.1103/k4tt-7fq3 (paper's [34]) | full_text | confirmed |
| C-003 | Gui et al., arXiv:2610.21154 (2026) (paper's [46]) | full_text | confirmed |
| C-004 | Ghannadzadeh et al., Nat. Commun. 8, 15001 (2017), doi:10.1038/ncomms15001 (paper's [28]) | full_text | confirmed |
| C-005 | Warren, Phys. Rev. 59, 693 (1941), doi:10.1103/PhysRev.59.693 (not cited by the paper) | abstract | confirmed |
| C-006 | Mermin and Wagner, Phys. Rev. Lett. 17, 1133 (1966), doi:10.1103/PhysRevLett.17.1133 (not cited by the paper) | abstract | confirmed |
| C-007 | Takatsu et al., Phys. Rev. B 79, 104424 (2009), doi:10.1103/PhysRevB.79.104424 (paper's [36]) | abstract | confirmed |
| C-008 | Tokiwa et al., Phys. Rev. B 73, 134414 (2006), doi:10.1103/PhysRevB.73.134414 (paper's [35]) | abstract | confirmed |

## Appendix C: Limits of this review

- Run as a single agent: no sub-agent tool was available, so Phase 7 was not done in a fresh context (see 07_verification.md).
- Reference [33] (Cryst. Growth Des.) was read at abstract level only; its lattice parameters and Cp curve for K2Ni(SeO3)2 were not checked.
- Reference [34] was read as its arXiv preprint, not the published Letter.
- Warren [C-005], Mermin–Wagner [C-006], [35] and [36] were read at abstract level.
- Other references of the paper were checked at record level only (verify_citations.py); [31] could not be found.
- No raw data were available (data on request only); values were read from the figures, which limits the precision of numbers such as Vmag, BTF and the χ comparisons between samples.
- The instrumental resolution of D23 was not looked up; the review states the paper's omission and does not assume a value.
- No supplementary material was missing: the Supplementary Materials are appended to the arXiv PDF, and arXiv lists no ancillary files.
