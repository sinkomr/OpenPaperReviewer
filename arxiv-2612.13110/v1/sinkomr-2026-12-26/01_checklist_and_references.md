# 01 Checklist and reference triage

## Part A: Checklist

Techniques: split C-V, Hall effect, DC transfer measurements, wafer-level statistics, mobility estimation models. Ad hoc items were written for split C-V, Hall effect and back-gate analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data available and the analysis described well enough to repeat, including the 2 K extrapolation? | C-AVAILABILITY | all |
| P-2 | Do mobilities carry uncertainties that include calibration, corrections and V_TH alignment? | C-UNCERTAINTY | Figs. 3 to 9 |
| P-3 | Is there a comparison that separates method effects from device or die effects? | C-CONTROLS | Secs. IV |
| P-4 | Are alignment shifts and fit choices disclosed and shown not to create the agreement? | C-PROCESSING | p. 3, Fig. 6 |
| P-5 | Does each conclusion match a result of the same scope (temperature, bias, density, device)? | C-EVIDENCE | abstract, Sec. VI |
| P-6 | Do values, temperatures, legends and units agree between text, captions and figures? | C-CONSISTENCY | all |
| P-7 | Is the number of dies behind each die-level result stated, and is agreement judged against die spread? | C-STATISTICS | Figs. 5 to 9 |
| P-8 | Is split C-V checked for frequency dispersion or channel RC at the temperatures where it is used (benchmark C-001)? | ad hoc | Fig. 1d |
| P-9 | Are contact and series resistance checked at the temperatures used? | ad hoc (unverified judgement) | Fig. 1c |
| P-10 | Is the Hall scattering factor, or two-channel Hall analysis, addressed (benchmark C-006)? | ad hoc | Figs. 5a, 7a |
| P-11 | Is the effective-field comparison within the regime where the cited E_eff model holds (benchmark C-009)? | ad hoc | Fig. 7 |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py`: 38 match; 5 have no identifier ([9], [12], [28], [30], [43]); [36], [38], [39] were not found only because line breaks removed hyphens from the printed DOIs in the text extraction. No notices were reported. [38] and [39] have the same title and DOI (one duplicates the other). [29] is printed with an empty title. [12] is a manuscript in preparation.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [16] Zhu 2004 | support for the gap this work fills; Hall deviation at 300 K | p. 2 | matches | high |
| [24] Elbaz 2023 | Hall method; earlier comparison | pp. 2, 3 | matches | high |
| [26] Toriumi 2006 | Hall deviation at 300 K | p. 2 | matches | high |
| [18] Elbaz 2025 | benchmark data, TCAD support, interpretation | pp. 4, 6, 8 | matches | high |
| [40] Cardoso Paz 2021 | benchmark data | p. 8 | matches | high |
| [34] Nier 2014 | basis of E_eff | p. 5 | matches | medium |
| [45] Neyens 2024 | size of linear-approximation error | p. 7 | matches | medium |
| [32] Bohuslavskyi 2019 | STS limited by disorder | p. 4 | matches | medium |
| [33] Casse 2020 | intersubband-scattering signature | p. 4 | matches | medium |
| [14], [15], [25], [31], [42], [44], [46] | method context | pp. 1, 2, 4, 7, 8 | match | medium, not leaned on by a finding |

Background, low priority: [1] to [13], [17], [19] to [23], [27] to [30], [35] to [39], [41], [43].

Incomplete citations: [29] (title missing). Uncited relevant work: Chen et al., JJAP 64, 03SP29 (2025) (C-001) compares split C-V with Hall effect on Hall-bar Si MOSFETs from 300 K to 4 K and reports cryogenic frequency dispersion in conventional split C-V.
