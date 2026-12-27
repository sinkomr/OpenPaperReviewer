# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Bardeen 1962 (ref 29) | metadata | could not open | — | stays unverified; no finding rests on it |
| C-009 | Correction notice to ref 39 | metadata | could not open (text not opened) | — | entry added; unverified |
| C-010 | Shan et al. 2016 (ref 35) | metadata | could not open (not opened) | — | entry added; unverified |
| C-011 | Kim et al. 2026 (ref 9) | metadata | could not open (not opened) | — | entry added; unverified |

Valid: C-001 to C-007 (7 sources).

- Record lookup: 10 of 11 matched. C-008 failed on this run (lookup failed); Phase 1 had recorded a match.
- C-001 to C-005 carry the Critical and Major findings. The downloaded full texts were searched for the passages used, and the quotations of C-001 to C-005 and C-007 matched mechanically. C-001 Eq. (8) (stated for kBT ≪ Δ) and C-005 (30 MA/cm² at 5 K, Tc 7.5 K, another film) were read directly.
- C-006's quotation was checked by eye (the two-column layout defeats the match). It gives the Pt spin accumulation, not the magnon chemical potential; a note now says the µV scale of the latter comes from Fig. 6. D-07 is unchanged.
- C-005's reference year did not match the record (2010; the version read is v2, 2011). The reference now gives both.
- C-009 to C-011 were relied on in Phases 1 or 3 but had no table entry.

## 2. Numbers

Figure values were re-extracted from the PDF's vector graphics, and Eq. (3) was re-evaluated with an independent quadrature.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 A(0), AlOx mean, 2 K | 123.5, about 97 nV | 123.5, 97.2 | Fig. 3a markers | yes |
| D-01 implied B | 152.7, 125.6, 86.6, 62.7 nV | same | linear fit of M on A, B at M = 0; rms about 2e-4 | yes |
| D-01 1.261, 122.6 nV | 40.584/32.186 | 1.261, 122.6 | 97.2 × 1.261 | yes |
| D-02 M for B −5%, 0, +5% | 1.72, 1.53, 1.42 | 1.72, 1.53, 1.42 | (B − 108)/(B − 123.5) | yes |
| D-03 current density | 1.1 MA/cm² | 1.1 | 2.2 mA / (10 µm × 20 nm) | yes |
| D-03 Ic ratio, 6 K over 5.5 K | 0.35; 0.71 | 0.35; 0.72 | (1−t)^1.5; [1−t²]^0.504 | no, corrected |
| D-03 Δ/Δ0 at depairing | 0.79 | 0.791 | Γ/Δ0 = 0.69²/2 = 0.238 in Eq. (8) | yes |
| D-03 M with 0.79 | 1.36, 1.19 | 1.36, 1.19 (standard Δ0: 1.47, 1.26) | Eq. (3) | yes; second pair added |
| D-03 GL at Ic/Idp = 0.1 | 0.9993; M−1 ≈ 0.001 | 0.99926; 0.0012, 0.0007 | GL, then Eq. (3) | yes |
| D-04 curves | 1.56, 1.28, 1.005, 0.83; 1.77, 1.43, 1.07, 0.84 | 1.57, 1.28, 1.005, 0.83; 1.78, 1.44, 1.07, 0.84 | Eq. (3), δμ = 10 µeV | yes, to 0.01 |
| D-05 300 µeV | 1.74, 1.51, 1.20, 0.99 | 1.75, 1.51, 1.20, 0.99 | Eq. (3) | yes, to 0.01 |
| D-10 integrals | 1 : 1.38 : 1.75 : 1.85 | same; also rises for δμ = 1 and 100 µeV | zero-current integral | yes |
| D-10 change at 5 K | −2.9 nV | −2.89 | (0.828 − 1) × (62.7 − 45.9) | yes |
| D-08 3 K data | about 1.45 | 1.49 and 1.35 at ∓1.5 mA | Fig. 4b markers | reworded |
| A-05 Ic at heated T (random) | 1.99, 1.84, 1.58, 1.10 mA | same | Eq. (E1) | yes |
| A-06 field (random) | 0.094 mT | 0.094 | μ0 I/(2w) | yes |
| A-03 difference (random) | 0.00052 ± 0.00051 | same | quadrature of the errors | yes |

Figs. 6, 7 and 9 were viewed once and agree with the cosmetic points and A-06. The quadratic fits of C-01 to C-03 were not refitted.

## 3. Quotations

All 30 claim texts were matched against `paper_raw.txt`: 26 exact and 1 as words only (D-04; numbers checked by hand). B-01, D-05 and E-03 were not found because of hyphenation or an interleaved superscript; all three were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with no problems reported. Before the changes below, verdicts, severities and confidences agreed between blocks and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 / E-01 (Critical) | Sec. V says Eq. (2) holds only in a limited range; even a proper depairing law gives M of the right size | partly; I-1 quoted only the paper's Δ0(T) | answered with evidence: 1.47, 1.26 with the standard formula now stated, with why it still needs Ic = Idp; paper's caveat acknowledged and shown not to be carried into the conclusions | — |
| D-08 (Critical) | With the standard Δ0(T) the 3 K curves approach the data; B was measured (App. D) | no for the first | answered: the same change puts 2 K at about 1.75 against about 1.5; B is still not reported | — |
| D-01 (Major) | Sec. V's "YIG/AlOx/Nb" is loose; App. D's reference device is what was used | yes | none | — |
| D-02 (Major) | App. D gives the correction | yes | none | — |
| D-04 (Major) | Standard formula improves 3 K | no | answered with evidence; severity kept (Fig. 4b must be redone) | — |
| D-05 (Major) | Fig. 4b varies little with δμ | yes (300 µeV test) | none | — |
| C-04 / E-02 (Major) | YIG/Nb at 4–5 K is near 0.8 Ic with little change, against a generic near-Ic effect | no | answered: not decisive, since coupling is weak there (Fig. 2b); severity kept | — |
| D-10 (Major) | Fig. 2b shows weak excitation at 4–5 K, and the 4 K curves are nearly flat | partly | severity lowered to Minor; confidence High to Medium ("overlap" can be read more narrowly) | Sec. V, "as shown in Fig. 2(b)", and Fig. 4b at 4 K: the lack of a resolved change remains understandable and no headline claim depends on the model-integral statement. The 5 K predicted change (2.9 nV) is near the ±2 nV errors |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ic ratio 0.71 | 0.72 | group_D | D-03 | no |
| 2 | Full-depairing comparison used only the formula the review calls wrong | standard-formula values added | group_D, group_E, synthesis | D-03, E-01 | no |
| 3 | 3 K data summarised as 1.45; effect of standard Δ0(T) on agreement not said | both points and both temperatures given | group_D, synthesis | D-04, D-08 | no |
| 4 | D-10 severity | Major to Minor, confidence Medium; I-5 moved to Section 4, former I-6 is now I-5 | group_D, synthesis, claims.json | D-10 | no; severity yes |
| 5 | Reply from the 4–5 K data missing | added | group_C, synthesis | C-04 | no |
| 6 | C-005 year; C-006 note; three sources missing from the table | fixed and added | citations.json, ref_34, synthesis | D-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the paper's source for Eqs. (2) and (E1); nothing in the review rests on its content), C-009 (the statement that ref 39 has a correction, from the Crossref record), C-010 (ref 35 was not opened; D-07 rests on C-006) and C-011 (ref 9 record only).
