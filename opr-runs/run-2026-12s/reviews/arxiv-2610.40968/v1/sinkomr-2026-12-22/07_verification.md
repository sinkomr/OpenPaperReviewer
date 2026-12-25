# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Wildes et al., erratum, PRB 113, 019902 (2026) | metadata | could not open (403) | — | keep as unverified; B-07 confidence lowered to Medium |

Valid: C-001 to C-008, C-010, C-011 (10 sources). C-011 (ref. [20]) was added: it was opened in Phase 1 but had no entry. Record lookup: 8 matches; C-003, C-006 and C-010 report a year mismatch only because the reference gives the journal year and the identifier is the arXiv preprint. Quotations were matched in the fetched texts (C-001 by hand, two-column layout; C-008 against the OpenAlex abstract). C-008 is confirmed at abstract level only.

## 2. Numbers

Reanalysis scripts model.py, dig.py, refit.py and sens.py were re-run; extra variants (common seed, 0.6 T rows, bare P1/P2 energies 89.6 and 95.0) were run for robustness.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 refit λ, 4–85 K | 2.84, 2.68, 2.40, 2.17, 1.98 | same; variants within 0.07 | refit.py, rob run | yes |
| D-02 damped | 2.85, 2.70, 2.52, 2.28, 1.99 | same | sens.py | yes |
| D-02 with P1, P2 | 2.53, 2.20, 2.47, 2.16, 2.02; "monotonic trend largely disappears" | same values; 2.47 − 2.20 is 1.3 × combined error | sens.py | numbers yes; wording overstated, corrected |
| Topic 4 g offset | about 0.05 below, 1.97–2.08 | 0.04–0.10 below at 4–80 K; 2.28 at 85 K | refit.py vs Fig. 5d | no, corrected |
| E-01 (now E-04) damping share | a quarter to a third | 0.106 / 0.285 = 0.37 | step 2.68→2.40 vs 2.70→2.52 | no, "about a third" |
| A-02 Boltzmann factor at 4 K | about 1e-19 | 1.4e-17 to 9e-20 | exp(−ν/2.78), ν 108–122 | no, corrected |
| B-02 fields | 13.2 T, 5.7 T | 13.15, 5.66 | (E0M − E0P3)/(g·0.46686) | yes |
| B-02/Topic 2 widths | FWHM list; ≈6 and 7 at 85 K | same | dig.py | yes |
| B-04 | 4.64 at 7.96 T; 2λ 4.69 | same | model.py | yes |
| B-01 | 105.2, 110.0 at 9 T | same | dig.py | yes |
| B-07 | 123 T | 123.4 | 121/(2.1·0.46686) | yes |
| C-01 | Δ 0.95/1.07, 1.21/1.31; 3×3 values | same; 80 K 3×3 gives 1.24 (plot 1.25) | model.py; markers coincide in Fig. 5b | yes |
| D-04, D-05, D-06 | β 0.04, rms 0.9; Eq. 3 values | same | model.py | yes |
| E-04 | n ≈ 3 | 2.99 | ln 0.823 / ln 0.937 | yes |
| C-005 values (B-02, D-02) | g 2.8 flat to 70 K, 2.35 at 80, 2.0 at 90 | about 2.3 and 1.97 | read from its Fig. 3 | yes |

Fig. 3 at 80 and 85 K was looked at again: at 6 T the line spectrum is one broad peak.

**What the reanalysis supports.** It supports that a fit of this model family to positions taken from the published maps gives a lower λ at 80 K than at 50 K, and that this survives linewidths, seeding and averaging choices. It does not test raw data, uses the 3×3 form, and at 85 K is weakly constrained. Its P1/P2 variant shows that the shape of λ(T) depends on the model, but does not establish that the decrease vanishes.

## 3. Quotations

All claim texts are matched mechanically by build_claims.py against plain.txt. The E-01 text had dropped the paper's "suggests that"; it is now E-04 with the hedge restored. Result: 21 exact, 1 as words only (C-02), 7 not found mechanically (A-03, B-01, B-07, C-01, D-04, D-06, D-07; two-column line breaks, hyphenation, symbols). All eight were checked by hand against plain.txt and paper.txt and are verbatim and correctly located.

## 4. Consistency

Blocks, synthesis appendix and claims.json were rebuilt from the registry and blocks; the validator checks agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The drop is reproduced by an independent refit and a later study sees a decrease above 70 K | yes | none; wording of P1/P2 test narrowed | — |
| D-03 | p. 6 states that λ falls by a larger fraction, so "similar" is qualitative | partly | noted; blocked-by D-02; kept Major (headline claim, narrower form stands) | p. 6 |
| B-02 | p. 3 says the 4 K crossing is out of range; 5.6 T follows from the fit | now | 4 K point acknowledged; Major kept for the 85 K value, which the paper does not mark as unresolved | p. 3 answers the 4 K part only |
| B-05 | p. 3 says components are indistinguishable only above 85 K | yes | none (Fig. 3 shows one broad peak) | — |
| C-04 | p. 4–5 state the splitting is unresolved and extrapolated; the model value matches an earlier measurement | no | verdict Contradicted → Unsupported; severity Major → Minor | p. 4 "remain unresolved within the linewidth"; p. 5 "extrapolated". No abstract or conclusion rests on it |
| E-01 | Abstract and Sec. IV say "possible", "may", "requires confirmation" | partly | split: E-01 (hedged conclusion, headline) Supported; E-04 (p. 6 wording) Partially Supported, Minor | Abstract, last sentence; Sec. IV, final paragraphs. The conclusions carry the caveat, so none needs narrowing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 cited Vaclavkova against the model size, although its measured 1 cm−1 matches the paper's 4 K value | Rewritten; re-rated | group_C, synthesis, ref_14 | C-04 | Contradicted/Major → Unsupported/Minor |
| 2 | E-01 judged a sentence with its hedge removed and ignored the stated caveat | Split | registry, group_E, synthesis, methods | E-01, E-04 | E-01 → Supported; E-04 new |
| 3 | P1/P2 sensitivity overstated | Narrowed | group_D, synthesis | D-02 | no |
| 4 | g offset, damping share, Boltzmann factor | Fixed | methods, group_E, group_A | D-02, A-02 | no |
| 5 | Wildes erratum recorded as "no notices" | Recorded, C-009 | ref_90, checklist, citations, synthesis | B-07 | confidence High → Medium |
| 6 | Independent resonance fields (C-005) and far-infrared data (ref. [20]) not used | Added | group_B, group_D, group_E, synthesis | B-02, D-01, E-02, B-07 | no |
| 7 | Broken sentence in summary; B-02 did not say p. 3 discloses the extrapolation | Fixed | synthesis, group_B | B-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Wildes erratum): only the statement that an erratum exists and, from a search summary, that it concerns orientation. B-07 uses the original article [C-004] and Vaclavkova's reference to the same transition [C-001].
