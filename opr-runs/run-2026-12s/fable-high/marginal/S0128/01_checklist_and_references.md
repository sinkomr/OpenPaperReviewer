# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: powder X-ray diffraction; SEM-EDX; SQUID-VSM magnetometry with Arrott-plot analysis; lock-in thermography (LIT) of the Ettingshausen effect; Seebeck coefficient and resistivity (ZEM-3); thermal conductivity from laser flash, DSC and density; Hall effect in a PPMS with a home-made heater; a semi-phenomenological Ginzburg–Landau and Kubo calculation.

Ad hoc items were written for the three techniques the headline rests on: the LIT Ettingshausen measurement (P-22, P-23), the anomalous Hall and Nernst decomposition with its test of the Mott relation (P-24, P-25), and the fluctuation calculation (P-26). One further item on thermometry across instruments (P-27) has no benchmark source and is marked as unverified judgement. No ad hoc items were written for XRD, SEM-EDX, the ZEM-3 or the laser-flash measurements, which are used in a routine way.

Dropped: C-CONTROLS item 2 (randomization and blinding) as a requirement on allocation, which does not apply to a four-sample materials study; its part about analysis choices is covered by P-20.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 11 |
| P-2 | Is the analysis described in enough detail to repeat (LIT conversion to S_xy, heat-diffusion fit, ρ_AHE extraction, model integrals)? | C-AVAILABILITY 2 | pp. 4–5, 8–11 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | T_C values p. 3; Figs. 3g, 4; Extended Data Figs. 2–4 |
| P-4 | Are uncertainties propagated into S_xy, S_I, S_II and α_xy (κ_xx, dimensions, ρ_AHE, S_xx, ρ_xx, temperature)? | C-UNCERTAINTY 2 | Fig. 4 |
| P-5 | Is the calibration of each instrument described (infrared thermometry, Hall heater thermocouple, magnetometer oven)? | C-UNCERTAINTY 3 | pp. 8–9 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | a = 0.6 sample; Fig. 3g |
| P-7 | Is every ordinary alternative to the headline interpretation tested by a measurement, not only argued against? | C-CONTROLS 3 | pp. 5–6 |
| P-8 | Is each processing step between raw data and plotted result described (H-odd extraction, f → 0 extrapolation, conversion to S_xy, Arrott fits, linear Hall fits)? | C-PROCESSING 1 | pp. 4, 8–9 |
| P-9 | Are unprocessed data shown for the results that carry the headline? | C-PROCESSING 2 | Fig. 3c–g; Extended Data Figs. 2, 4 |
| P-10 | Do the features the claims rest on survive reasonable changes of processing (plot window, fit range, definition of ρ_AHE, field at which quantities are compared)? | C-PROCESSING 3 | Fig. 4; Extended Data Fig. 4 |
| P-11 | For the tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Title; pp. 5–7 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Fig. 4 |
| P-13 | Does each conclusion in the abstract and summary correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 7 |
| P-14 | Does any value lie beyond an established limit or far from literature values without comment (T_C of MnSb, magnitudes of S_xy and α_xy)? | C-EVIDENCE 4 | p. 3; Fig. 4 |
| P-15 | Are the same samples, values and units used throughout, and do all samples named carry data? | C-CONSISTENCY 1 | Abstract; pp. 3–5; Fig. 4 |
| P-16 | Can derived numbers be recomputed from the values given (S_II, α_xy, the model curve, A_odd/j)? | C-CONSISTENCY 2 | Figs. 3, 4; Extended Data Figs. 3–5 |
| P-17 | Does each figure show what the text says, with axes and units that allow a check? | C-CONSISTENCY 3 | Figs. 3, 4; Extended Data Figs. 4, 5 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 4a vs 4b; Extended Data Fig. 4a vs 4b |
| P-19 | Is the number of independent samples behind each result stated? | C-STATISTICS 1 | Methods; Fig. 4 |
| P-20 | Are analysis choices disclosed (which samples and temperature range are shown, fit ranges, parameter choices)? | C-STATISTICS 3 | Fig. 4c; p. 11 |
| P-21 | Is the scatter of the data in keeping with the stated measurement and error bars, and is the peak significant against them? | C-STATISTICS 2, 4 | Figs. 3g, 4 |
| P-22 | LIT: is the conversion from the steady-state amplitude to the Ettingshausen and Nernst coefficients stated (temperature difference from the amplitude, definition of the current amplitude, κ, length along the heat current), with the heat-equation fit and its boundary conditions? | ad hoc; benchmark [C-002], [C-003] | pp. 4–5, 8 |
| P-23 | LIT: is the magnetization state during the measurement taken into account (saturation at the applied field, field-induced magnetization near and above T_C)? | ad hoc; benchmark [C-003] | pp. 4, 8; Fig. 4 |
| P-24 | Hall and Nernst comparison: are the two effects compared for the same magnetization state and field, as in the benchmark test of the Mott relation? | ad hoc; benchmark [C-001] | p. 5; Extended Data Fig. 4 |
| P-25 | Mott relation: is the test made on α_xy against the energy derivative of σ_xy (or its scaling form), and not on proportionality of S_xy to ρ_AHE alone? | ad hoc; benchmark [C-001], [C-010] | p. 5 |
| P-26 | Fluctuation calculation: does the calculated α_xy carry the dependence on field or magnetization that a Nernst response needs (benchmark: fluctuation α_xy computed to linear order in field)? | ad hoc; benchmark [C-004] | pp. 9–11 |
| P-27 | Are the temperature scales of the instruments combined point by point near T_C cross-checked? | ad hoc; unverified judgement, no benchmark source opened | pp. 8–9; Fig. 4 |

## Part B: Reference triage

Record checks used the method's `verify_citations.py` on a list of the 58 references with DOIs found through Crossref (the paper prints no identifiers except the arXiv link of ref. 52). Result: 52 records match; the items below differ or carry a notice.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 31 Miyasato et al., PRL 99, 086602 (2007) | Theoretical basis: Mott relation for AHE and ANE | p. 2; p. 5 | matches | none | high |
| 32 Pu et al., PRL 101, 117208 (2008) | Theoretical basis: Mott relation; also "expected to also influence the Nernst effect" | p. 2; p. 5; p. 6 | matches | none | high |
| 10 Miura et al., APL 115, 222403 (2019) | Basis of the LIT method and of the sign assignment | p. 3; p. 4 | matches | none | high |
| 13 Miura et al., APL 117, 082408 (2020) | Basis of the high-temperature LIT method and of the sign assignment | p. 3; p. 4 | matches | none | high |
| 54 Ussishkin, PRB 68, 024517 (2003) | Theoretical basis: diagrammatic calculation followed for α_xy^SFNE | p. 6 | matches | none | high |
| 53 Fisher and Langer, PRL 20, 665 (1968) | Theoretical basis: spin-fluctuation transport anomalies | p. 6 | matches | none | high |
| 35 Takei, Cox and Shirane, Phys. Rev. 129, 2008 (1963) | Support for the solid solution and magnetic structure; XRD reference pattern | p. 3; Fig. 2 | mismatch: authors printed as "Ki, W. J. T., Cox, D. E. & Siiirane, G."; the record has W. J. Takei, D. E. Cox, G. Shirane | none | high |
| 52 Francis et al., arXiv:2511.20962 (2025) | One of several supports for α_xy anomalies from other origins; sole citation for "the Kubo formula" | p. 6; p. 10 | matches | none | high |
| 51 Kolincio et al., PNAS 118, e2023588118 (2021) | One of several supports: anomalies from chiral spin fluctuations | p. 6 | matches | correction on the record, doi:10.1073/pnas.2118471118 (content not read) | medium |
| 9 Sakai et al., Nat. Phys. 14, 1119 (2018) | One of several supports: breakdown of the Mott relation, Berry-curvature anomaly | p. 2; p. 6 | matches | none | medium |
| 36 Polash et al., J. Mater. Chem. C 8, 4049 (2020) | Comparison: T_C trend with Cr content; magnon drag in this system | p. 3; p. 5 | matches | correction on the record, doi:10.1039/d1tc90030g (content not read) | medium |
| 44 Min et al., APL 128, 242403 (2026) | Comparison: ordinary Nernst effect negligible in (Mn,Cr)Sb films | p. 5 | matches | none | medium |
| 45 Kim et al., J. Phys. D 59, 275001 (2026) | Comparison: same | p. 5 | matches | none | medium |
| 14 He et al., Joule 5, 3057 (2021) | Support: magnon-drag α_xy in MnBi, limited to low temperature | p. 5 | matches | none | medium |
| 58 Ullah and Dorsey, PRB 44, 262 (1991) | Basis of a method choice: complex damping Γ = Γ1 + iΓ2 | p. 10 | matches | none | medium |
| 57 Zhang, PRB 51, 3632 (1995) | Basis of a method choice: anomalous-velocity form of the vertex | p. 10 | matches | none | medium |
| 49, 50 Fote et al. (1973); Tsujii et al. (2019) | Support: spin-fluctuation anomaly in the Seebeck effect | p. 6 | match | none | medium |
| 40–43 | Justify the choice of LIT over a direct Nernst measurement | p. 4 | 40, 42, 43 match; 41 not found under the DOI tried (doi:10.1103/PhysRevApplied.23.064061), record not otherwise checked | none | medium |
| 55, 56 Coleman (2015); Mahan (1981) | Textbooks for the Gaussian action and analytic continuation | pp. 9–10 | 55 matches; 56 mismatch in year: the record found (Springer, doi:10.1007/978-1-4613-1469-1) is the 1990 edition | none | low |

### Background, low priority

Refs. 1–8, 11, 12, 15–30, 33, 34, 37–39, 46–48: records match except: ref. 3 (the record found for "Thermoelectrics Handbook: Macro to Nano" carries a 2018 online date against the cited 2006 print edition); ref. 5 (first author indexed as "v. Ettingshausen"); ref. 42 (the reference prints the author twice, "Smith, A. W. & Smith, A. W."; the record lists Smith and one more author). Notices: corrections exist on the records of ref. 12 (doi:10.1038/s41586-020-2584-2), ref. 22 (doi:10.1063/1.122438) and ref. 38 (doi:10.1038/s41586-018-0248-2); none of these is leaned on by a claim. Ref. 49 prints an author as "Schiirmann" (a character-recognition form of Schürmann). Two lookups (refs. 34, 48) failed once on rate limits and matched on a second run.

### Incomplete or placeholder citations

- p. 10: "We compute α_xy^SFNE using the Kubo formula52": ref. 52 is an experimental preprint on SrRuO3 that contains no Kubo-formula derivation (full text searched). The number is probably meant to be another reference.
- Extended Data Fig. 5 caption: "Eq. (12)" does not exist.
- The abstract names phonon drag; refs. 33 and 34 are cited for it in the introduction only, and the body never returns to it.

### Relevant work the paper does not cite

None is listed. A reader would expect a discussion of the anomalous Hall and Nernst response to field-induced magnetization in the critical region; the paper's own refs. 32 and 52 already bear on it (see `04_references/ref_32.md` and `ref_52.md`), so no additional source is brought in.
