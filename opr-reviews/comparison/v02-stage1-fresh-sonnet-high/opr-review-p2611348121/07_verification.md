# Verification log

Done in a fresh context: no. This tool session had no sub-agent facility, so the whole method (phases 0 to 7) was run in one agent and the verification was done by the same agent that wrote the review. Steps 4 and 5 were done mechanically (a script and recomputation) to reduce the effect.
Web access: yes

## 1. Sources

Sources whose result is error or could not open. No source was found to be misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Oberkampf and Trucano, Verification and validation in CFD, Prog. Aerosp. Sci. 38, 209 (2002) | metadata (Crossref, Semantic Scholar; abstract and full text blocked) | could not open | none | kept as unverified; benchmark of ad hoc item P-22; the P-22 judgement is marked unverified |
| C-013 | JCGM 101:2008, Supplement 1 to the GUM | metadata (Crossref; bipm.org blocked) | could not open | none | kept as unverified; benchmark of ad hoc item P-25; the P-25 judgement is marked unverified |
| C-014 | Erratum to Connors et al., PRB 102, 039902 (2020) | metadata | could not open (content not read) | none | kept as unverified; used only to note that an erratum exists |
| C-015 | Author Correction to Paquelet Wuetz et al., Nat. Commun. (2023) | metadata | could not open (content not read) | none | kept as unverified; used only to note that a correction exists |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012 (11 sources). C-001 to C-009 were read in full text as arXiv versions; C-011 and C-012 as abstracts. Record checks by `scripts/verify_citations.py` on citations.json: 15 matches (one notice on the record of C-015, which is itself the correction notice). A transient lookup failure on one run was resolved on rerun.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Registry C-03; extraction | extents 31, 4 and 1 nm | 31, 4, 1 | 261 - 230; 10 - 6; -156 - (-157) | yes |
| Group A, A-01; extraction | stack sums to 67 nm to the well top and 75 nm at its bottom | 67 and 75 | 15 + 2 + 50; + 8 | yes |
| Group A, A-04 | paper bounds equal [15] Table I bounds | all five equal | P: -5.6 + 0.6 = -5.0, -5.6 - 0.4 = -6.0; T2: 1.33 + 0.27 = 1.60, 1.33 - 0.18 = 1.15; T1: 0.24 + 0.85 = 1.09, 0.24 - 0.60 = -0.36; S: -0.03 + 0.75 = 0.72, -0.03 - 0.43 = -0.46; SS2: 0.005 + 0.048 = 0.053, 0.005 - 0.052 = -0.047 | yes |
| Group A, A-03, A-05; synthesis | 200 µV corresponds to about 10.6 µeV; 20 µV to about 1.06 µeV | 10.6 and 1.06 µeV | 0.053 eV/V x 200 x 10^-6 V = 1.06 x 10^-5 eV | yes |
| Group B, B-02 | P about four times the next gate | 4.2 | 5.6 / 1.33 | yes |
| Group D, D-01 | real lever-arm intervals differ by about a factor 15 (SS2 against T1) | 14.5 | half-widths (1.09 + 0.36)/2 = 0.725 and (0.053 + 0.047)/2 = 0.050; ratio | yes |
| Group D, D-01, C-03 | synthetic tight-tolerance region 22 nm tall, 2 nm by 5 nm across | 22, 2, 5 | 38 - 16; -158 - (-160); 200 - 195 | yes |
| Group E, E-01, E-02 | 2.4 mV against 200 µV is a factor of 12 | 12.0 | 2.4 / 0.2 | yes |
| Group E, E-03; ref_18 | 16 D is about 3.3 eÅ; 8.6 D about 1.8 eÅ; 4.6 D about 0.96 eÅ; 2.6 D about 0.54 eÅ; 0.5 D about 0.10 eÅ | 3.33, 1.79, 0.958, 0.541, 0.104 | D x 0.2082 eÅ per D | yes |
| Group D, D-03 | about 1.8 x 10^7 configurations per orientation; undetectable fractions about 5% (z), 28% (x), 33% (y); detectability ratio about 1.3 to 1.4 | 1.80 x 10^7; 5.5%, 27.7%, 33.3%; 1.31 and 1.42 | 191 x 141 x 67 x 10 = 18 043 770 (x -200 to -10 is 191 values; y 160 to 300 is 141; z 0 to 79 is 80 planes minus about 13 planes for the well and the interfaces, an assumption of mine); counts 1, 5, 6 x 10^6 read from Fig. 4(d) with about 0.5 x 10^6 reading uncertainty; (1 - 0.055)/(1 - 0.277) and (1 - 0.055)/(1 - 0.333) | yes, with the stated assumptions; the denominators are mine, not the paper's |
| Group F, F-02 | 0.84, 0.94, 1.77 µeV/√Hz for 0, 15, 46 nm oxide | as in [2] | read from [2] text | yes |

## 3. Quotations

All 34 claim texts were matched mechanically against the paper text with `scripts/build_claims.py --paper`: 33 exact, 1 not found (B-03). The B-03 mismatch is an extraction artefact: in the plain text the clause "the simulated gate voltage is reduced by 1 mV for each gate for which we are determining the detuning lever arm" is interleaved with the symbols "dipole moment d," on separate lines; the rendered page 3 reads as quoted. Every other double-quoted passage in the review files of 20 characters or more was matched against the text of the paper or of the references read; all matched except: the equation fragment of the detuning relation (now unquoted); the figure row label "Sensor, P, T2, T1, S and SS2" (in Fig. 8, checked on the rendered page 9); two phrases from the abstract of C-011 and one from the abstract of C-012 (read on the OpenAlex record and arxiv.org, not in the downloaded PDFs); the request text in prompt.md; the Crossref title of the erratum; and scare-quoted phrases of the review's own, which were reworded to remove the quotation marks. Locations (page and figure) were checked against the rendered pages.

## 4. Consistency

`scripts/build_claims.py --write` built claims.json from the registry and the blocks, so the two cannot differ; a later run without `--write` reported no differences. The synthesis table (Appendix A) and the source table (Appendix B) were generated from claims.json and citations.json. The verdict counts are 19 Partially Supported, 14 Supported and 1 Cannot Evaluate; severities 12 Major, 8 Minor and 14 none; 6 headline claims, all Partially Supported and Major, consistent with the headline rule. No claim differed between its block, the synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| M-1 / C-03, C-04, C-07 (region not shown to be physical) | Appendix B quantifies the main uncertainties; the synthetic tests show the method works; the acceptance rule is conservative because it accepts any overlap; the abstract hedges with "consistent with" | yes: B-06 and B-07 show Appendix B covers three parameters along one linecut with no combination rule and omits model-form terms; D-01 shows the tests share the simulator; the overlap rule is described as a screening step, with its width unquantified; the review notes the hedge in the abstract for C-04 | none; the findings stay Major (a narrower form stands), not Critical |
| M-2 / A-05 (sensor tolerance unstated) | 20 µV noise threshold is stated and the 200 µV value is from [15] | yes: the 20 µV is used for Fig. 4 and the synthetic tolerance, not stated as the tolerance of the real match; [15] gives only "approximately 200 µV" | none |
| M-3 / C-05, C-06 (bulk versus interface) | The depth range of 6 to 10 nm is 5 nm or more from both boundaries, so the oxide assignment follows | yes: C-05 and C-06 grant this and state that it holds only if the model's vertical accuracy is a few nanometres and interface sites could not be returned | none |
| M-4 / D-01 (same-simulator validation) | Fig. 7 marks the true positions inside the regions | yes: D-01 notes that Fig. 7 marks them and that Fig. 3 does not | none |
| M-5 / A-06 (thermal model) | The lever-arm intervals are those published in [15] with the fit statistics reported | yes: A-04 confirms the numbers; A-06 and B-08 state that the model dependence is not carried through; the fit quality is acknowledged (cost 153 for 167 points) | none |
| B-05 (interpolation) | A mesh test and local mesh refinement were done | yes: B-05 states that the mesh test addresses discretisation and not interpolation of a small difference of potentials | none |
| A-01 (geometry) | The device geometry is that of [15] by construction | yes: A-01 notes the missing validation and the unstated gate stack | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The temperature model of [15] was written without the T_MC exponent | Corrected to TTLF = (TMC^(1+β) + κ VDAQ)^(1/(1+β)) with β = 3 fixed in all fits, after rereading [15] | 03_scrutiny/group_A.md | A-06 | no |
| 2 | The in-plane extent of the tight-tolerance synthetic region was given as 3 nm by 6 nm (grid planes) | Corrected to spans of 2 nm by 5 nm (x -160 to -158, y 195 to 200) | group_C.md, group_D.md | C-03, D-01 | no |
| 3 | A phrase of the paper was attributed to [3] as its own wording | Reworded to what [3] says and the quotation removed | group_C.md | C-03 | no |
| 4 | "wider than here" was asserted for the donor-triangulation region without support | Removed; replaced with what [14] says about resolving power | group_C.md | C-03 | no |
| 5 | An early draft argument that the intersection of six 95% intervals would exclude the true configuration about 26% of the time | Dropped after reading [15]: its 95% bounds come from raising χ² (df = 12) to its 95% point, so their individual coverage is not simply 95%; the review instead states that the final region has no stated coverage | group_B.md (B-07) | B-07 | no |
| 6 | Detectability ratio in D-03 was written as "near 1.3" | Recomputed as 1.3 to 1.4 | group_D.md, 06_synthesis.md | D-03 | no |
| 7 | An overreaching statement about boundary smoothness in B-05 | Reworded to what the paper does not say | group_B.md | B-05 | no |
| 8 | Quotation marks on the review's own phrases | Removed | group_B.md, group_C.md, 02 and 06 files | B-08, C-06 | no |
| 9 | The E-01 statement that the trap maps include the region of C-03 | Reworded: the region lies near the left edge of the maps | group_E.md | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found to be in error). The unverified sources C-010 and C-013 appear only as marked benchmarks for P-22 and P-25 judgements; C-014 and C-015 appear only as notices.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (P-22: that a forward model should be validated against a measured quantity and convergence shown; used in A-01 and B-05 as standard practice), C-013 (P-25: that an acceptance region needs a stated coverage; used in B-07), C-014 and C-015 (the existence of correction notices, not their content). Judgements in A-01, B-05 and B-07 that cite those benchmarks also stand on the paper's own text, which does not show the validation, the interpolation error or a coverage statement.
