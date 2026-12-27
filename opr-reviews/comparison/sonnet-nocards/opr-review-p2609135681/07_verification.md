# Verification log

Done in a fresh context: no (this run used a single agent and no sub-agent tool was available; the checks below were made by the same agent that wrote the review, mitigated by programmatic comparisons of every quotation, every verdict triple and every confirmed citation quote against its source text)
Web access: yes

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Chen et al., Sci. Bull. 68, 674 (2023) (paper's ref. 29) | metadata | could not open | n/a | kept as unverified; no verdict rests on it |
| C-010 | Dobrev, Thin Solid Films 92, 41 (1982) (ref. 15) | metadata | could not open | n/a | kept unverified; F-02 is Cannot Evaluate |
| C-011 | Hibbs et al., Thin Solid Films 122, 115 (1984) (ref. 16) | metadata | could not open | n/a | same |
| C-012 | Hirsch and Varga, Thin Solid Films 69, 99 (1980) (ref. 17) | metadata | could not open | n/a | same |
| C-013 | Yao et al., PCCP 25, 28727 (2023) (ref. 12) | metadata | could not open | n/a | unverified; F-03 relies on the title only and is Medium confidence |
| C-014 | Ching et al., PRB 66, 235106 (2002) (ref. 14) | metadata | could not open | n/a | same |
| C-015 | Anders, Thin Solid Films 518, 4087 (2010) (ref. 23) | metadata | could not open | n/a | unverified; corrigendum content not opened |
| C-016 | Pilloud et al., Surf. Coat. Technol. 174-175, 338 (2003) (refs. 1, 22) | metadata | could not open | n/a | unverified; only used for the duplicate-reference point |
| C-017 | Patsalas and Logothetidis, J. Appl. Phys. 90, 4725 (2001) (ref. 21) | metadata | could not open | n/a | unverified; used by title only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources; C-001, C-002 and C-006 read in full text through arXiv versions; C-003, C-004, C-005, C-007 and C-008 as abstracts only). All 17 records match their reference text in `verify_citations.py` (after the identifiers of C-001, C-002 and C-006 were given as the journal DOIs, because the arXiv records carry preprint years). No source was found to be misattributed, unsupported or nonexistent. The paper's own references were checked by record in Phase 1 (32 of 32 DOI records match; reference 11 matched separately).

Two statements rest on the reviewer's recollection and no source for them was opened: the Pauli paramagnetic scale of 1.86 T per K times Tc, and the Mott VRH validity condition (T0/T of about 50). They are labelled as such in the review and no Contradicted verdict or Critical severity depends on them alone: C-04 (Critical) rests on Fig. 5 (R changes by about 6 % over the window), Figs. 7 and 8 (T0 values) and the paper's own T^-1/4 formula; E-01 (Major) on Eq. 1, Eq. 2, the abstract and C-008.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, 06 | xi of 7.2, 5.5, 5.0 nm for Hc2(0) of 6.4, 10.9, 13.0 T | 7.17, 5.49, 5.03 nm | xi = sqrt(Phi0 / (2 pi mu0Hc2)), Phi0 = 2.0678e-15 Wb | yes |
| C-04 | slope of the Mott line in Fig. 5 about 0.43; T0 about 0.034 K | 0.431; 0.0344 K | slope = (6.485 - 6.345) / (0.67 - 0.345); T0 = slope^4 (plot readings) | yes |
| C-04 | R changes about 6 % over 15 to 50 K; about 15 % over the plotted range | 5.9 %; 15.0 % | exp(0.431 x (15^-1/4 - 50^-1/4)) - 1 = exp(0.431 x 0.1321) - 1; exp(0.140) - 1 | yes |
| C-04 | T0/T of 2e-3 at 15 K; (T0/T)^(1/4) about 0.2 | 2.3e-3; 0.22 | 0.0344 / 15 | yes |
| C-04, 3.1.1 | highest-T0 film T0/T about 0.04 | 0.04 | 0.6 / 15 | yes |
| C-04 | Mott criterion T0/T of about 50 | 50.6 | (8/3)^4 | yes (formula from recollection) |
| C-04 | xi about 90 nm for T0 = 0.03 K; about 700 nm for 6e-5 K (assumed N(EF) = 1e22 per cm3 per eV) | 89 nm; 703 nm | xi = (18 / (kB T0 N(EF)))^(1/3), kB = 8.617e-5 eV/K | yes (assumption stated) |
| C-04 | T0 is 1.4 to 5.4 orders below the fit temperatures | log10(15/0.6) = 1.40; log10(50/6e-5) = 5.92; log10(15/6e-5) = 5.40 | smallest ratio 15/0.6, largest taken against 15 K | yes (stated as 1.4 to 5.4, using 15 K for both ends) |
| B-04 | R changes about 25-fold, column width about 1.6-fold | 24.6; 1.62 | 1300/52.8; 34/21 (plot readings) | yes |
| B-07 | about 15 to 1300 Ohm/sq, about 2 decades | 1.94 decades | log10(1300/15) | yes |
| C-09 | T0 spans four decades, 6e-5 to 0.6 K | 4.0 | log10(0.6/6e-5) | yes |
| D-01 | T0 of 1.8e-3 to 0.13 K, 1.9 decades | 1.86 | log10(0.13/1.8e-3) | yes |
| D-01 | Tc ratio 1.8 | 1.81 | 3.8/2.1 | yes |
| E-04 | free-exponent Hc2 at 1.8 K about 5.4 T | 5.37 T | 6.4 x (1 - (1.8/3.05)^3.47) | yes (Tc of 3.05 K read from Fig. 4b) |
| E-01 | Pauli scale about 5.7 T; Hc2 at 1.8 K about 0.88 of it | 5.67 T; 0.88 | 1.86 x 3.05 | yes (from recollection) |
| E-01, E-04, 05_methods Topic 4 | synthetic WHH data fitted by the free-exponent form: R^2 0.9996, H0 about 11 T, n about 1.3; parabola R^2 0.9966, H0 8.2 T | 0.99961 (Tc free) or 0.99958 (Tc fixed), H0 10.9 or 11.3 T, n 1.40 or 1.33; parabola 0.9966, 8.23 T | script `scripts/whh.py` in the work folder: WHH solved with the digamma form, Tc 3.05 K, slope 4.9 T/K, Gaussian noise 0.05 T, 15 points from 2.0 to 3.0 K | yes (stated as about 11 T and n of about 1.3 to 1.4; the review text gives "n of about 1.3", within rounding of 1.33 to 1.40) |

## 3. Quotations

Every claim text in `claims.json` (41) was compared by program with the extracted paper text after normalising whitespace and hyphenation: 40 matched; C-05 is split in the extraction by an interleaved figure caption (page 4 to page 5) and was checked by hand against the PDF. One quotation in the group B file ("reduced crystalline coherence") and one in `05_methods.md` ("shifts toward lower diffraction angles") were corrected to the paper's exact words. Quotations from sources (C-001 to C-008) were compared by program with the source text or abstract record: 8 of 8 verbatim. Locations were checked against the page images.

## 4. Consistency

Verdict, severity and confidence of every claim were compared by program across the scrutiny blocks, `claims.json` and the verdict table of the synthesis: 0 mismatches. Group summaries in the scrutiny files agree with the totals (6 Supported, 16 Partially Supported, 13 Unsupported, 4 Contradicted, 2 Cannot Evaluate).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-04 (Critical) | Linear ln R against T^-1/4 is how VRH is identified; the Arrhenius form was excluded in Fig. 5; T0 is a fitted parameter. | yes, C-04 block and Topic 3: the claim of identification fails because the fitted variation is only about 6 %, T0 is far below T, and the T^-1/2 comparison is not quantitative; the verdict rests on the paper's own numbers (Fig. 5 slope, Fig. 7 values) | none; wording kept to "not identified" |
| C-10 (Critical) | T0 increases monotonically with R over four decades, as expected for stronger localization. | yes, C-10 block: a correlation of two derived quantities; no independent localization evidence | none |
| D-03 (Critical) | Fig. 8 spans nearly two decades of T0 with no trend in Tc, a direct observation. | yes, D-01 is Supported; D-03 block explains the selection, the power-density confound, the unvalidated T0 and the tension with Fig. 1 | none |
| D-04 (Major) | xi (7 nm) is much smaller than the columns (25 nm), so pairing within a column is natural; transport is boundary-dominated. | yes, D-04 block: possibility is conceded, but the paper's own phase-coherence sentence and C-006 point to boundary coupling setting Tc | none |
| C-02 (Major) | Fig. 1 shows a clear metal-to-insulator tuning with flow. | yes: accepted as shown for one series; "controlled" and the extent of the insulating regime are not | none |
| C-05 (Major) | The text claims "systematic curvature" in the T^-1/2 and 1/T forms. | yes: the 1/T curvature is accepted; T^-1/2 is not separable by eye on the plotted scale, and the review states that this is a visual judgement at Medium confidence | none |
| C-11 (Major) | R is accepted as a measure of disorder (stated in Sec. III). | yes: composition and stoichiometry also vary with the same controls | none |
| E-01, E-03, E-04, E-05 (Major) | The text and caption say the extrapolation is model-dependent and the power law is empirical. | yes: the verdicts are Partially Supported because the paper does say this; the abstract states one number | none |
| F-06 (Major) | The paper claims tunability, not superiority of IBAS. | yes: the title and abstract attribute the platform to IBAS; the narrower tunability statement is accepted | none |

No verdict was changed on the merits in this phase.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sheet-resistance range of Fig. 7 first read as 20 to 800 Ohm/sq | re-read from the log axis as about 15 to 800; text updated | 03_scrutiny/group_B.md, 00_extraction.md | B-07 | no |
| 2 | In the extraction, Fig. 2 listed a 1500 Ohm/sq sample (low-resolution read) | corrected to the labelled 1300 Ohm/sq | 00_extraction.md | B-01, B-07 | no |
| 3 | Orders-of-magnitude gap between T0 and the fit window stated as "3 to 6" | recomputed as 1.4 to 5.4 | 03_scrutiny/group_C.md | C-04 | no |
| 4 | Fig. 8 T0 range ("nearly two orders") was first doubted | re-measured from the log axis: 1.9 decades, the text is right; D-01 changed from Partially Supported to Supported on this basis before writing the final blocks | 03_scrutiny/group_D.md | D-01 | yes, within the run, before any file was finalised; the final value is Supported |
| 5 | Characterisation of Beloborodov et al. as "regardless of mechanism" overstated | reworded to what the review says (stretched-exponential behaviour generic in granular arrays, several explanations advanced) | 03_scrutiny/group_C.md | C-10 | no |
| 6 | Header line for citation verification and a mis-stated orders-of-magnitude figure for the VRH criterion in the synthesis | reworded; "about four" and "about three" orders | 06_synthesis.md | C-04 | no |
| 7 | Ref. 11 was recorded as "not checked" | matched with a separate Crossref query | 01_checklist_and_references.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error). References that remain unverified are listed in section 1 and in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 29: C-07, C-01 context), C-010 to C-012 (refs. 15 to 17: F-02, Cannot Evaluate), C-013 and C-014 (refs. 12 and 14, by title: F-03), C-015 (ref. 23: B-05), C-016 and C-017 (refs. 1/22 and 21, by title: F-04). The Pauli-scale and Mott-validity statements rest on recollection and are labelled as such. Statements resting on abstracts only: C-003 (E-04, E-06), C-004 (F-04, B-01), C-005 (C-07), C-007 (C-05), C-008 (E-01).
