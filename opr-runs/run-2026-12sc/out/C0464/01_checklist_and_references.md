# Checklist and reference triage

## Part A: checklist

Techniques: flux-tunable avoided-crossing spectroscopy (ad hoc items), circuit-Hamiltonian fitting (ad hoc), participation/dressing calculation from the fitted model (ad hoc). Core cards used: all seven. Dropped items: C-CONTROLS 2 (blinding/randomisation, not applicable to a spectroscopic scan), C-CONSISTENCY 4 is kept, C-EVIDENCE 4 is kept.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and a location for them given? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or an adequate description given? | C-AVAILABILITY | Figs. 3, 4 |
| P-3 | Do reported quantities carry uncertainties, propagated into D? | C-UNCERTAINTY | p.2, Figs. 3-4 |
| P-4 | Is frequency and flux calibration described? | C-UNCERTAINTY | Figs. 2-3 |
| P-5 | Is there a comparison in which the effect should be absent (far detuning)? | C-CONTROLS | Fig. 3a |
| P-6 | Are alternative explanations of the frequency dynamics tested? | C-CONTROLS | Figs. 2-3 |
| P-7 | Are processing and fitting steps described? | C-PROCESSING | Figs. 2-3 |
| P-8 | Are raw spectra shown for the key results? | C-PROCESSING | Figs. 3b-c |
| P-9 | Do conclusions match results in scope? | C-EVIDENCE | pp.6-7 |
| P-10 | Is there more than one independent line of evidence? | C-EVIDENCE | D values |
| P-11 | Is any value beyond an established limit? | C-EVIDENCE | D, couplings |
| P-12 | Same values everywhere (text, figures, equations)? | C-CONSISTENCY | pp.3-6 |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | D, couplings, frequency ranges |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3b-c, 4b-d (4b-d are stated illustrations on one spectrum) |
| P-16 | Is the sample size (devices, points) stated? | C-STATISTICS | whole paper |
| P-17 | Is data scatter consistent with the measurement? | C-STATISTICS | Fig. 3a |
| P-18 | Are fit parameters constrained independently of the data they are compared with? | ad hoc; benchmark: Marxer et al. 2023, arXiv:2208.09460 (coupler spectroscopy and model) | p.2 |
| P-19 | Are participation weights computed per eigenstate with all relevant couplings? | ad hoc; benchmark: Marxer et al. 2023 (participation ratios of hybridised modes) | pp.4-5 |
| P-20 | Is the dispersive (g/Δ)² limit recovered? | ad hoc; benchmark: Blais et al. 2021, arXiv:2005.12667 | Fig. 4a |
| P-21 | Is any coherence statement backed by coherence measurements? | ad hoc; benchmark: Marxer et al. 2023 (measured T1, Tφ of hybridised modes) | p.6-7 |

## Part B: reference triage

Record check by `verify_citations.py`.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] Marxer et al. 2025, arXiv:2508.16437 | source of the 30% figure; benchmark for operating-point characterisation | pp.1, 7 | matches | none | high |
| [25] Marxer et al. 2023 | T1,eff analogy; operating-point recommendation | pp.6-7 | matches (title has markup) | none | high |
| [28] Zhong et al. 2021 | gate duration τ = 1/4g | p.6 | matches | none | medium |
| [26] Niu et al. 2023 | "spatial delocalization" of dressed states | p.1 | matches | none | medium |
| [24] Wilson et al. 2007 | degraded coherence of dressed states | p.1 | matches | none | medium |
| [17] Moskalenko et al. 2022 | iSWAP with resonant modes | p.4 | matches | none | medium |
| [29] Yan et al. 2018 | gate fidelity optimisation | p.7 | matches | none | medium |

Other references (background, low priority): [1]-[16], [18]-[21], [27]. Records: [7] first-author field differs (collaboration author name) and carries a correction (doi:10.1038/s41586-026-10559-8); [14]'s Crossref record flags a correction (listed under its own DOI); [21] DOI 10.61011/PJTF.2025.22.61587.20451 returned no record (doi.org 404). Neither correction bears on a claim of this paper, which cites [7] and [14] only as examples. [23] (book, no identifier): not checked.

Incomplete citations in the text: the PALEA statement (p.1) carries no citation of its own.

Relevant work not cited: A. Blais, A. L. Grimsmo, S. M. Girvin, A. Wallraff, "Circuit quantum electrodynamics", arXiv:2005.12667, gives the dressed-state (g/Δ)² participation and its effect on relaxation that the paper's D reduces to at large detuning.
