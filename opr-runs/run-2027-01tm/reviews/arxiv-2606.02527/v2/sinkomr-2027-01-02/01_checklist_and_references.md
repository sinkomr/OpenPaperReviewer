# Phase 1: Checklist and reference triage

## Part A: Checklist

Core items kept:

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data available and where? | C-AVAILABILITY | whole paper |
| P-2 | Analysis and calculations described well enough to repeat? | C-AVAILABILITY | neutron, DFT |
| P-3 | Same samples and values everywhere, including listing and captions? | C-CONSISTENCY | abstract, Figs. S1, 1b, S2 |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY | f, μeff, radius |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, S5, S8, S9 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. S8, S5 |
| P-7 | Are ordinary alternatives tested? | C-CONTROLS | magnetic model, 50 K anomaly |
| P-8 | Evidence matched to claim size; independent lines? | C-EVIDENCE | Cr7Se8 realization |
| P-9 | Conclusions matched to results? | C-EVIDENCE | abstract, discussion |
| P-10 | Processing described and robust? | C-PROCESSING | H//c scaling, refinements, PDF |
| P-11 | Uncertainties stated and carried through? | C-UNCERTAINTY | moments, CW fit |
| P-12 | Number of independent samples stated? | C-STATISTICS | crystals, powder |
| P-13 | Calibration described? | C-UNCERTAINTY | magnetometry, diffraction |

Dropped: the items on protection against expectation (C-CONTROLS 2), significance thresholds and stopping rules (C-STATISTICS 2, 3), which do not fit single-sample materials characterization.

Ad hoc items. Techniques: powder neutron magnetic refinement, Curie–Weiss analysis, DFT with symmetry analysis.

| Id | Question | Benchmark |
|---|---|---|
| P-14 | Does the powder refinement say which spin-direction parameters the data cannot fix? | Shirane 1959 (C-013), stated there for single-spin-axis structures |
| P-15 | Are alternative magnetic models compared, with magnetic agreement factors? | unverified judgement |
| P-16 | Is the Curie–Weiss fit range and χ0 physically justified? | Mugiraneza and Hallas 2022 (C-014) |
| P-17 | Are band crossings assigned symmetry eigenvalues, and loops traced on generic momenta, with and without SOC? | Antonenko et al. (C-004) |
| P-18 | Do spin projections obey the constraints of the spin space group? | Luo et al. (C-005) |

## Part B: Reference triage

Record check: identifiers were found by bibliographic search and looked up with `verify_citations.py`. All 21 numbered references with a public record match; [12] is the supplement itself. No retraction or correction notice was reported by the lookup. Two form points: ref. [20] is cited as "Chem. Inform. 35 (2004)", an abstract-service entry for Z. Naturforsch. B 58, 934 (2003), which the supplement cites correctly; ref. [17] is used for the CrSe lattice parameters.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [13] Wintenberger 1995 | sole support for the comparison phase | p. 3 | matches | high |
| [11] Corliss 1961 | comparison: umbrella order in CrSe | pp. 2, 8 | matches | high |
| [15] Luo 2025 | theoretical basis of odd-parity classification | p. 5 | matches | high |
| [9] Antonenko 2025 | background for altermagnetic crossings | p. 2 | matches | medium |
| [21] Bai 2023 | listed as a Cr-deficient composition; cited for μeff in SI | pp. 8, 15 | matches | medium |
| [22] Kaneko 1982 | listed only as a composition, though it studies Cr7Se8 | p. 8 | matches | medium |
| [17] Makovetskii 1978 | source of CrSe lattice values | p. 7 | matches | medium |
| [16] Hirone and Adachi 1957 | phase diagram behind the 50 K argument | p. 7, Fig. S9b | matches | medium (not opened; the figure as reproduced was used) |

Background, record matches, low priority: [1]–[8], [10], [14], [18]–[20].

Incomplete citations: [12] reads "See Supplemental Material at URL"; Table S1 "CSD code TBD".

Relevant work not cited: Hayami, Yanagi and Kusunose, Phys. Rev. B 101, 220403 (2020) (C-006), which gives spin splitting without SOC from 120° antiferromagnetic order on triangular-unit lattices.
