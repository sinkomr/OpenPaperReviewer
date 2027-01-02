# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: Yb 3d hard x-ray core-level photoemission, Yb L3 HERFD-XAS, impurity Anderson model (IAM) analysis, DFT partial DOS. Ad hoc items were written for the first three (the DFT DOS is covered by core cards).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, analysis code, model inputs and methods details available? | C-AVAILABILITY | whole paper |
| P-2 | Do peak positions, fitted parameters (∆′, Vcf, Ufd) and derived numbers (valence, δnd) carry uncertainties, and is energy calibration stated? | C-UNCERTAINTY | Fig. 2, Fig. 3, pp. 3–5 |
| P-3 | Is there a control or null that separates a ∆′ change from other causes (Vcf, chemical potential, surface, broadening)? | C-CONTROLS | pp. 3, 5 |
| P-4 | Are convolution, background, normalisation and peak-position extraction stated and applied equally to both phases? | C-PROCESSING | Fig. 2, Fig. 3 |
| P-5 | Is the evidence in proportion to claims of demonstration, establishment and generality? | C-EVIDENCE | abstract, p. 5 |
| P-6 | Do text, figures and cited sources give the same numbers? | C-CONSISTENCY | pp. 3–5 |
| P-7 | How many temperatures and spectra carry each conclusion? | C-STATISTICS | Fig. 2(b) |
| P-8 | Are the fitted IAM parameters unique, or do other combinations fit as well? | ad hoc (IAM). Benchmark: the paper's own statement on p. 5 that Vcf alone can reproduce the XPS change; no outside source, unverified judgement | pp. 3, 5 |
| P-9 | In the L3 final state, are the core-hole potentials on 4f and 5d and Ufd all stated, and is Ufd separable from them? | ad hoc (L3 XAS). Benchmark: Kotani et al., J. Phys. Soc. Jpn. 56, 798 (1987), which lists Ufc, Udc and Ufd | Fig. 1, Fig. 3 |
| P-10 | Is Ufd fixed by a comparison with measured data that the reader can see? | ad hoc (L3 XAS). Benchmark: Tonai et al., J. Phys. Soc. Jpn. 86, 093704 (2017) | Fig. 3(c) |
| P-11 | Do the valences from this analysis agree with published values for the same material and the same spectra? | ad hoc (core-level XPS). Benchmark: Sato et al., Phys. Rev. Lett. 93, 246404 (2004) | p. 3 |
| P-12 | Could a shift of the chemical potential move the core levels by a comparable amount? | ad hoc (core-level XPS). Benchmark: Utsumi et al., Phys. Rev. B 84, 115143 (2011) | Fig. 2(b) |

No core card was dropped.

## Part B: Reference triage

Record checks were made by DOI lookup (verify_citations.py) with the DOIs assigned in this review; the paper prints none. The script flags "mismatch" for every entry because no reference text was passed to it, so titles and authors were compared by hand. No correction, retraction or expression of concern was reported on any record looked up.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 6 (Watanabe et al. 2009) | theoretical basis: Ufd in lattice models | pp. 1, 2 | matches | high |
| 8 (Watanabe, Miyake 2010) | theoretical basis | pp. 1, 2 | matches | medium |
| 9 (Kotani et al. 1987) | Ufd in core-level spectroscopy | p. 1 | matches | medium |
| 12 (Tonai et al. 2017) | basis of method (IAM, Ufd) | pp. 1, 3 | matches | high |
| 29 (Sato et al. 2004) | source of the XPS data | Fig. 2 | matches | high |
| 33 (Karp et al. 2021) | sole support: nd depends on projection | p. 2 | matches | medium |
| 39, 40, 41 | comparison: Yb valences | p. 3 | 39, 40 match; 41 located as doi:10.1140/epjb/e2011-20577-y | high |
| 42 (Utsumi et al. 2011), 43 (Jarrige et al. 2015) | pseudogap and Fermi-level position | pp. 3–5 | match | high |
| 44 (Kawamura et al. 2017) | cited for the HERFD-XAS spectra | p. 3 | record exists, but it is a β-YbAlB4 study | high |
| 45 (Tsutsui et al. 2016) | structures used in DFT | p. 4 | matches | medium |
| 46 (Yang et al. 2023) | c–f hybridization | p. 5 | matches | low |

Background, low priority: 1–5, 10, 11, 13–28, 30, 31, 34–38, 47–65. Records with a DOI matched on inspection; 1, 21, 36 and 50 are books and were not checked; 7 and 32 were not found at the DOI this review guessed and were not pursued (not checked). No notice on any.

Incomplete or placeholder citations: none seen.

Relevant work not cited: none named.
