# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder but not the reasoning that produced the review)
Web access: yes (OpenAlex and Crossref records and abstracts; the open-access full text of ref. 14 from the scratch folder)

Mechanical checks run first: `verify_citations.py` on the draft table (18 of 18 records matched; 19 of 19 after C-019 was added) and `build_claims.py --paper … --write` (42 of 42 claim texts found exactly in the paper text; 0 problems after the repairs below).

## 1. Sources

All 18 draft entries were re-checked by identifier lookup (OpenAlex record, with Crossref for the two sources without abstract) and every recorded supporting quotation was found in the abstract text of its source (C-005 in the full text of the open-access article). Sources behind Major findings or Contradicted verdicts were re-opened: C-005 (full text; the quotation "analog switching without the necessity of electroforming" is present, and the text contains no passage about weak filaments disintegrating, which supports F-04), C-001, C-003, C-004, C-006, C-007, C-008, C-009, C-014 to C-017 (abstracts). No Contradicted verdict rests on an outside source (B-05, B-09, D-07 rest on the paper's own figures and text).

One source was found that the draft cited without an entry: Lampert [53] (Group C, C-04). It is now C-019, abstract read, confirmed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Grosvenor et al., Surf. Sci. 600, 1771 (2006) | metadata (Crossref, OpenAlex, Semantic Scholar: abstract withheld by the publisher) | could not open | none (record matches) | stays unverified; no verdict rests on it (A-05 rests on the paper's figures) |
| C-013 | Chou et al., Microelectron. Reliab. 55, 2220 (2015) | metadata (abstract withheld) | could not open | none (record matches) | stays unverified; F-05 stays Low confidence, Minor |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-014, C-015, C-016, C-017, C-018, C-019 (17 sources; 16 at abstract level, C-005 in full text). No source was found to be misattributed, unsupported or nonexistent.

## 2. Numbers

Recomputed from the paper's values; the abstract-level and full-text sources contain no number that the review uses.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 / I-3, Table 3 | four components sum to 78.36 %; Ni(OH)2 ≈ 21.6 %, ≈ 2.7 × Vo | 78.36 %; 21.64 %; 2.70 | 24.71 + 37.40 + 8.02 + 8.23 = 78.36; 100 − 78.36 = 21.64; 21.64/8.02 = 2.70 | yes |
| A-04 | Vo/Ni2+ = 0.325, Vo/Ni3+ = 0.215 | 0.3246, 0.2144 | 8.02/24.71; 8.02/37.40 | yes |
| B-05, Fig. 2g (crop re-read) | σ/μ = 0.58 and 0.50 | 0.584 and 0.497 | 0.01909/0.03267; 8.54677×10^-4/0.00172; the figure and p. 18 print 0.58452 and 0.496 | yes |
| B-09 | ratio 26, paper says 23 | 26.0 | 0.0669/0.00257 = 26.03 | yes |
| B-03, B-04 | σ/μ 0.223, 0.152, 0.345, 0.187 | same | 0.0981/0.4398; 0.0747/0.4926; 8.8765×10^-4/0.00257; 0.01248/0.0669 | yes |
| B-01 / B-08 scaling | forming ≈ 0.43 V for 17 nm; field 0.26 MV/cm | 0.425 V; 0.259 MV/cm | 1.25 V × 17/50 = 0.425; 0.44 V / 17×10^-7 cm = 2.59×10^5 V/cm | yes |
| B-01 | resistivity ≈ 4.5×10^3 Ω·cm | 4.49×10^3 | R = 1/2.57×10^-3 = 389 Ω; area π(25×10^-4 cm)² = 1.96×10^-5 cm²; ρ = 389 × 1.96×10^-5 / 1.7×10^-6 | yes |
| B-10 | 54–486 pJ per pulse; 13 mA; 2.7 mW | 54 and 486 pJ; 13.4 mA; 2.68 mW | 0.3² × 0.003 × 200 ns; 0.3² × 0.027 × 200 ns; 0.2 × 0.0669; 0.2² × 0.0669 | yes |
| C-03 | εr ≈ 3.2 for slope 6.3; ≈ 4.7 for εr = 6; deviation ≈ 0.1 in ln I | εr = 3.19; 4.60; 0.098 | slope = (q/kT)·√(q/(4π ε0 εr d)) = 11.26/√εr for d = 17 nm; max chord deviation of 2.4 ln x on 0.35–0.62 | yes; "4.7" corrected to 4.6 |
| D-03 | log2(30) = 4.91; N(s) = 24, 17, 13, 9 for s = 0.10, 0.15, 0.20, 0.30 | 4.91; 24.1, 16.7, 13.1, 9.4 (8.3 for s = 0.35) | 1 + ln 9 / ln(1 + s) | yes |
| D-03 (Major), D-04, Fig. 4a plateau band | "≈ +14/−6 % of the mean, read ±5 %" | ≈ +17 to +24 / −12 to −17 % (mean +20 / −14 %) | pixel analysis of the 500 dpi crop f4a-21.png, log axis calibrated on the 0.001/0.01/0.1 ticks (228 px per decade); for pulses 10–29, tan min–max extent against the red marker centre; the means (≈ 3, 14, 20, 26 mS at pulses 1, 5, 10, 29) reproduce the review's values | **no**: the band is larger than stated; the review's direction is strengthened (a whole band covers about 25 pulses at 1.3 %/pulse, ln(1.4)/0.013); corrected everywhere |
| D-03 | plateau rise 1.3 %/pulse | 1.28 % | ln(0.0265/0.0205)/20 | yes |
| D-01, Fig. 4a | ≈ 3, 14, 20, 27 mS at pulses 1, 5, 10, 30; LTD ≈ 8 mS at pulse 32; tail ≈ 2.3 mS | 2.8, 13.6, 20 (22–23 by eye), 26; ≈ 8; ≈ 2.3 | same calibration | yes (within ±15 %) |
| E-01, Fig. 6 (crop p26) | 93.6/89.1 (MNIST 5/4 bit), 83.1/67.9 (CIFAR) at αp 3.35; 98.3/96.5, 90.1/85.6 at 0.05; losses 4.7, 7.4, 7.0, 17.7 | same | 98.3−93.6; 96.5−89.1; 90.1−83.1; 85.6−67.9; non-monotonic MNIST 3-bit row 85.0, 88.2, …, 89.1, 82.8 read from the crop | yes |
| Fig. 1b peak positions (crop f1b-11) | ≈ 35.5°, 44.5°, 61.6°; Ni(OH)2 ≈ 33.0° | 35.6°, 44.6°, 61.7°; 33.1° | ticks at 10° (x = 118) and 60° (x = 789) give 13.43 px/° | yes |

## 3. Quotations

`build_claims.py` found all 42 claim texts exactly in the paper text (0 words-only, 0 not found). I checked by hand the paper quotations that Major findings use, against `paper.txt`: "the same device in Figure 2(a)" (p. 21), "role of Ag+ ions … cannot be ignored" (p. 15), "Although both Gmax and Gmin show noticeable variation" (p. 18), "very low device-to-device variation" (p. 3–4), "confirmed that filaments of oxygen vacancies do contribute" (p. 4), "4-5 bits of synaptic weight (16-32 intermediate states)" (p. 27), "we hence use the LTP characteristic and not LTD" (p. 23), the abstract's "weight updates of these ANN models are calibrated", and the Table 1 rows for Kannan, Park, Ahn, Ma and Hadiyal. All are verbatim and correctly located. One location error in the draft is corrected below: "the same device in Figure 2(a)" was taken as the DC-cycled device, but Fig. 2a is a schematic. Quotations from outside sources were matched against the abstract (or, for C-005, the full text) as in section 1; none was altered.

## 4. Consistency

Verdict, severity, confidence and tier of every one of the 42 claims were compared between the scrutiny block (through `claims.json`, which is built from the blocks), the synthesis Appendix A and the Phase 3 file summaries: no differences (0 of 42 rows) after the repairs below. Counts in Appendix A and the Phase 3 group summaries agree with `claims.json`. The draft was consistent before this phase; the only inconsistency found was one I created and removed (see section 5, D-02 and F-01).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The O 1s component at ≈ 530.5 eV is assigned to oxygen vacancies as in [42]; "confirm the presence" is routine wording for an XPS fit; p. 15 states the film was measured before the Ag electrode. | yes (Strongest reading in the block: consistent with, but does not confirm) | none | — (p. 15 limits only the filament statement, not the non-uniqueness of the assignment; no second technique, no fit constraints). Headline narrowed from "confirm" to "consistent with", so Major stands. |
| B-05 | "Low" is relative; p. 18 openly reports σ/μ and says the Gmax/Gmin distributions stay separated. | yes | none | p. 18 admits "noticeable variation" but the Introduction ("very low") and the Conclusion ("low … device-to-device variation") ignore it, so the rubric's exception to the stated-limitation rule applies; Major stands. |
| D-01 | LTP is gradual over 30 pulses; LTD does fall monotonically over 30 pulses; the paper itself uses only LTP for the array. | partly; the draft did not cite the p. 23 concession | answered with evidence (passage added to D-01 and I-2) | p. 23: "we hence use the LTP characteristic and not LTD" (αd = 5.69 against αp = 3.37) concedes the LTD weakness for the array, but the Abstract, Sec. 1 and the Conclusion still claim LTD through 30 states; Major stands. |
| D-02 | Forming-free operation is shown by Fig. 2b (first plotted sweep in the same family, no forming sweep, ≤ 1 V); the pulses are 0.3 V, below the 0.44 V mean set voltage; the pulse range lies inside the DC window; whatever the order, the device never needed forming. | partly (B-01 is acknowledged in the block) | none; I first lowered it to Minor, but the claim is a headline claim that holds only in a narrower form (device of unstated history), and the rubric rule for headline claims, enforced by `build_claims.py`, gives Major; evidence text corrected (Fig. 2a is a schematic, order not stated) | Fig. 2b "1th cycle"; p. 18 "We do not require forming"; none states the history before Fig. 4 — so the narrowing stays. |
| D-03 | "~5-bit" is hedged; Sec. 3.4 itself says 4–5 bits; 30 states is 4.9 bits; many states are retained 10^3 s (Fig. 4d). | yes (the block quotes Sec. 3.4 and log2 30) | none (the re-measured plateau band is larger than the draft's, which strengthens it) | — Abstract and Conclusion say "≈ 5-bit" and "30 stable" states; the paper's own Fig. 4a band (≈ ±15–20 %) exceeds the 1.3 % per-pulse plateau step. |
| E-01 | The heat maps are plainly labelled as simulation of inference (p. 23); the NeuroSim α-sweep with bit count is a standard device-level benchmark; 93.6 % and 83.1 % at 5 bits are "successful" classification. | yes (Strongest reading) | none | — The paper states the method, but measured σ/μ ≈ 0.5 (Fig. 2g) and cycle spread (Fig. 4a) are not in the simulation, and no floating-point test baseline is given (p. 23–25). |
| F-01 | The Introduction scopes the sentence to NiOx (p. 3: "most prior reports on NiOx RRAM devices … show the requirement of an electro-forming step") and Table 1 marks six of nine stacks "Yes". | partly (the draft said the sentence was "written for RRAM devices"; that is the Abstract's wording only) | answered with evidence (scope note added to F-01 and I-5); severity kept: Partially Supported on a headline claim gives Major by rule | Sec. 1 p. 3 and Table 1; they establish the NiOx form, not the Abstract's wider wording. |
| F-02 | It is a rationale taken from the literature ([22], [23], p. 3), not a result of this work. | yes | none | — The Abstract and Conclusion state it in the paper's own voice with no formed-device comparison and no array. |

Severity re-rated on the rubric's tests alone for every Major: A-05, B-05, D-01, D-02, D-03, E-01, F-01 and F-02 remain Major. C-01 was re-rated Minor (see section 6).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The draft stated as fact that the pulse data come from "the device cycled 1000 times by DC"; Fig. 2a is only the device schematic, so the text does not say it | Rewritten: probably the device of Fig. 2b–e, but history and order are not stated; the DC evidence for the other side is added | 03_scrutiny/group_D.md, 06_synthesis.md (Summary, plain language, I-1), 05_methods.md, 00_extraction.md (Q-1) | D-02 | no (severity Major kept) |
| 2 | Plateau spread of Fig. 4a read as +14/−6 %; re-measurement gives ≈ +17 to +24 / −12 to −17 % | Corrected values; separable-level estimate keeps 13–17 (s = 0.15–0.20) and adds ≈ 8 levels (≈ 3 bits) for non-overlapping observed bands | group_D.md (D-03, D-04), 05_methods.md, 06_synthesis.md (Summary, Sec. 2, I-2) | D-03, D-04 | no |
| 3 | D-01 did not mention that the paper concedes LTD's higher non-linearity and uses LTP only (p. 23) | Passage and why it does not remove the finding added | group_D.md, 06_synthesis.md (I-2) | D-01 | no |
| 4 | C-01 rated Major without passing the defence pass: only a "do contribute" statement; the paper's p. 15 caveat; not repeated in the Abstract or Conclusion; no headline conclusion changes | Severity lowered Major → Minor (verdict Unsupported kept), reason and passage logged | group_C.md, 06_synthesis.md (I-3, Sec. 4, Appendix A, counts) | C-01 | no; severity yes |
| 5 | F-01 read the Abstract's "RRAM devices" as the sentence of the Introduction, which is scoped to NiOx | Scope note added; the narrower NiOx form is what is established | group_F.md, 06_synthesis.md (I-5) | F-01 | no |
| 6 | Lampert [53] was cited in Group C without a citations entry and the Child's-law slope was marked "recollection" | C-019 added (abstract read); the slope statement now cites it | citations.json, group_C.md, 06_synthesis.md (Sec. 6, Appendix B, C) | C-04 | no |
| 7 | C-03 expected slope for εr = 6 given as ≈ 4.7 | 4.6 | group_C.md | C-03 | no |
| 8 | Counts and lists after the changes | Appendix A: 8 Major, 24 Minor; Sec. 8 reordered; Appendix C counts (sixteen abstracts, seventeen opened sources) | 06_synthesis.md | — | — |

`claims.json` was rebuilt with `build_claims.py --write` after the changes (42 claims; 10 Supported, 23 Partially Supported, 6 Unsupported, 3 Contradicted; 8 Major, 24 Minor, 10 none).

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; the only wrong statements were the two in rows 1 and 2, now corrected everywhere they occurred).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Grosvenor et al.; cited by the paper for Ni 2p assignments; used only as background for A-05, which rests on the paper's own spectra) and C-013 (Chou et al.; the paper's support for F-05, which stays Partially Supported, Minor, Low confidence). Not opened at all, and so not relied on: paper refs [9], [10], [19], [21], [33]–[37], [38], [40], [41], [43]–[47] and the ANN references; the Table 1 rows for [9], [10], [21] and the claim in F-01 that [9], [10], [16], [18] report forming rest on the paper's own tables.
