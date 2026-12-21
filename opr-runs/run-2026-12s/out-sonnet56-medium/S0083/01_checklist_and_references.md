# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: CONTROLS 2 (blinding, randomization; does not apply to this device physics study).

Techniques: (T1) on-chip photoconductive sampling of photocurrent; (T2) spatial and bias dependence of photocurrent as a mechanism test; (T3) transient reflectance pump-probe; (T4) metal/2D contacts. Ad hoc items are written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available in checkable form? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, with their origin stated? | C-UNCERTAINTY | Figs. 1, 4c |
| P-3 | Are uncertainties and baselines carried into derived bandwidths? | C-UNCERTAINTY | Fig. 1c |
| P-4 | Is there a control where the claimed effect should be absent? | C-CONTROLS | Fig. 2b |
| P-5 | Is each ordinary alternative to super-diffusion tested by measurement? | C-CONTROLS | Figs. 2, 3 |
| P-6 | Is every processing step (deconvolution, baseline, FFT, fits) described? | C-PROCESSING | Figs. 1, 3, 4 |
| P-7 | Do features survive reasonable fit and window choices? | C-PROCESSING | Figs. 1c, 3 |
| P-8 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | mechanism, bottleneck |
| P-9 | Are independent methods agreeing on each headline claim? | C-EVIDENCE | Fig. 4 |
| P-10 | Do abstract and conclusions stay within the results? | C-EVIDENCE | abstract, discussion |
| P-11 | Are values within established limits or consistent with prior values? | C-EVIDENCE | mobility, cooling and phonon times |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | 44.6 vs 48.5 ps; contacts |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | 3-dB bandwidths |
| P-14 | Do figures show what the text says (labels, panels, legends)? | C-CONSISTENCY | Figs. 2-4 |
| P-15 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 1b, 2b, 2c |
| P-16 | Is the number of independent devices stated? | C-STATISTICS | all |
| P-17 | Does the scatter fit the quoted uncertainties? | C-STATISTICS | Figs. 3e, 4c |
| P-18 | Are analysis choices (examples shown, fit ranges) disclosed? | C-STATISTICS | all |
| P-19 | Is the instrument impulse response of the sampling circuit measured and compared with the shortest reported times? | ad hoc T1; benchmark: time-resolved photocurrent analysis of Massicotte et al. (C-006) | Figs. 1, 2 |
| P-20 | Is the photocurrent decay separated from carrier recombination and trapping lifetime (for example by recombination-limited controls)? | ad hoc T1/T2; benchmark: Wang et al. (C-005) | Figs. 1-3 |
| P-21 | Is a claim of fast diffusion backed by a measured length or diffusivity? | ad hoc T2; benchmark: spatiotemporal imaging of Block et al. (C-010) | mechanism |
| P-22 | Are the carrier cooling time and the claimed hot-carrier lifetime reconciled? | ad hoc T3; benchmark: Nie et al. (C-008) | Fig. 4 |
| P-23 | Is the assignment of each pump-probe decay component to a physical process tested? | ad hoc T3; benchmark: Shi et al. (C-009) | Fig. 4 |
| P-24 | Are Ohmic contacts shown by I-V or contact-resistance data? | ad hoc T4; benchmark: unverified judgement, informed by Liu et al. (C-003) | Fig. 2, methods |

## Part B: Reference triage

Records were checked against Crossref in this run (`verify_citations.py` for 27 references with a DOI, plus title and page searches for 14, 21, 28). No retraction or correction notice was reported for any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 5, 6 | source of mobility range, phonon gap | intro, results, discussion | match | high |
| 7, 8 | response times of TMDC detectors | intro | match | high |
| 10 | Schottky nanosecond tails | results | match | medium |
| 12 | Ohmic interfaces by thermal evaporation; low-frequency transients | intro, results | match | high |
| 13 | super-diffusion in TMDCs | intro | match | medium |
| 14 | main support for super-diffusion mechanism | results (many places), discussion | **not found**: no such title; Nature Nanotechnology 16, 630-643 is an unrelated article | high |
| 15 | limits of optical probes | intro | match | high |
| 16 | drift decoupling | intro, results | match | medium |
| 17, 18 | RC limits; LT-GaAs lifetime | intro, results | match | medium |
| 20 | contacts and on-chip sampling | intro | match | high |
| 21 | diffusivity of hot carriers | results | **not found**: Nature Materials 19, 170-175 is an unrelated article; a Nature Physics 16, 171-176 paper by Sung on perovskites exists | high |
| 23 | Klemens decay | results | match | medium (theory basis) |
| 24 | hot-phonon effect | results | **mismatch**: title as found is "Hot phonons in high-field transport" | medium |
| 25 | e-ph thermalization | results | **mismatch**: title as found is "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2" | high |
| 26 | optical relaxation kinetics | results | match | medium |
| 27 | phonon re-absorption | results | match | medium |
| 28 | MoSe2 faster cooling | results | **not found**: ACS Photonics 5, 3107-3115 is an unrelated graphene article | high |
| 9, 11 | PTE precedents | intro, discussion | match | medium |
| 1, 2, 3, 4, 19, 22, 29, 30 | background | various | match, except that the title of 22 reads "femtosecond ... carrier heating" in the record, and 19 ends "and applications" | low |

Placeholders or missing entries: none. Figure citations without a figure: "Fig. 4a" for the dispersion, "Fig. 4d".

Relevant work not cited: none named beyond what the reference list already contains.
