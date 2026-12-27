# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (i) direct pyrocurrent measurement and its separation from non-pyroelectric current; (ii) thermal cycling by mechanical contact switching; (iii) transient thermal simulation; (iv) MEMS fabrication. Ad hoc items written for (i)–(iii). C-PROCESSING applies (amplitude extraction, subtraction). No user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported values carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Π, currents |
| P-3 | Is instrument calibration (current, temperature) described? | C-UNCERTAINTY | setup |
| P-4 | Is there a comparison in which the pyroelectric signal should be absent? | C-CONTROLS | Fig. 4a,b |
| P-5 | Are ordinary alternatives (piezo, electrostatic, contact) tested by measurement? | C-CONTROLS | Fig. 4 |
| P-6 | Is each processing step from trace to amplitude to pyro current described? | C-PROCESSING | Fig. 4b,c |
| P-7 | Does the result survive reasonable changes of the correction factor? | C-PROCESSING | Fig. 4c |
| P-8 | Do headline claims have independent lines of evidence? | C-EVIDENCE | thermal limit |
| P-9 | Do abstract and conclusions match specific results at the same scope? | C-EVIDENCE | abstract, Fig. 1 |
| P-10 | Do values agree between text, figures and captions, and can they be recomputed? | C-CONSISTENCY | p.3–4 |
| P-11 | Are numbers of devices and repeats stated? | C-STATISTICS | whole paper |
| P-12 | Is the pyroelectric current separated from non-pyroelectric current by its phase relative to the temperature wave? Benchmark C-013 (Garn and Sharp 1982, abstract). | ad hoc | Fig. 4 |
| P-13 | Is electrical power or energy into a stated load reported for a "harvesting" claim? Benchmark C-014 (Sebald et al. 2009, abstract, which discusses output power); the need for a load measurement is unverified judgement. | ad hoc | abstract, conclusions |
| P-14 | Is the temperature of the active film measured or bounded during cycling? Unverified judgement. | ad hoc | Eq. (2)–(3), Fig. 4 |
| P-15 | Is contact (duration, stroke, gap, resonance) characterised at each frequency? Unverified judgement. | ad hoc | Fig. 4c |
| P-16 | Is the simulation specified and compared quantitatively with data? Unverified judgement. | ad hoc | Fig. 4d |

No core card was dropped.

## Part B: Reference triage

The paper prints no DOIs. Records were looked up by DOI in this run (the identifiers were supplied by the reviewer and checked with `verify_citations.py`, Crossref and OpenAlex).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Dhawan 2020 | source of the ΔT² scaling | Intro | matches | none found | low |
| [2] Lheritier 2022 | background; Fig. 1 points | Intro, Fig. 1 | matches | none found | high (Fig. 1) |
| [5] Ravindran 2011 | passive systems; Fig. 1 | Intro, Fig. 1 | matches | none found | high |
| [6] Saito 2014 | passive systems; Fig. 1 | Intro, Fig. 1 | matches | none found | high |
| [7] Cha 2013 | driven systems; Fig. 1 | Intro, Fig. 1 | matches | none found | high |
| [8] Zou 2024 | driven systems; Fig. 1 | Intro, Fig. 1 | matches | none found | high |
| [9] Pandya 2017 | method of Π | p.2 | matches | none found | medium |
| [10] Usami 2025 (APL) | method of Π | p.2 | matches | none found | medium |
| [11] Usami 2025 (JJAP) | method of Π | p.2 | matches | none found | medium |
| [12] Usami 2026 (JJAP) | dielectric contribution | p.3 | matches | none found | medium |

Background, low priority: [3] Xue 2017 and [4] Hunter 2012 (records match).

Incomplete citations: none. Relevant uncited work: none named with enough certainty to fault the paper.
