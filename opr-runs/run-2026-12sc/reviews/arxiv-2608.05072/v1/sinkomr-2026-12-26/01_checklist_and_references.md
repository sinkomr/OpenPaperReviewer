# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: microwave S21 resonator sweeps, blackbody optical load sweeps, NEP measurement, Qi fitting, LED mapping. Ad hoc items are written for NEP/optical efficiency and for yield.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured values carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Figs. 6–8 |
| P-3 | Is the optical power calibration described? | C-UNCERTAINTY | Sec. 4.2 |
| P-4 | Is there a control or null (dark resonator, blanked horn)? | C-CONTROLS | Sec. 4.2 |
| P-5 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | Secs. 5, 6 |
| P-6 | Is every processing and fitting step described? | C-PROCESSING | Figs. 7, 8 |
| P-7 | Does each conclusion match a result, with the same scope? | C-EVIDENCE | abstract, Sec. 6 |
| P-8 | Do any values lie beyond established limits? | C-EVIDENCE | Fig. 7 |
| P-9 | Are values the same everywhere they appear? | C-CONSISTENCY | yield, counts |
| P-10 | Do figures show what the text says, with readable axes? | C-CONSISTENCY | Figs. 5–8 |
| P-11 | Is the number of independent units stated, and how examples were chosen? | C-STATISTICS | Figs. 6–8 |
| P-12 | Is optical efficiency obtained by fitting NEP against power with photon, recombination and constant terms, with stray-light check? | ad hoc (Hubmayr et al., arXiv:1406.4010, C-004) | Fig. 7 |
| P-13 | Is the yield stated with its designed-resonator denominator and its treatment of dead lines? | ad hoc (AMKID yield definitions, Reyes et al., arXiv:2512.14905, C-008) | Sec. 4.1 |
| P-14 | Is the noise separated into photon, TLS and amplifier terms in the band used for science? | ad hoc (Hubmayr et al., C-004) | Fig. 7 |

No core card was dropped. Independence of separate measurements (duplicate panels) is included under P-10.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 | source of the 70 pW loading and site transmission | Sec. 1, 4.2 | matches (read as arXiv:2107.10364v3) | none found | high |
| 11 | science case for 850 GHz | Sec. 1.1 | matches (arXiv:2208.10634) | none found | medium |
| 13 | design, two-octave prior work | Secs. 1.2, 2, 5 | matches (10.1117/12.3020419) | none found | high |
| 16 | prior two-octave results | Secs. 1.2, 5 | matches (10.1109/tasc.2024.3518461) | none found | high |
| 24 | basis of the multilayer process | Sec. 3 | matches (10.1063/1.4804286) | none found | medium |
| 26 | LED mapping; frequency offset | Secs. 4.1, 4.2 | mismatch: cited as "SPIE 2026, Paper 14156-99", the same number as Refs. 18 and 20; an arXiv copy (2611.35296) has the same title | none found | high |
| 14 | prior development (thesis) | Secs. 1.2, 5 | not checked (repository host not reachable) | none seen | medium |
| 15 | two-octave readout | Secs. 1.2, 2.3 | not checked | none seen | medium |

Background, low priority: 1–7, 9, 10, 12, 17–23, 25, 27–29. Records found by Crossref title search for 1, 2, 4, 5, 6, 10, 12, 17, 19, 21, 24, 25, 27, 29; the others were not checked. Refs. 18, 20 and 26 carry the same paper number.

**Incomplete citations:** no placeholders.

**Relevant work not cited:** Hubmayr et al. 2015 (Appl. Phys. Lett. 106, 073505), photon-noise-limited TiN/Ti/TiN MKIDs from the same fabrication group with a fitted optical efficiency; a reader would expect it where the efficiency method is used. Reyes et al. (AMKID, arXiv:2512.14905), the existing large 850 GHz KID camera, where the detector-count records are claimed.
