# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: time-of-flight inelastic neutron scattering (INS) of magnons on a coaligned assembly (ad hoc items written); temperature-dependent peak fitting (ad hoc). Characterisation by Laue, diffraction and magnetization is covered by core items only.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities (gap, energies, exponents) carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is there a comparison where the effect should be absent or reversed (energy below and above the crossing, strain off)? | C-CONTROLS | Fig. 2 |
| P-4 | Are alternatives to each interpretation tested? | C-CONTROLS | Secs. III B, III C |
| P-5 | Is each processing step (integration windows, background, fits) described, and do results survive changes? | C-PROCESSING | Figs. 2, 4 |
| P-6 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Secs. IV, V |
| P-7 | Do text, captions and figures agree, with readable axes? | C-CONSISTENCY | all figures |
| P-8 | Do separately labelled panels show what their labels say? | C-CONSISTENCY | Fig. 2 |
| P-9 | Does scatter match the stated errors? | C-STATISTICS | Fig. 2(h), Fig. 4(c) |
| P-10 | Is the apparent Dirac gap tested against Q-integration and mosaic broadening? | ad hoc: Do et al., PRB 106, L060408 (C-005) | Fig. 2(b) |
| P-11 | Is the winding intensity compared with the expected 1 ± cos(theta) form, with a stated angle origin and phase? | ad hoc: Shivam et al., arXiv:1712.08535 (C-004) | Fig. 2(f-h) |
| P-12 | Is the temperature exponent fitted to shown energies and linewidths, with its range stated? | ad hoc: Nikitin et al., PRL 129, 127201 (C-007) | Fig. 4 |

Dropped: none of the core cards; the randomisation and blinding question of C-CONTROLS and the sample-size power question of C-STATISTICS do not apply.

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs and arXiv ids that I assigned from the printed reference data (the paper prints few identifiers).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 15 Chen 2018 | gap and mosaic comparison; prior work | p. 2-4 | matches | none | high |
| 17 Chen 2021 | gap and mosaic comparison; weak interlayer exchange | p. 2-4 | matches | none | high |
| 9 Pershoguba 2018 | theory behind T^2 | p. 1, 5 | matches | none | high |
| 30 Nikitin 2022 | T^2 and winding comparison | p. 3-5 | matches | none | high |
| 14 Shivam 2017 | theory behind winding | p. 1, 5 | matches | none | high |
| 31 Do 2022 | integration-width caveat | p. 3 | matches | none | medium |
| 16 Chen 2020 | critical exponent | p. 3 | matches | none | medium |
| 32 Elliot 2021; 33 Scheie 2022; 29 Cai 2021 | winding and gap comparisons | p. 3-4 | matches | none | medium |
| 20 Eto 2025 | finite-temperature theory | p. 1 | matches | none | medium |

Background, low priority: refs. 1-3, 5-8, 10-13, 18, 19, 21-23, 25, 27, 28, 34 (records match); ref. 4 (record matches; carries a publisher correction, doi:10.1103/2pff-xy6n, dated 14 Sep 2026; no claim leans on it); refs. 24 and 26 (the DOIs first guessed by this review did not resolve; Crossref search found 10.1038/s41467-025-60071-2 for ref. 24 and 10.1038/s41598-025-17049-3 for ref. 26, with matching volume and article number).

Incomplete citations: none found.

Relevant uncited work: McGuire et al. 2015 is cited (ref. 6) for growth; its structural result bears on the Laue claim (A-01). No other uncited work is named.
