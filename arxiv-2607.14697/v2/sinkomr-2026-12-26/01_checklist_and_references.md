# Checklist and reference triage

## Part A: Checklist
Techniques: scanning SQUID microscopy (SSM), field-profile fitting, Biot-Savart current inversion, zero-field-cooling tests of spontaneous defects. Ad hoc items are written for all four. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available and identified? | C-AVAILABILITY | Data availability |
| P-2 | Is the analysis code or an equivalent description available? | C-AVAILABILITY | Notebooks, Methods |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | p.4-7 |
| P-5 | Do figures show what the text says, with usable scales? | C-CONSISTENCY | Figs. 3-7 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 3-6 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 3(c), 5(b) |
| P-8 | Were selection and expectation effects guarded against? | C-CONTROLS | Figs. 4-6 |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS | p.5-9 |
| P-10 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | abstract |
| P-11 | Is there a second, independent line of evidence? | C-EVIDENCE | abstract |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. IV |
| P-13 | Are values beyond established limits acknowledged and tested? | C-EVIDENCE | lambda of several um |
| P-14 | Is every processing step described? | C-PROCESSING | maps, inversion, fits |
| P-15 | Are unprocessed data available? | C-PROCESSING | Zenodo |
| P-16 | Do features survive reasonable processing choices? | C-PROCESSING | inversion, fits |
| P-17 | Are numbers of cool-downs, areas and vortices stated? | C-STATISTICS | Figs. 4-6 |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS | lambda |
| P-19 | Are image and area selection rules disclosed? | C-STATISTICS | p.6 |
| P-20 | Is the scatter consistent with the measurement? | C-STATISTICS | profiles |
| P-21 | Are uncertainties stated for headline quantities? | C-UNCERTAINTY | lambda, z, H |
| P-22 | Are model and calibration uncertainties propagated? | C-UNCERTAINTY | lambda |
| P-23 | Is each instrument calibration described? | C-UNCERTAINTY | field, flux, z |
| P-24 | Is the residual field and its uniformity measured over the scanned area? | ad hoc: zero-field tests (benchmark C-001, which maps fluxoid occupation against applied flux) | p.3 |
| P-25 | Is only the sum z + lambda recognised as what the profile fixes, with z calibrated for each scan? | ad hoc: SSM (from the paper's Eq. (1)) | Appendices A-B |
| P-26 | Are resolution claims compatible with loop size and height? | ad hoc: SSM (benchmark C-011) | p.5 |
| P-27 | Is the inversion tested against noise and pickup-loop convolution? | ad hoc: inversion (unverified judgement) | Figs. 5(c,d) |
| P-28 | Are polarity and position statistics, and dependence on field or cooling rate, measured over repeated cool-downs? | ad hoc: spontaneous defects (benchmark C-001, C-003) | Sec. III C |

## Part B: Reference triage
| Ref | Role | Record check | Priority |
|---|---|---|---|
| [10] Kirtley 2003 | prior spontaneous fluxoids | matches | medium |
| [11] Maniv 2003 | cooling rates, comparison | matches | medium |
| [12] Monaco 2006 | cooling rates, comparison | matches | low |
| [13] Golubchik 2010 | prior work | matches | medium |
| [20] Carmi 2000 | E_J definition, loop | matches | medium |
| [22] Monaco 2009 | analogy to many-junction loop | matches | medium |
| [23], [24] cold-atom quenches | cited for cooling rates in K/s | not checked (titles in the list are cold-atom experiments) | low |
| [34], [35] percolation, SNS arrays | loop formation | matches | medium |
| [36] Uchino 2020 | material | matches | medium |
| [37] Teramachi 2023 | Hc1, Hc2, lambda(0) | matches | high |
| [38] Nakaaki 2025 (doi:10.1063/5.0293448) | material properties, mechanism | matches (Crossref title, volume, article number) | high |
| [47] Morooka 1999 | 2.5 um resolution | matches | medium |
| [57] Carneiro and Brandt 2000 | London model | matches | medium |
| [59] Polturak 2019 (doi:10.1007/s10909-019-02220-8) | pinning near Tc | matches | low |
| [67] Zenodo data | data and code | record opened at zenodo.org/records/22051703 | high |

Other references ([1]-[9], [14]-[19], [21], [25]-[33], [39]-[46], [48]-[56], [58], [60]-[66]): background or method, low priority, not checked.

- Placeholder citations: the URL in [39] is incomplete (http://link.aps.org/supplementa/); [22] is typeset "[22[".
- Relevant uncited work: none named.
