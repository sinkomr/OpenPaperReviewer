# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) on-chip photoconductive (Auston) sampling of a device photocurrent; (ii) assigning a photocurrent mechanism from position and bias dependence; (iii) transient differential reflectance used to assign a lifetime to phonon processes. Ad hoc items are written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available for the main results? | C-AVAILABILITY | p. 12 |
| P-2 | Do lifetimes, bandwidths and τ values carry uncertainties with a stated origin, carried into the comparisons? | C-UNCERTAINTY | Figs. 1, 2, 4 |
| P-3 | Is the time axis, signal baseline and instrument response calibrated? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | Fig. 2b |
| P-5 | Is each ordinary alternative (circuit limit, PV at contacts, carrier recombination, heat flow) tested by a measurement? | C-CONTROLS | pp. 6-10 |
| P-6 | Are deconvolution, background subtraction, FFT and fits described well enough to repeat, and do results survive other choices? | C-PROCESSING | Figs. 1, 3, 4 |
| P-7 | Is the evidence for the tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | H7-H9 |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | all |
| P-9 | Does each abstract and discussion statement match a result in the body? | C-EVIDENCE | abstract, p. 10 |
| P-10 | Does any value or assertion exceed established limits or prior work without comment? | C-EVIDENCE | introduction |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-12 | Can derived numbers be recomputed (bandwidth from lifetime; Fig. 4c from Fig. 4a)? | C-CONSISTENCY | Figs. 1, 4 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-14 | Are panels presented as separate measurements separate data? | C-CONSISTENCY | Figs. 1-4 |
| P-15 | Is the number of devices stated, with what counts as a replicate? | C-STATISTICS | all |
| P-16 | Are analysis choices and representative traces disclosed, and does scatter match error bars? | C-STATISTICS | Figs. 2-4 |
| P-17 | Is the response of the sampling circuit (RC, transmission line, switch) characterised, and is the reported decay shown to be shorter- or longer-limited by it? Benchmark: an RC estimate as done for time-resolved photocurrent in TMD devices, Massicotte et al., Nat. Nanotechnol. 11, 42 (2016), arXiv:1507.06251 | ad hoc (i) | Methods, p. 4 |
| P-18 | Is the bandwidth defined consistently with the lifetime? For a single-pole response f(-3 dB) = 1/(2πτ) | ad hoc (i), unverified judgement: textbook relation | Fig. 1c |
| P-19 | Are contacts shown to be Ohmic by I-V or contact-resistance data? Benchmark: Allain et al., Nat. Mater. 14, 1195 (2015) | ad hoc (ii) | p. 4 |
| P-20 | Is PTE separated from PV at the contact, for example by gate dependence? Benchmark: Zhang et al., Sci. Rep. 5, 7938 (2015) | ad hoc (ii) | pp. 6-7 |
| P-21 | Is the fitted pump-probe time constant tied to a phonon process rather than to carrier or exciton recombination and traps? Benchmarks: Wang, Zhang and Rana, arXiv:1510.08563; Shi et al., ACS Nano 7, 1072 (2013) | ad hoc (iii) | Fig. 4 |
| P-22 | Is the Klemens channel shown to be blocked by comparing optical-phonon energies with twice the acoustic maximum? Benchmark: Li et al., Phys. Rev. B 87, 115418 (2013), Table II | ad hoc (iii) | p. 9 |

No core card was dropped. There are no user concerns.

## Part B: Reference triage

"Record" is from `verify_citations.py` on the DOIs (run 2026-12-22) and, for [14], [21], [28], from Crossref volume and page searches and a web search. No correction or retraction notice was reported for any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 5 | Sole-type support (with 6) for low mobility; phonon gap | pp. 2, 3, 9, 10 | matches | high |
| 6 | Same | pp. 2, 9, 10 | matches | high |
| 7 | Support for "µs-ms" response of TMD detectors | p. 2 | matches | high |
| 8 | Same | p. 2 | matches | medium |
| 12 | Support for trap-limited transients and for low-defect evaporated contacts | pp. 2, 4, 10 | matches | high |
| 14 | Main support for hot-carrier super-diffusion, Dhot ≫ Dcold | pp. 2, 4, 6, 9 | not found: no article of this title; the cited pages 631-636 of Nature Nanotechnology 16 fall inside another article (630-643) | high |
| 13 | Support for super-diffusion "within TMDCs" | p. 2 | matches | high |
| 15 | Support that optical methods cannot probe extraction | p. 2 | matches | high |
| 16 | Schottky barriers at metal contacts; evaporated Ohmic contacts | pp. 2, 4, 6 | matches | medium |
| 20 | Ohmic contact engineering | p. 3 | matches | medium |
| 21 | Hot-carrier diffusion and lifetime | pp. 3, 6, 9, 10 | not found: title not found; Nature Materials 19, 171 is a different article (170-175); Sung et al. at Nature Physics 16, 171-176 concerns perovskite films | high |
| 23 | Klemens channel | pp. 3, 9, 10 | matches | high |
| 24 | Hot-phonon bottleneck | pp. 3, 9, 10 | mismatch: title at SST 4, 1142-1150 is "Hot phonons in high-field transport" | high |
| 25 | Fast electron-phonon thermalization | p. 9 | mismatch: title is "Ultrafast carrier thermalization and cooling dynamics in few-layer MoS2" | medium |
| 26 | Pump-probe comparison method | p. 9 | matches | high |
| 27 | Phonon reabsorption sustaining carriers | p. 9 | matches | medium |
| 28 | Faster cooling in MoSe2 | p. 9 | not found: no article of this title; ACS Photonics 5, pages 3105-3112 overlap another article (3097-3106) | high |
| 9 | PTE at MoS2 contacts | p. 2 | matches | medium |
| 10 | PTE and PV; trap-assisted recombination | pp. 2, 6 | matches | medium |
| 17 | Parasitics, sampling | pp. 2, 10 | matches | low |
| 18 | LT-GaAs resolution | pp. 2, 4, 10 | matches | low |

Background, low priority: [1], [2], [3], [4], [11], [19], [29], [30] records match; [22] matches but its printed title differs ("on a sub-picosecond timescale through efficient carrier thermalization" for "on a femtosecond timescale through efficient carrier heating").

Incomplete or placeholder citations: none. Panel references to "Fig. 4a" (phonon dispersion) and "Fig. 4d" point to panels that do not exist.

Relevant work not cited:

- Wang, Zhang and Rana, "Surface recombination limited lifetimes of photoexcited carriers in few-layer transition metal dichalcogenide MoS2", arXiv:1510.08563: thickness dependence of pump-probe lifetimes with a non-phonon origin. A reader would expect it where a thickness series is assigned to phonon decay.
