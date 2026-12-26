# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Cottet and Kontos, unpublished (2025) | none | could not open | none | stays unverified; support taken from it (E-05, F-05) is marked so |

Valid: C-001 to C-007, C-009 to C-013 (12 sources). Records: 12 identifier matches, one source without identifier. C-007 (Maleeva) and C-013 (Sikivie) had been metadata only; their abstracts were read. C-012 (Cottet 2020) had been metadata only; its arXiv text was opened and searched by keyword. It is cited for what it contains (cavity Kerr term, photonic dephasing), not as support for the paper's measurement-induced-dephasing analogy.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, linear-receiver limit | 4e-6 | 4.0e-6 | 1/(8.29e6 s⁻¹ × 0.03 s) = 1/2.49e5 | yes, on the stated assumptions |
| E-01, Fig. 11 scaled to 400 ms | 1e-4 | 1e-4 | 10 × 4e-6 s / 0.4 s | yes |
| E-01, floor-equivalent n_w (added) | 2e-4 and 7e-4 | same | 22 / 1e5; (6.3e-5/2.35e-3)² | yes |
| C-01, C-03, Fig. 3c | floor 6.3e-5; 5 % point 7e-5; 1 % at 1.3e-5 | 6.34e-5; 7.4e-5; 0.9 % | read at 900 dpi; 0.1025 × 7.2e-4; √(1+0.018) | yes |
| C-03, shaded level in Fig. 3c | excess already over 5 % at n_w = 0 | 7.8 % | 6.34e-5 / 5.88e-5 | yes |
| C-03, Fig. 11 | 5 % point about 2, line about 0.3 | 2.3; 0.29 | n0 = (1.31e-2/2.77e-3)² = 22; × 0.1025 | yes |
| F-01, Fig. 4a | floor 1.1e-4; line 5e-3, about 0.5 % above floor | 1.13e-4; 5.4e-3; 0.4 % | n0 about 0.70 from the fit at n_w = 1 | yes |
| C-04 | floor about six times that plotted | five | 2e-3 × √(0.01/0.4) = 3.2e-4; /6.3e-5 | no, corrected |
| C-05 | slope near −1 | −1.03 | Fig. 3b end points | yes |
| C-06 | factor 1.7 | 1.69 | 9.17/5.422 | yes |
| C-08 | 31 dB; 14-17 dB (summary line 15-18) | 31 dB; 14-17 dB | 10 log(0.14/1e-4); 10 log(25/1), 10 log(25/0.5) | summary line corrected |
| D-01 | 1.16e-22; 7.3e-22 | same | 5.42e-6 × 4.10e-24 × 5.2e6; × 2π | yes |
| D-03 | 1.1e-23; 1.4e-23 with duty | same | 3.98e-24 × √(7.3e-4/546e-6) / 0.409; / √0.65 | yes |
| A-03 | 1.2 kHz | 1.23 kHz | 2 × 250 kHz × (16/323)²; Fig. 1b: 100 MHz / 1e5 | yes |
| A-05 | 6 GHz | 6 GHz | 3e4 × 200 kHz | yes |
| A-07 | 2π excess | 2π | 8π / 4 | yes |
| F-04 | printed formula gives 2.7e-4 | 6.2 | the formula is A + B·n^E/√(...), seen on the page image; 2.54 + 115 × 237 / 7540 | no, corrected (text extraction had garbled it) |
| G-03 | line at 3e-5, sixteen times below 5e-4 | 3.3e-5, about fifteen | read from Fig. 5b | yes, wording adjusted |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 42 exact. A-07 matches as words only (equation) and F-04 was not matched (a radical displaced by extraction); both were checked by hand against the page and are verbatim.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01, E-02 (Critical) | The shot-noise limit refers to readout photons, held constant, and the contrast does not scale as √n_m; the reviewer's estimate depends on a calibration the review itself doubts | first part yes; calibration only in words | answered with evidence: the 2π case worked out; comparison with Fig. 11 on the same photon scale added | — |
| C-01, C-02 | Fits over many points place the threshold below the point scatter; Fig. 3b gives 3e-2 to 5e-2 at 200 µs | yes (C-01, C-02 blocks) | none | — |
| C-03 | App. C defines the rule as \|f−σ\|/f against a noise level σ | yes; rechecked: neither the shaded level of Fig. 3c nor that of Fig. 11 reproduces the drawn line | none | — |
| A-07 | The circuit-free threshold of 10 photons matches the amplifier specification (p. 18) | no | answered: too coarse to test a factor of 2π | — |
| D-01 | The value comes from the intercept in Fig. 3b | yes | none | — |
| D-02 | The text credits the phase-resolved method, so the difference of tasks is implied | yes | none | — |
| D-03 | Ref. [32] gives 2-9e-21 W/√Hz for earlier qubit counters, roughly the stated gap | no | answered: these are not the cited work [33] | — |
| E-03 | The stated contrast is with a linear interferometer's √n_m law | yes | none | — |
| E-05 | Stated as "potentially", with the condition of a sizable dispersive shift | partly | severity lowered, Major to Minor | p. 6 ("potentially"), p. 7 (condition); neither abstract nor conclusion rests on the range, so every conclusion stands |
| F-01 | A fit can extrapolate below the scatter | yes | none | — |
| G-04 | Sec. VI says only "we could imagine" higher fields | partly | answered: the conclusion drops the caveat, so Major stays | — |
| H-01 | An application is outlook | yes | none: the abstract calls it direct | — |
| H-02 | The sentence is prospective ("envision") | yes | none: the application rests on it | — |

Contradicted verdicts with Minor severity were also checked against the paper: see corrections 1 and 2.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 called Contradicted, but the sentences after Eq. (1) (p. 4) show that 200 kHz is meant as the self-Kerr | Verdict Partially Supported, confidence Medium; the ambiguity and missing K_aq value remain (Minor) | group_A, ref_24, synthesis | A-03 | yes: Contradicted to Partially Supported |
| 2 | G-03 called Contradicted although Fig. 5b (p. 8) resolves 5e-4 photon, as the caption claims; only the drawn line disagrees | Verdict Supported, no severity, confidence Medium; the line is noted as a figure error | group_G, synthesis | G-03 | yes: Contradicted to Supported (Minor to none) |
| 3 | E-05 rated Major for a hedged prospect that no conclusion uses | Severity Minor; moved from I-5 to Section 4 | group_E, synthesis | E-05 | no; Major to Minor |
| 4 | F-04: the printed formula was misparsed | It reproduces the Ramsey-amplitude curve, which supports the verdict | group_F, synthesis | F-04 | no |
| 5 | C-04 factor; C-08 summary range | five times; 14-17 dB | group_C, synthesis | C-04, C-08 | no |
| 6 | E-01 estimate did not say how far the calibration doubt reaches | Sensitivity to a 2π error stated; calibration-independent comparison with Fig. 11 added | group_E, synthesis | E-01, E-02 | no |
| 7 | A-07 alternative suggested an explanation without saying its effect | Rewritten; paper's cross-check addressed | group_A | A-07 | no |
| 8 | D-03 omitted the reply available from Ref. [32] | Added | group_D, synthesis | D-03 | no |
| 9 | G-04 and I-5: Ref. [33] misdescribed as noting field-tolerant options; in-plane result of Ref. [24] omitted | [33] proposes a separate accumulation cavity in the field; 0.7 T in-plane added | group_G, synthesis | G-04 | no |
| 10 | Sources C-007, C-012, C-013 unverified or unread; F-05 and A-04 said [35], [25] were not opened | Read; records and text updated | citations, group_A, group_F, synthesis | A-04, F-05 | no |
| 11 | "et al. et al." in the sources table | Fixed | synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (unpublished): the paper's scanning range above 10 GHz (E-05) and its dephasing analogy (F-05). No Critical severity or Contradicted verdict rests on it. All sources were read as preprints or abstracts; published versions were not opened.
