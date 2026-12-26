# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: KID phonon-mediated light detection; scintillator pulse-height spectroscopy; microwave multiplexed readout; Geant4 background simulation. Ad hoc items written for the first three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties that include calibration and fit choices? | C-UNCERTAINTY | Tables I–III |
| P-3 | Is calibration described, and is its result given? | C-UNCERTAINTY | Sec. IV |
| P-4 | Are there controls or nulls (background runs, no-light channel)? | C-CONTROLS | Secs. IV, V |
| P-5 | Are processing steps (filter, subtraction, fit range) stated, and do results survive reasonable changes? | C-PROCESSING | Figs. 3, 6 |
| P-6 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE | Sec. VI |
| P-7 | Do headline claims rest on more than one kind of measurement? | C-EVIDENCE | Secs. IV, V |
| P-8 | Do values agree across text, figures and tables, and recompute? | C-CONSISTENCY | whole paper |
| P-9 | How many independent devices and runs stand behind each result? | C-STATISTICS | Secs. IV, V |
| P-10 | Is a KID phase-amplitude comparison between devices or pulse shapes corrected for responsivity and pulse shape before it is read as a light yield? Benchmark: LED or source calibration of each detector, as described for BULLKID devices (D. Delicato et al., arXiv:2308.14399; G. Del Castello, arXiv:2602.20369). | ad hoc | Sec. IV |
| P-11 | Is the photopeak fit robust against the Compton continuum and the fit window? Benchmark: unverified judgement (standard gamma spectroscopy practice). | ad hoc | Figs. 3, 6 |
| P-12 | Is a decay time separated from the detector response, with the response measured and shorter or well known on that time scale? Benchmark: unverified judgement. | ad hoc | Table II |
| P-13 | Does a multiplexing demonstration report noise or crosstalk per channel and the performance of all channels? Benchmark: unverified judgement. | ad hoc | Sec. V |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [7] sensitivity projection, arXiv:2601.13766 | source of the 10⁻⁴³ cm² figure (implied) | Intro | matches | high |
| [11] Lari et al., IEEE TAS 2026 | sole support for crystal choice, γ and neutron factors, 1.5 mrad noise | Secs. I–IV | not checked (no identifier; not reachable) | high |
| [16] Ardila-Perez et al., JINST 21 C05026 | 750–950 MHz bandwidth | Sec. V | not checked (no identifier; host blocked) | medium |
| [12] CALDER, arXiv:2104.06850 | light-detector concept | Sec. II | located by title | medium |
| [14] LANTERN, arXiv:2602.20369 | LED calibration method | Sec. IV | located by title | medium |
| [4] BULLKID surface spectrum, arXiv:2308.14399 | demonstrated threshold | Intro | located by title | medium |
| [2] Cruciani et al. 2022 | detector concept | Intro | matches | low |
| [10] Mei and Hime 2006, arXiv:astro-ph/0512125 | muon flux | Intro | matches | low |

Other background references, low priority: [1], [3], [6], [8] (not checked: no identifier in the paper), [5], [9], [13] (match), [15] (not checked). No notice was seen on any record looked up.

- **Incomplete or placeholder citations:** none in the text. The "Index Terms" line is template text.
- **Relevant work not cited:** M. Kole et al., "Low-temperature Performance of Gd3(Ga,Al)5O12:Ce Scintillators", arXiv:2508.13844: measures GAGG:Ce decay time and light yield down to 15 mK, a direct comparison for Table II.
