# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: field-driven edge nucleation (ad hoc items), stripe-domain period analysis (ad hoc items), BLS non-reciprocity (ad hoc items), VSM magnetometry (ad hoc items).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Secs. III A–C |
| P-3 | Does each headline value carry an uncertainty with a stated origin? | C-UNCERTAINTY | D values, Ms, Keff |
| P-4 | Are input and model-assumption uncertainties (Aex, Ms, t) propagated? | C-UNCERTAINTY | D values |
| P-5 | Is instrument and thickness calibration described? | C-UNCERTAINTY | Sec. II |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | 0 nm reference; 90° rotation |
| P-7 | Were alternatives to the headline reading tested by measurement? | C-CONTROLS | field tilt, Ms model |
| P-8 | Is every processing step (FFT, ROI threshold, Lorentzian fit) described? | C-PROCESSING | Figs. 3, 4, 5 |
| P-9 | Do results survive reasonable processing and parameter choices? | C-PROCESSING | Figs. 4, 6(b) |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-11 | Are the "independent" methods independent? | C-EVIDENCE | Fig. 6(a) |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. V |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY | four vs five samples |
| P-14 | Can quoted numbers be recomputed from inputs? | C-CONSISTENCY | D, Δ, Dthr, ratios |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 2, 4, 6 |
| P-16 | Number of samples, devices and repeats? | C-STATISTICS | all |
| P-17 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS | Figs. 2(g), S8 |
| P-18 | Edge nucleation: is the measured Hx dependence reproduced by the model used to extract D, and are the data symmetric under (Hx, edge) reversal? | ad hoc; Pizzini et al. 2014 [C-001] | Eq. (1), Fig. 2(g) |
| P-19 | Edge nucleation: is IP-field tilt compensated or removed? | ad hoc; Pizzini et al. 2014 [C-001] | Fig. 2(g) |
| P-20 | BLS: are k, Ms and the field geometry consistent with the dispersion relation? | ad hoc; Tacchi et al. 2017 [C-003], Kuepferling et al. 2023 [C-002] | Sec. III C |
| P-21 | Stripe model: do parameters refer to one magnetic volume, and is D reproducible from the stated inputs? | ad hoc; unverified judgement | Sec. III B |
| P-22 | Magnetometry: are offsets and the magnetic volume stated? | ad hoc; unverified judgement | Fig. 1 |

No core card was dropped whole. C-CONTROLS blinding/randomization does not apply to thin-film physics measurements.

## Part B: Reference triage

Record checks were run with `verify_citations.py`; a DOI the script could not resolve is noted.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] Kuepferling, RMP 2023 | sign convention; BLS, DW energy | Secs. I, III | matches | none found | high |
| [25] Lavrijsen, MSc thesis 2009 | source of Ms = 1650 kA/m | Secs. II, III, SI | not checked (no identifier) | — | high |
| [27] Pizzini, PRL 2014 | edge-nucleation model | Sec. III A | matches | none found | high |
| [31] Bhatti, APL Mater. 2023 | source of Aex = 27.5 pJ/m | Sec. III A | title and authors match OpenAlex record doi:10.1063/5.0118147 | none found | high |
| [35] Peria et al. | Aex 0.5–10 pJ/m; also cited for 27.5 | Secs. III B, IV | mismatch: no venue or identifier given; a search result points to an APS 2026 meeting abstract | — | high |
| [13] Shen, IEEE Trans. Magn. | dead layer at Ta interface | Secs. II, IV, SI | OpenAlex: doi:10.1109/tmag.2018.2876371, same title | none found | high |
| [24] Tanigaki, Sci. Rep. 2017 | dead layer / intermixing | Secs. II, V | matches Europe PMC (doi:10.1038/s41598-017-16519-7) | none found | medium |
| [33] Lemesh, PRB 2017 | stripe model | Secs. III B, IV, SI | matches | none found | medium |
| [34] Agrawal, PRB 2019 | stripe method | Sec. III B | matches | none found | medium |
| [32] Saratz, PRB 2010 | dipolar constant; SI: edge-nucleation equation | Sec. III B, SI | matches | none found | medium |
| [37] Tacchi, PRL 2017 | BLS DMI method | Sec. III C | matches | none found | medium |
| [36] Belmeguenai, PRB 2016 | BLS method | Sec. III C | matches | none found | low |
| [28] Adhikari, APL 2025 | edge model; growth morphology of reference DMI | Secs. III A, IV | not checked (no identifier in the list) | — | medium |

Background, low priority, not checked individually: [1–3, 5–12, 14–23, 26, 29, 30, 38–40].

- Incomplete citations: [35] (no venue, year or identifier). [23] is a two-page conference short paper.
- Relevant uncited work: none named.
