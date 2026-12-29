# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: liquid-phase TEM with beam-induced bubbles (ad hoc items written), in situ nanotube synthesis, image tracking of menisci (covered by core cards), Young–Laplace analysis (ad hoc item).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and movies retrievable? | C-AVAILABILITY 1 | data statement |
| P-2 | Are tracking and flux analysis described well enough to repeat? | C-AVAILABILITY 2 | methods |
| P-3 | Do positions, fluxes, dose rates and pressures carry uncertainties and calibration? | C-UNCERTAINTY 1–3 | Figs. 2–4, methods |
| P-4 | Is there a constant-flux or beam-off control against which flux-driven motion stands out? | C-CONTROLS 1, 3 | Figs. 2–4 |
| P-5 | Are filtering steps described and results robust to them? | C-PROCESSING 1–3 | Figs. 2–4 |
| P-6 | Does more than one independent measurement support each headline claim, and do conclusions match results? | C-EVIDENCE 1–3 | abstract, conclusion |
| P-7 | Are values beyond established limits (pressure, contact angle) accounted for? | C-EVIDENCE 4 | p. 6, S2 |
| P-8 | Do text, captions, figures and numbers agree, and can derived numbers be recomputed? | C-CONSISTENCY 1–3 | whole paper |
| P-9 | How many bubbles were studied, how were they chosen, and were effects repeated? | C-STATISTICS 1, 3 | Figs. 2–4 |
| P-10 | Is bubble nucleation by the beam shown against a pre-exposure image of a filled tube? | ad hoc (Grogan et al. 2014, doi:10.1021/nl404169a, abstract) | p. 4 |
| P-11 | Are radiolysis and heating both estimated at the applied dose rate and cell geometry? | ad hoc (Schneider et al. 2014, doi:10.1021/jp507400n, abstract; Fritsch et al. 2021, doi:10.1039/d0na01027h) | methods, S2 |
| P-12 | Is the Young–Laplace balance closed with a measured or bounded contact angle and a gas source able to supply the pressure? | ad hoc (unverified judgement: no benchmark opened) | p. 6, S2 |

C-STATISTICS items 2 and 4 are dropped: the paper uses no significance tests. C-CONSISTENCY item 4 applies and no repeated data were seen.

## Part B: Reference triage

Record checks were run with verify_citations.py on 2026-12-26; DOIs broken by line wrapping (refs 11, 14, 18, 35) were repaired by hand and then matched. Refs 8, 9, 14 and 25 and others carry no notice in the returned records. Refs 22 (NIST database DOI) and 26 were not flagged with notices; ref 22's DOI has no Crossref record (not checked).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 19 Grogan 2014 | basis: beam-induced bubbles, radiolysis, delay | pp. 3–5, 8 | matches | high |
| 16 Pu 2020 | co-support for bubble mechanism | p. 4 | matches | medium |
| 23 Fritsch 2021 | basis of dose-rate formula | p. 3 | matches | medium |
| 30 Berg 2013 | definition of Haines jump | p. 6 | matches | high |
| 39 Gogotsi 2001, 42 Megaridis 2002 | prior work the novelty claim is measured against | p. 8 | matches | high |
| 40, 41, 43, 44, 45 | same prior-work sentence | p. 8 | matches | medium |
| S1 Schneider 2014 | sole support for the "few bar" radiolysis ceiling | S2 | matches | high |
| 21, 22 | numbers in dose rate | p. 3 | 21 matches; 22 not checked | medium |
| 29 Vargaftik 1983 | surface tension value | p. 6 | matches | medium |
| 9, 10, 11 | imbibition background | pp. 1, 8 | matches | low |
| 13, 14 | X-ray resolution statement | p. 2 | matches | low |

Background, low priority: 1–8, 12, 15, 17, 18, 20, 24–28, 31–38; all records that have a resolvable DOI match.

Incomplete citations: none. Uncited work: none named.
