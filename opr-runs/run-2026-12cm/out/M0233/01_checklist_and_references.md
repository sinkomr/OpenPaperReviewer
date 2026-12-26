# Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: (a) rf/Raman impurity spectroscopy as a linear-response probe; (b) test of a fluctuation theorem.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do samples and values agree wherever they appear? | C-CONSISTENCY | p.2, App. A, figures |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | SM, Fig. 2–3 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2a, S2, 3a |
| P-5 | Is there a case where the theorem should fail, shown to fail? | C-CONTROLS | Fig. 1b(3) |
| P-6 | Are alternatives for the agreement tested? | C-CONTROLS | Fig. 2 |
| P-7 | Do independent lines of evidence support headline claims? | C-EVIDENCE | ΔF, C, ΔN |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Is every processing step described? | C-PROCESSING | SM I–II |
| P-10 | Do results survive processing choices? | C-PROCESSING | smoothing, threshold, desaturation |
| P-11 | Are uncertainties stated and propagated, including calibration? | C-UNCERTAINTY | ΔF, C, ΔN |
| P-12 | Are shot numbers and exclusions disclosed, and is there a goodness of fit? | C-STATISTICS | SM II |
| P-13 | Is the exponent β tested against the independently measured temperature rather than assumed? | ad hoc (Crooks relation form; benchmark Collin et al. 2005, doi:10.1038/nature04061) | Fig. 2, S2 |
| P-14 | Are forward and backward processes run at matched Hamiltonians and temperature? | ad hoc (Heyl and Kehrein 2012, doi:10.1103/PhysRevLett.108.190601) | SM II |
| P-15 | Is the finite-resolution effect on the exponential relation quantified? | ad hoc (Liu et al. 2020, doi:10.1103/PhysRevA.102.023304, detailed-balance relation between ideal spectra) | SM II C–D |
| P-16 | Is linear response verified or corrected for in the measured spectra? | ad hoc (Heyl–Kehrein relation holds for spectral functions, same source) | SM I |

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] Heyl, Kehrein | theoretical basis of the identification | p.1–3 | matches | none reported by lookup | high |
| [50] Liu et al. 2020 | FT-Fumi theory, theory benchmark | p.3, SM V | matches | none reported | high |
| [60] Yan et al. 2019 | prior ΔN at unitarity; tail method | p.3–4 | matches | none reported | medium |
| [68] Huang et al. | note-added comparison | p.5 | matches (arXiv) | none reported | medium |
| [17] Krom et al. (companion II) | same data | p.1, 3 | matches (arXiv) | none reported | medium |
| [74] Rautenberg et al. (companion I) | sample, thermometry | App. A–B | matches (arXiv) | none reported | medium |
| [25] Batalhão, [26] Micadei | prior TCFT tests | p.2 | matches | none reported | medium |
| [61] Ness | tail method | p.4 | matches | none reported | low |
| [21] Collin | first demonstration | p.1 | matches | none reported | low |

Other references (1–14, 16, 18–20, 22–24, 27–49, 51–59, 62–67, 69–73, 75 and the SM list) are background, low priority. The paper prints no identifiers for most of them; their records were not checked. The paper cites [31] (Chen et al.) for the quadratic power law; it was not opened or record-checked and nothing here relies on it.

Incomplete or placeholder citations: [30] "[URL will be inserted by publisher]" (the supplement is included in the PDF).

Uncited relevant work: Cerisola et al., Nature Communications 8, 1241 (2017), doi:10.1038/s41467-017-01308-7, a cold-atom test of the quantum Jarzynski identity, would be expected in the survey of experimental tests; it is not a Crooks test.
