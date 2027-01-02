# Review of "Measurements of electronic band structure in CeCoGe3 by angle-resolved photoemission spectroscopy"

| | |
|---|---|
| Paper | arXiv:2601.12615v1 |
| Notices on the paper | none found on the arXiv page or the Crossref record of the journal version |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; a journal version (Condens. Matter 11(1), 8, 2026) exists and was not read.

## 1. Summary

The paper maps CeCoGe3 with ARPES at 30 K and reports agreement with LDA+Gutzwiller bands after a 180 meV shift, predicted topological nodal lines, a surface state, and folded bands from a unit-cell reconstruction. The mapping itself and the surface state stand. Agreement with calculation holds in part. Two headline statements are not established: the nodal lines, because the helicity-dependent peak shifts are far smaller than the linewidth and no splitting is resolved; and the reconstruction, because k⊥ broadening, which the paper itself estimates and which by itself puts some weight from ΓZ away into the spectra, is not tested as the source, and no independent sign of a new period is shown. The most important reason is that neither claim is tested against its ordinary explanation.

**In plain language.** The authors shone light on a crystal and measured the energies and directions of the electrons that came out, to see how electrons move inside it. The maps and one surface feature look sound. The paper also reports special "nodal line" crossings and a new repeating pattern in the crystal. The measurements shown cannot yet tell these apart from blurring and other known effects of the technique.

## 2. What the paper establishes

- The measurement covers the 3D Brillouin zone at 30 K, above the magnetic transitions (A-01, A-03), on a cleave free of detectable Bi flux (A-02).
- Ge 3d spectra need two doublets; their ratio has a minimum near 88 eV with both background choices (B-01, B-02, B-03).
- A sharp band near |k| = 0.46 Å⁻¹ at EF, with v about 2 eV·Å and no kz dispersion, absent from the bulk calculation (D-01, D-03).
- Extra intensity resembling bulk bands ΓZ away in kz is observed in several cuts (E-01).
- Supporting literature statements on hybridization, prior temperature-dependent ARPES and the predicted topology are correct (C-05, G-01, G-03).

The supplement shows all core-level fits at all photon energies with two backgrounds, and a contaminated survey spectrum for comparison. The text also lists where data and calculation differ.

## 3. Main problems

### 3.1 Critical

#### I-1: Folding and reconstruction are not separated from k⊥ broadening (E-02)

The argument is that extra features resemble bands ΓZ away in kz (E-01). The photoemission final state is damped, which broadens k⊥ by about 1/λ and favours the extrema of the kz dispersion, here Γ and Z [C-001]. Reviewer's estimate, assuming a Lorentzian of full width 1/λ, period 4π/c = 1.28 Å⁻¹ with c = 9.835 Å [C-002]: the weight density half a period from the nominal kz is ((1−r)/(1+r))² of that at it, r = exp(−c/4λ), or 0.15, 0.09, 0.06 for λ = 3, 4, 5 Å; the half period centred on the other plane holds about 15–24% of all weight. The estimate ignores matrix elements and the dispersion. The stronger extra features at 90 and 82 eV look more intense than this alone would give, so broadening is not shown to explain them either; no intensity comparison is made. The paper states Δk⊥ (p. 7) and invokes it only when discussing q. No diffraction or microscopy evidence of a new period is given. What would resolve it: a superlattice reflection at 30 K (LEED, X-ray), or extra bands that persist where λ is several times longer. A reconstruction remains possible; it has not been shown.

#### I-2: The nodal lines are not resolved (F-01, F-02)

Fig. 6(b) arrows, placed by eye, differ by 0.02–0.06 Å⁻¹ between helicities on MDCs about 0.2–0.3 Å⁻¹ wide. The authors can reply that the separation is largest mid-way and small towards the two predicted crossings. That pattern is there by eye, but it has no fit or uncertainty, reaches twice the calculated maximum of about 0.03 Å⁻¹, and sits on line shapes that also differ in width between helicities; at EF the data are about 0.1 Å⁻¹ from the calculated crossing. Circular dichroism carries matrix-element contributions even for bulk bands [C-012], and Fig. S6 shows broad single-sign dichroism with nothing special at the marked crossings. An earlier study of the same compound states the splitting was too small to resolve in its data [C-003]. The spectra are compatible with the calculation; they do not identify a nodal line. Resolution: fitted MDCs with errors, a control band with no predicted splitting, or measurements that resolve two branches.

### 3.2 Major

#### I-3: Agreement with calculation is partial (C-01)

The comparison is by eye, after an empirical 180 meV shift and with bands from ΓZ away added. Several Fermi maps (c1, d1, e1, e2) differ from the calculation at their nominal kz, and the N–P plane agrees poorly; the paper says so. "In large part" should be narrowed to the dispersive bands deeper than about 0.3 eV binding energy.

#### I-4: The quantum-oscillation agreement has no comparison behind it (C-06)

The Conclusions state agreement with quantum oscillation experiments. No section, figure or supplementary item makes that comparison. Published de Haas–van Alphen branches exist [C-006] and could be compared.

#### I-5: The stated ordering vector does not match the overlaid bands (E-04)

The dashed "folded" bands are shifted by ΓZ, which is 2π/c = 0.64 Å⁻¹, that is (0,0,1) in conventional reciprocal units. The text calls this q = (0,0,1/2) and relates it to the magnetic order, whose wavevectors are given in conventional units [C-002]; in those units (0,0,1/2) shifts by ΓZ/2. A Γ↔Z folding would still double the primitive cell, but it is not that magnetic wavevector. The reasons offered for preferring it (E-05) do not select it either: the Discussion cites a "ΓZ/2 periodicity" of Fig. 4(b), where the reviewer's row correlation shows maxima near 1.25 and 0.6 Å⁻¹ and none at 0.32 Å⁻¹ (E-03). Resolution: state the convention and overlay what each candidate q predicts.

## 4. Minor and cosmetic points

- The preference for q = (0,0,1/2) is not supported; the paper itself calls it slight (E-05).
- Fig. 4(b) shows a ΓZ component beside the bulk period, which still dominates (E-03).
- No measurement places the reconstruction at the surface; the paper words this as tentative. The information depth, 8–12 Å, is about one conventional cell along c (E-06).
- The surface assignment of Ge doublet 1 is not shown: at 70 and 115 eV λ is nearly equal but the doublet ratio is 0.75 against 1.39 (linear) or 1.19 (Shirley). The paper states the assignment as conditional on initial-state effects; emission-angle dependence would test it (B-04).
- The Ge 3d chemical shift in Fig. 2(c) is about 0.25 eV, not the stated ≈0.5 eV (B-05, Contradicted).
- The ≈10% spread of λ around 4 Å is the central model curve; the envelope is about 3–5.3 Å (B-06).
- The 180 meV shift has no stated determination and does not suit all bands (C-02).
- The f-free calculation moves some bands the right way but unevenly and is not overlaid on data (C-03).
- A single momentum window cannot fix the 4f5/2 to 4f7/2 ratio (C-04).
- Fig. 4 panels c2 and d2 agree only loosely with calculation (C-07).
- LH-strong features must also be present in the circular sum, at lower contrast (D-02).
- The −0.6 eV band bottom is not visible in Fig. 5 (D-04).
- Δk⊥ = 1/λ with λ = 4 Å is 0.25 Å⁻¹ (20%), not 0.2 Å⁻¹ (17%) (E-07).
- The nodal crossing near EF is a shifted calculation, not a measurement (F-03).
- Ref. [12] does not study Weyl nodes in CeCoGe3 (G-02).
- The Ge termination attributed to Ref. [10] is not in its preprint; published version not read (G-04).
- Cosmetic: kF is printed in Å instead of Å⁻¹; p. 4 says "half the ΓZ distance" where the dashed bands are a full ΓZ away; "elections" for "electrons" (p. 5); "CeGoGe3" in the supplement; the CD colour convention is reversed between Figs. S6 and S7.

## 5. Concerns raised at intake

None (standard review).

## 6. References

All 35 records were looked up and match; Ref. [34] carries a published correction on which no claim leans. Ref. [4], [29] and [33] support their use. Ref. [31] gives the wavevectors quoted, but they do not correspond to the overlaid shift. Ref. [10] supports the temperature-dependence statement; the termination statement could not be checked. Ref. [12] does not support its use. Refs. [9], [11], [18] were read as abstracts; for Ref. [28] the abstract does not settle the point.

## 7. Methods

Sound: photon-energy mapping and inner potential, flux screening by core levels, core-level fitting shown in full. Gaps: k⊥ broadening not applied to the interpretation; comparison with calculation by eye; no fits or errors for the helicity shifts; no count of samples or cleaves; light geometry not stated; data promised after publication, no code.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Diffraction (LEED, X-ray) at 30 K for a new period, or ARPES where λ is much longer; and a k⊥-broadened simulation.
2. MDC fits with errors for both helicities, on the nodal path and on a control band.
3. Calculations folded by each candidate q, with q in conventional units.
4. Extracted dispersions against calculation, including the f-free one.
5. Comparison of ARPES Fermi-surface areas with dHvA frequencies.
6. Emission-angle dependence of the Ge 3d doublets.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: mapping of the whole zone | established |
| C-01: agreement in large part with calculations | established in part |
| D-01: surface state | established |
| E-01: extra bands resembling bands ΓZ away | established |
| E-02: folded bands from a reconstruction | not established |
| F-01: predicted topological nodal lines | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | measurement temperature | 1 | Supported | none | High |
| A-02 | flux-free cleave | 1 | Supported | none | High |
| A-03 | mapping of the whole zone | 1 | Supported | none | High |
| B-01 | four Ge 3d components | 1 | Supported | none | High |
| B-02 | doublet 1 maximal near 90 eV | 1 | Supported | none | High |
| B-03 | trend robust to background | 1 | Supported | none | High |
| B-04 | doublet 1 is the surface species | 2 | Unsupported | Minor | Medium |
| B-05 | 0.5 eV surface chemical shift | 1 | Contradicted | Minor | High |
| B-06 | IMFP and surface sensitivity | 1 | Partially Supported | Minor | Medium |
| C-01 | agreement with calculations | 2 | Partially Supported | Major | Medium |
| C-02 | 180 meV rigid shift | 1 | Partially Supported | Minor | Medium |
| C-03 | shift explained by f-in-core | 2 | Partially Supported | Minor | Medium |
| C-04 | localized 4f from valence spectrum | 1 | Partially Supported | Minor | Medium |
| C-05 | polycrystal support for weak hybridization | 1 | Supported | none | Medium |
| C-06 | agreement with quantum oscillations | 2 | Unsupported | Major | High |
| C-07 | Fermi maps at c2, d2, g2 | 1 | Partially Supported | Minor | Medium |
| D-01 | new surface state | 2 | Supported | none | Medium |
| D-02 | polarization dependence | 1 | Partially Supported | Minor | Medium |
| D-03 | Fermi crossing and velocity | 1 | Supported | none | High |
| D-04 | surface-band bottom | 1 | Unsupported | Minor | Medium |
| E-01 | extra bands resemble bands ΓZ away | 2 | Supported | none | Medium |
| E-02 | folding from reconstruction | 3 | Unsupported | Critical | Medium |
| E-03 | periodicity in Fig. 4(b), Results | 2 | Partially Supported | Minor | Medium |
| E-04 | q of the dashed bands | 2 | Contradicted | Major | High |
| E-05 | q = (0,0,1/2) favoured; ΓZ/2 periodicity | 3 | Unsupported | Minor | Medium |
| E-06 | surface-stabilized cell doubling | 3 | Unsupported | Minor | Medium |
| E-07 | k⊥ uncertainty estimate | 1 | Partially Supported | Minor | High |
| F-01 | nodal lines in the data | 2 | Unsupported | Critical | Medium |
| F-02 | MDC splitting and re-joining | 2 | Unsupported | Critical | Medium |
| F-03 | crossing near EF | 1 | Partially Supported | Minor | Medium |
| G-01 | predicted topology | 1 | Supported | none | High |
| G-02 | studies of Weyl nodes | 1 | Partially Supported | Minor | Medium |
| G-03 | prior ARPES on Kondo competition | 1 | Supported | none | High |
| G-04 | Ge termination | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Strocov 2003 (read as preprint) | full text | confirmed |
| C-002 | Smidman et al. 2013 (preprint) | full text | confirmed |
| C-003 | Li et al. 2023 (preprint) | full text | confirmed |
| C-004 | Ivanov et al. 2021 (preprint) | full text | confirmed |
| C-005 | Moya et al. 2025 | full text | confirmed |
| C-006 | Thamizhavel et al. 2006 | abstract | confirmed |
| C-007 | Furuhashi et al. 2025 | abstract | confirmed |
| C-008 | Chen et al. 2018 | abstract | confirmed |
| C-009 | Skokowski et al. 2019 (preprint) | full text | confirmed |
| C-010 | Thamizhavel et al. 2005 | abstract | confirmed |
| C-011 | Damascelli 2004 (preprint) | full text | confirmed |
| C-012 | Sidilkover et al. 2025 (preprint) | full text | confirmed |
| C-013 | Gries 1996 | metadata | unverified |
| C-014 | Chikina et al. 2014 | metadata | unverified |
| C-015 | Mazzola et al. 2018 | metadata | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed. The journal version was not read; its publisher's host was not reachable.
- A web search for prior ARPES work on CeCoGe3 returned, unasked, a short summary of a published peer-review report on the journal version of this paper (two points about figures). The report was not opened and no finding here rests on it; the D-04 observation (band bottom not visible) had been noted before the search and overlaps one of those two points.
- Values read from figures carry the stated reading uncertainties; no raw data were available. The Fig. 4(b) correlation and Fig. 5 positions come from the rendered images.
- Sources read as preprints: Strocov, Smidman, Li, Ivanov, Skokowski, Damascelli, Sidilkover. Abstract only: Refs. [9], [11], [18], [28]. Not opened: Refs. [24], [34], [35] (no verdict rests on them) and the background references.
- The checklist items P-11 and P-12 are unverified judgement, without a benchmark source.
- The k⊥ weight estimate is a single-Lorentzian model with equal matrix elements, not a simulation of the experiment.
