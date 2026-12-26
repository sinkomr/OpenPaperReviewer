# Checklist and reference triage

## Part A: Checklist

Techniques: LED frequency-to-position mapping, resonator S21 fitting, capacitor trimming, KID noise spectroscopy. Ad hoc items are written for mapping, trimming and noise.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described well enough to repeat? | C-AVAILABILITY | Sec. 2 |
| P-2 | Do counts and values agree everywhere and recompute? | C-CONSISTENCY | Sec. 3, Figs. 5, 6 |
| P-3 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1 to 6 |
| P-4 | Is there a comparison in which the trim effect should be absent? | C-CONTROLS | Fig. 6 |
| P-5 | Are ordinary alternative causes tested by measurement? | C-CONTROLS | Sec. 3 |
| P-6 | Does each conclusion match a result? | C-EVIDENCE | Abstract, Sec. 4 |
| P-7 | Are processing steps and selections described? | C-PROCESSING | Sec. 2, 3 |
| P-8 | Is the number of independent devices stated and adequate for the generality claimed? | C-STATISTICS | Sec. 3, 4 |
| P-9 | Are exclusions disclosed? | C-STATISTICS | Fig. 6 |
| P-10 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Sec. 3 |
| P-11 | Is yield reported as usable pixels under a stated collision criterion (for example a number of linewidths)? | ad hoc, C-001 | Sec. 3 |
| P-12 | Are quality factors and noise compared before and after trimming? | ad hoc, C-001 | Sec. 3 |
| P-13 | Is the residual fractional frequency error after trimming quantified? | ad hoc, C-002 | Fig. 5 |
| P-14 | Is mapping identification checked against an independent criterion? | ad hoc, unverified judgement | Sec. 2.1, 3 |
| P-15 | Are the noise measurements made at matched temperature, loading and readout power? | ad hoc, unverified judgement | Fig. 6 |

No core-card item was dropped as inapplicable.

## Part B: Reference triage

Record checks by identifier lookup (Crossref, arXiv); refs. 2 and 3 not checked (no identifier).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 12 (Albert 2024) | basis of method; sole support for coupling claim | Sec. 1 | matches | high |
| 14 (Vavagiakis 2022) | sole support for "achieved by lithography" | Sec. 1 | matches | medium |
| 7, 8, 9, 10, 11 | support for "~1000 detectors per feed line" | Sec. 1 | match (ref. 8 differs only in preprint year) | medium |
| 19 (Gale and Shapley 1962) | basis of matching method | Sec. 2.1 | matches | medium |
| 1 (Glenn 2025) | numbers for PRIMA performance | Sec. 1 | matches | medium |
| 4, 5 | instrument description | Sec. 1 | match | medium |
| 13, 15, 16 | LED-mapper designs | Sec. 1 | match | medium |
| 17, 18 | lens coupling | Sec. 1 | match (ref. 17 under doi:10.1364/ao.510409) | low |

Background, low priority: refs. 2, 3, 6. No notice was seen on any record looked up (the lookup script reported none).

**Incomplete citations:** ref. 2 and ref. 3 lack identifiers; ref. 3's author string is garbled ("M. ï. ¿."). Cosmetic.

**Relevant work not cited:**
- Liu et al., "Superconducting micro-resonator arrays with ideal frequency spacing", 2017: post-mapping capacitor trimming with yield under a collision criterion and Q and noise before and after [C-001].
- Shu et al., Appl. Phys. Lett. 113, 082603 (2018): mapping and trimming of an aluminium array, residual scatter and yield [C-002].
