# Verification log

Done in a fresh context: yes (separate agent; same model and effort as the review)
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-009 (9 sources). Record lookup: all nine identifiers match on first author and year (titles compared where the reference text allowed). Quotations matched mechanically against the downloaded texts for C-001, C-003, C-006 to C-009; C-002 and C-004 were found by hand in a fresh extraction (column layout defeats the match); C-005 was matched against the OpenAlex abstract. C-005 and C-009 are cited at abstract level. C-006 was correctly cited for β, but the review had left out the authors' conclusion that the exponents fit no conventional universality class; added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1, Topic 4: β, all points | 0.30 (25 points) | 0.29 (29 points) | own digitisation of Fig. 6a; unweighted and weighted least squares, TC free | no, corrected |
| D-04: β near TC | 0.35-0.37 | 0.34-0.35 (T ≥ 170, 190 K) | as above; 0.41 if TC fixed at 211.5 K | no, corrected |
| E-03: Γc/Γa | 2 at 200 K, 9 at 80 K, 3-8 at 10 K | 2.0, 9.8, 3.2-9.2 | 2λ⊥/λ∥ − 1; derivation checked | yes, 10 K range corrected to 3-9 |
| E-03: "anisotropy ... larger below" | ratio only | λ⊥ − λ∥: 0.7 at 80-100 K, 1.3 at 203 K | Fig. 6b | no, verdict revised |
| C-05, C-09: simulated ∥/⊥ | FM 0.55, AFM 0.14 | 0.63, 0.16 | Fig. 4 pixels: 0.482/0.766 and 0.138/0.841 | no, corrected |
| C-09, C-11: 50/50 occupation | FM 0.26, AFM 0.08 | 0.28, 0.09 | Fig. 8: 0.24/0.86, 0.08/0.86 | no, corrected |
| C-09: Table II fractions | 0.56-0.59 | 0.56, 0.59 | 0.201/0.360, 0.212/0.360 | yes |
| C-07: moment ratios | 2.5, 3.6 | 2.47, 3.56 | 1.11/0.45, 1.6/0.45 | yes |
| D-02: differences | 3σ, 3σ, 5σ | 3.1σ, 3.5σ, 4.8σ | quadrature of read error bars | yes |
| C-04: frequency ratio | 1.8-2.2 | 1.6-2.2 | the SR forward-back set, 1551/996, had been omitted | no, corrected |

## 3. Quotations

All 36 claim texts were matched against the paper's plain text: 33 exact, 1 as words only (B-01, verbatim on checking by hand), 2 not found (D-02, E-05). D-02 and E-05 are verbatim in the layout text; a column break and a page break split them.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the edits; the synthesis table was updated to match. No difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | Near TC the data give β close to the Ising value, and bulk work found 0.327 | partly | answered with evidence: refit redone; XY also compatible; TC correlation; [C-006] does not conclude an Ising class. Verdict and severity kept | — |
| F-02 (Critical) | Sec. IV only "suggests" 3D Ising-like; "consistent with Ising" is a surviving narrower form | partly | kept Critical: not excluding a class is not identifying it, and title and abstract state it without the hedge | — |
| C-07 (Major) | The sentence is conditional: "would need to be" | no | verdict Unsupported → Partially Supported; severity kept (the inference of a low moment is not established) | p. 4: the conditional holds as a dipole-only scaling |
| C-08 (Major) | The Appendix says mixed occupation leaves conclusions unchanged; site 3 is 0.6 eV higher | yes | none: 50/50 halves the FM ratio; contact field not addressed | — |
| C-09 (Major) | Neutrons also see no AFM; FM ratio matches the data | yes | none: conditional on an incomplete dipole model and one AFM structure | — |
| D-02 (Major) | All three sets share TC and trend; the headline null does not rest on the P ∥ c fields | partly | severity Major → Minor; confidence High → Medium | Sec. III, Fig. 3 and Fig. 6a (up-down set): D-07 and D-03 stand without it |
| E-03 (Major) | Absolute anisotropy peaks between the transitions and is small at 10-50 K | no | verdict Contradicted → Partially Supported; confidence High → Medium; severity kept | Fig. 6b: λ⊥ − λ∥ is 1.3 µs⁻¹ at 203 K, under 0.3 at 10-50 K |
| E-04 (Major) | c-axis fluctuations are enhanced near 200 K as stated | partly | severity Major → Minor | Fig. 6b: largest excess at 201-203 K, so the statement stands with a caveat |
| E-05 (Major) | The paper words it "would be" and "likely" | yes | none: a hedged proposal still lacks a domain measurement | — |
| E-06 (Major) | Offered only as consistent with the data | yes | none | — |
| F-01 (Major) | Magnetization runs continuously to 2 K and neutrons find FM at 4 K; µSR covers 10 K upward | no | verdict Partially Supported → Supported; severity Major → none (a headline claim left Partially Supported would have to be Major) | Fig. 1 (FCC to 2 K), Fig. 3 and Fig. 6a; the 2-10 K interval rests on magnetometry and [C-002] |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refit used 25 points, missing several; near-TC β overstated | new digitisation, 29 points | group_D, 05, 06 | D-04, F-02 | no |
| 2 | [C-006] reported without its conclusion | added | group_D, group_F, 01, 06, citations.json | D-04, D-05, F-02 | no |
| 3 | Simulated amplitude ratios misread from Figs. 4 and 8 | 0.63/0.16 and 0.28/0.09 | group_C, 06 | C-05, C-09, C-11 | no |
| 4 | E-03 compared ratios only | absolute differences added | group_E, 06 | E-03, E-04 | E-03 yes |
| 5 | C-04 omitted one data set | added; confidence High → Medium | group_C, 06 | C-04 | no |
| 6 | Defence-pass changes (section 5) | verdicts and severities revised | group_C, D, E, F, 06 | C-07, D-02, E-03, E-04, F-01 | C-07, E-03, F-01 |
| 7 | B-04 strongest reading was garbled | rewritten | group_B | B-04 | no |
| 8 | Verification line said partial | all | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. C-005 and C-009 were read as abstracts only. Checklist items P-20 and P-21 are the reviewer's unsourced judgement. Not checked: the paper's other references; digitised values are approximate; no raw data, DFT or dipole calculation was rerun.
