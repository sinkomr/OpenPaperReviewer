# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. All ten records match (scripts/verify_citations.py); C-010's record carries a correction notice.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Laturia et al. 2018 (ref. 47) | metadata | could not open (per Phase 4 search log; not retried, no verdict rests on it) | none | stays unverified |

Valid: C-001 to C-009 (9 sources). Quotations of C-001 to C-009 were matched against the downloaded arXiv texts; those split by two-column layout (C-002, C-003, C-005) were read by hand. For the sources behind Major findings (C-003, C-004, C-005) the supporting passages were read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-06, Topic 2 | RP↑ 0.55-0.58; RP↓ 0.26; AP↓ 0.70-0.71 | same | f(E) = J²/((E_B−E)² + J²), J 30-40 meV, E_B 2.095-2.115 eV; weight divided by f(branch)/f(neutral) | yes; a two-level estimate, stated as hypothesis |
| C-06 | loss 0.42-0.45 | same | 1 − (0.55 to 0.58) | yes |
| I-1 (added) | RP↓-RP↑ difference 0.38 → 0.31 | new | 0.68 − 0.30; 0.57 − 0.26 | n/a |
| Topic 4 | AP totals 0.36-0.41, 0.13-0.17 at 1.1e12; 0.55-0.59, 0.32-0.38 at 4.7e12 | same | simplified T-matrix rerun | yes; but one valley per channel. With a doubled: 0.46-0.50, 0.22-0.27; 0.62-0.65, 0.42-0.47 (added) |
| Topic 4, E-06 | Σ prefactor E_F·m_e/μ | same | (n/2)(2πħ²/μ), n = m_e E_F/πħ² | yes |
| E-06 | Fig. 4c: intervalley AP crosses RP↑ near 2.3e12; AP sum near 1.8e12 | new (figure reading) | crossing at about (2.3, 0.43); at 2e12, 0.37 + 0.17 = 0.54 against 0.47 | n/a |
| E-06 | Fig. 4b, c: RP 0.19 and 0.22, AP↑inter 0.68 at 4.7e12 | same | figure | yes |
| E-01, I-2 | calculated AP↓ moves about 10 meV; data 1.980-1.982 eV | about 9-10 meV | Fig. 4a enlarged; Fig. 2c | yes |
| E-01 | Fig. 4d against Fig. 2d | AP↓ at 0.5e12: 0.47 against 0.59 ± 0.09 | figure reading | added to the block |
| C-03 | AP exceeds RP above about 0.7e12 | about 0.6e12 | Fig. 2d: 0.59/0.67 at 0.50, 0.63/0.50 at 0.64 | no, corrected |
| C-05 | 0.38 ± 0.16; sums 1.39, 0.94 | same | √(0.06² + 0.15²); Fig. 2d | yes |
| E-04 | E_F/E_T 0.06-0.09, 0.20-0.30, 0.6-0.9 | same | 4-5 meV per 1e12 over 58-70 meV | yes |
| A-04 | 1.28e12 cm⁻²/V; 33.0 mV/nm | same | ε0·3·2/(26 nm·e); (3/7)(4 V/52 nm) | yes |
| B-02 | 6.2 meV | same | 2.0077 − 2.0015 eV | yes |
| D-02 | two traces about 11-13 meV apart | two parallel traces seen, about 11-15 meV | enhanced Fig. 3b crop | yes, within reading error |

## 3. Quotations

scripts/build_claims.py matched 28 of 31 claim texts exactly, C-03 as words only, and did not find A-02 and E-05. C-03, A-02 and E-05 differ from the extraction only in symbols, subscripts and line breaks; read against pp. 4, 6 and 11 they agree.

## 4. Consistency

No difference between blocks, synthesis table and claims.json before this phase (claims.json built here from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | The text only "suggests" a small fraction; IX↑ keeps most of its weight even after correction, which is all the conclusion says | partly | severity lowered, Major → Minor | Discussion, pp. 11-12: "the latter retains most of its oscillator strength in the repulsive polaron branch". It survives because the corrected weight, 0.55-0.58, is still above half over the measured densities, and C-04 and C-07 stand |
| E-06 | The calculation reproduces the weights in Fig. 4d without IX-B coupling, and the Discussion calls the energy scales "key factors", not the only ones | partly | answered with evidence: Fig. 4c itself loses RP↑ dominance near 2e12, against pp. 10-11; severity kept Major, narrowed to low density | — |
| E-01 | The claim is about weights only, they agree in Fig. 4d, and the scale factor is declared on p. 10 with unscaled results in S6 | partly | verdict and severity kept (headline rule); confidence High → Medium, since the reply has force. The narrowing is: after a fitted scale, weights only, 0.4-0.9e12; energies in Fig. 4a do not follow the data and S6 was not available | — |
| D-02 | Two traces are visible in Fig. 3b, and the yellow arrows mark the feature | yes: the block accepts two traces and asks for spectra and a fit | none | — |
| D-04 | The wording is "suggesting" and "potentially accounting for" | yes in part: verdict allows exchange as a candidate. p. 3 says "which we attribute to", which is firmer than the hedge | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 rated Major though every conclusion stands | Severity Minor; moved to minor points; I-1 retitled around E-06 | group_C.md, 06_synthesis.md, claims.json | C-06 | no (severity) |
| 2 | E-06 omitted that the model's own AP↑ overtakes RP↑ within the measured densities; size of the admixture effect on the contrast not stated | Added both | group_E.md, 06_synthesis.md | E-06 | no |
| 3 | E-01 confidence and "two of three weight series" | Confidence Medium; all three series agree only approximately, one AP↓ point outside | group_E.md, 06_synthesis.md, claims.json | E-01 | no |
| 4 | C-03 crossover density | 0.7e12 → 0.6e12 | group_C.md | C-03 | no |
| 5 | Simplified T-matrix used one valley per channel without showing the sensitivity | Added the doubled case | 05_methods.md | E-06 | no |
| 6 | "AFM thickness is common" rested on one source | Reworded | 05_methods.md | none | no |
| 7 | Garbled plain-language phrase | Reworded | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 47, source of ε_MoS2 ≈ 7 in the paper). No review finding rests on it.
