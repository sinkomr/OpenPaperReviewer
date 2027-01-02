# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: metal 2p and valence-band XPS, variable-temperature four-probe transport, optical pump-THz probe spectroscopy with Drude-Smith fitting, periodic hybrid-DFT band structures. Ad hoc items were written for the first four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available in a form a reader can check? | C-AVAILABILITY | Data statement, SI |
| P-2 | Does each quantity carry an uncertainty that includes its main components? | C-UNCERTAINTY | σ, Ea, Δσ, Table 1, Fe ratio |
| P-3 | Is each instrument's calibration described? | C-UNCERTAINTY | XPS E_F, THz, 4-probe |
| P-4 | Is there a comparison where the effect should be absent (metallic reference, substrate, capping layer)? | C-CONTROLS | VB-XPS, OPTP |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | activation, positive Δσ, Fe3+ |
| P-6 | Is each processing step described (peak fits, fit ranges, Drude-Smith)? | C-PROCESSING | Figs. 1–3 |
| P-7 | Is the evidence proportional to the claim, with independent lines agreeing? | C-EVIDENCE | Abstract, Conclusions |
| P-8 | Do values and sample statements agree between sections, and can derived numbers be recomputed? | C-CONSISTENCY | Fluence, Table 1, gaps |
| P-9 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1, 4, 5 |
| P-10 | Is the number of independent films per metal stated? | C-STATISTICS | all measurements |
| P-11 | Is a Cu(II) assignment checked against the shake-up structure of Cu 2p (and the Cu LMM Auger line)? | ad hoc (XPS; Biesinger 2017, doi:10.1002/sia.6239, abstract only) | Fig. 1c |
| P-12 | Is a valence-band onset referenced to a measured Fermi edge, with resolution smaller than the gap in question? | ad hoc (XPS; unverified judgement) | Fig. 1e |
| P-13 | Is the Arrhenius fit range wide, and are hopping laws compared? | ad hoc (transport; unverified judgement) | Fig. 2 |
| P-14 | Is the sign of Δσ interpreted with non-interband sources of positive photoconductivity in mind? | ad hoc (OPTP; Alberding 2016, doi:10.1063/1.4953208; Kar 2018, doi:10.1039/c8nr04154g) | Fig. 3 |
| P-15 | Are the thin-film inversion's thickness, absorption depth and fluence stated consistently? | ad hoc (OPTP; unverified judgement) | Eq. M1, Methods |

No core card was dropped as a whole. Blinding and randomization questions do not apply.

## Part B: Reference triage

Record check by DOI lookup (scripts/verify_citations.py): all 40 references resolve and match on first author and year. Notices: [4] has a published correction (doi:10.1039/c7cs90048a); [34] has an erratum (doi:10.1002/lpor.201200505); [20] has an erratum (doi:10.1103/revmodphys.89.029901). None bears on a claim. [23] omits the journal name (Nanoscale).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] | Benchmark for σ(RT) | p. 6 | matches | medium |
| [7] | Sole or main support: Ea–gap relation, band-like transport, τs comparison | pp. 7, 10 | matches | high |
| [12] | Support for "disparities for ostensibly identical materials" | p. 3 | matches | medium |
| [14] | Basis of the mixed-valence hypothesis | p. 10 | matches | high |
| [15], [16] | "most 2D c-MOFs are intrinsically metallic" | p. 3 | matches | high |
| [18] | Synthesis method | p. 4 | matches | medium |
| [19] | Gap of Fe MOF | p. 7 | matches | high |
| [22]–[25] | Metals show negative photoconductivity | p. 8 | matches | medium |
| [26] | Drude-Smith model | p. 8 | matches | low |
| [27] | Disorder-induced gap | p. 10 | matches | medium |
| [28] | Out-of-plane metallicity precedent | p. 11 | matches | medium |
| [31] | Half-metals in quantum computing | p. 13 | matches | medium |

Other references, background, low priority, records match: [1]–[5], [8]–[11], [13], [17], [20], [21], [29], [30], [32]–[40].

Incomplete citations: none found as placeholders.

Work not cited that a reader would expect:

- Clough et al., J. Am. Chem. Soc. 139, 10863 (2017), doi:10.1021/jacs.7b05742, reported metallic conductivity in Co THT MOF; it was retracted (notice doi:10.1021/jacs.4c13151, lost electrical contact on cooling).
- Its Fe THT follow-up (2019), doi:10.1021/jacs.9b06898, is also retracted (notice doi:10.1021/jacs.5c00681).

These are the direct "metal or semiconductor" reports for two of the four materials studied; the paper discusses neither the reports nor their retraction.
