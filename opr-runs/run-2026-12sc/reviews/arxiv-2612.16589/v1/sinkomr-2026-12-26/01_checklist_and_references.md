# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS item 2 (randomization and blinding) does not apply to a transport study of single devices.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | Data statement; Methods |
| P-2 | Do headline and derived quantities carry uncertainties, propagated through the model assumptions? | C-UNCERTAINTY | Fig. 2D, S5 |
| P-3 | Is calibration (thermometry, angle, geometry) described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison in which the effect should be absent, and is it absent? | C-CONTROLS | Tilted field; zero field; B∥c |
| P-5 | Is each ordinary alternative for the headline interpretation tested by a measurement? | C-CONTROLS | pp. 3–7 |
| P-6 | Is every processing step (max V/I, subtraction, fitting) described and robust? | C-PROCESSING | Figs. 1B, 2, S3, S5 |
| P-7 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | whole |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, pp. 7–8 |
| P-9 | Do any values exceed established limits or prior values without comment? | C-EVIDENCE | σab; ρ/ρn |
| P-10 | Do values agree across text, captions, figures and supplement, and can they be recomputed? | C-CONSISTENCY | whole |
| P-11 | How many independent devices stand behind each result? | C-STATISTICS | Table S1 |
| P-12 | Is the choice of current, window and γ disclosed and its effect shown? | C-STATISTICS | S3, S5 |
| P-13 | Is the flux-flow resistance obtained from a linear flux-flow branch, or is the substitute shown to be equivalent? (benchmark: Latyshev et al. 2003, C-001) | ad hoc (Josephson flux flow) | Figs. 1E, S3 |
| P-14 | Is the Eq. 1 fit applied in its range (dense lattice, negligible pinning) and do the data constrain both parameters? (benchmark: Koshelev 2000, C-002) | ad hoc (Josephson flux flow) | Figs. 2C, S5 |
| P-15 | Are extracted σab and σc compared with an independent measurement? (benchmark: Latyshev et al. 2003, C-001) | ad hoc (Josephson flux flow) | Fig. 2D |
| P-16 | Is the commensurability phase and period checked against an independently known width? (benchmark: Ooi et al. 2002, C-003) | ad hoc (commensurability) | Figs. 3D, S6 |
| P-17 | Is the field alignment demonstrated at the temperature and field of each data set? | ad hoc (angle-dependent transport; unverified judgement) | Methods |

Ad hoc items were written for Josephson-vortex flux-flow transport, commensurability oscillations and angle-dependent transport.

## Part B: Reference triage

Records were looked up with verify_citations.py (Crossref) for 27 references with DOIs; 26 matched and 1 guessed DOI (ref. 32) was not found. Ref. 7 was found as arXiv:2608.02344 (the preprint of the cited Newton article). No notices were reported by the lookup.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 7 Maiti et al. | anisotropy value; fabrication method; crystalline quality; in-plane normal data | pp. 2, 10, 21 | matches | high |
| 10 Latyshev et al. | prior JV flux flow in BSCCO; Eq. 1 use | pp. 2, 5, 6 | matches | high |
| 27 Koshelev | theoretical basis of Eq. 1 | p. 6 | matches | high |
| 11 Ooi et al. | commensurability oscillations | p. 7 | matches | medium |
| 38 Koshelev | edge critical current | p. 7, S | matches | medium |
| 30 Moler; 31 Tsvetkov | λc | p. 5, caption 2 | matches | medium |
| 32 Wang & Hermann | λab = 168 nm | p. 5 | not checked (no DOI confirmed) | medium |
| 35 Katz; 56 Bergemann | alternative γ ≈ 50–70; ε ≈ 12 | pp. 5, 27 | matches | medium |
| 57 Broun; 58 Özcan | microwave σ1 benchmark | p. 28 | matches | medium |
| 8 Kleiner; 33 Rapp; 34 Uchida; 9 Watanabe | material-property background | pp. 2, 5 | matches | low |

Other references (1–6, 12–29, 36, 37, 39–55) are background at low priority; those with DOIs looked up in this run matched, the rest were not checked.

Sources named by their number in the paper here or elsewhere in this review, and not listed in the citations table (among them refs. 1–6, 8, 12–26, 28, 29, 32–34, 36, 37, 39–55 and 58), were not opened: at most their bibliographic record was looked up, and what they report is unverified.

Incomplete or placeholder citations: none found.

Relevant uncited work: none named beyond the sources above.
