# Review of "Superstructures and magnetic orders in heavily Cu-substituted (Fe1−xCux)1+yTe"

| | |
|---|---|
| Paper | arXiv:2612.29972v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of the related DOI 10.1103/PhysRevB.109.045142; publisher page not reachable) |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium (Phases 0–7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The arXiv listing gives a related journal DOI (Physical Review B 109, 045142, 2024). The journal text could not be opened, so this review is of the arXiv v1 PDF only.

## 1. Summary

The paper reports neutron scattering on FeTe in which a large part of the Fe is replaced by Cu. The main observations hold: broad magnetic peaks near the stripe wave vector appear for x of about 0.4 and above, a superstructure with wave vector (1/3,1/3) appears with them, and at x of 0.55 and above a second lattice with its own superstructure is present. What goes further than the data is the interpretation of which atoms and which phase produce these signals. The single most important reason is that the structural and magnetic models are built from peak positions, with no comparison of intensities and no measurement of local composition. Fe-Cu ordering, ladders in one phase and a higher Cu content in the other are reasonable proposals, not established results.

**In plain language.** The experiments clearly show a repeating pattern and a weak, short-ranged magnetism in this material. They also show that the crystals with the most copper contain two slightly different structures at once. The paper's picture of how the iron and copper atoms are arranged is plausible but has not been tested directly.

## 2. What the paper establishes

- Short-range magnetic order near (1/2,1/2,1/2), split along the longitudinal direction, absent at x = 0.25 (B-01, B-05), with a shared temperature dependence (B-03) and clear magnetic character (B-07). The moment direction is consistent with longitudinal alignment (B-06).
- A half-integer-L (1/3,1/3) superstructure from x = 0.42 (C-01, E-01) and a second lattice about 3% larger in-plane spacing at high x, with integer-L superstructure peaks that are structural (C-02, C-03).
- Magnetic correlations much shorter than the structural ones (D-02).
- Sharp magnetic peaks at x = 0.55 (D-03), at positions that a simple Fe-chain model predicts (D-05).
- Stripe-like correlations occur in several diluted iron compounds, including this one (E-07).

The use of a composition with no signal as a control, temperature and momentum dependence to separate magnetic from nuclear scattering, rocking scans to exclude a misaligned grain, and the stated lower-limit caveat on correlation lengths are sound practice.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: Atomic arrangement inferred from peak positions alone (E-05, E-06)

A (1/3,1/3) wave vector fixes the size of the repeating cell, not what repeats. No structure factors are compared with the measured intensities. The interstitial site, 20 to 37% occupied, is left out of every model (Table I). The calculations compare five structures chosen to have the observed periodicity, without magnetism or disorder; SS3 lies about 1.5 meV above the SS2–SS4 line (Sec. III.F, Fig. 13f). The paper presents Fe-Cu ordering as a suggestion, which stands as such (E-02): the superstructure comes with Cu rather than with interstitial content (x = 0.55 and x = 0.25 both have y = 0.20). Section III.F does not single out a structure for the half-integer-L phase, but notes that both candidates contain Fe ladders; the closing summary states ladders as a finding, although other structures outside the five were not tested. A refinement of integrated intensities against Fe-Cu, interstitial and displacement models would resolve this.

#### I-2: The link between magnetism and the half-integer-L superstructure (D-01)

The two signals are found in the same samples. Section IV says their intensities evolve similarly, but Fig. 14 shows the superstructure falling from x = 0.42 onward while the magnetic intensity doubles from 0.42 to 0.48; the ratio changes about fivefold across the series. Both signals are absent at x = 0.25 and present from 0.42, and the two intensities need not be proportional, so co-occurrence stands; a structural link is not shown. Stripe-type short-range order also occurs in Ba(Fe1−xCux)2As2 without a detected superlattice [C-003]. More compositions, or volume fractions of both, would test the link.

![Superstructure and magnetic intensities against x](figures/fig14ab.png)

*Compare the trend of the squares in (a) with panel (b) between x = 0.42 and 0.48. From Fig. 14 of Cao et al., arXiv:2612.29972v1; cropped to panels (a) and (b).*

#### I-3: Composition and magnetism of the second phase (C-05, D-04)

The second lattice is real, but its higher Cu content is inferred from lattice spacings by analogy with arsenides [C-002]; in Cu-doped FeTe at low Cu content no c-axis contraction is established [C-005]. Its growth with x makes Cu enrichment likely but does not measure it. The sharp magnetic peaks are assigned to this phase by elimination and a model, in one sample, without checking that they index on its larger lattice. Local composition analysis, and positions and intensities of the sharp peaks in the x = 0.58 and 0.61 crystals, would settle both.

## 4. Minor and cosmetic points

- B-02: the printed formula ξ110 = a/(√2πκ) is twice too large; the plotted values agree with a/(2√2πκ). The formula should be corrected.
- C-04: the positional argument does not exclude a second harmonic of an incommensurate modulation; the separate (2,2,0) peak carries the conclusion.
- C-06: the 0.4% c-axis difference comes from one comparison with no uncertainty.
- C-08: the peak shapes favour twinned twofold domains but do not exclude two independently correlated modulations in one region.
- C-09: the L = 1/2 intensity already falls before the second phase appears, and line integrals are not volumes.
- C-11: transport cannot rank a phase that was never measured alone.
- E-04: neglecting magnetism in the calculations is not justified by the growth temperature.
- E-08: semiconducting transport does not by itself establish local moments.
- The CORELLI data do not show the δ splitting (stated, not explained); the x = 0.49 correlation length (about 10 Å) is about half that at x = 0.48 (18 Å).
- Cosmetic: Fig. 5 caption says (b) for panel (c); Fig. 6 caption gives (g) for (h); "0.62" for 0.61 on p. 11; Fig. 2b labels a Growth C sample x = 0.43, which Table I does not list; "Coutns" in Fig. 5a; the arXiv listing abstract contains stray markup.

## 6. References

Refs. [19], [26], [27] and [47] support the uses checked. Ref. [22] supports the ordering, temperature-dependence and Cu-valence statements; the lattice-parameter trend attributed to it was not in the main text read. Ref. [29] could not be opened. All 61 DOIs checked match their records with no notice returned; references other than those named above were not read.

## 7. Methods

Diffraction separates magnetic from nuclear signals well but stops at peak positions. Phase composition is unmeasured and interstitial content varies with x. Fits are clearly shown and lower limits stated, with one wrong formula. The calculations are a narrow, non-magnetic comparison. No data or code statement is given.

## 8. What would settle the open questions

1. Intensity refinement of both superstructures, including interstitial and displacement models (I-1).
2. Spatially resolved composition of the two lattices (I-3).
3. Indexing and intensity of the sharp magnetic peaks against the second lattice in x = 0.55, 0.58 and 0.61 (I-3).
4. Volume fractions or more compositions between 0.25 and 0.55 (I-2).
5. Single-domain diffraction (C-08).
6. Magnetic calculations with a wider ordering search (I-1).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: short-range order near the stripe vector for x ≳ 0.4 | established |
| C-01: superstructure at (1/3,1/3,1/2) | established |
| C-02: inter-grown phase for x ≳ 0.55 | established |
| C-05: that phase is Cu-richer | established in part |
| D-01: magnetic order associated with the superstructure | established in part |
| D-02: magnetic correlation length is shorter | established |
| D-04: sharp magnetic peaks belong to the inter-grown phase | established in part |
| E-01: √2×3√2 in-plane cell | established |
| E-02: peak positions suggest Fe-Cu ordering | established, as a suggestion |
| E-05: calculations corroborate chains and ladders | established in part |
| E-06: FCT II contains Fe ladders | established in part |
| E-07: stripe-type magnetism is common in diluted compounds | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample compositions | 1 | Supported |  | High |
| A-02 | Resistivity trend | 1 | Supported |  | High |
| A-03 | Agreement with earlier transport | 1 | Supported |  | Medium |
| B-01 | Short-range order near the stripe vector | 2 | Supported |  | High |
| B-02 | Formula for the in-plane correlation length | 1 | Contradicted | Minor | High |
| B-03 | Common temperature dependence | 1 | Supported |  | High |
| B-04 | Temperature-independent correlation length | 1 | Supported |  | Medium |
| B-05 | Splitting is longitudinal | 2 | Supported |  | Medium |
| B-06 | Moment direction | 2 | Supported |  | Medium |
| B-07 | Diffuse scattering is magnetic | 1 | Supported |  | High |
| C-01 | Half-integer-L superstructure | 2 | Supported |  | High |
| C-02 | Inter-grown phase | 2 | Supported |  | High |
| C-03 | Integer-L peaks are structural | 1 | Supported |  | High |
| C-04 | Incommensurate modulation excluded | 2 | Partially Supported | Minor | Medium |
| C-05 | Cu content of the inter-grown phase | 2 | Partially Supported | Major | Medium |
| C-06 | Out-of-plane spacing of the second phase | 2 | Partially Supported | Minor | Low |
| C-07 | Anisotropic superstructure peak shapes | 1 | Supported |  | Medium |
| C-08 | Twofold symmetry of the superstructure | 2 | Partially Supported | Minor | Medium |
| C-09 | Volume competition of the two phases | 2 | Partially Supported | Minor | Medium |
| C-10 | Correlation lengths of the superstructure | 1 | Supported |  | Medium |
| C-11 | Which phase is most insulating | 2 | Unsupported | Minor | Medium |
| D-01 | Association of the magnetic order with FCT II | 2 | Partially Supported | Major | Medium |
| D-02 | Relative correlation lengths | 1 | Supported |  | High |
| D-03 | Sharp magnetic peaks at x = 0.55 | 2 | Supported |  | High |
| D-04 | Assignment of the sharp peaks to FCT III | 2 | Partially Supported | Major | Medium |
| D-05 | Model reproduces peak positions | 2 | Supported |  | Medium |
| E-01 | Size of the superstructure cell | 1 | Supported |  | High |
| E-02 | Origin in Fe-Cu ordering | 2 | Supported |  | Medium |
| E-03 | Computed energies of the candidates | 1 | Supported |  | Medium |
| E-04 | Neglect of magnetism in the calculations | 2 | Unsupported | Minor | Medium |
| E-05 | Calculations corroborate chains and ladders | 2 | Partially Supported | Major | Medium |
| E-06 | Ladders in FCT II | 2 | Partially Supported | Major | Medium |
| E-07 | Stripe-type magnetism is common | 2 | Supported |  | Medium |
| E-08 | Local-moment origin | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Song et al., Nat. Commun. 7, 13879 (2016), doi:10.1038/ncomms13879; arXiv:1504.05116 | full_text | confirmed |
| C-002 | Yan et al., Phys. Rev. B 87, 075105 (2013), doi:10.1103/PhysRevB.87.075105; arXiv:1212.0295 | full_text | confirmed |
| C-003 | Wang et al., Phys. Rev. B 96, 161106 (2017), doi:10.1103/PhysRevB.96.161106; arXiv:1709.09201 | full_text | confirmed |
| C-004 | Song et al., Phys. Rev. Lett. 122, 087201 (2019), doi:10.1103/PhysRevLett.122.087201; arXiv:1901.11206 | full_text | confirmed |
| C-005 | Wen et al., Phys. Rev. B 86, 024401 (2012), doi:10.1103/PhysRevB.86.024401; arXiv:1205.5069 | full_text | confirmed |
| C-006 | Valdivia et al., Phys. Rev. B 91, 224424 (2015), doi:10.1103/PhysRevB.91.224424 | metadata | unverified |
| C-007 | Cao et al., Phys. Rev. B 109, 045142 (2024), doi:10.1103/PhysRevB.109.045142 (journal version; not read) | metadata | unverified |

The core checklist cards' benchmark sources were not opened in this run.

## Appendix C: Limits of this review

- The journal version (PRB 109, 045142) was not compared.
- Ref. [29] and the supplement of Ref. [22] were not read.
- No raw data or calculation files are available; DFT energies and fits were not recomputed. Widths and intensities were read from plots.
- The statement that Fe and Cu neutron scattering lengths differ only modestly is from recollection; the reference tables could not be reached.
