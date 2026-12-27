# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, intake not asked: automated run).

Techniques used by the paper: PLD growth; lab XRD θ–2θ and pole figures (phase identification); AFM topography during biased c-AFM scanning; c-AFM current maps; PFM spectroscopy; HAADF-STEM, STEM-EELS (Mn L3/L2) and STEM-EDS; P–E and PUND on capacitors; device-yield counts. Ad hoc items were written for biased-tip SPM topography and current, PFM spectroscopy, EELS L3/L2 valence analysis, XRD phase identification and device-yield statistics. None were written for PLD growth or HAADF imaging, which serve as context.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (topography series, current maps, EELS spectra, P–E loops) available? | C-AVAILABILITY 1 | all figures; no statement (p. 19) |
| P-2 | Is the analysis (RMS roughness, height difference, L3/L2 fitting, c-lattice mapping) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2H, 3H, 4B, 5D–I; Methods p. 13 |
| P-3 | Do the L3/L2 values, c-lattice SDs, Pr and Ec carry uncertainties with stated meaning? | C-UNCERTAINTY 1 | p. 10; Fig. 5; Fig. S3 |
| P-4 | Are uncertainties carried into the derived claims (oxidation, homogeneity, height ↔ interfacial layer)? | C-UNCERTAINTY 2 | p. 9–10 |
| P-5 | Is the STEM lattice-parameter map calibrated (reference, drift/scan-distortion correction)? Is EELS valence calibrated against references? | C-UNCERTAINTY 3 | Fig. 5E–I; Methods |
| P-6 | Is there a control in which biased scanning is done without the claimed electrochemistry (e.g. inert/insulating reference film, dry/vacuum environment, zero-bias scanning) to separate tip effects from film electrochemistry? | C-CONTROLS 1 | Figs. 2–4 |
| P-7 | Were regions, examples and EELS areas chosen by a stated rule, or selected after viewing? | C-CONTROLS 2, C-STATISTICS 3 | Figs. 2–5 |
| P-8 | Are the ordinary alternatives to each mechanism (tip-induced surface electrochemistry, electronic breakdown, electrostatic PFM artefacts, sample-to-sample differences other than LSMO homogeneity) tested by a measurement? | C-CONTROLS 3 | Discussion p. 11–12 |
| P-9 | Is each processing step for RMS roughness, Δh, EELS background/fitting and c-mapping given with parameters? | C-PROCESSING 1 | Methods p. 13 |
| P-10 | Are raw spectra/raw images shown for the key EELS and topography results? | C-PROCESSING 2 | Fig. 5 |
| P-11 | Do the L3/L2 differences survive reasonable changes in background window and fitting? | C-PROCESSING 3 | Fig. 5D, 5G |
| P-12 | Is the evidence for the tier-3 mechanism claims (OER at the interface; leakage produced by reaction electrons) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H6, H7 |
| P-13 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | H3–H8 |
| P-14 | Does each abstract/conclusion statement match a body result in scope (devices vs tip-scanned regions; one film vs "reproducibly")? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-15 | Does any value lie outside established limits (e.g. Faradaic charge vs available oxygen; PFM amplitudes)? | C-EVIDENCE 4 | Fig. 2K, Fig. 4D |
| P-16 | Are samples and values the same wherever they appear (growth conditions, L3/L2 values, height, onset voltage, roughness values)? | C-CONSISTENCY 1 | pp. 5, 6, 7, 10, 12, 13; Figs. 2–5, S3, S6 |
| P-17 | Can quoted derived numbers (d-spacings, yields, Δthickness) be recomputed? | C-CONSISTENCY 2 | p. 4, 5, 12; S6 |
| P-18 | Does each figure show what the text says (axes, labels, panels)? | C-CONSISTENCY 3 | Figs. 1A, 2E, 4A–C, 5, 6, S3 |
| P-19 | Are panels presented as separate measurements visibly independent? | C-CONSISTENCY 4 | Fig. 1G vs 6F; Fig. 2H vs 3I; Fig. 3H vs 3I |
| P-20 | Is the number of independent units (films, capacitors, scanned regions, lamellae, EELS regions) stated for each result? | C-STATISTICS 1 | all results |
| P-21 | Are yield differences and L3/L2 differences given as effect sizes with uncertainty? | C-STATISTICS 2 | Figs. 1G, 5D, 5G, 6F |
| P-22 | Is the scatter of L3/L2 consistent with the error bars and the stated "±"? | C-STATISTICS 4 | Fig. 5D, 5G; p. 10 |

No core item was dropped.

### Ad hoc items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-23 | Off-field PFM hysteresis with ≈180° phase change is not by itself proof of ferroelectric switching after tip charge injection; was an electrostatic/charge-injection test (on-field loops, contact-KPFM, sign of first switching) done on the cycled region? | ad hoc; benchmark: Balke et al., ACS Nano 9, 6484 (2015), doi:10.1021/acsnano.5b02227 | Fig. 4C–D |
| P-24 | Under a biased conductive tip, ionic motion and electrochemical reactions can be field-activated even in poor ionic conductors; is the polarity dependence of topography/current reported and controlled? | ad hoc; benchmark: Balke et al. 2015 (ESM discussion), doi:10.1021/acsnano.5b02227 | Figs. 2–4 |
| P-25 | LSMO is an oxygen reservoir whose lattice expands with oxygen vacancies; is the sign and size of the measured height change consistent with the proposed LSMO redox change? | ad hoc; benchmark: Nukala et al., Science 372, 630 (2021), doi:10.1126/science.abf3789 (preprint arXiv:2010.10849, S4 and Fig. 1e) | Fig. 4B, S6; Discussion |
| P-26 | Is the Mn L3/L2 → valence conversion calibrated (references measured with the same processing), and are the reported ratios in the expected range for LSMO? | ad hoc; benchmark: Varela et al., PRB 79, 085117 (2009), doi:10.1103/PhysRevB.79.085117 (paper's Ref. 37) | Fig. 5D, 5G; p. 10 |
| P-27 | Is the rhombohedral assignment distinguished from orthorhombic with a small rhombohedral distortion (as reported for Y:HfO2 on LSMO/STO), and are minor phases excluded? | ad hoc; benchmarks: Wei et al., Nat. Mater. 17, 1095 (2018), doi:10.1038/s41563-018-0196-0; Yun et al., Nat. Mater. 21, 903 (2022), doi:10.1038/s41563-022-01282-6 | Fig. 1A–C, S1 |
| P-28 | Is a yield of n/N reported with a binomial interval, and are yields compared between process conditions with a test that accounts for small N? | ad hoc; benchmark: standard binomial statistics (exact interval and Fisher test computed in Phase 5); unverified judgement as to field practice | Figs. 1G, 6F |

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on all references that carry a DOI (two DOIs broken across lines in the reference list, Refs. 10 and 27, were rejoined by hand), plus Ref. 25 with its DOI added from the Crossref-matched record. Results are in the table.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 25 Nukala et al., Science 372 (2021) | theoretical basis: LSMO/hafnia coupled redox, reversible oxygen migration, LSMO as oxygen reservoir | p. 2 (operando studies), p. 11 (Discussion, twice) | matches (doi:10.1126/science.abf3789); reference list gives no journal name or DOI | none | high |
| 34 Shao et al., Nano Lett. 24, 1231 (2024) | one of two supports for the coupled-redox mechanism | p. 2, p. 11 | matches | none | medium |
| 37 Varela et al., PRB 79, 085117 (2009) | basis of a method (L3/L2 procedure) | p. 10 | matches | none | high |
| 10 Wei et al., Nat. Mater. 17, 1095 (2018) | comparison/benchmark for rhombohedral assignment; wake-up-free statement | p. 4, p. 2, p. 8 | matches (DOI rejoined) | none | high |
| 11 Nukala et al., Ferroelectrics 569, 148 (2020) | as Ref. 10 | p. 4, p. 2, p. 8 | matches | none | medium |
| 8 Yun et al., Nat. Mater. 21, 903 (2022) | wake-up-free statement; Y:HfO2 on LSMO benchmark | p. 2, p. 8 | matches | none | medium |
| 28, 29 Lee et al., Nano Convergence (2023) | background: oxygen vacancies in wake-up/leakage | p. 2 | matches; Refs. 28 and 29 are the same work | none | low |
| 30 Jiang et al., Adv. Electron. Mater. (2021); 31 Pešić et al., AFM (2016) | background: wake-up mechanisms | p. 2 | matches | none | low |
| 14 Schroeder et al., Nat. Rev. Mater. (2022) | background | p. 2 | matches | correction on record (doi:10.1038/s41578-022-00443-y) | low |

Background, low priority, record checked: Refs. 1, 3, 4, 5, 6, 7, 9, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 27, 32, 33, 35, 36 match their records. Exceptions: Ref. 2 (Müller et al., IEDM 2013) has no title or DOI: not checked. Ref. 23 (Lyu et al., APL 2018): lookup failed (rate limit), not checked. Ref. 14 carries a correction notice (doi:10.1038/s41578-022-00443-y); nothing in the paper leans on the corrected content beyond background. Duplicates: Ref. 7 = Ref. 1; Ref. 32 = Ref. 16; Ref. 29 = Ref. 28.

### Incomplete or placeholder citations

- Ref. 2: no title, no DOI ("2013 IEEE International Electron Devices Meeting; IEEE, 2013").
- Ref. 25: no journal name, pages or DOI ("2021; Vol. 372. https://www.science.org").
- Duplicated entries 1/7, 16/32, 28/29.
- p. 9: "as described in the Methods section" refers to STEM sample preparation that the Methods do not contain.

### Relevant work not cited

- Balke et al., ACS Nano 9, 6484 (2015), doi:10.1021/acsnano.5b02227: shows off-field PFM butterfly loops and 180° phase reversal in a non-ferroelectric HfO2 sample produced by charge injection, which bears directly on Fig. 4C–D.
