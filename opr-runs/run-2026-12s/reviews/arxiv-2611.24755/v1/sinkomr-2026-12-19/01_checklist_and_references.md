# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) reversible-jump MCMC / hierarchical Bayesian multi-emitter inference on Poisson count data; (2) forward simulation of 2D transmission x-ray diffraction from polycrystals (kinematic, partiality model of [27]); (3) conversion of diffraction-spot integrated intensity to grain volume; (4) EBSD grain-size determination; (5) stereological conversion of a 3D volume-weighted GSD to a 2D area-weighted section GSD; (6) laboratory In Kα transmission XRD of sputtered Cu-Ti foils. Ad hoc items were written for 1, 3, 4 and 5 (the techniques that carry the headline). Technique 2 is covered by P-15 and 6 by the core items.

Core-card items that plainly do not apply: C-CONTROLS 2 (randomization/blinding: the work is a method demonstration on simulated data and metal foils, where allocation and ordering do not arise; the paper states neither). Its analysis-choice side is covered by P-22. No other core item was dropped.

### From the core cards

- **P-1** (C-AVAILABILITY 1) Are the data (simulated patterns, experimental XRD patterns, EBSD maps) available, and is the location stated? *Applies:* whole paper; no availability statement.
- **P-2** (C-AVAILABILITY 2) Is the analysis code available, or described well enough to rewrite? *Applies:* Sec. 4.2, 6.3, 6.4 (software "grainsize-xrd 0.2.0", no location); simulator [26].
- **P-3** (C-UNCERTAINTY 1) Does each reported quantity (RMSE values, recovered GSDs, EBSD GSDs) carry an uncertainty, and how was it obtained? *Applies:* Figs. 2-6.
- **P-4** (C-UNCERTAINTY 2) Are uncertainties of calibration (flux, structure factor, partiality coefficient C_h) carried into the recovered diameters? *Applies:* Sec. 4.3, 6.6.
- **P-5** (C-UNCERTAINTY 3) Is the calibration of the XRD instrument and the EBSD described (flux, detector distance, response widths, step size/indexing)? *Applies:* Sec. 4.4, 6.2.
- **P-6** (C-CONTROLS 1) Is there a case where the effect should be absent, or a benchmark with known answer, for the real-data analysis (e.g. a sample of known grain size, a deliberately mismatched model)? *Applies:* Sec. 2.2.
- **P-7** (C-CONTROLS 3) For the interpretation of the XRD/EBSD discrepancy (overlap/texture), is the ordinary alternative (sampling, phase, definition mismatch, depth-dependence) tested by a measurement? *Applies:* Sec. 2.2, p. 5.
- **P-8** (C-PROCESSING 1) Is every step between raw counts and the plotted GSD described (ring selection, gap masking, background, response widths, bounds, bins, posterior averaging)? *Applies:* Sec. 4.2-4.3, 6.3-6.6.
- **P-9** (C-PROCESSING 2) Are unprocessed data (the pattern region fitted, per-fit diagnostics) shown for the headline experimental results? *Applies:* Fig. 5.
- **P-10** (C-PROCESSING 3) Do the results survive reasonable changes to processing choices (priors ρ, α_c, population bounds, bin width, azimuthal range)? *Applies:* all figures.
- **P-11** (C-EVIDENCE 1) Is the evidence for the tier-3 claims (H2, H10) strong enough to exclude ordinary explanations? *Applies:* Abstract, Sec. 2.2, 4.3.
- **P-12** (C-EVIDENCE 2) Does more than one independent kind of measurement support each headline claim? *Applies:* Sec. 2.2 (XRD vs EBSD only; EBSD is the only independent check).
- **P-13** (C-EVIDENCE 3) Does each conclusion in the abstract and Discussion correspond to a specific result, with the same scope? *Applies:* Abstract; Sec. 3.
- **P-14** (C-EVIDENCE 4) Does any value lie beyond an established limit (spot size vs resolution, recovered diameters above the physical range)? *Applies:* Figs. 3, 5.
- **P-16** (C-CONSISTENCY 1) Are the same samples, compositions, spot sizes, exposures and numbers given consistently across the paper? *Applies:* Abstract, Sec. 2.2, 3, 4.4, 6.2 (e.g. 370 µm, 250 µm, 510 µm; "1 s to 10 s" vs 150 s; 200 µm).
- **P-17** (C-CONSISTENCY 2) Can quoted numbers be recomputed (nearest-neighbour ratio, spot counts scaling with beam area, 22 % intensity difference, bin counts)? *Applies:* Sec. 2.1, 2.2.
- **P-18** (C-CONSISTENCY 3) Does each figure show what the text says (RMSE statements, "monotonically", "smooth recovery", "agreement")? *Applies:* Figs. 2-6.
- **P-19** (C-CONSISTENCY 4) Where panels are presented as separate measurements, do they show different data? *Applies:* Fig. 2k vs Fig. 4e; Fig. 3 single vs aggregate.
- **P-20** (C-STATISTICS 1) How many independent realizations/samples/positions stand behind each result? *Applies:* Figs. 2, 4, 6 (one pattern each), Fig. 3 (five), Fig. 5 (one pattern and one EBSD map per composition).
- **P-21** (C-STATISTICS 2) Are conclusions based on effect sizes with uncertainties? *Applies:* "good agreement", "monotonic" statements.
- **P-22** (C-STATISTICS 3) Are analysis choices fixed in advance or disclosed (which samples and patterns shown; which ring)? *Applies:* Sec. 2.2.
- **P-23** (C-STATISTICS 4) Is the scatter in the data what the measurement should give; are results from single realizations robust? *Applies:* Figs. 3, 4.

(P-15 is in the ad hoc list below; the numbers P-15 and P-24 to P-28 are the ad hoc items.)

### Ad hoc (technique-specific)

Benchmarks are listed with their identifiers; each is verified or marked unverified in Phase 7.

- **P-15** (ad hoc, technique 2/3: intensity-to-volume mapping) Is the intensity-to-volume relation (kinematic intensity ∝ V |F|² × partiality) tested on data that did not come from the same model that generated the synthetic patterns, and are partiality, absorption and extinction effects bounded for real grains? Benchmark: Kroon-Batenburg et al., Acta Cryst. D 71, 1799 (2015), doi:10.1107/s1399004715011803 (the paper's [27]). *Applies:* Sec. 4.1, 4.3, 6.6; Fig. 5.
- **P-24** (ad hoc, technique 1: RJMCMC convergence) Is convergence assessed with multiple chains and between-chain diagnostics (potential scale reduction), not only within-chain Monte Carlo standard error? Benchmarks: Gelman & Rubin, Statistical Science 7, 457 (1992), doi:10.1214/ss/1177011136; Vehtari et al., Bayesian Analysis 16, 667 (2021), doi:10.1214/20-BA1221. *Applies:* Sec. 4.2, 6.4. (The paper uses Monte Carlo standard error following Jones et al. [28] and two chains.)
- **P-25** (ad hoc, technique 1) Is the model's ability to recover the truth checked under model misspecification (spot profile, background, intensity-law mismatch), and with replicate realizations? Benchmark: Fazel et al., Sci. Rep. 9, 13791 (2019), doi:10.1038/s41598-019-50232-x (the paper's [18], which validated RJMCMC on simulated and experimental data); no further benchmark. *Applies:* Sec. 2.1; Figs. 2-6.
- **P-26** (ad hoc, technique 4: EBSD grain size) Are EBSD grain-size results reported with the grain definition (misorientation threshold, treatment of Σ3 twins), the minimum pixels per grain, the mapped area and number of grains, and are results taken from a representative area? Benchmark: Humphreys, J. Mater. Sci. 36, 3833 (2001), doi:10.1023/A:1017973432592. (ASTM E2627, the standard practice for EBSD grain size, would also apply; no DOI, left as unverified judgement.) *Applies:* Sec. 4.4; Fig. 5e-h.
- **P-27** (ad hoc, technique 5: stereological conversion) Is the 3D → 2D (or 2D → 3D) conversion tested against grain shapes other than spheres, and does the paper state the uncertainty it adds? Benchmark: van der Jagt et al., Comput. Mater. Sci. 256, 113949 (2025), doi:10.1016/j.commatsci.2025.113949 (the paper's [24]). *Applies:* Sec. 2.2; Eq. 9.
- **P-28** (ad hoc, technique 6: transmission XRD, sampling) Do the XRD gauge volume and the EBSD area sample the same material (same position on a compositional gradient; through-thickness vs surface), and are phases other than the analysed one excluded from the ring? Benchmark: none beyond [23]; judged from standard practice (unverified judgement). *Applies:* Sec. 2.2, 4.4.

No user concerns were supplied (standard review, automated run).

## Part B: Reference triage

Record checks were done with `verify_citations.py` on the 15 references that carry a DOI or arXiv identifier (identifiers for [3], [6], [18], [19], [21], [24] derived from the DOI-bearing URLs or article numbers in the reference list; the record matched in each case). Results: all 15 records `matches`. For [2] and [20] the first author and year agree but the chapter titles in the records ("EBSD of Ceramic Materials"; "Mapping and Assessing Plastic Deformation Using EBSD") are not in the paper's reference text (which gives only the book title); this is a form issue, and the content use of [20] is flagged in Part C. No correction, concern or retraction notice was reported for any record checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Park et al., arXiv:2511.14905 | Source of instrument parameters and the source of the experimental XRD data for Fig. 5; also the sample production and exposure/flux numbers | pp. 3, 5, 6, 7, 9 | matches | none | **high** |
| [27] Kroon-Batenburg et al., Acta Cryst. D 71, 1799 | Basis of the intensity-to-volume conversion (Eq. 8) and the simulator intensity model | pp. 9, 12, 13 | matches (doi:10.1107/s1399004715011803, found via Crossref; the paper gives only a journals.iucr.org URL) | none found | **high** (theoretical basis of the key conversion) |
| [24] Van der Jagt et al. | Basis of the 3D→2D spherical-section comparison with EBSD | pp. 5, 13 | matches | none | **high** (the EBSD comparison depends on it) |
| [18] Fazel et al. | Basis of the RJMCMC multi-emitter method adapted here | pp. 2, 7, 10 | matches | none | medium |
| [22] Miller & Harrison | Mixture of finite mixtures prior | pp. 2, 7 | matches | none | medium |
| [8] Hufnagel et al. arXiv:2603.06835 | Context (AIMD-L) and "baseline simulations use parameters matching ... [8, 23]" | pp. 1, 7, 9 | matches | none | medium |
| [11] He, US7885383B1 | One of three prior approaches "extended" by this work | pp. 2, 6 | not checked (patent, no DOI) | none known | medium |
| [13] Yager & Majewski | One of three prior approaches "extended" | pp. 2, 6 | not checked (URL only, J. Appl. Cryst. 47, 1855) | none known | medium |
| [25] Ingham | One of three prior approaches "extended" | p. 6 | not checked (URL only) | none known | medium |
| [20] Brewer et al. (EBSD chapter) | Cited with [21] for sharing intensity information across a ring | p. 2 | matches (record) | none | medium (support looks mismatched to the statement) |
| [21] Feder et al. | Joint fitting in astronomy; supports shared-intensity inference | p. 2 | matches | none | medium |
| [3] Holzwarth & Gibson | Scherrer equation limited to "< 200 nm" | p. 1 | matches | none | low (background) |
| [28] Jones et al. | MCSE-based stopping rule | p. 11 | matches | none | medium |
| [17] Green 1995 | RJMCMC | pp. 2, 7, 11 | not checked (JSTOR URL only) | none known | low |
| [26] 2D_xray_generator GitHub | Simulator | pp. 7, 9 | not checked (software repository) | n/a | low (not opened: repository access is outside the permitted scope of this run's network settings) |

Background, low priority, record matches or not checked: [1], [2], [4], [5], [6], [7], [9], [10], [12], [14], [15], [16], [19]. Records of [1], [2], [3], [6], [9], [10], [19] match; [4], [5], [7], [12], [14], [15], [16] have no DOI/arXiv identifier in the list (or one not derivable) and are marked not checked. None carries a notice, none mismatches.

**Incomplete or placeholder citations:** none found. Software and database references carry URLs; [26] has no version or release tag; the analysis code "grainsize-xrd 0.2.0" has no reference entry at all.

**Relevant work not cited (named, with why a reader would expect it):**
- Gelman & Rubin (1992) / Vehtari et al. (2021), doi:10.1214/ss/1177011136 and doi:10.1214/20-BA1221: standard multi-chain convergence diagnostics for an MCMC sampler that runs two chains; the paper uses MCSE only.
- Humphreys (2001), doi:10.1023/A:1017973432592: EBSD grain-size definition and its sensitivity to misorientation threshold and step size, relevant to the 15° HAGB definition used as ground truth.
These are used as benchmarks for P-24 and P-26, not as claims against the paper.

## Part C: Reading list (set in Phase 2 below)

High-priority: [23], [27], [24]. Added from the registry: [18] (basis of the method, medium), [20] (stated support looks mismatched), [28] (stopping rule). [27] could not be opened (journals.iucr.org is not reachable from this run's network allow-list); it was recorded at access level `metadata` in Phase 1 (in Phase 7 the publisher abstract was read through the Crossref record, so C-002 is recorded at access `abstract`; the equations were still not read), and nothing in the review rests on its content as a basis for a negative verdict.
