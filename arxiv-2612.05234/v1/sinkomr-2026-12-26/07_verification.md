# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | JCGM 100:2008 (GUM) | none (record only; www.bipm.org refused by the session network settings) | could not open | | dropped; the four statements in 05_methods now stand as review judgement |
| C-013 | Caves, Phys. Rev. D 26, 1817 (1982) | none | could not open: recalled in checklist P-10, not opened, and missing from the citations table | | dropped and entered as removed; no verdict used it |

Valid: C-001 to C-008, C-010, C-011 (10 sources). Records matched by identifier lookup, including C-010 (arXiv:2312.00748), whose first lookup had timed out. For C-007 the reference gives the v1 title and the record the current one; authors, year and identifier agree. The supporting quotations were found in the text of the downloaded PDFs and support the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 1 to 4 kHz per photon | 1.0 to 4.0 | 10^0.3 = 2.0; K scales as 1/P; 2/2.0 and 2 x 2.0 | yes |
| D-02 time below 0 dB on a cos² law | 31%; 6.4 s of 20 s | 31.3%; 6.3 s | G/Gmax = 10^-0.65 = 0.224; 2 asin(0.473)/π = 0.313; x 18.1 to 23.7 s = 5.7 to 7.4 s | yes |
| D-02 readings, Fig. 3b image | data -1, +3, +5 dB; curve -10, -2, +2 dB | curve about -11, -1.5, +1.5 dB from pixel columns; data as stated | differences 3 to 9 dB, not 3 to 8 | corrected |
| D-02 dip widths | curve 5.8-7.4 s, data 2.7-4 s | curve 5.5-7.3 s, data about 2.7-3.8 s | 0 dB crossings read from the image | corrected (curve range) |
| F-02, Fig. 8 image | lowest-power trace about 7 dB and -8 dB | about 6.8 dB and -8.4 dB | read from a 300 dpi render | yes |
| D-04, D-01, Fig. 3b image | other sampled minima -12 to -19.5 dB | about -9 to -19.5 dB | the dip near 20.8 s bottoms out near -8.6 dB | corrected |
| B-01 | n = 15 000, shift -15 MHz | 15 300, -15 MHz | (κc/2) x flux / (κ/2)² | yes |
| C-04 | mean 36.8 MHz; Eq. (C3) 39.5 MHz | 36.8; 39.5 | 183.8/5; 32.5 x sqrt(1 + (46/66.71)²) | yes |
| D-03 | gi/gs 1.05-1.07; maxima 6.2-6.3 dB | 1.049-1.055; 6.23-6.26 dB | Eqs. (B33), (B34) at 17 and 18 dB | yes |
| A-05 | 0.73 THz | 0.734 THz | 3.52 kB x 10 K / h | yes |

## 3. Quotations

All 37 claim texts were compared mechanically: 32 exact, 2 matching as words only (C-07, D-02) and 3 not matched (A-04, D-05, F-03). The five were checked by hand against the layout text and are verbatim; line, column and page breaks defeat the match. Page locations were checked per PDF page. The registry gave ref. [38] as cited by the paper for G-04; the paper cites nothing there (it cites [38] in Sec. III C). Corrected.

## 4. Consistency

build_claims.py reported no difference between blocks, registry and claims.json before the corrections. claims.json was rebuilt afterwards. G-02 confidence was changed in the block and in the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major, Contradicted) | Eq. (D7) lets Gmax, Gmin and δΦ vary, so the curve need only track the extrema; the quoted sentence is about the model, and the headline observation of interference stands | yes: App. D requires δΦ(t) to be slow so that it "cannot reshape individual oscillations", so neither it nor slow envelopes can halve the time below 0 dB; D-01 is kept Supported | none; verdict and severity kept | — |

Severity re-rated on the rubric's tests alone: Major. The agreement shown between the phase-sensitive trace and the interference law is a substantial conclusion that needs evidence it lacks; D-01 survives. Not a caveat the paper states. No severity changed.

Contradicted verdicts that are Minor were also checked. B-02 rests on the ±3 dB stated in Sec. III A. F-02 was checked on the Fig. 8 image; the reply that the sentence means powers not plotted is already in the block.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | JCGM 100 unverified and relied on for standard practice | dropped; status removed; verification line now all | 05_methods, 06_synthesis, citations.json, run.json | methods | no |
| 2 | Caves 1982 recalled, not in citations table | dropped; entered as removed | 01_checklist, citations.json, 06_synthesis | none | no |
| 3 | Checklist cited a nonexistent id C-009 for Xu et al. | C-005 | 01_checklist | none | no |
| 4 | Fig. 3b minima range and gap between data and curve | -9 to -19.5 dB; 3 to 9 dB; curve dips 5.5-7.4 s | 00_extraction, group_D, 06_synthesis, claims.json | D-01, D-02, D-04 | no |
| 5 | G-02 reason rested on the omitted +16 dB, which does not by itself narrow the sentence | rests on "limited operating bandwidth" not being shown by ref. [6]; confidence High to Medium | group_G, ref_6, 06_synthesis, claims.json | G-02 | no |
| 6 | Ref. [38] attributed to G-04 as the paper's citation; its card said "noise rises with temperature" and record lookup timed out | corrected from the source and a repeated lookup | 01_checklist, 02_registry, ref_38, 06_synthesis, citations.json | G-04, E-03 | no |
| 7 | Transmon frequency in ref_8 card 0.758 GHz | 0.757 GHz | ref_8 | G-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The two removed sources are not relied on anywhere.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. [12] and other background references of the paper were not opened; the review attributes nothing to them.
