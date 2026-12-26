# Review of "Interface-Confined Superconductivity with Thickness-Independent Superfluid Stiffness in (Pb,Sn)Te/FeTe Bilayers"

| | |
|---|---|
| Paper | arXiv:2607.17539v2 (PDF; the arXiv listing abstract is worded more strongly) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Supplementary figures S1-S8 were not available. Sources were read mostly as arXiv versions, and the records of the paper's remaining references were matched without reading them.

## 1. Summary

The paper grows Pb1-xSnxTe on FeTe across the full composition range and reports superconductivity near 12 K throughout, a similar superfluid stiffness for all compositions, a stiffness that does not grow with film thickness, and Dirac surface states that appear as the telluride becomes a topological crystalline insulator (TCI). The transport result and the central confinement argument hold: Tc is flat in composition, and for SnTe/FeTe the stiffness does not scale with either layer thickness. The electronic-structure and platform claims are weaker than worded: the Dirac states are not resolved in the spectra, and superconductivity is placed at a buried interface while those states are on the far surface. The claim that stiffness is independent of composition and thickness also needs a narrower scope.

**In plain language.** Stacking two non-superconducting materials gives superconductivity whichever version of the top material is used. The evidence that it lives only in a thin layer is reasonably good for one version of the top material. The evidence that the special surface electrons sought for quantum computing are present and superconducting is not there yet.

## 2. What the paper establishes

- Tc is 11.9-12.1 K for six compositions from PbTe to SnTe (C-01), so a topologically nontrivial neighbour is not needed (C-02, C-03, G-01).
- Bare FeTe in this study is not superconducting and 2 UC of SnTe turns superconductivity on (E-02, G-04); Tc saturates with thickness (E-04, E-05).
- The sheet stiffness is extracted without assuming a thickness (D-01), and trivial and Sn-rich films have stiffness of the same size (D-08).
- Three SnTe/FeTe films with m = 8 to 24 and n = 10 to 25 have nearly the same stiffness (F-01). Neither layer can then carry a uniform condensate through its full thickness (F-03, F-05), which makes a layer near the interface the natural reading (F-04).
- The data are consistent with Te-assisted removal of interstitial Fe, as a possibility (G-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Dirac surface states and the topological transition are not shown directly (B-06, B-08, B-09, B-10)

In Fig. 2k,l the arrows marked "SS" point at weak intensity just above EF with no separate linear branch or Dirac point; the x = 0.6 panel, on the trivial side of the calculation, looks much the same. The two Fermi-surface lobes also already appear at x = 0.6. Spectra for x ≤ 0.4 were taken at 30 K and for x ≥ 0.6 at 300 K, so temperature changes with composition where the spectra change. The calculated Dirac points lie 0.11-0.15 eV above EF, where the 300 K occupation is about 1.4 % or less. The paper chose 300 K to reach states above EF. The TCI phase of SnTe is well established [C-004, C-006], so the transition is likely in these films; ARPES here shows the spectral evolution, not the surface states or the inversion. Resolved dispersions at one temperature would settle it.

#### I-2: Independence from composition is stronger than the data (D-05)

Figure 3d rises steadily from 30.3 K at x = 0.2 to 42.3 K at x = 1, about 40 %, with bars of about 2 K, and all three films with x ≥ 0.6 lie above both with x ≤ 0.2. With one film per composition this may be film-to-film scatter; neither scatter nor a trend has been measured. Replicate films at a few compositions would decide it. There is no x = 0.4 stiffness curve and the text does not say why (D-04).

#### I-3: Thickness independence is shown for SnTe only (F-02)

All three films in Fig. 4d have x = 1. The statement for Pb1-xSnxTe/FeTe generally needs at least one thickness series at another composition, for example x = 0.

#### I-4: Coexistence does not yet make a Majorana platform (H-01)

The superconductivity is placed at the buried interface; the Dirac states probed by ARPES are on the top surface about 15 nm away (for 24 UC), measured at 300 K on films on a different substrate type, mostly above EF. No superconducting gap on those states is shown. Low-temperature spectroscopy on a thin-overlayer film would test it.

## 4. Minor and cosmetic points

- The 4-8 UC thickness estimate uses values shown only in the unsupplied Fig. S8 (F-07). Published values for stoichiometric 40-UC FeTe give roughly 3-7 UC [C-001] (reviewer's order-of-magnitude estimate), and the thickness series itself bounds the region to about 10 UC.
- The Te-annealing mechanism is worded as possible and is not tested: no interstitial Fe or depth profile is measured (G-03). Sub-percent Pb doping of FeTe with no overlayer has been reported to give superconductivity near 12 K [C-003]; the paper neither cites nor excludes this.
- The x = 0.2 stiffness onset is about 9.7 K, outside the stated 10-11.5 K (D-02); screening onsets are 0.6-2.4 K below transport Tc (D-03).
- The points in Fig. 3d match Fig. 3c only if "0.5Tc" uses each screening onset, not the transport Tc of the caption; the stiffness error bars are undefined (D-07).
- "No systematic x dependence" is also used to dismiss the variation as non-intrinsic without repeat films (D-06).
- The transition width is not monotonic in m: 4.2 K at m = 6 against 3.0 K at m = 4 (E-03).
- The thickness thresholds are stated "independent of x" but were measured at x = 1 (E-01).
- The measured lattice constants equal bulk values, so strain is not shown as the reason for xc ≈ 0.72 (B-04); xc itself depends on the functional, from about 0.2 (PBE) (B-03); agreement with calculation is partly built in (B-05).
- Only the {110} mirrors protect the (001) Dirac cones, not all four of C4v (B-11).
- Earlier square-lattice CdTe substrates already qualify the suggested need for hexagonal neighbours (C-04).
- The x = 1 XRD scan has an unindexed reflection near 34° (A-05); the lattice constant fixes x only to about ±0.15 per film (A-02).
- RHEED, rocking curves, EDS and the FeTe SQUID data are in the unsupplied SI (A-01, A-03, A-04, F-06).
- The Zenodo DOI for the data was not registered on 2026-12-26; it may be a reserved, unpublished record (H-02).

## 6. References

Deep-dives: refs. 38, 15, 16, 14, 37, 30 support their use; ref. 11 and ref. 55 support it in part (the {110} mirrors only; 40-UC films only). Refs. 23-29, 31 and 32, on other telluride neighbours, were not opened; statements about them (C-01, C-03, G-01) rest on the paper's account and are unverified [C-012 to C-020]. One relevant uncited preprint was found [C-003]. The reference records that were checked match (three identifiers recorded by this review, for refs. 26, 31 and 35, were wrong and were corrected in Phase 7). No open copy of ref. 44 (the DCMI apparatus) was found.

## 7. Methods

In situ ARPES, stated transport criteria, a bare-FeTe control, two dense thickness series and a thickness-free stiffness analysis are sound. The gaps are: ARPES temperature confounded with composition; one film per stiffness condition; no DCMI uncertainty budget; a cross-technique thickness estimate whose inputs were not supplied; no resolving data record.

## 8. What would settle the open questions

1. DCMI on three or more independent films at x = 0, 0.2 and 1, plus x = 0.4.
2. A thickness series with DCMI at x = 0.
3. Low-temperature ARPES or two-photon photoemission resolving surface dispersions at x = 0.8 and 1.
4. Superconducting-gap spectroscopy on the surface states of a thin-overlayer film.
5. DCMI on stoichiometric FeTe of known thickness; depth profiling for interstitial Fe, Pb and Sn.
6. Publication of the data record and the SI.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: ARPES tracks trivial to TCI with Dirac states | established in part |
| C-01: Tc ≈ 12 K for all x | established |
| D-08: comparable stiffness across the transition | established |
| F-02: nearly thickness-independent stiffness in (Pb,Sn)Te/FeTe | established in part |
| F-03: superconductivity confined rather than throughout | established |
| G-01: insensitive to the neighbouring layer | established |
| G-02: consistent with Te-assisted Fe removal | established (as a possibility only) |
| H-01: platform for topological superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RHEED streaks | 1 | Cannot Evaluate | Minor | High |
| A-02 | Lattice constant and composition control | 1 | Partially Supported | Minor | High |
| A-03 | Rocking-curve widths | 1 | Cannot Evaluate | Minor | High |
| A-04 | Interface sharpness and no intermixing | 2 | Cannot Evaluate | Minor | High |
| A-05 | Phase uniformity from XRD | 1 | Partially Supported | Minor | Medium |
| B-01 | Fermi surface at low x | 1 | Supported | — | Medium |
| B-02 | Two features at high x | 1 | Supported | — | Medium |
| B-03 | Calculated gap closure | 2 | Partially Supported | Minor | High |
| B-04 | Strain explains xc | 2 | Unsupported | Minor | Medium |
| B-05 | Calculations reproduce experiment | 1 | Partially Supported | Minor | Medium |
| B-06 | Surface states resolved | 2 | Unsupported | Major | Medium |
| B-07 | Calculated Dirac-point energies | 1 | Supported | — | Medium |
| B-08 | Direct evidence for the transition | 2 | Unsupported | Major | High |
| B-09 | ARPES tracks trivial to TCI | 2 | Partially Supported | Major | Medium |
| B-10 | Surface states preserved for x ≥ 0.8 | 2 | Unsupported | Major | Medium |
| B-11 | Mirror planes and Dirac cones | 1 | Partially Supported | Minor | High |
| C-01 | Constant Tc across x | 2 | Supported | — | High |
| C-02 | Superconductivity not set by topology | 2 | Supported | — | Medium |
| C-03 | Neither topology nor lattice symmetry needed | 2 | Supported | — | Medium |
| C-04 | Prior neighbours mostly hexagonal | 1 | Partially Supported | Minor | High |
| D-01 | Stiffness independent of assumed thickness | 1 | Supported | — | High |
| D-02 | Upturn range | 1 | Contradicted | Minor | High |
| D-03 | Screening onset slightly below Tc | 1 | Partially Supported | Minor | High |
| D-04 | Similar curves and comparable values | 2 | Partially Supported | Minor | High |
| D-05 | No systematic x dependence | 2 | Partially Supported | Major | High |
| D-06 | Scatter is not intrinsic | 2 | Unsupported | Minor | High |
| D-07 | Values plotted against x | 1 | Partially Supported | Minor | Medium |
| D-08 | Comparable stiffness across the transition | 2 | Supported | — | Medium |
| E-01 | Thickness thresholds | 2 | Partially Supported | Minor | High |
| E-02 | Bare FeTe to 2 UC SnTe | 1 | Supported | — | High |
| E-03 | Monotonic narrowing | 1 | Contradicted | Minor | Medium |
| E-04 | Saturation temperatures | 1 | Supported | — | High |
| E-05 | Common mechanism from Tc evolution | 2 | Supported | — | Medium |
| F-01 | Stiffness curves overlap across thickness | 2 | Supported | — | High |
| F-02 | Nearly thickness-independent stiffness in (Pb,Sn)Te/FeTe | 2 | Partially Supported | Major | High |
| F-03 | Confined rather than throughout | 2 | Supported | — | Medium |
| F-04 | Confined near the SnTe/FeTe interface | 2 | Supported | — | Medium |
| F-05 | Total-thickness expectation | 1 | Supported | — | High |
| F-06 | 40-UC film has twice the stiffness of 20-UC | 2 | Cannot Evaluate | Minor | High |
| F-07 | Effective thickness 4 to 8 UC | 2 | Cannot Evaluate | Minor | Medium |
| G-01 | Insensitive to the neighbour | 2 | Supported | — | Medium |
| G-02 | Consistent with Te-assisted Fe removal | 2 | Supported | — | Medium |
| G-03 | Picture accounts for the observations | 2 | Partially Supported | Minor | Medium |
| G-04 | Superconductivity only on contact | 1 | Supported | — | Medium |
| G-05 | Recent stoichiometric FeTe result | 1 | Supported | — | High |
| H-01 | Platform for topological superconductivity | 2 | Partially Supported | Major | High |
| H-02 | Data openly available | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Li et al., Signatures of nodal superconductivity in stoichiometric FeTe, arXiv:2609.08116 (2026) | full_text | corrected |
| C-002 | Z.-J. Yan et al., Stoichiometric FeTe is a superconductor, Nature 652, 342 (2026) | full_text | confirmed |
| C-003 | H. T. Yi et al., Universal superconductivity in FeTe and all-iron-based ferromagnetic superconductor heterostructures, arXiv:2502.01838 (2025) | full_text | confirmed |
| C-004 | T. H. Hsieh et al., Topological crystalline insulators in the SnTe material class, Nat. Commun. 3, 982 (2012) | full_text | confirmed |
| C-005 | S.-Y. Xu et al., Observation of a topological crystalline insulator phase and topological phase transition in Pb1-xSnxTe, Nat. Commun. 3, 1192 (2012) | full_text | confirmed |
| C-006 | Y. Tanaka et al., Tunability of the k-space location of the Dirac cones in the topological crystalline insulator Pb1-xSnxTe, Phys. Rev. B 87, 155105 (2013) | full_text | confirmed |
| C-007 | P. Dziawa et al., Topological crystalline insulator states in Pb1-xSnxSe, Nat. Mater. 11, 1023 (2012) | full_text | confirmed |
| C-008 | Y. Sato et al., Superconductivity and suppressed monoclinic distortion in FeTe films enabled by higher-order epitaxy, Nat. Commun. 16, 10913 (2025) | full_text | confirmed |
| C-009 | Z. J. Yan et al., Meissner effect and nonreciprocal charge transport in non-topological 1T-CrTe2/FeTe heterostructures, Adv. Mater. 38, e20598 (2026) | full_text | confirmed |
| C-010 | M. Geilhufe et al., electronic structure of Pb1-xSnxTe under pressure and strain, arXiv:1508.04113 (2015) | full_text | removed |
| C-011 | DOI handle lookup for 10.5281/zenodo.21150459 (doi.org handle service), 2026-12-26 | full_text | confirmed |
| C-012 | Paper ref. 23: He, Q. L., Liu, H., He, M., Lai, Y. H., He, H., Wang, G., Law, K. T., Lortz, R., Wang, J. & Sou, I. K. Two-dimensional superconductivity at the interface of a Bi2Te3/FeTe heterostructure. Nat. Commun. 5, 4247 (2014). | metadata | unverified |
| C-013 | Paper ref. 24: Yasuda, K., Yasuda, H., Liang, T., Yoshimi, R., Tsukazaki, A., Takahashi, K. S., Nagaosa, N., Kawasaki, M. & Tokura, Y. Nonreciprocal charge transport at topological insulator/superconductor interface. Nat. Commun. 10, 2734 (2019). | metadata | unverified |
| C-014 | Paper ref. 25: Liang, J., Zhang, Y. J., Yao, X., Li, H., Li, Z. X., Wang, J., Chen, Y. & Sou, I. K. Studies on the origin of the interfacial superconductivity of Sb2Te3/Fe1+yTe heterostructures. Proc. Natl. Acad. Sci. USA 117, 221-227 (2020). | metadata | unverified |
| C-015 | Paper ref. 26: Yi, H., Hu, L. H., Zhao, Y. F., Zhou, L. J., Yan, Z. J., Zhang, R., Yuan, W., Wang, Z., Wang, K., Reifsnyder Hickey, D., Richardella, A. R., Singleton, J., Winter, L. E., Wu, X., Chan, M. H. W., Samarth, N., Liu, C. X. & Chang, C. Z. Dirac-fermion-assisted interfacial superconductivity in epitaxial topological-insulator/iron-chalcogenide heterostructures. Nat. Commun. 14, 7119 (2023). | metadata | unverified |
| C-016 | Paper ref. 27: Wang, Z., Xia, B., Paolini, S., Yan, Z. J., Xiao, P., Song, J., Gowda, V., Rong, H., Xiao, D., Xu, X., Wu, W., Wang, Z. & Chang, C. Z. Moiré engineering of Cooper-pair density modulation states. Nature 652, 335-341 (2026). | metadata | unverified |
| C-017 | Paper ref. 28: Yi, H., Zhao, Y. F., Chan, Y. T., Cai, J., Mei, R., Wu, X., Yan, Z. J., Zhou, L. J., Zhang, R., Wang, Z., Paolini, S., Xiao, R., Wang, K., Richardella, A. R., Singleton, J., Winter, L. E., Prokscha, T., Salman, Z., Suter, A., Balakrishnan, P. P., Grutter, A. J., Chan, M. H. W., Samarth, N., Xu, X., Wu, W., Liu, C. X. & Chang, C. Z. Interface-induced superconductivity in magnetic topological insulators. Science 383, 634-639 (2024). | metadata | unverified |
| C-018 | Paper ref. 29: Yuan, W., Yan, Z. J., Yi, H., Wang, Z., Paolini, S., Zhao, Y. F., Zhou, L., Wang, A. G., Wang, K., Prokscha, T., Salman, Z., Suter, A., Balakrishnan, P. P., Grutter, A. J., Winter, L. E., Singleton, J., Chan, M. H. W. & Chang, C. Z. Coexistence of Superconductivity and Antiferromagnetism in Topological Magnet MnBi2Te4 Films. Nano Lett. 24, 7962-7971 (2024). | metadata | unverified |
| C-019 | Paper ref. 31: Islam, S., Stanley, M., Richardella, A., Lee, S., Halanayake, K. D., Santhosh, S., Reifsnyder Hickey, D., Low, T. & Samarth, N. Emergent Superconductivity and Nonreciprocal Transport in a van der Waals Dirac Semimetal/Antiferromagnet Heterostructure. Nano Lett. 26, 11671-11678 (2026). | metadata | unverified |
| C-020 | Paper ref. 32: He, Z., Ma, C., Wang, J. & Sou, I. K. In-situ formation of superconducting FeTe/layered-MnTe heterostructures. arXiv:2404.08897 (2024). | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary figures S1-S8 and text were not supplied; no ancillary files; the data record did not resolve.
- Sources C-001 to C-010 were read as arXiv versions; published versions were not opened. C-012 to C-020 were not opened. Corrections on refs. 11 and 15 were not opened.
- Values read from figures carry the stated reading uncertainties; values read from the companion preprint's figure are coarse.
- References not on the reading list were checked for record only, or not at all (ref. 39), which is why citation verification is "partial". Phase 7 was done in a separate context.
- Refs. 50, 51 (FeSe comparison) and 44 (apparatus) were not read.
