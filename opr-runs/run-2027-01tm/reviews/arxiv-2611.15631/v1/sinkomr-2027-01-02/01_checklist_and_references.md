# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SC-XRD site refinement, STEM/EDX, ARPES, Hall/resistivity transport, DFT band structure with topological analysis, AFM/STM. Ad hoc items are written for SC-XRD, ARPES and DFT. STEM, AFM, STM and transport are covered by core items.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available, or analysis described enough to repeat (especially the disorder model)? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Tables I, II; Fig. 2S; Fig. 5g |
| P-3 | Is calibration/fit quality described for each quantitative measurement? | C-UNCERTAINTY | SC-XRD, ARPES, Hall |
| P-4 | Is there a comparison where the claimed effect should be absent or different? | C-CONTROLS | ordered vs disordered; two growth methods |
| P-5 | Is each alternative explanation tested? | C-CONTROLS | doping vs disorder; DFT settings |
| P-6 | Are all processing steps stated (overlay shifts, band-position extraction, extrapolation)? | C-PROCESSING | Figs. 2, 3, 2S |
| P-7 | Do features survive reasonable processing/model choices? | C-PROCESSING | gap sizes, α* |
| P-8 | Is evidence proportional to the claim; is there more than one independent line? | C-EVIDENCE | headline claims |
| P-9 | Do abstract and conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-10 | Do values agree across text, tables, figures, captions and supplement? | C-CONSISTENCY | all |
| P-11 | Do derived numbers recompute? | C-CONSISTENCY | α, transport, Δ values |
| P-12 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 3–5, 2S |
| P-13 | Is the number of independent samples stated? | C-STATISTICS | per growth method |
| P-14 | Are refinement statistics (R_int, R, S) consistent with the quoted occupancy uncertainties? | ad hoc (SC-XRD); benchmark: the definition of the goodness of fit (unverified judgement, IUCr checkCIF pages not reachable) | Tables 1S–3S |
| P-15 | Is the photoelectron mean-free-path estimate used within the energy range of the formula? | ad hoc (ARPES); benchmark: Tanuma, Powell, Penn 1994 | p.4–5 |
| P-16 | Are the k path and TRIM set correct for the space group? | ad hoc (DFT); benchmark: the paper's own space group P-3m1 and coordinates | p.5 |
| P-17 | Are parity eigenvalues or Wannier-centre results shown for each case with a claimed invariant? | ad hoc (DFT); benchmark: Tian et al., arXiv:2601.11339 (which reports irreducible representations and parity indices) | p.5, p.7 |
| P-18 | Is the disorder model, lattice, relaxation and vdW treatment stated? | ad hoc (DFT); unverified judgement | p.9 |

No core card was dropped. "Protection against expectation" (blinding) was not carried: it does not apply to this kind of measurement.

## Part B: Reference triage

Record check by `verify_citations.py` with identifiers supplied by the reviewer (the reference list prints few DOIs).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] Matsunaga 2007 | structure and intermixing | p.1–2 | matches | medium |
| [12] Karpinsky 1998 | layered structures, intermixing | p.1–2 | matches | low |
| [14] Konstantinov 1999 | antisites as hole source; disorder scattering | p.1, p.3 | matches | medium |
| [15] Zhang, Lu, Mi | intermixing | p.2 | not checked (no identifier found) | medium |
| [17] Frolov 2020 | metal vacancies as hole source | p.2 | mismatch: paper gives ACS Nano 12; record is ACS Nano 14, 16576 | low |
| [18] Shelimova 2004 | antisites as hole source | p.3 | matches | medium |
| [19] Vladimirova 2023 | parameterization of the disorder | p.5 | matches | high |
| [20] Lotnyk 2016 | analogy to Ge2Sb2Te5 | p.7 | matches | low |
| [21] Tian 2026 | topological nature | p.7 | matches | high |
| [4] Zhang 2009 | Te pz character of tetradymite bands | p.4 | matches | medium |

Background, low priority, records match: [1]–[3], [5]–[8], [10], [11], [13], [16], [22]–[29]. No notices (retraction or correction) were reported by the lookup for any checked record.

Incomplete or placeholder citations: "Supporting Information, Fig. S1" (p.2) is cited for composition homogeneity, but Fig. 1S shows transport data.

Relevant work not cited: none named beyond what [21] itself covers.
