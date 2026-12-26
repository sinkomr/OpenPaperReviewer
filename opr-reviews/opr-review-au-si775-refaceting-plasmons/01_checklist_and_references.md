# Phase 1: Checklist and reference triage

Part A was built in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Gaussian/Drude fits of loss spectra, Eq. (1) fits, dispersion fits, HWHM extrapolation.
- `references/checklists/physics/methods/vacuum-surfaces.md` (T-VACUUM-SURFACES): UHV surface preparation; results depend on a clean, reconstructed surface.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): each coverage appears to rest on one preparation.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sub-monolayer Au deposition with QMB coverage calibration (items 1, 2, 7 kept).
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the abstract claims a "sequence of refaceting transitions" (items 2, 4, 7 kept).

### Techniques without a card

- **SPA-LEED** (spot-profile analysis LEED) on vicinal surfaces: headline technique, no card. Ad hoc items P-21 to P-23.
- **Momentum-resolved HREELS / EELS-LEED** of low-dimensional plasmons: headline technique, no card (the optics `plasmonics.md` card covers near-field optics and was not selected). Ad hoc items P-24 to P-25.

### Dropped items

- C-CONTROLS 2 (blinding): not applicable to this kind of surface-science study; dropped.
- T-VACUUM-SURFACES 8 (controlled gas exposure): no gas dosing; dropped.
- T-REPRODUCIBILITY 6, 7 (inter-lab, round robin): dropped.
- T-THIN-FILM-GROWTH 3, 4, 5, 6, 8: RHEED, stoichiometry transfer, strain, interface, ALD: dropped.
- CL-PHASE-TRANSITIONS 1, 3, 5, 6: order parameter/thermodynamic/critical exponents/QCP: dropped (refaceting is a morphological coexistence, not a thermal transition).
- T-MODEL-FITTING 5: no model-comparison claim; dropped.

### Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available beyond the plotted figures? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis (fits, peak positions) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2c, 3b, 4, 5 |
| P-3 | Does each quantity have the same value across abstract, text, captions, SI? | C-CONSISTENCY 1 | Coverages for (111) onset; Fig. 2(e) vs text; Fig. S1 citations |
| P-4 | Can derived numbers (area fractions, Au budget, %SBZ) be recomputed? | C-CONSISTENCY 2 | Sec. III.B |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2(e), Fig. S1, Fig. 5(b) |
| P-6 | Separate measurements, separate data? | C-CONSISTENCY 4 | Figs. 3–5, S3 |
| P-7 | Is there a comparison where the claimed effect is absent? | C-CONTROLS 1 | k⊥ vs k∥; Si(553) reference |
| P-8 | Is each ordinary alternative to headline interpretations tested by a measurement? | C-CONTROLS 3 | (332) facet; insulating (111); e-h decay; QWS |
| P-9 | Is the evidence proportionate to each headline claim? | C-EVIDENCE 1 | H2, H3, H8, H9 |
| P-10 | Does more than one independent technique support each headline? | C-EVIDENCE 2 | LEED + EELS; no STM/ARPES/DFT |
| P-11 | Are abstract and conclusions no stronger than the results? | C-EVIDENCE 3 | Abstract vs Sec. III |
| P-12 | Any value beyond established limits? | C-EVIDENCE 4 | Plasmon widths, coverages |
| P-13 | Is every processing step described (background, fitting)? | C-PROCESSING 1 | Fig. 3b fits |
| P-14 | Are unprocessed data shown alongside processed? | C-PROCESSING 2 | Fig. 3 raw spectra |
| P-15 | Do features survive changes in processing? | C-PROCESSING 3 | HWHM vs background model |
| P-16 | Number of independent samples/preparations stated? | C-STATISTICS 1; T-REPRODUCIBILITY 1, 2 | All coverages |
| P-17 | Are uncertainties stated, and how obtained? | C-UNCERTAINTY 1; T-MODEL-FITTING 7 | Coverages, slopes, HWHM, %SBZ |
| P-18 | Is calibration described (QMB, momentum scale)? | C-UNCERTAINTY 3; T-THIN-FILM-GROWTH 2 | Coverage; %SBZ scale |
| P-19 | Model form, background and number of components justified? | T-MODEL-FITTING 1, 6 | Fig. 3b, Eq. (1) |
| P-20 | Instrument resolution accounted for in widths? | T-MODEL-FITTING 8 | Fig. 5b, S3 |
| P-21 | Are facet orientations determined from the energy (scattering-phase) dependence of spot positions, i.e. the inclination of facet rods in 3D reciprocal space, and not only from spot spacing at one energy? Benchmark: Horn-von Hoegen, Z. Kristallogr. 214, 591 (1999) [C-012]. | ad hoc | Fig. 2c, Sec. III.B |
| P-22 | Is a periodicity at an intermediate position distinguished from a disordered mixture of terrace widths (spot profile, higher orders, widths)? Benchmark: [C-012] (spot-profile analysis gives terrace/domain distributions). | ad hoc | (332) assignment |
| P-23 | Is the instrumental transfer width stated when correlation lengths are quoted? Benchmark: [C-012]. | ad hoc | Correlation lengths 150–180 nm |
| P-24 | Is the momentum scale and the k∥/k⊥ alignment of the EELS calibrated, and are plasmon dispersions compared with a reference system measured the same way? Benchmark: Nagao, Surf. Interface Anal. 40, 1764 (2008) [C-013]. | ad hoc | Figs. 3–4 |
| P-25 | Are loss features assigned to plasmons/QWS distinguished from vibrational losses and contamination (e.g. hydrogen) accumulating under the beam? Benchmark: Lichtenstein et al., PRB 93, 161408 (2016) [C-004]. | ad hoc | ~240 meV loss; ageing |
| P-26 | Base pressure and pressure during measurement stated? | T-VACUUM-SURFACES 1 | Methods |
| P-27 | Preparation recipe complete, temperature measurement stated, cleanliness checked? | T-VACUUM-SURFACES 3, 4 | Methods |
| P-28 | Time between preparation and data, and ageing / beam damage tested? | T-VACUUM-SURFACES 6, 7; T-REPRODUCIBILITY 5 | EELS series |
| P-29 | Growth conditions (substrate temperature, rate, post-anneal) complete? | T-THIN-FILM-GROWTH 1 | Methods; 700 °C anneal of Fig. 2e |
| P-30 | Substrate-only control: clean Si(775) taken through same heating without Au? | T-THIN-FILM-GROWTH 7 | Fig. 1c only |
| P-31 | Transition vs smooth crossover; coexistence ranges shown? | CL-PHASE-TRANSITIONS 2, 4, 7 | Coverage steps of 0.08 ML |
| P-32 | Analysis choices (which spectra/coverages shown, which excluded) disclosed? | C-STATISTICS 3 | 0.40 and 0.96 ML moved to SI |
| P-33 | Scatter consistent with stated uncertainties? | C-STATISTICS 4 | Figs. 4, 5 |

Benchmarks for ad hoc items: [C-012] Horn-von Hoegen 1999, [C-013] Nagao 2008, [C-004] Lichtenstein et al. 2016; verified in Phase 7.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 51 references with a DOI found by Crossref lookup: 48 matches, 2 flagged mismatch, 1 flagged not found. On inspection: [13] mismatch is only the diacritic in "Jałochowski" (matches); [31] Tzschoppe et al. record year 2019 vs cited 2018 (volume 31 is 2019; year mismatch, cosmetic); [40] "not found" is an identifier-parsing artefact of the Wiley SICI DOI (Crossref finds the record with title matching). References [1] (Wulff 1901), [20] (book chapter), [32] (book), [55] (PhD thesis) have no DOI: not checked. No correction, retraction or expression of concern was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] Braun et al., PRMaterials 1, 055002 (2017) | Source of the 0.32 ML Si(775)-Au structure; triple-chain metastable model; three bands at EF | Sec. III.A, III.B, III.C; Fig. 1g | matches | none | high |
| [30] Fink et al., Surf. Sci. 718, 122010 (2022) | Theoretical basis: surplus Au adsorbed near step edge with energy gain, destabilizes facet | Intro; Sec. III.B, III.C | matches | none | high |
| [47] Nagao et al., PRB 57, 10100 (1998) | Source that √3×√3-Au forms at "monolayer coverage" (used in Au budget) | Sec. III.B | matches | none | high |
| [46] Mamiyev et al., PRL 126, 106101 (2021) | Si(553) surplus tolerance 0.03 ML; HCW sensitivity to surplus Au | Sec. III.B, III.C | matches | none | high |
| [54] Lichtenstein et al., PRB 93, 161408 (2016) | Basis of dispersion fit lines (Fig. 4a); prior Si(775)/Si(553) comparison | Fig. 4 caption | matches | none | high |
| [42] Lichtenstein et al., PRB 97, 165421 (2018) | e-h continuum in Fig. 4b; no E0 dependence; plasmon-band link | Methods; Fig. 4b | matches | none | medium |
| [23] Sanna et al., JPCC 122, 25580 (2018) | Plasmon–band-structure relation for (553); HWHM argument | Sec. III.C | matches | none | medium |
| [5] Hild et al., Surf. Sci. 512, 117 (2002) | Prior (331) facets; faceting sequence | Intro; Sec. III.B | matches | none | medium |
| [6] Pedri, Wu, Gallagher, J. Phys. Conf. Ser. 61, 322 (2007) | Prior STM of Au-induced faceting of vicinal Si; (331) | Intro; Sec. III.C | matches | none | medium |
| [7] Pedri, Toppozini, Gallagher, Surf. Sci. 601, 924 (2007) | Si(775)-Au stoichiometry, robust (775)-Au facet | Intro | matches | none | medium |
| [28] Crain et al., PRB 69, 125401 (2004) | Structural model, double chains | Sec. III.A | matches | none | medium |
| [43], [48] Aulbach 2013; Krawiec 2010 | Si(553)-Au structure | Sec. III.A, III.B | matches | none | medium |
| [44], [45] Crain 2006; Mamiyev 2019 | Method for correlation lengths | Sec. III.A | matches | none | medium |
| [40], [41] Nagao & Hasegawa 2000; Nagao 2008 | EELS-LEED instrument and resolution | Methods | matches (see note on [40]) | none | medium |
| [53] Moudgil et al., JPCM 22, 135003 (2010) | Expected quasi-1D dispersion | Sec. III.C | matches | none | medium |
| [50]–[52] Mamiyev 2024; Liu 2008; Politano 2015 | Comparison: 2D sheet plasmon widths | Sec. III.C | matches | none | medium |
| [55] Mamiyev PhD thesis (2020) | Si(553) HCW HWHM comparison data | Fig. 5b, S3 | not checked | n/a | medium |
| [37], [38], [39] Henzler 1982; Claus 1992; Sauerbrey 1959 | Instruments, QMB | Methods | matches | none | low |

Background, low priority, record matches unless noted: [1] not checked, [2], [3], [4], [8]–[12], [13] (diacritic only), [14]–[19], [20] not checked, [21], [22], [24]–[26], [29], [31] (year 2019 in record vs 2018 cited), [32] not checked, [33]–[36], [49].

### Incomplete or placeholder citations

- None of the "[ref]" type. Inconsistency: "see also Fig. S1 [46]" is used for the Si(553) surplus tolerance, but Fig. S1 shows only Si(775).

### Relevant work not cited

- Crain, Altmann, Bromberger, Himpsel, "Fermi surfaces of surface states on Si(111)–Ag, Au", PRB 66, 205302 (2002) (arXiv cond-mat/0205005) [C-003]: ARPES shows electron pockets at the Fermi level for Si(111)α-√3×√3-Au. A reader would expect it to be discussed where the paper concludes the √3×√3-Au (111) facets are insulating.
- Horn-von Hoegen, Z. Kristallogr. 214, 591 (1999) [C-012]: standard reference for determining facet orientation from the energy dependence of SPA-LEED profiles.
