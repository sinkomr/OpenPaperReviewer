# Verification log

Done in a fresh context: yes
Web access: yes (sources were checked against the copies downloaded in this run; no new source was needed)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source is in error. Valid: C-001 to C-012, C-014 to C-017 (16 sources). C-018 is a metadata record only and stays unverified. Full-text quotations were matched mechanically for C-002, C-004, C-005, C-006, C-007, C-008, C-014, C-015, and by text search for C-003 (split by column layout), C-016 and C-017. The C-001 quotation was one word off and was corrected from the source. Abstract quotations (C-009 to C-012) were not re-fetched and rest on the recorded quotation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, Fig. 3C / 4C | 1.056 | 1.058–1.059 | own extraction from PDF curves, 33, 26, 40/41 K | yes, about 1.06 |
| C-04, Fig. 4D / 3C differences | 1.12 | 1.11–1.12 for nine of ten temperatures (26 K: 1.09) | least-squares slope | yes |
| C-04, Fig. 7B / 3C at 5.1 K | 1.11 | 1.10–1.13 | 0.156/0.140 at the peak | yes |
| C-05 | 29 % against 18 % | 1.29, 1.18 | 0.237/0.184; 0.239/0.203 | yes |
| D-01, D-02 | 1.4 %, 18 % | 1.4 %, 17.6 % | 5.81/5.73; 7.41/6.30 | yes |
| D-02 | about 3.5 | 3.55 | √12.6 | yes |
| D-01, Topic 3 | omitted/retained up to about 1.8 at p = 0.26; sign can reverse | −0.85 to 1.84 at p = 0.26; −3.7 to 5.0 at p = 0.20 | independent Jones–Zener reimplementation | yes in kind; extremes depend on discretisation |
| B-02 | ∂ln σ/∂ε > 0 | 0.36–0.83 per t | same reimplementation | yes |
| B-03 | Eq. (1) gives V/J | V/J | (kB T/e)/energy | yes |
| E-07 | 4.4 Tc; 1.8, 3, 7 Tc | 26/5.9 = 4.4; 42/23, 44/15, 41/5.9 | Fig. 3 legends | yes |
| F-05 (added) | 10-fold at μB = 3, 95-fold at 10 | 9.9, 95 | 0.255/0.0256; 2.43/0.0256 | yes |

## 3. Quotations

Claim texts were matched against the paper's plain text by `build_claims.py --paper`; the F-09, F-05 and E-07 passages were also read on the page images.

## 4. Consistency

Verdict blocks, synthesis table and `claims.json` were brought into line after the corrections; `claims.json` was rebuilt with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 | The CDL is only nearly compensated; a small imbalance can give a large field-dependent Seebeck coefficient | no: the review said it stays small | verdict Contradicted to Unsupported, severity Critical to Major | p.8, "the cancellation need not be exact"; the two-carrier check confirms amplification. Remaining gap: nothing derived |
| F-03 | The model is phenomenological and qualitative; it organises the data | partly | Unsupported/Critical to Partially Supported/Major | p.8–9, Eqs. (6)–(8) and "intentionally phenomenological": a narrower form (coexistence, linear-MR route) stands; the MTEP part does not |
| F-06 | As for F-03 | partly | Unsupported/Critical to Partially Supported/Major | same passage; only the candidacy of the CDL survives |
| F-10 | Worded with "may" | yes | none; the text promises "We will show below" and does not | — |
| F-09 | Simplest limit; Ref. [38] is cited for pairing and inhomogeneity only, at 4.2 K | partly | text corrected; rating kept | — |
| F-01 | The new data only need to be compatible with two sectors | yes | wording corrected; rating kept | — |
| E-07 | The range is across samples: 2 Tc in one, 40 Tc in another | no | verdict Contradicted to Partially Supported; Major kept | p.2 sentence allows this reading; 40 Tc still needs an excess in OD1K that is not isolated |
| E-01 | Abstract says only "consistent with" | yes | none | — |
| E-03 | The factor and borrowed inputs are stated (p.5, Fig. 5) | yes | none: the later "far above Tc" conclusion goes beyond them | — |
| E-05, E-06 | S vanishes in the mixed state, so SC clearly contributes; pseudogap excluded | yes | none: the necessity and the whole high-T excess are still not shown | — |
| C-04 | Scale does not affect signs, shapes or the large gap to simulation | no | severity Major to Minor | p.4, Fig. 3 and Fig. 4B: the conclusions rest on slope signs and a gap of about 12-fold, which an 18 % rescaling leaves standing |
| C-07 | "Suggests" is hedged | yes | none: it feeds the two-sector claim | — |
| D-01 | ωτ is so small that no omitted term can close a 12-fold gap | yes, "probably survives" | none: headline judged Partially Supported must be Major until recomputed | — |
| B-01 | The text says other dopings agree less well | yes | none: the abstract and summary state it without that limit | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Nearly symmetric gives a small response at all fields" is false; evenness of S_xx was credited to Onsager symmetry alone | argument limited to exact symmetry with mirror or isotropy; two-carrier check added | group_F, 05_methods, synthesis | F-01, F-03, F-05, F-06 | yes (F-03, F-05, F-06) |
| 2 | E-07 read the window as one sample's | reread as a range across samples | group_E, synthesis | E-07 | yes |
| 3 | C-04 rated above its effect on conclusions | Major to Minor | group_C, synthesis | C-04 | severity only |
| 4 | Ref. [38] described as cited for the topology's direction | stated as cited for pairing and inhomogeneity | group_F, ref_38, synthesis | F-09 | no |
| 5 | C-001 quotation one word off | corrected from the source | citations.json | B-02, B-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-018 (bibliographic record only), used for the wrong volume and page printed for Ref. [58].
