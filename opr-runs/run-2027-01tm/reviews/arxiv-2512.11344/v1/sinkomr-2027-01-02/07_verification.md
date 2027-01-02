# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No citation has the result "error" or "could not open".

Valid: C-002 to C-013 (12 sources; there is no C-001). Each recorded quotation was matched against the downloaded copy of the version named in `citations.json`. The C-012 quotation was only the source's title and was replaced by a sentence from its text. Record lookup: 8 entries match; C-008, C-009, C-010 and C-012 differ only in year, because the reference gives the journal year and the arXiv record the preprint year. Published versions were not opened.

Passages opened again because Critical or Major findings rest on them: C-002 (grease sentence, Figs. 2 to 4), C-003 (holder reading and the sentence on scaling the grease), C-005 (Fig. 2c, point-group statement), C-006 (Fig. 4d and 4e), and a text search of C-011 and C-012 for "diamagnet".

## 2. Numbers

Figure values were read again from the paper's PDF with a different tool (pdfplumber paths, own axis fits to the tick labels).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, B-06: Fig. 3a means and 2α amplitudes | −20.0, −6.5, +18.2, +29.9; 29.9 to 33.3 µemu | −19.7, −6.2, +18.3, +30.0; 29.8 to 33.2 | harmonic fit | yes |
| B-03, B-14: 2.75 mg range at 15 kOe | +21 to +84 µemu | +22 to +84 | Fig. 5a inset, 5d | yes |
| B-08, B-10: high-field slopes | −1.6/+2.2, −1.8/+1.8, +0.75/+4.4, +1.9/+6.0, +0.4/+4.7 µemu/kOe | within 0.1 | linear fits, \|H\| above 0.55 of maximum | yes |
| B-09: low-field slopes of maximum-angle loops | −0.1, −1.6, +1.4, +3.3, +1.9 | −0.1, −1.6, +1.4, +3.3, +1.9 | fit for \|H\| < 1 kOe | yes |
| B-09, B-12: loop step | −2 to −5 µemu | about −1.5 to −6 | half-difference of high-field intercepts | no, corrected |
| B-11, B-13: zero-field sweeps | −3.4 to −3.5 µemu; 2π amplitude 0.69 to 0.14 | same | Figs. 3c, 4b, 4d, 5d | yes |
| B-13: values after offset removal | "within about ±2 µemu" | −3.9 to +0.9 (100 K, 1 kOe); −1.3 to +3.2 (180 K) | fitted extremes minus H = 0 mean | no, corrected |
| B-05: Fig. 3a against Fig. 2a | 0.16 µemu rms, correlation 0.98 | 0.09 rms, 0.99 | high-pass correlation | yes; wording loosened to "under 0.2" |
| B-05: Fig. 3a 180 K against Fig. 4c 15 kOe | same data | 0.06 rms, correlation 0.996 | same | yes |
| A-02, I-1: scaled holder signal | −28 at 10 kOe, −41 µemu at 15 kOe | same | 100 × 1.39/5.04 × 1.5 | yes |
| D-02: bulk CrSb moment, 1.39 mg | +38 to +73 µemu | +27 to +73 | 2.2×10⁻⁴ (C-006 Fig. 4e) × 8.0×10⁻⁶ mol × 1.5×10⁴ Oe | no, corrected |
| D-04: surface estimates | 2×10⁻¹² and 2×10⁻¹⁰ emu | 2.2×10⁻¹², 1.9×10⁻¹⁰ | e²/(12πm), e²v²/(24πkT), times 2×10⁻⁶ m² × 1.5 T | yes |
| D-07: area and surface-to-volume ratios | 1.6, 1.26 | 1.58, 1.26 | (2.75/1.39)^(2/3), ^(1/3) | yes |
| B-12, ref. 37: GeTe loop size | 3 to 4.5 µemu | below 1 to 4.5 µemu, growing with mass | text of C-002 | no, corrected |

`figures/fig3a_vs_fig2a.png` was viewed: it shows what its caption says.

## 3. Quotations

All 34 claim texts were matched against the paper: 32 exactly. B-14 (matched on words only) and B-15 (broken across a column) were checked by eye and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table and the group summaries were updated for B-13, D-02 and D-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Holder and grease were checked (ref. 37) and the group's GeTe data show a small mount signal | partly: the GeTe data were not weighed | answered with evidence; Critical kept, because no CrSb mount data are shown and the group's MnTe reading is large | — |
| D-01 | CrSb's bulk χ is positive, so a negative value needs something else | yes | none; "something else" need not be a phase in the sample | — |
| D-02 | A mount this small cannot produce −34 µemu | no | answered with evidence; confidence lowered to Medium | — |
| D-03 | "Non-compensated spins" is the field-induced moment, larger at maxima | only as "strongest reading" | verdict raised to Partially Supported; severity lowered from Critical to Major: a narrower form of the headline claim stands | Figs. 2a, 3a, 4a and Sec. IV: the twofold modulation is field-induced and of the size bulk CrSb allows |
| D-04, D-05, D-06 | Surface states are established by ARPES | yes, finding I-3 | none | — |
| B-03, B-08 | The 1.39 mg crystal at 100 K shows the effect | yes | none (narrower form already stated) | — |
| B-09 | The authors mean the inverted sense of the loop | yes, in the block | none; Sec. III and IV state a negative slope, and Fig. 5b shows a positive one | — |
| B-12 | The rotating remanence shows order in the sample | yes: 0.7 µemu and antiparallel | none | — |
| B-13 | Minima are still below the zero-field level at 0.5 to 1 kOe | no | verdict changed from Contradicted to Partially Supported; severity lowered from Major to Minor: after subtracting the offset no headline or conclusion changes | Fig. 4d: the 1.39 mg minima stay about 1 µemu negative at 180 K; the conclusion in Sec. IV rests on the 15 kOe values |
| B-16 | One set-up cannot give opposite temperature trends | yes | none (each mounting has its own grease) | — |
| C-02 | The two configurations are on one flake | yes | none | — |
| D-07, D-08 | The trend is what a surface term would give | yes | none | — |
| E-04 | Orbital magnetization theory allows edge-current terms | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Evidence in the authors' favour on the mount signal (GeTe data in ref. 37) was missing | added; "can be large" became "conflicting evidence" | group A, group D, 05, ref_37, 06, claims.json | A-02, D-02 | no; D-02 confidence High to Medium |
| 2 | B-13 called the statement contradicted and misstated the offset-removed values | rewritten; moved to minor points | group B, 05, 06, claims.json | B-13 | Contradicted/Major to Partially Supported/Minor |
| 3 | D-03 did not weigh the reading in which the claim holds for the bulk | rewritten; moved to Major | group D, 06, claims.json | D-03 | Unsupported/Critical to Partially Supported/Major |
| 4 | Lower bound of the CrSb susceptibility omitted the value from C-006 Fig. 4e | 2.2×10⁻⁴; +27 µemu; "factor of about 2.7" | group D, 05, 06, citations.json | D-02 | no |
| 5 | Loop-step range and GeTe loop range too narrow | corrected | group B, ref_37, 06 | B-09, B-12 | no |
| 6 | C-012 quotation was a title | replaced | citations.json | E-04 | no |
| 7 | Wording stronger than the evidence in the summary ("could easily", "was never separated") | softened | 06 | — | no |
| 8 | Citation verification recorded as partial although every cited source was opened | set to all | 06, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the review's citations. Published versions of the preprints read were not opened. Refs. 27 to 29 and the paper's background references were not opened, and no finding rests on them. The CrSb density, molar masses and the orbital-susceptibility formulae come from general knowledge, not from an opened source.
