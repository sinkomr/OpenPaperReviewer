# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Komarek et al. [22] | full_text | error | other (quotation not verbatim) | quotation replaced; statement unchanged |
| C-012 to C-015 | [2], [6]-[8] | metadata | could not open (record only; not searched further) | - | kept, marked unverified |

Valid: C-001 to C-006, C-008 to C-011, C-016 (11 sources). Added in this phase: C-011 to C-016 (mentioned in the review or needed for the defence pass, but not in the table). C-009 and C-010 raised from metadata to abstract (publisher abstracts in the Crossref and OpenAlex records). The quotations of C-001 to C-006 were found in the copies on disk; that of C-008 (abstract) was taken as recorded in Phase 4. Record lookup: all match except C-001, preprint year 2024 against journal year 2025 (expected).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09, I-1 | A1g/A2g 6.3, 1.5, 0.91, 1.08; A3g/A2g 18.5, 5.3, 1.4, 1.5 | 6.26, 1.49, 0.91, 1.08; 18.50, 5.29, 1.39, 1.47 | (a/b)mode / (a/b)A2g, Table S2 | yes; the inference drawn from them did not (row 1 of section 6) |
| C-09 | 25-50 meV between modes | 22.7 and 3.3 meV | (383-200) and (410-383) cm-1 x 0.124 meV | no, corrected |
| C-07 | XY maxima 1.05, 27.7; bounds 5.2, 50 | 1.05, 27.72; 5.18, 50.15 | (a^2+b^2-2ab cos)/4; (a+b)^2/4 | yes; A2g bound has about ±2 uncertainty |
| C-07 | curves about 7 and 54; data 11 and 65 | 6.9 and 53; data about 11 and 62 | black-curve radius on 400 dpi render against the radial axis | corrected; A2g exceeds its bound only marginally |
| C-07 | A3g 2.9 against about 2.5 | 2.89; 2.45 | as above | yes |
| C-06 | ratios and XY maxima at 1.96-2.41 eV match plots | XY 2.6, 41, 3.8; 17, 51, 8.8; 12, 33, 2.3 | as above, compared with Fig. S6 | yes |
| B-02 | angle averages 14.5, 15.6; 18.5, 15.4; 102, 123 | 14.45, 15.61; 18.47, 15.35; 102.0, 123.0 | (3a^2+3b^2+2ab cos)/8 | yes |
| B-01 | A2g 59, 115, 133, 18 | 59.5, 116, 133, 18.5 | Fig. 2b | yes |
| A-07 | q about 1.5 % of the zone boundary | 0.0061 / 0.398 = 1.5 % | 4 pi n / lambda against pi / c | yes |
| D-01 | heating 250-12 K | 250, 12.5 K | P/(4 kappa r) | yes |

Figures looked at again: 2b, S5, S6, S8. S5 shows no A3g peak at 2.21 eV; S8 has no A3g panel there.

## 3. Quotations

All 36 claim texts were matched against the paper's text: 33 exact after the E-02 fix. A-01 (footnote interrupts), A-02 (hyphenated line break) and C-07 (mathematical symbols) were checked by hand and are verbatim. E-02 was not verbatim (a leading "in" that the paper does not have, and a split word) and was corrected.

## 4. Consistency

Verdicts, severities and confidences in the scrutiny blocks, the synthesis table and claims.json (built from the blocks) agree; the validator passes with no warnings.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-09 (Major) | The claim says only "consistent with"; p. 5 states that resonances are not uniquely identified and that anisotropic propagation is not separated; the summary (p. 6) says both remain unresolved; in-plane anisotropy is cited [18] and reported elsewhere (C-010). | partly: [18] was not addressed, and C-010 was not read | answered with evidence; verdict and severity kept | - |

Severity re-rated on the rubric's tests: the stated caveats cover identification of resonances and separation of optics, which on their own would be Minor. They do not cover that the absorption measurement offered as evidence has no stated polarizer and is flat above 2.38 eV, and the abstract states the conclusion without any caveat. The claim needs evidence it lacks and survives narrowed: Major. This is a borderline judgement that another reader could rate Minor; confidence is Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The A2g-normalized quotients were said to move the A1g crossing of unity to 2.21-2.41 eV; A2g's intrinsic ratio is unknown, so the quotient crossing unity means nothing by itself (and A3g's quotient never does) | stated as an illustration under an explicit assumption; intrinsic crossing not fixed | group_C, synthesis | C-09 | no |
| 2 | 25-50 meV difference between modes | up to 23 meV | group_C, synthesis | C-09 | no |
| 3 | "No phase can close the gap" for both A1g and A2g; curve 54 | A1g only; A2g at the edge of its bound; curve 53, data 62 | group_C, synthesis | C-07 | no |
| 4 | [18], which the paper cites for anisotropy, not addressed | added, with C-011 | group_C, synthesis, citations | C-09 | no |
| 5 | [16] and the uncited study reported as unreadable; [16]'s title said to name VOCl | abstracts read; wording fixed | group_A, group_B, ref_16, methods, checklist, synthesis, citations | A-01, B-04, C-09 | no |
| 6 | Spin-flip d-d excitations (1.47-2.00 eV) omitted | added | group_B | B-04 | no |
| 7 | [22] quotation not verbatim | replaced | ref_22, citations | A-02 | no |
| 8 | E-02 claim text not verbatim | corrected | registry, group_E, claims.json | E-02 | no |
| 9 | [48] not opened; its abstract concerns CrOCl, not CrSBr | noted | group_A, synthesis, citations | A-07 | no |
| 10 | Wrong claim ids in "What the paper establishes" | fixed | synthesis | none | no |

No verdict, severity or confidence changed. Final sweep: after corrections, no phase file uses a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified: [2] (C-012; the paper's source for Eq. S1, which was also checked algebraically) and [6]-[8] (C-013 to C-015; the part of E-01 that is not about [9] rests on their records and titles).
