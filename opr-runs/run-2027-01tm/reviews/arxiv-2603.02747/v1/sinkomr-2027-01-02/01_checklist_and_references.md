# Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal time-of-flight inelastic neutron scattering (ad hoc items), DFT+U with RPA (ad hoc), DFT+DMFT with topological invariants (ad hoc).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do title, abstract, text and figures agree on what the state is? | C-CONSISTENCY | abstract, pp. 3, 7 |
| P-2 | Do figures show what the text says, with labelled axes? | C-CONSISTENCY | Figs. 1-4 |
| P-3 | Are data and code available? | C-AVAILABILITY | p. 12 |
| P-4 | Are supplementary items available? | C-AVAILABILITY | Figs. S1-S8 |
| P-5 | Are processing steps and settings described? | C-PROCESSING | methods |
| P-6 | Are temperature comparisons made on chi'', with the thermal factor removed? | ad hoc; benchmark Xu, Xu and Tranquada (2013), C-007 | Figs. 2, 3 |
| P-7 | Is the background measured or modelled, and unprocessed data shown? | C-CONTROLS, C-PROCESSING | Figs. 2, 3 |
| P-8 | Is magnetic character established against phonons and background? | ad hoc; benchmark C-007 | Figs. 1, 2 |
| P-9 | Are absolute normalisation and form factor handled? | ad hoc; benchmark C-007 | methods, Figs. 1, 2 |
| P-10 | Do error bars and point scatter fit the statistics? | C-STATISTICS, C-UNCERTAINTY | Fig. 3 |
| P-11 | Do quoted energies carry uncertainties and rest on shown fits? | C-UNCERTAINTY | pp. 4-5 |
| P-12 | Is theory compared quantitatively, with fitted parameters declared? | ad hoc (RPA); benchmark Song et al. (2021), C-006 | pp. 5-6 |
| P-13 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, discussion |
| P-14 | Are ordinary alternatives tested? | C-CONTROLS, C-EVIDENCE | D, F claims |
| P-15 | Is analytic-continuation uncertainty given? | ad hoc (DMFT); unverified judgement | Fig. S7 |
| P-16 | Is the result robust to U, double counting and temperature? | ad hoc (DMFT); unverified judgement | Fig. 4 |
| P-17 | Is the gap checked over the whole zone and all four Z2 indices computed? | ad hoc; benchmark Fu, Kane and Mele (2007), C-008; Wang and Zhang (2012), C-009 | Fig. 4 |

Dropped: sample-size and blinding items of C-STATISTICS and C-CONTROLS that concern subjects or randomisation.

## Part B: Reference triage

Records were checked against Crossref/OpenAlex by DOI (found by title search, since the paper prints none). "notices none" means the record looked up carried no retraction flag.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [33] Sato 1995 | prior excitations; absolute normalisation | pp. 3-4, 8 | matches | high |
| [34] Kadowaki 1994 | prior excitations | pp. 3-5 | matches | high |
| [32] Mason 1992 | prior gap | pp. 3-5 | matches | medium |
| [19] Izawa 1999 | metallic ground state | p. 3 | matches | high |
| [20] Terashima 2002 | metallic ground state | p. 3 | matches | high |
| [39] Song 2021 | source of factor 60 | p. 5 | matches | high |
| [41] Wang and Zhang 2012 | basis of invariant | p. 7 | matches | high |
| [3] Dzero 2016 | background | p. 2 | matches | medium |
| [28] Chang 2017 | competing topology | p. 3, 8 | matches | medium |
| [29] Yoshida 2019 | competing topology | p. 3, 8 | matches | medium |
| [30] Nam 2019 | band topology | p. 3 | matches | medium |
| [38] Raymond 1998 | in-gap states | p. 5 | matches (DOI 10.1016/s0304-8853(98)00299-6) | medium |
| [40] Takabatake 1992 | 9 K coherence temperature | p. 6 | matches (DOI 10.1016/0304-8853(92)91391-6) | medium |

Background, low priority: all other references; those looked up ([2], [15], [16], [24], [27], [31], [36]) match; the rest not checked.

Incomplete citations: none seen. Uncited work: none that the findings depend on.
