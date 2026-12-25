# Phase 1: Checklist and reference triage

## Part A: Checklist
No core card dropped. Techniques: MBE growth, HR-TEM, AFM, resistivity, rotational MOKE, magnetoresistance. Ad hoc items written for MOKE/exchange bias and AMR.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY | whole paper |
| P-2 | Analysis (Hc, Hex, HK, normalisation) described enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 16 |
| P-3 | Uncertainties stated on Hc, Hex, Mres, MR, factors? | C-UNCERTAINTY | Figs. 3-10 |
| P-4 | Calibration and field accuracy described? | C-UNCERTAINTY | p. 17 |
| P-5 | Controls in which the effect is absent? | C-CONTROLS | reference film |
| P-6 | Randomisation or blinding stated? | C-CONTROLS | n/a-type item for this work |
| P-7 | Alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-8 | Processing (background, averaging) effects on features? | C-PROCESSING | Figs. 4-7 |
| P-9 | Evidence in proportion; more than one line per headline? | C-EVIDENCE | headline claims |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE | Abstract, Conclusions |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Quoted numbers recomputable? | C-CONSISTENCY | p. 8, abstract |
| P-13 | Figures show what text says; separate panels show separate data? | C-CONSISTENCY | all figures |
| P-14 | Number of independent samples stated? | C-STATISTICS | p. 16 |
| P-15 | Exchange bias shown with sign reversal under reversed cooling field, stated temperature, and training/history checks? | ad hoc; benchmark: Radu and Zabel, arXiv:0705.2055 (training effect, blocking temperature) | Fig. 7, S1 |
| P-16 | Loops saturated at the maximum field, so that shifts are not minor-loop effects? | ad hoc; unverified judgement | Figs. 4-7 |
| P-17 | Easy axis determined from angle-resolved data at each temperature claimed? | ad hoc; benchmark: Boschker et al. 2009 (remanence versus in-plane angle) | Figs. 4, 7a |
| P-18 | AMR separated from isotropic MR by comparing J∥M and J⊥M at saturating fields? | ad hoc; benchmark: Perna et al., arXiv:1811.10301 (AMR cos² dependence above the anisotropy field) | Figs. 8-10 |

## Part B: Reference triage
Records were checked with verify_citations.py (DOI lookups); no correction or retraction notice was reported for any looked-up record.

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| 14 | main support: strain values, AF order, SMO spin axis, TEM/XRD context | pp. 4, 5, 8, 14 | matches | high |
| 27 | spin glass onset, pinning temperature, bias sign | pp. 9, 14 | matches | high |
| 28 | spin glass | pp. 9, 14 | matches | high |
| 37 | mechanism: orbital reordering reorients axes | p. 14 | mismatch: authors, journal, year and article number match Han et al., APL Mater. 8, 021113 (doi:10.1063/1.5141005); printed title and DOI are those of a NiCo2O4 paper | high |
| 23 | SRT precedent; NGO anisotropy | pp. 6, 9, 14 | matches | high |
| 25 | SRT precedent | pp. 9, 14 | matches | high |
| 26 | SRT precedent in SMO/LSMO | pp. 9, 14 | not checked (no DOI in list) | high |
| 38, 33 | temperature dependence, blocking temperature | pp. 14-15 | matches | medium |
| 10, 7, 22 | anisotropy and AMR basis | pp. 6, 11 | 10, 22 match; 7 title differs slightly | medium |
| 29 | sign of bias in "SMO/LSMO bilayers" | p. 9 | matches | medium |
| 30 | "reduce spurious effects at layer interfaces" | p. 13 | matches (subject: Gd-doped ceria) | medium |
| 6 | 100 % spin polarisation | p. 1 | mismatch (volume/pages: PRL 75, 3910, not "75 (21), 167-186") | low |

Background, low priority: 1-5, 8, 9, 11-13, 15-21, 24, 31, 32, 34-36, 39-42. Record notes: 13 first author differs (record: Chromik et al.); 24 gives no authors (record: Hu et al., 1999); 39 lookup failed (rate limit).

Incomplete citations: ref. 24 lacks authors; ref. 26 and 9 lack journal names; ref. 5 gives "S.K. Chaluvadi et al.".
Uncited work: none named.
