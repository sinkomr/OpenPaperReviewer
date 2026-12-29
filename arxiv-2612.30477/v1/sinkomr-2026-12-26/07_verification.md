# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Erratum to ref. 47, Nano Research 17, 2204 (2023) | metadata | could not open | none | added to the table; statement marked unverified; no verdict rests on it |

Valid: C-001 to C-012 (12 sources). Records of all 12 matched by DOI lookup (verify_citations.py; two titles compared by hand because of subscript markup). Quotations of C-002 to C-005, C-007, C-010, C-011 matched against the arXiv copies; C-006, C-008, C-009, C-012 against the OpenAlex abstracts; C-001 against the Zenodo abstract. C-001 full text: Zenodo file restricted and OpenAlex lists no open copy.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, A-06, 1L heights (Fig. S7a) | 0.9, 1.4, 2.4, 2.9, 1.5, 3.2 nm; span 2.3 nm, about four layers | same | 3.2 - 0.9 = 2.3; 2.3/0.59 = 3.9 | yes |
| D-07, day-3 oxide | 0.2 nm (0.13-0.29) | 0.20 (0.13-0.29) | 0.57 ln(1 + 0.82 R), R = 0.5 (0.3-0.8) | yes (R itself is a rough reading) |
| D-04 | 1.3 nm (1.1-1.6); 1.5-2.5 nm needs R about 16-100 | 1.26 (1.09-1.63); R 16-97 | same formula, R = 10 (7-20) | yes; ranges overlap slightly |
| G-03, G-04, SP shifts | predicted +0.16, -0.06 V; observed +0.08 V then "fall of 0.15 V from the maximum" | predicted agrees; comparable observed values are +0.08 and -0.085 V against day 1 | 5.10 - 4.94; 5.10 - 5.16; Fig. S7b | no: the comparison mixed baselines; corrected |
| D-09 | Boltzmann factor 4e-21 | 5e-21 at 1.2 eV; not a meaningful test (a reaction energy, not a barrier with a prefactor) | exp(-1.2/0.0257) | removed |
| E-04 | about 60% | 62% | (0.19-0.11)/(0.19-0.06) | yes |
| E-03 | two to four layer spacings | 1.7-4.2 | 1.0 to 2.5 nm over 0.59 | yes, about |
| F-01 | 0.54 nm, 9% below | 0.53-0.54; 9% | 0.54/0.59 | yes |
| F-05 | about 0.1 meV per atom | 0.10 | 9.2/89 | yes |
| G-08, A-03 | 0.61, 1.83, 3.18 nm | printed in Fig. S4c | read | yes |

## 3. Quotations

All 49 claim texts were matched against the paper text: 42 exact, 3 as words only (B-02, G-03, G-09), 4 not found (D-02, E-02, E-04, E-06). The seven were checked by eye: the differences are line-end hyphens, blank lines and page numbers inside the sentence. G-03 had dropped "In the proposed model," and G-05 had dropped "Supported by DFT modeling, we propose a thickness-dependent oxidation model in which"; both hedges change the force of the claim and were restored. The final build_claims.py run reports the warnings that remain.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. Verdicts, severities and confidences in the synthesis table were updated for every changed claim. Before this phase run.json gave citation verification "partial" while the synthesis said "all"; both now read partial.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | "Topographic stability" means no morphological change, and the paper itself reports the height variation | no | verdict raised to Supported, severity removed; heights stay under A-06 (Minor) | p. 8 defines stability by the absence of protrusions, holes and breaks (Figs. S1, S2, S3a,b); p. 9 reports the height variation and says the 1L does not remain unchanged. The morphological conclusion survives |
| C-02 | Fig. 1l,m halo only around the thick flake; SI says 1L neighbourhood "largely unchanged" and features are absent far away | partly | answered with evidence (Fig. S3g bumps beside the 1L); kept Major; "no far-field image" wording corrected | does not answer "only near FL ... not in proximity to 1L" |
| D-07 | Fig. S8c shows an oxygen edge growing with thickness; no conclusion in the Conclusions uses STXM | no | verdict raised to Partially Supported; severity lowered to Minor | Fig. S8c answers the doubt that the signal is oxygen; the thickness dependence in the abstract and p. 29 rests on AFM (Figs. 1, S3a,b, S4), so every conclusion stands with a caveat on the volume explanation |
| D-09 | The claim is about what accompanies substitution, not its rate; XPS shows Ta-O does form | partly | severity lowered to Minor | Fig. 2a and p. 13 (Ta-O forms; oxidation slows) and p. 29 (few-layer pathway does not depend on a rate): the sentence stands with the barrier stated. The barrier is kept under G-03 |
| E-06 | Fig. S9 progressive removal; a large 1L imaged (Fig. 4e); 0.3 nm step explained by graphene (pp. 20-21) | no | answered in the block; kept Major | control of depth and the 1L assignment are not shown by these |
| F-04 | DFT with graphene reproduces a distortion; free-standing model gives the Star of David | no | verdict raised to Partially Supported; kept Major | pp. 22-23, Fig. 4f,g, Fig. S12a,b make graphene plausible; they do not establish "most likely" |
| F-06 | Same height-map method matches bulk STM (Fig. S12b,c) | no | answered in the block; kept Major | a match by eye for one image still is not a simulated STM test |
| G-03 | Worded as a proposed model throughout (pp. 27-29) | partly | answered; hedge restored to the quotation; size comparison corrected; kept Major (headline) | the hedge does not supply the DFT support the paper claims beyond compatibility |
| G-04 | Only "consistent with" is claimed, and the DFT limits are stated | no | verdict raised to Supported | p. 28 states the omissions and calls the comparison qualitative; Fig. 5h and Fig. S7b agree in sign and rough size |
| G-05 | A proposal, hedged with "may" and "plausible" | partly | answered in the block; kept Major (headline) | abstract says the model is supported by DFT, and the substrate part is untested |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 judged height stability the claim does not assert | judged as morphological stability | group_A, synthesis, methods | A-05 | Partially Supported (Major) to Supported |
| 2 | G-04 faulted a consistency statement for not identifying a phase; SP sizes compared on mixed baselines | rewritten | group_G, synthesis | G-04, G-03 | Partially Supported (Major) to Supported |
| 3 | D-07 did not weigh Fig. S8c | rewritten | group_D, synthesis, methods | D-07 | Unsupported (Major) to Partially Supported (Minor) |
| 4 | D-09 severity too high; unhelpful Boltzmann figure | lowered; figure removed | group_D, ref_39, synthesis | D-09 | severity Major to Minor |
| 5 | F-04 did not count the DFT offered with the claim | rewritten | group_F, synthesis | F-04 | Unsupported to Partially Supported (Major) |
| 6 | C-02 missed bumps beside the 1L and said no far-from-flake data were shown | corrected | group_C, synthesis | C-02 | no |
| 7 | F-06 and E-06 did not answer the paper's own support (S12b,c; S9, Fig. 4e, graphene explanation of step height) | added; E-06 comparison with AFM height, which the review calls unreliable, removed | group_E, group_F, synthesis | E-06, F-06 | no |
| 8 | G-03 and G-05 quotations dropped the paper's hedge | restored | registry, group_G, synthesis | G-03, G-05 | no |
| 9 | Erratum mentioned without a citation entry | C-013 added, unverified | citations, checklist, synthesis | none | no |
| 10 | Checklist close-out still pointed at A-05 for P-10 | updated | methods | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013, the erratum to ref. 47: only the statement that an erratum exists. No verdict or finding rests on it.
