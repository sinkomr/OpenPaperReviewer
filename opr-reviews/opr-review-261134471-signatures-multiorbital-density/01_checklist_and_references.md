# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent): the paper is short (8 pages of main text) and the card choice is small.

## Part A: Checklist

### Cards selected

Core cards (always): `core/availability.md` (C-AVAILABILITY), `core/uncertainty.md` (C-UNCERTAINTY), `core/controls.md` (C-CONTROLS), `core/processing.md` (C-PROCESSING), `core/evidence.md` (C-EVIDENCE), `core/consistency.md` (C-CONSISTENCY), `core/statistics.md` (C-STATISTICS).

Claim and technique cards:
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): the paper claims a coupled charge-order / spin-modulated stripe SDW ground state (in a model).
- `physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): the paper uses a model calculation (tight-binding + Hartree–Fock, parameters from DFT-derived models [37,38]) to support a spectral assignment of experimental Raman features. The card is written for DFT; its items on parameters, convergence, structural model, treatment of correlation and "testing the interpretation" apply to a mean-field model calculation as well.

Considered and not selected: `physics/condensed-matter/vibrational-spectroscopy.md` (the paper reports no measured spectra and makes no phonon claim); `physics/condensed-matter/phase-transitions.md` (the transitions are model outputs; covered by items below); `physics/condensed-matter/high-pressure.md` (no pressure-cell data; pressure is a model parameter); `physics/methods/model-fitting.md` (no fit to data is shown; the Mx2/Mz2 estimate is covered as an ad hoc item).

Technique with no card: theoretical electronic Raman response (bare-bubble mean-field Raman susceptibility with effective-mass vertices). Ad hoc items P-18 to P-21 below.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the code and the numerical inputs (TB parameters, filling, k-mesh, Δxz–pressure map) available, or described well enough to reproduce Figs. 1–3? | C-AVAILABILITY 1–2 | App. A ("openly available code", no link); Sec. II |
| P-2 | Do derived quantities (ωpeak/TSDW, ratios, Mx2/Mz2 ~ 0.15) come with an uncertainty or a sensitivity range, including model assumptions? | C-UNCERTAINTY 1–2 | Fig. 3(d); Sec. III p. 7 |
| P-3 | Is there a control calculation in which the claimed effect should be absent (e.g. ΔCO = 0, T > TSDW, single-orbital or unhybridized model), and is it shown? | C-CONTROLS 1 | Fig. 3(a,e,c,g); App. B |
| P-4 | Is the main alternative (two-magnon / collective magnetic excitations, Ref. [27]) tested by a calculation whose outcome would differ, or only argued against? | C-CONTROLS 3 | Sec. III p. 7; Sec. IV |
| P-5 | Are processing steps (broadening 0+, peak-position extraction, normalization) stated, and are the features robust to them? | C-PROCESSING 1, 3 | App. D; Fig. 3(d) |
| P-6 | Is the identification of peak positions with (Mz2+Mx2)/2 and sqrt(Mz2^2+Mx2^2) derived, or read off for one parameter set; is it robust across parameter choices? | C-PROCESSING 3; C-EVIDENCE 3 | Fig. 3; Sec. III |
| P-7 | Does each statement in the abstract and conclusions correspond to a figure, stated no more strongly than the figure shows? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-8 | Does the comparison with experiment rest on more than one independent experimental observable (peak energy, intensity, line shape, pressure trend)? | C-EVIDENCE 2 | Sec. III p. 7 |
| P-9 | Does each quantity have the same value/parameter set wherever it appears (ΔCO/U, T/TSDW, figure references)? | C-CONSISTENCY 1 | Figs. 1, 3, 7 captions; text |
| P-10 | Can derived numbers be recomputed (e.g. Mx2/Mz2 from peak ratio; ratio from Fig. 3(d))? | C-CONSISTENCY 2 | Sec. III p. 7 |
| P-11 | Does each figure show what the text says it shows (Fig. 1(a,b) trends; Fig. 3(a,b,d,e,f) trends; Fig. 7)? | C-CONSISTENCY 3 | Secs. II–III, App. E |
| P-12 | How were the displayed parameter sets chosen, and are all parameter variations that were computed reported? | C-STATISTICS 3 | Fig. 3 captions |
| P-13 | Is the claimed (model) order a stable, lowest-free-energy state, checked against competing orders (other Q, CDW within SDW)? | CL-EXOTIC-GROUND-STATES 7 | Sec. II ("We have checked..."); App. B |
| P-14 | Are the model parameters (U, JH, ΔCO, Δxz) justified for this material, and does the conclusion hold over a reasonable range? | T-FIRST-PRINCIPLES-EVIDENCE 4 | Secs. II–III |
| P-15 | Are numerical convergence (k-mesh, broadening, temperature grid) and its effect on the spectra reported? | T-FIRST-PRINCIPLES-EVIDENCE 2 | App. A, D |
| P-16 | Does the structural model (Amam hoppings + staggered potential for Am2m) correspond to the measured samples, and is the simplification justified? | T-FIRST-PRINCIPLES-EVIDENCE 3 | Sec. II |
| P-17 | Does the calculation make a prediction that could have disagreed with experiment, or does it reproduce features after parameters were chosen; are disagreements reported? | T-FIRST-PRINCIPLES-EVIDENCE 6–7 | Sec. III, IV |
| P-18 | Is the B1g/B2g channel assignment in the calculation matched to the polarization convention of the experiments compared with (1-Ni vs 2-Ni / orthorhombic axes)? Benchmark: Devereaux & Hackl, RMP 79, 175 (2007), doi:10.1103/RevModPhys.79.175. | ad hoc | Sec. III p. 5; App. C, Fig. 5 |
| P-19 | Is the Raman response computed consistently with the mean-field approximation (vertex/RPA corrections, collective modes, gauge-invariance/backflow terms for non-A1g channels)? Benchmark: Devereaux & Hackl (2007). | ad hoc | App. D |
| P-20 | Is the effective-mass (non-resonant) vertex appropriate for a multiorbital system where interband (resonant) terms may contribute? Benchmark: Devereaux & Hackl (2007). | ad hoc | Eq. (6), App. C |
| P-21 | Are threshold energies of particle–hole transitions across an SDW gap expected at 2M-type scales (pair-breaking-like) or at M-type combinations, and does the paper explain the scale it uses? Benchmark: Devereaux & Hackl (2007). | ad hoc | Sec. III; Fig. 3 |

Card items dropped as not applicable to a theory paper: C-AVAILABILITY 1 (no measured data; the "data" are computed spectra — kept as P-1 in code form); C-UNCERTAINTY 3 (instrument calibration); C-CONTROLS 2 (blinding/randomization); C-PROCESSING 2 (raw data); C-STATISTICS 1, 2, 4 (sample size, significance, scatter); C-CONSISTENCY 4 (duplicate panels — checked visually, the Fig. 3 panels show distinct curves); CL-EXOTIC-GROUND-STATES 1–6, 8 (bulk/static order, phase purity, spin liquid, ferroelectric, dielectric, nematic tests apply to experimental evidence); T-FIRST-PRINCIPLES-EVIDENCE 1 (no functional), 5 (spin–orbit coupling; minor for Ni eg).

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` run once on the 56 references that carry a DOI or arXiv identifier (identifiers taken from the PDF's own hyperlinks). Result: 53 matches, 3 mismatches, all benign: [14] year (record 2015 online vs 2016 issue), [19] first-author spelling (ø folded), [21] year (record 2025 online vs volume 8, 2026). Hand comparison: [47] arXiv:2605.03448 record title is "Single-stripe magnetic order and bilayer spin dynamics in single-crystalline La3Ni2O7", not the cited "Nature of magnetism in bilayer nickelate La3Ni2O7 single crystals" (title mismatch, probably a retitled version); [42] issued online 2025, cited 2026 (benign). No correction, expression of concern or retraction was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [26] He et al., Nat. Commun. 17, 6272 (2026), doi:10.1038/s41467-026-72810-0 | Comparison/benchmark: the experimental B1g/B2g spectra the model is compared with; source of the peak energies used for Mx2/Mz2 ~ 0.15; electronic interpretation | Sec. I; Sec. III p. 7 | matches | none | high |
| [27] Gim et al., arXiv:2602.05365 | Comparison: competing two-magnon interpretation; line-shape observations | Sec. I; Sec. III p. 7 | matches | none | high |
| [28] Zhou et al., arXiv:2608.17505 | Comparison: pressure dependence ("pronounced suppression of the B2g response, while the B1g signal remains comparatively robust") | Sec. I; Sec. III p. 7 | matches | none | high |
| [29] Zhang et al., arXiv:2511.15265 | Comparison: "The approximate magnitude of the B1g ratio is consistent with recent experimental observations [29]"; also structural background | Sec. I–II; Sec. III p. 7 | matches (record: high-pressure phonon Raman structural study) | none | high |
| [38] Braz et al., Phys. Rev. B 114, 225124 (2026), doi:10.1103/2rms-xtlm | Theoretical basis: model, interaction matrices, Δxz-as-pressure, mean-field Hamiltonian, ARPES consistency | Secs. II–III; App. B | matches | none | high |
| [37] Wang et al., Phys. Rev. B 110, 205122 (2024) | Basis of method: eight-band Amam TB model | Sec. II | matches | none | medium |
| [35] Yashima et al., arXiv:2610.20446 | One of several supports: NQR evidence of spin-modulated stripe | Sec. II p. 3 | matches | none | medium |
| [39] Khasanov et al., Nat. Phys. 21, 430 (2025); [40] Khasanov et al., PRR 8, L012055 (2026) | One of several supports: µSR internal-field components | Sec. II p. 3 | matches | none | medium |
| [41] Au-Yeung et al., Nat. Phys. (2026), doi:10.1038/s41567-026-03286-4 | One of several supports: ARPES consistency | Sec. II p. 4 | matches | none | medium |
| [31]–[34], [36] structural studies (Am2m, charge disproportionation to 544 K) | Support for the Am2m/charge-order starting point | Sec. II p. 2 | matches | none | medium |
| [42], [43] lattice parameters differ by 2% | Source of a number (justifies D4h labels) | Sec. III p. 5 | matches | none | medium |
| [5] Devereaux & Hackl, RMP 79, 175 (2007); [44]; [59]; [58]; [57] | Theoretical basis: Raman vertex, screening of A1g, method | Sec. III; App. C–E | matches ([57] no identifier: not checked) | none | medium |
| [49] Hoyer & Schmalian, PRB 97, 224423 (2018) | Basis of method: Hubbard–Stratonovich formulation | App. A | matches | none | medium |
| [45]–[48] | One of several supports: local-moment descriptions favouring dz2 exchange | Sec. III p. 7 | matches ([47] title mismatch, see above) | none | low |

Background, low priority: [1]–[4], [6]–[25], [30], [50]–[56]. All with identifiers match (benign year/spelling mismatches for [14], [19], [21]). [11] (Phys. Rep. 250, 329 (1995); its DOI link in the PDF is truncated as "10.1016/0370-1573(94"), [56] Brent (book) and [57] Abrikosov & Fal'kovskii have no usable identifier: not checked.

### Incomplete or placeholder citations

- Appendix D: "the field theory developed in Ref. [our paper]" — placeholder, no reference number.
- Ref. [50]: author list printed as "... P. J. Hirschfeld, and D. J. ino" (truncated surname, presumably Scalapino; record matches by DOI).
- Ref. [11]: hyperlink DOI truncated.
- "In our openly available code" (App. A): no citation or URL.

### Relevant work not cited

None named with confidence beyond what the paper cites. (A reader might expect discussion of standard treatments of electronic Raman scattering in SDW/density-wave metals with vertex corrections, but no specific source was opened in this run to name.)
