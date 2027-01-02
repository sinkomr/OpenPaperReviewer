# Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: time-resolved photoemission (tr-PES); surface band-bending/SPV analysis; polaron assignment. C-EVIDENCE item 4 kept; no core card dropped whole. C-CONTROLS item 2 (blinding) does not apply to this kind of spectroscopy and is dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY | p. 19 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Exp. section, SI |
| P-3 | Do headline values carry uncertainties? | C-UNCERTAINTY | 0.3 eV, 88 %, 17 fs |
| P-4 | Are assumptions carried into derived values? | C-UNCERTAINTY | 88 % |
| P-5 | Are energy scale and time zero calibrated? | C-UNCERTAINTY | Exp. section |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 3–5 |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | p. 11–13 |
| P-8 | Is every processing step described? | C-PROCESSING | background subtraction, windows |
| P-9 | Are unprocessed spectra shown? | C-PROCESSING | Fig. S1 |
| P-10 | Do features survive other windows and fit choices? | C-PROCESSING | Figs. 6, S6 |
| P-11 | Is evidence in proportion to the tier-3 claims? | C-EVIDENCE | abstract |
| P-12 | Do independent methods support each headline claim? | C-EVIDENCE | all |
| P-13 | Are conclusions no stronger than results? | C-EVIDENCE | conclusion |
| P-14 | Do values contradict established limits? | C-EVIDENCE | gap, lifetime |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | SI 2, lifetime |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | 7.6, 88 %, 52 meV |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Fig. S2, S6 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 4, S3 |
| P-19 | Is the number of independent datasets stated? | C-STATISTICS | all |
| P-20 | Are effects judged by size and uncertainty? | C-STATISTICS | Figs. 4, 5 |
| P-21 | Are dataset selection choices disclosed? | C-STATISTICS | Figs. 3–6 |
| P-22 | Does scatter fit the stated errors? | C-STATISTICS | Fig. 6c |
| P-23 | Is a pump-induced shift or broadening of the stationary spectrum excluded as a source of the difference signal? | ad hoc (tr-PES); unverified judgement | Figs. 2c, S1 |
| P-24 | Are time zero and instrument response fixed by a reference independent of the model? | ad hoc (tr-PES); unverified judgement | Fig. S6 |
| P-25 | Are relative photoemission matrix elements constrained before intensities are read as populations? | ad hoc (tr-PES); unverified judgement | SI 4 |
| P-26 | Is the space-charge width compared with the probing depth using the sample's donor density? | ad hoc (band bending); benchmark Jiao et al. 2015 (arXiv:1503.04869) on the usual width scale | p. 11 |
| P-27 | Is the polaron assignment compared with predicted vertical energies? | ad hoc (polaron); benchmark Dai and Giustino 2024 (arXiv:2411.15344) | p. 13 |

No user concerns.

## B. Reference triage

Records of all 85 entries were checked with `verify_citations.py`: all 85 resolve and match (four only after the DOI broken across a line was rejoined). Notices on records: [3] correction (10.1039/d3cy90090h), [54] correction (10.1038/srep27228), [65] correction (10.1002/adfm.202424624). No retraction or expression of concern was reported. Duplicate entries: [37] = [42], [38] = [43].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [62] | sole support with [63],[64] for 1–2 nm band bending | p. 11 | matches | high |
| [63] | same | p. 11 | matches | high |
| [64] | same | p. 11 | matches | high |
| [12] | comparison: 70 fs at E_F; prior tr-PES | pp. 2, 7 | matches | high |
| [36] | predicted vertical energies; individual polarons | pp. 3, 13, 15 | matches | high |
| [42]/[37] | predicted 25 fs, subsurface | pp. 13, 14 | matches | high |
| [46] | 0.3 eV IR polaron energy | p. 17 | matches | medium |
| [50] | same | p. 17 | matches | medium |
| [51] | same | p. 17 | matches | medium |
| [70],[71] | exciton binding 4 meV | p. 12 | matches | medium |
| [26] | 3.6 eV optical gap | pp. 3, 9 | matches | medium |
| [32] | polaron basics | p. 3 | matches | medium |
| [65],[66] | electron mean free path | p. 11 | matches; [65] corrected | low |

Background, low priority, records match: [1]–[11], [13]–[25], [27]–[31], [33]–[35], [38]–[41], [43]–[45], [47]–[49], [52]–[61], [67]–[69], [72]–[85].

Incomplete citations: the SI cites [1]–[9] without a reference list.

Relevant work not cited: M. Wendt et al., Science 320, 1755 (2008), doi:10.1126/science.1159846, on electron transfer from the Ti 3d gap state to adsorbed O2 on rutile TiO2(110); a reader would expect it where transfer from deep states is called extremely unlikely.
