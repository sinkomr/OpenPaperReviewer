# Verification log

Done in a fresh context: yes
Web access: yes (record lookups through verify_citations.py; source texts from the copies opened in Phase 4)

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Each recorded quotation was found mechanically in the text of the version read. C-002 and C-001, on which Major findings rest, were reopened at the passages used.

Records: C-005 and C-008 match the arXiv record. C-001, C-002, C-003, C-004, C-006 and C-007 differ from it in year only (preprint year against journal year). The journal DOI records of the first five match the year given; for C-001 the title did not compare mechanically because of markup in the record. The Howe record carries a correction, whose content was not read. Published versions were not opened; statements that depend on them (A-02 bandwidth, B-08 Table V, E-09) say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-2 | composite gain about 22–28 dB at 300–380 MHz | medians 23.5 dB (300–340), 27.7 dB (340–380); 22.1 dB (280–300) | black path of Fig. 1, gridlines 0–1000 MHz and 10 dB steps | yes |
| B-01 | gain ≥ 30 dB continuously 383–471 and 617–756 MHz | about 385–468 and 629–733 MHz, with dips to 27.4 dB outside | same path | no, corrected |
| B-02 | 69 % of 380–800 MHz above 30 dB; dips 27–29 dB; 24.8 dB at 780–800 | 69 %; minimum 27.2 (470–610); 24.8 | same path | yes |
| C-01, I-2 | median 3.00, range 2.42–4.89; 89 % inside 2.5–3.5, 9 % above | 3.00, 2.42–4.89; 89.4 %, 8.8 % | black path of Fig. 3, 300–700 MHz | yes |
| I-2 | 4.4 toward 700–710 MHz, listed with the in-band excesses | maximum 3.73 at 690–701; 4.44 at 700–711 | same path | partly, reworded |
| E-08, I-1 | ≤ 7.5 quanta over 367–457 MHz at 50 mK | 367.5–454.5 MHz continuous, and 456.5 | black path of Fig. 6b | yes |
| E-08, I-1 | 359–457 MHz at 10 mK | 365.5–456.5 continuous; isolated points from 359.5 | Fig. 6a | no, corrected |
| E-08, I-1 | about 10 quanta at 460 MHz | 8.3 (50 mK), 9.1 (10 mK) | Fig. 6 | no, corrected to about 8–9 |
| E-09 | 150 mK is 16 quanta at 200 MHz, 6.3 at 500 MHz | 15.6, 6.25 | T k/(h f), h f/k = 9.60 and 24.0 mK | yes |
| E-07 | 1.3–2 dB predicts 4.0–4.7 quanta; 5.6 needs 2.7 dB | 3.95–4.73; 2.67 dB | (2.8+0.5)/η − 0.5; η = 3.3/6.1 | yes |
| A-04 | about 10 and 0.6 photons | 9.9 and 0.62 | Bose–Einstein at 100 mK | yes |
| B-06 | phase velocity 6×10⁻³ c | 6.0×10⁻³ c | 2 × 0.45 m × 2 MHz | yes |
| C-05 | 4.8 dB for 2.5 quanta | 4.77 dB | η = 1/3 | yes |
| C-03 | at or below about 3.1 quanta over 390–480 MHz | maximum 3.14 with the three named pumps | Fig. 3 single-pump paths | yes |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exactly, F-02 as words only (page break), B-10 and C-06 not matched (hyphenation; superscripts interleaved). The three were compared by hand and are verbatim. Quotations of the paper in the synthesis for the Major findings were checked against the abstract, Sec. VI and footnote 87.

## 4. Consistency

build_claims.py found no difference in verdict, severity or confidence between the blocks and the registry; claims.json was built from them. The synthesis table agrees (validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | "gain exceeding 30 dB" means peak gain, and Sec. III B and Sec. VI give 380 MHz | yes, in the block and I-2 | none: the abstract's headline sentence still holds only in a narrower form, which the headline rule rates Major | — |
| C-01 (Major) | 89 % of the band is inside the range; Sec. IV D 1 notes the 580 MHz gap; uncertainty is 0.25–0.33 | partly | answered with evidence: gap and uncertainty added to the block and I-2; the excess near 300 MHz stands | — |
| E-08 (Major) | Fig. 6 caption says the result is within target; the circulator is specified for 400–450 MHz, where it is met; other pumps or circulators could widen the range | yes (pumps, specified band) | none: Sec. VI states the requirement as met without a frequency limit, while Sec. II gives 200–500 MHz and 390–480 MHz | — |
| E-09 (Major) | the footnote says "similar", and the cited study assumes detector noise of order the cavity temperature (≈150 mK) or less | no | answered with evidence: added to the block and I-1; an assumption is not a reported amplifier target or a derivation, so E-08 still lacks support for 7.5 quanta | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | continuous ≥ 30 dB intervals too wide | about 385–468 and 629–733 MHz | group_B.md | B-01 | no |
| 2 | 10 mK interval and noise at 460 MHz | 366–457 MHz; 8–9 quanta | group_E.md, 06_synthesis.md | E-08 | no |
| 3 | 4.4 quanta at 710 MHz listed as inside the band | 3.7 near 700; 4.4 just past the band | 06_synthesis.md | C-01 | no |
| 4 | the paper's stated 580 MHz gap not mentioned | added | group_C.md, 06_synthesis.md | C-01 | no |
| 5 | the cited study's detector-noise assumption not weighed | added | group_E.md, 06_synthesis.md | E-09 | no |
| 6 | a requirement on repeatability attributed to C-003 | reworded so that only the gain kind and loss referral rest on it | 05_methods.md | B-13 | no |
| 7 | citation verification marked partial although every source relied on was opened | all | 06_synthesis.md, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The published versions, the Howe correction and Table V were not read; the review says so where it matters.
