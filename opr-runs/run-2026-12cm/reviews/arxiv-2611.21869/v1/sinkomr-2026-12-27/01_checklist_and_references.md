# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) two-colour pump–probe reflectivity of coherent magnons and phonons; (2) coupled-mode perturbation model fitted to windowed spectra; (3) exciton–polariton transduction. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | SI II.B |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | V, gM/gP, Q |
| P-4 | Are uncertainties carried through model assumptions? | C-UNCERTAINTY | V |
| P-5 | Are calibrations described (field, thickness, delay)? | C-UNCERTAINTY | Figs. 2–5 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 4, 5 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | V, amplification |
| P-8 | Are all processing steps described? | C-PROCESSING | spline, FFT |
| P-9 | Is unprocessed data shown for headline results? | C-PROCESSING | Fig. 4(a) |
| P-10 | Do features survive other processing choices? | C-PROCESSING | windows |
| P-11 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-12 | Is there a second, independent line of evidence? | C-EVIDENCE | V |
| P-13 | Do conclusions match results in strength? | C-EVIDENCE | abstract, Sec. III |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | τ, vs, ratios |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 4, 5, S3 |
| P-17 | Are separate panels separate data? | C-CONSISTENCY | all |
| P-18 | Is the number of samples stated? | C-STATISTICS | whole paper |
| P-19 | Are analysis choices disclosed? | C-STATISTICS | fit steps |
| P-20 | Does scatter fit the measurement? | C-STATISTICS | Fig. 5(b) |
| P-21 | Is the field dependence of optical detection sensitivity measured or modelled? | ad hoc (pump–probe; benchmark Ruello and Gusev 2015 [C-012], not opened: unverified judgement) | Figs. 4, 5 |
| P-22 | Is coupling strength established by a feature that fixes it (anticrossing, linewidth change), or only by amplitude interference? | ad hoc (magnon–phonon coupling; benchmark Berk et al. 2019 [C-011], abstract) | V |
| P-23 | Are the relative excitation phases of the two modes measured or justified? | ad hoc (coupled-mode interference; unverified judgement) | sign of V |
| P-24 | Does the fitted model reproduce the data within noise, with residuals shown? | ad hoc (modelling; unverified judgement) | Figs. 4, 5 |

No core card was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` with DOIs supplied by the reviewer (the reference list prints none). Records: all checked ones match. Notices: [24] has an Author Correction (doi:10.1038/s41586-024-07544-4; text could not be fetched, HTTP 503); [37] has an Author Correction about reference-list order (doi:10.1038/s41467-024-45809-8).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Dirnberger 2023 | dielectric function, polaritons, magnon dispersion | pp. 1–3 | matches; correction | high |
| [25] Bae 2022 | magnon dispersion, coherent magnons | pp. 1, 3 | matches | medium |
| [27] Bae 2024 | coherent magnons; prior magnetoelastic work | p. 1 | matches | medium |
| [57] Sun 2024 | kinetic-loss model and group velocity | pp. 7, 8 | matches | high |
| [51] Shen 2025 | prior magnon–phonon work | p. 1 | matches | medium |
| [34] Mondal 2025 | "twist" tuning of magnetic state | p. 1 | matches | low (read because of a suspected mismatch) |
| [35] Wang 2023 | polaritons in slabs | p. 1 | matches | low (read because of a suspected mismatch) |
| [50] Das 2026 | theory of magnomechanics in suspended membranes | p. 1 | matches | low |

Background, record matches: [1–6], [10], [14], [20], [21], [26], [29], [32], [36], [37], [39–41], [45], [55]. Background, not checked (no identifier printed): [7–9], [11–13], [15–19], [22], [23], [28], [30], [31], [33], [38], [42–44], [46–49], [52–54], [56], [58].

Incomplete citations in the text: none found. The list entry [31] has no page range as printed ("Newton , 100130").

Work not cited: none that a finding rests on.
