# Verification log

Done in a fresh context: no (single agent, no sub-agent tool in this run; the same agent that wrote Phases 1 to 6 did this phase, in the same context, so the check may share that agent's blind spots)
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed here; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Boseggia et al., PRL 110, 117207 (paper's [21]) | metadata | could not open (record only; the record is a different paper from the one the text describes) | none recorded | kept as unverified; the review states only that the locator and the described content differ |
| C-010 | Kukreja et al., PRL 121, 177601 (paper's [49]) | metadata | could not open (record only) | none recorded | kept as unverified; D-09 notes that it was not read |
| C-011 | El Shawish et al. (paper's [63]) | none | could not open; no record found; the locator equals C-010 | none recorded | kept as unverified; stated in the synthesis |
| C-012 | Falcao et al. PRE 66, 011405 (paper's [62]) | metadata | could not open; the DOI for the locator resolves to a different paper (Goetze and Sperl) | none recorded | kept as unverified; stated in the synthesis |
| C-013 | Boseggia et al., JPCM 25, 422202 | metadata | could not open (record only; offered as the likelier target of [21]) | none recorded | kept as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (abstract only), C-008 (8 sources). Each was opened; the quotation in `citations.json` was matched mechanically against the text file of the source (C-001, C-002, C-003, C-006, C-008) or checked by hand where line breaks and hyphenation defeat a plain match (C-004, C-005, C-007). For all eight, the statements in `04_references/` were then compared with the source text; the corrections are in Section 6.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 1, Sec. 3.2 | T3D of 225 and 227 K differ by about 47 sigma | 47.1 | (227 - 225) / (0.03 x sqrt 2) = 2 / 0.0424 | yes |
| Topic 1, C-04 | 0.372 is 1.0 sigma from 0.50 +/- 0.12 | 1.00 | (0.50 - 0.372) / sqrt(0.044^2 + 0.12^2) = 0.128 / 0.128 | yes |
| Topic 1, C-04 | 0.372 is 2.1 sigma from 0.72 +/- 0.16 | 2.10 | 0.348 / sqrt(0.044^2 + 0.16^2) = 0.348 / 0.166 | yes |
| Topic 1, C-04 | 0.372 is 6.4 sigma from 0.668 +/- 0.014 | 6.41 | 0.296 / sqrt(0.044^2 + 0.014^2) = 0.296 / 0.0462 | yes |
| C-03, Topic 3 | 2 beta = 0.372 for beta = 0.186; 0.39 and 0.36 for 0.195 and 0.18 | 0.372; 0.390; 0.360 | 2 x beta | yes |
| Intensity exponents | (1 2 0) 2 beta1 = 0.50 +/- 0.12 and 2 beta2 = 0.72 +/- 0.16; (3 2 -4) 0.668 +/- 0.014 | 0.50 +/- 0.12; 0.72 +/- 0.16; 0.668 +/- 0.014 | 2 x (0.25, 0.06), (0.36, 0.08), (0.334, 0.007) | yes |
| Topic 4, D-02 | slow time at Q1 (about 3000 s) is longer than the 1800 s record | 3000 / 1800 = 1.7 | 30 min x 60 | yes |
| Sec. 3.2, D-10 | tau tripling from 200 to 220 K | 650 / 220 = 2.95 | tau values read from Fig. 4i, +/- 15 percent | yes (about three) |
| D-12, Sec. 3.2 | about 13 orders of magnitude between XPCS and RIXS timescales | 3000 s / 3e-10 s = 1e13; 15 s / 3e-12 s = 5e12 | slow channel against a few hundred ps; fast channel against a few ps | yes (about 13) |
| Topic 2 | changes of 0.1 to 0.35 percent (Ir-O1 and a) | 0.10 percent; 0.35 percent | (1.9645 - 1.9625) / 1.9625; (5.5005 - 5.4815) / 5.4815 | yes (read from figures) |
| Topic 3, C-05 | deviation starts about 100 K above T_N | 107 K | the inset line agrees with data above about 350 K; 350 - 243 | yes (read from the figure) |
| C-05 | exponent uncertainty of 43 percent | 0.426 | 0.11 / 0.258 | yes |
| Fig. 2b | Pk2 width jumps from 0.35 to 0.68 degrees across 200 to 210 K | factor 1.9 | read from Fig. 2b | yes (read from the figure) |

Values read off plots carry the reading uncertainty of the axes; no check against underlying data was possible.

## 3. Quotations

All 52 claim texts were matched mechanically against the text of the paper (`build_claims.py --paper`): 52 exact, 0 as words only, 0 not found. The short quotations from the paper in the synthesis ("through static and time-resolved measurements", "dynamically imprinting critical magnetic fluctuations onto the lattice framework", "remains unexplored", "on single crystals", "scale-invariant", "rigorous", "driven by strong XY anisotropy", and similar) were matched in the same way, and all were found. The figure axis labels quoted ("Delta(dc/dT) (Angstrom per K)", "high-T linear fit") come from the figure renders, not from the text layer, and were checked by eye on the page images. None were mislocated.

## 4. Consistency

A comparison of the 52 rows of Appendix A of the synthesis with `claims.json` (tier, verdict, severity, confidence) found no difference. `claims.json` was built from the registry and the scrutiny blocks with `build_claims.py --write`. Group summaries were re-counted against the blocks: A 3/11/2, B 2/2/1, C 3/3/2 with 1 Cannot Evaluate, D 4/7/1, E 0/1/7, F 0/1/1 (Supported/Partially Supported/Unsupported), totals 12, 25, 14, 1. The Basis lines of the blocks were reformatted so that each entry starts with "paper:" or is a citation id; their content was not changed.

The registry flags ten headline claims and the extraction lists eight headline themes; the registry splits two themes into two claims each (explained in Section 4 of the synthesis). This is not a difference in any verdict.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 (Critical) | The abstract says "suggest" and "possible mechanism", so a hypothesis is all that is claimed. | yes: the claim is hedged but the title says "driving"; headline rule makes an Unsupported headline Critical; confidence set to Medium | none; the narrower form (a hypothesis) is stated in the block as the strongest reading |
| E-02 (Critical) | The pseudospin canting is locked to the octahedral rotation (C-005), so magnetic dynamics necessarily imprint on the lattice. | yes, in the block and Sec. 3.1: locking is a static fact and no lattice dynamics were measured | none |
| C-08, C-09 (Major) | The rotation exponent matches the published order-parameter exponents (0.195, 0.18), which is the test of quadratic scaling. | yes, in Sec. 3.2: the fit defines beta through the assumed relation, and the paper's own intensity exponents (0.50 to 0.67) do not match | none |
| C-05 (Major) | The label on Fig. 3c is a typographical slip; the fit of the c-axis deviation is valid. | partly: the review also relies on the onset about 100 K above T_N, an unstated baseline range and a 43 percent uncertainty on the exponent | none; Unsupported on the merits of the three points taken together |
| A-06, A-07, A-09, A-10 (Major) | The uncertainties are fit uncertainties, not claims of accuracy, and the beta1 value is compatible with 2D XY. | yes, in Sec. 3.2: compatible with 2D XY but equally with the 3D values, so it does not select a class; the 47 sigma difference of the T3D values shows that the fit uncertainties are not the full error | none |
| A-03 (Major) | The assignment of (1 2 0) as in-plane and (3 2 -4) as 3D is standard for this compound and cited. | partly: the parts of C-005 read do not state it and the temperature behaviour is compatible with it; confidence Low | none; verdict stays Partially Supported |
| A-15 (Major) | Two components with different width behaviour are directly seen in Fig. 1g and Fig. 2b. | yes: the components are seen; their assignment to distinct correlations is what is not tested | none |
| D-01 (Major) | A static response at 170 to 180 K and a temperature-dependent response at 200 to 220 K show that the decorrelation is not instrumental. | yes, in the block: this is a partial reference for the (3 2 -4) series; it does not exclude beam heating or dose effects near T3D, and no dose test is shown | none; the statement on cryostat time constants was softened to a judgement |
| D-02, D-08 (Major) | A baseline of 1 is standard for XPCS and is used in [48]. | yes, in Topic 4: standard for completed decays; for the incomplete slow decays it sets the result | none |
| D-05 (Major) | The Q dependence of the fast weight and of the times supports the 2D/3D assignment, and [50] agrees on ordering. | yes: [50] is in a different regime, and the same Q-resolved data could arise from regions or domains | none |
| D-09 (Major) | gamma above 1 is observed in other antiferromagnets (C-003) and soft matter. | yes: precedents are stated and acknowledged; the point is that [59-63] were not all opened, and the interpretation needs the dynamics to be intrinsic | none |
| D-10 (Major) | tau triples over 20 K approaching the transition, which is critical slowing down. | yes: four points with unquantified uncertainties, no scaling against the distance from the transition | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Methods Topic 1 compared 0.334 +/- 0.014 with 0.668 +/- 0.014 as if they disagreed; they are the same quantity (exponent and twice the exponent) | replaced by the accurate statement on the 0.334 +/- 0.007 precision | 05_methods.md | A-09 | no |
| 2 | Methods Topic 3 and 6 said the structural T_N was higher than the RXD value and invoked "three samples" | corrected to 243.26 K against 244 K and to the number of environments | 05_methods.md | C-03, A-11 | no |
| 3 | `ref_24.md` described a "small overshoot" of the correlation length that is not in [24] | replaced by the statement of the fits to BKT and Ising divergences | 04_references/ref_24.md | A-04 | no |
| 4 | `ref_50.md` gave a fluence of about 6 mJ/cm^2 that is not in the source | removed | 04_references/ref_50.md | D-12 | no |
| 5 | `ref_18.md` listed "14 magnetic reflections" and said that (1 2 0) is listed among the reflections; neither was found in the text | removed; limitation restated | 04_references/ref_18.md | A-03 | no |
| 6 | `ref_25.md` and Topic 1 placed the extrinsic sharp component in the ordered phase; in [25] it is in the critical scattering for T_N < T < T_N + 5.5 K | wording corrected, with the point that its application to Pk1 is by analogy | 04_references/ref_25.md, 05_methods.md | A-06, A-15 | no |
| 7 | `ref_61.md` and `ref_50.md` listed "limitations" not found in the source | replaced by "not recorded for the parts read" | 04_references/ | none | no |
| 8 | D-01 block stated that timescales are comparable to cryostat time constants as fact | softened to a judgement | 03_scrutiny/group_D.md | D-01 | no |
| 9 | Basis lines in the blocks gave locations without the "paper:" prefix, so `claims.json` basis entries were not valid | prefix added to each location | 03_scrutiny/group_*.md | all with a basis | no |
| 10 | Synthesis header wording about notices on the paper and the process-listing note | reworded | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none of the sources was marked as an error; the unverified ones are used only as stated).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-009 ([21]): the description of the paper's use of it (locking of the moments, absence of interlayer coupling above T3D) was not checked; used for A-11 context only.
- C-010 ([49]), C-011 ([63]), C-012 ([62]): D-09 and E-06 note that the supports in [49, 62, 63] were not read; neither verdict (both Partially Supported) depends on them.
- C-013: offered only as the likely target of [21].
- The sources [59], [47], [51], [31], [14], [20], [39] and [34] were not opened; they have no entry in `citations.json` because the review does not cite them as outside evidence.
- C-007 was read at abstract level only; the statements about [38] (B-02, E-01, E-02) are limited accordingly, and no Critical verdict depends on it: E-01 and E-02 rest on locations in the paper (Sec. IV B, Sec. IV C) and on C-005.
