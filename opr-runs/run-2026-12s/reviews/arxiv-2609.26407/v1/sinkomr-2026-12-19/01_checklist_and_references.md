# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; no core item was dropped). Techniques the paper uses: sintering and powder XRD; SQUID magnetometry with Arrott-plot analysis; lock-in thermography (LIT) Ettingshausen measurement; conventional Seebeck/resistivity/Hall transport; decomposition of S_xy into S_I and S_II; a Kubo-formula model of fluctuation-driven α_xy. Ad hoc items were written for the LIT-to-Nernst conversion, the in-field/zero-field comparison, the Mott-relation test, T_C and stoichiometry, drag-exclusion, and the model fit. Standard thermoelectric methods (ZEM-3 Seebeck/resistivity, laser-flash κ) and powder XRD got no ad hoc items.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis (A_odd → S_xy, S_I, α_xy, model) described well enough to repeat? | C-AVAILABILITY 2 | pp. 4–5, 8–11 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Figs. 3g, 4; EDF 3, 4 |
| P-4 | Are uncertainties carried into S_I, S_II, α_xy and the model comparison? | C-UNCERTAINTY 2 | Fig. 4 |
| P-5 | Is the calibration of the thermography (emissivity, black ink, window) described and how does it enter S_xy? | C-UNCERTAINTY 3 | p. 8 |
| P-6 | Is there a comparison where the effect should be absent, and is it absent there? | C-CONTROLS 1 | a = 0.6; T ≫ T_C; Fig. 3g |
| P-7 | Were expectations kept from shaping the data (blinding, fixed analysis)? | C-CONTROLS 2 | choice of T_C, SII subtraction, Q, prefactor |
| P-8 | Is every ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | p. 5–6 |
| P-9 | Is each processing step from raw data to plotted S_xy, S_I, α_xy described? | C-PROCESSING 1 | pp. 4–5, 9 |
| P-10 | Is unprocessed data (raw A, φ, thermal images) shown for the headline result? | C-PROCESSING 2 | Fig. 3b–d at three T ranges only |
| P-11 | Do the S_I peak and S_xy tail survive reasonable changes in processing (f-extrapolation, T_C, ρ_AHE definition)? | C-PROCESSING 3 | Fig. 4 |
| P-12 | For tier-3 claims, is evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | claims C-02, E-01, E-03 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Fig. 4 |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 7 |
| P-15 | Does any value lie beyond established limits or far beyond others' best? | C-EVIDENCE 4 | T_C = 480 K; S_xy scale |
| P-16 | Are the same samples, compositions and numbers used everywhere? | C-CONSISTENCY 1 | Abstract vs Fig. 4 vs Fig. 3g |
| P-17 | Can quoted and derived numbers be recomputed from values given? | C-CONSISTENCY 2 | S_II, α_xy, F(Q) |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 4c "both … peak"; text "zero above 500 K" |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Fig. 4a/b/c; Fig. 3g |
| P-20 | Is the number of independent samples per result stated? | C-STATISTICS 1 | all |
| P-21 | Are conclusions based on effect size with uncertainty, not a threshold? | C-STATISTICS 2 | p. 5 |
| P-22 | Were analysis choices (samples shown, Q, prefactor, fit window) fixed in advance or disclosed? | C-STATISTICS 3 | Fig. 4c, Methods p. 11 |
| P-23 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Fig. 4, Fig. 3g |
| P-24 | LIT Ettingshausen to Nernst: is the conversion (Onsager/Bridgman relation with κ_xx, adiabatic vs isothermal conditions, heat-diffusion model) given and checked against a known reference sample? | ad hoc; benchmark: Uchida et al., Nature 558, 95 (2018) [ref. 38] and Miura et al., Appl. Phys. Lett. 117, 082408 (2020) [ref. 13], records only (unverified judgement) | pp. 4–5, 8–9 |
| P-25 | Are S_xy, ρ_AHE and M compared in the same field and the same magnetic state (in-field vs zero-field extrapolated; in-plane vs out-of-plane)? | ad hoc; benchmark: Pu et al., Phys. Rev. Lett. 101, 117208 (2008) [ref. 32], opened | Fig. 4a,b; EDF 2, 4 |
| P-26 | Is a Mott-relation test made with a quantity that the relation actually relates (σ_xy and its energy derivative), not a comparison of S_xy with ρ_AHE? | ad hoc; benchmark: Pu et al. [ref. 32], opened | p. 5 |
| P-27 | Is T_C consistent with the known value for the stoichiometry, and is the transition width/inhomogeneity assessed? | ad hoc; benchmark: Taylor et al., arXiv:1504.07145 (T_C = 577 − 900δ K), opened | p. 3, EDF 2 |
| P-28 | Is the exclusion of magnon, paramagnon and phonon drag tested by measurement (temperature range, S_xx, κ_xx signatures) and consistent with the cited work's range? | ad hoc; benchmark: He et al., Joule 5, 3057 (2021) [ref. 14], opened | p. 5 |
| P-29 | Does the model fit have fewer free parameters than independent features in the data, and does it fail where it should? | ad hoc; unverified judgement (no source) | Fig. 4c, Methods p. 11 |

User concerns: none (standard review, automated run).

## Part B: Reference triage

Record check: identifiers (DOIs, arXiv) were looked up with `verify_citations.py` on 22 references, plus Crossref title queries; the paper gives only one identifier itself (ref. 52). Run result: 20 matches, 1 mismatch (ref. 35), 1 lookup failure (ref. 14, HTTP 429; matched on a second Crossref query, DOI 10.1016/j.joule.2021.08.007).

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 14 He et al., Joule 5, 3057 (2021) | sole support for "magnon-drag … recently reported on α_xy in MnBi" and, with the lifetime argument, for the claim drag is limited to low T | p. 5 | matches (second query) | none found | high |
| 32 Pu et al., PRL 101, 117208 (2008) | one of several supports for the Mott relation holding for ANE; cited for "expected to also influence the Nernst effect" (spin-fluctuation) | pp. 2, 5 | matches | none found | high |
| 36 Polash et al., J. Mater. Chem. C 8, 4049 (2020) | sole support for "trend agrees with the previous report" (T_C of Mn1-aCraSb); also cited for magnon-drag on Seebeck | pp. 3, 5 | matches | correction (doi:10.1039/d1tc90030g) | high |
| 44 Min et al., Appl. Phys. Lett. 128, 242403 (2026) | support for "S_ONE negligible compared with S_ANE" | p. 5 | matches | none found | high |
| 45 Kim et al., J. Phys. D 59, 275001 (2026) | support for "S_ONE negligible" | p. 5 | matches | none found | high |
| 52 Francis et al., arXiv:2511.20962 (2025) | one of several supports for "anomalies in α_xy … also exhibit an anomaly in ρ_AHE with finite values"; also cited for the Kubo formula | p. 5, 10 | matches | none found | medium |
| 31 Miyasato et al., PRL 99, 086602 (2007) | Mott relation / AHE-ANE crossover | pp. 2, 5 | matches | none found | medium |
| 50 Tsujii et al., Sci. Adv. 5, eaat5935 (2019); 49 Fote et al., PRB 8, 2099 (1973) | spin-fluctuation anomaly of Seebeck | p. 6 | match | none found | medium |
| 53 Fisher & Langer, PRL 20, 665 (1968); 54 Ussishkin, PRB 68, 024517 (2003); 58 Ullah & Dorsey, PRB 44, 262 (1991); 57 Zhang, PRB 51, 3632 (1995) | theoretical basis of the model (longitudinal fluctuation scattering; diagrammatic Nernst; Γ complex; anomalous velocity) | pp. 6, 10 | match | none found | medium |
| 38 Uchida et al. Nature 558, 95 (2018); 39 Takahagi et al., Nat. Phys. 21, 1283 (2025); 13 Miura et al., APL 117, 082408 (2020) | basis of the LIT method; sign benchmark | pp. 4 | match | 38: correction (doi:10.1038/s41586-018-0248-2) | medium |
| 51 Kolincio et al., PNAS 118, e2023588118 (2021) | anomaly of α_xy from chiral fluctuations | p. 6 | matches | correction (doi:10.1073/pnas.2118471118) | low |

Background (low priority): refs. 9, 10, 33 and 40 were checked and match. Not checked, because I did not look up their records: 1–8, 11, 12, 15–30, 34, 37, 41–43, 46–48, 55, 56 (low priority, background; none leaned on by a verdict). Ref. 35 (Takei, Cox, Shirane, Phys. Rev. 129, 2008 (1963)) is printed as "Ki, W. J. T., Cox, D. E. & Siiirane, G."; the record exists, the first author and a surname are garbled (mismatch). Ref. 49 is printed "Schiirmann" (record: Schürmann) and ref. 42 "Smith, A. W. & Smith, A. W."; both are citation-form errors. Refs. 36, 38 and 51 have correction notices on their records (see table); their content was not checked against the correction.

Incomplete or placeholder citations: Extended Data Fig. 5 caption refers to "Eq. (12)", which does not exist. No citation in the text lacks an entry.

Relevant work not cited that a reader would expect: a source for the nominal T_C of stoichiometric MnSb. Taylor et al., arXiv:1504.07145, gives T_C = 587 K for nominally δ = 0 polycrystalline MnSb and T_C = 577 − 900δ K (opened in this run).

Reading list for Phase 4: refs. 14, 32, 36, 44, 45 (high), 52 (medium, opened because it is cited for the contrast case), and the outside source Taylor et al.
