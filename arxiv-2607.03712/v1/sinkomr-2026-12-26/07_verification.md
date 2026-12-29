# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record lookup first reported a year mismatch for C-001, C-002 and C-006, whose reference text gave no year; the year was added and all 7 then matched. Quotations for C-001, C-002 and C-004 to C-007 were matched mechanically against the downloaded text. C-003 was checked against the OpenAlex abstract; its full text was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Fig. 4c 10 % slopes, 1–9 T | −1.37, −1.59, −1.83 T/K | −1.38, −1.62, −1.81 | own marker centroids, linear fit of H on T | yes |
| D-01, Fig. 4c 90 % slopes, 1–9 T | −7.3, −11.9, −20 | −7.2, −12.0, −21 to −22 | same | yes |
| D-02, "in no window is the parent the steepest" | — | false with 0 T points | 0 T 10 % points 43.8, 43.75, 42.25 K; 0–2 T: −0.95, −0.78, −0.90 | no |
| D-01, D-02, source of the quoted slopes | not identified | parent 0–9 T, Sb 0–3 T | 0–9 T: parent −1.30 and −6.24; 0–3 T: Sb −0.92, −1.08, −6.7, −13.6 | new finding |
| D-08, base-10 slopes | 550, 405, 325, 216 K | 369 (4 T), 283 (6 T); 574 (1 T) | colour-marker fits on Fig. 5a against Fig. 5c 370, 285, 610 | yes |
| D-08, factor | 2.30 | 2.303 | ln 10 | yes |
| D-03, orbital Hc2 | 214, 351 T | 214, 351 T | 0.693 × 6.7 × 46; 0.693 × 11.5 × 44 | yes |
| D-03, Maki and paramagnetic estimate | 3.4–6; 55–60 T | 3.4–6.1; 57–58 T | √2 H/(1.84 Tc); H/√(1+α²) | yes |
| A-05, A-07, c axis | 8.592 … 8.668 Å | matches | Fig. 1c read | yes |
| B-03, B-04, Raman shifts | about 1.7 and 8 cm⁻¹ | matches | Fig. 2b read | yes |
| C-12, E-05, Jc ratio | about 20 | about 1600/75 | Fig. 6b read | yes |
| B-06, interpolation | −47 cm⁻¹ | −46.8 | 0.6 × (138 − 216) | yes |
| D-05, coherence length | 1.24 nm | 1.24 nm | √(Φ0/2π·214 T) | yes |
| C-06, ρ(300 K) | 4.9, 4.2, 8.2, 5.0, 9.6, 6.5, 10.2 | matches | Fig. 3a read | yes |
| C-11, ΔT | 6.0, 5.5, 3.3, 4.2, 3.1 K | matches | Fig. 7b read | yes |

## 3. Quotations

All 52 claim texts were matched against the plain text: 48 exact, 2 as words only (D-07, F-02), 2 not found (C-07, D-01). D-01, D-07 and C-07 were compared by eye with the layout text and agree (D-01 omits an equation placeholder before the quoted words). F-02 is a Minor finding and was matched on words.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was edited to match the five changed rows. The validator compares the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 | A common factor changes no comparison or exponent | yes | severity lowered to Minor | Abstract; Sec. III(c) pp. 12–13; Sec. IV compare U0 only between samples and quote no absolute value, so the conclusions survive the correction |
| D-02 | The quoted values are low-field slopes; near Tc the parent is steepest | no | block rewritten; verdict kept (−1.3 is a 0–9 T value); severity lowered to Minor | Sec. III(c) p. 11 draws only that the change is moderate and vortex dynamics is modified; Abstract and Sec. IV rest pinning on U0 (Fig. 5c), not on Hirr |
| D-01 | The paper says slopes near the Tc onset, where low-field values are right | partly | answered with evidence; severity lowered to Minor | Sec. III(c) p. 11 ("near Tc onset"); the increase holds in every common window (Fig. 4), so "enhanced Hc2" in the Abstract stands |
| D-03 | p. 12 states multiband and paramagnetic limits | yes | none | the Abstract omits the caveat |
| D-04 | ρ0 rises at x = 0.3, so scattering does increase | partly | severity lowered to Minor | Sec. III(e), Fig. 7c shows the added scattering directly; no abstract or Sec. IV conclusion uses the dirty-limit inference |
| F-03 | "This behavior" is the high-x suppression, which [11] also finds | no | verdict raised to Partially Supported, severity lowered to Minor | Sec. III(c) p. 10, the sentence follows the description of suppression beyond x ≈ 0.3; no conclusion depends on the low-x behaviour elsewhere |
| A-03, A-04 | EDX agrees with nominal (p. 7) | yes, in A-04 | none | — |
| A-05 | c rises by 0.9 % overall | yes | none | — |
| B-03, B-04, B-05 | the DFT inset also shows a large pnictogen-mode drop | yes | none | — |
| C-03, F-05 | p. 11 and p. 19 also name electronic-structure changes | yes | none | — |
| C-12, E-03, E-04, D-10, E-06 | three independent probes (ΔT, ZFC, U0) agree | yes, in I-2 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review fitted only the 1–9 T points and said the parent is steepest in no window | 0 T points added; windows behind the quoted values identified | group_D, 05_methods, 06_synthesis | D-01, D-02, D-03 | no; D-01, D-02 severity Major → Minor |
| 2 | D-08 rated Major though no conclusion changes | Severity Minor | group_D, 06_synthesis | D-08 | no; Major → Minor |
| 3 | D-04 rated Major | Severity Minor | group_D, 06_synthesis | D-04 | no; Major → Minor |
| 4 | F-03 judged Contradicted though the high-x agreement holds | Partially Supported, Minor, Medium | group_F, ref_11, 06_synthesis | F-03 | Contradicted → Partially Supported; Major → Minor |
| 5 | Three reference strings lacked a year | Added | citations.json | — | no |

Final sweep: no source is marked as an error. The phase files were searched for the superseded statements about D-01, D-02 and F-03 and updated.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 was read as an abstract only. Supplementary material was not available. The 0 T points are read from curves to about ±0.2 K, which affects low-field slopes most.
