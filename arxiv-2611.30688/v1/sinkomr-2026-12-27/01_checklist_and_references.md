# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply; none dropped):

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | p. 4 |
| P-2 | Do positions and widths carry uncertainties, carried into shifts? | C-UNCERTAINTY | pp. 2-3 |
| P-3 | Is the wavenumber axis calibrated and the resolution stated? | C-UNCERTAINTY | p. 4 |
| P-4 | Is there a control where the effect should be absent (modes without Ge motion)? | C-CONTROLS | Figs. 1-3 |
| P-5 | Are alternative origins of the multiplet tested? | C-CONTROLS | pp. 1-3 |
| P-6 | Are fitting and de-convolution steps described and raw spectra shown? | C-PROCESSING | p. 2 |
| P-7 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, p. 3 |
| P-8 | Do text, figures and table agree and recompute? | C-CONSISTENCY | all |
| P-9 | How many crystals and spots support each result? | C-STATISTICS | p. 3 |

Techniques: Raman spectroscopy of an isotope-substituted crystal; DFT phonon calculation.

| Item | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-10 | Is the isotopic composition of the enriched crystal stated or measured? | ad hoc (Raman, isotopes) | unverified judgement | B-02 |
| P-11 | Is the resolution small enough to separate lines about 1-2 cm^-1 apart, and is it stated? | ad hoc (Raman) | Krasucki et al., arXiv:2510.01881 (spectrometer described, narrow components) | D-05 |
| P-12 | Are pair frequencies compared with a mass-scaling model (ν ∝ μ^-1/2)? | ad hoc (isotopes) | SS et al., arXiv:2609.17707 (spring-mass pair model) | E group |
| P-13 | Is the DFT absolute-frequency error acknowledged? | ad hoc (DFT phonons) | He et al., arXiv:1309.4805 (GGA underestimates phonon frequencies) | E-06 |

## Part B: Reference triage

Record check: verify_citations.py run on all identified references (23 match; [16] flagged on the first author's name form only, "Jayakrishnan SS" against "SS"; [15] has no identifier and is not checked). Notice: the record lookup lists a correction on [17]; nothing on the others.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [13] Chen et al. 2025 | support for fine structure; source for Si fine structure | pp. 1, 3 | matches | high |
| [14] Krasucki et al. 2026 | prior isotope assignment; natural sample; mode assignments | pp. 1, 2, 3 | matches | high |
| [15] Krasucki et al., "submitted" | prior model | pp. 1-2 | not checked (no identifier, no title) | high |
| [16] SS et al. 2026 | one of several supports for isotope proposal | p. 1 | matches (name form) | medium |
| [17] Milosavljević et al. 2018 | support for pseudo-molecule eigenvector | p. 1 | matches; correction listed | medium |
| [21] Belojica et al. 2026 | source for Si fine structure in InSiTe3 | p. 3 | matches | high |
| [20] He et al. 2014 | basis for DFT offset | p. 2 | matches | medium |
| [25] Zeisner et al. 2019 | growth procedure | p. 3 | matches | medium |

Background, low priority: [1]-[12], [18], [19], [22]-[24], [26]-[32] ([26]-[32] carry DOI links in the PDF and are standard software and method papers; not checked individually).

Incomplete or placeholder citations: [15] ("Nature Communications - submitted", no title); data-availability placeholder.

Relevant work not cited: none identified beyond what the paper's own references contain. The point is that [13]'s competing explanation is cited but not discussed (see P-5).
