# Review of "Magneto-optical relaxation dynamics of localized excitons in (In)GaSb/AlGaSb quantum wells and dots"

| | |
|---|---|
| Paper | arXiv:2611.38138v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures photoluminescence of the quantum wells surrounding (In)GaSb/AlGaSb quantum dots in three samples, up to 9 T, with energy- and polarization-resolved decay data for one of them, and describes the data with a rate equation for excitons moving down a disorder-broadened band tail. The zero-field picture holds: high-energy states empty first, lower ones later, and the model follows the data closely. The quantities extracted under field are much less secure. The main reason is that the Zeeman splitting, which sets the quoted g-factors, takes three values for Sample B at 9 T: 2.6 meV between the measured peaks, 1.29 meV in the time-resolved fit and 0.69 meV in the steady-state fit, and only the last is turned into g. The steady-state fits also place the two circular peaks closer together than the data. No finding is Critical; the negative sign of g and the qualitative polarization dynamics stand.

**In plain language.** The authors watched how light emitted by a very thin semiconductor layer changes in colour and time, with and without a strong magnet. Their explanation of the behaviour without the magnet fits the data well. Some numbers they extract with the magnet on depend strongly on how the fit is done. A statement about how fast energy reaches the tiny "dots" inside the layer is not measured.

## 2. What the paper establishes

- Energy-dependent decay and a moving emission maximum at 0 T (B-01), consistent with downhill transfer through localized states (B-02), and a global model that follows the whole energy-time map of Sample B (B-03).
- At 9 T: a strong circular polarization (C-01, C-04), faster decay of the σ- branch (C-03), and a two-branch model that reproduces these features qualitatively (D-01) with effective spin-flip times of 0.2-0.6 ns (D-03).
- Zero-field spectra of three structures with their linewidths and intensity ratios (A-03, A-04), and a dot emission delayed by about 0.6 ns after the well (A-07), in line with the well acting as a reservoir as in earlier work (E-02).
- Fitted zero-field Urbach energies and their trends with field, as fit outputs (D-09, D-10).
- Done well: a field series in 0.5 T steps on three structures; an energy-resolved map fitted globally; a measured instrument response convolved into the model; explicit equations; a stated σ- misfit; a hedged treatment of the Γ-L channel (D-13).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Zeeman splitting and the g-factors depend on which analysis is used (C-02, D-02)

The line peaks in Fig. 2b are 2.6 meV apart at 9 T (943.1 meV at 0 T; 947.9 and 950.5 meV at 9 T). The paper calls this the Zeeman splitting. The g-factors come instead from the splitting fitted to steady-state spectra, 0.69 meV for Sample B (Fig. 8b): |g| = 0.685 meV / (0.05788 meV/T × 9 T) = 1.31. The simulation panels of Fig. 6, which show the time-resolved fit of the same sample and field, have their E_g lines at 946.87 and 948.16 meV: ΔZ = 1.29 meV, |g| = 2.48. That series is not in Fig. 8b or Table III.

A separation of two emission peaks need not equal the Zeeman energy when populations are out of equilibrium, so a model is a sensible route. It then has to reproduce the separation. In Fig. 7 it does not:

| Sample, 9 T | Fitted peak separation (meV) | Measured (meV) | Fit/data |
|---|---|---|---|
| A | 0.96 | 2.21 | 43 % |
| B | 1.44 | 2.26 | 64 % |
| C | 1.55 | 2.31 | 67 % |

Positions were taken from the plotted vector coordinates of the line tops, ±0.2 meV. Using a wider part of each line raises the ratios, to at most about 55, 79 and 72 %. The quoted ±0.02 to ±0.05 on g are slope-fit errors and do not cover any of this. What survives: a negative effective g-factor (σ+ lies lower) whose magnitude is model dependent. To resolve it: tabulate ΔZ from both fits, and show a fit that matches both peak positions and intensities.

#### I-2: The steady-state agreement is weaker than "parameters constrained by time-resolved measurements" suggests (D-04)

Only the hopping-rate reference γhop(Eg) and the spin-flip times are stated to be carried over. E0, E1, ΔD and ΔZ are refitted for each sample and field, and for Sample B they differ from the time-resolved values (E0 3.5 against 3.14 meV at 0 T). The free parameters are not listed, the 9 T separations are missed as in I-1, and low-energy tails lie well above the curves (Fig. 7). Samples A and C have no time-resolved magneto data to test the transfer. To resolve it: predict the steady-state spectra with the time-resolved parameters held fixed, and list what is free.

#### I-3: The 400 ps transfer time to the dots is not measured (A-09)

"Around 400 ps" (p. 4) equals τloss = 0.39 ns of Table II, which the model defines as all removal from the well, radiative and non-radiative loss included. It limits how fast transfer to dots can be and does not give it. Published values for related dots differ widely (4.35 ns in Ref. [2] [C-001]; about 90 ps in Ref. [15] [C-002]). To resolve it: a QD rise-time fit or a reference well without dots.

## 4. Minor and cosmetic points

- A-01: dot density printed as 2×10^-7 cm^-2; it is 2.6×10^7 cm^-2.
- A-02: Sample C's maximum plots at 934 meV, not 936.
- A-05, A-06: the 8 meV and 0.4 meV literature linewidths could not be checked; Ref. [43]'s title refers to ultra-thick wells, so check that it is the right source for 12 nm wells.
- A-08: no transfer time is extracted to place these samples in a "slow" regime.
- A-10: "this time is smaller" depends on the 400 ps being a transfer time (A-09). The lifetime of about 1 ns agrees with the decay rate in Ref. [15] [C-002], not with the 431 ps given on p. 1 from Ref. [2] [C-001]; name the source.
- A-12: the "96 % of the observed QW+QD luminescence" has no calculation behind it. It equals γdir/(γdir+γind) = 4.545/4.727 = 0.962 from Table II, a feeding ratio inside the well with no dot emission (this review's inference). No conclusion uses it; state the calculation or drop it.
- A-11: Ref. [15] reports multiphoton emission from capture out of the barrier.
- B-04: Table II uncertainties are much smaller than the differences between the two analyses.
- C-02: the 2.6 meV of p. 4 is a separation of emission peaks; do not call it the Zeeman splitting.
- D-03 (supported as effective model times): the error bars of Fig. 8f are fit errors. Give the correlation with ΔZ, which differs between the two analyses.
- D-05: energy-dependent spin relaxation is one of several explanations for the σ- misfit.
- D-06: the reduced-mass range of Ref. [31] could not be checked.
- D-07: l0 is 22-29 nm in Table III, not 22-38 nm.
- D-08: l0 from a model without Coulomb interaction does not isolate lateral localization.
- D-11: three samples cannot attribute E0 to thickness.
- D-12: E1 rises again above about 5 T in two series.
- E-01 (supported within the scope the paper states): the title and the abstract's second sentence sound wider than the field data, which resolve the well only.
- E-03: the "largely unexplored" statement was not searched exhaustively.
- Labels: the Fig. 2 panel letters in the text and the Fig. 7 caption's line styles do not match the figures.
- Ref. [59] has a published erratum, Phys. Rev. Lett. 99, 179901 (2007).

## 6. References

Refs. [1], [2], [3] and [26] support their uses. Ref. [15] supports them in part: it reports fast (about 90 ps) capture, multiphoton emission from barrier capture and a dot decay rate of about 1 ns^-1. Refs. [30], [53] and [55] support in part. Refs. [22], [31] and [43] could not be judged: the cited numbers are not in the abstracts, or the source was not opened.

## 7. Methods

Sound: dense field series, one optical path for both polarizations, convolution with a measured response, explicit model. Gaps: excitation power and density not given; polarization analysis and intensity matching not described; response width not stated; energy grid and free parameters not listed; one sample per structure; no data or code statement.

## 8. What would settle the open questions

1. (Resolves I-1 and I-2) A table of ΔZ from time-resolved and steady-state fits, with fits that reproduce both 9 T peak positions; steady-state predictions with fixed time-resolved parameters.
2. Correlation of τs with ΔZ and its sensitivity to the response function; polarized resonant or quasi-resonant excitation.
3. QD rise-time analysis, or a reference well without nanoholes.
4. Excitation-power and temperature series.
5. Release of spectra, maps, response function and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: downhill relaxation through localized states | established |
| B-03: model reproduces zero-field evolution | established |
| D-01: two-branch model accounts for polarized dynamics | established |
| D-02: g-factors between -1.07 and -1.56 | established in part |
| D-03: spin-flip times 0.2-0.6 ns | established, as effective model times |
| D-04: steady-state spectra reproduced with constrained parameters | established in part |
| E-01: capture dynamics of the well-dot system | established, through the well reservoir |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dot areal density | 1 | Contradicted | Cosmetic | High |
| A-02 | QW emission maxima | 1 | Partially Supported | Cosmetic | High |
| A-03 | QD bands and intensity ratio | 1 | Supported | none | High |
| A-04 | QW linewidths | 1 | Supported | none | High |
| A-05 | Literature linewidth in GaSb wells | 1 | Cannot Evaluate | Minor | Low |
| A-06 | GaAs well linewidth benchmark | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Delayed QD response | 1 | Supported | none | High |
| A-08 | Slow-transfer regime | 2 | Partially Supported | Minor | Medium |
| A-09 | Transfer time of about 400 ps | 2 | Unsupported | Major | High |
| A-10 | Comparison with the QD lifetime | 1 | Unsupported | Minor | Medium |
| A-11 | Secondary capture and multiphoton emission | 2 | Partially Supported | Minor | High |
| A-12 | 96 % direct relaxation | 2 | Unsupported | Minor | High |
| B-01 | Energy dependence of decay at 0 T | 1 | Supported | none | High |
| B-02 | Downhill relaxation through localized states | 2 | Supported | none | Medium |
| B-03 | Zero-field model reproduces the data | 2 | Supported | none | Medium |
| B-04 | Fit uncertainties of Table II | 2 | Partially Supported | Minor | High |
| C-01 | Polarization imbalance at 9 T | 1 | Supported | none | High |
| C-02 | Diamagnetic shift and Zeeman splitting of the line | 2 | Partially Supported | Minor | High |
| C-03 | Faster σ- decay | 1 | Supported | none | High |
| C-04 | Degree of circular polarization map | 1 | Supported | none | High |
| D-01 | Extended model and polarized dynamics | 2 | Supported | none | Medium |
| D-02 | Effective exciton g-factors | 2 | Partially Supported | Major | High |
| D-03 | Spin-flip times | 2 | Supported | none | Medium |
| D-04 | Steady-state reproduction across structures | 2 | Partially Supported | Major | High |
| D-05 | Persistence of low-energy σ- emission | 2 | Partially Supported | Minor | Medium |
| D-06 | Reduced mass | 2 | Cannot Evaluate | Minor | Low |
| D-07 | Range of confinement lengths | 2 | Partially Supported | Minor | High |
| D-08 | Comparable lateral localization | 2 | Unsupported | Minor | Medium |
| D-09 | Zero-field Urbach energies | 1 | Supported | none | High |
| D-10 | Field dependence of E0 | 1 | Supported | none | High |
| D-11 | Smallest E0 in Sample A | 2 | Unsupported | Minor | Medium |
| D-12 | Field reduces E1 by hindering transfer | 2 | Partially Supported | Minor | High |
| D-13 | Possible Γ-L contribution | 2 | Supported | none | Medium |
| E-01 | Scope: capture dynamics of the well-dot system | 2 | Supported | none | Medium |
| E-02 | The well as intermediate reservoir | 2 | Supported | none | Medium |
| E-03 | Relaxation dynamics largely unexplored | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Michl et al., Strain-free GaSb quantum dots as single-photon sources in the telecom S-band, Advanced Quantum Technologies 6, 2300180 (2023) | full_text | confirmed |
| C-002 | Masson et al., Engineering nanohole-etched quantum dots for telecom-band single-photon generation, ACS Nano (2026) | full_text | confirmed |
| C-003 | Oueslati, Benoit, Zouaghi, Resonant Raman scattering on localized states due to disorder in GaAs1-xPx alloys, Phys. Rev. B 37, 3037 (1988) | abstract | confirmed |
| C-004 | Giugno et al., Variation of the wave-function localization on the monolayer scale in GaSb quantum wells probed by magnetoluminescence, Phys. Rev. B 52, R11591 (1995) | abstract | confirmed |
| C-005 | Ferrini et al., Optical study of Al0.4Ga0.6Sb/GaSb single quantum wells, Phys. Rev. B 59, 15395 (1999) | abstract | confirmed |
| C-006 | Llorens et al., Topology driven g-factor tuning in type-II quantum dots, Phys. Rev. Applied 11, 044011 (2019) | full_text | confirmed |
| C-007 | Leguay et al., Unveiling the electronic structure of GaSb/AlGaSb quantum dots emitting in the third telecom window, Materials for Quantum Technology 4, 015401 (2024) | full_text | confirmed |
| C-008 | Chellu et al., Highly uniform GaSb quantum dots with indirect-direct bandgap crossover at telecom range, APL Materials 9, 051116 (2021) | full_text | corrected |
| C-009 | Ubyivovk et al., Spectroscopy of high-energy excitonic states in ultra-thick GaAs quantum wells with a perfect crystal structure, J. Lumin. 102-103, 751 (2003) | metadata | unverified |
| C-010 | Nash et al., Diamagnetism as a probe of exciton localization in quantum wells, Phys. Rev. B 39, 10943 (1989) | abstract | confirmed |
| C-011 | Snelling et al., Exciton, heavy-hole, and electron g factors in type-I GaAs/AlxGa1-xAs quantum wells, Phys. Rev. B 45, 3922 (1992) | abstract | confirmed |
| C-012 | Jacobson et al., Increasing laser excitation power induces large blue shift of the photoluminescence peak of quantum wells in gallium nitride, Technical Physics Letters 31, 573 (2005) | abstract | confirmed |
| C-013 | Joint Committee for Guides in Metrology, Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | abstract | confirmed |
| C-014 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) | abstract | confirmed |
| C-015 | Pryor and Flatté, Erratum: Landé g factors and orbital momentum quenching in semiconductor quantum dots, Phys. Rev. Lett. 99, 179901 (2007) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [22], [26], [31], [30], [53] and the g-factor benchmark were read as abstracts only; Ref. [43] was not opened. Refs. [1], [2], [3] and [55] were read as arXiv preprints, not the published versions.
- Ref. [15] was read through a fetch sub-agent that quoted passages from PubMed Central; its supporting information was not opened.
- Values were read from the figures' vector coordinates or from rendered panels; raw data are not available.
- No GaSb-well exciton g-factor was found for comparison; the search was short.
- The exciton-size estimate under D-08 uses recalled constants.
- Most background references were checked for existence only.
