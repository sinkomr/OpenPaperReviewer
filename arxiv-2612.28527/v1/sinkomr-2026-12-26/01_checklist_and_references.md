# Checklist and reference triage

## Part A: Checklist

Techniques: polarization-resolved resonance Raman spectroscopy (ad hoc items), Raman-tensor fitting (ad hoc items), optical absorption (ad hoc items), DFT phonons (core items only), exfoliation/AFM (core items only).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 6 |
| P-2 | Do reported quantities carry uncertainties, carried into conclusions? | C-UNCERTAINTY | angles, Table S2, Fig. 2b |
| P-3 | Are instrument calibrations described? | C-UNCERTAINTY | intensities across lasers |
| P-4 | Are there control measurements (e.g. a reference crystal) for apparatus effects? | C-CONTROLS | Figs. 2, 3 |
| P-5 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | resonance, magnetic order |
| P-6 | Is every processing step described? | C-PROCESSING | Lorentzian fits, absorption subtraction |
| P-7 | Is each conclusion no stronger than its result, with more than one line of evidence? | C-EVIDENCE | abstract, summary |
| P-8 | Same samples and values everywhere? | C-CONSISTENCY | flake, modes, tables |
| P-9 | Do derived numbers recompute from the given inputs? | C-CONSISTENCY | Table S2 vs Figs. 3, S6 |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. S5, S8 |
| P-11 | Is the number of independent samples or spots stated? | C-STATISTICS | all |
| P-12 | Does the scatter fit the measurement? | C-STATISTICS | polar plots |
| P-13 | Is excitation-energy dependence separated from interference and optical-constant effects? | ad hoc (benchmark: Kipczak et al., arXiv:2601.16927) | Figs. 2, 3, S3, S5 |
| P-14 | Are crystal axes identified independently of the Raman data? | ad hoc (benchmark: Mondal et al., arXiv:2410.22164) | θ0, "switching" |
| P-15 | Is the tensor model's phase and magnitude set reproducible against both polarization channels? | ad hoc (benchmark: Mondal et al., arXiv:2410.22164) | Table S2 |
| P-16 | Is local laser heating bounded at the stated temperature? | ad hoc (unverified judgement) | 5 K data |
| P-17 | Is absorption polarization-resolved and within the instrument's range if anisotropic resonances are inferred? | ad hoc (unverified judgement) | Fig. 2b |

Core-card items dropped: randomization/blinding (no allocation or subjective scoring); values beyond established limits (none quoted); duplicated panels was checked under P-10 (no repeated panel seen).

## Part B: Reference triage

Record checks were run with `verify_citations.py`. The paper prints no DOI, so the reviewer supplied identifiers; where a supplied identifier proved wrong, that is not a fault of the paper and the row says "not checked".

| Ref | Role; where cited | Record | Notices | Priority |
|---|---|---|---|---|
| [12] Mondal, CrSBr | comparison; intro, S10 | matches (arXiv preprint; npj record not checked) | none found | high |
| [16] Duan, VOCl | support for electronic structure; pp. 1, 2 | matches (doi:10.1038/s41377-025-02130-3) | none found | high |
| [27] Bogdanov, d–d energies | support for assignment of absorption range; p. 2 | matches | none found | high |
| [15] Glawion | ~2 eV gap; p. 1 | matches | none found | high |
| [17] Amirabbasi, Ekholm | gap; p. 1 | matches | none found | medium |
| [49] Kipczak | CrI3 resonance in flakes; S6 | matches | none found | high (content differs from use) |
| [9]=[31] Antoniazzi, HfS2 | low-symmetry anisotropy; resonance; pp. 1, 2 | matches | none found | medium |
| [22] Komarek | structure and transition; p. 1, S1 | matches | none found | medium |
| [23] Wang, VOCl Raman | magnetic properties, prior Raman; p. 1, S4 | matches (doi:10.1088/1674-1056/ac041f) | none found | medium |
| [2] Pimenta | XY expression; p. 14 | matches; no open copy | none found | medium |
| [19] Schönleber | structure; pp. 1, 9 | matches | none found | medium |

Background, low priority (record matches unless noted): [1], [5]–[8], [10] (a correction is registered, doi:10.1039/d0nr90098b), [13], [14], [25], [26], [28]–[30], [34], [36]. Not checked (no identifier confirmed): [3], [4], [11], [18], [20], [21], [24], [32], [33], [35], [37]–[48].

- Placeholder: data-availability link "XXX". No "[ref]" placeholders.
- Duplicate entry: [9] and [31].
- Possibly relevant work not cited: T. Zhang et al., "Strong in-plane optical anisotropy in 2D van der Waals antiferromagnet VOCl", Nano Research 16, 7481 (2023), doi:10.1007/s12274-022-5358-0. Its title says it reports in-plane optical anisotropy of this material, which the paper's propagation and resonance discussion would be expected to use. The record was confirmed; in Phase 7 the abstract was also read (C-010).
