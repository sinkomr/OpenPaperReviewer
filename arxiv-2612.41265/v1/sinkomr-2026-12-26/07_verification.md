# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Records: all 8 match on `verify_citations.py`; the three titles it could not compare (C-004, C-005 and the journal record of C-008) agree by hand. Re-read in this phase: C-001, C-002, C-007, C-008 (copies read in Phase 4), C-005 (published open version through a page-reading tool), C-004 and C-006 (abstracts through OpenAlex). C-003 rests on the quotation recorded in Phase 4. C-003, C-004 and C-006 are confirmed at abstract level only, for the statements an abstract can carry. The correction notice on the source of C-001 was not opened. A web search found no measured MoSe2/WS2 breathing-mode frequency that would change C-06 or C-07.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 20.3 cm^-1; [34] 30 % higher | 20.35 cm^-1; 31 % | 0.61e12/2.998e10; 0.8/0.61 | yes |
| C-06 | 0.97 THz | 0.97 THz | areal masses 4.50 and 4.78e-6 kg/m^2, μ = 2.32e-6; (8.6e19/μ)^0.5/2π | yes |
| C-06 | 20.9 cm^-1 for three layers | 20.9 | 29.5·sin 30°/sin 45° | yes |
| E-01 | t_c ≈ 44 meV; first term printed unsquared | 44.6 meV | Eq. (1) with the first term squared; page image checked | yes |
| E-02, Topic 4 | E3 slope +1.80 (t_h fixed), −0.83 (scaled) | +1.46 (±1 meV) or +1.70 (19–29 meV); −0.76 or −0.74 | independent re-code of the zone-folding model; branches 1.823, 1.865, 1.945 eV reproduced | sign yes, value corrected |
| E-02 | break-even fraction 0.7 | 0.68–0.70 | zero of dE3/dt_e against the t_h scaling | yes |
| E-03 | 0.85 meV; 3.5 % | 0.85; 3.5 % | 1.5/1.77; 0.85/24 | yes |
| D-05 | peak moves by −(1 − a)δ/a | only in the weak-shift limit; −14 to +0.4 otherwise | Lorentzian dip, numerical maximum | no, corrected |
| D-05 | maxima 0.3 ps early; no decay 4–12 ps | 0.15–0.36 ps; extrema 0.7–1.6 meV with no trend | Fig. 4b against 1.64 ps multiples (Fig. 3a fit) | yes |
| C-04 | 18 % of the maximum | 19–20 % | 2 × 0.22 %/2.24 %, read at higher resolution | corrected |
| C-12 | 0.1 ps = 22° | 22° | 0.1 × 0.61 × 360 | yes |

Figure readings checked again: Fig. 2e (blue, labelled hX_B,3, peaks first; red carries the oscillation in phase with the 1.96 eV trace): B-07 holds. Fig. 3b (ΔR/R near zero at 1.81 eV and about +0.5 % at 1.84 eV): D-04 holds. Fig. 4a crossings: D-02 holds; the low-energy crossing differs by about 20 meV, not 23.

## 3. Quotations

`build_claims.py` matched 42 of 43 claim texts exactly. C-02 was not matched because a page number splits "corresponding"; checked by hand, verbatim. Quoted phrases in the Major findings and Contradicted blocks agree with the text.

## 4. Consistency

No claim differed in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Major) | "Consistent" means the same range; [34] used another material pair, suspended; [30] covers multilayers | yes: the mass difference is too small, and the homobilayer value is near 0.88 THz; [30] stays abstract-only | none | — |
| C-07 (Major) | Raman in the supplement confirms the mode; encapsulation and excitation may soften it | yes: supplement not available, and no softening is discussed in the text | none | — |
| C-08 (Major) | The data exist in the supplement | yes: the finding says only that they could not be evaluated | none | — |
| E-02 (Major) | Electron tunnelling is near resonant and dominant (Methods); valence tunnelling may depend weakly on the gap | yes: the far-detuned hole channel still shifts Y by tens of meV; the falsifier is stated in Topic 4 | none | — |
| E-03 (Major) | The numbers are given as approximate and within the model | yes: both inputs are unvalidated | none | — |
| E-04 (Major) | Opposite shifts single out a tunnelling modulation | yes: only as far as E-02 and C-07 allow | none | — |
| E-05 (Major) | The Discussion only says "suggests"; cosine phase with expansion at whole periods gives compression | yes: the abstract says "shows", and the sign rests on the one-parameter model | answered with evidence | — |
| D-05 (Major) | Peak position is a usual proxy; a fit was made (p. 13) | partly: the review's "opposite in sign" was too general | argument redone; verdict and severity unchanged | — |

Severities were re-rated on the rubric's tests; none changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The lineshape argument stated that the ΔR/R peak moves opposite to the resonance. This holds only for weak shifts and a bleach-dominated signal. The claim that Fig. 4a and 4b then agree rested on it | General statement: size and sign of the factor are not fixed. Added the sign conflict between Fig. 4b, read as a shift, and Fig. 4a; noted that the text says a fit was made | 05_methods.md, 06_synthesis.md, group_D.md, group_E.md, claims.json | D-05, E-03, E-05 | no |
| 2 | Upper-branch slope given as a single +1.80 | Range +1.5 to +1.7, and −0.74 to −0.83 when scaled; momentum couplings are as the paper writes them, not an extra assumption | 05_methods.md, 06_synthesis.md, group_E.md | E-02, E-03 | no |
| 3 | 18 % | 19 % | group_C.md, 06_synthesis.md, claims.json | C-04 | no |
| 4 | Crossing difference 23 meV | about 20 meV | group_D.md | D-02 | no |
| 5 | Citation verification recorded as partial although all eight sources are confirmed under the rubric | all | 06_synthesis.md, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Three sources were read as abstracts only (C-003, C-004, C-006). Unverified judgements that rest on no source (checklist items P-23, P-24, P-26) stay marked as such. The paper's own values that depend on unread text of [30] and [35] remain Cannot Evaluate (C-09, F-02).
