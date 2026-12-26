# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: heterodyne SIS spectroscopy and hot/cold calibration; dish-antenna (plate) conversion search; template fit and upper-limit statistics; EM beam simulation. Ad hoc items are written for the first three. Ad hoc benchmark sources: Caputo et al., Phys. Rev. D 104, 095029 [C-001]; Horns et al., JCAP 2013 [C-002].

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are headline quantities given with uncertainties and their evaluation? | C-UNCERTAINTY | Table 1, Sect. 4 |
| P-3 | Are uncertainties and model assumptions carried into χ? | C-UNCERTAINTY | Sects. 4–5 |
| P-4 | Is each calibration described (reference, time, how it enters)? | C-UNCERTAINTY | Sect. 3 |
| P-5 | Is there a null in which a signal must be absent? | C-CONTROLS | null samples |
| P-6 | Were selection and analysis protected against expectation? | C-CONTROLS | data selection |
| P-7 | Is every processing step described? | C-PROCESSING | Sect. 4 |
| P-8 | Do results survive reasonable processing choices? | C-PROCESSING | baseline, fit range |
| P-9 | Does evidence match each claim's size and are conclusions no stronger than results? | C-EVIDENCE | abstract, Sects. 5–7 |
| P-10 | Are any values beyond established limits? | C-EVIDENCE | Fig. 6 |
| P-11 | Are values and figures consistent and recomputable? | C-CONSISTENCY | whole paper |
| P-12 | Is the amount of data and exclusion rule stated; does scatter fit the noise? | C-STATISTICS | Sect. 4, Fig. 5 |
| P-13 | Is DPDM polarization treated for both random and fixed cases, given orientation and duration? | ad hoc (C-001) | Eq. (1), Sect. 4 |
| P-14 | Is the conversion power normalization consistent with dish-antenna theory? | ad hoc (C-002) | Eq. (1) |
| P-15 | Does the measured noise, loading and integration time reproduce the quoted sensitivity? | ad hoc (radiometer equation, C-001 Sect. V) | Sects. 3–6 |
| P-16 | Is the signal line shape consistent with the halo velocity distribution? | ad hoc (C-001) | Eqs. (4)–(6) |
| P-17 | Are optical losses and reflections between plate and horn accounted for? | ad hoc (unverified judgement) | Sects. 2–3 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Caputo 2021 | conversion at interfaces; Fig. 6 limits | Sect. 1, Fig. 6 | matches | none found | high |
| [4] Horns 2013 | basis of Eq. (1) | Sect. 1 | matches | none found | high |
| [7] Catena & Ullio 2010 | ρ and its uncertainty | Sects. 1, 4 | matches (name format only) | none found | high |
| [8] Vinyoles 2015 | solar comparison | Sects. 1, 5 | matches | none found | high |
| [22] An 2020 | XENON1T comparison | Sect. 5 | matches | none found | high |
| [10] Ourahou 2026 | prior direct search near 1 meV | Sect. 1 | matches | none found | high |
| [19] Adachi 2024 | analysis framework | Sects. 3–4 | matches | none found | high |
| [11] Kotaka 2023 | analysis framework | Sects. 1, 3–4 | matches | none found | medium |
| [5] Jaeckel & Knirck 2016 | photon direction | Sect. 1 | matches | none found | medium |
| [9] Knirck 2018 | prior search | Sect. 1 | matches | none found | medium |
| [12] VDI manual | amplifier noise figure | Sect. 1 | not checked (host blocked) | not checked | medium |
| [14] Nakajima 2007 | SIS noise performance | Sect. 1 | matches | none found | medium |
| [15] Hasegawa 2017 | 2SB filter scheme | Sect. 2 | matches | none found | medium |
| [16] Asayama 2015 | 2SB filter scheme | Sect. 2 | matches | none found | medium |
| [17] Keysight data sheet | frequency accuracy | Sect. 2 | not checked (host blocked) | not checked | medium |
| [23] Takeuchi 2025 | future spectrometer | Sect. 6 | matches | none found | medium |
| [1] Arias 2012 | mixing, motivation | Sect. 1 | matches | none found | medium |
| [2] Graham 2016 | inflationary production | Sect. 1 | matches | none found | low |

Background, low priority: [6], [13], [18], [20], [21], [24]–[29] (records match where an identifier was looked up; no notices found); [30] not checked (web page).

- **Incomplete citations:** the SIS mixer is cited as "T. Nakajima et al., in preparation", with no list entry.
- **Relevant work not cited:** none that the review can name with a verified source. The issue with [10] is its absence from Fig. 6, not from the list.
