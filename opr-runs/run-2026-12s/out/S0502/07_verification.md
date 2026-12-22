# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Makuła et al. 2018 | metadata | could not open | none | kept as unverified; the statement about its baseline step is now marked as recollection |
| C-010 | Langford and Wilson 1978 | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-012 | Manzoor et al. 2004 ([45]) | metadata | could not open | none | added: it was mentioned in E-05 without a table entry; no verdict rests on it |

Valid: C-001 to C-008 and C-011 (9 sources). Records were looked up with `verify_citations.py`; its two mismatches on the first eleven entries are C-008 (record year 2014, online; volume 20 is 2015) and C-009 (diacritic in the first author's name), both the same work. For the nine valid entries the recorded quotation was matched against the copy of the source (full text or abstract record) saved in this run.

The paper's own references flagged by title in the triage ([29], [32]–[36], [38], [39]) were not opened; the synthesis now says this was judged from titles alone.

## 2. Numbers

Read independently from the PDF's vector graphics or embedded image with new scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 widths | 4.1–4.7°, 22–26 Å | 4.3–5.0°, 21–25 Å | axis calibrated on tick labels (checked against the (111) position 33.3°); FWHM over straight baseline between minima; D = 0.91λ/(β cos θ) | yes in substance; range widened to 4.1–5.0°, 21–26 Å |
| B-02 widths implied by Table 2 | 2.8–3.4° for (220), (311); methods said 2.8–3.8° for all | 2.8–3.4°; (111) 3.7–4.1° | β = 0.91λ/(D cos θ) | (220), (311) yes; methods range corrected to 2.8–4.1° |
| A-03 C peak heights, S1–S4 | 2.3, 0.9, 1.6, 2.7 cps/eV | 2.3, 0.8, 1.5, 2.8 | pixel heights against the panel's own y ticks; S1 peaks sit at 0.28 and 0.53 keV | yes within reading error; values updated |
| A-04 | N about 10.7 wt% for 54.8 wt% C; C/O 3.1, 6.3, 7.5, 4.5 | same | 54.8 × 14/72; 26.8/8.7, 36.3/5.8, 54.8/7.3, 72/16 | yes |
| B-05 | FWHM 1.07 and 0.35 nm; σ 0.12, 0.05; count spread 0.15, 0.10 | 1.08, 0.35; 0.12, 0.05; 0.15, 0.10 | σ ≈ FWHM/(2.355 D); standard deviation of ln D over histogram bins | yes |
| C-03 A(340)/A(310) | 6b: 0.30–0.48; 6a: 0.68–0.83 | 6b: 0.29–0.48; 6a: 0.68–0.82 | 6b ordinates → √y/hν at 4.00 and 3.65 eV; 6a with zero at the 600–800 nm median; point abscissae in the two panels coincide and colours match the legends; no constant offset fits 340 and 360 nm together | yes |
| C-03 direct fits to Fig. 6a | 3.1–3.5 eV | 2.7–3.5 eV (3.15–3.47 for windows reaching 340 nm or beyond) | linear fits of (A hν)² | yes, window now stated |
| E-04 ratio I444/I530 | 0.64–1.15, 0.63–1.18, 0.81–1.63, 1.01–1.72 | 0.65–1.16, 0.65–1.20, 0.82–1.65, 1.02–1.75 | 2.5 nm smoothing, zero at 300–320 nm | yes |
| E-02 step | in every one of 44 spectra | in nearly all; faint in a few (e.g. S1 100 K) | derivative near 455–480 nm and plots | corrected |
| E-05, I-3 panel scales | S3 up to about 100,000; about 100-fold | S3 about 80,000; about 70-fold over S1 | axis labels of Fig. 9 | corrected |
| F-01 losses, baseline-subtracted | 10.8, 59.8, 69.6, 95.0%; control 5.9% | same | A(664) minus mean A(750–800), 210 min over post-dark | yes |
| B-02 Table 2 means | 3.31, 3.10, 3.24, 3.22 nm | same | mean of three values | yes |

## 3. Quotations

All 31 claim texts were matched with `build_claims.py` against the paper's unwrapped text: 26 exact, 5 not found (B-02, B-06, D-01, D-02, E-02). All five were checked by hand and are verbatim; they are broken by hyphenation, or by a figure between pages (D-02).

## 4. Consistency

Before the changes below, no difference was found between blocks and the synthesis table. `claims.json` was built from the registry and blocks after the changes, and `build_claims.py` reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The registered sentence is true: S2–S4 do show C and O; EDS is not what establishes PVP. | no | claim re-registered to the sentence that says C and O appear with PVP; severity Major → Minor | Sec. 3.1, last sentence, and Conclusion, first paragraph: PVP retention rests on FTIR; neither uses EDS, so every conclusion stands after a correction |
| A-04 | The text says EDS fractions do not measure loading. | partly | severity Major → Minor | Sec. 3.2, p. 8 ("should not, however, be interpreted as a direct quantitative measurement"); abstract and Conclusion do not use the carbon trend |
| B-02 | Another background and profile give narrower peaks; sizes are called apparent. | yes (confidence Medium; (111) caveat added) | none | — |
| C-03 | A baseline step following [42] was applied before plotting. | yes: the step is not stated and the panels do not show it | none | — |
| E-02 | Components are fitting labels; only reproduced undulations matter. | partly: these do reproduce | severity Major → Minor | Sec. 3.7, p. 18–19: B, G, Y are fitting labels and steady-state PL cannot identify states; the abstract and Conclusion do not use the shoulders, and sub-gap emission from localized states (Sec. 3.7, p. 17) stands without them |
| E-04 | "Predominantly" refers to fitted shape and centres, which do move more in G and Y. | yes | confidence High → Medium (the reading of "predominantly" is a judgement) | — |
| E-05 | The paper concedes that steady-state PL cannot identify defects. | yes: the concession concerns identity, not radiative activity, which the Conclusion restates | blocked-by E-02 removed, since it fails on its own | — |
| F-01 | The values are called apparent band losses, not dye concentration. | yes: neither the baseline change nor the single run is stated | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 was Contradicted on a sentence that is literally true | registry and block now quote the sentence that says C and O appear with PVP; type interpretation | 02, 03_scrutiny/group_A.md, 06, claims.json | A-03 | no |
| 2 | Severity of A-03, A-04, E-02 above what the rubric's test supports | Major → Minor; synthesis problem on EDS moved to minor points; problems renumbered | group_A.md, group_E.md, 06 | A-03, A-04, E-02 | no |
| 3 | E-04 confidence High | Medium | group_E.md, 06 | E-04 | no |
| 4 | Ranges and counts in section 2 (XRD widths, EDS heights, "all 44", PL scale) | updated | group_A.md, group_B.md, group_E.md, 05, 06 | B-02, A-03, E-02, E-05 | no |
| 5 | Statement about [42] given without marking it as recollection; [45] missing from the table | marked; C-012 added | group_C.md, group_E.md, citations.json, 06 | C-03, E-05 | no |
| 6 | Unclear sentence in the summary | rewritten | 06 | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (how [42] treats below-gap absorption; checklist item P-14), C-010 (need for a stated width definition and instrumental width; P-13), C-012 (that PVP–ZnS energy transfer is reported elsewhere). No verdict of Contradicted and no Critical finding rests on any of them.
