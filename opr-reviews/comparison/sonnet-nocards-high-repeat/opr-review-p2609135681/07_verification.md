# Verification log

Done in a fresh context: no (the tool offered no sub-agent for a fresh checker, so Phase 7 was run by the same agent that wrote the review, working from the files and the paper again; the whole method ran in a single agent as SKILL.md allows)
Web access: yes

## 1. Sources

No source was found to be in error. The record of every source was checked with `scripts/verify_citations.py` on `citations.json`: 24 of 24 records match the reference text (first author, year, title); the Anders record (C-022) carries a 2024 corrigendum that was not opened. Sources that could not be read beyond their record (status unverified): C-015, C-016, C-017, C-018, C-020, C-021, C-022, C-023 (8 sources); no verdict of Contradicted or severity of Critical rests on any of them. C-014 and C-019 are confirmed only for the existence of the paramagnetic limit and of the Coulomb-gap hopping law; the coefficient 1.84 T/K and the Mott hopping-length expression are stated from recollection in the review and are labelled as such (C-015 is unverified).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Mott 1969 | metadata | could not open (abstract does not contain the VRH criterion) | none | D-03 verdict kept on the paper's own T0 and Fig. 5; stated as unverified |
| C-016, C-017, C-018, C-020, C-021, C-022, C-023 | paper refs. 16, 29, 6, 15, 17, 23, 13 | metadata | could not open | none | no negative verdict rests on them; A-02 is Cannot Evaluate |

Valid: C-001 to C-014, C-019, C-024 (16 sources, all at abstract level except C-011, which is full text).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | 50 W; about 710 cm2 | 50 W; 714 cm2 | 0.5 A x 100 V = 50 W; 50 / 0.07 = 714 | yes |
| E-10 | 7.2, 5.5, 5.0 nm | 7.17, 5.49, 5.03 nm | sqrt(2.0678e-15 / (2 pi H)) with H = 6.4, 10.9, 13.0 T | yes |
| D-03 | ln R change 0.145, factor 1.16 | 1.156 | exp(0.145) | yes |
| D-03 | T0 about 0.058 K | 0.0576 K | slope 0.145 / 0.294 = 0.49; 0.49^4 | yes |
| D-03 | hopping length 0.07-0.12 of localization length | 0.069 and 0.123 | 0.375 x (0.058/50)^(1/4) and 0.375 x (0.058/5)^(1/4) | yes |
| E-07 | Pauli bound about 5.6 T | 5.61 T | 1.84 x 3.05 | yes (coefficient recalled) |
| E-03 | "BCS" curve matches (1-t^2)/(1+t^2): 82 and 55 kOe at 1.5 and 2.0 K, against Eq. 1: 101 and 78 kOe | 81.9, 55.3; 100.5, 77.6 | 130 x (1 - t^2)/(1 + t^2) and 130 x (1 - t^2), t = T/3.15 K, T = 1.5, 2.0 K | yes |
| C-03 | r about -0.95; slope about -1.0 nm per 100 ohm/sq | -0.945; -1.02 | least squares on nine points read from Fig. 3d | yes (readings approximate) |
| D-09, D-11 | T0 4.1 decades (6e-5 to 0.7 K); R 1.4 decades (25-700 ohm/sq); slope 2.8 | 4.07; 1.45; 2.8 | log10(0.7/6e-5); log10(700/25); 9.37 / 3.33 | yes (readings approximate) |
| F-05 | 7.2 / 25 = 0.29 (3.5 times smaller) | 0.287 | direct | yes |
| D-06 | VRH range 8-50 K for 250 C films against 15-50 K at room temperature | as stated in the paper | direct reading of Sec. III p. 5 | yes |

## 3. Quotations

All 55 claim texts in `claims.json` were checked by script against the paper's extracted text (case, spacing and symbol-insensitive, split on ellipses); 53 matched directly. D-05 and D-10 differ only by extraction artefacts of the PDF text (a hyphenated line break "representa-tions" and a stray "l1 ocalization"); the wording in the PDF image was compared by eye. Each is within 60 words. Locations were rechecked against the PDF pages; D-08's location says Sec. III p. 2, matching the PDF. Quotations from sources are from their abstracts as returned by OpenAlex and were compared with the citations table.

## 4. Consistency

A script built `claims.json` from the registry (text, location, type, tier, headline) and the Phase 3 files (verdict, severity, confidence, blocked-by, basis) and the synthesis tables were generated from `claims.json`; verdict counts per group in the group files were rechecked by hand: A 2/3/2/0/1, B 2/2/1/2/1, C 1/3/1/1/0, D 1/6/4/1/0, E 4/6/2/0/0, F 0/3/2/0/0, G 0/2/2/0/0 (Supported / Partially Supported / Unsupported / Contradicted / Cannot Evaluate), giving 10 / 25 / 14 / 4 / 2 for 55 claims. No claim differed between its scrutiny block, the synthesis table and `claims.json`. One registry inconsistency was fixed: the count of claims was stated as 57 and is 55. The extraction's headline list was revised after the registry was drafted (the XRD claim was moved from headline to supporting, because its failure does not take down a headline; headline severity rules were applied accordingly).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-04 (Critical) | The explanation is offered as consistent with xi of 7 nm and 25 nm columns and with the field broadening, and an explanation need not be proved in a first study | yes: the review states that no measurement locates pairing or hopping and that the paper's own next sentence makes Tc depend on inter-column coupling | none |
| D-03/D-04 (VRH) | VRH is fitted only as the best of three standard forms, and T0 is used as an empirical scale; low-temperature films with weak resistance rises are expected to give small T0 | partly: the review separates the empirical description (kept as the narrower reading, Partially Supported) from the mechanism and does not lean on the Mott criterion alone (its source is unverified; the argument also rests on the small resistance change and T0 values from the paper) | none; D-04 kept Unsupported, confidence Medium |
| D-09, D-12 | The monotonic trend is plain in Fig. 7 and "disorder" simply means what R measures | yes: the review accepts the trend (Partially Supported) and objects to "confirms" and to the proxy | none |
| B-05, B-08, G-01, G-02 | N2 flow is the standard way to tune ZrNx and the paper never claims a composition control | yes: the review accepts the tuning and judges only the disorder, platform and "without chemical substitution" wording | none |
| E-05, E-06, E-07, E-10 | The paper says openly that fits are not anchored and treats Eq. 3 "only empirically"; R2 favours Eq. 3 | yes: the review credits the candour (E-09 Supported) and holds the abstract's wording against what the data constrain | none |
| F-01, F-02 | Fig. 8 shows only the superconducting films because Tc is only defined for those | partly: the review notes that Tc of films below 2 K exist (Fig. 1) and that the Fig. 1 trend conflicts with the abstract's decoupling; it labels F-01 Partially Supported, not Unsupported | none |
| C-01 (Major) | "No measurable change in long-range crystallinity" means the cubic phase and coherence length persist; position shifts are small | yes: the review states that coherence length and peak widths are not reported, so that reading is not shown either, and reduces the finding to what Fig. 2 and the text show | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry stated 57 claims; there are 55 | corrected to 55 | 02_claims_registry.md | none | no |
| 2 | Extraction listed the XRD claim as headline and E-05 as tier 3 | extraction headline list rewritten to match the registry (XRD supporting; E-05 tier 2) | 00_extraction.md | C-01, E-05 | no |
| 3 | Group A summary line first wrote 4 Partially Supported | corrected to 3 | 03_scrutiny/group_A.md | none | no |
| 4 | Group D summary first wrote 5 Partially Supported | corrected to 6 | 03_scrutiny/group_D.md | none | no |
| 5 | Methods file cited an unlisted guideline in passing | removed the reference to a guideline not in the citations table | 05_methods.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (the Mott 3D hopping law and its validity criterion, used in D-03, D-10, and the methods topic; the review's verdicts on D-03 and D-10 rest also on the paper's own T0 values and Fig. 5); C-016, C-020, C-021 (A-02, Cannot Evaluate); C-017 (A-08, the second of two supports); C-018 (A-07); C-022 (C-04, the zone labels); C-023 (A-04). The weak-coupling Pauli coefficient (1.84 T/K), the Mott hopping-length expression and the ZrN powder intensity ratio are recalled values, labelled as such in the review.
