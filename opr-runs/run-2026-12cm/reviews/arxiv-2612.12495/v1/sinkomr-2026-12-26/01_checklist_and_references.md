# Checklist and references

## Part A: Checklist

Techniques that matter to the headline: optical particle and droplet tracking (items written), reflection interferometry of thin lenses (items written), light-driven Marangoni actuation (items written), fluorescence detection of thin oil (covered by core cards).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and the analysis reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Are measured quantities given with calibration and uncertainty? | C-UNCERTAINTY | Sec. II, Fig. 2, SI I |
| P-3 | Is there a control for the light acting without the raft, and a laser-off baseline? | C-CONTROLS | Figs. 1-3 |
| P-4 | Are smoothing, sampling and fitting choices stated and consistent? | C-PROCESSING | Sec. II, SI |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do numbers, figures and text agree and recompute? | C-CONSISTENCY | whole paper |
| P-7 | Are event numbers, selection and independence stated, and correlations tested? | C-STATISTICS | Sec. II, Fig. S2 |
| P-8 | Does the fringe-order condition include the reflection phase shift appropriate to the index sequence? | ad hoc (unverified judgement: derived here from Fresnel coefficients) | SI I |
| P-9 | Is the assumption of a constant contact angle checked against the fringes during motion? | ad hoc; benchmark C-002 (the same lens geometry analysed from fringes) | Sec. III |
| P-10 | Is the thermal Marangoni speed estimate consistent with its stated prefactor and dγ/dT? | ad hoc; benchmark C-003 | Sec. III |
| P-11 | Is the passive object's motion separated from direct optical heating of it? | ad hoc; benchmark C-002 (laser-heating test with a non-self-propelling particle) | Figs. 1-3 |
| P-12 | Is speed correlation supported by direction-resolved analysis and a null? | ad hoc (unverified judgement) | Fig. S2 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record checks: all 28 references were looked up by DOI or arXiv identifier (identifiers found by me; the paper gives none except ref. 20) with `verify_citations.py`; all resolve to records matching the cited first author, year and title.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 20 | basis of preparation and mechanism | Intro, Sec. II | matches | none found | high |
| 11 | source of profile law, mechanism, Marangoni estimate | Intro, Sec. III | matches | none found | high |
| 23 | source of the heating estimate (and speed scaling) | Sec. II, III | matches | none found | high |
| 19 | prior coupled active-passive motion | Intro | matches | Crossref lists a correction on this record (dated 2024); its content was not read; the paper uses the work as background only | low |
| 3 | illumination method | Sec. II | matches | none found | low |
| 21, 22 | "above the critical micellar concentration" | Sec. II | match | none found | low |

Background, low priority, all matching with no notice found: 1, 2, 4-10, 12-18, 24-28.

Incomplete or placeholder citations: none. Uncited relevant work: none named.
