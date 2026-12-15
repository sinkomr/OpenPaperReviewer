# Phase 1: Checklist and reference triage

Date: 2026-12-15. Run in a single agent (no sub-agent tool available).

## Part A: Checklist

Sources: the seven core cards (`references/checklists/core/*.md`); no technique cards installed (ablation). No user concerns (standard review).

Techniques used in the paper, all without a card: arc and RF levitation melting with annealing; SEM (backscattered) with grain statistics (in Ref. [16]); SQUID dc magnetometry M(T) ZFC/FC and M(H) loops; ac susceptibility χ′, χ″(T); four-probe ac resistance R(T, H, θ); I–V curves with a voltage criterion for Ic; Hall-sensor field calibration; closed-form BCS/GL/London estimates; Maxwell effective-medium resistivity; Rosenblatt effective-medium model of Ic(H) in 3D random Josephson arrays; flux-quantum period analysis.

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | All figures; Ic(H) |
| P-2 | Is the analysis described well enough to repeat (or code available)? | C-AVAILABILITY 2 | Eqs 3, 13–14, 45–56; Ic extraction |
| P-3 | Does each reported quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Hc1, Hc2, Hc1J, Hc2J, Tc, TcJ, ΔH, Jc, ξ, λ, κ |
| P-4 | Are uncertainties propagated into derived quantities (ξ, λ, κ, EJ, ⟨a⟩, ⟨d⟩)? | C-UNCERTAINTY 2 | Eqs 6–18, 31–37, 57–62 |
| P-5 | Is each instrument's calibration described (field, temperature, moment)? | C-UNCERTAINTY 3 | Hall calibration; MPMS/PPMS fields; thermometry |
| P-6 | Is there a control comparison where the claimed effect should be absent? | C-CONTROLS 1 | Josephson/oscillation claims (e.g. pure Nb, pure Cu, non-percolating or annealed-to-coalescence samples) |
| P-7 | Were steps taken against expectation bias (analysis fixed in advance, blinding)? | C-CONTROLS 2 | Fit and period extraction; choice of TcJ points |
| P-8 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | TcJ origin; Ic oscillations; isotropy |
| P-9 | Is each processing step described (background, demagnetization, normalization, fitting)? | C-PROCESSING 1 | M(H), χac, Ic(H) normalization and fit |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Ic(H) from I–V |
| P-11 | Do features survive reasonable changes in processing (criterion, exponent, fit range)? | C-PROCESSING 3 | 10⁻⁷ V criterion; exponent 1/2 → 2 |
| P-12 | Is the evidence for any tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Novelty of oscillations |
| P-13 | Does more than one independent method support each headline claim? | C-EVIDENCE 2 | Double transition; JJ coupling; oscillations |
| P-14 | Does each conclusion in abstract/conclusion trace to a result, no more strongly stated? | C-EVIDENCE 3 | Abstract, Sec IV, V |
| P-15 | Does any value lie beyond established limits or far from accepted values without comment? | C-EVIDENCE 4 | ρ ≈ 10⁻²⁴ Ω cm; Hc2 15 kOe vs Nb; κ vs Nb; ΔTc |
| P-16 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | Grain size; annealing time; Tc; Hc1J/Hc2J; Ic(0) |
| P-17 | Can derived numbers be recomputed from the given inputs? | C-CONSISTENCY 2 | Eqs 5, 8–10, 13–14, 17–18, 20, 26, 32–37, 59–62; Table 1 densities |
| P-18 | Do figures show what the text says, with readable axes, units and labels? | C-CONSISTENCY 3 | Figs 1–18; missing Ic(H) figure |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs 9/12/13; Fig 18 left and right |
| P-20 | Is the number of independent samples stated for each result, with the unit named? | C-STATISTICS 1 | One sample per technique |
| P-21 | Are conclusions based on effect sizes with uncertainties, not thresholds? | C-STATISTICS 2 | "Excellent agreement" of fit |
| P-22 | Are data-selection and analysis choices disclosed (which curves shown, which fields)? | C-STATISTICS 3 | "More than 50 samples", two shown |
| P-23 | Is the scatter consistent with the measurement noise; are calculated curves marked? | C-STATISTICS 4 | Ic(H) oscillations of small amplitude; fitted lines |

Dropped card items: none; C-STATISTICS 2 (significance thresholds) applies only in the weak sense of "agreement" claims and is kept as P-21.

### Ad hoc items (techniques with no card that matter to the headline)

| Item | Question | Benchmark source | Where it applies |
|---|---|---|---|
| P-24 (ad hoc) | For Ic(H) in a random 3D Josephson array, is Ic measured over a field range covering the central peak and tail, and compared quantitatively with the model (parameters stated, not tuned)? | Raboutou, Peyral, Rosenblatt, AIP Conf. Proc. 58, 272 (1980) [C-003] | Sec III, Eqs 45–56 |
| P-25 (ad hoc) | For a two-step M(T) transition attributed to Josephson coupling, are both transition lines tracked with field and is the lower line's field dependence compared with a Josephson-coupling theory? | Wen et al., PRL 82, 410 (1999) [C-007]; de Lima et al., EPL 51, 174 (2000) [C-008] | Figs 1–8 |
| P-26 (ad hoc) | In Cu–Nb alloys, is a percolating continuous-Nb network distinguished from Josephson/proximity coupling between isolated grains (e.g. concentration dependence across the percolation threshold)? | Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) [C-006] | TcJ interpretation, x-dependence |
| P-27 (ad hoc) | Are susceptibility- and resistance-derived phase boundaries compared on the same sample? | Itzler et al., PRB 49, 6815 (1994) [C-014] | Figs 3–8 vs 14–15 |
| P-28 (ad hoc) | Are the Nb parameters (Tc, Hc2, ξ, λ, κ) compared with values for pure Nb from a stated source? | Prozorov, Zarea, Sauls, arXiv:2207.11829 [C-013] | Eqs 6–18, ΔTc |

All five benchmark sources were opened in this run (abstract or full text) and go to Phase 7.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run once on the 35 references and sub-references for which a DOI or arXiv id could be found (identifiers found by Crossref bibliographic query where the paper gives none). Result: 34 matches, 1 mismatch (Ref. [23d], where the Crossref record misspells the first author "Feyral" for Peyral and has the title "Article"; the reference as cited is correct). No correction or retraction notice was found on any record (OpenAlex `is_retracted` false for those queried).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] de Almeida, Aguiar, Passos, "Cocoon Effect…", J. Electr. Electron. Eng. 3(2) (2024) | Sole source of microstructure data, SEM images, grain statistics, sample photos | Sec II.I (×8), Sec II.II | mismatch: cited DOI "10.33140/JEEE." is incomplete; found as SSRN preprint doi:10.2139/ssrn.4797006 and arXiv:2309.06385 with the same title and authors | none found | high |
| [23] Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980), with (a)–(f) | Theoretical basis of the Ic(H) model (Eqs 38–46), pseudo-phase, λc | Intro, Sec III (×5), Sec V | matches (doi:10.1063/1.32127, "Phase ordering and structural disorder in bulk granular superconductors"); (a)–(c), (e), (f) match; (e) pages are 272–277, not 273; (d) see above | none found | high |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) | Cited for solubility of Nb in Cu; its own result (percolating Nb chains) bears on TcJ interpretation | Sec II.I, II.II | matches (title as cited "of" for "in") | none found | high (alternative to headline H4) |
| [34] Wen et al., PRL 82, 410 (1999) | Support for two-step transition from Josephson coupling in HTSC; also cited for exponential critical-state model | Sec II.II, Sec III | matches | none found | medium |
| [35] de Lima et al., EPL 51, 174 (2000) | Support for two-step transition from Josephson coupling | Sec II.II | matches | none found | medium |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | Cited for layered-perovskite intrinsic granularity and as the source of all sample photos and SEM images ("Shown in Ref. [18]", ×7) | Intro, Sec II.I | matches as a record; content (direct-carbon fuel-cell anode) unrelated to the uses | none found | high (sole cited source for the images) |
| [36] Deutscher and de Gennes, in Parks (ed.), Superconductivity (1969) | Source of vF, "two peaks – two drops", ρ ≈ 10⁻²⁴ Ω cm, proximity effects, λ/ξ of Nb | Sec II.II, II.III, III | not checked (book chapter, no identifier) | – | medium (book; not reachable) |
| [38] Lynton, Superconductivity (1969) | Table 2, Nb values | Sec II.II | not checked (book) | – | medium |
| [40] Schmidt, The Physics of Superconductors (1997) | ρ ≈ 10⁻²⁴ Ω cm | Sec II.III | not checked (book) | – | low |
| [41] Maxwell, Treatise (1873) | Maxwell resistivity formula | Sec II.III | not checked (book) | – | low |
| [42] Larrimore, "Low Temperature Resistivity", web page | ρCu value | Sec II.III | not checked (bare website, no page or date) | – | low |
| [43] Kittel (1996) | "cubic" T-dependence of resistivity | Sec II.III | not checked (book) | – | low |
| [46] Araujo-Moreira, Ortiz, de Lima, JAP 80, 3390 (1996) | Critical-state/susceptibility models | Sec III | matches ("Exponential critical state model applied to ac susceptibility data for … YBa2Cu3O7−δ") | none found | low |
| [47] Bean and Livingston, PRL 12, 14 (1964) | Cited as "The Bean Model" | Sec III | matches as a record ("Surface Barrier in Type-II Superconductors"); content differs from use | none found | medium |
| [1] Kamerlingh Onnes, Leiden Commun. 120b, 124c (1911); 159 (1922) | Source of "Tc(Nb-bulk) = (9.25 ± 2.02) K" | Sec II.I, III | not checked (no identifier) | – | medium |
| [32] BCS, Phys. Rev. 108, 1175 (1957) | Coherence length formula | Sec II.II | matches | none found | low |
| [37] Abrikosov, Zh. Eksp. Teor. Fiz. 32, 1442 (1957) | Hc2/ξ relation, vortex lattice | Sec II.II | not checked (no identifier found for the JETP original) | – | low |
| [44] Lawrence and Doniach (1971) | Cited for the granular XY Hamiltonian (Eq 27) | Sec III | not checked (conference proceedings); note: LD is the layered-superconductor model | – | low |

Background, low priority (record checked where an identifier exists; all match unless named): [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13], [14], [15], [17], [19], [20], [21], [22], [25], [26], [27], [28], [29], [30], [31], [33], [39], [45]. Not checkable (no identifier or not indexed): [2], [9], [10], [12], [13], [15], [22], [29], [33]. Note: [7] (cobalt-oxide magnetic excitations) and [11] (FeSe films) are background on nanoscale/HTSC systems unrelated to granular Nb. [22] (Cardoso PhD thesis) is in the list but never cited in the text.

### Incomplete or placeholder citations

- "Ref. [XX]" six times (Sec II.II p.13; Sec III pp.28–32), standing for the Cu20 H–T diagram and the Ic(H) diagram.
- "Shown in Ref. [18]" seven times as the caption of images that are not in the paper (sample photos, SEM images); the matching images are in Ref. [16].
- Figures cited that do not exist: "figure 19", "figure 26", "graph 25", "graph 15"; "curves 7, 8, 9, 10, 11 and 12" and "graphs 9,10,11 and 12" for what are Figs 3–6.
- Ref. [16] DOI incomplete ("10.33140/JEEE.").
- Ref. [42] is a bare website.
- Ref. [22] has no citation in the text.

### Relevant work not cited

- Raboutou, Rosenblatt and Peyral, "Coherence and Disorder in Arrays of Point Contacts", Phys. Rev. Lett. 45, 1035 (1980), doi:10.1103/PhysRevLett.45.1035 (abstract opened): the same group's measurements of penetration depth and critical current of 3D assemblies of weakly coupled grains; a reader would expect it next to Ref. [23] when the paper claims its Ic(H) result is unprecedented. Recorded as C-015.

## Reading list carried to Phase 2

High priority: [16], [23] (with [23c], [23d], [23e]), [24], [18]. Medium: [34]/[35], [47].
