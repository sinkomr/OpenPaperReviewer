# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review's output files, and had not seen the reasoning behind Phases 0 to 6; the paper and the full texts of refs. [22], [25], [48], [53] were re-fetched and re-read)
Web access: yes (arXiv, Nature, Crossref and OpenAlex reachable; most publisher hosts blocked by the session's proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Lee et al. 2015 (ref. 42) | abstract | could not open (full text) | none | B-05 stays Cannot Evaluate; B-04 stays "consistent with"; status unverified |
| C-011 | Shen 1989 | metadata | could not open | none | pointer only; no verdict rests on it; unverified |
| C-012 | Merlin 1997 | metadata | could not open | none | pointer only; unverified |
| C-013 | Buzzi et al. 2018 | full text (arXiv) | opened; does not say what Phase 5 attached it to | other | citation tags dropped in 05_methods.md and the Phase 1 benchmark cells; status removed |
| C-014 | "Core-card benchmarks (JCGM 100:2008 and others)" | metadata | lumped placeholder, not one source | other | replaced by the FAIR principles (Wilkinson 2016), abstract read; status corrected |
| C-016, C-017, C-018 | Refs. [43], [44], [45] | abstract, metadata, abstract | could not check the quoted frequencies | none | D-05 said they were "cited accurately" without opening them; wording corrected, entries added as unverified |

Changed from Phase 6 by Phase 7 reading: C-006 (ref. 46) and C-007 (ref. 47) were record only; their abstracts were read through OpenAlex and support what the paper cites them for (confirmed, abstract). C-008, C-009, C-010 abstracts were read and support the pointers made in D-10 and B-04 (confirmed, abstract). C-015 (ref. 8) was added: its abstract supports in part the sentence the review mentions in F-03.

Valid: C-001, C-002, C-003, C-004 (full text; the PDFs fetched in this phase are byte-identical to the ones the review used; quotations, the d-ratio 1 : -1.1 : 1.2, the 12.9 uC/cm2 and 16.5 deg values, the 14 per cent tensor decrease, the 0.12 and 0.29 ps decay times, the sub-3 per cent reflectance control, the 1.5 eV absorption peak and the 1.1 eV charge-transfer peak were each found in the text), C-006, C-007, C-008, C-009, C-010, C-015 (abstract level) (10 sources). The record check (scripts/verify_citations.py) matched all 17 non-removed entries on first author and year; the title check "not found" for C-002, C-004 and C-018 is markup in the record title and was compared by hand.

Record check of the paper's own list: Phase 1 matched all 55 records, after resolving ref. 8 to its Nature Communications record (the first lookup, a Research Square preprint, had a different first author) and ref. 16 to the Nature record. Two records carry Crossref correction notices (refs. 31 and 51), reasons not read; neither supports a claim judged here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | q(0 0 9) = 2.252 Å-1; Δc/c = 0.049 per cent; Δc = 0.0123 Å | 2.252 Å-1; 0.049 per cent; 0.0123 Å | 2π × 9 / 25.11; 1.1e-3 / 2.2519 = 4.88e-4; × 25.11 Å | yes |
| B-05 | 100 nm / 15 ps = 6.67 nm/ps; 100 nm / 5.88 = 17 ps | same | direct division | yes |
| A-04 | "a 15 per cent change moves the comparison ... to a difference of the same size as the one reported" | 5.67 or 7.67 nm/ps, that is -3.6 or +30 per cent against 5.88 | 100 × (1 ∓ 0.15) / 15 | no: wording was loose; corrected |
| 05_methods Topic 6 | q(1/3 1/3 14.5) = 3.83 Å-1 | 3.827 Å-1 | sqrt[(4π/(√3 × 3.44) × √(1/3))² + (2π × 14.5/25.11)²] = sqrt(1.482 + 13.166) | yes |
| D-02 | f = 1/715.9 fs = 1.397 THz; 7 fs rms is about 3.5° | same | 1/715.9e-15; 360 × 7/716 | yes |
| D-03 | resolution about 0.3 THz; natural width about 0.8 THz | 0.29 THz; 0.77 THz | 1/3.5 ps; 1/(π × 0.41 ps) | yes |
| D-04 | 0.029 THz; 1.4 THz about 48 times | 0.0294 THz; 47.6 | 5.88 nm/ps / (2 × 100 nm); 1.4/0.0294 | yes |
| D-07 | phase 0.057, amplitude change 0.16 per cent, intensity 0.3 per cent; superlattice phase 0.09 | 0.0565; 0.16 per cent; 0.32 per cent; 0.091 | 2π × 9 × 0.001; (0.0565)²/2; 2π × 14.5 × 0.001 | yes, as arithmetic; the physical assumptions (symmetric antiphase breathing, Fe only) are the reviewer's and are stated there |
| D-08 | uexc = -g(η0 - η)/K | same | ∂F/∂uIS = K uIS + g(η0 - η) = 0 | yes |
| C-01 | 10-90 per cent rise of a 100-fs FWHM Gaussian is about 0.11 ps; 25 to 35 per cent intensity is 13 to 18 per cent amplitude | 0.109 ps; 13 to 19 per cent | 2 × 1.2816 × 100/2.355 fs; 1 - √0.75 = 12.7 and 1 - √0.65 = 19.4 | rise yes; amplitude range corrected from 18 to 19 |
| E-05 | plateau -0.24 is about 13 per cent in amplitude | 12.8 per cent | 1 - √0.76 | yes |
| B-08 | 88 per cent; 17 per cent and 45 per cent remaining at 100 ns | 88.5; 17.4; 45 | 1.15/1.3; 0.2/1.15; 0.27/0.6 (readings checked on a 300-dpi render of Fig. 2) | yes |
| A-05, E-01 | 38 per cent of the low-temperature intensity at 300 K; -0.6 and -0.65 need 41 and 46 K; α_c = 1.2e-5 per K | 11.5/30.5 = 38 per cent; 41 K and 46 K; 1.19e-5 | heat_estimate.py re-run, reading of SI Fig. 2b re-checked on a 300-dpi render | yes |
| E-01, Topic 3 | 45 to 150 K from an energy estimate; 0.06 photons per Fe | 44 to 148 K; 0.064 | 3.7 mJ cm-2 × (0.4 to 1) / (100 nm × 2.5 to 3.4 J cm-3 K-1); photons per Fe in 100 nm | yes (assumptions are the reviewer's and are labelled) |

## 3. Quotations

All 52 claim texts were compared with the paper's text by a mechanical match that ignores line-break hyphenation: 48 matched exactly. A-06 and B-04 are split by a page break or a figure caption, and B-07 by line and page breaks; D-13 differs only by the hyphen in "charge-order" lost at a line break. All four were compared with the PDF by hand and are verbatim. Locations of the claims in the Major findings and the quotations inside the blocks ("partial melting of the same in-plane charge order ... rather than a loss of the polarization as a whole", "intrinsically more sensitive", "faster than the ions can move", "already entered the relaxation regime", "more than an order of magnitude before", "this same fluence", "applies equally") were found at the pages stated. Figure readings behind the Major findings (Fig. 2a, 2c, 2d, 2e, Fig. 3a,b, SI Fig. 2b) were re-read on 300-dpi renders and agree with 00_extraction.md within the stated reading uncertainty. Not changed.

One claim text, B-07, contains an explicit definition ("Δq reaches its instrument-broadened extremum within the first ~200 ps and then recovers gradually ..."); see the correction below.

## 4. Consistency

After the corrections below, `build_claims.py --write` rebuilt `claims.json` from the registry and the blocks (52 claims; no problem reported), and `validate_review.py` compared the synthesis table, the counts and the run record. Before the corrections no claim differed between block, synthesis table and registry; the two changed verdicts (B-07, D-11) were changed in the block, the group summary and the synthesis table together. The group summaries for B and D were recounted.

Registry flags: Phase 0 listed H6 to H11 (F-02, E-05, F-03, D-07, D-10, A-03) among the "headline claims" of the title, abstract and conclusions, while the registry follows Phase 2's wording ("the claims the title and abstract depend on") and flags nine. F-03, D-07 and E-05 are not in the abstract, so their non-headline flag is kept. Had F-03 or D-07 been flagged headline, the headline rule would make each Critical; that is a judgement for the reader and is mentioned here for that reason.

## 5. Defence pass

Severity of each Major finding re-rated on the rubric's tests (Critical: a headline claim does not stand in any form; Major: a headline claim or a substantial conclusion must be narrowed or given evidence it lacks, but survives; Minor: a caveat after which every conclusion stands). For a headline claim judged Partially Supported the rubric's headline rule gives Major. There is no Critical finding.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The sentence defines the relaxation regime itself: the extremum is reached within about 200 ps and the shift then recovers gradually; Fig. 2d shows exactly that. The two experiments differ in geometry, so their amplitudes need not match. | partly: the block already named the geometry as an alternative, but still called the sentence Contradicted | verdict lowered from Contradicted to Partially Supported; severity kept Major | p. 14-15 ("Δq reaches its instrument-broadened extremum within the first ~200 ps and then recovers gradually and continuously"), Fig. 2d, Methods pp. 25-26. The part shown is the extremum and slow recovery in Fig. 2d. What is not shown is that this continues the relaxation from the 15-ps maximum of Fig. 2a (Δq at 0.2 ns, -1.3e-3, exceeds -1.1e-3 at 15 ps and -0.75e-3 at 50 ps at the stated same fluence; SI p. 9 says the SR data "reproduce the picture" of the XFEL data). The finding still bears on B-08, so Major stays |
| B-08 | The lattice peaks at 15 ps (Fig. 2a) and the charge order at about 1 ns (Fig. 2e); different geometries change amplitudes, not timescales. | yes, B-08 block: within Fig. 2d alone the lattice peaks near 0.2 ns and is at 88 per cent of that at 1 ns, against a charge-order plateau from 0.4 ns | none | p. 23 and Figs. 2d, 2e; the reply fails within a single experiment, so no cross-experiment scaling is needed |
| C-02 | The paper says the decay continues for tens of ps to ns, so "collapse" means the initial step; the fit with the instrument response is given in Methods p. 28 and Fig. 3a. | yes, C-02 block (Partially Supported because the narrower form, an initial 7 to 10 per cent step, is what is shown) | none; Major follows from the headline rule | Abstract; p. 14; Fig. 3a. The initial-step reading is the narrower form that stands |
| C-03 | The body text itself says SHG reflects partial melting of in-plane order, not the polarization as a whole. | yes, C-03 block quotes it and notes the abstract is stronger than the body | none | p. 14; the abstract wording is what is narrowed |
| C-09 | Ref. [25] ties SHG to charge-order correlation length and Fig. 2c is on a plateau after 1 ps. | yes, C-09 and Topic 4 (ref. [25] shows SHG falling with lost c-axis correlation; Fig. 2c has a dip to -0.35 and partial recovery in the same window as the superlattice oscillation; the paper itself concedes the "partial recovery within ~1 ps", p. 18) | none | p. 18 and Fig. 2c |
| D-05 | The paper only says the frequency correspondence "suggests" a shear motion. | yes, D-05 block: the hedge is in one sentence, while p. 23 and the abstract treat it as established | none | p. 17 versus p. 23 |
| D-07 | (0 0 9) is "appreciably sensitive" to breathing and no oscillation is seen in position, height or width (SI Note 3). | yes, D-07 block gives a structure-factor estimate (second order for symmetric antiphase breathing) with its assumptions; the arithmetic was recomputed here | none; the estimate is the reviewer's and is labelled | p. 17, SI p. 9 |
| D-09 | Fig. 2c shows η flat after 1 ps. | yes, via C-09 | none | p. 18, Fig. 2c |
| D-13 | The abstract says "consistent with", a hedged claim, and a cosine phase supports the displacive picture. | yes, D-13 and D-10 blocks | none | Abstract; p. 19. The hedge is kept in the verdict (Partially Supported) |
| E-01 | The superlattice decays on 0.1 to 1 ns while the lattice relaxes; the Methods describe the thermal state only implicitly. | yes, E-01 block with the temperature estimate; the arithmetic was recomputed here | none | p. 15, 21-22; SI Fig. 2b |
| E-02 | The paper says the charge-hopping picture is "suggesting" and lists the needed measurements as future work (p. 22). | yes, E-02 block; the hedge is in the abstract, but the Discussion goes on to "must therefore involve" (p. 21) and Fig. 4 | none | p. 21 against p. 22 |
| E-05 | The paper says "we infer". | yes, E-05 block: the second step (c-axis component unchanged) is assumed and no out-of-plane SHG was taken; the word "infer" signals the status but Fig. 4b draws the rotated vector as a state | none; severity kept Major because the inference is carried into Fig. 4 and the Discussion | pp. 20-21, Fig. 4b |
| F-01 | The in-plane response precedes the strain by more than ten times, and the paper hedges at several places. | yes, F-01 block gives the narrower form that stands | none; Major follows from the headline rule | Abstract; p. 23 |
| F-02 | The sub-picosecond step is complete before any c-axis shift. | yes, F-02 block grants exactly that | none | p. 23 |
| F-03 | The paper hedges with "can". | yes, F-03 block (no switching measured; the paper's own introduction cites fast photoinduced reduction in a conventional ferroelectric) | none | p. 23, p. 4 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 was Contradicted although the sentence defines its own "relaxation regime" in terms Fig. 2d does show; what the data contradict is the implied continuation of the XFEL relaxation | Verdict Partially Supported, severity Major kept; block, summary, group count and synthesis table updated | 03_scrutiny/group_B.md, 06_synthesis.md | B-07 | yes: Contradicted to Partially Supported |
| 2 | D-11 was Cannot Evaluate because ref. [46] had not been read; its abstract is available and matches the statement | Verdict Supported, severity none, confidence Medium; block, group count, synthesis table, ref_46.md updated | 03_scrutiny/group_D.md, 04_references/ref_46.md, 06_synthesis.md | D-11 | yes: Cannot Evaluate to Supported |
| 3 | D-05 said refs. [43]-[45] were "cited accurately as to the frequencies" without opening them; also "[46] could not be read" and "[47] could not be read" were out of date | Wording corrected; refs. [43]-[45] added as unverified sources C-016 to C-018; refs. [46], [47] updated to abstract level; D-10 and D-13 literature lines updated | 03_scrutiny/group_D.md, 04_references/ref_46.md, ref_47.md, 06_synthesis.md | D-05, D-10, D-13 | no |
| 4 | A-04: the 15-per-cent thickness remark was loose | Replaced by the computed range, 4 per cent below to 30 per cent above the cited velocity | 03_scrutiny/group_A.md | A-04 | no |
| 5 | C-01: amplitude range 13 to 18 per cent | 13 to 19 per cent | 03_scrutiny/group_C.md | C-01 | no |
| 6 | C-013 (Buzzi) was attached in Phase 5 to practices it does not discuss; C-014 was a lumped placeholder | C-013 removed with its tags; C-014 replaced by the FAIR principles (corrected) | 05_methods.md, 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 7 | B-04 and D-10 said benchmark sources C-008 to C-010 were not opened | Abstracts read; wording and statuses updated | 03_scrutiny/group_B.md, group_D.md, 06_synthesis.md | B-04, D-10 | no |
| 8 | F-03 said refs. [8]-[15] were not opened | Abstract of ref. [8] read (C-015); wording updated | 03_scrutiny/group_F.md | F-03 | no |
| 9 | The synthesis was marked provisional; its section 6 said all records match without the ref. 8 and ref. 16 resolution; Appendices B and C were Phase 6 states | Header, section 6, Appendix B (now C-001 to C-018) and Appendix C finalised; the unused "D-11: ref. [46] could not be read" bullet removed; I-3 text updated | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error or removed (C-013, and the lumped C-014 entry): the tags were dropped from 05_methods.md, the three benchmark cells of 01_checklist_and_references.md and Appendix B. Ref. [31], which the paper itself cites, still appears in the Phase 1 reference table as a record of the paper's own reference list and is not the removed C-013 entry.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. 42; the 5.88 nm/ps velocity, so B-05 is Cannot Evaluate and B-04 is "consistent with" only); C-011 and C-012 (pointers for standard practice in Topics 4 and 5, no verdict rests on them); C-016 to C-018 (refs. 43 to 45; the graphite and MoS2 shear-mode frequencies the paper quotes, which D-05 treats as the paper's assertion, not as checked). Statements resting on abstract-level reading only: D-11 (C-006), D-10's DECP cosine signature (C-007), the pointers in B-04 and D-10 (C-008 to C-010). No Contradicted verdict and no Critical severity remains in the review.
