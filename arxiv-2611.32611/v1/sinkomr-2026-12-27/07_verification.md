# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Wu et al. 2024 | abstract | could not open (full text); abstract does not settle the statement | none | stays unverified |
| C-006 | Pace et al. 2007 | abstract | could not open (full text); abstract does not settle the statement | none | stays unverified |

Valid: C-001, C-002, C-003, C-005, C-007, C-008, C-009, C-010, C-011 (9 sources).

The record lookup gave 11 matches (for C-007 the title was not found in the reference text, which is shortened there; authors, year and identifier agree).

Opened again in this phase: C-001 (Europe PMC full-text XML), C-005 (arXiv:1212.0019) and C-008 (arXiv:1002.0943), with the recorded quotations found; abstracts of C-002 and C-011 (OpenAlex), C-003, C-004, C-006, C-007 and C-010 (Europe PMC) and C-009 (OpenAlex). The published version of C-005 was not opened. europepmc.org and www.ncbi.nlm.nih.gov were not tried.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | AZ1 cis/trans 99.5 and 100; AZ3 625 and 425 | same | 219/2.2; 251/2.5; 175/0.28; 153/0.36 | yes |
| B-04 | AZ2 453 and 486; batch #1 8.7 | same | 27.2/0.06; 24.3/0.05; 1.3/0.15 | yes |
| B-05, I-2 | batch factors 4 to 116 | 3.6 to 116 | 425/119 = 3.6; 1000/8.6 = 116 | corrected |
| D-04, I-4 | off-resonant form of Eq. S4; odd in V only at η = 1/2 | same | arctan x − arctan y ≈ 1/y − 1/x; denominators at +V and −V match only for η = 1/2 | yes |
| D-03 | zero-bias check 0.17 nS against 0.15 | 0.17 nS | 10 × 3.10×10⁻⁴ S × (0.19×0.18 meV²)/(0.8 eV)² | yes |
| E-02 | 5, 3, 18 | 4.95, 3.16, 18.1 | Table 3 transmissions | yes |
| I-3, C-02 | half-rise near 4×10¹⁸ (AZ1) and 3×10¹⁸ (AZ3) | 3.8×10¹⁸; 2.5 to 3×10¹⁸ | Fig. 4 at 400 dpi, about ±0.1 decade | yes; "within about 30%" changed to a factor of about 1.5 |
| A-01 | three HRMS values above 10 ppm | two among AZ1-AZ4 (-11.6, 11.7); also 35, -13 and -12 for intermediates | (found − calc)/calc | corrected |
| A-03 | 0.27, 0.22, 0.29, 0.26 nm² | same | π(0.45)²/(4 cos θ), θ = 54, 43, 57, 52° | yes |
| E-01 | calculated HOMO 0.54-0.87 eV | 0.45-0.87 eV | Table 3 | corrected |
| C-04 | three to five points under one decade | four or five points over 0.6 to 1.1 decades | Fig. 4b | corrected |
| F-02 | measured ratios 100 to 500 | 100 to 625 (batch #2), 9 to 119 (batch #1) | Table 2 and Table 1, AZ1-AZ3 | corrected |

Figure readings behind Major findings were checked on rendered pages (Figs. 1, 2, 3, 4, S6, S7, S9, S11; Table S2; Table S4; Eq. S4).

## 3. Quotations

The script matched 24 of 35 claim texts exactly. The other 11 (A-02, A-03, A-04, B-07, C-01, C-02, C-05, D-05, E-05, F-04, F-06) were compared by hand with the text layer: the differences are ligatures, a page or line break, and marked elisions. B-06 had joined two sentences from pages 29 and 36 with an ellipsis; it now quotes the p. 36 sentence only.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with no problems reported. The synthesis table was edited to match (E-02, C-01, E-05).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | AZ1 cis/trans is flagged as underestimated | yes; does not cover AZ3 | none | — |
| B-04 | Fig. 3b puts AZ2 lowest in both batches | no | answered with evidence (mixed definitions) | — |
| B-05 | p. 7 calls the similarity qualitative and reports smaller batch #1 ratios | partly | answered in the block; kept, because the change of ranking is not stated and the AZ4 conclusion ignores the others' spread | — |
| B-06 | Fig. 3 caption says conditions were not strictly the same | no | answered in the block; kept, because the conclusion on AZ4 does not take the caveat into account | — |
| C-01 | current is stated to be an indirect measure; discussion treats AZ1, AZ3, AZ4 as equal | no | severity lowered to Minor | p. 9 and p. 16: the finer ranking is not carried into discussion or conclusions, which stay as they are without it |
| C-02 | Fig. 4b curves give comparable doses; conclusions limit to stated conditions | partly | none: what survives is narrower (dose at two wavelengths), and a headline claim so narrowed is Major | — |
| D-04 | fitted Γ1 and Γ2 differ by up to about 1.5 times, so the fit separates them | yes (the model ties any asymmetry to the ratio) | none | — |
| E-02 | the paper limits agreement to AZ1-AZ3, reports lower calculated values and the AZ4 disagreement; AZ2 is lowest in Fig. 3b and in DFT | partly | verdict changed to Supported (Medium), severity none | p. 3, pp. 13-14 and the abstract's closing sentences: the sentence, read with these limits, matches what is shown |
| E-05 | the claimed agreement rests on the paper's own comparison, not on the citation | no | severity lowered to Minor (verdict stays Contradicted) | pp. 13-14: signs compared directly and the size gap stated; removing the clause changes no conclusion |
| F-01 | p. 16 states the bottom-anchor assumption | yes | none | — |
| F-02 | p. 16 words it as what DFT "suggests" | yes; the abstract states it as the explanation | none | — |
| F-03 | AZ4 has the largest batch difference and no DFT agreement | yes (B-05 comparison) | none | — |
| F-06 | Γ is declared effective (SI p. 33) | yes; that covers N, not length | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | HRMS count | two of AZ1-AZ4, about 12 ppm; intermediates listed | group_A, synthesis | A-01 | no |
| 2 | "AZ2 lowest only as cis/pristine" left out the Fig. 3b measure | wording made like for like | group_B, synthesis | B-04 | no |
| 3 | batch factor range | 3.6 to 116 | group_B, synthesis | B-05 | no |
| 4 | spliced quotation; Fig. 3 caption caveat missing | single sentence; caveat added | group_B, registry | B-06 | no |
| 5 | half-rise agreement "about 30%" | factor of about 1.5 | group_C | C-02 | no |
| 6 | point count and dose span | corrected | group_C | C-04 | no |
| 7 | severity of the finer ranking | Minor | group_C, synthesis | C-01 | no |
| 8 | calculated HOMO range | 0.45-0.87 eV | group_E | E-01 | no |
| 9 | DFT agreement rated as failing although the paper states its limits | Supported; issue on DFT removed from main problems; §2 and §9 updated | group_E, synthesis | E-02 | yes: Partially Supported to Supported |
| 10 | severity of the GGA citation | Minor, moved to section 4 | group_E, synthesis | E-05 | no |
| 11 | measured range compared with DFT | corrected | group_F | F-02 | no |
| 12 | "Blocked by F-03" on a claim that fails on its own missing calculation | removed | group_F | F-04 | no |
| 13 | C-009 cited for more than its abstract says (film as unit; disclosed rules); its URL returned no record | statements reworded or marked unverified judgement; URL changed to OpenAlex | methods, citations.json | none | no |
| 14 | C-010 wording about isomer mix | follows the abstract | methods | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (what the cited earlier work on oligophenylene-azobenzene reports; background to F-05) and C-006 (that the bottom anchoring is unchanged on isomerization; an assumption noted under F-01). No Critical severity or Contradicted verdict rests on either.
