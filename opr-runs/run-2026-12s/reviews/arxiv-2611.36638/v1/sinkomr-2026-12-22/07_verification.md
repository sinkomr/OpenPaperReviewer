# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Only sources with an error or that could not be opened; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Edge et al. 2015 | full_text | error: recorded quotation not verbatim | other | patched with a verbatim clause; status corrected; E-06 unchanged |
| C-008 | Müller et al. 1970 | metadata | could not open | | stays unverified |
| C-009 | Pfeiffer and Schooley 1970 | metadata | could not open | | stays unverified |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019 (16 sources). Quotations of the full-text sources were matched against the downloaded texts; those of the abstract-only sources against abstracts re-opened through OpenAlex. C-001 was also re-read, including its Figure 1.

Records: 18 entries with identifiers matched on lookup. One lookup (C-010, rate limit) failed in the batch run and matched when repeated alone. C-005 lacked a year, now added.

A statement about the paper's reference [70] (not a review source) was wrong: its DOI 10.2314/IWPMA_31 does resolve through doi.org, to a TIB catalogue entry. See correction 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-4, C-02 | strain at 5 MPa 5×10⁻⁵ | 5×10⁻⁵ | 5 MPa / 100 GPa | yes |
| I-4, C-02 | 24 mK | 23.8 mK | \|−500 + 0.24×100\| = 476 K; 476 × 5×10⁻⁵ | yes; 476 K is derived from C-003's plotted couplings, wording fixed |
| I-4, C-02 | 23 mK | 21.4 mK | 0.45 × 380 mK × 0.005/0.04 | no, corrected to 21 mK |
| C-02 | about five times larger | 5.5 to 6.1 | 130/23.8; 130/21.4 | wording fixed to five to six |
| B-02 | about 50 % at 356 mK | 50 % | 1 − 2.5/5 | yes |
| B-02 | other temperatures | 80, 72, 86 % | 1 − 12/61; 1 − 13/46; 1 − 0.13/0.9 | yes |
| B-03 | ratios 2.3 to 4.5 | 3.0, 4.0, 3.8, 4.5, 4.2, 3.8, 2.4, 2.3 | 181/61 … 2.1/0.9 | yes |
| B-07 | factors near 1.2 and 1.3 | 1.20, 1.29 | 183/153; 117/91 | yes |
| E-05 | 2.4×10⁻⁴ | 2.4×10⁻⁴ | 0.24 × 100 MPa / 100 GPa | yes |
| A-04 | 0.1 % | 0.1 % | 0.1 GPa / 100 GPa | yes |

Figure readings behind Major findings (Figs. 2, 3, 4a) were checked by eye on fresh renders: turning points near 3.6 V at 247 to 328 mK, positive signal there, half the reference remaining at 356 mK, control maximum about 0.04 GPa. All agree.

## 3. Quotations

All 37 claim texts were matched mechanically against the paper's text: 35 exact. B-02 (line break inside "70-100%") and F-01 (line break inside "strain-tuning") were checked by hand and are verbatim and correctly located.

## 4. Consistency

After the changes below, verdict, severity and confidence agree between the scrutiny blocks, Appendix A and `claims.json` (rebuilt from the blocks). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | pp. 12–13 word the account as "we interpret", "we suggest", "may be" | yes, I-1 (now states it) | none: the abstract states it unhedged and nothing tests it; Critical kept | — |
| B-01 | the non-monotonic shape repeats at eight temperatures | yes, I-3 and B-01 grant it | none | — |
| B-06 | stress is zero before contact, so the turning point is a zero-stress value | yes: the signal depends on height and the turning points differ | none | — |
| C-02 | the ~250 mK refers to where the blue points reach zero | yes: they are nonzero again at 356 mK | none | — |
| C-04 | the large high-load signal vanishes by 424 mK and the control shows nothing similar | yes, C-04 and D-03 | none | — |
| C-05 | only the direction of change is claimed, not a size | yes: the sign reversal shows that something besides superfluid density acts | none | — |
| D-03 | the control's features are small and persist above its Tc, unlike the pillar's | yes: lower load and different thermal conductance | none | — |
| E-01 | Fig. S1 shows steps in SrTiO3 and a smooth Ti trace | yes, E-01 | none | — |
| E-02 | the text says "we propose" | yes: rated as a candidate only | none | — |
| E-03 | p. 13 cites [65] for monodomain small samples, and bar shape favours c along the axis | yes, E-03; [65] unread and orientation unstated | none | — |
| E-07 | the sentence is conditional on "considering domain mechanics" | yes: rated as a conditional sign match | none | — |
| F-02 | [37]'s peak is relative: it does not exceed the unstrained Tc, which is what p. 5 means by "enhanced" | no: the review said Contradicted | verdict lowered to Partially Supported; severity Major to Minor | p. 5 ("exceeded its zero-stress value ... enhanced"); [37] Fig. 1 and text. The premise holds in the paper's sense; only the omitted recovery needs stating |
| F-05 | p. 13 says "likely" and cites film data on free surfaces | yes, F-05 | none | — |
| G-01 | the author contributions say the stress response was calibrated | partly | wording fixed; verdict kept, since calibration is not described and homogeneity is not measured | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 said [37] contradicts the p. 13 sentence; [37]'s peak returns only to about the unstrained Tc | F-02 rewritten; I-1, summary, section 6 and ref note reworded; F-01 no longer rests on a conflicting premise | group_F, 06, ref_37, citations | F-02, F-01 | F-02: Contradicted/Major/High to Partially Supported/Minor/Medium; F-01 unchanged |
| 2 | B-02 Contradicted although the sentence says "typical" and most temperatures fit | Partially Supported | group_B, 06 | B-02 | Contradicted to Partially Supported (Minor) |
| 3 | 23 mK mis-scaled; 476 K called a quoted coupling | 21 mK; derivation shown | group_C, 06 | C-02 | no |
| 4 | Said the DOI of [70] has no registry record | removed from the synthesis; checklist note corrected | 01, 06 | none | no |
| 5 | "Ten ramps" repeat the sequence; only eight temperatures show it | "eight temperatures" | group_E, 06 | E-02 | no |
| 6 | Said no force calibration exists; the author contributions mention one | "not described" | group_A, group_G, 05, 06 | A-05, G-01 | no |
| 7 | C-004 quotation not verbatim | replaced; status corrected | citations, 06 | E-06 | no |
| 8 | ref_37 listed A-03 as using [37] | removed | ref_37 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-008 (Müller et al. 1970): the note in E-03 that [65] was not opened. No verdict rests on it.
- C-009 (Pfeiffer and Schooley 1970): the HR33 half of F-02 and the [39] part of F-03, both marked as unchecked. No verdict rests on it.
