# Phase 1: Checklist and reference triage

Run in a single agent (this tool offered no sub-agents). Date: 2026-12-15.

## Part A: Checklist

### Cards selected

- Core cards (all seven): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.
- Technique and claim cards: no technique cards installed (ablation).
- Techniques used in the paper, none of which has a card: resonant X-ray diffraction (RXD) at the Ir L3 edge with rocking-curve analysis; critical-exponent (power-law) analysis of order parameters; high-energy X-ray powder diffraction with Rietveld refinement; "total scattering" (stated, no real-space analysis shown); resonant X-ray photon correlation spectroscopy (XPCS); Landau and linear-response theory.
- User concerns: none (standard review).
- Card items dropped as not applicable: none. C-CONTROLS item 2 (blinding) and C-STATISTICS item 2 (thresholds) are kept but carry little weight: the paper uses no significance tests, and blinding is uncommon in this field.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | All figures; no statement in the paper |
| P-2 | Is the analysis code available, or described well enough to rewrite? | C-AVAILABILITY 2 | Eq. (3) fits, Rietveld, XPCS (SM Sec. I) |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Tables I–II; Figs. 2, 3 (no data error bars), 4(i, j) |
| P-4 | Are uncertainties propagated into derived quantities (exponents, ν, ξ, α)? | C-UNCERTAINTY 2 | β, ν, ξ = 2π/FWHM, α(Ir–O1), Δc |
| P-5 | Is calibration described (energy, temperature, Q scale, instrument resolution)? | C-UNCERTAINTY 3 | SM Figs. 2–3 energy offset; temperature sensor; Q scale bar in Fig. 4(d) |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | XPCS (static reference), magnetostructural anomaly (non-magnetic baseline) |
| P-7 | Were steps taken against expectation bias (fit ranges and models fixed in advance)? | C-CONTROLS 2 | Choice of composite model and fit ranges |
| P-8 | For each headline interpretation, are ordinary alternatives tested by measurement? | C-CONTROLS 3 | 2D/3D decomposition; dynamics assignment; mechanism |
| P-9 | Is the evidence for tier-3 claims stronger than for routine ones? | C-EVIDENCE 1 | Title's causal "Driving" claim; two-stage ordering |
| P-10 | Does more than one independent method support each headline claim? | C-EVIDENCE 2 | 2D XY character (RXD only); lattice coupling (XPD only) |
| P-11 | Does each conclusion in the abstract and conclusions match a body result in strength? | C-EVIDENCE 3 | Abstract; Sec. VI |
| P-12 | Does any value lie beyond established limits or far from accepted values without comment? | C-EVIDENCE 4 | Rotation 8.3–9.2° vs accepted about 11.8°; T3D uncertainty ±0.03 K |
| P-13 | Does each quantity have one value across text, tables, figures and SM? | C-CONSISTENCY 1 | TN 240/243/244 K; T3D 225/226/227/210 K; rotation and bond length Fig. 3 vs SM Table I |
| P-14 | Can derived numbers be recomputed from the reported inputs? | C-CONSISTENCY 2 | ⟨γ⟩ ≈ 1.8; rotation from O1 x; sigma distances to universality classes |
| P-15 | Does each figure show what the text says, with usable axes and units? | C-CONSISTENCY 3 | Fig. 3(c) axis; Fig. 2(b) Pk2 above 225 K; Fig. 4(h) "complete decorrelation" |
| P-16 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | SM Figs. 7–9 g2 panels; Fig. 4(e–g) |
| P-17 | Is every processing step described well enough to repeat? | C-PROCESSING 1 | Background subtraction of intensities (p. 4); XPCS background filter and offset (SM Sec. I); baseline for Δc |
| P-18 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | SM Fig. 4 rocking curves; SM Figs. 7–9 raw g2 |
| P-19 | Do the features survive reasonable changes of processing choices (fit range, baseline, g∞, ROI)? | C-PROCESSING 3 | Eq. (3) range 100–250 K; g∞ = 1; linear baseline T > 340 K |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | One crystal, one powder; one XPCS temperature for (1 2 0) |
| P-21 | Are conclusions based on effect sizes with uncertainties rather than thresholds? | C-STATISTICS 2 | Assignment of exponents to universality classes |
| P-22 | Are analysis choices (exclusions, representative examples, ROIs) disclosed? | C-STATISTICS 3 | Percentile ROIs; which temperatures shown |
| P-23 | Does the scatter fit the measurement noise? | C-STATISTICS 4 | Fig. 3(a–c) scatter vs fitted curves; α(Ir–O1) dips |
| P-24 | Are critical exponents fitted in the asymptotic critical region (reduced temperature of order 10⁻³–10⁻¹), with TN determined jointly and χ² vs TN examined? | ad hoc; benchmark Vale et al. 2015 [C-002] | Eq. (3), Fig. 2(a), Fig. 3(a, c) |
| P-25 | Is the assignment to a universality class made against the accepted exponent values, allowing for the quoted uncertainty and the alternatives (3D XY 0.3485, Ising 0.3265, Heisenberg 0.3689; 2D XY 0.23; XYh4 window 0.125–0.23)? | ad hoc; benchmarks Pelissetto & Vicari 2002 [C-004], Taroni et al. 2008 [C-003] | Tables I–II |
| P-26 | Is 2D character of magnetic correlations shown directly by out-of-plane (L) scans distinguishing rods from 3D Bragg peaks? | ad hoc; benchmark Fujiyama et al. 2012 [C-001] | (1 2 0) two-component analysis |
| P-27 | XPCS: is the speckle resolved (speckle size compared with pixel size) and is the contrast reported? | ad hoc; benchmark geometry of Shpyrko et al. 2007 [C-005] | Methods; Fig. 4; SM Figs. 7–9 |
| P-28 | XPCS: are baseline (g∞) and contrast treated consistently, and are partial decorrelation and static fractions reported rather than normalized away? | ad hoc; benchmark Shpyrko et al. 2007 [C-005] (fits |F| with amplitudes) | Fig. 4(e–h), SM Fig. 9 |
| P-29 | XPCS: is there a stability control (static reference speckle, drift, beam effects) at each temperature? | ad hoc; benchmark Shpyrko et al. 2007 [C-005]; unverified judgement for the specific practice | (3 2 4̄) 170–190 K data as partial control |
| P-30 | Rietveld: are esd's of refined O positions given, are displacement parameters physical, and do the derived rotation angles agree with accepted values? | ad hoc; benchmark Boseggia et al. 2013 [C-007] (rotation 11.8(1)°); ADP physicality is unverified judgement | Fig. 3, SM Table I |
| P-31 | Are local-structure claims supported by a local probe (PDF analysis) rather than average-structure Rietveld? | ad hoc; benchmark Zafar et al. 2026 [C-011] (total scattering with structural modelling of Sr2IrO4) | Abstract; conclusions |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 59 references that have a DOI (identifiers looked up through Crossref where the paper gave none). Result: 57 matches, 2 mismatches. Books [28], [30], [57] were not checked (no identifier).

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Fujiyama et al., PRL 108, 247212 (2012) | One of several supports for 2D correlations above TN, for "XY anisotropy", for the 2D XY exponent, for the (1 2 0) persisting to 240 K | pp. 1, 3, 4 | matches | none found | high |
| [25] Vale et al., PRB 92, 020406(R) (2015) | Support for decomposing 2D/3D correlations, for the narrow defect component, for quadratic coupling and the XYh4 model | pp. 1, 4, 5, 6 | matches | none found | high |
| [33] Kosterlitz, J. Phys. C 7, 1046 (1974) | Source of the 2D XY exponent "β ≈ 0.26" and of XYh4 relevance | pp. 4, 6 | matches | none found | high |
| [30] Goldenfeld, book (2018) | Source of exponent values and magnetostriction | pp. 3, 4 | not checked (book) | not checked | medium |
| [32] Vale et al., JPCM 31, 185803 (2019) | Source for 3D XY/Heisenberg limits | p. 4 | matches (the record is on Sr3Ir2O7, not Sr2IrO4) | none found | medium |
| [38] Zafar et al., PRR 8, L032024 (2026) | Support for the c-axis anomaly at TN and for the conclusion of a collective coupled response | pp. 5, 9 | matches | none found | high |
| [39] Crawford et al., PRB 49, 9198 (1994) | Support for the c-axis anomaly at TN | p. 5 | matches | none found | high |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | Basis of the high-T baseline method for Δc_mag | p. 6 | matches | none found | medium |
| [14] Jackeli & Khaliullin, PRL 102, 017205 (2009); [20] Porras et al., PRB 99, 085125 (2019); [40] Liu et al. | Basis of the canting–rotation locking | p. 6 | match | none found | medium |
| [13] = [40] Liu et al., PRB 92, 054428 (2015) | Phase diagram of Fig. 1(e) | pp. 2, 6 | matches; listed twice | none found | medium |
| [41], [42] Wilson 2009; Sharma 2022 | Quadratic coupling from Ginzburg–Landau minimization | p. 6 | match | none found | low |
| [46] Fluerasu et al., PRE 76, 010401 (2007) | g2 definition | p. 6 | matches | none found | low |
| [48] Shpyrko et al., Nature 447, 68 (2007) | Basis of the double stretched-exponential model and of the jamming interpretation | pp. 7, 8 | matches | none found | high |
| [49] Kukreja et al., PRL 121, 177601 (2018) | Interpretation of γ < 1, γ > 1 | pp. 7, 8 | matches | none found | medium |
| [47] Chen et al., PRL 110, 217201 (2013) | Interpretation of compressed exponents in AFM domains | pp. 8 | matches | none found | medium |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | Sole outside support for "faster recovery" of 2D correlations, used to back the channel assignment | p. 8, p. 9 | matches | none found | high |
| [56] Kubo (1966); [57] Coleman (book) | Theoretical basis of Eq. (4) | p. 9 | [56] matches; [57] not checked | none found | medium |
| [58] Palmer et al., PRL 53, 958 (1984) | Stretched exponent from parallel pathways | p. 9 | matches | none found | low |
| [59] Cipelletti et al., PRL 84, 2275 (2000); [60]–[62] | γ ≈ 1.5 benchmark for cooperative dynamics | p. 9 | [59]–[61] match; [62] mismatch | none found | high ([59]) |

### Background references

Background, low priority, record checked: [1]–[12], [15]–[19], [21]–[23], [26], [27], [29], [31], [34]–[36], [43]–[45], [51]–[55], [64]. Exceptions:
- [43] Pärschke et al., npj Quantum Mater. 7, 90 (2022): carries a publisher correction (doi:10.1038/s41535-022-00510-1).
- [36] Singh et al., Nat. Commun. 10, 1988 (2019): a publisher correction exists (doi:10.1038/s41467-019-10314-w).
- [62] "A. N. Falcão, F. Biscarini, V. Degiorgio, R. Piazza, Physical Review E 66, 011405 (2002)": mismatch; the volume and article number resolve to a different paper (Götze and one co-author, "Logarithmic relaxation in glass-forming systems", per the Crossref record). No record with these authors was found: not found as cited.
- [63] "S. El Shawish et al., Physical Review Letters 121, 177601 (2018)": mismatch; PRL 121, 177601 is Kukreja et al., which is reference [49]. No record with these authors was found: not found as cited.
- [28], [30], [57] are books and were not checked.

### Incomplete or placeholder citations

- [13] and [40] are the same paper listed twice.
- SM Fig. 9 caption: "as in Fig. ??" (unresolved cross-reference).
- The main text refers to "SM Fig. S6" and "Supplementary Fig. 6" for the same figure.
- "See Sec.II in Supplementary Materials" and "Sec. III" are present in the SM.

### Relevant work not cited

- Boseggia et al., J. Phys.: Condens. Matter 25, 422202 (2013) [C-007]: measures the octahedral rotation in Sr2IrO4 as 11.8(1)° and shows the canting locked to it. A reader would expect it beside the paper's own rotation values (8.3–9.2°) and its locking claim.
- Taroni, Bramwell and Holdsworth, J. Phys.: Condens. Matter 20, 275233 (2008) [C-003]: the source of the 2D XY effective exponent 0.23 and the XYh4 window, which the paper's exponent assignments rely on.
- Pelissetto and Vicari, Phys. Rep. 368, 549 (2002) [C-004]: standard values of the 3D exponents the paper compares with.

### Reading list for Phase 4 (fixed at the end of Phase 2)

[24], [25], [33], [38], [39], [48], [50], [59]; added from Phase 2 as main outside support of headline or tier-3 claims: [37] (baseline for the c-strain), [47] (compressed exponents in an AFM).
