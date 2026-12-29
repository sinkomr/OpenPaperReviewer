# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: CaH2 reduction; SEM/EDS; powder XRD with Rietveld; 2D HRXRD and Laue; ToF-SIMS; XPS; resistivity; SQUID magnetometry; tunnel diode resonator; Hc2 extrapolation. Ad hoc items written for XPS, SIMS, magnetometry, XRD phase identification and Hc2.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and supplementary items available, and is what is promised present (FC curves)? | C-AVAILABILITY | p.12-13 |
| P-2 | Do Tc, Hc2, ρ, volume fraction, Li content carry uncertainties and calibrations? | C-UNCERTAINTY | Figs 5-9 |
| P-3 | Is there a control for each effect (unreduced crystal, washed unreduced crystal, H blank, Nb-free check)? | C-CONTROLS | Figs 5, 6, 8 |
| P-4 | Are fit models, normalizations, backgrounds and corrections (N, TDR normalization, XPS lineshapes) stated and justified? | C-PROCESSING | Figs 3, 6, 8, 9 |
| P-5 | Is each claim's evidence as strong as its wording ("confirm", "show", "bulk")? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, captions, figures and methods agree on samples, times, pressures and values? | C-CONSISTENCY | all |
| P-7 | How many samples support each statement, and is sample-to-sample scatter shown? | C-STATISTICS | Fig. 7c |
| P-8 | Is bulk superconductivity shown by Meissner (FC) or specific heat, not only ZFC shielding, and does the magnetic onset agree with the resistive Tc? | ad hoc (magnetometry). Benchmark: Prozorov & Kogan, Phys. Rev. Applied 10, 014030 (2018) for demagnetization of ZFC response; the FC/specific-heat requirement is stated as unverified judgement | Figs 8, 9 |
| P-9 | Are all diffraction peaks indexed with consistent positions and intensities, including reduction by-products (Nb, NbO, CaO)? | ad hoc (XRD). Unverified judgement | Figs 3, 4 |
| P-10 | Is the XPS surface representative of the bulk (air exposure, polishing), and are Nb binding energies assigned consistently with references? | ad hoc (XPS). Unverified judgement | Fig. 6, S1 |
| P-11 | Can SIMS ion ratios be read as concentrations across two different matrices? | ad hoc (SIMS). Unverified judgement | Fig. 5 |
| P-12 | Is the Hc2(0) extrapolation justified by the range of data and checked against the paramagnetic limit? | ad hoc (Hc2). Benchmark: Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | Fig. 9b |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references with a DOI (results in the list below and in `07_verification.md`).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 24 Geselbracht 1990 | superconductivity in LixNbO2; benchmark Tc | p.2, p.3, p.9 | high |
| 25 Xue 2009 | benchmark "14 K" powder | p.2, p.3, p.9 | high |
| 26 Kumada 2000 | H-inserted LiNbO2, 5.5 K; H doping | p.2, p.9 | high |
| 27 Soma 2020 | films, 4.2 K; hole doping | p.2, p.3, p.9 | high |
| 32 Shank 2016, 33 Howard 2019 | Nb3+ XPS assignment and valence | p.7 | high |
| 39 Prozorov-Kogan 2024 | Hc2 formula / demagnetization | p.9-10 | medium |
| 37 WHH 1966 | Hc2 theory | p.9-10 | medium |
| 38 Prozorov-Kogan 2018 | demagnetization factor | p.9 | medium |
| 40 Prozorov 2001 | proximity-effect reading of TDR | p.10 | medium |
| 11 Li 2019 | nickelate reduction temperature about 300 °C | p.8 | low |
| 23 Chan 1985 | impurity rings in reduced LiNbO3 | p.6 | medium |
| 30 Skryleva 2016 | LiNbO3 XPS positions | p.7 | low |
| 13, 15, 21 | wash procedure | p.12 | low |

Background, low priority: 1-10, 12, 14, 16-20, 22, 28, 29, 31, 34-36, 41, 42.

Incomplete or placeholder citations: none seen as placeholders. Citation-form defects: ref 4 URL "https://doi/10.1021/ic101613b" is malformed; refs 41 title has missing characters ("high-  superconductors ... low-").

Relevant work not cited: E. G. Moshopoulou, P. Bordet, J. J. Capponi, Phys. Rev. B 59, 9590 (1999), on superconducting Li1-xNbO2 single crystals (bears on "only been reported in powders and thin films"); checked in Phase 4.
