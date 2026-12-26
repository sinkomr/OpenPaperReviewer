# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Erratum to Tan et al. (2016) | metadata | could not open (not read) | — | stays unverified; no verdict rests on it |
| C-015 | Author Correction to Ref. [5] | metadata | could not open (not read) | — | added to the table (it was mentioned in Phase 1 and the synthesis but had no entry); unverified; no verdict rests on it |

Valid: C-001 to C-011 and C-014 (12 sources). C-006, C-007, C-008 and C-011, on which Major findings or a Contradicted verdict rest, were downloaded and read again at the quoted passages; C-001 to C-005 and C-009 were downloaded and searched; the abstracts of C-010 and C-014 were fetched from OpenAlex.

Record lookup: 13 match, 1 mismatch. C-007 mismatches on first author only: the PDF's author line is the team name, the arXiv metadata lists individuals. Noted in `citations.json`; not an error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-6 | EBL/BLP 1.55 mean, 1.53 median | 1.55, 1.53 | diamonds read on a 600 dpi render (EBL ≈38.7); 38.5/24.9; marker medians from the vector page, 25.7/16.8 | yes |
| E-05 | EBL-BOE 101%; pooled 48% | 101%; 47% | 50.1/24.9; drawn means 36.4/24.8 | yes |
| D-06 | τD f0/C is the invariant | same | V_zpf ∝ √(f/C), so S² ∝ f0/C; N ∝ f0, v ∝ f0; Γ ∝ f0/C. C-008 Eq. (5) gives √(E10/C) | yes |
| E-09, E-06 | TBE below p = 0.05 against BLP3 only; EBL-BOE vs EBL p ≈ 0.03 | BLP3 only; 0.031 | Mann-Whitney on 1480 recovered markers | yes |
| D-02, I-1 | T1 about 2 to 6 µs at 5 to 15 GHz | 6.4 to 2.1 µs | 2×10⁵/(2πf) | yes |
| B-03 | 1σ band 1.67 to 2.19 | 1.67 to 2.19 | 1.93(1 ± 1/√54); figure viewed | yes |
| E-10 | BLP wafers p ≈ 0.06 | 0.03 to 0.08 | Kruskal-Wallis; the value depends on how near-equal marker positions are tied (0.030 as drawn, 0.051 at 0.1, 0.082 at 1) | partly; text now gives the range |
| D-03 | model 0.11 against band 0.095 at 50 ns | excess about 0.01 | Fig. 4b enlarged | yes, small; wording tempered |
| I-6 (TBE 33%) | 33% from means | 1.35 | 33.7/24.9 | yes |

## 3. Quotations

All 44 claim texts were matched against `paper.txt`: 43 exact, 1 (D-04) matching when numbers and symbols are ignored; D-04's numbers (σ = 0.5 – 1) were checked by hand against the abstract. The Sec. V quotation added to E-04 was checked against the text. Source quotations in `citations.json` were compared with the downloaded texts.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for the three changes below (D-02, D-03, D-05). No other difference was found among the claims read (those with Major severity or a Contradicted verdict).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The background is small against the measured rates, and single TLS produce steps comparable to the total rate | partly (the review's own note that it is a few percent at the median) | verdict lowered: Partially Supported / Major → Supported | Fig. 4b: τD reaches about 1.8 µs, so non-TLS channels are at most about 0.6 µs⁻¹ there, under about 10% of ΓD at the 150 ns median; Fig. 3 and inset: individual TLS change ΓD by 0.9 to 5 µs⁻¹. The statement is about the ensemble, so it survives; the long-τD tail is noted. The missing flux-qubit T1 is a missing control, not a reason to lower the verdict |
| D-03 | The model lies in or at the edge of a 67% band, which a good model leaves a third of the time | no | verdict and severity kept (one split shown, d and σ both adjusted); confidence High → Medium; wording tempered | Fig. 4b answers the departure only |
| D-04 | Values are stated within the model and fitted with resampling errors | yes | none | — |
| D-05 | The claim is about extent, and Fig. 4b shows the same two decades | no | verdict lowered: Partially Supported / Major → Supported | Fig. 4b: model and data both run from about 20 ns to above 1 µs. The fit-quality concern is carried by D-03; absolute d and σ by D-04 |
| D-06 | C might mean something else | yes | none | — |
| D-07 | All designs may share one C, so rankings hold | yes | none (the claim is about comparison across capacitance) | — |
| E-04 | Sec. V reports a significant ζ improvement for TBE | no | kept; block and I-5 now note that App. B supports this against one BLP wafer of four | — |
| E-05 | Another statistic may give 85% | yes | none | — |
| E-09 | App. B discloses the null results and the rest of the order holds | partly | kept at Contradicted / Major (the main text calls the order clear, including the unresolved TBE places); partial order restated | — |
| F-05 | The paper hedges the BOE effect | yes: the hedge is on ζ, the abstract states a σ reduction | none | — |
| F-07 | EBL and EBL-BOE have the two lowest σ | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 objection answered by the paper's own data | D-02 to Supported; I-1 rewritten; headline table and section 2 updated | group_D.md, group_F.md, ref_10.md, 05_methods.md, 06_synthesis.md | D-02 | yes |
| 2 | D-05 judged on a fit-quality concern that the claim about extent does not turn on | D-05 to Supported | group_D.md, 06_synthesis.md, 05_methods.md | D-05 | yes |
| 3 | D-03 departure from the band overstated | Wording tempered, I-2 rewritten, confidence Medium | group_D.md, 06_synthesis.md | D-03 | no (confidence only) |
| 4 | Partial order said EBL sits above "most" baseline groups; App. B says every BLP and Jc split | Corrected | group_E.md, 06_synthesis.md | E-09 | no |
| 5 | Tension between Sec. V and App. B on TBE not noted | Added | group_E.md, 06_synthesis.md | E-04 | no |
| 6 | Single p-value for the BLP wafers depends on tie handling | Range given | group_E.md | E-10 | no |
| 7 | Ref. [5] notice called a publisher correction; it is an Author Correction, and had no table entry | Renamed; C-015 added | 01_checklist_and_references.md, 06_synthesis.md, citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (erratum to Ref. [13]) and C-015 (correction to Ref. [5]); only their existence is stated.
