# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001 to C-012 (12 sources). All 12 records matched the registry lookup (`verify_citations.py`; four titles that the script could not match inside the reference string were compared by eye). All were read as arXiv versions. Quotations were matched mechanically in the downloaded texts; C-003, C-005, C-010 and C-012 failed the plain match only because of maths characters or line layout and were found by search. Reopened for the Major and Contradicted findings: C-002 (critical field about 150 mV/nm, continuous), C-003 (about 120 mV/nm), C-004 (Fig. 1 maps, Extended Data Fig. 8, defect density), C-005 (-90 to 40 mV/nm, gap-closing explanation, Device 1 is the device of ref. 4).

A checklist card's reference (JCGM 100) was named in `05_methods.md` without being opened; the wording now cites only the card. Refs. 25, 43 to 45 and 53 are mentioned as not opened; no verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, I-2 | 5.5, 10.5, 30 | 5.52, 10.5, 30.5 | 1/(1 − exp(−10/τ)) at τ = 50, 100, 300 µs | yes |
| A-06 | 1.5 × 10¹² cm⁻²; about 10% at threshold | 1.50 × 10¹²; 10% | 5.4 µJ/cm² × 0.05 / 1.123 eV; scaled to 1.4, over 3.8 × 10¹² | yes |
| D-05, I-3 | 80 to 135 µB | 82 to 134 | 5 K/T × (11 to 18) / 0.672 K/T | yes; "a hundred flipped holes" assumed 1 µB per hole and was removed |
| D-04 | 4.6 ± 0.5 K/T | 4.61 ± 0.52 | least squares, fields 80, 100, 125, 150, 175, 200 mT | yes |
| B-02 | τ ≈ 80 µs; about 40 µs to unbounded | 83; 40 to unbounded | least squares of ln A on the seven stated points | yes |
| B-03 | 0.98, 0.88 | 0.98, 0.88 | 1/√(1 + (2π·280·τ)²) | yes |
| C-03, section 4 | "15 to 30" | 13 to 30 | 22/1.7, 50/1.7 | corrected |

Figure images checked: `figures/ed9a_prepulse.png` (pre-pulse level equals the plateau) and `figures/ed7f_fqah.png` (red above about 2.3 K) show what the synthesis says. Extended Data Fig. 8b (lifetimes to about 30 µs) and Fig. 4c were also viewed.

## 3. Quotations

All 38 claim texts were found exactly in the paper's text (`build_claims.py --paper`). The paper quotations in the synthesis behind Critical and Major findings were compared by eye with the text; none was wrong.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the repairs; synthesis Appendix A was updated to match. Counts: 13 Supported, 11 Partially Supported, 7 Unsupported, 4 Cannot Evaluate, 3 Contradicted; 1 Critical, 11 Major, 13 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The text says "likely corresponds" and "We propose", and points to future imaging | yes | none: title and abstract state the identification without the caveat | — |
| D-02 | p.9 gives the argument and cites prior theory; the SI has the derivation | yes | none: SI not posted | — |
| D-03 | Fig. 4c gives Nw² c_G², so p scales as Nw/R | partly (block says so) | none: derivation still absent | — |
| D-05 | Slope agrees with a calculation | yes | none | — |
| C-09 | Behaviour differs from fast component in several ways | yes (narrower form granted) | none | — |
| C-10 | Quenched disorder is excluded by the fluence threshold and D3 | yes | none: this concerns defect excitations, not wall pinning | — |
| D-07 | Hedged as "most probable"; theory and the D1 switching window support it | yes | none: conclusions rely on the difference | — |
| D-08 | Other devices and D calibrations; T window also meant | yes (Medium confidence) | none | — |
| D-09 | Calculation is in ref. 58 | yes | none | — |
| E-01 | "may play a central role" is hedged | yes (Partially Supported) | none | — |
| E-02 | Methods give a repetition-rate argument | yes | none: argument untested and assumes near single-pulse | — |
| A-04 | Eqs. 3-4 acknowledge accumulation | added | none: the spin-flip estimate and switching argument ignore it | — |
| A-05 | "closer to single-pulse" is a comparison with 78 MHz | no | verdict Contradicted → Partially Supported; severity Major → Minor | Methods, p.20: the sentence follows the 78 MHz comparison. The consequence for switching is carried by E-02 (Major) |
| A-06 | Percentages are per pulse by construction, and accumulation is stated | no | verdict Unsupported → Partially Supported; severity Major → Minor; blocked-by removed | Methods, lifetime estimate, p.21-22 (accumulation); Extended Data Fig. 9c (lifetime bounded). Existence of the signal stands; a steady-state density caveat suffices |
| E-03 | Recovery at 2.1 to 2.3 K is visible, and failure above 2.4 K is attributed to heating | no | verdict Contradicted → Partially Supported; severity Major → Minor; Topic I-5 moved to section 4 | Extended Data Fig. 7 caption states the heating; Fig. 7f shows the recovery, so the non-monotonic pattern survives in a narrower window |
| E-07 | Hedged "suggests"; paper says these walls cannot be studied directly | no | severity Major → Minor; verdict unchanged | Discussion, p.11: "we cannot directly study chiral domain walls at v = -2/3". No headline conclusion depends on the suggestion |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 judged without the comparative reading | as in section 5 | group_A, synthesis, claims.json, 05_methods | A-05 | yes |
| 2 | A-06 rated beyond what it affects | as in section 5 | group_A, synthesis, claims.json | A-06 | yes |
| 3 | E-03 ignored the recovery window and the caption caveat in its verdict | as in section 5 | group_E, synthesis, claims.json | E-03 | yes |
| 4 | E-07 severity | Minor | group_E, synthesis, claims.json | E-07 | no |
| 5 | Blocked-by listed for claims that also fail on their own | removed from A-06, D-01, D-02, D-06, E-01, E-06, E-07 | groups A, D, E, claims.json | as listed | no |
| 6 | "roughly a hundred flipped holes" | reworded | group_D | D-05 | no |
| 7 | Ratio "15 to 30" | "13 to 30" | group_C, synthesis, claims.json | C-03 | no |
| 8 | Note on arXiv versions was garbled; uncited-as-opened JCGM reference | reworded | synthesis, 05_methods | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Published versions were not opened; findings resting on outside sources (D-07, D-08, E-04) keep Medium confidence.
