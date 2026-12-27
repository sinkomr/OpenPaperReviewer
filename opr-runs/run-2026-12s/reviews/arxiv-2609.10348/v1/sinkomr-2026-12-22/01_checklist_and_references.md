# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques the paper uses: spectrally resolved degenerate pump-probe reflectivity with a fs oscillator and post-sample monochromator; multi-exponential fitting; Fourier analysis of coherent phonons; spectroscopic ellipsometry. Ad hoc items were written for the first and third. No core card was dropped. No user concerns (standard review).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, and is the SM complete? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted and integrated values carry uncertainties and calibrations? | C-UNCERTAINTY | Figs. 4, 5 |
| P-3 | Are there controls that separate sample response from optics and laser effects (tuned spectrum, above-Tc spectra, heating)? | C-CONTROLS | Figs. 3–5, S4 |
| P-4 | Are the fit windows, FFT windows, integration and background windows stated and justified? | C-PROCESSING | Figs. 2, 4, 5 |
| P-5 | Is each claim's evidence proportionate to it? | C-EVIDENCE | title, abstract, conclusion |
| P-6 | Do numbers in text, figures and SM agree? | C-CONSISTENCY | whole paper |
| P-7 | How many samples, spots and repeats; are differences larger than the noise? | C-STATISTICS | Figs. 4, 5 |
| P-8 | Is the spectral dependence of the coherent signal independent of the probe pulse spectrum (spectral filtering of a phonon-modulated probe)? Benchmark: Nakamura et al., arXiv:1603.06023, Eq. (2). | ad hoc | Figs. 5, S4 |
| P-9 | Is an assignment to a transition-energy shift tested against the measured or modelled derivative of R(E), in sign, zero and shape? Benchmark: Sayers et al., arXiv:2206.00126, Fig. 4. | ad hoc | Fig. 4 |
| P-10 | Is the phase of each coherent mode reported across the probe range (a derivative response changes sign at its zero)? Benchmark: Sayers et al., arXiv:2206.00126. | ad hoc | Fig. 5 |
| P-11 | Is the cross-phase-modulation artefact confined to pulse overlap and excluded from fits? Benchmark: Kirby et al., arXiv:2005.04248. | ad hoc | SM II |

## Part B: Reference triage

Record check by `verify_citations.py` (Crossref and arXiv); DOIs were found by the reviewer, as the paper's reference list prints none. Where the script reported "title not found in the reference text", the printed title was compared by hand with the record and agrees. No retraction or correction notice was reported for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 10 Monney 2016 | comparison for lifetimes | p. 4, 5 | matches | high |
| 18 Möhr-Vorobeva 2011 | comparison: 800 nm response; AM | p. 2, 4 | matches | high |
| 23 Sayers 2022 | basis: derivative shape of phonon signal | p. 2, 6 | matches | high |
| 26 Li 2007 | source of 10 K / 300 K reflectance model | p. 3 | matches | high |
| 27 Tyulnev 2025 | source of Drude–Lorentz parameters | p. 3 | matches (DOI 10.1038/s43246-025-00873-5) | medium |
| 28 Novko 2025 | theoretical basis: M-point transition unaffected by CDW | p. 3, 6 | matches (arXiv:2510.00556) | high |
| 34 Heinrich 2023 | basis of redshift interpretation | p. 5 | matches | high |
| 37 Dai 2015 | basis of τ1, τ2 assignment | p. 5 | matches | medium |
| 33 Kirby 2020 | basis of XPM explanation | p. 5, SM | matches | medium |
| 32 Snow 2003 | AM assignment | p. 4, SM | matches | medium |
| 21 Hedayat 2019 | prior work on coherent modes | p. 2, 4 | matches | medium |
| 22 Hedayat 2021 | prior work on coherent modes | p. 2, 4 | matches | low |
| 29 Holy 1977, 30 Sugai 1980 | mode assignment; Fig. S3(d) | p. 4, SM | match (30: DOI 10.1016/0038-1098(80)90175-1) | medium |
| 35 Fukuda 2024, 36 Mathias 2016, 38, 39 | background for renormalization, thermalization, coupling | p. 5, 6 | 36, 38, 39 match; 35 not checked | low |

Background, low priority: 1–9, 11–17, 19, 20, 24, 25, 31. Records of 2, 13, 14, 19 match; 24 (10.1088/0022-3719/18/17/010) and 25 (10.1016/0040-6090(93)90329-N) were found by title search in Crossref; the rest were not checked (no identifier printed).

**Incomplete citations:** none with a missing entry.

**Uncited work a reader would expect:** Nakamura et al. (arXiv:1603.06023), which gives the dependence of a spectrally resolved coherent-phonon signal on the probe pulse spectrum; it bears directly on Fig. 5.
