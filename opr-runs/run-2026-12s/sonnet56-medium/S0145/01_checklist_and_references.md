# Checklist and reference triage

## Part A: Checklist
Techniques: bending-strain MOKE magnetometry; SQUID-VSM Ms under strain; magnetoelastic analysis (Ku, λ); DFT+U; Landau model. Ad hoc items written for the first four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data availability stated? | C-AVAILABILITY | paper |
| P-2 | Analysis described enough to repeat? | C-AVAILABILITY | Ku, λ |
| P-3 | Uncertainties stated and derivation given? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Uncertainties propagated to Ku, λ? | C-UNCERTAINTY | Fig. 4 |
| P-5 | Calibration described? | C-UNCERTAINTY | SQUID, strain |
| P-6 | Control in which effect should be absent? | C-CONTROLS | stoichiometric film, strain cycling |
| P-7 | Protection against expectation | C-CONTROLS | dropped: not applicable to this physical measurement |
| P-8 | Alternatives to headline interpretations tested? | C-CONTROLS | Ms trend |
| P-9 | Evidence sufficient for tier-3 claims? | C-EVIDENCE | Ms, mechanism |
| P-10 | Independent lines of evidence for headline claims? | C-EVIDENCE | Ms |
| P-11 | Conclusions matched to results? | C-EVIDENCE | abstract, summary |
| P-12 | Values beyond established limits? | C-EVIDENCE | Ms |
| P-13 | Same values/samples everywhere? | C-CONSISTENCY | Table I, Fig. 5 |
| P-14 | Derived numbers recomputable? | C-CONSISTENCY | Ku, λ |
| P-15 | Figures show what text says? | C-CONSISTENCY | Figs. 2-4 |
| P-16 | Separate measurements, separate data? | C-CONSISTENCY | Fig. 2 |
| P-17 | Processing steps described? | C-PROCESSING | Ms background, normalisation |
| P-18 | Unprocessed data available? | C-PROCESSING | SQUID loops |
| P-19 | Robust to processing choices? | C-PROCESSING | Ms, Ku |
| P-20 | Sample size and unit of replication? | C-STATISTICS | all |
| P-21 | Effect sizes with uncertainty? | C-STATISTICS | Fig. 4 |
| P-22 | Analysis choices disclosed? | C-STATISTICS | representative loops |
| P-23 | Scatter consistent with measurement? | C-STATISTICS | Fig. 3b |
| P-24 | Does a bending-strain magnetoelastic analysis give strain (radius, t), stress (with modulus) and λ sign and size consistent with the loops and with published FeCo-Al films? | ad hoc (benchmark: Gueye et al. 2014, C-001) | Fig. 4c |
| P-25 | Is the in-plane anisotropy constant derived from the in-plane hard-axis saturation field? | ad hoc (benchmark: C-001) | Fig. 4b |
| P-26 | Are Ms measurements on bent films supported by raw loops, volume determination and substrate subtraction? | ad hoc (unverified judgement) | Fig. 4a |
| P-27 | In DFT+U, were multiple self-consistent magnetic solutions checked? | ad hoc (benchmark: Meredig et al. 2010, C-010) | Table I, Fig. 5 |

## Part B: Reference triage
Record check: verify_citations.py on 47 DOIs taken from the PDF links (ref [27] is the placeholder "Supplemental material,"). 44 match. Mismatches: [41] year (book DOI record 2008, printed 2011); [45] the PDF link points to the DOI of [47] (printed record is correct: doi:10.1016/j.jmmm.2020.166711); [9] linked DOI not found (correct DOI 10.1021/acsnano.8b03097). No retraction notices seen.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] | comparison: "commonly reported behaviour" | p.1-2 | matches | high |
| [25] | same | p.1-2 | matches | high |
| [26] | same | p.1-2 | matches | high |
| [47] | λ consistency | p.3 | matches | high |
| [48] | λ consistency | p.3 | matches | medium |
| [42],[44] | strain-exchange mechanism | p.3 | matches | medium |
| [36] | method (PBE) | p.2 | matches | medium |
| [38]-[40] | U values | p.2 | matches | medium |
| [21]-[23] | inverse-Heusler background | p.1 | matches | medium |

Background, low priority: [1]-[20], [28]-[35], [37], [41], [43], [45], [46] (problems as above for [9], [41], [45]).

Incomplete citations: [27] has no content. Relevant uncited work: none named.
