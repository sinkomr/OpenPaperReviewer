# Phase 1: Checklist and references

## Part A: Checklist

Techniques behind the headline: scanning-probe magnetometry with a single weak-link junction (V(B) read-out); spatial-resolution demonstration on vortices and nanowires; noise spectroscopy. Ad hoc items were written for the first two. No core card was dropped. There were no user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis behind the images available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given on FWHM, field, noise, distances? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is the voltage-to-field calibration described and checked? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Is there a control in which the contrast should vanish (above Tc, B = 0, topography)? | C-CONTROLS | Fig. 4d |
| P-5 | Are non-magnetic origins of contrast excluded by a measurement? | C-CONTROLS | Fig. 4d |
| P-6 | Are all processing steps described and raw data shown? | C-PROCESSING | Figs. 2–4 |
| P-7 | Does each headline claim rest on evidence in proportion to it? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values agree across abstract, text, figures, captions? | C-CONSISTENCY | whole paper |
| P-9 | Do recomputed numbers agree? | C-CONSISTENCY | pp. 3–6 |
| P-10 | How many probes, vortices and scans stand behind each result? | C-STATISTICS | Figs. 2–4 |
| P-11 | Is the resolution measured by a resolution criterion (point-spread or edge response), not by the size of a feature in a periodic pattern? | ad hoc; C-001 (resolution set by sensor size and standoff) | Fig. 4 |
| P-12 | Is the stated resolution compatible with the sensor size and standoff? | ad hoc; C-001 | Fig. 4 |
| P-13 | Is the vortex image compared with a vortex (monopole) model carrying one flux quantum? | ad hoc; C-004 | Figs. 2–3 |
| P-14 | Is the sensor operated on a single-valued branch of V(B), with the operating point stated? | ad hoc; unverified judgement | Figs. 1–4 |
| P-15 | Are noise figures given under the conditions of the images? | ad hoc; unverified judgement | Fig. 1e |

## Part B: Reference triage

Records were looked up with `verify_citations.py` on DOIs found through Crossref. No notices were reported for any record that was looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 1 | comparison benchmark (SOT ~50 nm) | p. 6 | first-author mismatch: the DOI is the whole roadmap (first author Christensen), the paper cites chapter 1 by its authors | high |
| 33 | support for simulation agreement and anisotropy | p. 5 | matches | high |
| 27, 28, 29 | 3D-NBJ nonlinearity, fabrication | pp. 3, 8 | match | medium |
| 31 | theoretical basis of monotonic crossover | p. 4 | matches | medium |
| 25 | prior single-junction imaging | p. 2 | matches | medium |
| 34, 35 | the SNSPD nanowire sample | p. 5 | match | medium |
| 36 | NbN stays superconducting above 1 T | p. 6 | matches | medium |

Background, low priority: refs 2, 3, 5–18, 20–24, 26, 37–41 (records match by DOI); ref 4 (matches; title not in the reference text to compare); refs 19, 30, 32 (books) and 42 (the DOI tried was not found; not checked further).

- Incomplete citations in the text: none found. "[27]" and "Ref. 33" are inline.
- Relevant work not cited: none named.
