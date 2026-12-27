# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: thermal evaporation of three compounds at four source-to-substrate distances (SSD); XRD with the Scherrer formula; EDX on one film each; UV-Vis transmittance and absorbance, the Swanepoel envelope method for n and t, absorption coefficient, Tauc analysis; I–V with a four-probe geometry and a sheet-resistance formula; FESEM (listed, no result shown). Ad hoc items were written for the five that carry a headline: evaporation geometry and thickness, the envelope method, Tauc analysis, Scherrer analysis and four-probe resistivity. EDX has one item. The benchmark sources for the ad hoc items are recorded by identifier; the review has confirmed their records but has not opened their full text, so each ad hoc item is an unverified judgement until Phase 7 says otherwise.

Core cards: all seven apply. Dropped from the cards: C-CONTROLS item 2 (randomised allocation and blinding), which does not apply to a deposition and characterisation study. All other core items are kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, I–V curves, XRD) available, and is a location given? | C-AVAILABILITY 1 | whole paper; no statement |
| P-2 | Is the analysis described precisely enough to repeat: Tauc fit range, envelope construction, probe correction factors? | C-AVAILABILITY 2 | Secs. 4.3, 4.4 |
| P-3 | Does each headline quantity (Eg, t, α, ρ, D) have an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Tables 3, 4; Fig. 7 |
| P-4 | Are uncertainties carried into derived quantities (α from t, ρ from R and t, σ)? | C-UNCERTAINTY 2 | Eqs. 5, 7 |
| P-5 | Is the calibration of each instrument (XRD, UV-Vis, Keithley, EDX) described? | C-UNCERTAINTY 3 | Sec. 3 |
| P-6 | Is there a control in which the SSD effect should be absent (replicate films at one SSD, a blank substrate for I–V)? | C-CONTROLS 1 | Secs. 4.3, 4.4 |
| P-7 | For the interpretation of Eg changes (quantum confinement) and conductivity changes, is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Secs. 4.3, 4.4 |
| P-8 | Is every processing step from raw spectrum to Eg, t, α, ρ described? | C-PROCESSING 1 | Secs. 4.3, 4.4 |
| P-9 | Are raw (unprocessed) data shown next to processed data for the headline results (raw I–V, raw spectra)? | C-PROCESSING 2 | Figs. 4, 7, 8 |
| P-10 | Do the Eg trends survive reasonable changes in the Tauc fitting range? | C-PROCESSING 3 | Fig. 7 |
| P-11 | For the tier-2 claims (SSD effect, absorber potential), is the evidence stronger than for a routine result? | C-EVIDENCE 1 | H1, H4, H7, H10, H11 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-13 | Does each sentence of the abstract and conclusion map to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. 5 |
| P-14 | Does any quoted value lie beyond an established limit or far from reference values? | C-EVIDENCE 4 | Eg, α, ρ, composition |
| P-15 | Are the same samples and values given everywhere (Table 1, figures, text, abstract)? | C-CONSISTENCY 1 | Tables 1, 3, 4; Figs. 3–9 |
| P-16 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Tables 2–4 |
| P-17 | Does each figure show what the text and caption say, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 3, 4, 6, 8 |
| P-18 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 4, 6, 7, 8 |
| P-19 | How many independent films stand behind each result, and how many depositions? | C-STATISTICS 1 | all |
| P-20 | Are conclusions based on effect size with its uncertainty, not on rank order alone? | C-STATISTICS 2 | Secs. 4.3, 4.4 |
| P-21 | Are choices (which films, which Tauc range, which peak) fixed in advance or disclosed? | C-STATISTICS 3 | Secs. 4.2–4.4 |
| P-22 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Fig. 9, Table 4 |
| P-23 | Evaporation geometry (ad hoc): is the film thickness the paper's data imply compatible with 0.1 g of source material at 15–24 cm? Benchmark: cosine-law mass balance, e.g. M. Ohring, The Materials Science of Thin Films (book; not on the verification list) | ad hoc | Sec. 2; Table 4 |
| P-24 | Deposition (ad hoc): are rate, source current, substrate temperature and pressure reported and held fixed, so that SSD is the only change? Benchmark: as P-23 | ad hoc | Sec. 2 |
| P-25 | Envelope method (ad hoc): are the formulae correct and correctly sourced, are n and t reported, and does the transmission spectrum have enough fringes? Benchmark: Swanepoel 1983 (C-S01) | ad hoc | Eqs. 2–4; Fig. 5 |
| P-26 | Tauc analysis (ad hoc): is the transition type justified, the fit range and procedure stated, the contribution of interference fringes and reflection handled, and is the Eg uncertainty given? Benchmark: Makuła et al. 2018 (C-S02) | ad hoc | Eq. 6; Fig. 7 |
| P-27 | Scherrer analysis (ad hoc): FWHM, instrumental broadening, strain and the peak used stated; is "crystallite size" per peak reported? Benchmark: Langford and Wilson 1978 (C-S03) | ad hoc | Eq. 1; Table 3 |
| P-28 | Four-probe resistivity (ad hoc): probe spacing, thickness correction, definition of V and I, input impedance against sample resistance, and contact checks stated? Benchmark: Smits 1958 (C-S04) | ad hoc | Eq. 7; Fig. 8; Table 4 |
| P-29 | EDX (ad hoc): is the composition quantified with an uncertainty, is the substrate contribution and X-ray overlap handled, and does it match the stoichiometry claimed? Benchmark: none verifiable by this review; unverified judgement | ad hoc | Table 2 |

## Part B: Reference triage

Record checks were made by DOI lookups (Crossref) with `verify_citations.py`, and the outcomes are in the table. Priority follows how much the argument leans on the source and the state of its record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Ahmed et al., Nanoscale 16, 2097 (2024) | basis of a method: given as the source of Eq. 2 (refractive index by envelope method) | p. 7 | matches (doi:10.1039/d3nr04994a); the title is a review of 2D TMD photodetectors | retraction notice, Nanoscale 2026, doi:10.1039/d6nr90014c; the paper's own entry begins "Retracted Article" | high |
| [12] Hassanien et al., J. Alloys Compd. 685, 733 (2016) | basis of a method: source of Eq. 4 (thickness); the work concerns ZnSe annealed by laser | p. 8 | matches (doi:10.1016/j.jallcom.2016.06.180) | none found | high |
| [4] Olusola et al., J. Mater. Sci.: Mater. Electron. 26, 1066 (2015) | one of several supports: CdSe films reported as buffer or window layers | p. 2 | matches (doi:10.1007/s10854-014-2506-x) | none found | medium |
| [7] Liu et al., Adv. Mater. 36, 2305841 (2024) | source of a number (7.66 % PCE of CdS/Sb2S3 cells) in the introduction | p. 2 | matches | none found | low |

Background, low priority, record matches and no notice found: [2], [3], [5], [6], [8], [9], [10]. For [1], the record matches except that Crossref lists the first author's family name as "Procel-Moya" where the paper has "Moya" (a compound surname; no content concern). [8] is recorded as 2000/2001 (online and issue date); matches. [5]'s journal is printed as "Nano Micro Small"; the record is Small.

Incomplete or placeholder citations in the text:
- "[3] O. I. Olusola et al. [4]" (p. 2): a garbled citation, with [3] appearing as a footnote-style marker before a name.
- "In our previous study, we fabricated CdSe-based TFSCs and obtained a power conversion efficiency of approximately 5%" (p. 2): no citation.
- "several research groups have investigated Sb2S3-based photovoltaic devices … with reported PCEs reaching approximately 10.75%" (p. 2): no citation.
- JCPDS cards (01-070-8041, 02-0330), the software (UVProbe, Origin 2026b, KickStart) and the substrate size have no reference entries (the first two are standard-data identifiers, not literature).
- The abstract and Sec. 4.3 call the envelope method "SWEM" and credit it to [11] and [12]; the original method paper is not cited.

Relevant work not cited:
- R. Swanepoel, J. Phys. E 16, 1214 (1983), the original paper for the envelope formulae in Eqs. 2–4 (record confirmed, doi:10.1088/0022-3735/16/12/023). A reader would expect it because Eqs. 2–4 are Swanepoel's, and the cited sources are a retracted photodetector review and a ZnSe laser-annealing study.

Reading list for Phase 4 (fixed at the end of Phase 2): [11], [12], [4], and Swanepoel 1983.
